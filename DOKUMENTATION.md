# EKaiG – Projektdokumentation

> **Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung.**
> AKKI Hackathon 2026 · Team 06 · Bereich Präklinik · Stand 28.11.2026

---

## 1. Worum es geht

Im Rettungsdienst muss ein EKG schnell eingeordnet werden, oft ohne Kardiologin oder Kardiologen vor Ort.
**EKaiG** macht aus einem Foto eines 12-Kanal-EKG-Ausdrucks einen **strukturierten Befundvorschlag mit Ampel** (ROT / GELB / GRÜN / GRAU) und einem Handlungshinweis nach lokaler SOP.

Grundidee: **Die KI misst, sie entscheidet nicht.**
- Die Sprach-KI (Anthropic Claude) liest nur Messwerte vom Bild ab (ST-Strecken, Intervalle, Schlag-Zeitstrahl …).
- Die **Ampel vergibt die App selbst** mit einem festen, nachvollziehbaren Regelwerk aus `spec.md`. Jede ausgelöste Regel wird mit Verweis auf den Abschnitt angezeigt.
- Zusätzlich gibt es eine **lokale Zweitauswertung (NPE)**, ein eigenes kleines Modell, das ohne Internet läuft.

---

## 2. Was die App kann

Die App ist ein **3-Schritt-Assistent**:

| Schritt | Was passiert |
|---|---|
| **① Erfassen** | Foto aufnehmen oder Datei hochladen (auch Beispiel- und Datensatzbilder). Die App prüft das Bild **lokal** (Licht, Kontrast, Schärfe, Ausrichtung, EKG-Kurve erkennbar), erkennt das Kästchenraster und zeichnet eine **Kontrollgrafik** der gelesenen Kurve. Dann misst die KI (~20–30 s). |
| **② Vor-EKG** | Platz für den Vergleich mit einem früheren EKG (im Prototyp ein Platzhalter mit Mängelanzeige). |
| **③ Befund** | Ampel als Karte mit Hauptbefund, Wert-Kacheln (Frequenz, PQ, QRS, QTc, Lagetyp), Handlungshinweis nach SOP, aufklappbare Begründung mit Messwert-Tabelle und Zeitstrahl, Zeile „Zweitauswertung (NPE)“. |

### Wenn etwas fehlt – nachfragen statt raten
- Fehlen wesentliche Werte (ST aller 12 Ableitungen, Zeitstrahl, PQ, QRS, QT) oder ist die KI unsicher, gibt es **keine endgültige Ampel**: **OFFEN** bzw. **GELB vorläufig**.
- Die App fordert dann **gezielt ein Detailfoto** an (Brustwand → Extremitäten → Rhythmusstreifen). Eine bereits bekannte **Kontroll-Ableitung** wird mitgemessen, damit sicher ist, dass es dasselbe EKG ist.
- Alternativ: **Werte von Hand eingeben** (nur die fehlenden Felder, mit denselben Plausibilitätsgrenzen) oder **mehrere Fotos auf einmal** schicken.
- Nach 3 Versuchen (und jederzeit) kann man „Ohne diese Punkte entscheiden“ – mit deutlichem Hinweis, was gefehlt hat.
- **ROT wird immer sofort gezeigt**, ohne auf weitere Fotos zu warten.

### Sicherheitsnetze
- **Plausibilitätsprüfung** aller KI-Werte (z. B. PQ 60–400 ms, QRS 40–250 ms). Unplausibles gilt als „nicht erkannt“.
- **Widersprüche** (z. B. Schenkelblock bei QRS < 100 ms) → die ernstere Deutung bleibt, mit Warnung.
- **Abgleich** der KI-Frequenz mit der lokal gemessenen Kurve; Abweichung > 15 % → Warnung.
- **Papiervorschub/Verstärkung** (50 mm/s, 5/20 mm/mV) werden erkannt und umgerechnet.
- **Übertriage:** Im Zweifel die höhere Stufe.

---

## 3. Ampel-Logik (Kurzfassung)

Rangfolge: **GRAU vor ROT vor GELB vor GRÜN**. Es zählt der schwerste Befund. Vollständige Definition: `spec.md`.

| Farbe | Bedeutung | Beispiele |
|---|---|---|
| **ROT** | zeitkritisch | STEMI-Kriterien, STEMI-Äquivalente (Hauptstamm, posterior, De Winter), VT/Kammerflimmern, AV-Block III°/Mobitz II, Frequenz < 40 oder > 150/min, Hyperkaliämie-Zeichen, QTc ≥ 500 ms |
| **GELB** | auffällig | Vorhofflimmern 40–150/min, Sinusbrady-/tachykardie, AV-Block I°, Schenkelblock, Q-Zacken (abgelaufener Infarkt), ST-Senkung ≥ 0,5 mm, T-Negativierung, QTc 461–499 ms |
| **GRÜN** | keine akut kritischen Zeichen | Sinusrhythmus 60–100/min, Normwerte |
| **GRAU** | nicht beurteilbar | kein EKG, unscharf/angeschnitten, < 6 Ableitungen auswertbar, lokale Bildprüfung nicht bestanden |

