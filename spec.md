# spec.md – Medizinische Spezifikation EKG-AI

> **ENTWURF – nicht ärztlich freigegeben.**
> Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung.
>
> Stand 27.11.2026.
> **Arbeitsteilung:** Die KI **misst nur** (Messwerte + Schlag-Zeitstrahl, Anweisung in `prompt/system.md`).
> Die **Ampel vergibt die App lokal** mit dem Regelwerk in `public/index.html` (Abschnitt „REGELWERK“), das die Werte dieser Datei 1:1 umsetzt.
> Jede ausgelöste Regel wird in der App mit Verweis auf den Abschnitt hier angezeigt.
> **Herkunft der Werte:**
> - **[Team]** = Vorgabe des Teams bzw. aus `SPICKZETTEL.md`, `entwurf.md`, `daten/QUELLEN.md`
> - **[Doku]** = in `ekg_wissen_DOKUMENTATION.md` genannt
> - **[Claude]** = Vorschlag von Claude aus allgemeinem Leitlinienwissen (v. a. ESC ACS 2023, 4. Universal Definition of MI 2018), auf ausdrückliche Anweisung des Teams. **Nicht aus `ekg_wissen.md` – bitte besonders prüfen.**
>
> Regel: Ändert sich hier ein Wert, wird das REGELWERK in `public/index.html` wortgetreu nachgezogen.

**Fertig, wenn** (Spickzettel Block 2): die Ampel-Definition von zwei Personen gegengelesen ist → Abschnitt 10.

---

## 1. Zweck und Grenzen
- Die App liefert aus einem EKG-Foto einen **strukturierten Befundvorschlag** mit Ampel. Einsatzbereich: Präklinik.
- Kein Medizinprodukt, kein Ersatz für ärztliche Beurteilung. Nur öffentliche Testdaten (`daten/QUELLEN.md`). [Team]
- Klinische Angaben (Alter, Geschlecht, Symptome) fehlen in der Regel.

## 2. Ampel-Definition
| Farbe | Bedeutung [Team] | Wann? [Claude] |
|---|---|---|
| **ROT** | zeitkritisch | Mindestens ein Befund aus Abschnitt 6.1 |
| **GELB** | auffällig | Kein ROT-Befund, aber mindestens ein Befund aus Abschnitt 6.2 |
| **GRÜN** | keine akut kritischen Zeichen | Sinusrhythmus 60–100/min, alle Werte normal, keine ROT- oder GELB-Befunde |
| **GRAU** | nicht beurteilbar | Abschnitt 4 |

Rangfolge: GRAU vor ROT vor GELB vor GRÜN. Es zählt der schwerste Befund. [Claude]

## 3. Sichere Seite [Claude – Entscheidung Team]
- **Übertriage:** Unsicher zwischen zwei Farben → die **höhere** Stufe wählen und den Grund in `unsicherheiten` nennen.
- Ein kritischer Befund wird nie wegen schlechter Bildqualität auf GRÜN gesetzt: dann ROT oder GELB mit niedriger Konfidenz, oder GRAU.
- **Vollständigkeit statt pauschalem „mäßig → GELB“** (auf Anweisung des Teams, 27.11.):
  - Wesentlich für eine Entscheidung sind: ST-Werte aller 12 Ableitungen, Zeitstrahl (Frequenz), PQ, QRS, QT. Optional: Achse, Schenkelblock.
  - Fehlt etwas Wesentliches oder meldet die KI es als **unsicher**, gibt es **keine endgültige Ampel**: ohne bisherigen Befund → **OFFEN** („noch nicht entscheidbar“), mit GELB-Befund → **GELB vorläufig**.
  - Die App fordert dann **gezielt ein Foto nach dem anderen** an (Brustwand → Extremitäten → Rhythmusstreifen), jeweils mit Kontroll-Ableitung, und bewertet nach jedem Foto neu.
  - **ROT wird immer sofort gezeigt**, ohne auf weitere Fotos zu warten. GRAU (Abschnitt 4) bleibt GRAU – dann ist ein komplett neues Foto nötig.
  - Nach 3 Versuchen für dasselbe Foto (und jederzeit) kann man „Ohne diese Punkte entscheiden“ – die Ampel wird dann aus den vorhandenen Werten vergeben, mit deutlichem Hinweis, was gefehlt hat.
  - Die frühere Regel „Bildqualität mäßig oder Frequenz nicht bestimmbar → GELB“ entfällt.
  - **Weitere Wege, wenn ein Foto nicht reicht** (auf Anweisung des Teams):
    - **✍ Werte selbst eingeben:** Formular nur mit den fehlenden Feldern (ST je Ableitung in mm wie auf dem Papier, Herzfrequenz, PQ/QRS/QT in ms, Achse, Schenkelblock). Eingaben werden mit denselben Plausibilitätsgrenzen geprüft, als „✍ von Hand“ markiert und wie gemessene Werte bewertet. Eine von Hand eingegebene Frequenz ersetzt den Zeitstrahl; QTc wird dann aus dieser Frequenz berechnet.
    - **📷 Mehrere Fotos auf einmal:** Alle fehlenden Punkte werden je Foto angefragt; jedes Foto wird einzeln geprüft. Übernommen wird ein Foto nur, wenn mindestens eine schon bekannte Ableitung darauf zu sehen ist und übereinstimmt (gleiches EKG).

