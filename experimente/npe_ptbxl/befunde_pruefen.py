"""
Kann das NPE einzelne Befunde erkennen? Prüfung auf PTB-XL Fold 10 (nie trainiert), im Mendeley-Format mit Foto-Störungen.
 1) Messwerte gegen die 12SL-Gerätemessung (PTB-XL+)
 2) Befunde, abgeleitet aus den NPE-Messwerten mit den Kriterien aus spec.md, gegen ärztliche SCP-Codes
"""
import os, sys, ast, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, torch
from modell import ptbxl_zu_mendeley
from stufe3 import netz_laden, L, PAARE, TH, DATEN, ORDNER
from ptbxl_daten import P as PFAD

torch.set_num_threads(16)
d = np.load(DATEN + '/ptbxl_cache_v2.npz')
nn_ = np.load(DATEN + '/mess2_norm.npz'); mu0, sd0, namen = nn_['mu'], np.maximum(nn_['sd'], 1e-3), list(nn_['namen'])
te = np.flatnonzero(d['fold'] == 10)
netze = [netz_laden(p, 77) for p in sorted(glob.glob(DATEN + '/npe_ptbxl_v2_s*.pt'))]

W = []
with torch.no_grad():
    for i in range(0, len(te), 400):
        b = te[i:i + 400]
        s, r = ptbxl_zu_mendeley(torch.from_numpy(d['X'][b].astype(np.float32)), np.random.default_rng(5), True)
        W.append(np.mean([n(s, r)[1].numpy() for n in netze], 0) * sd0 + mu0)
W = np.concatenate(W); M = d['M'][te]
idx = {n: i for i, n in enumerate(namen)}

# 1) Messwerte
mess = {}
for n, einheit in [('HR_Ventr_Global', '/min'), ('PR_Int_Global', 'ms'), ('QRS_Dur_Global', 'ms'), ('QT_IntBazett_Global', 'ms'),
                   ('R_AxisFrontal_Global', '°'), ('ST_Amp_V2', 'mV'), ('ST_Amp_II', 'mV'), ('Q_Dur_III', 'ms'), ('T_Amp_V4', 'mV')]:
    k = idx[n]; ok = ~np.isnan(M[:, k])
    mess[n] = {'MAE': round(float(np.abs(W[ok, k] - M[ok, k]).mean()), 3), 'Einheit': einheit,
               'Korrelation': round(float(np.corrcoef(W[ok, k], M[ok, k])[0, 1]), 3)}

# 2) Befunde aus Messwerten (Kriterien wie spec.md) vs. ärztliche Codes
db = pd.read_csv(PFAD + '/ptbxl_database.csv', index_col='ecg_id').loc[d['ecg_id'][te]]
codes = db.scp_codes.apply(ast.literal_eval).values
hat = lambda *c: np.array([any(x in k for x in c) for k in codes])  # Code vorhanden (Rhythmus-Codes haben in PTB-XL Wahrscheinlichkeit 0)
def auswerten(W):
  g = lambda a: W[:, [idx[f'{a}_{l}'] for l in L]]
  st, qd = g('ST_Amp'), g('Q_Dur')
  def gruppe(maske, leads):
    j = [L.index(l) for l in leads]
    return np.array([sum(m[a] and m[b] for a in j for b in j if a < b) > 0 for m in maske])
  return {
    'AV-Block I° (PQ > 200 ms)': (W[:, idx['PR_Int_Global']] > 200, hat('1AVB')),
    'Schenkelblock komplett (QRS ≥ 120 ms)': (W[:, idx['QRS_Dur_Global']] >= 120, hat('CLBBB', 'CRBBB')),
    'Tachykardie (> 100/min)': (W[:, idx['HR_Ventr_Global']] > 100, hat('STACH')),
    'Bradykardie (< 60/min)': (W[:, idx['HR_Ventr_Global']] < 60, hat('SBRAD')),
    'Hinterwand-Infarkt (Q ≥ 40 ms in II/III/aVF)': (gruppe(qd >= 40, ['II', 'III', 'aVF']), hat('IMI', 'ILMI', 'IPLMI', 'IPMI')),
    'Vorderwand-Infarkt (Q ≥ 40 ms in V1–V4)': (gruppe(qd >= 40, ['V1', 'V2', 'V3', 'V4']), hat('ASMI', 'AMI', 'ALMI')),
    'Linkstyp überdreht (Achse < −30°)': (W[:, idx['R_AxisFrontal_Global']] < -30, hat('LAFB')),
  }
erg_b = {}
geraet = auswerten(np.nan_to_num(M, nan=-999))
for name, (vor, wahr) in auswerten(W).items():
    def kenn(v):
        tp, fp, fn, tn = int((v & wahr).sum()), int((v & ~wahr).sum()), int((~v & wahr).sum()), int((~v & ~wahr).sum())
        return f'Sens {tp / max(1, tp + fn):.2f} / Spez {tn / max(1, tn + fp):.2f}'
    erg_b[name] = {'Fälle (ärztlich)': int(wahr.sum()), 'NPE': kenn(vor), 'Gerätemessung, gleiches Kriterium': kenn(geraet[name][0])}
erg = {'testteil': 'PTB-XL Fold 10', 'ekgs': len(te), 'messwerte': mess, 'befunde': erg_b}
json.dump(erg, open(os.path.join(ORDNER, 'befunde_pruefung.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(erg['befunde'], ensure_ascii=False, indent=1))
