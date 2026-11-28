"""
Aufbereitung einer Kurve für das NPE: drei Blöcke, die das Netz zusammen sieht.
  1. Autokorrelation (0 – 2,2 s)            → Rhythmus / Frequenz
  2. gemittelter Herzschlag (−0,45 … +0,75 s um die R-Zacke) → PQ, QRS, ST, T, QT
  3. RR-Statistik (Median, Streuung, Anzahl Schläge)
Alles klassische, nachvollziehbare Signalverarbeitung – gelernt wird erst danach.
"""
import numpy as np
from scipy.signal import find_peaks, butter, filtfilt
from simulator import FS, N

LAGS = int(2.2 * FS)
VOR, NACH = int(0.45 * FS), int(0.75 * FS)
T_LEN = VOR + NACH
_b, _a = butter(2, [5 / (FS / 2), 30 / (FS / 2)], btype='band')
DIM = LAGS // 2 + T_LEN + 3


def r_zacken(x):
    y = filtfilt(_b, _a, x)
    e = np.abs(np.gradient(y))
    e = np.convolve(e, np.ones(int(0.04 * FS)) / int(0.04 * FS), mode='same')
    if e.max() <= 0:
        return np.array([], int)
    pk, _ = find_peaks(e, distance=int(0.27 * FS), height=0.35 * np.percentile(e, 99.5))
    # auf das Maximum des Originalsignals in ±60 ms schieben (R-Spitze)
    w = int(0.06 * FS)
    return np.array([max(0, p - w) + int(np.argmax(np.abs(x[max(0, p - w):p + w] - np.median(x)))) for p in pk], int)


def merkmale(x):
    x = np.asarray(x, np.float64)
    x = x - np.median(x)
    # 1) Autokorrelation
    xc = x - x.mean()
    ac = np.correlate(xc, xc, mode='full')[N - 1:N - 1 + LAGS]
    ac = ac / (ac[0] + 1e-9)
    ac = ac.reshape(-1, 2).mean(1)
    # 2) gemittelter Schlag
    pk = r_zacken(x)
    pk = pk[(pk >= VOR) & (pk < N - NACH)]
    if len(pk):
        beats = np.stack([x[p - VOR:p + NACH] for p in pk])
        tpl = np.median(beats, 0)
        tpl = tpl - np.median(tpl[int(0.30 * FS):int(0.38 * FS)])  # grob: Strecke vor der R-Zacke als Nulllinie
    else:
        tpl = np.zeros(T_LEN)
    # 3) RR-Statistik
    allp = r_zacken(x)
    rr = np.diff(allp) / FS
    rr_med = np.median(rr) if len(rr) else 0.0
    rr_std = np.std(rr) / (rr_med + 1e-6) if len(rr) else 0.0
    return np.concatenate([ac, tpl, [rr_med, rr_std, len(allp) / 30.0]]).astype(np.float32)


def merkmale_batch(X):
    return np.stack([merkmale(x) for x in X])
