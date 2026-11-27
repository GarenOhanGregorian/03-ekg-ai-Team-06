# Dokumentation: EKG-Wissensdatei

**Stand:** 27.11.2026

> **Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung.**

## 1. Worum es geht

Die Datei [`ekg_wissen.md`](ekg_wissen.md) sammelt Normwerte und Kriterien für die EKG-Befundung im Hackathon-Prototyp. Sie ist nach den vier Bildklassen des Datensatzes `daten/mendeley_ekg_bilder/` gegliedert:

1. Normales EKG
2. Akuter Myokardinfarkt (inklusive Zuordnung zu den Herzkranzgefäßen)
3. Zustand nach Myokardinfarkt
4. Abnormaler Herzschlag / Rhythmusstörungen

Jeder Abschnitt hat drei Teile: eine Kurzbeschreibung, typische Merkmale als Stichpunkte und eine Tabelle „Merkmal | Wert | Quelle“. Am Ende stehen eine Liste der offenen Lücken und ein Quellenverzeichnis.

## 2. Regeln, nach denen die Datei erstellt wurde

- Zahlen und Grenzwerte sind **wortgetreu** übernommen, meist im englischen Original und in Anführungszeichen. Die Quelle steht direkt dabei.
- Texte sind **zusammengefasst**, nicht kopiert. Grund ist das Urheberrecht.
- Nichts wurde aus eigenem Wissen ergänzt. Wo nichts Verlässliches gefunden wurde, steht „Keine Angabe in den Quellen gefunden“.
- Widersprüche zwischen Quellen sind mit **⚠️ Abweichung** markiert. Beide Angaben stehen nebeneinander.
- **[prüfen]** bedeutet: Der Wert stammt aus einer automatischen Zusammenfassung eines ESC-Volltextes und ist noch nicht Wort für Wort bestätigt.

## 3. Quellen und Entscheidungen des Teams

| Quelle | Wofür genutzt | Festgelegt durch |
|---|---|---|
| LITFL ECG Library (litfl.com) | Normwerte, Infarktmuster, Rhythmusstörungen | ursprünglicher Auftrag |
| ESC-Leitlinien: ACS 2023, Vorhofflimmern 2024, Schrittmacher 2021 | STEMI-Kriterien, Vorhofflimmern, AV-Block | ursprünglicher Auftrag |
| ESC Universal Definition of MI, 5. Auflage 2026 und 4. Auflage 2018 | Q-Zacken, T-Negativierung, ST-Kriterien | Team: „Q-Zacken und T-Negativierungen nach ESC“ |
| Eigene Vorgabe | Normale PQ-Zeit 120 bis höchstens 200 ms | Team |
| ECGpedia, ECGwaves, Wikipedia | Zuordnung der Infarktregion zum Herzkranzgefäß | Team: „selbstständig im Internet suchen“ |
| BASICS Kardiologie (Elsevier 2010), Auszug `Copped22.pdf`, S. 14–18 | Lagetyp, P-Welle, Ersatzrhythmen, Zuordnung der Ableitungen | Team |

**Das vollständige Buch wurde nicht umgewandelt.** Die Datei `[Els.] BASICS Kardiologie (2010).pdf` ist ein urheberrechtlich geschütztes Lehrbuch. Eine vollständige Umwandlung in Markdown wäre eine Abschrift. Aus dem Auszug `Copped22.pdf` wurden deshalb nur Zahlen und kurze Fakten übernommen, jeweils mit Seitenangabe.

## 4. Bekannte Abweichungen (⚠️ in der Datei)

- **Herzfrequenz:** LITFL nennt auf zwei Seiten unterschiedliche Untergrenzen für den Normalbereich, 60/min und 50/min. Auch die Grenze für Bradykardie unterscheidet sich (unter 60/min bzw. unter 50/min).
- **Papiervorschub:** LITFL nennt 25 mm/s als Standard, das Lehrbuch 50 mm/s.
- **Ableitungen:** LITFL ordnet V1–2 dem Septum und V3–4 der Vorderwand zu. Das Lehrbuch nennt V1–V2 Vorderwand und V3–V4 anteroseptal.
- **ESC 5. UDMI 2026, innerer Widerspruch:** Bei der T-Negativierung nennt die Tabelle „≥ 1 mm“ und der Text „> 1 mm“. Bei der Q-Zacke verlangt die Tabelle „zwei benachbarte Ableitungen“ und der Text „dieselbe Ableitung“.
- **ECGpedia:** Zwei Seiten nennen für ähnliche Zeichen, die auf die rechte Kranzarterie (RCA) hinweisen, unterschiedliche Zahlen zur Treffsicherheit.

## 5. Noch offen

- **AV-Block II° Typ Mobitz I (Wenckebach):** Keine Angabe gefunden.
- **AV-Block I°:** Es gibt keine eigene Definition mit Grenzwert. Vorhanden sind nur die PQ-Obergrenze von 200 ms und der Lehrbuchhinweis, dass eine verlängerte PQ-Zeit für einen AV-Block spricht. Die passende Lehrbuchseite (S. 80) fehlt im Auszug.
- **Sinustachykardie:** Die LITFL-Seite war nicht abrufbar. Der allgemeine Grenzwert „> 100 bpm“ steht in Abschnitt 1.
- **R/S-Kriterium in V1–V2 beim alten Hinterwandinfarkt:** Die Tabellenzeilen der ESC-Infarktdefinition von 2018 waren nicht lesbar.
- **Mit [prüfen] markierte ESC-Werte:** Sie müssen noch gegen den Volltext abgeglichen werden.
- **Ärztliche Freigabe:** Die gesamte Datei muss vor dem Einsatz im Prototyp ärztlich geprüft werden.

## 6. Technische Hinweise für die Weiterarbeit

- **Gesperrte Seiten:** Viele LITFL-Seiten lehnen automatische Abrufe ab (Fehler 403). NCBI StatPearls verlangt ein Captcha. Diese Seiten muss ein Mensch im Browser öffnen und die Werte von Hand eintragen.
- **PDF lesen:** Auf diesem Mac fehlen die üblichen PDF-Werkzeuge. Text lässt sich aber mit der eingebauten macOS-Funktion PDFKit auslesen, über `osascript -l JavaScript`. Eingescannte Seiten enthalten dabei Erkennungsfehler.
- **Neue Werte eintragen:** Jeder neue Wert bekommt eine Zeile „Merkmal | Wert | Quelle“. Danach den Punkt unter „Offene Lücken“ in `ekg_wissen.md` und hier in Abschnitt 5 abhaken.
- **Medizinische Inhalte:** Nach den Projektregeln (`CLAUDE.md`) dürfen sie nur wortgetreu oder auf ausdrückliche Anweisung des Teams geändert werden.

## 7. Beteiligte Dateien

| Datei | Inhalt |
|---|---|
| `daten/ekg_wissen.md` | Die Wissensdatei selbst |
| `daten/ekg_wissen_DOKUMENTATION.md` | Diese Dokumentation |
| `Copped22.pdf` | Lehrbuch-Auszug (6 Seiten), Quelle für Lagetyp und P-Welle |
| `[Els.] BASICS Kardiologie (2010).pdf` | Vollständiges Lehrbuch, **nicht** umgewandelt (Urheberrecht) |
