# EKG-Wissen für die Befundung (Hackathon-Prototyp)

**Abrufdatum aller Quellen:** 27.11.2026

> **Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung.**

**Hinweise zum Gebrauch dieser Datei**

- Die Datei fasst im Wesentlichen zwei Quellen zusammen: die **LITFL ECG Library** und die **ESC-Leitlinien**. Die Volltexte der ESC-Leitlinien erscheinen im *European Heart Journal* (academic.oup.com) und sind auf escardio.org verlinkt. Drei Ausnahmen hat das Team ausdrücklich festgelegt: die PQ-Zeit als eigene Vorgabe, die Zuordnung zu den Herzkranzgefäßen aus weiteren Webquellen und einen Lehrbuch-Auszug (BASICS Kardiologie 2010) für Lagetyp und P-Welle.
- Zahlen in Anführungszeichen stehen wortgetreu so in der Quelle (englisches Original).
- Mehrere LITFL-Seiten haben den automatischen Abruf verweigert (Fehler 403). Ihre Inhalte fehlen hier. Solche Lücken sind mit „Keine Angabe in den Quellen gefunden“ markiert.
- **[prüfen]** heißt: Der Wert stammt aus einer automatisch erstellten Zusammenfassung des ESC-Volltextes und ist nicht Wort für Wort bestätigt. Bitte vor der Nutzung im Originaltext nachsehen.
- Alle Inhalte müssen vor dem Einsatz im Prototyp von einer Ärztin oder einem Arzt im Team geprüft werden.

---

## 1. Normales EKG

### Kurzbeschreibung
Der normale Sinusrhythmus ist laut LITFL der Grundrhythmus des Herzens. Er geht vom Sinusknoten aus und ist ein regelmäßiger Rhythmus mit schmalen QRS-Komplexen. Die ESC-Leitlinien, die abgerufen wurden, nennen keine eigenen Normwerte für das Ruhe-EKG.

### Typische EKG-Merkmale
- Vor jedem QRS-Komplex steht eine normale P-Welle (LITFL).
- P-Wellen sind in I und II positiv und in aVR negativ (LITFL).
- Die PQ-Zeit bleibt konstant (LITFL).
- Faustregel: Eine normale QT-Zeit ist kürzer als die Hälfte des vorangehenden RR-Abstands (LITFL).
- Sinusrhythmus nach Lehrbuch: regelmäßige, gleichförmige P-Wellen, positiv in I, II, III und aVF. Auf jede P-Welle folgt ein QRS-Komplex, und die PP-Abstände sind gleich (BASICS Kardiologie 2010, S. 17).
- Lagetyp bestimmen: Man sucht die größte R-Zacke der Extremitätenableitungen und ordnet sie im Cabrera-Kreis ein. Die Ableitung mit dem größten negativen Ausschlag liegt dem Lagetyp gegenüber. Die Ableitung, in der positiver und negativer Ausschlag gleich groß sind, steht senkrecht zum Lagetyp (BASICS Kardiologie 2010, S. 18).
- Bei Erwachsenen sind nach links gerichtete Lagetypen normal. Junge, schlanke Menschen haben oft einen Steiltyp, ältere oder übergewichtige Menschen eher einen Indifferenztyp. Ein plötzlicher Wechsel des Lagetyps kann ein wichtiger Hinweis sein (BASICS Kardiologie 2010, S. 18).
- Sonderform bei akuter Rechtsherzbelastung, zum Beispiel bei Lungenembolie: Hier lässt sich der Lagetyp so nicht bestimmen. Auffällig sind Q-Zacken in III (BASICS Kardiologie 2010, S. 18; Scan an dieser Stelle teilweise unleserlich).
- QTc bezeichnet die auf eine Frequenz von 60/min korrigierte QT-Zeit. Laut LITFL ist unklar, welche Formel die beste ist. Die Bazett-Formel korrigiert über 100/min zu stark und unter 60/min zu schwach. Für Frequenzen außerhalb von 60 bis 100/min schlägt LITFL Fridericia oder Framingham vor.

### Schwellenwerte

