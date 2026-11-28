"""
Stufe 1: NPE auf PTB-XL trainieren (Folds 1–8 Training, 9 Validierung, 10 Test).
Danach Null-Schuss-Test auf den Mendeley-ENTWICKLUNGSbildern (nicht auf der gesperrten Validierung).
"""
import os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
from modell import EKGNPE, ptbxl_zu_mendeley, verlust
from ptbxl_daten import KLASSEN

torch.set_num_threads(16)
DATEN = 'C:/Users/garen/ekg_ptbxl_daten'
ORDNER = os.path.dirname(os.path.abspath(__file__))
EPOCHEN = int(os.environ.get('EPOCHEN', 18))
VERSION = os.environ.get('VERSION', '')
SEED = int(os.environ.get('SEED', 0))

torch.manual_seed(int(os.environ.get('SEED', 0))); rng = np.random.default_rng(int(os.environ.get('SEED', 0)))
d = np.load(DATEN + f'/ptbxl_cache{VERSION}.npz')
if VERSION:
    _n = np.load(DATEN + '/mess2_norm.npz'); NORM = (_n['mu'].astype(np.float32), np.maximum(_n['sd'], 1e-3).astype(np.float32))
else:
    NORM = None
X, Y, M, fold = torch.from_numpy(d['X'].astype(np.float32)), torch.from_numpy(d['Y']), torch.from_numpy(d['M']), d['fold']
tr, va, te = np.flatnonzero(fold <= 8), np.flatnonzero(fold == 9), np.flatnonzero(fold == 10)
n_k = np.bincount(d['Y'][tr], minlength=4)
gew = torch.tensor((n_k.sum() / n_k) ** 0.5, dtype=torch.float32); gew = gew / gew.mean()
print('Training', len(tr), 'Klassen', n_k, 'Gewichte', gew.numpy().round(2), flush=True)

net = EKGNPE(n_mess=d['M'].shape[1])
opt = torch.optim.AdamW(net.parameters(), 2e-3, weight_decay=1e-4)
sched = torch.optim.lr_scheduler.OneCycleLR(opt, 2e-3, total_steps=EPOCHEN * (len(tr) // 128 + 1))


def bewerte(idx, stoerung=False):
    net.eval(); P = []
    with torch.no_grad():
        for i in range(0, len(idx), 512):
            b = idx[i:i + 512]; s, r = ptbxl_zu_mendeley(X[b], np.random.default_rng(1), stoerung)
            P.append(torch.softmax(net(s, r)[0], 1))
    P = torch.cat(P).numpy(); y = d['Y'][idx]
    return (P.argmax(1) == y).mean(), P


beste, t0 = 0, time.time()
for ep in range(EPOCHEN):
    net.train(); perm = rng.permutation(tr); summe = 0
    for i in range(0, len(perm), 128):
        b = perm[i:i + 128]
        s, r = ptbxl_zu_mendeley(X[b], rng, True)
        l = verlust(net(s, r), Y[b], M[b], gew, norm=NORM)
        opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(), 2.0); opt.step(); sched.step()
        summe += l.item() * len(b)
    acc, _ = bewerte(va, True)
    print(f'Epoche {ep + 1}: Verlust {summe / len(tr):.3f}  PTB-XL-Val-Genauigkeit {acc:.3f}  ({time.time() - t0:.0f} s)', flush=True)
    if acc > beste:
        beste = acc; torch.save(net.state_dict(), DATEN + f'/npe_ptbxl{VERSION}_s{SEED}.pt')

net.load_state_dict(torch.load(DATEN + f'/npe_ptbxl{VERSION}_s{SEED}.pt'))
acc_te, P = bewerte(te, True)
cm = np.zeros((4, 4), int)
for a, b in zip(d['Y'][te], P.argmax(1)): cm[a, b] += 1
print('PTB-XL Test (Fold 10):', round(acc_te, 3)); print('Konfusion (Zeile=wahr):\n', cm)

# Null-Schuss auf Mendeley-Entwicklung
m = np.load(DATEN + '/mendeley_entwicklung.npz')
net.eval()
with torch.no_grad():
    Pm = torch.softmax(net(torch.from_numpy(m['S']), torch.from_numpy(m['R']))[0], 1).numpy()
acc_m = (Pm.argmax(1) == m['Y']).mean()
cm = np.zeros((4, 4), int)
for a, b in zip(m['Y'], Pm.argmax(1)): cm[a, b] += 1
print('Mendeley-Entwicklung, nur PTB-XL-Training (Null-Schuss):', round(acc_m, 3)); print('Konfusion:\n', cm)
json.dump({'ptbxl_test': acc_te, 'mendeley_entwicklung_nullschuss': acc_m}, open(os.path.join(ORDNER, f'stufe1{VERSION}_s{SEED}.json'), 'w'))
