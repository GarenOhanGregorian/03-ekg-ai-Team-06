// EKG-AI · Prototyp für den AKKI Hackathon 2026
// Start: node --env-file=.env server.js
// Regeln: Schlüssel nur hier im Server, Bilder werden weder gespeichert noch geloggt.

const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');

const PORT = Number(process.env.PORT) || 3000;
const ROOT = __dirname;
const PUBLIC_DIR = path.join(ROOT, 'public');
const BEISPIEL_DIR = path.join(ROOT, 'daten', 'beispielbilder');
const MENDELEY_DIR = path.join(ROOT, 'daten', 'mendeley_ekg_bilder');
const TESTFAELLE_REFERENZ = path.join(ROOT, 'daten', 'testfaelle', 'referenz.csv');
const SYSTEM_PROMPT_DATEI = path.join(ROOT, 'prompt', 'system.md');
const MAX_BODY = 12 * 1024 * 1024; // 12 MB
const KI_TIMEOUT_MS = Number(process.env.KI_TIMEOUT_MS) || 90_000; // bei ANTHROPIC_EFFORT=high ggf. höher setzen

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon',
};

// Technische Formatvorgabe: Die KI liefert NUR Messwerte. Die Ampel vergibt die App lokal
// (Regelwerk in public/index.html nach spec.md).
const ABL = { st_mm: 0, t_neg_mm: 0, q_ms: 0, q_tief_mm: 0, qs: false, r_dominant: true, t_spitz_hoch: false };
const FORMAT_ANWEISUNG = `Miss dieses EKG aus.

Antworte ausschließlich mit einem einzigen JSON-Objekt, ohne Text davor oder danach, in genau diesem Aufbau.
Zahlen als Zahl (nicht als Text). Nicht sicher ablesbar → null.
{
  "bild": { "ekg_erkennbar": true, "qualitaet": "gut | maessig | schlecht", "papiervorschub_mm_s": 25, "verstaerkung_mm_mv": 10, "probleme": [""] },
  "rhythmusstreifen": {
    "ableitung": "II",
    "dauer_s": 10,
    "schlaege": [{ "t_r_s": 0.42, "p_welle": true, "pq_ms": 160, "qrs_ms": 90 }],
    "p_ohne_qrs_s": []
  },
  "rhythmus": {
    "regelmaessig": true, "p_vor_jedem_qrs": true, "pq_zunehmend_bis_ausfall": false, "av_dissoziation": false,
    "flimmerwellen": false, "flatterwellen": false, "kammerflimmern": false, "asystolie": false, "torsade": false,
    "delta_welle": false, "extrasystolen_anzahl": 0, "qrs_form_wechselnd": false
  },
  "intervalle": { "pq_ms": 160, "qrs_ms": 90, "qt_ms": 380 },
  "achse_grad": 45,
  "schenkelblock": "keiner | RSB | LSB | unklar",
  "ableitungen": {
    "I": ${JSON.stringify(ABL)}, "II": {…}, "III": {…}, "aVR": {…}, "aVL": {…}, "aVF": {…},
    "V1": { …, "r_ms": 30, "r_s": 0.3 }, "V2": { …, "r_ms": 30, "r_s": 0.5 }, "V3": {…}, "V4": {…}, "V5": {…}, "V6": {…}
  },
  "muster": {
    "st_senkung_v1_v3_mit_hohem_r": false, "de_winter": false, "konkordante_st_hebung_bei_lsb": false,
    "sinuswelle": false, "linksherzhypertrophie": false
  },
  "unsicher": ["V5", "qt"],
  "unsicherheiten": [""]
}

Erklärung der Felder:
- schlaege: ein Eintrag pro QRS-Komplex im Rhythmusstreifen, t_r_s = Zeitpunkt der R-Zacke in Sekunden ab Streifenbeginn.
- p_ohne_qrs_s: Zeitpunkte von P-Wellen, auf die kein QRS-Komplex folgt.
- ableitungen: für alle 12 Ableitungen dieselben Felder; nicht auswertbare Ableitung → null.
  st_mm positiv = Hebung, negativ = Senkung. r_dominant = deutliche R-Zacke bzw. R/S > 1. t_spitz_hoch = hohe, spitze, schmalbasige T-Welle.
- unsicher: alle Teile, die du nicht sicher ablesen konntest – auch wenn du einen Wert angegeben hast.
  Erlaubte Einträge: Ableitungsnamen (I, II, III, aVR, aVL, aVF, V1–V6), "rhythmusstreifen", "pq", "qrs", "qt", "achse", "schenkelblock".
  Benenne immer konkret, WAS unsicher ist. Eine allgemeine Aussage wie „Bildqualität mäßig“ reicht nicht.
- Keine Diagnose, keine Ampel, keine Dringlichkeit.`;

