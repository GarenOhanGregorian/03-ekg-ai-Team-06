# Abgleich: spec.md / REGELWERK ↔ daten/ekg_wissen.md

**Stand:** 27.11.2026 · erstellt von Claude · **nichts wurde geändert** – Entscheidungen trifft das Medizin-Team.

> Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung.

Legende: ✅ stimmt überein · ⚠️ weicht ab · ➕ steht in der Wissensdatei, fehlt in der App · 🔷 steht nur in der App (Claude-Vorschlag, keine Quelle in der Wissensdatei)

## 1. Stimmt überein ✅

| Merkmal | App (spec.md / REGELWERK) | Wissensdatei |
|---|---|---|
| Herzfrequenz normal | 60–100/min | „60-100 bpm“ (LITFL NSR); ⚠️ zweite LITFL-Seite 50/min – in spec bereits als Entscheidung „60“ markiert |
| Tachykardie | > 100/min | „> 100 bpm“ |
| Sinusbradykardie | < 60/min | „< 60 bpm in adults“ |
| PQ normal | 120–200 ms | 120–200 ms (Team + Lehrbuch) |
| AV-Block I° | PQ > 200 ms | Lehrbuch: verlängerte PQ spricht für AV-Block (ohne eigenen Grenzwert) |
| Lagetyp | < −30 / −30–30 / 30–60 / 60–90 / 90–120 / > 120° | identisch (BASICS S. 18) |
| STEMI | ≥ 2 benachbarte Ableitungen; ≥ 1 mm außer V2–V3; V2–V3 ≥ 2 / 2,5 / 1,5 mm | identisch (ESC 2023, 5. UDMI 2026) |
| Hauptstamm/Mehrgefäß | ST-Senkung ≥ 1 mm in ≥ 6 Abl. + Hebung aVR/V1 | identisch (ESC 2023 [prüfen]) |
| ST-Senkung allgemein | ≥ 0,5 mm in ≥ 2 benachbarten Abl. | identisch (LITFL, 5. UDMI) |
| T-Negativierung | ≥ 1 mm in ≥ 2 benachbarten Abl. | identisch (5. UDMI Tabelle; ⚠️ Fließtext „> 1 mm“) |
| De-Winter, posteriores Muster | ROT (STEMI-Äquivalent) | „STEMI equivalent“ (LITFL), posterior: ST-Senkung V1–3, dominante R, aufrechte T |
| Mobitz II / 2:1 / höhergradig | gemeinsam ROT | ESC 2021 fasst diese Gruppe zusammen |
| AV-Block III° | ROT | LITFL: hohes Risiko Kammerstillstand, dringende Schrittmacherversorgung |
| Lokalisation | septal V1–2, anterior V3–4, lateral I/aVL/V5–6, inferior II/III/aVF; RCA bei III > II | identisch (LITFL, ECGpedia) |
| Papiervorschub | Standard 25 mm/s, 50 mm/s wird erkannt | LITFL 25 / Lehrbuch 50 – „immer auf dem Ausdruck prüfen“ |

## 2. Weicht ab ⚠️ (Entscheidung nötig)

| # | Merkmal | App jetzt | Wissensdatei | Vorschlag zur Diskussion |
|---|---|---|---|---|
| A1 | **Pathologische Q-Zacke** | V2–V3: > 20 ms oder QS; sonst ≥ 30 ms **und** ≥ 1 mm tief oder QS (aus 4. UDMI 2018, Claude) | **5. UDMI 2026 (vom Team gewählt):** „≥ 40 ms and/or depth ≥ 25 % of the R wave in two contiguous leads“; 4. UDMI: kleine Q ≥ 20–< 30 ms und ≥ 1 mm nur zusammen mit T-Negativierung | Auf 5. UDMI umstellen. Dafür muss die KI zusätzlich die **R-Amplitude** je Ableitung messen (für „25 % der R-Zacke“). |
| A2 | **QS-Komplex in V1** | zählt als pathologisch | „A QS complex in lead V1 is normal.“ (4. UDMI) | V1-QS ausnehmen. |
| A3 | **Normale kleine Q-Zacken** | nicht berücksichtigt | normal: septale Q < 30 ms und < 25 % R in I, aVL, aVF, V4–V6; kleine Q in III bei Achse −30° bis 0° | als Ausnahme einbauen (braucht ebenfalls R-Amplitude). |
| A4 | **QRS normal** | breit ab ≥ 120 ms, darunter normal | „QRS complexes < 100 ms wide“ (LITFL NSR); breit ≥ 120 ms (LITFL PVC) | 100–119 ms als „grenzwertig / inkompletter Block“ markieren? |
| A5 | **QTc verlängert** | > 460 ms (Geschlecht meist unbekannt) | Männer „> 440 ms“, Frauen „> 460 ms“ | Bei unbekanntem Geschlecht die strengere Grenze **> 440 ms** (sichere Seite)? |
| A6 | **QTc-Formel** | immer Bazett | LITFL: Bazett ist unter 60 und über 100/min ungenau → dort Fridericia oder Framingham | Außerhalb 60–100/min Fridericia verwenden (oder beide anzeigen). |
| A7 | **QTc stark verlängert** | ≥ 500 ms → ROT | „QTc > 500“ (erhöhtes Torsade-Risiko) | Nur Formulierung: > statt ≥ – minimal. |
| A8 | **ST-Hebung aVR** (Hauptstamm-Regel) | ≥ 1 mm | „> 1 mm“ (4. UDMI) | minimal, > statt ≥. |
| A9 | **V2–V3-Grenze 1,5 mm** | bei unbekanntem Alter/Geschlecht immer 1,5 mm → ROT | 4. UDMI: ST-Hebung ≥ 1 und < 2 mm **nur** in V2–V3 bei Männern kann Normvariante sein | Bleibt 1,5 mm (sichere Seite) oder Hinweis „mögliche Normvariante“ bei isolierter V2–V3-Hebung 1,5–2 mm? (Im Test: Beispiel 1, 19-jähriger Mann → ROT.) |
| A10 | **STEMI bei LVH/LSB** | ≥ 1 mm-Regel gilt immer; bei LSB nur konkordante Hebung | ESC 2023: ≥ 1 mm-Kriterium gilt „ohne LV-Hypertrophie oder LSB“; bei LSB/RSB/Schrittmacher und hohem Verdacht wie STEMI behandeln [prüfen] | Bei LSB/LVH STEMI-Regel aussetzen und stattdessen „nicht sicher beurteilbar – klinisch wie STEMI prüfen“? |
| A11 | **Häufige VES** | ≥ 3 im 10-s-Streifen → GELB | „more than 5 PVCs per minute on the routine ECG“ | ≥ 1 VES im 10-s-Streifen entspricht schon ~ 6/min → Grenze senken? |
| A12 | **Zeitstrahl-Untergrenze Plausibilität** | Frequenz < 20/min gilt als unplausibel | Kammer-Ersatzrhythmus 20–40/min; AV-Block-III-Beispiel „only 15 bpm“ | Plausibilitätsgrenze auf z. B. 10/min senken, damit extreme Bradykardien nicht verworfen werden. **(sicherheitsrelevant)** |