| Merkmal | Wert | Quelle |
|---|---|---|
| Herzfrequenz Erwachsene, normal | „60-100 bpm“ | LITFL – Normal Sinus Rhythm |
| Herzfrequenz Erwachsene, normal | „Normal: 50 – 100 bpm“ | LITFL – ECG Rate Interpretation |
| ⚠️ Abweichung | Zwei LITFL-Seiten nennen unterschiedliche Untergrenzen: **60** bzw. **50** bpm. | LITFL |
| Tachykardie Erwachsene | „> 100 bpm“ | LITFL – ECG Rate Interpretation; Normal Sinus Rhythm |
| Bradykardie Erwachsene | „< 50 bpm“ | LITFL – ECG Rate Interpretation |
| Sinusbradykardie Erwachsene | „< 60 bpm in adults“ | LITFL – Normal Sinus Rhythm; Sinus Bradycardia |
| ⚠️ Abweichung | Bradykardie-Grenze **< 50** bpm (Rate Interpretation) gegenüber **< 60** bpm (Sinus Bradycardia) | LITFL |
| Herzfrequenz Kinder | „Newborn: 110 – 150 bpm“, „2 years: 85 – 125 bpm“, „4 years: 75 – 115 bpm“, „6 years+: 60 – 100 bpm“ | LITFL – ECG Rate Interpretation |
| Papiervorschub | „Standard output is 25mm per second“ | LITFL – ECG Rate Interpretation |
| Kleines Kästchen | „1 SMALL square (1mm) = 0.04 sec (40ms)“ | LITFL – ECG Rate Interpretation |
| PQ-Zeit (PR-Intervall), normal | 120 ms bis maximal 200 ms | Vorgabe des ärztlichen Teams (27.11.2026) |
| QRS-Dauer, normal | „QRS complexes < 100 ms wide“ | LITFL – Normal Sinus Rhythm |
| QTc verlängert, Männer | „> 440ms in men“ | LITFL – QT Interval |
| QTc verlängert, Frauen | „> 460ms in women“ | LITFL – QT Interval |
| QTc, erhöhtes Risiko für Torsades de pointes | „QTc > 500“ | LITFL – QT Interval |
| QTc zu kurz | „< 350ms“ | LITFL – QT Interval |
| Formel Bazett | „QTC = QT / √ RR“ | LITFL – QT Interval |
| Formel Fridericia | „QTC = QT / RR 1/3“ | LITFL – QT Interval |
| Formel Framingham | „QTC = QT + 0.154 (1 – RR)“ | LITFL – QT Interval |
| Formel Hodges | „QTC = QT + 1.75 (heart rate – 60)“ | LITFL – QT Interval |
| RR in Sekunden | „RR interval = 60 / heart rate“ | LITFL – QT Interval |
| Lagetyp: überdrehter Linkstyp | „< −30°“ | BASICS Kardiologie 2010, S. 18 |
| Lagetyp: Linkstyp | „−30° bis +30°“ | BASICS Kardiologie 2010, S. 18 |
| Lagetyp: Indifferenztyp | „30° bis 60°“ | BASICS Kardiologie 2010, S. 18 |
| Lagetyp: Steiltyp | „60° bis 90°“ | BASICS Kardiologie 2010, S. 18 |
| Lagetyp: Rechtstyp | „90° bis 120°“ | BASICS Kardiologie 2010, S. 18 |
| Lagetyp: überdrehter Rechtstyp | „> 120°“ | BASICS Kardiologie 2010, S. 18 |
| P-Welle: Dauer | „50 – 100 ms“ | BASICS Kardiologie 2010, S. 18 |
| P-Welle: maximale Amplitude | „0,25 mV“ | BASICS Kardiologie 2010, S. 18 |
| PQ-Zeit (Lehrbuch) | „konstant 120 – 200 ms“, stimmt mit der Team-Vorgabe überein | BASICS Kardiologie 2010, S. 18 |
| Papiervorschub (Lehrbuch) | „Standard 50 mm/s“ | BASICS Kardiologie 2010, S. 17 |
| ⚠️ Abweichung | Papiervorschub: LITFL nennt **25 mm/s** als Standard, das Lehrbuch **50 mm/s**. Vor dem Ausmessen immer die Geschwindigkeit auf dem Ausdruck prüfen. | LITFL / BASICS |
| R/S-Umschlag | in der Regel zwischen V2/V3 (zweite Angabe im Scan unleserlich) | BASICS Kardiologie 2010, S. 17 |
| Ersatzrhythmus AV-Knoten | „40 – 60/min“, meist ohne sichtbare P-Welle | BASICS Kardiologie 2010, S. 17 |
| Ersatzrhythmus Kammer (Tawara-Schenkel, Purkinje-Fasern) | „20 – 40/min“, breite QRS-Komplexe „(> 120 ms)“ | BASICS Kardiologie 2010, S. 17 |
| Ruhe-Herzfrequenz (Lehrbuch) | Im Scan unleserlich („…0 – 80/min“), daher nicht übernommen | BASICS Kardiologie 2010, S. 17 |

---

## 2. Akuter Myokardinfarkt

### Kurzbeschreibung
Beim akuten ST-Hebungsinfarkt (STEMI) zeigt das EKG neue ST-Hebungen am J-Punkt in mindestens zwei benachbarten Ableitungen. Gegenüber liegende Ableitungen zeigen oft spiegelbildliche ST-Senkungen. Die ESC (2023) legt dafür Grenzwerte fest, die von Geschlecht und Alter abhängen. LITFL beschreibt, welche Ableitungen zu welcher Herzregion gehören. Laut ESC soll innerhalb von 10 Minuten nach dem ersten medizinischen Kontakt ein EKG geschrieben werden **[prüfen]**.

### Typische EKG-Merkmale
- ST-Hebung und Bildung von Q-Zacken in benachbarten Ableitungen (LITFL – ST Segment).
- Vor der ST-Hebung treten oft hyperakute T-Wellen auf (LITFL – Anterior MI).
- Zuordnung der Ableitungen zu den Regionen (LITFL – ST Segment):
  - Septal: V1–2
  - Anterior: V3–4
  - Lateral: I, aVL, V5–6
  - Inferior: II, III, aVF
  - Rechter Ventrikel: V1, V4R
  - Posterior: V7–9