## 4. Nicht beurteilbar (GRAU)
- Foto ohne EKG → GRAU [Team]
- Unscharfes oder angeschnittenes EKG → GRAU [Team]
- Verzerrt oder überlagert, sodass Rhythmus oder ST-Strecken nicht sicher beurteilbar sind → GRAU [Claude]
- Weniger als die Hälfte der 12 Ableitungen auswertbar → GRAU [Claude]
- Lokale Bildprüfung in der App nicht bestanden (zu dunkel, kein Kontrast, unscharf, zu schräg oder keine EKG-Kurve gefunden) → GRAU. Die technischen Grenzen der Bildprüfung stehen in `public/index.html` (Konstante `PRUEF`); sie sind keine medizinischen Werte. [Claude]
- Fehlen nur einzelne Ableitungen, ist ein kritischer Befund aber sichtbar: **nicht** GRAU, sondern nach Befund einstufen und Einschränkung nennen. [Claude]

**Noch offen** (aus `entwurf.md`): Soll „Kurve stimmt nicht“ in der Kontrollgrafik automatisch zu GRAU führen? - [ ] ja  - [ ] nein

## 5. Ablesen und Normwerte (Erwachsene)

### 5.1 Ablesen
| Merkmal | Festlegung | Herkunft |
|---|---|---|
| Papiervorschub / Verstärkung | 25 mm/s, 10 mm/mV, außer im Bild steht etwas anderes; Eichzacke prüfen | [Claude] · ⚠️ [Doku]: LITFL 25 mm/s, Lehrbuch 50 mm/s |
| Kästchen | 1 mm = 40 ms = 0,1 mV; 5 mm = 200 ms | [Claude] |
| Frequenz | regelmäßig: 300 ÷ große Kästchen zwischen zwei R; unregelmäßig: QRS in 10 s × 6 | [Claude] |
| Benachbarte Ableitungen | inferior II, III, aVF · lateral I, aVL, V5, V6 · septal V1, V2 · anterior V3, V4 · zusätzlich Brustwand in Reihenfolge: V2–V3 und V4–V5 | [Claude] |
| Frequenz und QTc | lokal berechnet: Frequenz = 60 ÷ Median der RR-Abstände aus dem Zeitstrahl; QTc nach Bazett (QT ÷ √RR) | [Claude] |

### 5.2 Normwerte
| Merkmal | Normal | Auffällig | Herkunft |
|---|---|---|---|
| Herzfrequenz | 60–100/min | < 60 Bradykardie, > 100 Tachykardie | [Claude], „> 100 bpm“ [Doku] · ⚠️ LITFL nennt auch 50/min als Untergrenze → **entschieden für 60/min** |
| PQ-Zeit | 120–200 ms | > 200 ms AV-Block I°; < 120 ms mit Delta-Welle: Präexzitation | 120–200 ms [Team/Doku]; Rest [Claude] |
| QRS-Breite | < 120 ms | ≥ 120 ms breiter QRS | [Claude] |
| QTc | ≤ 450 ms (Männer), ≤ 460 ms (Frauen) | > 460 ms verlängert; ≥ 500 ms deutlich verlängert | [Claude] |
| ST-Strecke | isoelektrisch | siehe Abschnitt 6 | [Claude] |

