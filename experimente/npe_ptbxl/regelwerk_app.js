// Führt das ORIGINALE Regelwerk aus public/index.html aus (Plausibilität → Bedarf → bewerte), ohne Browser.
// Aufruf: node regelwerk_app.js eingabe.jsonl ausgabe.jsonl
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const html = fs.readFileSync(path.join(__dirname, '..', '..', 'public', 'index.html'), 'utf8').replace(/\r\n/g, '\n');
const js = html.split('<script>')[1].split('</script>')[0];
const schnitt = (von, bis) => {
  const a = js.indexOf(von), b = js.indexOf(bis, a);
  if (a < 0 || b < 0) throw new Error('Abschnitt nicht gefunden: ' + von);
  return js.slice(a, b);
};
const code = [
  schnitt('  const REGEL = {', '  // =====================================================================\n  // Anzeige'),
  schnitt('  const PLAUSI = {', '  function zeigeBefund('),
  schnitt('  // ================= Bedarf:', '  const ANKER_TOLERANZ'),
].join('\n');

// Platzhalter für Seiten-Elemente (betreffen nur die Anzeige, nicht die Ampel-Logik)
const element = { addEventListener() {}, value: '25', open: false };
const ctx = { bildCheck: null, console, $: () => element, auswahl: null, raster: null, digitalisieren() {} };
vm.createContext(ctx);
vm.runInContext(code + '\nthis.bewerte = bewerte; this.plausibilisiere = plausibilisiere;', ctx);

const [ein, aus] = process.argv.slice(2);
const zeilen = fs.readFileSync(ein, 'utf8').split('\n').filter(Boolean);
const out = zeilen.map((z) => {
  const r = JSON.parse(z);
  if (!r.messung) return JSON.stringify({ datei: r.datei, fehler: r.fehler || 'keine Messung' });
  const ergebnis = {};
  for (const ohne of [false, true]) {
    const m = JSON.parse(JSON.stringify(r.messung));
    if (ohne) m._ohne = true;
    const e = ctx.bewerte(ctx.plausibilisiere(m).m);
    ergebnis[ohne ? 'ampel_ohne_nachfrage' : 'ampel'] = e.ampel;
    if (!ohne) { ergebnis.regeln = e.treffer.map((t) => t.farbe + ': ' + t.text).slice(0, 4); ergebnis.fehlt = e.bedarf.wesentlich; }
  }
  return JSON.stringify({ datei: r.datei, ...ergebnis });
});
fs.writeFileSync(aus, out.join('\n') + '\n');
console.log('bewertet:', out.length);
