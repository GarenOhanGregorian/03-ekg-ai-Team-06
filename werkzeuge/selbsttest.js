// Selbsttest: schickt Bilder aus Phase 1 durch die laufende App und vergleicht die Ampel mit der Datensatz-Klasse.
//   1. App starten:  node --env-file=.env server.js
//   2. Test starten: node werkzeuge/selbsttest.js train      (oder: test)
// Antworten der KI werden in ergebnisse/selbsttest_<satz>/ zwischengespeichert –
// ein abgebrochener Lauf macht beim nächsten Start dort weiter (keine doppelten Kosten).
// Die Ampel wird mit genau demselben REGELWERK berechnet wie in der App (aus public/index.html gelesen).

const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.join(__dirname, '..');
const SATZ = process.argv[2] || 'train';
const PARALLEL = 3;
const APP = process.env.APP_URL || 'http://localhost:3000';
// Optional: PROBE=10 → nur 10 feste Bilder je Klasse; LAUF=name → eigener Ergebnis-Name (z. B. train_medium)
const PROBE = Number(process.env.PROBE) || 0;
const LAUF = process.env.LAUF || SATZ;
const ORDNER = path.join(ROOT, 'ergebnisse', `selbsttest_${LAUF}`);

// Erwartete Ampel je Datensatz-Klasse – aus spec.md Abschnitt 6 („Zuordnung der Datensatz-Klassen“)
const ERWARTET = {
  normal: ['GRÜN'],
  myokardinfarkt: ['ROT'],
  zustand_nach_myokardinfarkt: ['GELB'],
  abnormaler_herzschlag: ['GELB', 'ROT'],
};

// REGELWERK aus der App laden (eine Quelle, keine Kopie)
const html = fs.readFileSync(path.join(ROOT, 'public', 'index.html'), 'utf8');
const von = html.indexOf('  const REGEL = {');
const bis = html.lastIndexOf('// ====', html.indexOf('  // Anzeige'));
if (von < 0 || bis < von) throw new Error('REGELWERK in public/index.html nicht gefunden');
const bewerte = new Function(html.slice(von, bis) + '\nreturn bewerte;')();

let faelle = fs.readFileSync(path.join(ROOT, 'daten', 'phase1_split.csv'), 'utf8').split(/\r?\n/).slice(1)
  .filter(Boolean).map((z) => z.split(';')).filter((s) => s[2] === SATZ)
  .map(([datei, klasse]) => ({ datei, klasse }));
if (PROBE) {
  // feste Probe: je Klasse die PROBE Bilder mit dem kleinsten Prüfwert des Dateinamens (immer dieselben)
  const pruefwert = (s) => [...s].reduce((h, c) => (Math.imul(h, 31) + c.charCodeAt(0)) >>> 0, 7);
  faelle = Object.keys(ERWARTET).flatMap((k) => faelle.filter((f) => f.klasse === k)
    .sort((a, b) => pruefwert(a.datei) - pruefwert(b.datei)).slice(0, PROBE));
}
if (!faelle.length) { console.log(`Keine Fälle für "${SATZ}" in daten/phase1_split.csv`); process.exit(1); }
fs.mkdirSync(ORDNER, { recursive: true });

const cacheDatei = (f) => path.join(ORDNER, f.datei.replace(/\//g, '__') + '.json');

async function messe(f) {
  const cache = cacheDatei(f);
  if (fs.existsSync(cache)) return JSON.parse(fs.readFileSync(cache, 'utf8'));
  const bild = fs.readFileSync(path.join(ROOT, 'daten', 'mendeley_ekg_bilder', f.datei)).toString('base64');
  for (let versuch = 1; versuch <= 3; versuch++) {
    try {
      const r = await fetch(APP + '/api/analyse', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ bild: 'data:image/jpeg;base64,' + bild }),
      });
      const d = await r.json();
      if (r.ok && d.messung) { fs.writeFileSync(cache, JSON.stringify(d.messung)); return d.messung; }
      if (r.status !== 503 && r.status !== 504 && r.status !== 502) return { _fehler: d.fehler || r.status };
      await new Promise((ok) => setTimeout(ok, 5000 * versuch));
    } catch (e) {
      if (versuch === 3) return { _fehler: 'App nicht erreichbar – läuft der Server?' };
      await new Promise((ok) => setTimeout(ok, 5000));
    }
  }
  return { _fehler: 'mehrfach fehlgeschlagen' };
}