Lagetyp [Claude]: überdrehter Linkstyp < −30° · Linkstyp −30° bis +30° · Indifferenztyp +30° bis +60° · Steiltyp +60° bis +90° · Rechtstyp +90° bis +120° · überdrehter Rechtstyp > +120°.
→ mit den Lagetyp-Werten aus BASICS Kardiologie S. 14–18 in `ekg_wissen.md` abgleichen.

## 6. Befunde je Ampelfarbe

### 6.1 ROT – zeitkritisch [Claude]
- **ST-Hebung (STEMI-Kriterien, ESC):** neue ST-Hebung am J-Punkt in ≥ 2 benachbarten Ableitungen: ≥ 1 mm in allen Ableitungen außer V2–V3; in V2–V3 ≥ 2 mm (Männer ≥ 40 J.), ≥ 2,5 mm (Männer < 40 J.), ≥ 1,5 mm (Frauen).
  **Festlegung:** Da Alter und Geschlecht meist unbekannt sind, in V2–V3 bereits ab ≥ 1,5 mm ROT.
- **STEMI-Äquivalente:**
  - ST-Senkung ≥ 1 mm in ≥ 6 Ableitungen + ST-Hebung in aVR und/oder V1 (Hauptstamm-/Mehrgefäßischämie)
  - ST-Senkung V1–V3 mit hohen R-Zacken und aufrechten T-Wellen (Hinterwandinfarkt)
  - De-Winter-Muster: aszendierende ST-Senkung ≥ 1 mm am J-Punkt in V1–V6 mit hohen, symmetrischen T-Wellen
  - Linksschenkelblock mit ischämietypischen ST-Veränderungen (z. B. konkordante ST-Hebung ≥ 1 mm)
- **Lebensbedrohliche Rhythmen:** Kammerflimmern, Kammerflattern, Asystolie · Breitkomplextachykardie (QRS ≥ 120 ms, > 100/min), bis zum Beweis des Gegenteils als VT werten · Torsade de pointes · AV-Block III° · AV-Block II° Mobitz II, 2:1 oder höhergradig · Bradykardie < 40/min · Tachykardie > 150/min · unregelmäßige Breitkomplextachykardie mit wechselnder QRS-Form (Vorhofflimmern bei Präexzitation)
- **Hinweis auf Hyperkaliämie:** hohe, spitze, schmalbasige T-Wellen + breiter QRS, oder sinuswellenartiges EKG
- **QTc ≥ 500 ms**

### 6.2 GELB – auffällig [Claude]
- Vorhofflimmern oder -flattern mit 40–150/min
- Sinusbradykardie 40–59/min, Sinustachykardie 101–150/min
- AV-Block I° (PQ > 200 ms) – schließt Lücke [Doku]: „keine eigene Definition mit Grenzwert“
- AV-Block II° Mobitz I (Wenckebach): PQ wird länger, bis eine Überleitung ausfällt – schließt Lücke [Doku]: „keine Angabe gefunden“
- Rechts- oder Linksschenkelblock ohne ischämietypische ST-Veränderung
- Präexzitation (PQ < 120 ms mit Delta-Welle) bei normaler Frequenz
- **Abgelaufener Infarkt (4. UDMI 2018):**
  - pathologische Q-Zacke: V2–V3 jede Q > 20 ms oder QS; übrige Ableitungen Q ≥ 30 ms und ≥ 1 mm tief oder QS, jeweils in ≥ 2 benachbarten Ableitungen
    ⚠️ [Doku]: ESC UDMI 2026 widerspricht sich (Tabelle „zwei benachbarte Ableitungen“, Text „dieselbe Ableitung“) → **entschieden für ≥ 2 benachbarte Ableitungen**
  - R ≥ 40 ms in V1–V2 mit R/S ≥ 1 und aufrechter T-Welle (alter Hinterwandinfarkt), ohne Schenkelblock – schließt Lücke [Doku]: „R/S-Kriterium nicht lesbar“
- ST-Senkung ≥ 0,5 mm in ≥ 2 benachbarten Ableitungen, die ROT nicht erfüllt
- T-Negativierung ≥ 1 mm in ≥ 2 benachbarten Ableitungen mit deutlicher R-Zacke oder R/S > 1
  ⚠️ [Doku]: ESC UDMI 2026 Tabelle „≥ 1 mm“ vs. Text „> 1 mm“ → **entschieden für ≥ 1 mm**
