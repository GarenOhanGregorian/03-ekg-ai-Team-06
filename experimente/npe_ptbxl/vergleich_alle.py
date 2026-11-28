"""
Ampel-Vergleich auf ALLEN 928 Mendeley-Bildern (Validierung + Entwicklung, NPE dort per Kreuzvalidierung):
  Sprach-KI + originales REGELWERK (App)  vs.  NPE-Ensemble + Entscheidungsschicht
Wahrheit: normal → GRÜN, akuter Infarkt → ROT, Zustand nach Infarkt / abnormaler Herzschlag → GELB.
"""
import os, csv, json, subprocess
import numpy as np
from math import comb, sqrt


def wilson(k, n, z=1.96):
    if not n: return (0, 0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - h) / d * 100, 1), round((c + h) / d * 100, 1))

ORDNER = os.path.dirname(os.path.abspath(__file__))
WAHR = {'normal': 'GRÜN', 'myokardinfarkt': 'ROT', 'zustand_nach_myokardinfarkt': 'GELB', 'abnormaler_herzschlag': 'GELB'}

ki = {}
for roh in ['sprachki_roh.jsonl', 'sprachki_roh_entw.jsonl']:
    aus = roh.replace('roh', 'ampel')
    subprocess.run(['node', os.path.join(ORDNER, 'regelwerk_app.js'), os.path.join(ORDNER, roh), os.path.join(ORDNER, aus)], check=True)
    for z in open(os.path.join(ORDNER, aus), encoding='utf-8'):
        r = json.loads(z)
        if 'ampel' in r or r['datei'] not in ki: ki[r['datei']] = r
rows = list(csv.DictReader(open(os.path.join(ORDNER, 'validierung.csv'), encoding='utf-8'), delimiter=';')) +        list(csv.DictReader(open(os.path.join(ORDNER, 'entwicklung.csv'), encoding='utf-8'), delimiter=';'))
npe = {r['datei']: r for r in csv.DictReader(open(os.path.join(ORDNER, 'npe_alle_vorhersagen.csv'), encoding='utf-8'), delimiter=';')}

dateien = [r['datei'] for r in rows if 'ampel' in ki.get(r['datei'], {})]  # nur Bilder, die die Sprach-KI messen konnte
klasse = {r['datei']: r['klasse'] for r in rows}; gruppe = {r['datei']: r['ekg_gruppe'] for r in rows}
wahr = np.array([WAHR[klasse[d]] for d in dateien])
a_npe = np.array([WAHR[npe[d]['vorhersage']] for d in dateien])
a_ki = np.array([ki.get(d, {}).get('ampel', 'FEHLER') for d in dateien])
a_ki_ohne = np.array([ki.get(d, {}).get('ampel_ohne_nachfrage', 'FEHLER') for d in dateien])


def mcnemar(r1, r2):
    b = int(np.sum(r1 & ~r2)); c = int(np.sum(~r1 & r2)); n = b + c
    p = min(1.0, 2 * sum(comb(n, k) for k in range(0, min(b, c) + 1)) / 2 ** n) if n else 1.0
    return b, c, p


def je_ekg(ampel):
    """Mehrheit der Bilder je EKG (bei Gleichstand: schwerere Farbe)."""
    rang = {'ROT': 4, 'GELB': 3, 'OFFEN': 2, 'GRAU': 1, 'GRÜN': 0, 'FEHLER': -1}
    g2 = {}
    for d, a in zip(dateien, ampel):
        g2.setdefault(gruppe[d], []).append(a)
    out = {}
    for g, l in g2.items():
        z = {a: l.count(a) for a in set(l)}
        out[g] = max(z, key=lambda a: (z[a], rang[a]))
    return out


