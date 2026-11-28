"""
NPE-Modell (amortisierte Posterior-Schätzung) für 12-Kanal-EKGs im Mendeley-Layout.
Eingabe:  segmente (12 × 250, je 2,5 s bei 100 Hz) + rhythmus (1000)
Ausgabe:  Posterior über die Klasse (kategorial, 4 Klassen)
          + Posterior über 17 Messwerte (Gauß: Mittelwert und Unsicherheit)
          → Verlust = negative Log-Likelihood = NPE-Ziel für diese Verteilungsfamilien.
Dazu: Datenaufbereitung PTB-XL → Mendeley-Format mit „Foto/Digitalisierungs“-Störungen.
"""
import numpy as np
import torch
from torch import nn
import torch.nn.functional as F

FS = 100
SKIP = 28                     # erste 0,28 s je Abschnitt (Beschriftung) sind flach
CLIP = 2.2                    # Digitalisierungsfenster ±2,2 mV
LEAD_SPALTE = [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3]   # I,II,III | aVR,aVL,aVF | V1–3 | V4–6
N_MESS = 17
MESS_MITTEL = np.array([72, 162, 94, 430, 25] + [0] * 12, np.float32)
MESS_SKALA = np.array([20, 30, 20, 40, 40] + [0.1] * 12, np.float32)


def _flach_und_zentriert(x):
    """wie die Digitalisierung: Beschriftungsbereich flach, ±2,2 mV abgeschnitten, Median abziehen."""
    x = torch.clamp(x, -CLIP, CLIP)
    x[..., :SKIP] = x[..., SKIP:SKIP + 1]
    return x - x.median(dim=-1, keepdim=True).values


def ptbxl_zu_mendeley(X, rng, stoerung=True):
    """X: (B,12,1000) Tensor in mV (bereits 0,67–25 Hz gefiltert) → segmente (B,12,250), rhythmus (B,1000)."""
    B = X.shape[0]
    X = X.clone()
    if stoerung:
        X = X * torch.empty(B, 1, 1).uniform_(0.85, 1.15) * torch.empty(B, 12, 1).uniform_(0.95, 1.05)
        # leichte Zeitverschiebung der Spalten (Layout-Ungenauigkeit)
    starts = []
    seg = torch.empty(B, 12, 250)
    for l in range(12):
        s = LEAD_SPALTE[l] * 250
        if stoerung:
            off = int(rng.integers(-4, 5)); s = min(max(0, s + off), 750)
        seg[:, l] = X[:, l, s:s + 250]
    # Rhythmusstreifen: meist II, manchmal III (wie im Mendeley-Datensatz)
    wahl = torch.from_numpy((rng.random(B) < 0.2).astype(np.int64)) + 1
    rh = X[torch.arange(B), wahl]
    if stoerung:
        seg = seg + torch.randn_like(seg) * torch.empty(B, 1, 1).uniform_(0.003, 0.02)
        rh = rh + torch.randn_like(rh) * torch.empty(B, 1).uniform_(0.003, 0.02)
        # gelegentlich leichte Glättung (Strichdicke / Digitalisierung)
        if rng.random() < 0.5:
            k = torch.ones(1, 1, 3) / 3
            seg = F.conv1d(seg.reshape(-1, 1, 250), k, padding=1).reshape(B, 12, 250)
            rh = F.conv1d(rh.reshape(-1, 1, 1000), k, padding=1).reshape(B, 1000)
    return _flach_und_zentriert(seg), _flach_und_zentriert(rh)


class Block(nn.Module):
    def __init__(self, ein, aus, k, pool):
        super().__init__()
        self.c = nn.Conv1d(ein, aus, k, padding=k // 2)
        self.n = nn.BatchNorm1d(aus)
        self.p = nn.MaxPool1d(pool) if pool > 1 else nn.Identity()

    def forward(self, x):
        return self.p(F.gelu(self.n(self.c(x))))


class EKGNPE(nn.Module):
    def __init__(self, n_klassen=4, n_mess=N_MESS):
        super().__init__()
        self.n_mess = n_mess
        # gemeinsames Netz je Ableitung (Morphologie: Q, ST, T) + Ableitungs-Kennung
        self.lead = nn.Sequential(Block(1, 32, 7, 2), Block(32, 48, 7, 2), Block(48, 64, 5, 2), Block(64, 64, 5, 1),
                                  nn.AdaptiveAvgPool1d(8), nn.Flatten(), nn.Linear(64 * 8, 64), nn.GELU())
        self.lead_emb = nn.Embedding(12, 64)
        self.leads_mlp = nn.Sequential(nn.Linear(12 * 64, 256), nn.GELU(), nn.Dropout(0.2))
        # Rhythmus (10 s)
        self.rh = nn.Sequential(Block(1, 32, 9, 2), Block(32, 48, 7, 2), Block(48, 64, 7, 2), Block(64, 64, 5, 2),
                                Block(64, 64, 5, 1), nn.AdaptiveAvgPool1d(16), nn.Flatten(), nn.Linear(64 * 16, 128), nn.GELU())
        self.kopf = nn.Sequential(nn.Linear(256 + 128, 256), nn.GELU(), nn.Dropout(0.2))
        self.klasse = nn.Linear(256, n_klassen)
        self.mess = nn.Linear(256, 2 * n_mess)

    def forward(self, seg, rh):
        B = seg.shape[0]
        e = self.lead(seg.reshape(B * 12, 1, -1)).reshape(B, 12, 64) + self.lead_emb.weight[None]
        z = self.kopf(torch.cat([self.leads_mlp(e.reshape(B, -1)), self.rh(rh[:, None])], 1))
        m = self.mess(z)
        return self.klasse(z), m[:, :self.n_mess], m[:, self.n_mess:].clamp(-6, 4)


def verlust(out, y, mess, gewichte, mess_gewicht=0.3, norm=None):
    logit, mu, logvar = out
    l_k = F.cross_entropy(logit, y, weight=gewichte)
    if mess is None:
        return l_k
    mittel, skala = (MESS_MITTEL, MESS_SKALA) if norm is None else norm
    ziel = (mess - torch.as_tensor(mittel)) / torch.as_tensor(skala)
    da = ~torch.isnan(ziel)
    nll = 0.5 * (logvar + (torch.nan_to_num(ziel) - mu) ** 2 / logvar.exp())
    l_m = (nll * da).sum() / da.sum().clamp(min=1)
    return l_k + mess_gewicht * l_m