// ---------- Hilfsfunktionen ----------

function sendeJson(res, status, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' });
  res.end(body);
}

function sendeDatei(res, datei) {
  fs.readFile(datei, (err, inhalt) => {
    if (err) {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      return res.end('Nicht gefunden');
    }
    res.writeHead(200, { 'Content-Type': MIME[path.extname(datei).toLowerCase()] || 'application/octet-stream' });
    res.end(inhalt);
  });
}

// Pfad sicher innerhalb eines Ordners auflösen (kein ../ hinaus)
function sichererPfad(basis, teil) {
  const ziel = path.normalize(path.join(basis, decodeURIComponent(teil)));
  return ziel.startsWith(basis + path.sep) || ziel === basis ? ziel : null;
}

function leseBody(req) {
  return new Promise((resolve, reject) => {
    let groesse = 0;
    const teile = [];
    req.on('data', (chunk) => {
      groesse += chunk.length;
      if (groesse > MAX_BODY) {
        reject(Object.assign(new Error('zu gross'), { code: 'ZU_GROSS' }));
        req.destroy();
        return;
      }
      teile.push(chunk);
    });
    req.on('end', () => resolve(Buffer.concat(teile).toString('utf8')));
    req.on('error', reject);
  });
}

function jsonAusText(text) {
  let t = String(text || '').trim();
  t = t.replace(/^```(?:json)?\s*/i, '').replace(/\s*```$/, '');
  const a = t.indexOf('{');
  const b = t.lastIndexOf('}');
  if (a === -1 || b <= a) return null;
  try {
    const obj = JSON.parse(t.slice(a, b + 1));
    if (!obj || typeof obj !== 'object' || Array.isArray(obj)) return null;
    return obj;
  } catch {
    return null;
  }
}

async function frageKi(systemPrompt, bildBase64, mediaType, anweisung) {
  const antwort = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    signal: AbortSignal.timeout(KI_TIMEOUT_MS),
    headers: {
      'content-type': 'application/json',
      'x-api-key': process.env.ANTHROPIC_API_KEY,
      'anthropic-version': '2023-06-01',
    },
    body: JSON.stringify({
      model: process.env.ANTHROPIC_MODEL,
      max_tokens: 8000,
      // Wie gründlich die KI vorher "nachdenkt": low = schnell, medium/high = gründlicher, aber langsamer.
      // Änderbar ohne Code über ANTHROPIC_EFFORT in .env.
      output_config: { effort: process.env.ANTHROPIC_EFFORT || 'low' },
      system: systemPrompt,
      messages: [
        {
          role: 'user',
          content: [
            { type: 'image', source: { type: 'base64', media_type: mediaType, data: bildBase64 } },
            { type: 'text', text: anweisung },
          ],
        },
      ],
    }),
  });

  if (!antwort.ok) {
    const fehler = new Error('KI-Fehler');
    fehler.status = antwort.status;
    throw fehler;
  }
  const daten = await antwort.json();
  if (daten.stop_reason === 'refusal') {
    const fehler = new Error('abgelehnt');
    fehler.code = 'ABGELEHNT';
    throw fehler;
  }
  return (daten.content || []).filter((b) => b.type === 'text').map((b) => b.text).join('\n');
}

