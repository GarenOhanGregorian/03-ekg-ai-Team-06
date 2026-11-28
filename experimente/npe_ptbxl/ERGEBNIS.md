# NPE mit PTB-XL – Ergebnis der Nacht (28.11.2026)

> Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung. Experiment, nicht Teil der App.

## Kurzfassung

| Modell | je Bild (454) | je EKG (239) | 95 %-Bereich je EKG |
|---|---|---|---|
| **NPE-Ensemble (PTB-XL) + Entscheidungsschicht** | **86,1 %** | **88,3 %** | 83,6 – 91,8 % |
| NPE allein, nur PTB-XL (Null-Schuss) | 72,9 % | 66,5 % | |
| Sprach-KI-Ansatz der App (Team-Angabe) | ~68 % | – | |

Gemessen **einmal** auf 454 gesperrten Mendeley-Bildern (239 verschiedene EKGs), die beim Entwickeln nie benutzt wurden.
Ziel > 90 % ist **knapp nicht erreicht** (88,3 % je EKG, Obergrenze des Vertrauensbereichs 91,8 %). Es wurde danach nichts nachgebessert.

### Trefferquote je Klasse (je EKG)
| Klasse | richtig |
|---|---|
| normal | 61 / 69 (88 %) |
| akuter Infarkt | 12 / 15 (80 %) – nur 15 verschiedene EKGs, daher unsicher (55–93 %) |
| Zustand nach Infarkt | 36 / 42 (86 %) |
| abnormaler Herzschlag | 102 / 113 (90 %) |

## 1:1-Vergleich mit der App (Sprach-KI + originales REGELWERK) – Ampel, alle 454 gesperrten Bilder

Gleiche gesperrte Bilder, gleicher Weg wie die App (1600 px JPEG → `/api/analyse` → `public/index.html`-REGELWERK, in Node ausgeführt).
Wahrheit: normal → GRÜN, akuter Infarkt → ROT, Zustand nach Infarkt / abnormaler Herzschlag → GELB.
454 Bilder / 239 EKGs (69 normal, 15 akuter Infarkt, 42 Zustand nach Infarkt, 113 abnormaler Herzschlag).

| je EKG | **NPE** | Sprach-KI-App (mit Foto-Nachfrage, OFFEN = keine Entscheidung) | Sprach-KI-App (sofort entschieden) |
|---|---|---|---|
| **Ampel richtig** | **92,0 %** (95 %: 87,9–94,9) | 41,8 % (35,8–48,2) | 63,6 % (57,3–69,4) |
| je Bild | 88,5 % | 39,0 % | 63,7 % |
| GRÜN erkannt | **61/69 (88 %)** | 0/69 (0 %) | 52/69 (75 %) |
| GELB erkannt | **147/155 (95 %)** | 90/155 (58 %) | 90/155 (58 %) |
| ROT erkannt | **12/15 (80 %)** | 10/15 (67 %) | 10/15 (67 %) |
| **ROT übersehen** | **3/15** | 5/15 | 5/15 |
| **Fehlalarm ROT** | **2/224** | 37/224 | 37/224 |
| GELB als GRÜN unterschätzt | 7/155 | 0/155 | 32/155 |
| keine Entscheidung (OFFEN, Bilder) | 0 | 172 | 0 |

Je Mendeley-Klasse (Ampel richtig, je EKG): NPE normal 61/69, akuter Infarkt 12/15, Zustand nach Infarkt 38/42, abnormaler Herzschlag 109/113 ·
Sprach-KI (sofort) 52/69, 10/15, 19/42, 71/113.

McNemar (gepaart, je EKG): nur NPE richtig 124 vs. nur Sprach-KI richtig 4 (mit Nachfrage), **p ≈ 6·10⁻³²**; 78 vs. 10 (sofort entschieden), **p ≈ 3·10⁻¹⁴**.