Viele Grenzwerte sind als **[Claude]** markiert (Vorschlag aus Leitlinienwissen) und **noch nicht ärztlich freigegeben** – siehe Abschnitt 9.

---

## 4. Aufbau (Technik)

```
Browser (public/index.html)                    Server (server.js, Node.js ≥ 20)
├─ Bildprüfung, Raster, Kurve  (lokal)         ├─ POST /api/analyse     → Claude: Messung
├─ REGELWERK → Ampel           (lokal)  ─────► ├─ POST /api/nachmessung → Claude: nur fehlende Punkte
├─ Detailfoto / Werte von Hand                 ├─ POST /api/npe         → Python-Dienst (NPE, lokal)
└─ Anzeige Befund                              ├─ GET  /api/beispiele, /api/datensatz
                                               └─ statische Dateien aus public/
```

- **Keine Build-Schritte, keine npm-Pakete.** Eine HTML-Datei, eine Server-Datei.
- **API-Schlüssel** nur in `.env`, nur im Server. Bilder werden **nicht gespeichert und nicht geloggt**.
- Der Systemprompt für die Messung liegt in `prompt/system.md`.

### Wichtige Stellen in `public/index.html`
| Konstante / Abschnitt | Inhalt |
|---|---|
| `PRUEF` | technische Grenzen der Bildprüfung (keine medizinischen Werte) |
| `REGEL` („REGELWERK“) | alle medizinischen Grenzwerte – **1:1 aus `spec.md`**, bei Änderungen beide anpassen |
| `PLAUSI` | Plausibilitätsgrenzen für KI-Werte |
| „Demo-Messwerte“ | erfundene Werte für den Demo-Modus `?demo=1` |

### Einstellungen in `.env`
| Variable | Pflicht | Bedeutung |
|---|---|---|
| `ANTHROPIC_API_KEY` | ja | API-Schlüssel (niemals teilen oder hochladen) |
| `ANTHROPIC_MODEL` | ja | Modellname |
| `ANTHROPIC_EFFORT` | nein | `low` (Standard), `medium`, `high` – mehr Genauigkeit, mehr Zeit |
| `KI_TIMEOUT_MS` | nein | Zeitlimit für die KI, Standard 90 000 |
| `PORT` | nein | Standard 3000 |
| `NPE_PYTHON` | nein | Pfad zu Python für die NPE-Zweitauswertung, Standard `python` |

---

## 5. Installation und Start

1. **Node.js 20+** installieren.
2. `.env.example` nach `.env` kopieren, Schlüssel und Modell eintragen.
3. Optional für die NPE-Zweitauswertung: Python 3.10+, dann
   `python -m pip install -r experimente/npe_ptbxl/requirements.txt`
   (Modelle liegen schon in `experimente/npe_ptbxl/modelle/`, ca. 7,6 MB.)
4. Starten: `node --env-file=.env server.js`
5. Im Terminal stehen die Adressen für **Laptop** (`http://localhost:3000`) und **Handy** (gleiches WLAN; im Klinik-Gäste-WLAN Handy-Hotspot nutzen).
6. Ohne Internet/Guthaben: **Demo-Modus** `http://localhost:3000/?demo=1`.

Demo-Ablauf und Pitch-Tipps: `DEMO.md`.

---

## 6. Daten

| Ordner | Inhalt |
|---|---|
| `daten/mendeley_ekg_bilder/` | 928 öffentliche EKG-Bilder in 4 Klassen (normal, Myokardinfarkt, Zustand nach Myokardinfarkt, abnormaler Herzschlag) |
| `daten/testfaelle/` | 8 Testfälle (5 zum Verbessern, 3 Blind-Fälle) mit `referenz.csv` |
| `daten/beispielbilder/` | 4 Normalbefunde zum Ausprobieren |
| `daten/QUELLEN.md` | Herkunft, Lizenz und Grenzen der Daten |
| `daten/ekg_wissen.md` | Wissensdatei (Leitlinien-Auszüge), dazu `ekg_wissen_DOKUMENTATION.md` |
| `daten/abgleich_spec_wissen.md` | Abgleich Regelwerk ↔ Wissensdatei, offene Abweichungen zur Entscheidung |

**Nur öffentliche Testdaten, niemals echte Patientendaten.**

Erwartete Ampel je Klasse (zum Testen): normal → GRÜN · Myokardinfarkt → ROT · Zustand nach Infarkt → GELB · abnormaler Herzschlag → GELB oder ROT.

---

## 7. Werkzeuge und Experimente

