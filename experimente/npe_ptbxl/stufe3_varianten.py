"""Kleine, vorab festgelegte Varianten-Auswahl für die Entscheidungsschicht (Kreuzvalidierung auf Entwicklung)."""
import os, sys, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.decomposition import PCA
from stufe3 import netz_laden, merkmale_v2, falten, DATEN, ORDNER
from modell import _flach_und_zentriert
from rhythmus import merkmale_batch as rhythmus_merkmale

torch.set_num_threads(4)
m = np.load(DATEN + '/mendeley_entwicklung.npz')
nn_ = np.load(DATEN + '/mess2_norm.npz'); norm = (nn_['mu'], np.maximum(nn_['sd'], 1e-3)); namen = list(nn_['namen'])
pfade = sorted(glob.glob(DATEN + '/npe_ptbxl_v2_s*.pt'))
TTA = int(os.environ.get('TTA', 1))


def tta_merkmale(net):
    S, R = torch.from_numpy(m['S']), torch.from_numpy(m['R'])
    posts, embs = [], []
    for t in range(TTA):
        if t == 0:
            s, r = S, R
        else:
            g = 1 + 0.06 * (t - TTA / 2) / TTA
            s, r = _flach_und_zentriert(torch.roll(S, t - TTA // 2, -1) * g), _flach_und_zentriert(torch.roll(R, t - TTA // 2, -1) * g)
        p, e = merkmale_v2(net, s.numpy(), r.numpy(), norm, namen); posts.append(p); embs.append(e)
    return np.mean(posts, 0), np.mean(embs, 0)


teile = [tta_merkmale(netz_laden(p, 77)) for p in pfade]
post = np.mean([t[0] for t in teile], 0); emb = np.concatenate([t[1] for t in teile], 1)
Y, MG = m['Y'], m['G']; fz = falten(MG, Y)
gruppen = np.unique(MG); gk = {g: Y[MG == g][0] for g in gruppen}
n_krit = 16
prob, krit = post[:, :4], post[:, -n_krit:]

RH = rhythmus_merkmale(m['R'])
print('Rhythmus-Merkmale je Klasse (Median): HF, RR-CV, max/min, vorzeitig, Pause, Form-Ausreißer')
for k, n in enumerate(['normal', 'MI', 'Z.n.MI', 'abn.HS']):
    print(f'  {n:8s}', np.round(np.median(RH[Y == k], 0)[:6], 3), ' Mittel Ausreißer', round(float(RH[Y == k, 5].mean()), 3), ' Mittel vorzeitig', round(float(RH[Y == k, 3].mean()), 3))
VARIANTEN = {
    'D_posterior+rhythmus_C0.1': (np.c_[post, RH], 0.1, None),
    'D_posterior+rhythmus_C1': (np.c_[post, RH], 1.0, None),
    'B_posterior_C0.1': (post, 0.1, None),
    'B_posterior_C1': (post, 1.0, None),
    'C_posterior+einbettung_pca20': (np.c_[post, emb], 0.3, 20),
}
erg = {}
for name, (X, C, pca) in VARIANTEN.items():
    P = np.zeros((len(Y), 4))
    for f in range(5):
        tr, te = fz != f, fz == f
        w = np.array([1.0 / (MG == g).sum() for g in MG[tr]])
        schritte = [StandardScaler()] + ([PCA(pca, random_state=0)] if pca else []) + [LogisticRegression(C=C, max_iter=5000, class_weight='balanced')]
        mod = make_pipeline(*schritte); mod.fit(X[tr], Y[tr], logisticregression__sample_weight=w)
        P[te] = mod.predict_proba(X[te])
    for alpha in (0.0,):
        Q = (1 - alpha) * P + alpha * prob
        a = (Q.argmax(1) == Y).mean(); ag = np.mean([Q[MG == g].mean(0).argmax() == gk[g] for g in gruppen])
        erg[f'{name}_misch{alpha}'] = (round(float(a), 3), round(float(ag), 3))
        print(f'{name:32s} Mischung NPE {alpha:.1f}: je Bild {a:.3f} | je EKG {ag:.3f}', flush=True)
json.dump(erg, open(os.path.join(ORDNER, f'stufe3_varianten_n{len(pfade)}_tta{TTA}.json'), 'w'), indent=1)
