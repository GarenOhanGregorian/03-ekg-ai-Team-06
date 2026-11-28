"""
Digitalisiert den Rhythmusstreifen eines EKG-Bildes – dieselbe Idee wie in der App (public/index.html):
rötliches Raster → Pixel pro mm, dunkle Kurve spaltenweise verfolgen, in mV und Sekunden umrechnen,
dann auf 200 Hz / 10 s bringen (Eingabeformat des NPE).
"""
import numpy as np
from PIL import Image
from simulator import FS, N


def _periode(profil):
    p = profil - profil.mean()
    n = len(p)
    ac = np.array([np.dot(p[:n - l], p[l:]) / (n - l) for l in range(0, 261)])
    ac = ac / (ac[0] + 1e-9)
    spitzen = [l for l in range(3, 259) if ac[l] > ac[l - 1] and ac[l] >= ac[l + 1] and ac[l] > 0.05]
    if not spitzen:
        return None
    p1 = spitzen[0]
    nah = [l for l in spitzen if abs(l - 5 * p1) <= max(2, 0.06 * 5 * p1)]
    return (max(nah, key=lambda l: ac[l]) / 5) if (p1 < 14 and nah) else (p1 if p1 < 14 else p1 / 5)


def px_pro_mm(rgb):
    r, g, b = [rgb[..., i].astype(float) for i in range(3)]
    raster = (r > 110) & (r - (g + b) / 2 > 12)
    kandidaten = [_periode(raster.sum(0)), _periode(raster.sum(1))]
    kandidaten = [k for k in kandidaten if k]
    return float(np.mean(kandidaten)) if kandidaten else None


def digitalisiere(pfad, box, pxmm=None):
    """box = (x0, y0, x1, y1) in Bildpixeln um den Rhythmusstreifen."""
    rgb = np.asarray(Image.open(pfad).convert('RGB'))
    if pxmm is None:
        pxmm = px_pro_mm(rgb)
    x0, y0, x1, y1 = box
    a = rgb[y0:y1, x0:x1].astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hell = 0.299 * r + 0.587 * g + 0.114 * b
    dunkel = (hell < 125) & (r - (g + b) / 2 < 35)
    H, W = dunkel.shape
    ys, vorher = [], H / 2
    for c in range(W):
        idx = np.flatnonzero(dunkel[:, c])
        if not len(idx):
            ys.append(np.nan); continue
        laeufe = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
        best = min(laeufe, key=lambda l: max(0, l[0] - vorher, vorher - l[-1]))
        ys.append((best[0], best[-1])); vorher = (best[0] + best[-1]) / 2
    mitten = np.array([(v[0] + v[1]) / 2 for v in ys if not (isinstance(v, float))])
    basis = np.median(mitten)
    y = np.array([np.nan if isinstance(v, float) else
                  (v[0] if abs(v[0] - basis) > abs(v[1] - basis) else v[1]) if v[1] - v[0] > 3 else (v[0] + v[1]) / 2
                  for v in ys])
    ok = ~np.isnan(y)
    y = np.interp(np.arange(W), np.flatnonzero(ok), y[ok])
    mv = (basis - y) / (pxmm * 10)                     # 10 mm/mV
    t = np.arange(W) / (pxmm * 25)                      # 25 mm/s
    tt = np.arange(N) / FS
    sig = np.interp(tt, t, mv, right=mv[-1])
    return sig.astype(np.float32), {'px_pro_mm': round(pxmm, 2), 'dauer_s': round(float(t[-1]), 2), 'abdeckung': round(float(ok.mean()), 3)}
