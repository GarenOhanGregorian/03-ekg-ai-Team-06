"""
Stufe 2: Feinabstimmung auf Mendeley-ENTWICKLUNGSbildern (gemischt mit PTB-XL).
  python stufe2.py cv      → 5-fache Kreuzvalidierung nach EKG-Gruppe (Schätzung der Genauigkeit)
  python stufe2.py final   → Training auf allen Entwicklungsbildern, Modell speichern
Die gesperrten Validierungsbilder werden hier NICHT benutzt.
"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
import torch.nn.functional as F
from modell import EKGNPE, ptbxl_zu_mendeley, verlust, _flach_und_zentriert

torch.set_num_threads(16)
DATEN = 'C:/Users/garen/ekg_ptbxl_daten'
ORDNER = os.path.dirname(os.path.abspath(__file__))
SCHRITTE = int(os.environ.get('SCHRITTE', 600))
LR = float(os.environ.get('LR', 5e-4))
SEEDS = int(os.environ.get('SEEDS', 1))
BASIS = os.environ.get('BASIS', 'npe_ptbxl_s0.pt')
V2 = '_v2' in BASIS
if V2:
    _n = np.load(DATEN + '/mess2_norm.npz'); NORM = (_n['mu'].astype(np.float32), np.maximum(_n['sd'], 1e-3).astype(np.float32))
else:
    NORM = None

p = np.load(DATEN + ('/ptbxl_cache_v2.npz' if V2 else '/ptbxl_cache.npz'))
PX, PY, PM, pfold = torch.from_numpy(p['X'].astype(np.float32)), torch.from_numpy(p['Y']), torch.from_numpy(p['M']), p['fold']
ptr = np.flatnonzero(pfold <= 9)
m = np.load(DATEN + '/mendeley_entwicklung.npz')
MS, MR, MY, MG = torch.from_numpy(m['S']), torch.from_numpy(m['R']), torch.from_numpy(m['Y']), m['G']


def mendeley_stoerung(s, r, rng):
    B = s.shape[0]
    g = torch.empty(B, 1, 1).uniform_(0.9, 1.1)
    s = s * g * torch.empty(B, 12, 1).uniform_(0.95, 1.05) + torch.randn_like(s) * 0.005
    r = r * g[:, 0] + torch.randn_like(r) * 0.005
    sh = int(rng.integers(-3, 4))
    if sh:
        s = torch.roll(s, sh, -1); r = torch.roll(r, sh, -1)
    return _flach_und_zentriert(s), _flach_und_zentriert(r)


def trainiere(dev_idx, seed=0):
    torch.manual_seed(seed); rng = np.random.default_rng(seed)
    net = EKGNPE(n_mess=77 if V2 else 17); net.load_state_dict(torch.load(DATEN + '/' + BASIS))
    opt = torch.optim.AdamW(net.parameters(), LR, weight_decay=1e-4)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, SCHRITTE)
    # Klassen der Mendeley-Entwicklung ausgleichen: Ziehen nach Klasse, dann EKG-Gruppe
    ydev = m['Y'][dev_idx]
    for step in range(SCHRITTE):
        net.train()
        b = rng.choice(ptr, 64, replace=False)
        s, r = ptbxl_zu_mendeley(PX[b], rng, True)
        l_p = verlust(net(s, r), PY[b], PM[b], None, norm=NORM)
        k = rng.integers(0, 4, 32)
        mb = np.array([rng.choice(dev_idx[ydev == kk]) for kk in k])
        s2, r2 = mendeley_stoerung(MS[mb], MR[mb], rng)
        l_m = F.cross_entropy(net(s2, r2)[0], MY[mb], label_smoothing=0.05)
        l = 0.5 * l_p + l_m
        opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(), 2.0); opt.step(); sched.step()
    return net


def vorhersage(nets, idx):
    P = 0
    with torch.no_grad():
        for net in nets:
            net.eval(); P = P + torch.softmax(net(MS[idx], MR[idx])[0], 1).numpy()
    return P / len(nets)


if __name__ == '__main__':
    art = sys.argv[1] if len(sys.argv) > 1 else 'cv'
    t0 = time.time()
    if art == 'cv':
        rng = np.random.default_rng(123)
        gruppen = np.unique(MG)
        gk = {g: m['Y'][MG == g][0] for g in gruppen}
        falten = {g: None for g in gruppen}
        for k in range(4):   # geschichtet nach Klasse
            gs = [g for g in gruppen if gk[g] == k]; rng.shuffle(gs)
            for i, g in enumerate(gs): falten[g] = i % 5
        fz = np.array([falten[g] for g in MG])
        P = np.zeros((len(MY), 4))
        for f in range(5):
            tr, te = np.flatnonzero(fz != f), np.flatnonzero(fz == f)
            nets = [trainiere(tr, s) for s in range(SEEDS)]
            P[te] = vorhersage(nets, te)
            print(f'Falte {f + 1}: Genauigkeit {(P[te].argmax(1) == m["Y"][te]).mean():.3f}  ({time.time() - t0:.0f} s)', flush=True)
        acc = (P.argmax(1) == m['Y']).mean()
        # je EKG (Gruppe): Mehrheit/Mittel der Bilder
        g_acc = np.mean([P[MG == g].mean(0).argmax() == gk[g] for g in gruppen])
        cm = np.zeros((4, 4), int)
        for a, b in zip(m['Y'], P.argmax(1)): cm[a, b] += 1
        print(f'KREUZVALIDIERUNG Entwicklung: je Bild {acc:.3f} | je EKG {g_acc:.3f}'); print('Konfusion (Zeile=wahr: normal, MI, Z.n.MI, abn.HS):\n', cm)
        json.dump({'cv_bild': acc, 'cv_ekg': g_acc, 'konfusion': cm.tolist(), 'schritte': SCHRITTE, 'lr': LR, 'seeds': SEEDS},
                  open(os.path.join(ORDNER, f'stufe2_cv_{BASIS[:-3]}_{SCHRITTE}_{SEEDS}.json'), 'w'))
    else:
        nets = [trainiere(np.arange(len(MY)), s) for s in range(SEEDS)]
        for i, net in enumerate(nets):
            torch.save(net.state_dict(), DATEN + f'/npe_final_{BASIS[:-3]}_{i}.pt')
        print('Finale Modelle gespeichert:', len(nets), f'({time.time() - t0:.0f} s)')