// ---------- KI-Anfragen: /api/analyse und /api/nachmessung ----------

const LEADS = ['I', 'II', 'III', 'aVR', 'aVL', 'aVF', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6'];
const INTERVALLE = ['pq_ms', 'qrs_ms', 'qt_ms'];

// Separate Anfrage: Detailfoto, nur die fehlenden Punkte messen.
// "fehlend" kommt vom Browser und wird hier streng auf erlaubte Werte gefiltert.
function nachmessAnweisung(fehlend) {
  const f = fehlend && typeof fehlend === 'object' ? fehlend : {};
  const abl = Array.isArray(f.ableitungen) ? f.ableitungen.filter((l) => LEADS.includes(l)) : [];
  const iv = Array.isArray(f.intervalle) ? f.intervalle.filter((k) => INTERVALLE.includes(k)) : [];
  // Kontroll-Ableitung (bereits gemessen) wird mitgemessen, damit der Browser prüfen kann, ob es dasselbe EKG ist
  const anker = LEADS.includes(f.anker) && !abl.includes(f.anker) ? f.anker : null;
  if (anker) abl.push(anker);
  // Mehrere Fotos: alle bekannten Ableitungen dienen zur Kontrolle, soweit auf dem Foto sichtbar
  const kontrolle = Array.isArray(f.kontrolle) ? f.kontrolle.filter((l) => LEADS.includes(l) && !abl.includes(l)) : [];
  const teile = [];
  const format = {};
  if (abl.length) {
    teile.push(`- Ableitungen ${abl.join(', ')}${anker ? ` (${anker} dient zur Kontrolle)` : ''}: je Ableitung st_mm, t_neg_mm, q_ms, q_tief_mm, qs, r_dominant, t_spitz_hoch` + (abl.some((l) => l === 'V1' || l === 'V2') ? ' (bei V1/V2 zusätzlich r_ms und r_s)' : ''));
    format.ableitungen = Object.fromEntries(abl.map((l) => [l, ABL]));
  }
  if (kontrolle.length) {
    teile.push(`- Zur Kontrolle zusätzlich, NUR falls auf diesem Foto sichtbar: Ableitungen ${kontrolle.join(', ')} mit denselben Feldern (nicht sichtbar → null)`);
    format.ableitungen = { ...(format.ableitungen || {}), ...Object.fromEntries(kontrolle.map((l) => [l, ABL])) };
  }
  if (Array.isArray(f.kontrolle) || abl.length) {
    teile.push('- Welche Ableitungen sind auf diesem Foto überhaupt zu sehen? (sichtbare_ableitungen)');
    format.sichtbare_ableitungen = ['II'];
  }
  if (iv.length) {
    teile.push(`- Intervalle: ${iv.join(', ')}`);
    format.intervalle = Object.fromEntries(iv.map((k) => [k, 0]));
  }
  if (f.rhythmusstreifen) {
    teile.push('- Rhythmusstreifen: Zeitstrahl der Schläge (t_r_s, p_welle, pq_ms, qrs_ms), P-Wellen ohne QRS, Rhythmus-Beobachtungen');
    format.rhythmusstreifen = { ableitung: 'II', dauer_s: 10, schlaege: [{ t_r_s: 0.42, p_welle: true, pq_ms: 160, qrs_ms: 90 }], p_ohne_qrs_s: [] };
    format.rhythmus = { regelmaessig: true, p_vor_jedem_qrs: true, pq_zunehmend_bis_ausfall: false, av_dissoziation: false, flimmerwellen: false, flatterwellen: false, kammerflimmern: false, asystolie: false, torsade: false, delta_welle: false, extrasystolen_anzahl: 0, qrs_form_wechselnd: false };
  }
  if (f.achse) { teile.push('- Elektrische Achse in Grad (achse_grad)'); format.achse_grad = 0; }
  if (f.schenkelblock) { teile.push('- Schenkelblock: keiner, RSB, LSB oder unklar'); format.schenkelblock = 'keiner'; }
  if (!teile.length) return null;
  format.unsicher = [];
  format.unsicherheiten = [''];
  return `Dies ist ein zusätzliches Detailfoto eines Teils desselben 12-Kanal-EKGs.
Bei der ersten Messung konnten folgende Punkte nicht sicher abgelesen werden. Miss NUR diese Punkte – soweit sie auf DIESEM Foto zu sehen sind (sonst null):
${teile.join('\n')}

Antworte ausschließlich mit einem einzigen JSON-Objekt in genau diesem Aufbau (nur diese Felder).
Zahlen als Zahl. Auch auf diesem Foto nicht ablesbar → null. Nur unsicher ablesbar → Wert angeben UND in "unsicher" eintragen (Ableitungsname bzw. rhythmusstreifen, pq, qrs, qt, achse, schenkelblock).
${JSON.stringify(format, null, 1)}

Keine Diagnose, keine Ampel, keine Dringlichkeit.`;
}

async function kiAnfrage(req, res, art) {
  if (!process.env.ANTHROPIC_API_KEY || !process.env.ANTHROPIC_MODEL) {
    return sendeJson(res, 500, { fehler: 'Die KI ist noch nicht eingerichtet. Bitte Schlüssel und Modell in der Datei .env eintragen.' });
  }

  let systemPrompt;
  try {
    systemPrompt = fs.readFileSync(SYSTEM_PROMPT_DATEI, 'utf8').trim(); // bei jeder Anfrage frisch lesen
  } catch {
    systemPrompt = '';
  }
  if (!systemPrompt) {
    return sendeJson(res, 503, { fehler: 'Die Mess-Anweisung für die KI fehlt (Datei prompt/system.md). Bis dahin: Demo-Modus nutzen.' });
  }

  let body;
  try {
    body = JSON.parse(await leseBody(req));
  } catch (e) {
    if (e.code === 'ZU_GROSS') return sendeJson(res, 413, { fehler: 'Das Bild ist zu groß.' });
    return sendeJson(res, 400, { fehler: 'Das Bild konnte nicht gelesen werden.' });
  }

  const treffer = /^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)$/.exec(String(body.bild || ''));
  if (!treffer) return sendeJson(res, 400, { fehler: 'Bitte ein Foto im Format JPEG oder PNG wählen.' });
  const [, mediaType, base64] = treffer;

  const anweisung = art === 'nachmessung' ? nachmessAnweisung(body.fehlend) : FORMAT_ANWEISUNG;
  if (!anweisung) return sendeJson(res, 400, { fehler: 'Es wurde nichts zum Nachmessen angegeben.' });
  const gueltig = art === 'nachmessung' ? () => true : (o) => o.bild && o.ableitungen;

  try {
    // Bei ungültiger Antwort genau einmal wiederholen
    for (let versuch = 1; versuch <= 2; versuch++) {
      const messung = jsonAusText(await frageKi(systemPrompt, base64, mediaType, anweisung));
      if (messung && gueltig(messung)) return sendeJson(res, 200, { messung });
    }
    return sendeJson(res, 502, { fehler: 'Die KI hat keine verwertbare Antwort geliefert. Bitte erneut versuchen.' });
  } catch (e) {
    if (e.name === 'TimeoutError' || e.name === 'AbortError') {
      return sendeJson(res, 504, { fehler: 'Die KI hat zu lange gebraucht. Bitte erneut versuchen.' });
    }
    if (e.code === 'ABGELEHNT') return sendeJson(res, 502, { fehler: 'Die KI hat die Auswertung abgelehnt.' });
    if (e.status === 401 || e.status === 403) return sendeJson(res, 500, { fehler: 'Der KI-Schlüssel wird nicht akzeptiert. Bitte .env prüfen.' });
    if (e.status === 429) return sendeJson(res, 503, { fehler: 'Die KI ist gerade ausgelastet. Bitte kurz warten und erneut versuchen.' });
    if (e.status) return sendeJson(res, 502, { fehler: 'Die KI ist gerade nicht erreichbar. Bitte erneut versuchen.' });
    return sendeJson(res, 502, { fehler: 'Keine Verbindung zur KI. Bitte Internet prüfen und erneut versuchen.' });
  }
}

