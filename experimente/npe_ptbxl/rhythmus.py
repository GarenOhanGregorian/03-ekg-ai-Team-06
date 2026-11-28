"""
Klassische Rhythmus-Merkmale aus dem 10-s-Rhythmusstreifen (100 Hz) – nachvollziehbar, ohne Lernen.
  HF, RR-Variationskoeffizient, max/min-RR, Anteil vorzeitiger Schläge (RR < 85 % des Medians),
  Anteil Pausen (RR > 120 %), Form-Ausreißer (Korrelation zum Median-Schlag < 0,8 → Extrasystolen-Verdacht),
  QRS-Breite-Proxy, Vorhof-Aktivität vor QRS (P-Wellen-Proxy)
"""
import numpy as np
from scipy.signal import butter, filtfilt, find_peaks

FS = 100
_b, _a = butter(2, [5 / 50, 25 / 50], btype='band')


def r_zacken(x):
    y = filtfilt(_b, _a, x)
    e = np.convolve(np.abs(np.gradient(y)), np.ones(4) / 4, mode='same')
    e[:30] = 0  # flacher Beschriftungsbereich
    if e.max() <= 0:
        return np.array([], int)
    pk, _ = find_peaks(e, distance=int(0.25 * FS), height=0.3 * np.percentile(e, 99))
    return pk


def merkmale(x):
    pk = r_zacken(x)
    if len(pk) < 3:
        return np.array([0, 0, 1, 0, 0, 0, 0, 0, 0, len(pk)], np.float32)
    rr = np.diff(pk) / FS
    med = np.median(rr)
    hf = 60 / med
    cv = rr.std() / rr.mean()
    vorzeitig = np.mean(rr < 0.85 * med)
    pause = np.mean(rr > 1.2 * med)
    # Schlagform
    w0, w1 = int(0.15 * FS), int(0.25 * FS)
    beats = np.stack([x[p - w0:p + w1] for p in pk if p - w0 >= 0 and p + w1 <= len(x)]) if len(pk) else np.zeros((0, w0 + w1))
    if len(beats) >= 3:
        tpl = np.median(beats, 0)
        kor = np.array([np.corrcoef(b, tpl)[0, 1] if b.std() > 1e-4 and tpl.std() > 1e-4 else 1 for b in beats])
        ausreisser = np.mean(kor < 0.8)
        kor_min = kor.min()
        # QRS-Breite-Proxy: Zeit, in der |Ableitung| des Templates > 30 % des Maximums
        d = np.abs(np.gradient(tpl)); qrs = (d > 0.3 * d.max()).sum() / FS * 1000
        # P-Wellen-Proxy: Energie 120–250 ms vor R im Template relativ zur Grundlinie
        p_e = np.ptp(tpl[max(0, w0 - int(0.25 * FS)):w0 - int(0.08 * FS)]) if w0 - int(0.08 * FS) > 0 else 0
    else:
        ausreisser, kor_min, qrs, p_e = 0, 1, 0, 0
    return np.array([hf, cv, rr.max() / rr.min(), vorzeitig, pause, ausreisser, kor_min, qrs, p_e, len(pk)], np.float32)


def merkmale_batch(R):
    return np.stack([merkmale(r.astype(np.float64)) for r in R])