gs = sorted({gruppe[d] for d in dateien})
wahr_g = np.array([WAHR[klasse[next(d for d in dateien if gruppe[d] == g)]] for g in gs])
erg = {'bilder': len(dateien), 'ekgs': len(gs), 'klassen_im_teil_je_ekg': {k: int(sum(1 for g in gs if klasse[next(d for d in dateien if gruppe[d] == g)] == k)) for k in WAHR}}
for name, a in [('NPE', a_npe), ('Sprach-KI (App, mit Nachfrage)', a_ki), ('Sprach-KI (App, ohne Nachfrage entschieden)', a_ki_ohne)]:
    ag = je_ekg(a); ag = np.array([ag[g] for g in gs])
    rot = wahr == 'ROT'; rot_g = wahr_g == 'ROT'
    FARBEN = ['GRÜN', 'GELB', 'ROT']
    spalten = FARBEN + ['OFFEN', 'GRAU']
    tab = {w: {s: int(np.sum((wahr_g == w) & (ag == s))) for s in spalten} for w in FARBEN}
    je_farbe = {w: f'{tab[w][w]}/{int(np.sum(wahr_g == w))} ({100 * tab[w][w] / max(1, np.sum(wahr_g == w)):.1f} %)' for w in FARBEN}
    k_ok = int(np.sum(ag == wahr_g))
    klassen_g = np.array([klasse[next(d for d in dateien if gruppe[d] == g)] for g in gs])
    je_klasse = {k: f'{int(np.sum((klassen_g == k) & (ag == wahr_g)))}/{int(np.sum(klassen_g == k))}' for k in WAHR}
    erg[name] = {
        'je_ekg_95%_bereich': wilson(k_ok, len(gs)),
        'je_farbe_erkannt_je_ekg': je_farbe,
        'je_mendeley_klasse_ampel_richtig_je_ekg': je_klasse,
        'ROT_uebersehen_je_ekg': f'{int(np.sum((wahr_g == "ROT") & (ag != "ROT")))}/{int(np.sum(wahr_g == "ROT"))}',
        'GELB_als_GRUEN_je_ekg': f'{tab["GELB"]["GRÜN"]}/{int(np.sum(wahr_g == "GELB"))}',
        'fehlertabelle_je_ekg_zeile_wahr': tab,
        'ampel_richtig_je_bild': round(float((a == wahr).mean()), 4),
        'ampel_richtig_je_ekg': round(float((ag == wahr_g).mean()), 4),
        'akuter_infarkt_als_ROT_je_ekg': f'{int(np.sum(ag[rot_g] == "ROT"))}/{int(rot_g.sum())}',
        'faelschlich_ROT_je_ekg': f'{int(np.sum((ag == "ROT") & ~rot_g))}/{int((~rot_g).sum())}',
        'OFFEN_je_bild': int(np.sum(a == 'OFFEN')), 'GRAU_je_bild': int(np.sum(a == 'GRAU')), 'FEHLER': int(np.sum(a == 'FEHLER')),
        'verteilung': {k: int(v) for k, v in zip(*np.unique(a, return_counts=True))},
    }
for name, a in [('mit Nachfrage', a_ki), ('ohne Nachfrage', a_ki_ohne)]:
    b, c, p = mcnemar(a_npe == wahr, a == wahr)
    erg[f'McNemar NPE vs. Sprach-KI ({name}), je Bild'] = {'nur_NPE_richtig': b, 'nur_SprachKI_richtig': c, 'p': p}
    ag_n = je_ekg(a_npe); ag_k = je_ekg(a)
    rn = np.array([ag_n[g] for g in gs]) == wahr_g; rk = np.array([ag_k[g] for g in gs]) == wahr_g
    b, c, p = mcnemar(rn, rk)
    erg[f'McNemar NPE vs. Sprach-KI ({name}), je EKG'] = {'nur_NPE_richtig': b, 'nur_SprachKI_richtig': c, 'p': p}
json.dump(erg, open(os.path.join(ORDNER, 'vergleich_ampel_alle.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(erg, ensure_ascii=False, indent=1))
