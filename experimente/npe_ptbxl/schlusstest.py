"""
EINMALIGER Schlusstest auf den gesperrten Validierungsbildern (validierung.csv, 454 Bilder / 239 EKGs).
Festgelegt VOR dem Test (aus der Kreuzvalidierung auf der Entwicklung):
  - NPE: Ensemble aus 3 Netzen v2 (nur PTB-XL trainiert)
  - Entscheidungsschicht: logistische Regression C=0,1 auf NPE-Posterior + Kriterien (spec.md) + Rhythmus-Merkmale,
    trainiert auf allen Entwicklungsbildern (jedes EKG gleich gewichtet)
Zusätzlich berichtet: das NPE allein (Null-Schuss, ohne Mendeley-Training).
"""
import os, sys, csv, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from mendeley_digital import digitalisiere
from stufe3 import netz_laden, merkmale_v2, DATEN, ORDNER
from rhythmus import merkmale_batch as rhythmus_merkmale
from ptbxl_daten import KLASSEN

torch.set_num_threads(16)
B = os.path.join(ORDNER, '..', '..', 'daten', 'mendeley_ekg_bilder')
nn_ = np.load(DATEN + '/mess2_norm.npz'); norm = (nn_['mu'], np.maximum(nn_['sd'], 1e-3)); namen = list(nn_['namen'])
netze = [netz_laden(p, 77) for p in sorted(glob.glob(DATEN + '/npe_ptbxl_v2_s*.pt'))]


def merkmale(S, R):
    post = np.mean([merkmale_v2(n, S, R, norm, namen)[0] for n in netze], 0)
    return np.c_[post, rhythmus_merkmale(R)], post[:, :4]


# 1) Entscheidungsschicht auf ALLEN Entwicklungsbildern trainieren
m = np.load(DATEN + '/mendeley_entwicklung.npz')
Xd, _ = merkmale(m['S'], m['R'])
w = np.array([1.0 / (m['G'] == g).sum() for g in m['G']])
mod = make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=5000, class_weight='balanced'))
mod.fit(Xd, m['Y'], logisticregression__sample_weight=w)

# 2) Gesperrte Validierung: erst jetzt digitalisieren und auswerten
rows = list(csv.DictReader(open(os.path.join(ORDNER, 'validierung.csv'), encoding='utf-8'), delimiter=';'))
S = np.zeros((len(rows), 12, 250), np.float32); R = np.zeros((len(rows), 1000), np.float32)
for i, r in enumerate(rows):
    S[i], R[i], _ = digitalisiere(os.path.join(B, r['datei']))
Y = np.array([KLASSEN.index(r['klasse']) for r in rows]); G = np.array([r['ekg_gruppe'] for r in rows])
Xv, P0 = merkmale(S, R)
P = mod.predict_proba(Xv)


def bericht(P, name):
    vor = P.argmax(1)
    gruppen = np.unique(G)
    cm = np.zeros((4, 4), int)
    for a, b in zip(Y, vor): cm[a, b] += 1
    cmg = np.zeros((4, 4), int)
    for g in gruppen:
        cmg[Y[G == g][0], P[G == g].mean(0).argmax()] += 1
    return {'name': name, 'genauigkeit_je_bild': round(float((vor == Y).mean()), 4),
            'genauigkeit_je_ekg': round(float(np.trace(cmg) / cmg.sum()), 4),
            'trefferquote_je_klasse_bild': {KLASSEN[k]: round(float(cm[k, k] / cm[k].sum()), 3) for k in range(4)},
            'trefferquote_je_klasse_ekg': {KLASSEN[k]: round(float(cmg[k, k] / max(1, cmg[k].sum())), 3) for k in range(4)},
            'konfusion_bild_zeile_wahr': cm.tolist(), 'konfusion_ekg_zeile_wahr': cmg.tolist()}


erg = {'bilder': len(Y), 'ekgs': int(len(np.unique(G))), 'klassen': KLASSEN,
       'final': bericht(P, 'NPE-Ensemble + Entscheidungsschicht'), 'nur_npe': bericht(P0, 'NPE allein (Null-Schuss)')}
json.dump(erg, open(os.path.join(ORDNER, 'schlusstest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(os.path.join(ORDNER, 'schlusstest_vorhersagen.csv'), 'w', encoding='utf-8', newline='') as f:
    wr = csv.writer(f, delimiter=';'); wr.writerow(['datei', 'wahr', 'vorhersage'] + [f'p_{k}' for k in KLASSEN])
    for r, y, p in zip(rows, Y, P):
        wr.writerow([r['datei'], KLASSEN[y], KLASSEN[p.argmax()]] + [f'{x:.3f}' for x in p])
print(json.dumps(erg, ensure_ascii=False, indent=1))
