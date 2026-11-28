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

## 1:1-Vergleich mit der App (Sprach-KI + originales REGELWERK) – Ampel

Gleiche gesperrte Bilder, gleicher Weg wie die App (1600 px JPEG → `/api/analyse` → `public/index.html`-REGELWERK, in Node ausgeführt).
Wahrheit: normal → GRÜN, akuter Infarkt → ROT, Zustand nach Infarkt / abnormaler Herzschlag → GELB.

**Abgebrochen nach 253 von 454 Bildern: API-Guthaben aufgebraucht** („credit balance is too low“).
Ausgewertet auf den 253 Bildern / 139 EKGs, die beide Ansätze bekommen haben
(Zusammensetzung je EKG: 113 abnormaler Herzschlag, 15 akuter Infarkt, 11 normal, **0 Zustand nach Infarkt** → nicht repräsentativ).

| | NPE | Sprach-KI (App, OFFEN = keine Entscheidung) | Sprach-KI (App, „ohne Nachfrage entschieden“) |
|---|---|---|---|
| Ampel richtig je Bild | **88,1 %** | 56,5 % | 63,2 % |
| Ampel richtig je EKG | **94,2 %** | 58,3 % | 64,8 % |
| akuter Infarkt als ROT (je EKG) | **12 / 15** | 10 / 15 | 10 / 15 |
| fälschlich ROT (je EKG) | **0 / 124** | 18 / 124 | 18 / 124 |
| OFFEN (Foto-Nachfrage) | – | 55 Bilder | – |

McNemar-Test (gepaart, gleiche Fälle), je EKG: nur NPE richtig 54 vs. nur Sprach-KI richtig 4, **p ≈ 3·10⁻¹²**
(„ohne Nachfrage“: 46 vs. 5, p ≈ 2·10⁻⁹). Der Unterschied ist damit statistisch sehr deutlich – auf diesem Teil der Daten.

Fortsetzen nach Aufladen des Guthabens: `python -I -X utf8 vergleich_sprachki.py` (macht nur die fehlenden 201 Bilder), dann `python -I -X utf8 vergleich_auswerten.py`.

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