- QTc > 460 ms und < 500 ms
- Häufige Extrasystolen, überdrehter Links- oder Rechtstyp, Zeichen der Linksherzhypertrophie

### 6.3 GRÜN [Claude]
Sinusrhythmus 60–100/min, Normwerte, keine ROT- oder GELB-Befunde. Normvarianten (z. B. Steiltyp bei Jüngeren, einzelne Extrasystole, isolierte T-Negativierung in III oder aVR) bleiben GRÜN, werden aber genannt.

### Zuordnung der Datensatz-Klassen (zur Orientierung beim Testen)
| Klasse (`daten/mendeley_ekg_bilder/`) | Erwartete Ampel |
|---|---|
| normal | GRÜN |
| myokardinfarkt | ROT |
| zustand_nach_myokardinfarkt | GELB |
| abnormaler_herzschlag | GELB oder ROT, je nach Rhythmus (Sammelbegriff, keine Einzeldiagnose) |

## 7. Infarktlokalisation [Claude]
Nur bei ST-Hebung oder Q-Zacken angeben.

| Ableitungen | Region | Wahrscheinliches Gefäß |
|---|---|---|
| V1–V2 | septal | RIVA (LAD) |
| V3–V4 | anterior | RIVA (LAD) |
| V1–V4/V5 | anteroseptal / Vorderwand | RIVA (LAD), proximal |
| I, aVL, V5–V6 | lateral | RCX oder Diagonalast |
| II, III, aVF | inferior | meist RCA, seltener RCX |
| ST-Senkung V1–V3 + hohe R | posterior | RCX oder RCA |

Hinweis auf RCA bei inferiorem Infarkt: ST-Hebung in III größer als in II, ST-Senkung in I und aVL.
⚠️ [Doku]: LITFL ordnet V1–2 dem Septum und V3–4 der Vorderwand zu, das Lehrbuch V1–V2 der Vorderwand und V3–V4 anteroseptal → **entschieden für LITFL**.
⚠️ [Doku]: ECGpedia nennt für RCA-Zeichen unterschiedliche Treffsicherheiten – daher nur als „Hinweis“ formuliert.

## 8. Handlungshinweis [Team · lokale SOP]
| Farbe | Text |
|---|---|
| ROT | „Akut potenziell lebensbedrohlicher EKG- oder klinischer Befund. Sofortige Notfalltherapie, kontinuierliches Monitoring und unverzügliche Eskalation in die geeignete Schockraum-, Reanimations- oder invasive Versorgungsstruktur.“ |
| GELB | „Potenziell relevanter EKG-Befund ohne aktuelle hämodynamische Instabilität. Ärztliche Reevaluation, Monitoring und zeitnahe weiterführende Diagnostik beziehungsweise kardiologische Abklärung.“ |
| GRÜN | „Kein akuter behandlungsbedürftiger EKG-Befund. Bei klinischer Stabilität hausärztliche Kontrolle bzw. Wiedervorstellung innerhalb von 7 Tagen. Bei neuen oder zunehmenden Beschwerden sofortige Wiedervorstellung.“ |
| GRAU | „Nicht beurteilbar, bitte ergänze fehlende Angaben“ – darunter zeigt die App, WAS fehlt: entweder ein neues Foto (mit Grund, z. B. kein EKG erkennbar, Bildqualität schlecht, Bildprüfung nicht bestanden) oder die fehlenden Angaben (Ableitungen, Zeitstrahl, PQ/QRS/QT), die per Detailfoto oder von Hand ergänzt werden. |

