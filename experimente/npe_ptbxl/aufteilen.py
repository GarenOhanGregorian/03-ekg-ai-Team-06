"""
Teilt die 928 Mendeley-Bilder NACH EKG (nicht nach Bild) auf:
  - validierung.csv : ~450 Bilder, gesperrt bis zum einmaligen Schlusstest
  - entwicklung.csv : Rest, darf zum Abstimmen benutzt werden
Doppelte Bilder desselben EKGs (gruppen.json, Kurvenpixel-Ähnlichkeit > 0,98) bleiben zusammen.
Blind-Fälle Fall06–08 → Validierung, Tuning-Fälle Fall01–05 → Entwicklung.
"""
import os, csv, json
import numpy as np

ORDNER = os.path.dirname(os.path.abspath(__file__))
BLIND = {'abnormaler_herzschlag/HB_222.jpg', 'normal/Normal_053.jpg', 'myokardinfarkt/MI_230.jpg'}
TUNING = {'myokardinfarkt/MI_031.jpg', 'abnormaler_herzschlag/HB_082.jpg', 'normal/Normal_258.jpg',
          'zustand_nach_myokardinfarkt/PMI_132.jpg', 'myokardinfarkt/MI_167.jpg'}
N_VAL = 450

gruppen = json.load(open(os.path.join(ORDNER, 'gruppen.json')))
kl = lambda d: d.split('/')[0]
rng = np.random.default_rng(2026)
val_g, entw_g = [], []
for g in gruppen:
    if set(g) & BLIND: val_g.append(g)
    elif set(g) & TUNING: entw_g.append(g)
alle = sum(len(g) for g in gruppen)
for k in sorted({kl(g[0]) for g in gruppen}):
    gk = [g for g in gruppen if kl(g[0]) == k and g not in val_g and g not in entw_g]
    ziel = N_VAL * sum(len(g) for g in gruppen if kl(g[0]) == k) / alle
    rng.shuffle(gk)
    for g in gk:
        (val_g if sum(len(x) for x in val_g if kl(x[0]) == k) + len(g) / 2 <= ziel else entw_g).append(g)

for name, gs in [('validierung.csv', val_g), ('entwicklung.csv', entw_g)]:
    with open(os.path.join(ORDNER, name), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(['datei', 'klasse', 'ekg_gruppe'])
        for g in gs:
            for d in g:
                w.writerow([d, kl(d), g[0]])
for k in sorted({kl(g[0]) for g in gruppen}):
    v = [g for g in val_g if kl(g[0]) == k]; e = [g for g in entw_g if kl(g[0]) == k]
    print(f'{k:28s} Validierung {sum(map(len, v)):4d} Bilder / {len(v):3d} EKGs | Entwicklung {sum(map(len, e)):4d} / {len(e):3d}')
print('gesamt Validierung', sum(map(len, val_g)), 'Bilder,', len(val_g), 'EKGs | Entwicklung', sum(map(len, entw_g)), 'Bilder,', len(entw_g), 'EKGs')
assert not ({d for g in val_g for d in g} & {d for g in entw_g for d in g})
