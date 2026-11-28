"""
Liest PTB-XL (100 Hz) ein, filtert wie das Mendeley-Gerät (0,67–25 Hz), ordnet den 4 Mendeley-Klassen zu
und speichert alles kompakt: ptbxl_cache.npz (außerhalb von OneDrive).
Klassen (medizinische Zuordnung, siehe Erklärung im Ergebnisbericht):
  0 normal, 1 myokardinfarkt (akut: INJ* oder ST-Hebung mit MI-Code), 2 zustand_nach_myokardinfarkt (MI-Code ohne INJ*),
  3 abnormaler_herzschlag (Rhythmusstörung oder Extrasystolen, ohne MI)
Messwerte (PTB-XL+ / GE 12SL): HF, PR, QRS, QTc, Achse, ST-Amplitude in 12 Ableitungen.
"""
import os, ast
import numpy as np, pandas as pd
from scipy.signal import butter, filtfilt

DATEN = 'C:/Users/garen/ekg_ptbxl_daten'
P = DATEN + '/ptb-xl-a-large-publicly-available-electrocardiography-dataset-1.0.3'
LEADS = ['I', 'II', 'III', 'aVR', 'aVL', 'aVF', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6']
KLASSEN = ['normal', 'myokardinfarkt', 'zustand_nach_myokardinfarkt', 'abnormaler_herzschlag']
MESS = ['HR_Ventr_Global', 'PR_Int_Global', 'QRS_Dur_Global', 'QT_IntBazett_Global', 'R_AxisFrontal_Global'] + [f'ST_Amp_{l}' for l in LEADS]
BEISPIELBILDER = {2, 3, 4}  # ecg_id der App-Beispielbilder → nie im Training


def lese_wfdb(basis):
    """Minimaler WFDB-Leser (Format 16), ohne Zusatzpaket."""
    zeilen = open(basis + '.hea').read().strip().split('\n')
    n_sig = int(zeilen[0].split()[1])
    gains, nullen = [], []
    for z in zeilen[1:1 + n_sig]:
        teile = z.split()
        g = teile[2].split('/')[0]
        gain, base = (float(g.split('(')[0]), float(g.split('(')[1].rstrip(')'))) if '(' in g else (float(g), 0.0)
        gains.append(gain); nullen.append(base)
    roh = np.fromfile(basis + '.dat', dtype='<i2').reshape(-1, n_sig)
    return ((roh - np.array(nullen)) / np.array(gains)).T.astype(np.float32)


def klasse(codes, s):
    MI = set(s[s.diagnostic_class == 'MI'].index)
    INJ = {c for c in MI if c.startswith('INJ')}
    RH = {'AFIB', 'AFLT', 'STACH', 'SBRAD', 'SVTAC', 'PSVT', 'BIGU', 'TRIGU', 'PACE', 'SVARR'}
    k = set(codes)
    if k & INJ or ('STE_' in k and k & MI): return 1
    if k & (MI - INJ): return 2
    if k & RH or k & {'PVC', 'PAC'}: return 3
    if codes.get('NORM', 0) >= 80 and k <= {'NORM', 'SR', 'SARRH'}: return 0
    return -1


if __name__ == '__main__':
    db = pd.read_csv(P + '/ptbxl_database.csv', index_col='ecg_id')
    db.scp_codes = db.scp_codes.apply(ast.literal_eval)
    s = pd.read_csv(P + '/scp_statements.csv', index_col=0)
    db['k'] = db.scp_codes.apply(lambda c: klasse(c, s))
    db = db[(db.k >= 0) & (~db.index.isin(BEISPIELBILDER))]
    f = pd.read_csv(DATEN + '/12sl_features.csv', usecols=['ecg_id'] + MESS).set_index('ecg_id')
    b, a = butter(2, [0.67 / 50, 25 / 50], btype='band')
    X = np.zeros((len(db), 12, 1000), np.float16)
    Y = db.k.values.astype(np.int64)
    M = np.full((len(db), len(MESS)), np.nan, np.float32)
    for i, (eid, r) in enumerate(db.iterrows()):
        sig = lese_wfdb(P + '/' + r.filename_lr)
        sig = filtfilt(b, a, sig, axis=1)
        X[i] = np.clip(sig[:, :1000], -8, 8)
        if eid in f.index:
            M[i] = f.loc[eid, MESS].values.astype(np.float32)
        if i % 3000 == 0:
            print(i, '/', len(db), flush=True)
    # ST_Amp liegt in PTB-XL+ bereits in mV vor
    np.savez(DATEN + '/ptbxl_cache.npz', X=X, Y=Y, M=M, fold=db.strat_fold.values, ecg_id=db.index.values)
    print('fertig:', X.shape, 'Klassen', np.bincount(Y), 'Messwerte vorhanden', np.round((~np.isnan(M)).mean(0), 2))
