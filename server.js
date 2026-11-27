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
  "unsicherheiten": [""]
}

Erklärung der Felder:
- schlaege: ein Eintrag pro QRS-Komplex im Rhythmusstreifen, t_r_s = Zeitpunkt der R-Zacke in Sekunden ab Streifenbeginn.
- p_ohne_qrs_s: Zeitpunkte von P-Wellen, auf die kein QRS-Komplex folgt.
- ableitungen: für alle 12 Ableitungen dieselben Felder; nicht auswertbare Ableitung → null.
  st_mm positiv = Hebung, negativ = Senkung. r_dominant = deutliche R-Zacke bzw. R/S > 1. t_spitz_hoch = hohe, spitze, schmalbasige T-Welle.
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
    if (!obj || typeof obj !== 'object' || !obj.bild || !obj.ableitungen) return null;
    return obj;
  } catch {
    return null;
  }
}

async function frageKi(systemPrompt, bildBase64, mediaType) {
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
            { type: 'text', text: FORMAT_ANWEISUNG },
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

// ---------- /api/analyse ----------

async function analyse(req, res) {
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
    return sendeJson(res, 503, {
      fehler: 'Die medizinischen Vorgaben fehlen noch (Datei prompt/system.md). Das Medizin-Team legt sie an. Bis dahin: Demo-Modus nutzen.',
    });
  }

  let bild;
  try {
    const body = JSON.parse(await leseBody(req));
    bild = String(body.bild || '');
  } catch (e) {
    if (e.code === 'ZU_GROSS') return sendeJson(res, 413, { fehler: 'Das Bild ist zu groß.' });
    return sendeJson(res, 400, { fehler: 'Das Bild konnte nicht gelesen werden.' });
  }

  const treffer = /^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)$/.exec(bild);
  if (!treffer) return sendeJson(res, 400, { fehler: 'Bitte ein Foto im Format JPEG oder PNG wählen.' });
  const [, mediaType, base64] = treffer;

  try {
    // Bei ungültiger Antwort genau einmal wiederholen
    for (let versuch = 1; versuch <= 2; versuch++) {
      const text = await frageKi(systemPrompt, base64, mediaType);
      const messung = jsonAusText(text);
      if (messung) return sendeJson(res, 200, { messung });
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

// ---------- Mendeley-Datensatz (gelabelte EKG-Bilder) ----------
// Blind-Fälle aus daten/testfaelle/referenz.csv und die Bilder in daten/zweitephase werden ausgeblendet,
// damit sie bis zum Schluss ungesehen bleiben.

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
      .filter((e) => fs.existsSync(path.join(MENDELEY_DIR, e.datei))); // Bilder der zweiten Phase sind verschoben → ausgeblendet
  } catch {
    return [];
  }
}

// ---------- Server ----------

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://localhost');

  if (req.method === 'POST' && url.pathname === '/api/analyse') return analyse(req, res);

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