// ---------- NPE-Zweitauswertung (lokal, ohne Internet/API) ----------
// Startet bei Bedarf einen Python-Dienst (experimente/npe_ptbxl/npe_dienst.py), der das NPE einmal lädt.
// Bilder gehen nur über eine Pipe im Arbeitsspeicher – nichts wird gespeichert oder geloggt.
const { spawn } = require('node:child_process');
const NPE_SKRIPT = path.join(ROOT, 'experimente', 'npe_ptbxl', 'npe_dienst.py');
let npeProzess = null, npeBereit = null, npePuffer = '', npeNaechsteId = 1;
const npeWartend = new Map();

function npeStarten() {
  if (npeBereit) return npeBereit;
  npeBereit = new Promise((resolve, reject) => {
    if (!fs.existsSync(NPE_SKRIPT)) return reject(new Error('NPE-Dienst nicht gefunden'));
    const p = spawn(process.env.NPE_PYTHON || 'python', ['-I', '-X', 'utf8', NPE_SKRIPT], { stdio: ['pipe', 'pipe', 'ignore'] });
    npeProzess = p;
    const startZeit = setTimeout(() => reject(new Error('NPE-Start dauert zu lange')), 60_000);
    p.on('error', () => { clearTimeout(startZeit); npeBereit = null; reject(new Error('Python nicht gefunden')); });
    p.on('exit', () => {
      npeBereit = null; npeProzess = null;
      for (const [, w] of npeWartend) w.reject(new Error('NPE-Dienst beendet'));
      npeWartend.clear();
    });
    p.stdout.setEncoding('utf8');
    p.stdout.on('data', (stueck) => {
      npePuffer += stueck;
      let nl;
      while ((nl = npePuffer.indexOf('\n')) >= 0) {
        const zeile = npePuffer.slice(0, nl); npePuffer = npePuffer.slice(nl + 1);
        let msg; try { msg = JSON.parse(zeile); } catch { continue; }
        if (msg.bereit) { clearTimeout(startZeit); resolve(); continue; }
        const w = npeWartend.get(msg.id);
        if (w) { npeWartend.delete(msg.id); clearTimeout(w.timer); msg.fehler ? w.reject(new Error(msg.fehler)) : w.resolve(msg.ergebnis); }
      }
    });
  });
  npeBereit.catch(() => { npeBereit = null; });
  return npeBereit;
}

