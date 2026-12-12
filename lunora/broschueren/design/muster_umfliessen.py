"""Höhenlinien, die um Textblöcke herumfließen (ab Friseur v6.6, Seite 7).

Gründer, 12.12.2026: „Schneide die Linien … nicht ab, sondern gestalte sie so, dass sie an der Schrift
vorbeilaufen, nicht unterbrochen werden.“

Verfahren (Potentialströmung um Hindernisse):

1. Höhenfeld T aus den Titel-Linien: jede Linie bekommt eine Höhe (Breitensuche über benachbarte Linien),
   dazwischen harmonisch interpoliert. Die Linien sind genau die Höhenlinien von T.
2. Textblöcke (mit Rand, abgerundet) werden Plateaus: psi = T + phi, phi harmonisch außerhalb, auf jedem
   Block psi konstant, ohne Nettofluss (schwebender Leiter). Höhenlinien von psi laufen um die Blöcke herum,
   ohne Unterbrechung und ohne sich zu kreuzen.
"""
import json
import os
import sys
import time

import numpy as np
from scipy import ndimage, sparse
from scipy.sparse.linalg import spsolve
from skimage.measure import find_contours
from skimage.morphology import skeletonize

D = os.path.dirname(os.path.abspath(__file__))


def gitter(h, x0=-8.0, x1=305.0, y0=-8.0, y1=218.0):
    nx, ny = int(round((x1 - x0) / h)) + 1, int(round((y1 - y0) / h)) + 1
    return x0, y0, nx, ny


def laplace_loesen(fest, werte, maske_frei, nx, ny):
    """Löst Laplace auf freien Pixeln (Neumann am Rand), feste Pixel mit Werten."""
    idx = -np.ones((ny, nx), int)
    frei = np.argwhere(maske_frei)
    idx[maske_frei] = np.arange(len(frei))
    n = len(frei)
    rows, cols, vals = [], [], []
    rhs = np.zeros(n)
    diag = np.zeros(n)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        ys, xs = frei[:, 0] + dy, frei[:, 1] + dx
        innen = (ys >= 0) & (ys < ny) & (xs >= 0) & (xs < nx)
        i = np.nonzero(innen)[0]
        yy, xx = ys[i], xs[i]
        diag[i] += 1
        j = idx[yy, xx]
        f = j >= 0
        rows += list(i[f]); cols += list(j[f]); vals += [-1.0] * int(f.sum())
        g = ~f
        rhs[i[g]] += werte[yy[g], xx[g]]
    A = sparse.csr_matrix((vals + list(diag), (rows + list(range(n)), cols + list(range(n)))), shape=(n, n))
    x = spsolve(A.tocsc(), rhs)
    out = werte.copy()
    out[maske_frei] = x
    return out


