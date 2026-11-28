"""
Digitalisiert ein Mendeley-EKG (Gerät SE-3, Layout 4×2,5 s + 1 Rhythmusstreifen, 25 mm/s, 10 mm/mV)
in dasselbe Format, das das Modell aus PTB-XL lernt:
  segmente: (12, 250)  – jede Ableitung 2,5 s bei 100 Hz, aus ihrem Zeitfenster
  rhythmus: (1000,)    – 10 s bei 100 Hz
Nur dunkle, nicht rote Pixel zählen als Kurve (rote Markierungen im Datensatz werden ignoriert).
"""
import numpy as np
from PIL import Image

FS = 100
LEADS = ['I', 'II', 'III', 'aVR', 'aVL', 'aVF', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6']
# Layout (Pixel im Originalbild 2213×1572)
ZEILEN_Y = [464, 766, 1069, 1372]               # Grundlinien der 3 Ableitungszeilen + Rhythmusstreifen
SPALTEN_X = [150, 644, 1137, 1630, 2123]         # Spaltengrenzen (je 2,5 s)
LAYOUT = [['I', 'aVR', 'V1', 'V4'], ['II', 'aVL', 'V2', 'V5'], ['III', 'aVF', 'V3', 'V6']]
PX_MM = 7.9
SKIP_S = 0.28                                    # Beschriftung am Spaltenanfang ausblenden
FENSTER = 175                                    # ± Pixel um die Grundlinie


def _maske(rgb):
    r, g, b = [rgb[..., i].astype(np.float32) for i in range(3)]
    return ((0.299 * r + 0.587 * g + 0.114 * b) < 135) & ((r - (g + b) / 2) < 35)


def _verfolge(maske, y_start):
    """Spaltenweise Kurve verfolgen (wie in der App): Lauf nahe der vorigen Position,
    bei langen senkrechten Läufen den Punkt weiter weg von der Grundlinie."""
    H, W = maske.shape
    ys, vor = np.full(W, np.nan), y_start
    laeufe_alle = []
    for c in range(W):
        idx = np.flatnonzero(maske[:, c])
        if not len(idx):
            laeufe_alle.append(None); continue
        laeufe = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
        best = min(laeufe, key=lambda l: max(0, l[0] - vor, vor - l[-1]))
        laeufe_alle.append((best[0], best[-1])); vor = (best[0] + best[-1]) / 2
    mitten = [(a + b) / 2 for x in laeufe_alle if x for a, b in [x]]
    basis = np.median(mitten) if mitten else y_start
    for c, x in enumerate(laeufe_alle):
        if x:
            a, b = x
            ys[c] = (a if abs(a - basis) > abs(b - basis) else b) if b - a > 3 else (a + b) / 2
    ok = ~np.isnan(ys)
    if ok.sum() < 5:
        return np.zeros(W), 0.0, basis
    ys = np.interp(np.arange(W), np.flatnonzero(ok), ys[ok])
    return ys, ok.mean(), basis


def _abschnitt(rgb, y0, x0, x1, n_samples):
    m = _maske(rgb[y0 - FENSTER:y0 + FENSTER, x0:x1])
    ys, abdeckung, _ = _verfolge(m, FENSTER)
    mv = (FENSTER - ys) / (PX_MM * 10)                       # Grundlinie = Zeilenmitte
    t_px = np.arange(len(mv)) / (PX_MM * 25)
    t = np.arange(n_samples) / FS
    sig = np.interp(t, t_px, mv, right=mv[-1])
    k = int(SKIP_S * FS)
    sig[:k] = sig[k]                                         # Beschriftung → flach (wie im Training)
    sig = sig - np.median(sig)
    return sig.astype(np.float32), abdeckung


ORIGINAL_GROESSE = (2213, 1572)


def layout_pruefen(bild):
    """Grobe Prüfung, ob das Bild dem bekannten Ausdruck-Layout entspricht (Seitenverhältnis + Eichzacken links)."""
    w, h = bild.size
    if abs(w / h - ORIGINAL_GROESSE[0] / ORIGINAL_GROESSE[1]) > 0.04:
        return False, f'Seitenverhältnis {w / h:.2f} passt nicht zum bekannten Ausdruck ({ORIGINAL_GROESSE[0] / ORIGINAL_GROESSE[1]:.2f})'
    rgb = np.asarray(bild.convert('RGB').resize(ORIGINAL_GROESSE))
    # Eichzacken (10 mm hoch) links vor jeder Zeile: dunkle senkrechte Striche im Bereich x 95–135
    treffer = 0
    for y in ZEILEN_Y:
        m = _maske(rgb[y - 90:y + 10, 90:140])
        treffer += m.any(1).sum() > 60
    if treffer < 3:
        return False, 'Eichzacken an den erwarteten Stellen nicht gefunden'
    return True, ''


def digitalisiere_bild(bild):
    """Bild (PIL) in beliebiger Größe → auf Originalgröße bringen und digitalisieren (nur im Arbeitsspeicher)."""
    return _digitalisiere_rgb(np.asarray(bild.convert('RGB').resize(ORIGINAL_GROESSE, Image.BILINEAR)))


def digitalisiere(pfad):
    return _digitalisiere_rgb(np.asarray(Image.open(pfad).convert('RGB')))


def _digitalisiere_rgb(rgb):
    seg = np.zeros((12, int(2.5 * FS)), np.float32)
    abd = []
    for zi, zeile in enumerate(LAYOUT):
        for si, lead in enumerate(zeile):
            s, a = _abschnitt(rgb, ZEILEN_Y[zi], SPALTEN_X[si] + 10, SPALTEN_X[si + 1] - 10, int(2.5 * FS))
            seg[LEADS.index(lead)] = s; abd.append(a)
    rh, a = _abschnitt(rgb, ZEILEN_Y[3], SPALTEN_X[0], SPALTEN_X[4], 10 * FS)
    abd.append(a)
    # Welche Ableitung ist der Rhythmusstreifen? Vergleich der ersten 2,5 s mit I/II/III
    k = int(SKIP_S * FS) + 2

    def bester(v):
        werte = []
        for lag in range(-12, 13):
            a, b = rh[k + lag:k + lag + 200], v[k:k + 200]
            if len(a) == len(b) and a.std() > 1e-4 and b.std() > 1e-4:
                werte.append(float(np.corrcoef(a, b)[0, 1]))
        return max(werte) if werte else 0.0
    kor = {l: bester(seg[LEADS.index(l)]) for l in ['I', 'II', 'III']}
    rh_lead = max(kor, key=kor.get)
    return seg, rh.astype(np.float32), {'abdeckung_min': round(float(min(abd)), 3), 'rhythmus_ableitung': rh_lead, 'korrelation': round(kor[rh_lead], 2)}
