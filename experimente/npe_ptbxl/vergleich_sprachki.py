"""
Schickt die 454 gesperrten Validierungsbilder durch die App (Sprach-KI-Messung über POST /api/analyse),
genau wie die App: auf 1600 Pixel verkleinert, JPEG 0,9. Ergebnisse werden laufend gespeichert (fortsetzbar).
Danach: originales REGELWERK (regelwerk_app.js) → Ampel → Vergleich mit dem NPE.
"""
import os, sys, io, csv, json, base64, time, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from PIL import Image

ORDNER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(ORDNER, '..', '..', 'daten', 'mendeley_ekg_bilder')
ROH = os.path.join(ORDNER, os.environ.get('ROH', 'sprachki_roh.jsonl'))
LISTE = os.environ.get('LISTE', 'validierung.csv')
PARALLEL = int(os.environ.get('PARALLEL', 4))


def anfrage(datei):
    im = Image.open(os.path.join(B, datei)).convert('RGB')
    f = min(1, 1600 / max(im.size)); im = im.resize((round(im.width * f), round(im.height * f)))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=90)
    body = json.dumps({'bild': 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()}).encode()
    for versuch in range(3):
        try:
            req = urllib.request.Request('http://localhost:3000/api/analyse', data=body, headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=200) as r:
                d = json.loads(r.read())
            if d.get('messung'):
                return {'datei': datei, 'messung': d['messung']}
            fehler = d.get('fehler')
        except urllib.error.HTTPError as e:
            try: fehler = json.loads(e.read()).get('fehler')
            except Exception: fehler = f'HTTP {e.code}'
        except Exception as e:
            fehler = str(e)
        time.sleep(5 * (versuch + 1))
    return {'datei': datei, 'fehler': fehler}


if __name__ == '__main__':
    rows = list(csv.DictReader(open(os.path.join(ORDNER, LISTE), encoding='utf-8'), delimiter=';'))
    erledigt = set()
    if os.path.exists(ROH):
        for z in open(ROH, encoding='utf-8'):
            r = json.loads(z)
            if r.get('messung'): erledigt.add(r['datei'])
    offen = [r['datei'] for r in rows if r['datei'] not in erledigt]
    print(f'{len(erledigt)} schon fertig, {len(offen)} offen', flush=True)
    t0 = time.time()
    with ThreadPoolExecutor(PARALLEL) as ex, open(ROH, 'a', encoding='utf-8') as f:
        futs = [ex.submit(anfrage, d) for d in offen]
        for i, fu in enumerate(as_completed(futs)):
            r = fu.result(); f.write(json.dumps(r, ensure_ascii=False) + '\n'); f.flush()
            if (i + 1) % 20 == 0:
                print(f'{i + 1}/{len(offen)}  ({time.time() - t0:.0f} s)', flush=True)
    print('fertig', flush=True)