def hoehenfeld(fenster, h):
    x0, y0, nx, ny = gitter(h)
    daten = json.load(open(f'{D}/muster_linien_v62.json'))
    fx, fy, fb = fenster
    s = 303.0 / fb
    lid = -np.ones((ny, nx), int)
    linien = []
    for nr, l in enumerate(daten['linien']):
        P = (np.array(l['p'], float) - [fx, fy]) * s - 3.0
        seg = np.hypot(*np.diff(P, axis=0).T)
        lang = np.concatenate([[0], np.cumsum(seg)])
        t = np.arange(0, lang[-1], h / 4)
        Q = np.column_stack([np.interp(t, lang, P[:, 0]), np.interp(t, lang, P[:, 1])])
        ix = np.rint((Q[:, 0] - x0) / h).astype(int)
        iy = np.rint((Q[:, 1] - y0) / h).astype(int)
        ok = (ix >= 0) & (ix < nx) & (iy >= 0) & (iy < ny)
        if ok.sum() < 3:
            continue
        lid[iy[ok], ix[ok]] = len(linien)
        linien.append(nr)
    L = len(linien)
    reg, nreg = ndimage.label(lid < 0)
    # Nachbarschaft Region ↔ Linie
    nachbar = [set() for _ in range(nreg + 1)]
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        r2 = np.zeros_like(reg)
        ys = slice(max(dy, 0), ny + min(dy, 0)); yq = slice(max(-dy, 0), ny + min(-dy, 0))
        xs = slice(max(dx, 0), nx + min(dx, 0)); xq = slice(max(-dx, 0), nx + min(-dx, 0))
        r2[ys, xs] = reg[yq, xq]
        l2 = lid
        m = (r2 > 0) & (l2 >= 0)
        for r, li in set(zip(r2[m].tolist(), l2[m].tolist())):
            nachbar[r].add(li)
    adj = [set() for _ in range(L)]
    for r in range(1, nreg + 1):
        ls = list(nachbar[r])
        for a in ls:
            adj[a].update(b for b in ls if b != a)
    # Breitensuche: Höhe je Linie
    hoehe = -np.ones(L, int)
    for start in range(L):
        if hoehe[start] >= 0:
            continue
        hoehe[start] = 0
        q = [start]
        while q:
            a = q.pop(0)
            for b in adj[a]:
                if hoehe[b] < 0:
                    hoehe[b] = hoehe[a] + 1
                    q.append(b)
    werte = np.zeros((ny, nx))
    fest = lid >= 0
    werte[fest] = hoehe[lid[fest]]
    # Regionen mit nur einer Höhe am Rand: Grat/Mulde auf dem Skelett ± 0,5
    for r in range(1, nreg + 1):
        hs = {int(hoehe[li]) for li in nachbar[r]}
        if len(hs) != 1:
            continue
        k = hs.pop()
        andere = [int(hoehe[b]) for li in nachbar[r] for b in adj[li] if hoehe[b] != k]
        vz = -0.5 if andere and np.mean(andere) > k else 0.5
        m = reg == r
        sk = skeletonize(ndimage.binary_erosion(m, iterations=2)) if m.sum() > 50 else np.zeros_like(m)
        if sk.sum() == 0:
            dt = ndimage.distance_transform_edt(m)
            sk = dt == dt.max()
        werte[sk] = k + vz
        fest |= sk
    T = laplace_loesen(fest, werte, ~fest, nx, ny)
    return T, (x0, y0, nx, ny, h), hoehe


def plateaus(T, geo, bloecke, rand, radius):
    x0, y0, nx, ny, h = geo
    X = x0 + np.arange(nx) * h
    Y = y0 + np.arange(ny) * h
    XX, YY = np.meshgrid(X, Y)
    marke = np.zeros((ny, nx), int)
    for i, grp in enumerate(bloecke, 1):
        for (a, b, c, d) in grp:
            a, b, c, d = a - rand, b - rand, c + rand, d + rand
            # abgerundetes Rechteck
            qx = np.maximum(np.maximum(a + radius - XX, XX - (c - radius)), 0)
            qy = np.maximum(np.maximum(b + radius - YY, YY - (d - radius)), 0)
            drin = (XX >= a) & (XX <= c) & (YY >= b) & (YY <= d) & (np.hypot(qx, qy) <= radius)
            marke[drin] = i
    nb = len(bloecke)
    frei = marke == 0
    frei[0, :] = frei[-1, :] = frei[:, 0] = frei[:, -1] = False   # Rand: phi = 0
    rand_m = np.zeros((ny, nx), bool)
    rand_m[0, :] = rand_m[-1, :] = rand_m[:, 0] = rand_m[:, -1] = True
    idx = -np.ones((ny, nx), int)
    fp = np.argwhere(frei)
    n = len(fp)
    idx[frei] = np.arange(n)
    N = n + nb
    rows, cols, vals = [], [], []
    rhs = np.zeros(N)
    diag = np.zeros(N)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        ys, xs = fp[:, 0] + dy, fp[:, 1] + dx
        i = np.arange(n)
        diag[:n] += 1
        j = idx[ys, xs]
        f = j >= 0
        rows += list(i[f]); cols += list(j[f]); vals += [-1.0] * int(f.sum())
        ob = marke[ys, xs]
        g = ob > 0                     # Nachbar im Block: phi = c - T
        rows += list(i[g]); cols += list(n + ob[g] - 1); vals += [-1.0] * int(g.sum())
        rhs[i[g]] += -T[ys[g], xs[g]]
        # Randpixel: phi = 0 → nichts
        # Gleichung des Blocks: Summe über Kanten (phi_b - c + T_a) = 0
        gi = i[g]
        rows += list(n + ob[g] - 1); cols += list(gi); vals += [1.0] * len(gi)
        np.add.at(diag, n + ob[g] - 1, -1.0)
        np.add.at(rhs, n + ob[g] - 1, -T[ys[g], xs[g]])
    A = sparse.csr_matrix((vals + list(diag), (rows + list(range(N)), cols + list(range(N)))), shape=(N, N))
    x = spsolve(A.tocsc(), rhs)
    phi = np.zeros((ny, nx))
    phi[frei] = x[:n]
    c = x[n:]
    psi = T + phi
    for i in range(nb):
        psi[marke == i + 1] = c[i]
    return psi, c, marke


