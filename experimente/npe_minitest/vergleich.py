"""
Vergleich NPE ↔ Sprach-KI (über die laufende App, POST /api/analyse).
 (a) 8 simulierte Streifen mit bekannter Wahrheit, als EKG-Papier gezeichnet
 (b) echte Bilder: beispiel_01–04 und die Tuning-Fälle Fall01–05 (Blind-Fälle 06–08 bleiben unberührt)
Aufruf: python -I vergleich.py   (Server muss auf http://localhost:3000 laufen)
"""
import sys, os, io, json, base64, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from simulator import prior_ziehen, ein_streifen, FS, N, NAMEN
from merkmale import merkmale, r_zacken
from digitalisieren import digitalisiere
from zeichnen import zeichne
import trainieren  # noqa: F401  (Klasse Einbettung muss für torch.load bekannt sein)
from trainieren import Einbettung  # noqa: F401

ORDNER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(ORDNER, '..', '..', 'daten')
posterior = torch.load(os.path.join(ORDNER, 'posterior.pt'), weights_only=False)


def npe(sig):
    S = posterior.sample((1000,), x=torch.tensor(merkmale(sig)).unsqueeze(0), show_progress_bars=False, reject_outside_prior=False).detach().numpy()
    return np.median(S, 0), np.percentile(S, 5, 0), np.percentile(S, 95, 0)


def frage_ki(pfad):
    with open(pfad, 'rb') as f:
        daten = f.read()
    typ = 'image/png' if pfad.endswith('.png') else 'image/jpeg'
    body = json.dumps({'bild': f'data:{typ};base64,' + base64.b64encode(daten).decode()}).encode()
    req = urllib.request.Request('http://localhost:3000/api/analyse', data=body, headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=150) as r:
            return json.loads(r.read()).get('messung')
    except Exception as e:
        return {'_fehler': str(e)}


def ki_werte(m):
    """Aus der KI-Messung dieselben 6 Größen ableiten (wie das lokale Regelwerk)."""
    if not m or '_fehler' in m:
        return [np.nan] * 6
    s = sorted([b['t_r_s'] for b in (m.get('rhythmusstreifen') or {}).get('schlaege') or [] if isinstance(b.get('t_r_s'), (int, float))])
    rr = np.median(np.diff(s)) if len(s) > 2 else np.nan
    iv = m.get('intervalle') or {}
    qt = iv.get('qt_ms')
    a2 = (m.get('ableitungen') or {}).get('II') or {}
    st = a2.get('st_mm') if isinstance(a2.get('st_mm'), (int, float)) else np.nan
    t_neg = a2.get('t_neg_mm') if isinstance(a2.get('t_neg_mm'), (int, float)) else np.nan
    f = lambda v: v if isinstance(v, (int, float)) else np.nan
    return [60 / rr if rr == rr else np.nan, f(iv.get('pq_ms')), f(iv.get('qrs_ms')),
            f(qt) / np.sqrt(rr) if (isinstance(qt, (int, float)) and rr == rr) else np.nan, st,
            -t_neg / 10 if t_neg == t_neg and t_neg > 0 else np.nan]


if __name__ == '__main__':
    rng = np.random.default_rng(7)
    os.makedirs(os.path.join(ORDNER, 'bilder'), exist_ok=True)
    # ---------- (a) Simulationen ----------
    th = prior_ziehen(8, rng)
    sims, pfade = [], []
    for i, t in enumerate(th):
        s = ein_streifen(t, rng); sims.append(s)
        p = os.path.join(ORDNER, 'bilder', f'sim_{i + 1}.png'); zeichne(s, p); pfade.append(p)
    # ---------- (b) echte Bilder ----------
    echt = {f'beispiel_0{i}': (os.path.join(B, 'beispielbilder', f'beispiel_0{i}' + ('_handschrift' if i > 2 else '') + '.png'), (140, 1380, 2085, 1650)) for i in range(1, 5)}
    echt.update({f'Fall0{i}': (os.path.join(B, 'testfaelle', f'Fall0{i}.jpg'), (200, 1180, 2120, 1500)) for i in range(1, 6)})
    geraet_hf = {'Fall01': 81, 'Fall02': 103, 'Fall03': 67, 'Fall04': 84, 'Fall05': 116}

    t0 = time.time()
    with ThreadPoolExecutor(4) as ex:
        ki_sim = list(ex.map(frage_ki, pfade))
        ki_echt = dict(zip(echt, ex.map(frage_ki, [p for p, _ in echt.values()])))
    print(f'KI-Anfragen fertig nach {time.time() - t0:.0f} s', flush=True)

    erg = {'simuliert': [], 'echt': []}
    for i, (t, s, m) in enumerate(zip(th, sims, ki_sim)):
        med, lo, hi = npe(s)
        erg['simuliert'].append({'fall': f'sim_{i + 1}', 'wahrheit': t.round(2).tolist(), 'npe': med.round(2).tolist(),
                                 'npe_lo': lo.round(2).tolist(), 'npe_hi': hi.round(2).tolist(),
                                 'ki': np.round(ki_werte(m), 2).tolist(), 'ki_fehler': (m or {}).get('_fehler')})
    for k, (p, box) in echt.items():
        s, info = digitalisiere(p, box)
        med, lo, hi = npe(s)
        pk = r_zacken(s)
        erg['echt'].append({'fall': k, 'geraet_hf': geraet_hf.get(k), 'lokal_r_zacken_hf': round(60 / np.median(np.diff(pk) / FS), 1) if len(pk) > 2 else None,
                            'npe': med.round(2).tolist(), 'npe_lo': lo.round(2).tolist(), 'npe_hi': hi.round(2).tolist(),
                            'ki': np.round(ki_werte(ki_echt[k]), 2).tolist(), 'digitalisierung': info, 'ki_fehler': (ki_echt[k] or {}).get('_fehler')})

    # Zusammenfassung Simulation: mittlerer absoluter Fehler
    W = np.array([e['wahrheit'] for e in erg['simuliert']])
    for name in ['npe', 'ki']:
        V = np.array([e[name] for e in erg['simuliert']], float)
        erg[f'MAE_sim_{name}'] = {NAMEN[i]: (round(float(np.nanmean(np.abs(V[:, i] - W[:, i]))), 2), int(np.sum(~np.isnan(V[:, i])))) for i in range(6)}
    with open(os.path.join(ORDNER, 'ergebnis_vergleich.json'), 'w', encoding='utf-8') as f:
        json.dump(erg, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in erg.items() if k.startswith('MAE')}, ensure_ascii=False, indent=1))
    for e in erg['echt']:
        print(e['fall'], 'Gerät', e['geraet_hf'], '| lokal', e['lokal_r_zacken_hf'], '| NPE HF', e['npe'][0], f"[{e['npe_lo'][0]}–{e['npe_hi'][0]}]", '| KI HF', e['ki'][0])
