# Entwurf: EKG-Bild → Zahlenkurve → Kontrollgrafik

> Arbeitsauftrag für Claude Code. Es gelten die Regeln aus `CLAUDE.md`
> (Node.js, nur `public/index.html` + `server.js`, keine Zusatzpakete,
> nichts speichern oder loggen, Prototyp-Hinweis immer sichtbar).

## Idee in einem Satz
Bevor die KI einen Befund abgibt, wird das EKG-Foto in eine Zahlenreihe
(Spannung über Zeit) umgewandelt und als Kurve angezeigt. So kann die Ärztin
prüfen: **„Wurde das EKG richtig gelesen?“**

## Warum
Wir wollen zwei Fehlerquellen sauber trennen:

| Kurve richtig? | Befund richtig? | Bedeutung |
|---|---|---|
| ja | ja | alles gut |
| **nein** | – | **Scan-/Fotofehler** (Bildqualität, Digitalisierung) |
| ja | **nein** | **Klassifikationsfehler der KI** |

Ohne diesen Zwischenschritt wissen wir bei einem falschen Befund nicht,
ob das Foto schlecht war oder die KI falsch gedeutet hat.

## Ablauf für die Nutzerin
1. EKG-Foto aufnehmen oder hochladen.
2. Die App erkennt das Kästchenraster und rechnet die Kurve in Zahlen um.
3. Anzeige nebeneinander bzw. übereinander:
   - **Overlay:** erkannte Kurve (farbig, halbtransparent) direkt über dem Originalfoto.
   - **Neu gezeichnet:** die Zahlenreihe als sauberes EKG auf Standardraster
     (25 mm/s, 10 mm/mV).
4. Zwei Knöpfe: **„Kurve stimmt“** / **„Kurve stimmt nicht“**.
5. Erst danach (oder parallel) wird der KI-Befund angezeigt, mit eigenem Knopf
   **„Befund stimmt“** / **„Befund stimmt nicht“**.

## Technik (Vorschlag)
**Die Digitalisierung soll NICHT von der KI gemacht werden**, sondern mit
einfacher, nachvollziehbarer Bildverarbeitung im Browser (Canvas, reines JavaScript).
Grund: Ein Sprachmodell „erfindet“ Zahlenreihen eher, als dass es sie misst.
Dann wäre die Kontrolle wertlos.

Schritte:
1. **Bild laden** in ein `<canvas>`, Graustufen.
2. **Raster erkennen:** Abstand der großen Kästchen (5 mm) über die Helligkeits-
   verteilung bestimmen → Pixel pro mm.
   **Fallback:** Die Nutzerin klickt zwei Ecken eines großen Kästchens an.
3. **Ableitung wählen:** Phase 1: Die Nutzerin zieht mit der Maus ein Rechteck um
   **eine** Ableitung bzw. den Rhythmusstreifen (z. B. Ableitung II unten).
4. **Kurve verfolgen:** Pro Pixelspalte den dunkelsten Punkt (Kurvenpixel, nicht
   Rasterlinie) suchen. Das Raster ist meist rot/rosa, die Kurve schwarz, also
   über Farbkanäle trennen. Lücken interpolieren.
5. **Umrechnen:** Pixel → Zeit (s) und Spannung (mV) mit dem erkannten Raster.
   Nulllinie = Median der Kurve.
6. **Ergebnis:** Array `{ ableitung, abtastrate_hz, werte_mv: [...] }`.
   Zusätzlich als CSV zum Herunterladen anbieten (zum Testen).
7. **Grafik:** Overlay + neu gezeichnete Kurve (siehe oben), ebenfalls Canvas.

Optional (später, nur nach Absprache im Team): Die Zahlenreihe zusätzlich zum Foto
an die KI schicken. Das ändert den Systemprompt, also **nur auf ausdrückliche
Anweisung**.

