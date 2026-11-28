"""
Stufe 3: Entscheidungsschicht auf dem NPE-Posterior.
Merkmale je Bild (aus dem NUR auf PTB-XL trainierten NPE → kein Mendeley-Leck):
  - Klassen-Posterior (4)
  - Messwert-Posterior: Mittelwert + log-Varianz für HF, PR, QRS, QTc, Achse, ST in 12 Ableitungen (34)
  - abgeleitete Kriterien wie im REGELWERK: STEMI-Kriterium erfüllt, max. ST-Hebung, Anzahl Ableitungen mit Hebung,
    ST-Senkung, Frequenz-/QRS-Abweichungen
  - optional: 256-dim. Einbettung (verdichtet)
Prüfung: 5-fache Kreuzvalidierung nach EKG-Gruppe auf der Entwicklung (gleiche Falten wie Stufe 2).
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
from modell import EKGNPE, MESS_MITTEL, MESS_SKALA
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.decomposition import PCA

torch.set_num_threads(16)
DATEN = 'C:/Users/garen/ekg_ptbxl_daten'
ORDNER = os.path.dirname(os.path.abspath(__file__))
L = ['I', 'II', 'III', 'aVR', 'aVL', 'aVF', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6']
PAARE = [('II', 'III'), ('III', 'aVF'), ('II', 'aVF'), ('I', 'aVL'), ('I', 'V5'), ('I', 'V6'), ('aVL', 'V5'), ('aVL', 'V6'),
         ('V5', 'V6'), ('V1', 'V2'), ('V2', 'V3'), ('V3', 'V4'), ('V4', 'V5')]
TH = np.array([0.15 if l in ('V2', 'V3') else 0.1 for l in L])


def netz_laden(pfad=DATEN + '/npe_ptbxl_s0.pt', n_mess=17):
    net = EKGNPE(n_mess=n_mess); net.load_state_dict(torch.load(pfad)); net.eval(); return net


def kriterien_v2(werte, namen):
    """Kriterien aus spec.md auf den NPE-Messwerten (v2: 77 Größen)."""
    idx = {n: i for i, n in enumerate(namen)}
    g = lambda a: werte[:, [idx[f'{a}_{l}'] for l in L]]
    st, qd, ta, ra = g('ST_Amp'), g('Q_Dur'), g('T_Amp'), g('R_Amp')
    def paar(maske):
        return np.array([sum(h[L.index(a)] and h[L.index(b)] for a, b in PAARE) for h in maske])
    stemi = paar(st >= TH)
    q = paar(qd >= 40)
    tneg = paar((ta <= -0.1) & (ra >= 0.3))
    return np.c_[stemi > 0, stemi, st.max(1), st.min(1), q > 0, q, qd.max(1), tneg > 0, tneg, ta.min(1),
                 ra[:, L.index('V3')] < 0.3, ra[:, L.index('V3')], st[:, [1, 2, 5]].mean(1), st[:, [6, 7, 8, 9]].mean(1),
                 st[:, [0, 4, 10, 11]].mean(1), (st <= -0.05).sum(1)]


def merkmale_v2(net, S, R, norm, namen):
    with torch.no_grad():
        seg, rh = torch.from_numpy(S), torch.from_numpy(R)
        B = seg.shape[0]
        e = net.lead(seg.reshape(B * 12, 1, -1)).reshape(B, 12, 64) + net.lead_emb.weight[None]
        z = net.kopf(torch.cat([net.leads_mlp(e.reshape(B, -1)), net.rh(rh[:, None])], 1))
        logit = net.klasse(z); mm = net.mess(z); n = net.n_mess
        mu, lv = mm[:, :n].numpy(), mm[:, n:].clamp(-6, 4).numpy()
    werte = mu * norm[1] + norm[0]
    post = np.concatenate([torch.softmax(logit, 1).numpy(), mu, lv, kriterien_v2(werte, namen)], 1)
    return post.astype(np.float32), z.numpy().astype(np.float32)


def merkmale(net, S, R, mit_einbettung=True):
    with torch.no_grad():
        seg, rh = torch.from_numpy(S), torch.from_numpy(R)
        B = seg.shape[0]
        e = net.lead(seg.reshape(B * 12, 1, -1)).reshape(B, 12, 64) + net.lead_emb.weight[None]
        z = net.kopf(torch.cat([net.leads_mlp(e.reshape(B, -1)), net.rh(rh[:, None])], 1))
        logit = net.klasse(z); mm = net.mess(z)
        mu, lv = mm[:, :17].numpy(), mm[:, 17:].clamp(-6, 4).numpy()
    werte = mu * MESS_SKALA + MESS_MITTEL
    st = werte[:, 5:]
    hebung = st >= TH
    stemi = np.array([sum(h[L.index(a)] and h[L.index(b)] for a, b in PAARE) for h in hebung])
    abgeleitet = np.c_[stemi > 0, stemi, st.max(1), st.min(1), hebung.sum(1), (st <= -0.05).sum(1),
                       st[:, [1, 2, 5]].mean(1), st[:, [6, 7, 8, 9]].mean(1), st[:, [0, 4, 10, 11]].mean(1)]
    F = [torch.softmax(logit, 1).numpy(), mu, lv, abgeleitet]
    if mit_einbettung:
        F.append(z.numpy())
    return np.concatenate(F, 1).astype(np.float32)


def falten(MG, Y):
    rng = np.random.default_rng(123)
    gruppen = np.unique(MG); gk = {g: Y[MG == g][0] for g in gruppen}; f = {}
    for k in range(4):
        gs = [g for g in gruppen if gk[g] == k]; rng.shuffle(gs)
        for i, g in enumerate(gs): f[g] = i % 5
    return np.array([f[g] for g in MG])


MODELLE = {
    'logreg_posterior': lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=3000, class_weight='balanced')),
    'logreg_mit_einbettung': lambda: make_pipeline(StandardScaler(), PCA(40, random_state=0), LogisticRegression(C=0.3, max_iter=3000, class_weight='balanced')),
    'boosting_posterior': lambda: HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=250, class_weight='balanced', random_state=0),
    'wald_posterior': lambda: RandomForestClassifier(500, min_samples_leaf=2, class_weight='balanced', random_state=0, n_jobs=8),
}

if __name__ == '__main__':
    m = np.load(DATEN + '/mendeley_entwicklung.npz')
    import glob as _g
    VERSION = os.environ.get('VERSION', '')
    if VERSION:
        nn_ = np.load(DATEN + '/mess2_norm.npz'); norm = (nn_['mu'], np.maximum(nn_['sd'], 1e-3)); namen = list(nn_['namen'])
        pfade = sorted(_g.glob(DATEN + f'/npe_ptbxl{VERSION}_s*.pt'))
        teile = [merkmale_v2(netz_laden(p, 77), m['S'], m['R'], norm, namen) for p in pfade]
        post = np.mean([t[0] for t in teile], 0); emb = np.concatenate([t[1] for t in teile], 1)
        print('NPE-Netze:', len(pfade))
        Fv = np.concatenate([post, emb], 1); n_post = post.shape[1]
    else:
        net = netz_laden()
        Fv = merkmale(net, m['S'], m['R'])
        n_post = 4 + 17 + 17 + 9
    Y, MG = m['Y'], m['G']
    fz = falten(MG, Y)
    gruppen = np.unique(MG); gk = {g: Y[MG == g][0] for g in gruppen}
    erg = {}
    for name, bau in MODELLE.items():
        X = Fv if 'einbettung' in name else Fv[:, :n_post]
        P = np.zeros((len(Y), 4))
        for f in range(5):
            tr, te = fz != f, fz == f
            # Gewicht je Bild = 1 / Anzahl Bilder des EKGs → jedes EKG zählt gleich (gegen die 8-fach-Kopien)
            w = np.array([1.0 / (MG == g).sum() for g in MG[tr]])
            mod = bau()
            try:
                mod.fit(X[tr], Y[tr], **({'logisticregression__sample_weight': w} if 'logreg' in name else {'sample_weight': w}))
            except TypeError:
                mod.fit(X[tr], Y[tr])
            P[te] = mod.predict_proba(X[te])
        acc = (P.argmax(1) == Y).mean()
        acc_g = np.mean([P[MG == g].mean(0).argmax() == gk[g] for g in gruppen])
        cm = np.zeros((4, 4), int)
        for a, b in zip(Y, P.argmax(1)): cm[a, b] += 1
        erg[name] = {'je_bild': round(float(acc), 3), 'je_ekg': round(float(acc_g), 3), 'konfusion': cm.tolist()}
        print(f'{name:24s} je Bild {acc:.3f} | je EKG {acc_g:.3f}\n{cm}', flush=True)
    json.dump(erg, open(os.path.join(ORDNER, f'stufe3_cv{os.environ.get("VERSION", "")}.json'), 'w'), indent=1)
