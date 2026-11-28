"""
NPE-Mini-Test: Simulieren → NPE trainieren → auf frischen Simulationen prüfen.
Aufruf: python -I trainieren.py   (Ergebnisse landen in diesem Ordner)
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import torch
from torch import nn
from sbi.inference import NPE
from sbi.neural_nets import posterior_nn
from sbi.utils import BoxUniform
from simulator import prior_ziehen, simuliere, UNTEN, OBEN, NAMEN
from merkmale import merkmale_batch, LAGS, T_LEN, DIM

torch.set_num_threads(16)
ORDNER = os.path.dirname(os.path.abspath(__file__))
N_TRAIN, N_TEST = int(os.environ.get('N_TRAIN', 40000)), 1500
rng = np.random.default_rng(42)
torch.manual_seed(0)


class Einbettung(nn.Module):
    """Kleines Netz: CNN über den gemittelten Schlag + MLP über Autokorrelation und RR-Werte."""
    def __init__(self):
        super().__init__()
        self.ac = nn.Sequential(nn.Linear(LAGS // 2, 128), nn.GELU(), nn.Linear(128, 32))
        self.tpl = nn.Sequential(
            nn.Conv1d(1, 16, 9, padding=4), nn.GELU(), nn.MaxPool1d(2),
            nn.Conv1d(16, 32, 7, padding=3), nn.GELU(), nn.MaxPool1d(2),
            nn.Conv1d(32, 32, 5, padding=2), nn.GELU(), nn.AdaptiveAvgPool1d(15), nn.Flatten(),
            nn.Linear(32 * 15, 64), nn.GELU())
        self.kopf = nn.Sequential(nn.Linear(32 + 64 + 3, 96), nn.GELU(), nn.Linear(96, 48))

    def forward(self, x):
        a = x[:, :LAGS // 2]
        t = x[:, LAGS // 2:LAGS // 2 + T_LEN].unsqueeze(1)
        r = x[:, -3:]
        return self.kopf(torch.cat([self.ac(a), self.tpl(t), r], 1))


def daten(n, stoerung=1.0):
    th = prior_ziehen(n, rng)
    X = simuliere(th, rng, stoerung)
    return th.astype(np.float32), merkmale_batch(X)


if __name__ == '__main__':
    t0 = time.time()
    pfad = os.path.join(ORDNER, 'trainingsdaten.npz')
    if os.path.exists(pfad):
        d = np.load(pfad); th, F = d['th'], d['F']
    else:
        th, F = daten(N_TRAIN)
        np.savez_compressed(pfad, th=th, F=F)
    print(f'Simulation: {len(th)} Kurven, {time.time() - t0:.0f} s', flush=True)

    prior = BoxUniform(torch.tensor(UNTEN, dtype=torch.float32), torch.tensor(OBEN, dtype=torch.float32))
    netz = posterior_nn(model='maf', embedding_net=Einbettung(), hidden_features=50, num_transforms=4)
    npe = NPE(prior=prior, density_estimator=netz, show_progress_bars=True)
    npe.append_simulations(torch.tensor(th), torch.tensor(F))
    t1 = time.time()
    est = npe.train(training_batch_size=256, learning_rate=7e-4, stop_after_epochs=8, max_num_epochs=int(os.environ.get('MAX_EPOCHEN', 40)))
    print(f'Training: {time.time() - t1:.0f} s, Epochen: {npe.epoch}', flush=True)
    posterior = npe.build_posterior(est)
    torch.save(posterior, os.path.join(ORDNER, 'posterior.pt'))

    # ---- Prüfung auf frischen Simulationen: normal und mit doppelter Störung ----
    ergebnis = {}
    for name, stoer in [('normal', 1.0), ('doppelte_stoerung', 2.0)]:
        th_t, F_t = daten(N_TEST, stoer)
        S = posterior.sample_batched((300,), x=torch.tensor(F_t), show_progress_bars=False).numpy()  # (300, n, 6)
        mitte = np.median(S, 0)
        lo, hi = np.percentile(S, 5, 0), np.percentile(S, 95, 0)
        mae = np.abs(mitte - th_t).mean(0)
        abdeckung = ((th_t >= lo) & (th_t <= hi)).mean(0)
        breite = (hi - lo).mean(0)
        ergebnis[name] = {NAMEN[i]: {'MAE': round(float(mae[i]), 2), '90%-Bereich enthält Wahrheit': round(float(abdeckung[i]), 3),
                                     'mittlere Breite 90%-Bereich': round(float(breite[i]), 2)} for i in range(6)}
        np.savez_compressed(os.path.join(ORDNER, f'test_{name}.npz'), th=th_t, mitte=mitte, lo=lo, hi=hi)
        # Ampel-relevante Entscheidungen (wie im REGELWERK) aus dem Posterior-Median
        def klasse(v):
            return {'Brady<60': v[:, 0] < 60, 'Tachy>100': v[:, 0] > 100, 'AV-Block I° (PQ>200)': v[:, 1] > 200,
                    'QRS breit ≥120': v[:, 2] >= 120, 'QTc>460': v[:, 3] > 460, 'ST-Hebung ≥1 mm': v[:, 4] >= 1,
                    'ST-Senkung ≤−0,5 mm': v[:, 4] <= -0.5, 'T negativ ≤−0,1 mV': v[:, 5] <= -0.1}
        w, p = klasse(th_t), klasse(mitte)
        ergebnis[name]['Entscheidungen (Genauigkeit)'] = {k: round(float((w[k] == p[k]).mean()), 3) for k in w}
        print(name, json.dumps(ergebnis[name], ensure_ascii=False, indent=1), flush=True)
    with open(os.path.join(ORDNER, 'ergebnis_simulation.json'), 'w', encoding='utf-8') as f:
        json.dump(ergebnis, f, ensure_ascii=False, indent=1)
    print(f'Fertig nach {time.time() - t0:.0f} s')
