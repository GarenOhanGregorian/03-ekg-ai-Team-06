"""Zeichnet einen Streifen auf EKG-Papier (für den Vergleich mit der Sprach-KI)."""
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from simulator import FS, N


def zeichne(sig, pfad):
    """Streifen auf EKG-Papier: 25 mm/s, 10 mm/mV, ~8 Pixel pro mm."""
    b_mm, h_mm = 265, 45
    fig = plt.figure(figsize=(b_mm / 25.4, h_mm / 25.4), dpi=203)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, b_mm); ax.set_ylim(0, h_mm); ax.axis('off')
    for m in range(0, b_mm + 1):
        ax.axvline(m, color='#f4b8b8' if m % 5 else '#e57373', lw=0.3 if m % 5 else 0.6)
    for m in range(0, h_mm + 1):
        ax.axhline(m, color='#f4b8b8' if m % 5 else '#e57373', lw=0.3 if m % 5 else 0.6)
    y0 = 22
    ax.plot([2, 4, 4, 9, 9, 11], [y0, y0, y0 + 10, y0 + 10, y0, y0], 'k', lw=1.0)   # Eichzacke 1 mV
    t_mm = 13 + np.arange(N) / FS * 25
    ax.plot(t_mm, y0 + sig * 10, 'k', lw=0.8)
    ax.text(14, 4, 'II', fontsize=9); ax.text(60, 2, '25 mm/s   10 mm/mV', fontsize=6)
    fig.savefig(pfad); plt.close(fig)