def _glaetten(X, Y, fenster_mm=2.0, schritt=0.4, zu=False):
    """Gleichmäßig neu abtasten und mit gleitendem Mittel glätten (offene Linien: Enden bleiben;
    geschlossene Linien: ringsum geglättet und wieder geschlossen)."""
    seg = np.hypot(np.diff(X), np.diff(Y))
    lang = np.concatenate([[0], np.cumsum(seg)])
    if lang[-1] < 1:
        return X, Y
    t = np.arange(0, lang[-1], schritt)
    X, Y = np.interp(t, lang, X), np.interp(t, lang, Y)
    k = max(1, int(round(fenster_mm / schritt)))
    if len(X) > 2 * k + 2:
        ker = np.ones(2 * k + 1) / (2 * k + 1)
        if zu:
            Xp = np.concatenate([X[-k:], X, X[:k]])
            Yp = np.concatenate([Y[-k:], Y, Y[:k]])
        else:
            Xp = np.concatenate([np.full(k, X[0]), X, np.full(k, X[-1])])
            Yp = np.concatenate([np.full(k, Y[0]), Y, np.full(k, Y[-1])])
        X, Y = np.convolve(Xp, ker, 'valid'), np.convolve(Yp, ker, 'valid')
    if zu:
        X, Y = np.append(X, X[0]), np.append(Y, Y[0])
    return X, Y


def rahmen_laenge(P, bloecke, nah):
    """Wie viele mm eine Linie näher als 'nah' an einem Textblock entlangläuft (Rahmen-Wirkung)."""
    d = np.full(len(P), np.inf)
    for grp in bloecke:
        for x0, y0, x1, y1 in grp:
            dx = np.maximum(np.maximum(x0 - P[:, 0], P[:, 0] - x1), 0)
            dy = np.maximum(np.maximum(y0 - P[:, 1], P[:, 1] - y1), 0)
            d = np.minimum(d, np.hypot(dx, dy))
    seg = np.hypot(*np.diff(P, axis=0).T)
    return float(seg[(d[:-1] < nah) & (d[1:] < nah)].sum())


def linien_umfliessen(fenster, bloecke, rand=5.0, radius=9.0, stufe=0.5, glatt=2.5, h=0.6, min_laenge=40.0,
                      min_ring=80.0, nah=None, max_rahmen=None):
    """Linien (Punktlisten in mm im Endformat), die um die Blöcke (Listen von Rechtecken x0, y0, x1, y1)
    herumfließen. rand = Abstand zum Block, radius = Eckenradius, stufe = Höhenstufe zwischen zwei Linien,
    glatt = Glättung des Höhenfelds in mm. Offene Linien enden immer außerhalb des Beschnitts; kleine
    geschlossene Ringe (< min_ring mm Umfang) entfallen, weil sie wie Inseln wirken.
    nah, max_rahmen – Linien, die mehr als max_rahmen mm näher als nah mm am Text entlanglaufen, entfallen
    ganz (sie würden den Text einrahmen). Ganze Linien fallen weg, keine wird unterbrochen."""
    T, geo, _ = hoehenfeld(fenster, h)
    if glatt:
        T = ndimage.gaussian_filter(T, glatt / h, mode='nearest')
    psi, c, marke = plateaus(T, geo, bloecke, rand, radius)
    x0, y0, nx, ny, h = geo
    # Niveaus so verschieben, dass keines nahe an einem Plateau liegt (sonst klebt eine Linie am Block)
    best, versatz = -1, 0.0
    for v in np.linspace(0, stufe, 21, endpoint=False):
        d = np.min(np.abs(((c - v) / stufe + 0.5) % 1.0 - 0.5)) * stufe
        if d > best:
            best, versatz = d, v
    lv = np.arange(np.floor(psi.min()) + versatz, psi.max(), stufe)
    linien = []
    for L in lv:
        for C in find_contours(psi, L):
            X, Y = x0 + C[:, 1] * h, y0 + C[:, 0] * h
            zu = bool(np.allclose(C[0], C[-1]))
            laenge = np.hypot(np.diff(X), np.diff(Y)).sum()
            if laenge < (min_ring if zu else min_laenge):
                continue
            X, Y = _glaetten(X[:-1], Y[:-1], zu=True) if zu else _glaetten(X, Y)
            Q = np.column_stack([X, Y])
            if max_rahmen is not None and rahmen_laenge(Q, bloecke, nah) > max_rahmen:
                continue
            linien.append(Q)
    return linien, dict(plateaus=c, versatz=versatz, abstand_plateau=best)