**Lesart:** Die App mit Foto-Nachfrage gibt bei normalen EKGs nie GRÜN – fast immer meldet die KI etwas als fehlend/unsicher, die Ampel bleibt OFFEN.
Sofort entschieden unterschätzt sie häufiger GELB (32-mal GRÜN) und hat 37 Fehlalarme ROT. Das NPE ist in allen Ampelfarben besser, übersieht aber ebenfalls 3 von 15 akuten Infarkten.

## Gegenprobe auf allen 928 Mendeley-Bildern (491 EKGs)

Zusätzlich alle 474 Entwicklungsbilder durch die App geschickt. Damit das NPE dort fair bleibt, wurde jedes Entwicklungsbild von einer Entscheidungsschicht bewertet,
die dieses EKG beim Lernen nicht gesehen hat (5-fache Kreuzvalidierung nach EKG, `npe_alle.py`). Die 454 gesperrten Bilder wie oben. Auswertung: `vergleich_alle.py` → `vergleich_ampel_alle.json`.
491 EKGs: 142 normal, 30 akuter Infarkt, 86 Zustand nach Infarkt, 233 abnormaler Herzschlag.

| je EKG | **NPE** | Sprach-KI-App (mit Foto-Nachfrage) | Sprach-KI-App (sofort entschieden) |
|---|---|---|---|
| **Ampel richtig** | **91,5 %** (95 %: 88,6–93,6) | 39,3 % (35,1–43,7) | 60,5 % (56,1–64,7) |
| je Bild | 87,2 % | 39,6 % | 63,7 % |
| GRÜN erkannt | **130/142 (92 %)** | 0/142 | 104/142 (73 %) |
| GELB erkannt | **297/319 (93 %)** | 172/319 (54 %) | 172/319 (54 %) |
| ROT erkannt | **22/30 (73 %)** | 21/30 (70 %) | 21/30 (70 %) |
| **ROT übersehen** | 8/30 | 9/30 | 9/30 |
| **Fehlalarm ROT** | **8/461** | 86/461 | 86/461 |
| GELB als GRÜN unterschätzt | 16/319 | 0/319 | 69/319 |
| keine Entscheidung (OFFEN, Bilder) | 0 | 330 | 0 |

Je Mendeley-Klasse (je EKG): NPE normal 130/142, akuter Infarkt 22/30, Zustand nach Infarkt 77/86, abnormaler Herzschlag 220/233 ·
Sprach-KI (sofort) 104/142, 21/30, 36/86, 136/233.

McNemar je EKG: 268 vs. 12 (mit Nachfrage), **p ≈ 4·10⁻⁶⁴**; 172 vs. 20 (sofort entschieden), **p ≈ 2·10⁻³¹**.

**Lesart:** Das Bild der 454 gesperrten Bilder bestätigt sich auf allen Daten (91,5 % statt 92,0 %). Beim akuten Infarkt ist das NPE aber **kaum besser** als die Sprach-KI
(22 vs. 21 von 30) – der Vorsprung kommt von GRÜN, GELB und den viel selteneren Fehlalarmen. Entwicklungsbilder per Kreuzvalidierung sind etwas weniger streng als die gesperrten Bilder.

## Wichtige Befunde unterwegs

1. **Der Mendeley-Datensatz hat massenhaft Doppelungen.** 928 Bilder = nur **491 verschiedene EKGs**. Die 239 Infarkt-Bilder sind nur **30 EKGs, jedes 8-mal**.
   → Aufteilung strikt **nach EKG**. Bei zufälliger Aufteilung nach Bild würde man Auswendiglernen messen (veröffentlichte > 95 %-Werte auf diesem Datensatz sind vermutlich dadurch geschönt).