| Datei / Ordner | Zweck |
|---|---|
| `werkzeuge/aufteilen.js` | teilt den Mendeley-Datensatz einmalig auf (gesperrte Hälfte für den Schlusstest, Rest 70/30 train/test), fester Zufallsstartwert |
| `werkzeuge/selbsttest.js` | schickt Bilder durch die laufende App und vergleicht die Ampel mit der Klasse; nutzt **dasselbe** REGELWERK wie die App. Start: `node werkzeuge/selbsttest.js train` |
| `ergebnisse/` | Ergebnisse der Selbsttests (`selbsttest_*.md`, Rohantworten als JSON) |
| `experimente/npe_minitest/` | erster Versuch: NPE auf simulierten EKGs |
| `experimente/npe_ptbxl/` | NPE-Modell, trainiert auf PTB-XL, plus Entscheidungsschicht; `npe_dienst.py` ist der Dienst, den die App aufruft. Ergebnisse: `ERGEBNIS.md` |

---

## 8. Ergebnisse

Getestet auf **454 gesperrten Mendeley-Bildern (= 239 verschiedene EKGs)**, die beim Entwickeln nie benutzt wurden. Aufteilung nach EKG, weil der Datensatz Doppelungen enthält.

| Ampel richtig (je EKG) | **NPE-Zweitauswertung** | Sprach-KI-App |
|---|---|---|
| gesamt | **92 %** (95 %-Bereich 88–95 %) | 42 % mit Foto-Nachfrage · 64 % sofort entschieden |
| ROT (akuter Infarkt) erkannt | **12 von 15** | 10 von 15 |
| Fehlalarm ROT | **2 von 224** | 37 von 224 |

Gegenprobe auf allen 928 Bildern (491 EKGs): NPE **91,5 %**, Sprach-KI-App 39 % / 61 %.
Details: `experimente/npe_ptbxl/ERGEBNIS.md`, `DEMO.md` Abschnitt 3.

**Einordnung:** Die Sprach-KI-App ist bewusst vorsichtig (viele OFFEN-Fälle mit Foto-Nachfrage). Das NPE ist in der Gesamteinordnung deutlich stärker, misst aber Einzelbefunde (AV-Block, Schenkelblock, Q-Zacken) noch unzuverlässig.

---

## 9. Grenzen und offene Punkte

**Grenzen**
- Kein Medizinprodukt, nicht klinisch validiert.
- Mendeley-Labels beschreiben die Patientengruppe, nicht immer das sichtbare EKG; nicht ärztlich nachbefundet.
- Nur ein Gerät/Ausdruck-Layout getestet; das NPE kennt nur dieses Layout („Beispiel 1–4“ → „unbekanntes Layout“).
- Nur 15 akute Infarkt-EKGs im Schlusstest – Aussagen zur Infarkterkennung sind unsicher.
- Alter und Geschlecht fehlen meist; deshalb gelten teils strengere Grenzen (z. B. ST-Hebung V2–V3 ab 1,5 mm).

**Vor einer Freigabe zu erledigen** (aus `spec.md` Abschnitt 10 und `daten/abgleich_spec_wissen.md`)
- [ ] Alle **[Claude]**-Werte gegen `ekg_wissen.md` und die Leitlinien prüfen
- [ ] „Entschieden für …“-Festlegungen bestätigen
- [ ] Abweichungen A1–A8 entscheiden (u. a. Q-Zacke nach 5. UDMI, QS in V1, QTc-Grenze 440 ms, Fridericia außerhalb 60–100/min)
- [ ] Offene Fragen: Führt „Kurve stimmt nicht“ zu GRAU? Darf die KI Alter/Geschlecht aus der Kopfzeile nutzen?
- [ ] Ampel-Definition von zwei Ärztinnen/Ärzten gegenlesen lassen (Tabelle in `spec.md`)

---

## 10. Dateiübersicht

| Datei | Wofür |
|---|---|
| `README.md` | Aufgabe und Ausgangslage des Hackathons |
| `DOKUMENTATION.md` | diese Datei – was gebaut wurde und wie es funktioniert |
| `spec.md` | medizinische Spezifikation (Ampel, Grenzwerte, SOP-Texte) |
| `entwurf.md` | Plan für die Kontrollgrafik (Bild → Kurve → Grafik) |
| `DEMO.md` | Demo-Ablauf, Pitch-Zahlen, Fehlerbehebung |
| `SPICKZETTEL.md` | Umsetzungsplan des Hackathons |
| `GITHUB_ANLEITUNG.md` | Arbeit auf GitHub bringen |
| `CLAUDE.md`, `AGENTS.md` | Regeln für die Coding-Agenten |
| `server.js` | Server: KI-Anfragen, NPE-Dienst, Dateien |
| `public/index.html` | gesamte App (Oberfläche, Bildprüfung, Regelwerk) |
| `prompt/system.md` | Systemprompt für die KI-Messung |
