# Demo & Pitch – EKaiG

> Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung.

## 1. App starten (einmalig einrichten)

1. Neuesten Stand holen (in Claude Code: „Hole den neuesten Stand von GitHub“).
2. `.env` anlegen (liegt **nicht** auf GitHub): `ANTHROPIC_API_KEY=…` und `ANTHROPIC_MODEL=…` eintragen. Den Schlüssel nie über Chats/GitHub teilen.
3. **Für die NPE-Zweitauswertung** (optional, läuft lokal, ohne Internet/Guthaben): Python 3.10+ installieren, dann einmal
   ```
   python -m pip install -r experimente/npe_ptbxl/requirements.txt
   ```
   Die Modelle liegen schon im Projekt (`experimente/npe_ptbxl/modelle`, ca. 7,6 MB).
4. Server starten:
   ```
   node --env-file=.env server.js
   ```
   Im Terminal stehen die Adressen für Laptop und Handy.
5. **Handy:** gleiches WLAN wie der Laptop. Im Klinik-Gäste-WLAN (`ukb.guests`) blockiert das Netz die Geräte untereinander → **Handy-Hotspot** einschalten, Laptop damit verbinden, Server neu starten, neue Adresse am Handy öffnen (`http://…:3000`, nicht `https`).

Ohne Guthaben/Internet: Demo-Modus `http://…:3000/?demo=1` (feste Beispielbefunde). Die NPE-Zweitauswertung läuft trotzdem.

## 2. Demo-Ablauf (ca. 3 Minuten)

| Schritt | Was zeigen | Was sagen |
|---|---|---|
| **① Erfassen** | Unter dem Upload-Feld: **„Gelabeltes EKG (Mendeley)“** → Klasse **„akuter Infarkt“** → **„Zufälliges Bild laden“**. Bildprüfung zeigen (✓ Schärfe, Licht, Ausrichtung). **„Messen“** tippen (~20 s). | „Foto rein – die App prüft zuerst, ob das Bild überhaupt lesbar ist. Dann misst die KI, entscheidet aber nichts.“ |
| | Karte **„Messung & Datenqualität“**: Häkchen, ggf. „es fehlen noch Angaben“ mit Foto-Anforderung / Werte von Hand. | „Fehlt etwas, sagt die App genau was – und fragt gezielt nach, statt zu raten.“ |
| **② Vor-EKG** | „Kein Vor-EKG vorhanden“ (oder ein Bild hochladen → Mängelanzeige). | „Platz für den Vergleich mit einem Vor-EKG – im Prototyp noch Platzhalter.“ |
| **③ Befund** | **Ampel ROT** mit Hauptbefund (z. B. ST-Hebung inferior), Wert-Kacheln, **Handlungsvorschlag nach SOP**. „Begründung, Messwerte & Zeitstrahl“ aufklappen. | „Die Ampel vergibt nicht die KI, sondern unser Regelwerk nach spec.md – jede Regel ist nachvollziehbar.“ |
| | Zeile **„Zweitauswertung (NPE)“** → **„ansehen →“**: Ampel, Befund-Wahrscheinlichkeiten, ST je Ableitung. | „Zweite, unabhängige Meinung: unser eigenes Modell, lokal, ohne Internet, in 0,2 Sekunden.“ |

**Gute Demo-Fälle:** akuter Infarkt (ROT, ST-Hebung), normal (GRÜN), Zustand nach Infarkt (GELB). Mehrmals „Zufälliges Bild laden“ drücken, bis ein klares Bild kommt.
**Vermeiden:** die Knöpfe „Beispiel 1–4“ für die NPE-Demo – anderes Ausdruck-Layout, das NPE meldet dann „unbekanntes Layout“ (die Hauptauswertung geht aber).

## 3. Zahlen für den Pitch (belastbar)

Getestet auf **454 gesperrten Mendeley-Bildern = 239 verschiedenen EKGs**, die beim Entwickeln nie benutzt wurden (Aufteilung **nach EKG**, weil der Datensatz viele Doppelungen enthält). Ampel-Wahrheit: normal → GRÜN, akuter Infarkt → ROT, Zustand nach Infarkt / abnormaler Herzschlag → GELB.

| Ampel richtig (je EKG) | **NPE** | Sprach-KI-App |
|---|---|---|
| gesamt | **92 %** (88–95 %) | 42 % mit Foto-Nachfrage · 64 % sofort entschieden |
| ROT (akuter Infarkt) erkannt | **12 von 15** | 10 von 15 |
| Fehlalarm ROT | **2 von 224** | 37 von 224 |

Unterschied statistisch eindeutig (McNemar, p < 10⁻¹³). Details: `experimente/npe_ptbxl/ERGEBNIS.md`.

**Gegenprobe auf allen 928 Bildern (491 EKGs):** NPE **91,5 %** · Sprach-KI-App 39 % mit Nachfrage / 61 % sofort · Fehlalarm ROT **8 von 461** vs. 86 von 461 · akuter Infarkt erkannt 22 vs. 21 von 30.
(Entwicklungsbilder per Kreuzvalidierung bewertet – etwas weniger streng als die 454 gesperrten.)

**So formulieren:** „Auf 239 ungesehenen EKGs lag unsere lokale Zweitauswertung bei 92 % richtiger Ampel, mit kaum Fehlalarmen.“
**Nicht sagen:** „erkennt Infarkte zuverlässig“ – es sind nur 15 Infarkt-EKGs, 3 wurden übersehen.

## 4. Ehrliche Grenzen (falls gefragt)

- Mendeley-Labels beschreiben die Patientengruppe, nicht immer, was im EKG sichtbar ist; nicht ärztlich nachbefundet.
- Nur ein Gerät/Layout; echte Handyfotos anderer Geräte nicht getestet. Das NPE kennt nur dieses 12-Kanal-Layout.
- Einzelbefunde (AV-Block, Schenkelblock, Q-Zacken) misst das NPE noch unzuverlässig – die Stärke ist die Gesamteinordnung.
- Die frühere Zahl „68 %“ stammt aus dem Selbsttest der Sprach-KI-App (`ergebnisse/selbsttest_train_medium.md`, zufällige Bilder, Doppelungen nicht ausgeschlossen) – nicht direkt vergleichbar.
- Kein Medizinprodukt; Regeln und SOP vom Team, nicht klinisch validiert.

## 5. Wenn etwas hakt

| Problem | Lösung |
|---|---|
| Handy: Zeitüberschreitung | Gäste-WLAN blockiert → Handy-Hotspot (siehe oben) |
| „Die KI ist gerade nicht erreichbar“ | Guthaben leer → Anthropic-Konsole „Plans & Billing“, oder Demo-Modus `?demo=1` |
| NPE-Zeile „nicht verfügbar“ | Python/Pakete fehlen → Schritt 1.3 |
| NPE „unbekanntes Ausdruck-Layout“ | Bild aus der Datensatz-Auswahl nehmen, nicht „Beispiel 1–4“ |
| Analyse dauert lange | normal 20–30 s; mehr Genauigkeit/Zeit über `ANTHROPIC_EFFORT=medium` in `.env` |