- Zuordnung im Lehrbuch (BASICS Kardiologie 2010, S. 17): I und aVL Seitenwand; II, III und aVF untere Hinterwand; V1–V2 Vorderwand; V3–V4 Vorderwand im Bereich des Septums (anteroseptal); V5–V6 tiefe Seitenwand und Herzspitze.
- ⚠️ Abweichung: LITFL ordnet V1–2 dem **Septum** und V3–4 der **Vorderwand** zu. Das Lehrbuch nennt V1–V2 **Vorderwand** und V3–V4 **anteroseptal**.
- Ein Vorderwandinfarkt entsteht meist durch Verschluss des RIVA/LAD (LITFL – Anterior MI). Die Zuordnung der übrigen Regionen zu den Herzkranzgefäßen steht im Unterabschnitt „Zuordnung zu den Herzkranzgefäßen“.
- Spiegelbildliche ST-Senkungen (LITFL – ST Segment):
  - Inferiorer STEMI: Senkung in aVL (± I)
  - Lateraler oder anterolateraler STEMI: Senkung in III und aVF (± II)
  - Posteriorer Infarkt: Senkung in V1–3
- Posteriorer Infarkt: ST-Senkung in V1–3, dominante R-Zacken und aufrechte T-Wellen. In V7–9 zeigt sich eine ST-Hebung (LITFL – ST Segment).
- Bei Verdacht auf Hinterwandinfarkt empfiehlt die ESC die rechtspräkordialen Ableitungen V3R und V4R. ST-Hebung dort spricht stark für eine Ischämie des rechten Ventrikels (ESC 2023 ACS).
- Die Ableitungen V7–V9 können zusätzlich geschrieben werden. ST-Hebung dort spricht stark für einen Verschluss im Hinterwandbereich (ESC 2023 ACS).
- Linksschenkelblock, Rechtsschenkelblock und Schrittmacherrhythmus erschweren die Beurteilung. Bei hohem Ischämieverdacht soll so behandelt werden wie bei eindeutiger ST-Hebung (ESC 2023 ACS) **[prüfen]**.
- De-Winter-T-Wellen gelten als „STEMI equivalent“: aufsteigende ST-Senkung mit spitzen, symmetrischen T-Wellen in den Brustwandableitungen. Sie sprechen stark für einen akuten RIVA/LAD-Verschluss (LITFL – ST Segment).
- Beim Nicht-ST-Hebungs-ACS kann das EKG bei mehr als einem Drittel der Patienten normal sein (ESC 2023 ACS) **[prüfen]**.

### Schwellenwerte

| Merkmal | Wert | Quelle |
|---|---|---|
| STEMI: Anzahl Ableitungen | „at least two contiguous leads“ (ST-Hebung am J-Punkt) | ESC 2023 ACS |
| ST-Hebung V2–V3, Männer < 40 J. | „≥2.5 mm in males <40 years“ | ESC 5. Universal Definition of MI 2026, Tabelle 5 (wortgetreu); gleicher Wert in ESC 2023 ACS |
| ST-Hebung V2–V3, Männer ≥ 40 J. | „≥2 mm in males ≥40 years“ | ESC 5. UDMI 2026, Tabelle 5; gleicher Wert in ESC 2023 ACS |
| ST-Hebung V2–V3, Frauen | „≥1.5 mm in females regardless of age“ | ESC 5. UDMI 2026, Tabelle 5; gleicher Wert in ESC 2023 ACS |
| ST-Hebung übrige Ableitungen | „≥1 mm in all leads other than leads V2–V3“ (ESC 2023 ACS: ohne LV-Hypertrophie oder Linksschenkelblock) | ESC 5. UDMI 2026, Tabelle 5; ESC 2023 ACS |
| ST-Hebung in aVR | „ST-elevation in lead aVR > 1 mm may accompany anterior or inferior STEMI“ | ESC 4. UDMI 2018 |
| Isolierte ST-Senkung V1–V3 | „≥ 0.5 mm in leads V1–V3 may indicate left circumflex occlusion“ | ESC 4. UDMI 2018 |
| Mögliche Normvariante | ST-Hebung ≥ 1 mm und < 2 mm nur in V2–V3 bei Männern (bei Frauen < 1,5 mm) | ESC 4. UDMI 2018 |
| ST-Senkung, Hinweis auf Mehrgefäß- oder Hauptstamm-Ischämie | „ST depression ≥1 mm in ≥6 surface leads“, zusammen mit ST-Hebung in aVR und/oder V1 | ESC 2023 ACS **[prüfen]** |
| Ischämische ST-Senkung (allgemein) | „≥ 0.5 mm at the J-point in ≥ 2 contiguous leads“ (horizontal oder absteigend; LITFL zitiert die Task Force Criteria von 2007) | LITFL – ST Segment |
| Ischämische ST-Senkung (allgemein) | „New horizontal or down sloping ST-segment depression ≥0.5 mm at the J-point in two or more contiguous leads“ | ESC 5. UDMI 2026, Tabelle 5 |
| Hinweis | LITFL und ESC stimmen bei der allgemeinen ST-Senkung überein (≥ 0,5 mm in ≥ 2 Ableitungen). Der ESC-Wert **≥ 1 mm in ≥ 6** Ableitungen gilt nur als Hinweis auf Hauptstamm- oder Mehrgefäßbeteiligung. | LITFL / ESC |
| Akute Ischämie: T-Negativierung | „New or dynamic T-wave inversion ≥1 mm in two contiguous leads“ | ESC 5. UDMI 2026, Tabelle 5 |
| ⚠️ Abweichung | Innerhalb der ESC 5. UDMI 2026: Die Tabelle nennt T-Negativierung **≥ 1 mm**, der Fließtext **> 1 mm** (jeweils in zwei benachbarten Ableitungen). | ESC 5. UDMI 2026 |
| Vorderwandinfarkt: Verschluss oberhalb des 1. Septalasts | „ST elevation in V1 > 2.5 mm“ | LITFL – Anterior MI |
| Vorderwandinfarkt: Verschluss oberhalb des 1. Diagonalasts | „ST depression ≥ 1 mm in II, III or aVF“ | LITFL – Anterior MI |
| ST-Hebung nach Geschlecht und Alter (LITFL) | Keine Angabe in den Quellen gefunden (LITFL-Seite „Myocardial Infarction“ nicht abrufbar) | – |
| Zeit bis zum EKG | „within 10 min of FMC“ | ESC 2023 ACS **[prüfen]** |