## 3. In der Wissensdatei, fehlt in der App ➕

| # | Merkmal | Wert (Wissensdatei) | Mögliche Einstufung |
|---|---|---|---|
| B1 | Wellens-Muster | symmetrische, tief negative (> 2 mm) oder biphasische T in V2–V3, ohne ST-Hebung | ROT oder GELB? (hochgradige proximale LAD-Stenose) |
| B2 | Isolierte ST-Senkung V1–V3 | ≥ 0,5 mm → Hinweis auf LCX-Verschluss (4. UDMI) | heute nur über KI-Muster „hohes R“; Zahlenregel ergänzen? |
| B3 | Verminderte R-Progression | R in V3 < 3 mm | GELB (Hinweis alter Vorderwandinfarkt) – braucht R-Amplitude |
| B4 | QTc zu kurz | < 350 ms | GELB? |
| B5 | Nicht anhaltende Kammertachykardie | 3–30 VES in Folge > 100/min | ROT oder GELB? (wird heute nur erkannt, wenn die Gesamtfrequenz > 100/min ist) |
| B6 | Pausen | > 2,5 s ungewöhnlich (ESC 2021 [prüfen]) | GELB? (aus dem Zeitstrahl direkt messbar) |
| B7 | Deutliche PQ-Verlängerung | ≥ 300 ms (ESC 2021 [prüfen]) | eigene Stufe? |
| B8 | Vorhofflattern 2:1 | Schmalkomplex-Tachykardie um 150/min (130–170) | Hinweis „an 2:1-Flattern denken“ |
| B9 | Ersatzrhythmen | AV-Knoten 40–60/min ohne P; Kammer 20–40/min mit QRS > 120 ms | Hinweis bei passendem Befund |
| B10 | Vorhofflimmern mit WPW | Frequenz > 200/min | heute über „unregelmäßige Breitkomplextachykardie“ abgedeckt |
| B11 | Hoch-lateral / rechtsventrikulär | D1 (I, aVL, V2); RV-Infarkt V3R/V4R | Lokalisationstabelle ergänzen |

## 4. Nur in der App, ohne Quelle in der Wissensdatei 🔷 (bitte besonders prüfen)

| Merkmal | App jetzt |
|---|---|
| Bradykardie ROT | < 40/min |
| Tachykardie ROT | > 150/min |
| Breitkomplextachykardie | QRS ≥ 120 ms und > 100/min → ROT („bis zum Beweis des Gegenteils VT“) |
| Hyperkaliämie | spitze T + breiter QRS oder Sinuswelle → ROT |
| Torsade de pointes, Kammerflimmern, Asystolie | ROT |
| AV-Block II° Mobitz I (Wenckebach) | GELB – Wissensdatei: „Keine Angabe gefunden“ |
| R/S-Kriterium V1–V2 (alter Hinterwandinfarkt) | R ≥ 40 ms, R/S ≥ 1, T positiv → GELB – Wissensdatei: „Keine Angabe gefunden“ |
| Präexzitation | PQ < 120 ms + Delta-Welle → GELB |
| Linksherzhypertrophie, überdrehter Lagetyp | GELB |
| Handlungshinweise je Farbe | Text von Claude |

## 5. Offene [prüfen]-Werte, die die App schon nutzt

- ESC 2023: ST-Senkung ≥ 1 mm in ≥ 6 Ableitungen + Hebung aVR/V1 (Hauptstamm-Regel)
- ESC 2023: LSB/RSB/Schrittmacher bei hohem Verdacht wie STEMI