# ---------- v6.7: ein schlankes Linienbündel, das in weitem Bogen am Text vorbeiläuft ----------
def _catmull_rom(punkte, n_je=200):
    """Glatte Kurve durch die Stützpunkte (zentripetales Catmull-Rom)."""
    P = np.asarray(punkte, float)
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        t0 = 0.0
        t1 = t0 + np.linalg.norm(p1 - p0) ** 0.5
        t2 = t1 + np.linalg.norm(p2 - p1) ** 0.5
        t3 = t2 + np.linalg.norm(p3 - p2) ** 0.5
        t = np.linspace(t1, t2, n_je, endpoint=False)[:, None]
        a1 = (t1 - t) / (t1 - t0) * p0 + (t - t0) / (t1 - t0) * p1
        a2 = (t2 - t) / (t2 - t1) * p1 + (t - t1) / (t2 - t1) * p2
        a3 = (t3 - t) / (t3 - t2) * p2 + (t - t2) / (t3 - t2) * p3
        b1 = (t2 - t) / (t2 - t0) * a1 + (t - t0) / (t2 - t0) * a2
        b2 = (t3 - t) / (t3 - t1) * a2 + (t - t1) / (t3 - t1) * a3
        out.append((t2 - t) / (t2 - t1) * b1 + (t - t1) / (t2 - t1) * b2)
    out.append(P[-2][None, :])
    return np.vstack(out)


def linien_buendel(stuetzpunkte, anzahl=5, abstand=3.0, schwankung=0.3, wellen=1.4, schritt=0.4, seed=7):
    """Ein Bündel nebeneinander laufender Höhenlinien entlang einer glatten Mittellinie durch die
    Stützpunkte (mm im Endformat, Anfang und Ende außerhalb des Beschnitts). Der Abstand zweier Nachbarn
    schwankt sanft um 'abstand' (± schwankung), damit das Bündel lebendig wirkt wie auf der Karte; er
    fällt nie unter abstand · (1 − schwankung). Keine Linie endet im Bild, keine kreuzt eine andere."""
    M = _catmull_rom(stuetzpunkte)
    seg = np.hypot(*np.diff(M, axis=0).T)
    lang = np.concatenate([[0], np.cumsum(seg)])
    t = np.arange(0, lang[-1], schritt)
    M = np.column_stack([np.interp(t, lang, M[:, 0]), np.interp(t, lang, M[:, 1])])
    T = np.gradient(M, axis=0)
    T /= np.hypot(T[:, 0], T[:, 1])[:, None]
    N = np.column_stack([-T[:, 1], T[:, 0]])
    rng = np.random.default_rng(seed)
    phasen = rng.uniform(0, 2 * np.pi, anzahl - 1)
    u = t / t[-1]
    luecken = [abstand * (1 + schwankung * np.sin(2 * np.pi * wellen * u + ph)) for ph in phasen]
    versatz = np.vstack([np.zeros_like(u)] + [np.sum(luecken[:k], axis=0) for k in range(1, anzahl)])
    versatz -= versatz.mean(axis=0)
    return [M + versatz[k][:, None] * N for k in range(anzahl)], M
