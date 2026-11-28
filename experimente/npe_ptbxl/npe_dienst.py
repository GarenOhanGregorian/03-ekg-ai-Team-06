"""
NPE-Dienst für die App (lokal, kein Internet, keine API-Kosten).
Liest pro Zeile JSON {"id": ..., "bild": "data:image/...;base64,..."} von stdin,
antwortet pro Zeile JSON {"id": ..., "ergebnis": {...}} oder {"id": ..., "fehler": "..."} auf stdout.
Bilder werden nur im Arbeitsspeicher verarbeitet – nichts wird gespeichert oder geloggt.

Einmalig vorbereiten:  python -I -X utf8 npe_dienst.py --exportieren   (Entscheidungsschicht speichern)
"""
import os, sys, io, json, glob, base64, pickle, warnings
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
warnings.filterwarnings('ignore')
import numpy as np, torch
from PIL import Image

torch.set_num_threads(4)
# Modelle liegen im Projekt (experimente/npe_ptbxl/modelle); anderer Ort über Umgebungsvariable NPE_MODELLE
DATEN = os.environ.get('NPE_MODELLE') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modelle')
ENTSCHEIDUNG = DATEN + '/npe_entscheidung.pkl'
KLASSEN = ['normal', 'akuter Infarkt', 'Zustand nach Infarkt', 'abnormaler Herzschlag']
AMPEL = ['GRÜN', 'ROT', 'GELB', 'GELB']

from stufe3 import netz_laden, merkmale_v2, kriterien_v2, L
from rhythmus import merkmale_batch as rhythmus_merkmale
from mendeley_digital import digitalisiere_bild, layout_pruefen

nn_ = np.load(DATEN + '/mess2_norm.npz'); NORM = (nn_['mu'], np.maximum(nn_['sd'], 1e-3)); NAMEN = list(nn_['namen'])
NETZE = [netz_laden(p, 77) for p in sorted(glob.glob(DATEN + '/npe_ptbxl_v2_s*.pt'))]


def merkmale(S, R):
    return np.c_[np.mean([merkmale_v2(n, S, R, NORM, NAMEN)[0] for n in NETZE], 0), rhythmus_merkmale(R)]


def exportieren():
    # braucht die Trainingsdaten (nur auf dem Rechner, auf dem trainiert wurde)
    from stufe3 import DATEN as TRAININGSDATEN
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    m = np.load(TRAININGSDATEN + '/mendeley_entwicklung.npz')
    w = np.array([1.0 / (m['G'] == g).sum() for g in m['G']])
    mod = make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=5000, class_weight='balanced'))
    mod.fit(merkmale(m['S'], m['R']), m['Y'], logisticregression__sample_weight=w)
    pickle.dump(mod, open(ENTSCHEIDUNG, 'wb'))
    print('Entscheidungsschicht gespeichert:', ENTSCHEIDUNG)


def auswerten(daten_url, mod):
    kopf, b64 = daten_url.split(',', 1)
    bild = Image.open(io.BytesIO(base64.b64decode(b64)))
    ok, grund = layout_pruefen(bild)
    if not ok:
        return {'layout_ok': False, 'grund': grund}
    S, R, info = digitalisiere_bild(bild)
    S, R = S[None], R[None]
    p = mod.predict_proba(merkmale(S, R))[0]
    with torch.no_grad():
        outs = [n(torch.from_numpy(S), torch.from_numpy(R)) for n in NETZE]
    mu = np.mean([o[1].numpy()[0] for o in outs], 0)
    var = np.mean([np.exp(o[2].numpy()[0]) for o in outs], 0) + np.var([o[1].numpy()[0] for o in outs], 0)
    wert, unsicher = mu * NORM[1] + NORM[0], np.sqrt(var) * NORM[1]
    i = {n: k for k, n in enumerate(NAMEN)}
    krit = kriterien_v2(wert[None], NAMEN)[0]
    g = lambda n: {'wert': round(float(wert[i[n]]), 1), 'pm': round(float(unsicher[i[n]]), 1)}
    return {
        'layout_ok': True,
        'befund': [{'name': KLASSEN[k], 'p': round(float(p[k]), 3)} for k in np.argsort(-p)],
        'ampel': AMPEL[int(p.argmax())],
        'messwerte': {'Herzfrequenz': {**g('HR_Ventr_Global'), 'einheit': '/min'}, 'PQ': {**g('PR_Int_Global'), 'einheit': 'ms'},
                      'QRS': {**g('QRS_Dur_Global'), 'einheit': 'ms'}, 'QTc': {**g('QT_IntBazett_Global'), 'einheit': 'ms'},
                      'Achse': {**g('R_AxisFrontal_Global'), 'einheit': '°'}},
        'st_mm': {l: round(float(wert[i['ST_Amp_' + l]] * 10), 1) for l in L},
        'kriterien': {'STEMI-Kriterien': bool(krit[0]), 'Q-Zacken ≥ 40 ms': bool(krit[4]), 'T-Negativierung': bool(krit[7])},
        'digitalisierung': info,
    }


if __name__ == '__main__':
    if '--exportieren' in sys.argv:
        exportieren(); sys.exit()
    mod = pickle.load(open(ENTSCHEIDUNG, 'rb'))
    print(json.dumps({'bereit': True}), flush=True)
    for zeile in sys.stdin:
        try:
            a = json.loads(zeile)
            print(json.dumps({'id': a.get('id'), 'ergebnis': auswerten(a['bild'], mod)}, ensure_ascii=False), flush=True)
        except Exception as e:
            print(json.dumps({'id': (a.get('id') if isinstance(a, dict) else None) if 'a' in dir() else None, 'fehler': 'NPE-Auswertung fehlgeschlagen'}), flush=True)
