// Teilt den Mendeley-Datensatz auf (einmalig ausführen):
//   node werkzeuge/aufteilen.js
// 1. Die 3 Blind-Fälle aus daten/testfaelle bleiben komplett außen vor.
// 2. Je Klasse geht die Hälfte nach daten/zweitephase/<klasse>/ (Testdatensatz für später, nicht anschauen).
// 3. Die andere Hälfte (Phase 1) wird je Klasse 70/30 in "train" und "test" geteilt -> daten/phase1_split.csv.
//    Die Tuning-Fälle 1–5 aus daten/testfaelle landen immer in "train".
// Fester Zufallsstartwert, damit die Aufteilung jederzeit gleich herauskommt.

const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.join(__dirname, '..');
const MENDELEY = path.join(ROOT, 'daten', 'mendeley_ekg_bilder');
const ZWEITE = path.join(ROOT, 'daten', 'zweitephase');
const SPLIT_CSV = path.join(ROOT, 'daten', 'phase1_split.csv');
const REFERENZ = path.join(ROOT, 'daten', 'testfaelle', 'referenz.csv');
const ANTEIL_TRAIN = 0.7;

if (fs.existsSync(ZWEITE)) {
  console.log('daten/zweitephase gibt es schon – Aufteilung wurde bereits gemacht. Abbruch.');
  process.exit(1);
}

// Zufallszahlen mit festem Startwert (mulberry32)
let seed = 20261127;
const zufall = () => {
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
const mischen = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(zufall() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

const csv = (datei) => fs.readFileSync(datei, 'utf8').split(/\r?\n/).slice(1).filter(Boolean).map((z) => z.split(';').map((s) => s.trim()));
const referenz = csv(REFERENZ);
const blind = new Set(referenz.filter((s) => s[1] === 'Blind').map((s) => s[3]));
const tuning = new Set(referenz.filter((s) => s[1] === 'Tuning').map((s) => s[3]));

const proKlasse = {};
for (const [datei, klasse] of csv(path.join(MENDELEY, 'uebersicht.csv'))) {
  if (blind.has(datei)) continue;
  (proKlasse[klasse] ||= []).push(datei);
}

const zweite = [];
const phase1 = [];
for (const klasse of Object.keys(proKlasse).sort()) {
  const alle = mischen(proKlasse[klasse].sort());
  // Tuning-Fälle nach vorne, damit sie sicher in Phase 1 (train) landen
  alle.sort((a, b) => tuning.has(b) - tuning.has(a));
  const haelfte = Math.ceil(alle.length / 2);
  const p1 = alle.slice(0, haelfte);
  alle.slice(haelfte).forEach((d) => zweite.push({ datei: d, klasse }));
  const nTrain = Math.round(p1.length * ANTEIL_TRAIN);
  p1.forEach((d, i) => phase1.push({ datei: d, klasse, satz: i < nTrain ? 'train' : 'test' }));
}

// Zweite Phase verschieben
for (const { datei } of zweite) {
  const ziel = path.join(ZWEITE, datei);
  fs.mkdirSync(path.dirname(ziel), { recursive: true });
  fs.renameSync(path.join(MENDELEY, datei), ziel);
}
fs.writeFileSync(path.join(ZWEITE, 'uebersicht.csv'),
  'datei;klasse_laut_datensatz\n' + zweite.map((e) => `${e.datei};${e.klasse}`).join('\n') + '\n');
fs.writeFileSync(path.join(ZWEITE, 'LIESMICH.md'),
  '# Zweite Phase – Testdatensatz für später\n\n' +
  'Diese Bilder (die Hälfte des Mendeley-Datensatzes, je Klasse zufällig gezogen) werden erst ganz am Ende zum Testen benutzt.\n' +
  'Bitte nicht anschauen und nicht zum Verbessern des Prompts verwenden.\n\n' +
  'Erzeugt mit `node werkzeuge/aufteilen.js` (fester Zufallsstartwert).\n');
fs.writeFileSync(SPLIT_CSV,
  'datei;klasse_laut_datensatz;satz\n' + phase1.map((e) => `${e.datei};${e.klasse};${e.satz}`).join('\n') + '\n');

const zaehle = (liste, f) => liste.reduce((o, e) => ((o[f(e)] = (o[f(e)] || 0) + 1), o), {});
console.log('Zweite Phase:', zweite.length, zaehle(zweite, (e) => e.klasse));
console.log('Phase 1 train:', zaehle(phase1.filter((e) => e.satz === 'train'), (e) => e.klasse));
console.log('Phase 1 test: ', zaehle(phase1.filter((e) => e.satz === 'test'), (e) => e.klasse));