(async () => {
  console.log(`Selbsttest "${SATZ}": ${faelle.length} Bilder, ${PARALLEL} gleichzeitig`);
  const ergebnisse = [];
  let naechster = 0, fertig = 0;
  async function arbeiter() {
    while (naechster < faelle.length) {
      const f = faelle[naechster++];
      const m = await messe(f);
      let ampel = 'FEHLER', hauptbefund = String(m._fehler || '');
      if (!m._fehler) {
        const e = bewerte(m);
        ampel = e.ampel;
        hauptbefund = e.ampel === 'GRAU' ? e.grau.join('; ') : e.treffer.filter((x) => x.farbe === e.ampel).map((x) => x.text).join(' · ');
      }
      ergebnisse.push({ ...f, ampel, richtig: ERWARTET[f.klasse].includes(ampel), hauptbefund });
      fertig++;
      if (fertig % 10 === 0 || fertig === faelle.length) console.log(`  ${fertig}/${faelle.length}`);
    }
  }
  await Promise.all(Array.from({ length: PARALLEL }, arbeiter));
  ergebnisse.sort((a, b) => a.datei.localeCompare(b.datei));

  // Auswertung
  const AMPELN = ['ROT', 'GELB', 'GRÜN', 'GRAU', 'FEHLER'];
  const klassen = Object.keys(ERWARTET);
  let md = `# Selbsttest Phase 1 – Lauf „${LAUF}“\n\n`;
  md += `Stand: ${new Date().toLocaleString('de-DE')} · Modell laut .env · ${ergebnisse.length} Bilder\n\n`;
  md += '> Prototyp – nur Testdaten. Kein Ersatz für ärztliche Beurteilung. Die Datensatz-Klassen sind grob (siehe daten/QUELLEN.md).\n\n';
  md += '## Ampel je Klasse\n\n| Klasse (Datensatz) | erwartet | ' + AMPELN.join(' | ') + ' | richtig |\n|---|---|' + AMPELN.map(() => '---|').join('') + '---|\n';
  for (const k of klassen) {
    const z = ergebnisse.filter((e) => e.klasse === k);
    if (!z.length) continue;
    const r = z.filter((e) => e.richtig).length;
    md += `| ${k} | ${ERWARTET[k].join(' oder ')} | ` + AMPELN.map((a) => z.filter((e) => e.ampel === a).length).join(' | ') + ` | ${r}/${z.length} (${Math.round((100 * r) / z.length)} %) |\n`;
  }
  const gesamtR = ergebnisse.filter((e) => e.richtig).length;
  md += `\n**Gesamt richtig:** ${gesamtR}/${ergebnisse.length} (${Math.round((100 * gesamtR) / ergebnisse.length)} %)\n\n`;
  const mi = ergebnisse.filter((e) => e.klasse === 'myokardinfarkt');
  if (mi.length) md += `**Infarkte als ROT erkannt (Sensitivität):** ${mi.filter((e) => e.ampel === 'ROT').length}/${mi.length}\n\n`;
  const nichtMi = ergebnisse.filter((e) => e.klasse === 'normal');
  if (nichtMi.length) md += `**Normale EKGs fälschlich ROT:** ${nichtMi.filter((e) => e.ampel === 'ROT').length}/${nichtMi.length}\n\n`;
  md += '## Alle Fälle\n\n| Datei | Klasse | Ampel | richtig | Hauptbefund / Grund |\n|---|---|---|---|---|\n';
  for (const e of ergebnisse) md += `| ${e.datei} | ${e.klasse} | ${e.ampel} | ${e.richtig ? 'ja' : 'nein'} | ${e.hauptbefund.replace(/\|/g, '/')} |\n`;
  fs.writeFileSync(path.join(ROOT, 'ergebnisse', `selbsttest_${LAUF}.md`), md);
  console.log(`\nFertig: ergebnisse/selbsttest_${LAUF}.md – gesamt richtig ${gesamtR}/${ergebnisse.length}`);
})();
