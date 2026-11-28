# Selbsttest Phase 1 – Lauf „probe_medium“

Stand: 27.11.2026, 18:38:31 · Modell laut .env · 40 Bilder

> Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung. Die Datensatz-Klassen sind grob (siehe daten/QUELLEN.md).

## Ampel je Klasse

| Klasse (Datensatz) | erwartet | ROT | GELB | GRÜN | GRAU | FEHLER | richtig |
|---|---|---|---|---|---|---|---|
| normal | GRÜN | 0 | 5 | 5 | 0 | 0 | 5/10 (50 %) |
| myokardinfarkt | ROT | 7 | 3 | 0 | 0 | 0 | 7/10 (70 %) |
| zustand_nach_myokardinfarkt | GELB | 3 | 7 | 0 | 0 | 0 | 7/10 (70 %) |
| abnormaler_herzschlag | GELB oder ROT | 2 | 8 | 0 | 0 | 0 | 10/10 (100 %) |

**Gesamt richtig:** 29/40 (73 %)

**Infarkte als ROT erkannt (Sensitivität):** 7/10

**Normale EKGs fälschlich ROT:** 0/10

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
