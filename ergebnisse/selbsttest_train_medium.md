# Selbsttest Phase 1 – Lauf „train_medium“

Stand: 27.11.2026, 20:18:02 · Modell laut .env · 323 Bilder

> Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung. Die Datensatz-Klassen sind grob (siehe daten/QUELLEN.md).

## Ampel je Klasse

| Klasse (Datensatz) | erwartet | ROT | GELB | GRÜN | GRAU | FEHLER | richtig |
|---|---|---|---|---|---|---|---|
| normal | GRÜN | 1 | 39 | 59 | 0 | 0 | 59/99 (60 %) |
| myokardinfarkt | ROT | 57 | 24 | 2 | 0 | 0 | 57/83 (69 %) |
| zustand_nach_myokardinfarkt | GELB | 20 | 33 | 7 | 0 | 0 | 33/60 (55 %) |
| abnormaler_herzschlag | GELB oder ROT | 12 | 59 | 9 | 1 | 0 | 71/81 (88 %) |

**Gesamt richtig:** 220/323 (68 %)

**Infarkte als ROT erkannt (Sensitivität):** 57/83

**Normale EKGs fälschlich ROT:** 1/99

## Alle Fälle

| Datei | Klasse | Ampel | richtig | Hauptbefund / Grund |
|---|---|---|---|---|
| abnormaler_herzschlag/HB_003.jpg | abnormaler_herzschlag | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| abnormaler_herzschlag/HB_007.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 109/min · überdrehter Rechtstyp |
| abnormaler_herzschlag/HB_012.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 107/min |
| abnormaler_herzschlag/HB_013.jpg | abnormaler_herzschlag | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| abnormaler_herzschlag/HB_018.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 111/min |
| abnormaler_herzschlag/HB_019.jpg | abnormaler_herzschlag | GELB | ja | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| abnormaler_herzschlag/HB_024.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 103/min |
| abnormaler_herzschlag/HB_026.jpg | abnormaler_herzschlag | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| abnormaler_herzschlag/HB_027.jpg | abnormaler_herzschlag | GELB | ja | ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen · überdrehter Linkstyp · Zeichen der Linksherzhypertrophie |
| abnormaler_herzschlag/HB_028.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 128/min · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · 3 Extrasystolen im Streifen |
| abnormaler_herzschlag/HB_029.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_033.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_038.jpg | abnormaler_herzschlag | ROT | ja | Tachykardie 154/min (> 150/min) |
| abnormaler_herzschlag/HB_039.jpg | abnormaler_herzschlag | GRAU | nein | Nur 1 von 12 Ableitungen auswertbar |
| abnormaler_herzschlag/HB_042.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 130/min · überdrehter Linkstyp · Zeichen der Linksherzhypertrophie |
| abnormaler_herzschlag/HB_044.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 111/min · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen |
| abnormaler_herzschlag/HB_045.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 113/min · QTc 467 ms verlängert |
| abnormaler_herzschlag/HB_046.jpg | abnormaler_herzschlag | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| abnormaler_herzschlag/HB_047.jpg | abnormaler_herzschlag | ROT | ja | Tachykardie 176/min (> 150/min) |
| abnormaler_herzschlag/HB_048.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 109/min |
| abnormaler_herzschlag/HB_054.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 107/min |
| abnormaler_herzschlag/HB_057.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_058.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 103/min · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| abnormaler_herzschlag/HB_065.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 136/min · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| abnormaler_herzschlag/HB_073.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 150/min |
| abnormaler_herzschlag/HB_075.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 133/min · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen |
| abnormaler_herzschlag/HB_076.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 122/min · QTc 471 ms verlängert |
| abnormaler_herzschlag/HB_082.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 102/min |
| abnormaler_herzschlag/HB_085.jpg | abnormaler_herzschlag | ROT | ja | Tachykardie 176/min (> 150/min) |
| abnormaler_herzschlag/HB_086.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 111/min |
| abnormaler_herzschlag/HB_087.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 125/min · QTc 462 ms verlängert |
| abnormaler_herzschlag/HB_089.jpg | abnormaler_herzschlag | ROT | ja | Tachykardie 154/min (> 150/min) |
| abnormaler_herzschlag/HB_095.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 111/min |
| abnormaler_herzschlag/HB_100.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_103.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 143/min · QTc 463 ms verlängert |
| abnormaler_herzschlag/HB_105.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 109/min · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| abnormaler_herzschlag/HB_106.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 125/min · überdrehter Linkstyp |
| abnormaler_herzschlag/HB_111.jpg | abnormaler_herzschlag | ROT | ja | QTc 508 ms (≥ 500 ms) |
| abnormaler_herzschlag/HB_114.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 115/min |
| abnormaler_herzschlag/HB_115.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 113/min · QTc 467 ms verlängert |
| abnormaler_herzschlag/HB_118.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 140/min |
| abnormaler_herzschlag/HB_120.jpg | abnormaler_herzschlag | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| abnormaler_herzschlag/HB_122.jpg | abnormaler_herzschlag | GELB | ja | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| abnormaler_herzschlag/HB_123.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_125.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 120/min · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| abnormaler_herzschlag/HB_129.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 113/min · überdrehter Linkstyp |
| abnormaler_herzschlag/HB_130.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 130/min |
| abnormaler_herzschlag/HB_132.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 120/min · überdrehter Linkstyp |
| abnormaler_herzschlag/HB_139.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 113/min |
| abnormaler_herzschlag/HB_140.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 103/min · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · überdrehter Linkstyp |
| abnormaler_herzschlag/HB_148.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 115/min |
| abnormaler_herzschlag/HB_152.jpg | abnormaler_herzschlag | ROT | ja | ST-Senkung ≥ 1 mm in 6 Ableitungen + ST-Hebung in aVR (Hinweis auf Hauptstamm-/Mehrgefäßischämie) |
| abnormaler_herzschlag/HB_153.jpg | abnormaler_herzschlag | GELB | ja | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| abnormaler_herzschlag/HB_154.jpg | abnormaler_herzschlag | GELB | ja | überdrehter Linkstyp |
| abnormaler_herzschlag/HB_158.jpg | abnormaler_herzschlag | ROT | ja | Tachykardie 158/min (> 150/min) |
| abnormaler_herzschlag/HB_163.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_167.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 107/min |
| abnormaler_herzschlag/HB_170.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 102/min |
| abnormaler_herzschlag/HB_172.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 115/min · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| abnormaler_herzschlag/HB_173.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 103/min |
| abnormaler_herzschlag/HB_181.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 113/min |
| abnormaler_herzschlag/HB_183.jpg | abnormaler_herzschlag | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| abnormaler_herzschlag/HB_184.jpg | abnormaler_herzschlag | GELB | ja | ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen · überdrehter Linkstyp |
| abnormaler_herzschlag/HB_185.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 122/min |
| abnormaler_herzschlag/HB_186.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_188.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 102/min · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| abnormaler_herzschlag/HB_189.jpg | abnormaler_herzschlag | GELB | ja | überdrehter Linkstyp · Zeichen der Linksherzhypertrophie |
| abnormaler_herzschlag/HB_192.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_193.jpg | abnormaler_herzschlag | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · QTc 479 ms verlängert |
| abnormaler_herzschlag/HB_195.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 107/min · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · QTc 481 ms verlängert |
| abnormaler_herzschlag/HB_197.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 125/min |
| abnormaler_herzschlag/HB_200.jpg | abnormaler_herzschlag | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| abnormaler_herzschlag/HB_203.jpg | abnormaler_herzschlag | GRÜN | nein |  |
| abnormaler_herzschlag/HB_206.jpg | abnormaler_herzschlag | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| abnormaler_herzschlag/HB_207.jpg | abnormaler_herzschlag | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| abnormaler_herzschlag/HB_208.jpg | abnormaler_herzschlag | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| abnormaler_herzschlag/HB_210.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 120/min |
| abnormaler_herzschlag/HB_211.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 105/min |
| abnormaler_herzschlag/HB_212.jpg | abnormaler_herzschlag | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| abnormaler_herzschlag/HB_215.jpg | abnormaler_herzschlag | GELB | ja | Tachykardie 109/min |
| abnormaler_herzschlag/HB_226.jpg | abnormaler_herzschlag | GELB | ja | QTc 470 ms verlängert |
| myokardinfarkt/MI_004.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) · ST-Senkung V1–V3 mit hohen R-Zacken (Hinweis auf Hinterwandinfarkt) |
| myokardinfarkt/MI_006.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_007.jpg | myokardinfarkt | GRÜN | nein |  |
| myokardinfarkt/MI_010.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_014.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_015.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_016.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_018.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_021.jpg | myokardinfarkt | GELB | nein | Tachykardie 140/min |
| myokardinfarkt/MI_031.jpg | myokardinfarkt | GELB | nein | ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| myokardinfarkt/MI_032.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_033.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_035.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) · ST-Senkung V1–V3 mit hohen R-Zacken (Hinweis auf Hinterwandinfarkt) |
| myokardinfarkt/MI_037.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_038.jpg | myokardinfarkt | GRÜN | nein |  |
| myokardinfarkt/MI_039.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_045.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_047.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_048.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_049.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_051.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_053.jpg | myokardinfarkt | GELB | nein | Bradykardie 43/min · 4 Extrasystolen im Streifen |
| myokardinfarkt/MI_055.jpg | myokardinfarkt | GELB | nein | Bradykardie 55/min |
| myokardinfarkt/MI_058.jpg | myokardinfarkt | GELB | nein | Tachykardie 103/min · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen |
| myokardinfarkt/MI_061.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_063.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) · ST-Senkung V1–V3 mit hohen R-Zacken (Hinweis auf Hinterwandinfarkt) |
| myokardinfarkt/MI_066.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_068.jpg | myokardinfarkt | GELB | nein | T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| myokardinfarkt/MI_069.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_072.jpg | myokardinfarkt | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen |
| myokardinfarkt/MI_075.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_076.jpg | myokardinfarkt | GELB | nein | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| myokardinfarkt/MI_079.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_083.jpg | myokardinfarkt | GELB | nein | Bradykardie 43/min · 3 Extrasystolen im Streifen |
| myokardinfarkt/MI_087.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_091.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_094.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) · ST-Senkung V1–V3 mit hohen R-Zacken (Hinweis auf Hinterwandinfarkt) |
| myokardinfarkt/MI_095.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) · ST-Senkung V1–V3 mit hohen R-Zacken (Hinweis auf Hinterwandinfarkt) · De-Winter-Muster |
| myokardinfarkt/MI_098.jpg | myokardinfarkt | GELB | nein | T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| myokardinfarkt/MI_099.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_100.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_101.jpg | myokardinfarkt | GELB | nein | Bradykardie 57/min · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| myokardinfarkt/MI_107.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_108.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_109.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_112.jpg | myokardinfarkt | GELB | nein | überdrehter Linkstyp |
| myokardinfarkt/MI_119.jpg | myokardinfarkt | GELB | nein | Bradykardie 50/min · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| myokardinfarkt/MI_120.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_123.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_126.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_127.jpg | myokardinfarkt | GELB | nein | QTc 479 ms verlängert |
| myokardinfarkt/MI_140.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_141.jpg | myokardinfarkt | GELB | nein | Tachykardie 136/min |
| myokardinfarkt/MI_142.jpg | myokardinfarkt | GELB | nein | überdrehter Linkstyp |
| myokardinfarkt/MI_150.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_158.jpg | myokardinfarkt | GELB | nein | T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| myokardinfarkt/MI_164.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_167.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_168.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_169.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_172.jpg | myokardinfarkt | GELB | nein | überdrehter Linkstyp |
| myokardinfarkt/MI_175.jpg | myokardinfarkt | GELB | nein | Bradykardie 55/min |
| myokardinfarkt/MI_177.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_181.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_182.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) · Breitkomplextachykardie (QRS 120 ms, 109/min) – bis zum Beweis des Gegenteils VT |
| myokardinfarkt/MI_183.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_189.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_197.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_199.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_202.jpg | myokardinfarkt | GELB | nein | überdrehter Linkstyp |
| myokardinfarkt/MI_203.jpg | myokardinfarkt | GELB | nein | Bradykardie 43/min · 3 Extrasystolen im Streifen |
| myokardinfarkt/MI_206.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_207.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_210.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_212.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_217.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_218.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_222.jpg | myokardinfarkt | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| myokardinfarkt/MI_228.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_232.jpg | myokardinfarkt | GELB | nein | QTc 466 ms verlängert · überdrehter Linkstyp |
| myokardinfarkt/MI_234.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| myokardinfarkt/MI_235.jpg | myokardinfarkt | GELB | nein | Bradykardie 56/min |
| myokardinfarkt/MI_240.jpg | myokardinfarkt | ROT | ja | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| normal/Normal_003.jpg | normal | GRÜN | ja |  |
| normal/Normal_008.jpg | normal | GELB | nein | Bradykardie 53/min |
| normal/Normal_009.jpg | normal | GRÜN | ja |  |
| normal/Normal_011.jpg | normal | GELB | nein | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| normal/Normal_015.jpg | normal | GRÜN | ja |  |
| normal/Normal_017.jpg | normal | GELB | nein | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| normal/Normal_020.jpg | normal | GELB | nein | Bradykardie 53/min |
| normal/Normal_023.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_027.jpg | normal | GRÜN | ja |  |
| normal/Normal_029.jpg | normal | GRÜN | ja |  |
| normal/Normal_031.jpg | normal | GRÜN | ja |  |
| normal/Normal_033.jpg | normal | GRÜN | ja |  |
| normal/Normal_037.jpg | normal | GELB | nein | überdrehter Linkstyp |
| normal/Normal_041.jpg | normal | GELB | nein | überdrehter Linkstyp |
| normal/Normal_044.jpg | normal | GRÜN | ja |  |
| normal/Normal_046.jpg | normal | GRÜN | ja |  |
| normal/Normal_048.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_052.jpg | normal | GELB | nein | PQ 230 ms (> 200 ms, AV-Block I°) |
| normal/Normal_056.jpg | normal | GRÜN | ja |  |
| normal/Normal_057.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_059.jpg | normal | GRÜN | ja |  |
| normal/Normal_062.jpg | normal | GRÜN | ja |  |
| normal/Normal_064.jpg | normal | GRÜN | ja |  |
| normal/Normal_065.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_068.jpg | normal | GRÜN | ja |  |
| normal/Normal_071.jpg | normal | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| normal/Normal_074.jpg | normal | GELB | nein | überdrehter Linkstyp |
| normal/Normal_075.jpg | normal | GRÜN | ja |  |
| normal/Normal_081.jpg | normal | GRÜN | ja |  |
| normal/Normal_082.jpg | normal | GRÜN | ja |  |
| normal/Normal_083.jpg | normal | GRÜN | ja |  |
| normal/Normal_091.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_092.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_094.jpg | normal | GRÜN | ja |  |
| normal/Normal_102.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_108.jpg | normal | GRÜN | ja |  |
| normal/Normal_109.jpg | normal | GRÜN | ja |  |
| normal/Normal_111.jpg | normal | GRÜN | ja |  |
| normal/Normal_113.jpg | normal | GRÜN | ja |  |
| normal/Normal_116.jpg | normal | GRÜN | ja |  |
| normal/Normal_118.jpg | normal | GRÜN | ja |  |
| normal/Normal_119.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_121.jpg | normal | GRÜN | ja |  |
| normal/Normal_125.jpg | normal | GRÜN | ja |  |
| normal/Normal_127.jpg | normal | GRÜN | ja |  |
| normal/Normal_129.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_132.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_133.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_135.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_136.jpg | normal | GRÜN | ja |  |
| normal/Normal_139.jpg | normal | GRÜN | ja |  |
| normal/Normal_145.jpg | normal | GRÜN | ja |  |
| normal/Normal_147.jpg | normal | GRÜN | ja |  |
| normal/Normal_148.jpg | normal | GELB | nein | Bradykardie 59/min · Rechtsschenkelblock |
| normal/Normal_151.jpg | normal | GRÜN | ja |  |
| normal/Normal_152.jpg | normal | GRÜN | ja |  |
| normal/Normal_156.jpg | normal | GRÜN | ja |  |
| normal/Normal_157.jpg | normal | GRÜN | ja |  |
| normal/Normal_162.jpg | normal | GELB | nein | Bradykardie 53/min |
| normal/Normal_164.jpg | normal | GELB | nein | Bradykardie 50/min |
| normal/Normal_165.jpg | normal | GELB | nein | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| normal/Normal_169.jpg | normal | GRÜN | ja |  |
| normal/Normal_179.jpg | normal | GELB | nein | überdrehter Linkstyp |
| normal/Normal_180.jpg | normal | GRÜN | ja |  |
| normal/Normal_183.jpg | normal | GRÜN | ja |  |
| normal/Normal_184.jpg | normal | GELB | nein | Bradykardie 55/min |
| normal/Normal_189.jpg | normal | GELB | nein | Bradykardie 55/min |
| normal/Normal_190.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_193.jpg | normal | GRÜN | ja |  |
| normal/Normal_199.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_201.jpg | normal | GRÜN | ja |  |
| normal/Normal_204.jpg | normal | GRÜN | ja |  |
| normal/Normal_206.jpg | normal | GRÜN | ja |  |
| normal/Normal_209.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_213.jpg | normal | GELB | nein | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| normal/Normal_216.jpg | normal | GELB | nein | überdrehter Linkstyp |
| normal/Normal_219.jpg | normal | GRÜN | ja |  |
| normal/Normal_221.jpg | normal | GRÜN | ja |  |
| normal/Normal_222.jpg | normal | GRÜN | ja |  |
| normal/Normal_225.jpg | normal | GRÜN | ja |  |
| normal/Normal_229.jpg | normal | GRÜN | ja |  |
| normal/Normal_234.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_237.jpg | normal | GRÜN | ja |  |
| normal/Normal_242.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_244.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_247.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_248.jpg | normal | GRÜN | ja |  |
| normal/Normal_251.jpg | normal | GRÜN | ja |  |
| normal/Normal_254.jpg | normal | GRÜN | ja |  |
| normal/Normal_256.jpg | normal | GRÜN | ja |  |
| normal/Normal_258.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_260.jpg | normal | GRÜN | ja |  |
| normal/Normal_264.jpg | normal | GRÜN | ja |  |
| normal/Normal_266.jpg | normal | GRÜN | ja |  |
| normal/Normal_275.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| normal/Normal_276.jpg | normal | GRÜN | ja |  |
| normal/Normal_278.jpg | normal | GRÜN | ja |  |
| normal/Normal_279.jpg | normal | GRÜN | ja |  |
| normal/Normal_282.jpg | normal | GELB | nein | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| zustand_nach_myokardinfarkt/PMI_001.jpg | zustand_nach_myokardinfarkt | GELB | ja | T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen · überdrehter Linkstyp |
| zustand_nach_myokardinfarkt/PMI_005.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_007.jpg | zustand_nach_myokardinfarkt | GELB | ja | QTc 483 ms verlängert |
| zustand_nach_myokardinfarkt/PMI_009.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bradykardie 58/min · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| zustand_nach_myokardinfarkt/PMI_010.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_013.jpg | zustand_nach_myokardinfarkt | GELB | ja | T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| zustand_nach_myokardinfarkt/PMI_018.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| zustand_nach_myokardinfarkt/PMI_021.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_023.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) · überdrehter Linkstyp |
| zustand_nach_myokardinfarkt/PMI_025.jpg | zustand_nach_myokardinfarkt | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · überdrehter Linkstyp |
| zustand_nach_myokardinfarkt/PMI_026.jpg | zustand_nach_myokardinfarkt | GRÜN | nein |  |
| zustand_nach_myokardinfarkt/PMI_029.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_032.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_039.jpg | zustand_nach_myokardinfarkt | GRÜN | nein |  |
| zustand_nach_myokardinfarkt/PMI_040.jpg | zustand_nach_myokardinfarkt | GRÜN | nein |  |
| zustand_nach_myokardinfarkt/PMI_041.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen · QTc 465 ms verlängert |
| zustand_nach_myokardinfarkt/PMI_044.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_045.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_049.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) · überdrehter Linkstyp |
| zustand_nach_myokardinfarkt/PMI_050.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_051.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bradykardie 56/min · Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) |
| zustand_nach_myokardinfarkt/PMI_055.jpg | zustand_nach_myokardinfarkt | GELB | ja | ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| zustand_nach_myokardinfarkt/PMI_057.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_058.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bradykardie 44/min |
| zustand_nach_myokardinfarkt/PMI_062.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) |
| zustand_nach_myokardinfarkt/PMI_069.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_070.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bradykardie 56/min · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen · QTc 481 ms verlängert · überdrehter Linkstyp |
| zustand_nach_myokardinfarkt/PMI_074.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_078.jpg | zustand_nach_myokardinfarkt | GRÜN | nein |  |
| zustand_nach_myokardinfarkt/PMI_080.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_083.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_089.jpg | zustand_nach_myokardinfarkt | GELB | ja | QTc 477 ms verlängert |
| zustand_nach_myokardinfarkt/PMI_091.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) |
| zustand_nach_myokardinfarkt/PMI_094.jpg | zustand_nach_myokardinfarkt | GRÜN | nein |  |
| zustand_nach_myokardinfarkt/PMI_095.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bradykardie 59/min · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| zustand_nach_myokardinfarkt/PMI_099.jpg | zustand_nach_myokardinfarkt | GELB | ja | T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| zustand_nach_myokardinfarkt/PMI_101.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) · QTc 492 ms verlängert |
| zustand_nach_myokardinfarkt/PMI_102.jpg | zustand_nach_myokardinfarkt | GELB | ja | ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen |
| zustand_nach_myokardinfarkt/PMI_104.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) |
| zustand_nach_myokardinfarkt/PMI_106.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_111.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) · R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) |
| zustand_nach_myokardinfarkt/PMI_112.jpg | zustand_nach_myokardinfarkt | GRÜN | nein |  |
| zustand_nach_myokardinfarkt/PMI_113.jpg | zustand_nach_myokardinfarkt | GELB | ja | R ≥ 40 ms mit R/S ≥ 1 und positivem T (Hinweis auf abgelaufenen Hinterwandinfarkt) · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen |
| zustand_nach_myokardinfarkt/PMI_118.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_123.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_130.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_131.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_132.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) |
| zustand_nach_myokardinfarkt/PMI_133.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) |
| zustand_nach_myokardinfarkt/PMI_134.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_137.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bradykardie 56/min |
| zustand_nach_myokardinfarkt/PMI_144.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bradykardie 44/min · Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) |
| zustand_nach_myokardinfarkt/PMI_150.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) · QTc 495 ms verlängert |
| zustand_nach_myokardinfarkt/PMI_151.jpg | zustand_nach_myokardinfarkt | ROT | nein | ST-Hebung in ≥ 2 benachbarten Ableitungen (≥ 1 mm, in V2–V3 ≥ 1,5 mm) |
| zustand_nach_myokardinfarkt/PMI_153.jpg | zustand_nach_myokardinfarkt | GELB | ja | Bildqualität nur mäßig – im Zweifel höhere Stufe |
| zustand_nach_myokardinfarkt/PMI_155.jpg | zustand_nach_myokardinfarkt | GELB | ja | T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen |
| zustand_nach_myokardinfarkt/PMI_157.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) · ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen · Zeichen der Linksherzhypertrophie |
| zustand_nach_myokardinfarkt/PMI_158.jpg | zustand_nach_myokardinfarkt | GELB | ja | Tachykardie 103/min |
| zustand_nach_myokardinfarkt/PMI_167.jpg | zustand_nach_myokardinfarkt | GRÜN | nein |  |
| zustand_nach_myokardinfarkt/PMI_170.jpg | zustand_nach_myokardinfarkt | GELB | ja | Pathologische Q-Zacken / QS in ≥ 2 benachbarten Ableitungen (Hinweis auf abgelaufenen Infarkt) · T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen · QTc 465 ms verlängert |
