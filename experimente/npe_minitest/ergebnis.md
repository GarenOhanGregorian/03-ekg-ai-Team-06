# NPE-Mini-Test – Ergebnis (28.11.2026)

> Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung. Experiment, nicht Teil der App.

## Aufbau
- **Simulator** (`simulator.py`): 10-s-Rhythmusstreifen (≈ Ableitung II) aus P/Q/R/S/ST/T mit bekannten Werten:
  HF 30–180/min, PQ 100–320 ms, QRS 60–170 ms, QTc 340–560 ms, ST −3…+4 mm, T −0,5…+0,8 mV.
  Störungen: Rauschen, Grundlinie, Verstärkung ±15 %, Zeitachse ±3 %, Sinusarrhythmie.
- **Merkmale** (`merkmale.py`): Autokorrelation + gemittelter Herzschlag + RR-Statistik.
- **NPE** (`trainieren.py`, Bibliothek `sbi`, MAF + kleines CNN): 50.000 Simulationen, 41 Epochen, ~6 min.
- **Vergleich** (`vergleich.py`): dieselben Bilder an NPE (lokal digitalisiert) und Sprach-KI (über die App).

## 1. Frische Simulationen (1.500 Kurven)

| Größe | Fehler (MAE) | 90 %-Bereich enthält Wahrheit | ··· bei doppelter Störung |
|---|---|---|---|
| Herzfrequenz | 1,9 /min | 88 % | MAE 3,6 · 63 % |
| PQ | 11 ms | 91 % | 19 ms · 81 % |
| QRS | 2,5 ms | 90 % | 4,6 ms · 70 % |
| QTc | 14 ms | 85 % | 21 ms · 77 % |
| ST | 0,46 mm | 87 % | 0,63 mm · 72 % |
| T-Amplitude | 0,05 mV | 86 % | 0,09 mV · 68 % |

Regel-Entscheidungen aus dem NPE-Median (wie im REGELWERK): 92–99 % richtig (z. B. QRS ≥ 120: 98 %, ST-Hebung ≥ 1 mm: 92 %, QTc > 460: 93 %).

## 2. NPE vs. Sprach-KI auf 8 gezeichneten Simulationen (Wahrheit bekannt)

| Größe | NPE MAE (Antworten) | Sprach-KI MAE (Antworten) |
|---|---|---|
| Herzfrequenz | 2,3 /min (8/8) | 1,9 /min (8/8) |
| PQ | 10 ms (8/8) | 11 ms (**2/8**) |
| QRS | **2,6 ms** (8/8) | **27,5 ms** (7/8) – breite QRS (145–151 ms) als 70–110 ms gelesen |
| QTc | **17 ms** (8/8) | **43 ms** (**3/8**) |
| ST | 0,59 mm (8/8) | 0,86 mm (5/8) |

## 3. Echte Bilder

| Bild | Gerät HF | NPE HF [90 %] | Sprach-KI HF | Bemerkung |
|---|---|---|---|---|
| Fall01 | 81 | 83 [79–87] | 83 | |
| Fall02 | 103 | 105 [101–108] | 103 | |
| Fall03 | 67 | 68 [65–70] | 64 | |
| Fall04 | 84 | 88 [85–91] | 83 | |
| Fall05 | 116 | 116 [95–143] | 118 | NPE meldet selbst große Unsicherheit |
| beispiel_01 | (Brady) | 46 [44–48] | 46 | |
| beispiel_02 | (SR) | 63 [61–65] | 64 | |
| beispiel_03 | (Brady, = 01 mit Notizen) | **163** ✗ | **30** ✗ | Digitalisierung durch Handschrift gestört (Raster 4,6 statt 7,8 px/mm) |
| beispiel_04 | (SR) | 70 [65–75] | **39** ✗ | |

Frequenz auf Fall01–05: mittlere Abweichung zum Gerät NPE 1,8 /min, Sprach-KI 1,7 /min – gleichauf.
Für PQ/QRS/QT/ST gibt es auf den echten Bildern keine Referenz. Auffällig: das NPE schätzt QRS auf echten Bildern 100–134 ms (Sprach-KI 80–90 ms) und meldet bei beispiel_04 ST +3 mm → Hinweis auf **Simulations-Realitäts-Lücke**.

## Fazit
1. **Auf Kurven, die dem Simulator ähneln, misst das NPE deutlich besser als die Sprach-KI** (QRS 10× genauer, QTc 2,5× genauer), antwortet immer und gibt ehrliche Unsicherheitsbereiche (≈ 90 % Abdeckung).
2. **Auf echten Bildern** ist die Frequenz gleich gut; bei Intervallen/ST zeigt sich, dass der einfache Simulator echte Kurvenformen und Digitalisierungsfehler (Strichdicke, Notizen) noch nicht gut genug abbildet.
3. Das NPE erkennt **nicht von selbst**, wenn die Digitalisierung kaputt ist (beispiel_03) – es braucht eine vorgeschaltete Qualitätsprüfung.

## Nächste Schritte (Vorschlag)
- Statt nur Simulator: mit **echten Signalen aus PTB-XL** (21.837 EKGs, frei verfügbar) trainieren, gerendert mit ECG-Image-Kit → echte Kurvenformen, echte Labels.
- Auf **12 Ableitungen** erweitern (nötig für Infarkt-Lokalisation und Klassen-Vergleich mit den 68 %).
- Digitalisierungs-Qualität als Eingang/Filter (z. B. erkanntes Raster, Abdeckung, Plausibilität).
- Hybrid in der App: NPE misst Intervalle/ST lokal, die Sprach-KI bleibt für Bildqualität/Muster, das REGELWERK entscheidet.