## 9. Ausgabe und Formulierung
- Die KI liefert **keine Ampel und keine Diagnose**, sondern Messwerte (JSON): Bildqualität, Zeitstrahl der Schläge im Rhythmusstreifen (R-Zeitpunkte, P-Wellen, PQ, QRS), Rhythmus-Beobachtungen, Intervalle, Achse, Schenkelblock, je Ableitung ST (mm), T-Negativierung (mm), Q-Zacke (ms/mm), Muster, Unsicherheiten.
- Die App berechnet daraus Frequenz, QTc und Lagetyp, wendet die Regeln aus Abschnitt 4–7 an und zeigt Ampel, ausgelöste Regeln, Handlungshinweis (Abschnitt 8), Zeitstrahl und Messwert-Tabelle.
- Abgleich: Die Frequenz aus dem KI-Zeitstrahl wird mit der lokal gemessenen Kurve (Schritt 2) verglichen; Abweichung > 15 % wird als Warnung angezeigt. [Claude]
- **Nicht erkannte Punkte:** Kann die KI einzelne Ableitungen, den Zeitstrahl, PQ/QRS/QT, die Achse oder den Schenkelblock nicht messen, listet die App genau diese Punkte und bietet ein **Detailfoto** an. Es geht mit einer **separaten Anfrage** an die KI, die nur diese Punkte misst; die Werte werden übernommen und die Ampel lokal neu berechnet. (Nicht angeboten bei ROT, um keine Zeit zu verlieren.) [Claude]
- **Plausibilitätsprüfung der KI-Werte** (technisch, Konstante `PLAUSI` in `public/index.html`) [Claude]:
  - Werte außerhalb dieser Bereiche gelten als nicht erkannt (→ Detailfoto möglich): PQ 60–400 ms, QRS 40–250 ms, QT 200–700 ms, Achse −180° bis +180°, ST −10 bis +10 mm, T-Negativierung 0–15 mm, Q-Dauer 0–120 ms, Q-Tiefe 0–25 mm, R-Dauer 0–120 ms, R/S 0–30, Frequenz aus dem Zeitstrahl 20–300/min; Schläge außerhalb des Streifens oder < 0,2 s Abstand werden entfernt.
  - Widersprüche (z. B. Flimmerwellen + P vor jedem QRS, Asystolie + QRS-Komplexe, Schenkelblock + QRS < 100 ms, QRS-Intervall vs. Einzelschläge > 40 ms) → die **ernstere Deutung bleibt**, deutliche Warnung in der App (bei QRS wird der breitere Wert verwendet).
- **Papiervorschub / Verstärkung:** Meldet die KI 50 mm/s oder 5/20 mm/mV, rechnet die lokale Kurve damit; mm-Werte der KI werden auf 10 mm/mV umgerechnet (Grenzwerte in Abschnitt 6 gelten für 10 mm/mV). Warnung in der App. [Claude]
- **Detailfoto vom selben EKG:** Eine bereits gemessene Kontroll-Ableitung wird auf dem Detailfoto mitgemessen. Weicht sie ab (ST > 1,0 mm, T-Negativierung > 1,5 mm oder QS ja/nein verschieden) oder fehlt sie, werden die Werte **nicht** übernommen. [Claude]
- **Kästchenraster nicht erkannt:** Die App fordert sofort auf, es von Hand festzulegen (zwei Punkte antippen, Abstand 1–10 große Kästchen wählbar). [Claude]
- „Im Zweifel“ (Abschnitt 3) ist lokal über die Vollständigkeitsprüfung umgesetzt (OFFEN / vorläufig + gezielte Foto-Anforderung). Die KI meldet in `unsicher` konkret, welche Teile sie nicht sicher lesen konnte. [Team/Claude]
- Nur die Kurven auswerten; gedruckte Maschinenbefunde, Notizen, farbige Markierungen ignorieren (wegen roter Markierungen in der Infarkt-Klasse, `daten/QUELLEN.md`). [Claude]
- Nicht sicher ablesbar → „nicht beurteilbar“ statt schätzen. Vorsichtig formulieren („Hinweis auf …“), nie „sicher“. [Claude]
- **Offene Frage:** Darf die KI Alter/Geschlecht aus der Kopfzeile des Ausdrucks nutzen? (Im Test bei beispiel_01 geschehen.) - [ ] ja  - [ ] nein

## 10. Noch zu tun vor Freigabe
- [ ] Alle **[Claude]**-Werte gegen `ekg_wissen.md` und die Leitlinien prüfen
- [ ] Mit **[prüfen]** markierte ESC-Werte in `ekg_wissen.md` gegen den Volltext abgleichen
- [ ] Die vier „entschieden für …“-Festlegungen bei ⚠️ bestätigen
- [ ] Offene Fragen in Abschnitt 4 und 9 beantworten

| Rolle | Name | Datum | Gegengelesen |
|---|---|---|---|
| Ärztin / Arzt 1 | | | [ ] |
| Ärztin / Arzt 2 | | | [ ] |