async function npeAuswerten(bild) {
  await npeStarten();
  const id = npeNaechsteId++;
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => { npeWartend.delete(id); reject(new Error('NPE-Zeitüberschreitung')); }, 60_000);
    npeWartend.set(id, { resolve, reject, timer });
    npeProzess.stdin.write(JSON.stringify({ id, bild }) + '\n');
  });
}

async function npeAnfrage(req, res) {
  let body;
  try { body = JSON.parse(await leseBody(req)); } catch (e) {
    return sendeJson(res, e.code === 'ZU_GROSS' ? 413 : 400, { fehler: 'Das Bild konnte nicht gelesen werden.' });
  }
  const bild = String(body.bild || '');
  if (!/^data:image\/(?:jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(bild)) return sendeJson(res, 400, { fehler: 'Bitte ein Foto im Format JPEG oder PNG wählen.' });
  try {
    return sendeJson(res, 200, { npe: await npeAuswerten(bild) });
  } catch (e) {
    return sendeJson(res, 503, { fehler: 'Die NPE-Zweitauswertung ist gerade nicht verfügbar.' });
  }
}

// ---------- Mendeley-Datensatz (gelabelte EKG-Bilder, aus Branch selbsttest-und-datenaufteilung) ----------
// Blind-Fälle aus daten/testfaelle/referenz.csv bleiben ausgeblendet, damit sie bis zum Schluss ungesehen bleiben.
function blindDateien() {
  try {
    return new Set(fs.readFileSync(TESTFAELLE_REFERENZ, 'utf8').split(/\r?\n/).slice(1)
      .map((z) => z.split(';')).filter((s) => s[1] === 'Blind' && s[3]).map((s) => s[3].trim()));
  } catch {
    return new Set();
  }
}

function datensatzListe() {
  const blind = blindDateien();
  try {
    return fs.readFileSync(path.join(MENDELEY_DIR, 'uebersicht.csv'), 'utf8').split(/\r?\n/).slice(1)
      .map((z) => z.split(';')).filter((s) => s[0] && s[1])
      .map(([datei, klasse]) => ({ datei: datei.trim(), klasse: klasse.trim() }))
      .filter((e) => !blind.has(e.datei))
      .filter((e) => fs.existsSync(path.join(MENDELEY_DIR, e.datei)));
  } catch {
    return [];
  }
}

// ---------- Server ----------

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://localhost');

  if (req.method === 'POST' && url.pathname === '/api/analyse') return kiAnfrage(req, res, 'analyse');
  if (req.method === 'POST' && url.pathname === '/api/nachmessung') return kiAnfrage(req, res, 'nachmessung');
  if (req.method === 'POST' && url.pathname === '/api/npe') return npeAnfrage(req, res);

  if (req.method === 'GET' && url.pathname === '/api/beispiele') {
    let dateien = [];
    try {
      dateien = fs.readdirSync(BEISPIEL_DIR).filter((d) => /\.(png|jpe?g)$/i.test(d)).sort();
    } catch {}
    return sendeJson(res, 200, { dateien });
  }

  if (req.method === 'GET' && url.pathname === '/api/datensatz') {
    return sendeJson(res, 200, { bilder: datensatzListe() });
  }

  if (req.method === 'GET' && url.pathname.startsWith('/datensatz/')) {
    const teil = decodeURIComponent(url.pathname.slice('/datensatz/'.length));
    const erlaubt = datensatzListe().some((e) => e.datei === teil);
    const datei = erlaubt ? sichererPfad(MENDELEY_DIR, encodeURIComponent(teil).replace(/%2F/g, '/')) : null;
    return datei ? sendeDatei(res, datei) : sendeJson(res, 404, { fehler: 'Nicht gefunden' });
  }

  if (req.method === 'GET' && url.pathname.startsWith('/beispiel/')) {
    const datei = sichererPfad(BEISPIEL_DIR, url.pathname.slice('/beispiel/'.length));
    return datei ? sendeDatei(res, datei) : sendeJson(res, 404, { fehler: 'Nicht gefunden' });
  }

  if (req.method === 'GET') {
    const teil = url.pathname === '/' ? 'index.html' : url.pathname.slice(1);
    const datei = sichererPfad(PUBLIC_DIR, teil);
    return datei ? sendeDatei(res, datei) : sendeJson(res, 404, { fehler: 'Nicht gefunden' });
  }

  sendeJson(res, 405, { fehler: 'Nicht erlaubt' });
});

server.listen(PORT, () => {
  const adressen = Object.values(os.networkInterfaces())
    .flat()
    .filter((n) => n && n.family === 'IPv4' && !n.internal)
    .map((n) => n.address);
  console.log('\nEKG-AI läuft (Prototyp – nur Testdaten).');
  console.log(`  Laptop:        http://localhost:${PORT}`);
  for (const a of adressen) console.log(`  Handy (WLAN):  http://${a}:${PORT}`);
  console.log(`  Demo-Modus:    http://localhost:${PORT}/?demo=1\n`);
});
