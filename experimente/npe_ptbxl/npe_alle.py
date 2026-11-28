"""
Faire NPE-Vorhersagen für ALLE 928 Mendeley-Bilder:
  - Validierung (454): Vorhersagen aus dem einmaligen Schlusstest (schlusstest_vorhersagen.csv)
  - Entwicklung (474): Kreuzvalidierung nach EKG-Gruppe (5 Falten) mit derselben festen Konfiguration
    → jedes Bild wird von einer Entscheidungsschicht bewertet, die sein EKG nie gesehen hat.
Das NPE selbst (3 Netze) wurde nur auf PTB-XL trainiert.
Ergebnis: npe_alle_vorhersagen.csv
"""
import os, sys, csv, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from stufe3 import netz_laden, merkmale_v2, falten, DATEN, ORDNER
from rhythmus import merkmale_batch as rhythmus_merkmale
from ptbxl_daten import KLASSEN

torch.set_num_threads(8)
nn_ = np.load(DATEN + '/mess2_norm.npz'); norm = (nn_['mu'], np.maximum(nn_['sd'], 1e-3)); namen = list(nn_['namen'])
netze = [netz_laden(p, 77) for p in sorted(glob.glob(DATEN + '/npe_ptbxl_v2_s*.pt'))]
m = np.load(DATEN + '/mendeley_entwicklung.npz')
X = np.c_[np.mean([merkmale_v2(n, m['S'], m['R'], norm, namen)[0] for n in netze], 0), rhythmus_merkmale(m['R'])]
Y, G = m['Y'], m['G']
fz = falten(G, Y)
P = np.zeros((len(Y), 4))
for f in range(5):
    tr, te = fz != f, fz == f
    w = np.array([1.0 / (G == g).sum() for g in G[tr]])
    mod = make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=5000, class_weight='balanced'))
    mod.fit(X[tr], Y[tr], logisticregression__sample_weight=w)
    P[te] = mod.predict_proba(X[te])
print('Entwicklung (Kreuzvalidierung) Klasse richtig je Bild:', round(float((P.argmax(1) == Y).mean()), 3))

with open(os.path.join(ORDNER, 'npe_alle_vorhersagen.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['datei', 'wahr', 'vorhersage', 'teil'] + [f'p_{k}' for k in KLASSEN])
    for d, y, p in zip(m['D'], Y, P):
        w.writerow([d, KLASSEN[y], KLASSEN[p.argmax()], 'entwicklung_cv'] + [f'{x:.3f}' for x in p])
    for r in csv.DictReader(open(os.path.join(ORDNER, 'schlusstest_vorhersagen.csv'), encoding='utf-8'), delimiter=';'):
        w.writerow([r['datei'], r['wahr'], r['vorhersage'], 'validierung'] + [r[f'p_{k}'] for k in KLASSEN])
print('gespeichert: npe_alle_vorhersagen.csv')