### Zuordnung zu den Herzkranzgefäßen

> Auf ausdrückliche Anweisung des Teams (27.11.2026) stammt dieser Unterabschnitt **auch aus anderen Quellen als LITFL und ESC**: ECGpedia, ECGwaves und Wikipedia. Die LITFL-Seiten dazu waren gesperrt. Bitte ärztlich prüfen.

| Infarktregion | Ableitungen | Typisches Herzkranzgefäß | Quelle |
|---|---|---|---|
| Septal | V1–V2 | RIVA/LAD (Septaläste) | ECGpedia – Myocardial Infarction |
| Anterior (Vorderwand) | V1–V4, oft bis V5–V6; Gegenseite manchmal II, III, aVF | RIVA/LAD | ECGpedia – Myocardial Infarction; LITFL – Anterior MI |
| Hoch lateral | I, aVL (und V2), Gegenseite III | 1. Diagonalast (D1) | ECGwaves – Lateral MI; LITFL – Anterior MI |
| Lateral (Seitenwand) | I, aVL, V5, V6; Gegenseite II, III, aVF | „Circumflex, or a diagonal branch of the LAD“ | ECGpedia – Myocardial Infarction |
| Lateral (Seitenwand) | I, aVL, V5, V6 | „may be the LCx or a marginal branch, the first diagonal branch or the proximal LAD“ | ECGwaves – Lateral MI |
| Inferior (Hinterwand) | II, III, aVF; Gegenseite I, aVL | „Usually RCA; sometimes circumflex“ (RCA „in 80% of patients“) | ECGpedia – Myocardial Infarction; ECGpedia – Inferior MI |
| Posterior | ST-Hebung V7–V9; Gegenseite ST-Senkung V1–V3 mit hohem R in V1–V2 | „Often circumflex“ | ECGpedia – Myocardial Infarction |
| Rechter Ventrikel | V3R–V4R, meist zusammen mit inferiorem STEMI | „Proximal RCA“ | ECGpedia – Myocardial Infarction; ECGpedia – Right Ventricle MI |
| Ausgedehnte Ischämie | ST-Senkung in ≥ 6 Ableitungen mit ST-Hebung in aVR und/oder V1 | „Left main or three-vessel disease“ | ECGpedia – Myocardial Infarction; vgl. ESC 2023 ACS |

**Unterscheidung bei inferiorem Infarkt: RCA oder Ramus circumflexus (RCX/LCx)?**

| Merkmal | Hinweis auf | Treffsicherheit | Quelle |
|---|---|---|---|
| ST-Hebung in III höher als in II | RCA | Sensitivität 89 %, Spezifität 68 % | ECGpedia – Myocardial Infarction (Metaanalyse Zhou 2022) |
| ST-Senkung in aVL tiefer als in I | RCA | Sensitivität 82 %, Spezifität 69 % | ECGpedia – Myocardial Infarction |
| Beide Zeichen zusammen | RCA | Sensitivität 80 %, Spezifität 92 % | ECGpedia – Myocardial Infarction |
| ST-Hebung in V5 oder V6 | Ramus circumflexus | Sensitivität 61 %, Spezifität 82 % | ECGpedia – Myocardial Infarction |
| ST-Hebung III > II plus ST-Senkung in I und/oder aVL (> 1 mm) | distale RCA | Sensitivität 90 %, Spezifität 71 % | ECGpedia – Inferior MI |
| Zusätzlich ST-Hebung in V1 und/oder V4R | proximale RCA | Sensitivität 79 %, Spezifität 100 % | ECGpedia – Inferior MI |
| ST-Hebung in I, aVL, V5, V6 plus ST-Senkung in V1–V3 | Ramus circumflexus | Sensitivität 83 %, Spezifität 96 % | ECGpedia – Inferior MI |
| Rechtsventrikulärer Infarkt | proximale RCA | „ST-elevation >1 mm in lead V4 right“ | ECGpedia – Right Ventricle MI |
| ⚠️ Abweichung | Die beiden ECGpedia-Seiten nennen für ähnliche RCA-Zeichen unterschiedliche Zahlen zur Treffsicherheit (89 %/68 % bzw. 90 %/71 %). Grundlage sind verschiedene Studien. | – | ECGpedia |

