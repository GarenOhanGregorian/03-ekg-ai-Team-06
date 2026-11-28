"""
EKG-Simulator für den NPE-Mini-Test (Prototyp, nur Forschung – kein Medizinprodukt).

Erzeugt 10-Sekunden-Rhythmusstreifen (ungefähr Ableitung II) als Summe einfacher Wellen
(P, Q, R, S, ST-Strecke, T) mit BEKANNTEN Parametern. Dazu kommen Störungen, wie sie beim
Abfotografieren und Digitalisieren entstehen.

Gesuchte Parameter (theta):
  0 hf      Herzfrequenz            30 – 180 /min
  1 pq      PQ-Zeit (P-Beginn → QRS-Beginn)   100 – 320 ms
  2 qrs     QRS-Dauer               60 – 170 ms
  3 qtc     QTc nach Bazett         340 – 560 ms
  4 st      ST-Abweichung am J-Punkt  -3 – +4 mm (bei 10 mm/mV)
  5 t_amp   T-Amplitude             -0,5 – +0,8 mV (negativ = T-Negativierung)

Störgrößen (werden zufällig gezogen, aber nicht geschätzt):
  R-/P-Amplitude, Sinusarrhythmie, Rauschen, Grundlinienschwankung,
  Verstärkungsfehler ±15 %, Zeitachsenfehler ±3 % (Rasterfehler beim Digitalisieren),
  zufälliger Startzeitpunkt.
"""
import numpy as np

FS = 200          # Abtastrate in Hz (die lokale Digitalisierung wird darauf umgerechnet)
DAUER = 10.0      # Sekunden
N = int(FS * DAUER)
NAMEN = ['HF (/min)', 'PQ (ms)', 'QRS (ms)', 'QTc (ms)', 'ST (mm)', 'T-Amplitude (mV)']
UNTEN = np.array([30, 100, 60, 340, -3.0, -0.5])
OBEN = np.array([180, 320, 170, 560, 4.0, 0.8])


def prior_ziehen(n, rng):
    return UNTEN + (OBEN - UNTEN) * rng.random((n, 6))


def _gauss(t, mitte, sigma):
    return np.exp(-0.5 * ((t - mitte) / sigma) ** 2)


def ein_streifen(theta, rng, stoerung=1.0):
    """Ein Streifen (N Werte in mV). stoerung skaliert Rauschen/Artefakte (1 = wie im Training)."""
    hf, pq, qrs, qtc, st_mm, t_amp = theta
    rr = 60.0 / hf
    qt = qtc / 1000.0 * np.sqrt(rr)            # Bazett rückwärts: QT = QTc · √RR
    pq, qrs = pq / 1000.0, qrs / 1000.0
    st = st_mm / 10.0                          # mm → mV (10 mm/mV)

    # Störgrößen
    r_amp = rng.uniform(0.4, 2.0)
    p_amp = rng.uniform(0.05, 0.25)
    s_anteil = rng.uniform(0.05, 0.45)
    jitter = rng.uniform(0.0, 0.06)            # Sinusarrhythmie
    zeitfehler = 1 + rng.uniform(-0.03, 0.03) * stoerung
    gain = 1 + rng.uniform(-0.15, 0.15) * stoerung
    breit_form = rng.random() < 0.5            # Form bei breitem QRS (eher RSB- oder LSB-artig)

    t = np.arange(N) / FS * zeitfehler
    x = np.zeros(N)
    start = -rng.uniform(0, rr)                # zufällige Phase
    tr = start
    while tr < DAUER * zeitfehler + rr:
        rr_i = rr * (1 + rng.normal(0, jitter))
        on = tr - qrs * 0.45                   # QRS-Beginn (R-Spitze etwas nach der Mitte)
        # P-Welle: Dauer ~ 90 ms, beginnt PQ vor dem QRS-Beginn
        x += p_amp * _gauss(t, on - pq + 0.045, 0.018)
        # QRS: Q, R, S – Breite skaliert mit der QRS-Dauer
        x += -0.12 * r_amp * _gauss(t, on + 0.12 * qrs, qrs / 14)
        x += r_amp * _gauss(t, on + 0.45 * qrs, qrs / 9)
        x += -s_anteil * r_amp * _gauss(t, on + 0.78 * qrs, qrs / 11)
        if qrs > 0.12:                          # breiter QRS: verschliffene Zusatzwelle
            x += (0.35 if breit_form else -0.35) * r_amp * _gauss(t, on + 0.85 * qrs, qrs / 10)
        j = on + qrs
        # T-Welle asymmetrisch: langsamer Anstieg, schneller Abfall; T-Ende = QRS-Beginn + QT
        s_ab = rng.uniform(0.035, 0.055)
        t_ende = on + qt
        t_gipfel = t_ende - 2.3 * s_ab
        s_auf = max(0.02, min(0.09, (t_gipfel - j) / 2.2))
        links = t < t_gipfel
        tw = np.where(links, _gauss(t, t_gipfel, s_auf), _gauss(t, t_gipfel, s_ab))
        x += t_amp * tw
        # ST-Strecke: Plateau ab J-Punkt, geht in die T-Welle über und klingt danach ab
        ramp_an = 1 / (1 + np.exp(np.clip(-(t - j) / 0.006, -50, 50)))
        ramp_aus = 1 / (1 + np.exp(np.clip((t - (t_gipfel + 0.5 * s_ab)) / 0.02, -50, 50)))
        x += st * ramp_an * ramp_aus
        tr += rr_i

    # Artefakte
    w_amp = rng.uniform(0, 0.15) * stoerung
    w_f = rng.uniform(0.1, 0.5)
    x += w_amp * np.sin(2 * np.pi * w_f * t + rng.uniform(0, 6.3))
    x += rng.normal(0, rng.uniform(0.005, 0.06) * stoerung, N)
    return (x * gain).astype(np.float32)


def simuliere(theta, rng, stoerung=1.0):
    return np.stack([ein_streifen(th, rng, stoerung) for th in theta])