2. **PTB-XL-Diagnose „akut“ passt nicht zu Mendeley-STEMIs.** Nur 5,8 % der PTB-XL-„Injury“-EKGs erfüllen STEMI-Kriterien. Lösung: akuter Infarkt in PTB-XL **nach EKG-Definition** (Infarkt-Code + STEMI-Kriterien laut gemessener ST-Hebung) neu zugeordnet → Null-Schuss-Erkennung akuter Infarkte von 0 % auf 87 %.
3. **Das NPE misst medizinisch sinnvoll.** Ohne ein einziges Mendeley-Training erkennt der ST-Messwert-Teil die STEMI-Kriterien bei 67 % der Mendeley-Infarkte, aber nur bei 1–5 % der anderen Klassen.
4. **„Abnormaler Herzschlag“ bei Mendeley ist vor allem Tachykardie** (Median 105/min vs. 75/min normal), kaum Unregelmäßigkeit.
5. **Ein Teil der Labels ist am EKG nicht nachvollziehbar** (Patientengruppe statt EKG-Befund). Beispiele aus der Entwicklung: HB_099 sieht normal aus; HB_033 zeigt ein Bild wie ein alter Vorderwandinfarkt. Das begrenzt jede erreichbare Genauigkeit.

## Aufbau (alles lokal)

```
Foto ─► Digitalisierung (12 Abl. à 2,5 s + Rhythmus 10 s, nur dunkle Kurve, rote Markierungen ignoriert)
     ─► NPE (3 Netze, nur PTB-XL): Posterior über Klasse + 77 Messwerte mit Unsicherheit
            (HF, PQ, QRS, QTc, Achse; je Ableitung Q-Dauer, Q-, R-, S-, T-, ST-Amplitude)
     ─► Kriterien aus spec.md (STEMI, Q ≥ 40 ms, T-Negativierung, R-Progression) + Rhythmus-Merkmale
     ─► Entscheidungsschicht (logistische Regression, auf 252 Entwicklungs-EKGs gelernt)
```

- **PTB-XL** (PhysioNet, CC BY 4.0): 15.992 EKGs den 4 Klassen zugeordnet, mit dem Gerätefilter der Mendeley-Ausdrucke (0,67–25 Hz) und foto-typischen Störungen ins Mendeley-Layout gebracht. App-Beispielbilder (ecg_id 2, 3, 4) ausgeschlossen.
- **PTB-XL+** (12SL-Messwerte) als Ziel für die Messwert-Posterioren.
- Daten liegen außerhalb von OneDrive: `C:\Users\garen\ekg_ptbxl_daten` (≈ 3 GB).

## Was verworfen wurde (Kreuzvalidierung auf Entwicklung, je Bild / je EKG)
| Variante | Ergebnis |
|---|---|
| v1 (PTB-XL-Labels unverändert) + Feinabstimmung | 60 % / 69 % |
| v1 + Entscheidungsschicht | 81 % / 81 % |
| v2 + Feinabstimmung des ganzen Netzes | 74 % / 72 % (überangepasst) |
| **v2 Ensemble + Entscheidungsschicht + Rhythmus (gewählt)** | **82 % / 86 %** |

## Grenzen
- Mendeley-Labels sind grob und teils am EKG nicht erkennbar; nur 30 verschiedene akute Infarkte insgesamt.
- Alle Bilder stammen von einem Gerät/Layout – auf Handyfotos anderer Geräte ungetestet.
- Die Entscheidungsschicht ist auf Mendeley-Entwicklungsbilder abgestimmt; für andere Kliniken müsste sie neu kalibriert werden.
- Kein Medizinprodukt; Ergebnisse nicht ärztlich validiert.

## Nächste Schritte
1. Medizin-Team: die ~30 Fehlfälle der Validierung (`schlusstest_vorhersagen.csv`) ansehen – Label oder Modell falsch?
2. In die App: NPE lokal als Messer (statt Sprach-KI-Zahlen), REGELWERK entscheidet, Sprach-KI nur noch für Bildqualität.
3. Echte Handyfotos sammeln (Ausdruck abfotografieren) und Digitalisierung darauf prüfen.

## Dateien
`aufteilen.py` (Sperre nach EKG) · `mendeley_digital.py` · `ptbxl_daten*.py` · `modell.py` · `training_ptbxl.py` · `stufe2.py` · `stufe3*.py` · `rhythmus.py` · `schlusstest.py` → `schlusstest.json`, `schlusstest_vorhersagen.csv`