## Auswertung / Statistik
- Nur Zähler im Speicher bzw. im Browser: Anzahl „Kurve falsch“, „Kurve ok + Befund falsch“,
  „beides ok“. **Keine Bilder und keine Kurvendaten speichern oder loggen.**
- Kleine Übersicht in der App: z. B. „12 geprüft: 3 Scanfehler, 2 KI-Fehler, 7 ok“.

## Phasen
- **Phase 1 (Ziel für heute):** eine Ableitung, Rechteck von Hand wählen, Raster
  automatisch mit Klick-Fallback, Overlay + Neuzeichnung + Knöpfe.
- **Phase 2:** alle 12 Ableitungen automatisch im Standardlayout (3×4 + Rhythmusstreifen)
  zerlegen.
- **Phase 3:** Prüf-Skript über `daten/testfaelle/` und `daten/mendeley_ekg_bilder/`.

## Fertig, wenn
- [ ] Mit einem Bild aus `daten/beispielbilder/` liegt die erkannte Kurve im Overlay
      sichtbar auf der Originalkurve.
- [ ] Die neu gezeichnete Kurve hat das Standardraster mit plausibler Herzfrequenz.
- [ ] Bei einem absichtlich schlechten Foto (schräg/unscharf) sieht man den Fehler
      sofort in der Overlay-Ansicht.
- [ ] Knöpfe und Zähler funktionieren. Nichts wird gespeichert oder geloggt.
- [ ] Hinweis „Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung.“ ist sichtbar.
- [ ] App startet mit `node --env-file=.env server.js`.

---

## Wann einbauen? (Bezug zum SPICKZETTEL)
- **Nach Block 3** (Foto-Upload steht) → Kontrollgrafik einbauen (Prompt A unten).
- **Nach Block 5** (Befund mit Ampel steht) → Knöpfe „Befund stimmt / stimmt nicht“ und Zähler ergänzen (Prompt B).
- **In Block 6** (`testlauf.js`) → zusätzliche Spalte `Kurve_ok` in der CSV, damit Scanfehler und KI-Fehler getrennt gezählt werden.
- Offene Frage fürs Medizin-Team (Block 2, `spec.md`): Soll „Kurve stimmt nicht“ automatisch zu GRAU (nicht beurteilbar) führen? **Nicht eigenmächtig festlegen.**

## Prompt A – Kontrollgrafik (nach Block 3)
```
Lies entwurf.md und setze Phase 1 um. Nach der Bildvorschau kommt ein Schritt "Kurve prüfen": Die Nutzerin zieht ein Rechteck um eine Ableitung (z. B. Rhythmusstreifen II). Erkenne im Browser per Canvas das Kästchenraster (große Kästchen = 5 mm, mit Klick-Fallback: zwei Ecken eines großen Kästchens anklicken) und verfolge die schwarze Kurve spaltenweise. Rechne in mV und Sekunden um und zeige zwei Ansichten: (1) die erkannte Kurve halbtransparent farbig über dem Originalfoto, (2) die Kurve neu gezeichnet auf Standardraster 25 mm/s, 10 mm/mV. Darunter die Knöpfe "Kurve stimmt" und "Kurve stimmt nicht". Keine KI für die Digitalisierung, keine Zusatzpakete, nichts speichern oder loggen. Teste mit einem Bild aus daten/beispielbilder/, starte die App und sag mir, wie ich es prüfe.
```

## Prompt B – Fehler trennen (nach Block 5)
```
Ergänze unter dem Befund die Knöpfe "Befund stimmt" und "Befund stimmt nicht". Zähle im Browser (nur im Speicher, nichts speichern oder loggen): beides ok / Kurve falsch (= Scanfehler) / Kurve ok aber Befund falsch (= KI-Fehler). Zeige eine kleine Übersicht wie "12 geprüft: 3 Scanfehler, 2 KI-Fehler, 7 ok" mit Button "Zähler zurücksetzen". prompt/system.md und spec.md nicht ändern.
```
