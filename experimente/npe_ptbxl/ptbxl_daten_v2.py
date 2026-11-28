"""
v2: gleiche Signale wie ptbxl_cache.npz, aber
  - akuter Infarkt neu nach EKG-Definition: INJ-Code ODER (STEMI-Kriterien laut 12SL-ST-Messung UND Infarkt-Code)
  - 77 Messwerte: 5 globale + je Ableitung Q_Dur, Q_Amp, R_Amp, S_Amp, T_Amp, ST_Amp
"""
import os, sys, ast, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ptbxl_daten import DATEN, P, LEADS

GLOB = ['HR_Ventr_Global', 'PR_Int_Global', 'QRS_Dur_Global', 'QT_IntBazett_Global', 'R_AxisFrontal_Global']
JE = ['Q_Dur', 'Q_Amp', 'R_Amp', 'S_Amp', 'T_Amp', 'ST_Amp']
MESS2 = GLOB + [f'{a}_{l}' for a in JE for l in LEADS]
PAARE = [('II', 'III'), ('III', 'aVF'), ('II', 'aVF'), ('I', 'aVL'), ('I', 'V5'), ('I', 'V6'), ('aVL', 'V5'), ('aVL', 'V6'),
         ('V5', 'V6'), ('V1', 'V2'), ('V2', 'V3'), ('V3', 'V4'), ('V4', 'V5')]

c = dict(np.load(DATEN + '/ptbxl_cache.npz'))
db = pd.read_csv(P + '/ptbxl_database.csv', index_col='ecg_id').loc[c['ecg_id']]
codes = db.scp_codes.apply(ast.literal_eval).values
s = pd.read_csv(P + '/scp_statements.csv', index_col=0)
MI = set(s[s.diagnostic_class == 'MI'].index); INJ = {x for x in MI if x.startswith('INJ')}
f = pd.read_csv(DATEN + '/12sl_features.csv', usecols=['ecg_id'] + MESS2).set_index('ecg_id').reindex(c['ecg_id'])
M2 = f[MESS2].values.astype(np.float32)
st = np.nan_to_num(f[[f'ST_Amp_{l}' for l in LEADS]].values)
th = np.array([0.15 if l in ('V2', 'V3') else 0.1 for l in LEADS])
stemi = np.array([any(h[LEADS.index(a)] and h[LEADS.index(b)] for a, b in PAARE) for h in st >= th])
Y = c['Y'].copy()
for i, k in enumerate(codes):
    ks = set(k)
    if ks & INJ or (stemi[i] and ks & MI): Y[i] = 1
    elif ks & MI: Y[i] = 2
np.savez(DATEN + '/ptbxl_cache_v2.npz', X=c['X'], Y=Y, M=M2, fold=c['fold'], ecg_id=c['ecg_id'])
print('Klassen v1', np.bincount(c['Y']), '-> v2', np.bincount(Y))
mu, sd = np.nanmean(M2, 0), np.nanstd(M2, 0)
np.savez(DATEN + '/mess2_norm.npz', mu=mu, sd=sd, namen=np.array(MESS2))
for n, a, b in list(zip(MESS2, mu, sd))[:5] + [(MESS2[k], mu[k], sd[k]) for k in (5, 17, 29, 41, 53, 65)]:
    print(f'{n:22s} Mittel {a:9.3f}  Streuung {b:8.3f}')