**Hinweis auf eine hochgradige proximale RIVA/LAD-Stenose (Wellens-Syndrom)**
- Symmetrische, tief negative T-Wellen (tief bedeutet „>2 mm“) oder biphasische T-Wellen in V2–V3 im schmerzfreien Intervall, ohne deutliche ST-Hebung und ohne R-Verlust (Wikipedia – Wellens' syndrome; ECGpedia).
- Auch die ESC 4. UDMI 2018 nennt bei LAD-Verschluss symmetrische, oft tiefe T-Negativierungen („> 2 mm“) in den vorderen Brustwandableitungen.

---

## 3. Zustand nach Myokardinfarkt

### Kurzbeschreibung
Nach einem abgelaufenen Infarkt zeigt das EKG laut LITFL oft tiefe Q-Zacken und negative oder biphasische T-Wellen in den betroffenen Ableitungen. Bleibt die ST-Hebung zusammen mit tiefen Q-Zacken bestehen, spricht das für ein Aneurysma der linken Kammer. Auf Anweisung des Teams gelten für Q-Zacken und T-Negativierungen die Werte der ESC aus der Universal Definition of Myocardial Infarction, 5. Auflage 2026 (aktuell) und ergänzend 4. Auflage 2018.

### Typische EKG-Merkmale
- Tiefe Q-Zacken in V1–3 bei altem anteroseptalem Infarkt (LITFL – Anterior MI, Beispiel 5).
- Auffällige Q-Zacken und T-Negativierung in I und aVL bei altem lateralem Infarkt (LITFL – Anterior MI, Beispiel 5).
- Biphasische oder negative T-Wellen in V1–5 (LITFL – Anterior MI, Beispiel 5).
- Verminderte R-Progression, also R-Zacke in V3 unter 3 mm (LITFL – Anterior MI).
- Bleibende ST-Hebung mit tiefen Q-Zacken und negativen T-Wellen in V1–3 spricht für ein Aneurysma der linken Kammer nach anteroseptalem Infarkt (LITFL – ST Segment). Das Muster geht mit ausgedehnter Myokardschädigung einher.
- Die Diagnose eines abgelaufenen Infarkts stützt sich auf pathologische Q-Zacken, mit oder ohne Beschwerden, wenn andere Ursachen ausgeschlossen sind (ESC 4. UDMI 2018).
- Die Aussagekraft ist am höchsten, wenn Q-Zacken in mehreren Ableitungen oder Ableitungsgruppen auftreten (ESC 4. UDMI 2018).
- Kleine Q-Zacken sprechen eher für einen alten Infarkt, wenn in derselben Ableitungsgruppe auch negative T-Wellen vorkommen (ESC 4. UDMI 2018).
- Normal und **nicht** pathologisch (ESC 4. UDMI 2018):
  - kleine septale Q-Zacken in I, aVL, aVF und V4–V6
  - ein QS-Komplex in V1
  - eine kleine Q-Zacke in III bei einer Herzachse zwischen −30° und 0°
- Die Kriterien gelten nur, wenn keine Linkshypertrophie und kein Linksschenkelblock vorliegt. Sie gelten genauso für die Zusatzableitungen V7–V9 (ESC 4. UDMI 2018).

### Schwellenwerte

| Merkmal | Wert | Quelle |
|---|---|---|
| Pathologische Q-Zacke | „Q-wave duration ≥40 ms and/or a depth of ≥25% of the R wave in two contiguous leads“ | ESC 5. UDMI 2026, Tabelle 5 |
| ⚠️ Abweichung | Innerhalb der ESC 5. UDMI 2026: Die Tabelle verlangt das Kriterium „in two contiguous leads“, der Fließtext „in the same lead“. | ESC 5. UDMI 2026 |
| Q-Zacke mit hoher Aussagekraft | „> 0.04 s“ | ESC 4. UDMI 2018 |
| Kleine Q-Zacke, Hinweis auf alten Infarkt | „≥ 0.02 s and < 0.03 s that are ≥ 1 mm deep“, besonders zusammen mit negativen T-Wellen in derselben Ableitungsgruppe | ESC 4. UDMI 2018 |
| Normale septale Q-Zacke | „< 0.03 s and < 0.25 of the R-wave amplitude“ (I, aVL, aVF, V4–V6) | ESC 4. UDMI 2018 |
| Normale Q-Zacke in III | „< 0.03 s and < 0.25 of the R wave amplitude“ bei Herzachse zwischen −30° und 0° | ESC 4. UDMI 2018 |
| QS in V1 | „A QS complex in lead V1 is normal.“ | ESC 4. UDMI 2018 |
| T-Negativierung (Ischämie) | „New or dynamic T-wave inversion ≥1 mm in two contiguous leads“ | ESC 5. UDMI 2026, Tabelle 5 |
| ⚠️ Abweichung | Die Tabelle der ESC 5. UDMI 2026 nennt **≥ 1 mm**, ihr Fließtext **> 1 mm**. | ESC 5. UDMI 2026 |
| Tiefe T-Negativierung bei LAD-Verschluss | „> 2 mm“ in den vorderen Brustwandableitungen | ESC 4. UDMI 2018 |
| Verminderte R-Progression | „R wave height < 3mm in V3“ | LITFL – Anterior MI |
| Verlust der R-Amplitude in den Brustwandableitungen | ohne Zahl, laut ESC „a less specific finding“ | ESC 4. UDMI 2018 |
| R-Zacke in V1–V2 / R/S-Verhältnis | Keine Angabe in den Quellen gefunden (die Tabellenzeilen der 4. UDMI waren nicht lesbar) | – |

---

## 4. Abnormaler Herzschlag / Rhythmusstörungen

### Kurzbeschreibung
Dieser Abschnitt umfasst Vorhofflimmern, Vorhofflattern, AV-Blockierungen, Extrasystolen sowie Sinusbradykardie und Sinustachykardie. Die ESC definiert Vorhofflimmern im EKG über fehlende regelmäßige P-Wellen und eine unregelmäßige Kammeraktion. Die genauen ESC-Definitionen der AV-Blöcke stehen in einer Zusatztabelle, die nicht abrufbar war.

### Typische EKG-Merkmale

**Vorhofflimmern**
- Absolut unregelmäßiger Rhythmus („Irregularly irregular“) ohne geordnete P-Wellen und ohne isoelektrische Grundlinie (LITFL).
- QRS meist schmal, außer bei vorbestehendem Schenkelblock oder akzessorischer Leitungsbahn (LITFL).
- Flimmerwellen werden nach Amplitude als fein oder grob eingeteilt (LITFL).
- ESC: keine erkennbaren regelmäßigen P-Wellen, unregelmäßige Kammeraktivierung, kein festes Muster der RR-Abstände (ESC 2024 AF).
- ESC: Die Diagnose muss durch ein EKG belegt sein (12-Kanal-EKG oder andere EKG-Geräte). Ein 12-Kanal-EKG wird bei allen Patienten mit Vorhofflimmern empfohlen (ESC 2024 AF) **[prüfen]**.

**Vorhofflattern**
- Regelmäßige Vorhofaktion um 300/min (LITFL).
- Sägezahnmuster mit negativen Flatterwellen in II, III und aVF. In V1 sind die Flatterwellen bei der typischen Form positiv (LITFL).
- Die Kammerfrequenz ergibt sich aus dem Überleitungsverhältnis. An Flattern mit 2:1-Überleitung denken, wenn eine sehr gleichmäßige Schmalkomplex-Tachykardie um 150/min vorliegt (LITFL).

**AV-Block I°**
- Laut Lehrbuch ist eine abnorm verlängerte Überleitungszeit (PQ-Zeit) ein Zeichen für einen AV-Block. Die normale PQ-Zeit beträgt 120 bis 200 ms und ist konstant (BASICS Kardiologie 2010, S. 18; gleich der Team-Vorgabe). Die ausführliche AV-Block-Seite des Lehrbuchs (S. 80) ist im Auszug nicht enthalten.
- Eine eigene Definition mit Grenzwert fehlt in den Quellen (LITFL-Seite nicht abrufbar, ESC-Definition in einer nicht abrufbaren Zusatztabelle).

**AV-Block II° Typ Mobitz I (Wenckebach)**
- Keine Angabe in den Quellen gefunden (LITFL-Seite nicht abrufbar, ESC-Definition in einer nicht abrufbaren Zusatztabelle).

**AV-Block II° Typ Mobitz II**
- Einzelne P-Wellen werden nicht übergeleitet, ohne dass sich die PQ-Zeit vorher fortschreitend verlängert (LITFL).
- Die PQ-Zeit der übergeleiteten Schläge bleibt konstant (LITFL).
- Die Pause um den ausgefallenen Schlag ist ein genaues Vielfaches des vorangehenden RR-Abstands (LITFL).
- Meist liegt eine strukturelle Herzerkrankung zugrunde, oft zusammen mit Linksschenkelblock oder bifaszikulärem Block. Das Risiko, in einen kompletten AV-Block überzugehen, ist erhöht (LITFL).
- Die ESC fasst Mobitz II, 2:1-Block und höhergradigen AV-Block in einer Gruppe zusammen. Höhergradig heißt: P:QRS-Verhältnis 3:1 oder höher (ESC 2021 Schrittmacher).

**AV-Block III° (kompletter AV-Block)**
- Vorhöfe und Kammern schlagen unabhängig voneinander (AV-Dissoziation). Kein Vorhofimpuls wird übergeleitet (LITFL).
- Langsame Kammerfrequenz mit Ersatzrhythmus aus dem AV-Knoten-Bereich oder aus der Kammer (LITFL).
- In den LITFL-Beispielen ist die Vorhoffrequenz meist höher als die Kammerfrequenz.
- Laut LITFL besteht ein hohes Risiko für einen Kammerstillstand. Eine dringende Schrittmacherversorgung ist nötig.
- Frequenz der Ersatzrhythmen laut Lehrbuch: aus dem AV-Knoten 40 bis 60/min, aus der Kammer 20 bis 40/min mit breitem QRS über 120 ms (BASICS Kardiologie 2010, S. 17).

**Ventrikuläre Extrasystole (VES)**
- Vorzeitiger Schlag mit breitem, verformtem QRS-Komplex (LITFL).
- ST-Strecke und T-Welle verlaufen gegensinnig zum QRS. Meist folgt eine vollständige kompensatorische Pause (LITFL).
- Muster: Bigeminus, Trigeminus, Quadrigeminus. Salven von 3 bis 30 Schlägen gelten als nicht anhaltende Kammertachykardie (LITFL).

**Supraventrikuläre (atriale) Extrasystole (SVES)**
- Vorzeitige, verformte P-Welle, meist gefolgt von einem normalen, schmalen QRS (LITFL).
- Die P-Welle kann in der vorangehenden T-Welle verborgen sein (LITFL).
- Die Pause danach ist **keine** vollständige kompensatorische Pause. Das unterscheidet sie von der VES (LITFL).

**Sinusbradykardie**
- Sinusrhythmus mit einer Frequenz unter dem Grenzwert für Erwachsene oder unter dem Altersbereich bei Kindern (LITFL).

**Sinustachykardie**
- Keine Angabe in den Quellen gefunden (LITFL-Seite nicht abrufbar). Der allgemeine Tachykardie-Grenzwert steht in Abschnitt 1.

### Schwellenwerte

| Merkmal | Wert | Quelle |
|---|---|---|
| Vorhofflimmern: QRS | „QRS complexes usually < 120ms“ | LITFL – Atrial Fibrillation |
| Vorhofflimmern: feine Flimmerwellen | „amplitude < 0.5mm“ | LITFL – Atrial Fibrillation |
| Vorhofflimmern: grobe Flimmerwellen | „amplitude > 0.5mm“ | LITFL – Atrial Fibrillation |
| Vorhofflimmern: häufige Kammerfrequenz | „~ 110 – 160“ | LITFL – Atrial Fibrillation |
| Vorhofflimmern mit schneller Überleitung | „ventricular rate is > 100 bpm“ | LITFL – Atrial Fibrillation |
| Vorhofflimmern, langsam | „ventricular rate < 60 bpm“ | LITFL – Atrial Fibrillation |
| Vorhofflimmern bei WPW | „Rate > 200 bpm“ | LITFL – Atrial Fibrillation |
| Paroxysmales Vorhofflimmern | „Self terminating episode < 7 days“ | LITFL – Atrial Fibrillation |
| Persistierendes Vorhofflimmern | „duration > 7 days“ | LITFL – Atrial Fibrillation |
| Lang anhaltend persistierend | „> 1 year“ | LITFL – Atrial Fibrillation |
| Vorhofflimmern: Mindestdauer im EKG | „The minimum duration … is not clear and depends on the clinical context.“ | ESC 2024 AF |
| Vorhofflimmern: Episodendauer mit klinischer Relevanz | „Periods of 30 s or more may indicate clinical concern“ | ESC 2024 AF |
| Dauer eines Standard-12-Kanal-EKGs | „A standard 12-lead ECG measures 10 s“ | ESC 2024 AF **[prüfen]** |
| Vorhofflattern: Vorhoffrequenz | „~300 bpm“ (Bereich „200-400“) | LITFL – Atrial Flutter |
| Vorhofflattern: Kammerfrequenz je Block | „2:1 block = 150 bpm“, „3:1 block = 100 bpm“, „4:1 block = 75 bpm“ | LITFL – Atrial Flutter |
| Vorhofflattern 2:1, Hinweis | „Narrow complex tachycardia at 150 bpm (range 130-170)“ | LITFL – Atrial Flutter |
| AV-Block I°: PQ-Zeit | Keine Angabe in den Quellen gefunden | – |
| Deutliche PQ-Verlängerung | „≥300 ms“ | ESC 2021 Schrittmacher **[prüfen]** |
| Mobitz II: Lage der Blockierung | „around 75%“ unterhalb des His-Bündels (breiter QRS), „remaining 25%“ im His-Bündel (schmaler QRS) | LITFL – Mobitz II |
| Mobitz II: Asystolie-Risiko | „around 35% per year“ | LITFL – Mobitz II |
| Höhergradiger AV-Block | P:QRS-Verhältnis „3:1 or higher“ | ESC 2021 Schrittmacher |
| AV-Block III°: Kammerfrequenz | Keine feste Grenze genannt. Beispiele auf der Seite: „~40 bpm“, „~ 38 bpm“, „~ 27 bpm“, „only 15 bpm“ | LITFL – Complete Heart Block |
| VES: QRS-Breite | „Broad QRS complex (≥ 120 ms)“ | LITFL – PVC |
| VES: häufig | „more than 5 PVCs per minute on the routine ECG“ | LITFL – PVC |
| VES im Langzeit-EKG: häufig | „more than 10-30 per hour“ | LITFL – PVC |
| Nicht anhaltende Kammertachykardie | „3-30 consecutive PVCs with a rate >100bpm“ | LITFL – PVC |
| Kompensatorische Pause bei VES | „equal to double the preceding R-R interval“ | LITFL – PVC |
| SVES: QRS | „< 120 ms“ | LITFL – PAC |
| SVES: PQ-Zeit | „PR interval ≥ 120 ms“ (bei „< 120 ms“: junktionale Extrasystole) | LITFL – PAC |
| SVES: Pause | „not equal to double the preceding RR interval“ | LITFL – PAC |
| Sinusbradykardie | „< 60 bpm in adults“ | LITFL – Sinus Bradycardia |
| Pausen bei Gesunden | „pauses >2.5 s are uncommon“ | ESC 2021 Schrittmacher **[prüfen]** |

---

## Offene Lücken

Folgende Werte fehlen, weil die passende Seite nicht abrufbar war. Das Team sollte sie von Hand nachtragen, mit Quellenangabe:

- ~~Lagetyp~~: ergänzt aus BASICS Kardiologie 2010
- R-Zacke in V1–V2 bzw. R/S-Verhältnis beim alten Hinterwandinfarkt (Tabellenzeilen der ESC 4. UDMI 2018 nicht lesbar)
- AV-Block I° und Mobitz I (LITFL; ESC 2021 Supplementary Table 1). Hinweis: Die vom Team vorgegebene PQ-Obergrenze von 200 ms steht in Abschnitt 1.
- Sinustachykardie (LITFL)
- Alle mit **[prüfen]** markierten ESC-Werte gegen den Volltext abgleichen

---

## Quellenverzeichnis

Alle Quellen wurden am **27.11.2026** abgerufen. Die LITFL-Inhalte stehen laut Seitenfuß unter der Lizenz CC BY-NC-SA 4.0.

### LITFL ECG Library (gelesen)
- ECG Library (Übersicht): https://litfl.com/ecg-library/
- Normal Sinus Rhythm: https://litfl.com/normal-sinus-rhythm-ecg-library/
- ECG Rate Interpretation: https://litfl.com/ecg-rate-interpretation/
- QT Interval: https://litfl.com/qt-interval-ecg-library/
- ST Segment: https://litfl.com/st-segment-ecg-library/
- Anterior Myocardial Infarction: https://litfl.com/anterior-myocardial-infarction-ecg-library/
- Atrial Fibrillation: https://litfl.com/atrial-fibrillation-ecg-library/
- Atrial Flutter: https://litfl.com/atrial-flutter-ecg-library/
- AV Block 2nd degree Mobitz II: https://litfl.com/av-block-2nd-degree-mobitz-ii-hay-block/
- AV Block 3rd degree: https://litfl.com/av-block-3rd-degree-complete-heart-block/
- Premature Ventricular Complex: https://litfl.com/premature-ventricular-complex-pvc-ecg-library/
- Premature Atrial Complex: https://litfl.com/premature-atrial-complex-pac/
- Sinus Bradycardia: https://litfl.com/sinus-bradycardia-ecg-library/

### LITFL ECG Library (nicht abrufbar, Fehler 403)
- https://litfl.com/pr-interval-ecg-library/
- https://litfl.com/qrs-interval-ecg-library/
- https://litfl.com/ecg-axis-interpretation/
- https://litfl.com/myocardial-infarction-ecg-library/
- https://litfl.com/inferior-stemi-ecg-library/
- https://litfl.com/lateral-stemi-ecg-library/
- https://litfl.com/posterior-myocardial-infarction-ecg-library/
- https://litfl.com/q-wave-ecg-library/
- https://litfl.com/t-wave-ecg-library/
- https://litfl.com/first-degree-heart-block-ecg-library/
- https://litfl.com/av-block-2nd-degree-mobitz-i-wenckebach-phenomenon/
- https://litfl.com/sinus-tachycardia-ecg-library/

### European Society of Cardiology (ESC)
- **2023 ESC Guidelines for the management of acute coronary syndromes.** Eur Heart J 2023;44(38). doi:10.1093/eurheartj/ehad191
  - https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Acute-Coronary-Syndromes-ACS-Guidelines
  - https://academic.oup.com/eurheartj/article-lookup/doi/10.1093/eurheartj/ehad191
- **2024 ESC Guidelines for the management of atrial fibrillation.** Eur Heart J 2024;45(36). doi:10.1093/eurheartj/ehae176
  - https://www.escardio.org/guidelines/clinical-practice-guidelines/all-esc-practice-guidelines/atrial-fibrillation/
  - https://academic.oup.com/eurheartj/article-lookup/doi/10.1093/eurheartj/ehae176
- **2021 ESC Guidelines on cardiac pacing and cardiac resynchronization therapy.** Eur Heart J 2021;42(35). doi:10.1093/eurheartj/ehab364
  - https://www.escardio.org/guidelines/clinical-practice-guidelines/all-esc-practice-guidelines/cardiac-pacing-and-cardiac-resynchronization-therapy/
  - https://academic.oup.com/eurheartj/article-lookup/doi/10.1093/eurheartj/ehab364
- **Fifth Universal Definition of Myocardial Infarction (2026).** Eur Heart J. doi:10.1093/eurheartj/ehag101 (Abschnitt 14, Tabelle 5)
  - https://www.escardio.org/guidelines/clinical-practice-guidelines/all-esc-practice-guidelines/universal-definition-myocardial-infarction/
  - https://academic.oup.com/eurheartj/article-lookup/doi/10.1093/eurheartj/ehag101
- **Fourth Universal Definition of Myocardial Infarction (2018).** Eur Heart J 2019;40:237. doi:10.1093/eurheartj/ehy462 (Fließtext gelesen; Zeilen der Tabellen 2 und 3 nicht lesbar)
  - https://academic.oup.com/eurheartj/article-lookup/doi/10.1093/eurheartj/ehy462

### Lehrbuch (auf Anweisung des Teams, 27.11.2026)
- **BASICS Kardiologie**, Elsevier, 2010, Kapitel „Elektrokardiografie I–III“, S. 14–18. Lokaler Auszug: `Copped22.pdf` (6 Seiten, eingescannt, teilweise schlecht lesbar). Übernommen wurden nur Zahlen und kurze Fakten. Unleserliche Stellen sind gekennzeichnet. Hinweis: Das Buch ist von 2010 und damit älter als die übrigen Quellen.

### Weitere Quellen (nur Zuordnung zu den Herzkranzgefäßen, auf Anweisung des Teams)
- ECGpedia – Myocardial Infarction: https://en.ecgpedia.org/index.php?title=Myocardial_Infarction
- ECGpedia – Inferior MI: https://en.ecgpedia.org/wiki/Inferior_MI
- ECGpedia – Right Ventricle MI: https://en.ecgpedia.org/wiki/Right_Ventricle_MI
- ECGwaves – Lateral myocardial infarction (teilweise hinter Bezahlschranke): https://ecgwaves.com/articles/lateral-myocardial-infarction
- Wikipedia – Wellens' syndrome: https://en.wikipedia.org/wiki/Wellens%27_syndrome
- Wikipedia – Electrocardiography in myocardial infarction: https://en.wikipedia.org/wiki/Electrocardiography_in_myocardial_infarction
- Nicht abrufbar: LITFL inferior/lateral/posterior/RV/high-lateral STEMI (403), Geeky Medics (403), NCBI StatPearls (Captcha)
