"""Höhenlinien-Muster für den Titel der Lunora-Broschüre (ab v6.0).

Nach der Vorlage des Gründers (goldene Höhenlinien auf Schwarz), aber neu gerechnet: nur die Linien,
ohne Relief und ohne Schattierung, um 90 Grad gedreht, also in die Länge gezogen (quer über die Seite).
Die Linien beginnen links im Akzentton Pflaume und verblassen gleichmäßig nach rechts, bis sie die
Farbe des Hintergrunds haben.

Für den Druck gibt es dieselben Linien als Lackform (100 % Schwarz auf Weiß): Daraus macht die
Druckerei den glänzenden Teil-UV-Lack auf mattem Papier.

topo_svg(breite, hoehe, beschnitt, art='farbe'|'lack') → SVG-String in mm (inklusive Beschnitt).
Braucht numpy und contourpy (pip install contourpy).
"""
import math

import contourpy
import numpy as np

PFLAUME = '#4C2C33'


def _feld(W, H, seed):
    """Glatte Höhenkarte. Merkmale sind waagrecht gestreckt, damit die Linien lang quer laufen."""
    rng = np.random.default_rng(seed)
    d = 0.5                                                   # Rastergröße in mm
    x = np.arange(-6, W + 6 + d, d)
    y = np.arange(-6, H + 6 + d, d)
    X, Y = np.meshgrid(x, y)
    # Grundneigung nach unten → Linien laufen quer; leichte Wellen in der Länge
    f = 1.15 * Y / H
    f += 0.10 * np.sin(2 * math.pi * X / (W * 1.35) + rng.uniform(0, 6.3))
    f += 0.05 * np.sin(2 * math.pi * X / (W * 0.55) + rng.uniform(0, 6.3)) * (Y / H)
    # Hügel und Mulden: daraus entstehen Inseln und Linienbündel
    for _ in range(9):
        cx, cy = rng.uniform(-0.05, 1.05) * W, rng.uniform(0.0, 1.0) * H
        sx = rng.uniform(0.16, 0.34) * W                     # breit in der Länge
        sy = sx * rng.uniform(0.28, 0.45)                    # schmal in der Höhe
        a = rng.choice([-1, 1]) * rng.uniform(0.18, 0.42)
        th = rng.uniform(-0.25, 0.25)                        # leicht schräg
        u = (X - cx) * math.cos(th) + (Y - cy) * math.sin(th)
        v = -(X - cx) * math.sin(th) + (Y - cy) * math.cos(th)
        f += a * np.exp(-(u / sx) ** 2 - (v / sy) ** 2)
    return x, y, f, rng


def _sattelhoehen(x, y, f, gx, gy, W, H):
    """Höhen der Sattelpunkte im sichtbaren Bereich (lokales Minimum der Steigung, Hesse indefinit)."""
    G = np.hypot(gx, gy)
    gxy, gxx = np.gradient(gx, y, x)
    gyy, _ = np.gradient(gy, y, x)
    det = gxx * gyy - gxy * gxy
    hs = []
    for i in range(1, G.shape[0] - 1):
        if not (-4 <= y[i] <= H + 4):
            continue
        zeile = G[i]
        for j in range(1, G.shape[1] - 1):
            if not (-4 <= x[j] <= W + 4) or det[i, j] >= 0:
                continue
            v = zeile[j]
            if v <= G[i - 1:i + 2, j - 1:j + 2].min() and v < 0.2 * G.mean():
                hs.append(float(f[i, j]))
    return hs


def _rdp(p, tol):
    """Ramer-Douglas-Peucker, iterativ."""
    if len(p) < 3:
        return p
    keep = np.zeros(len(p), bool)
    keep[0] = keep[-1] = True
    stack = [(0, len(p) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        a, b = p[i], p[j]
        ab = b - a
        n = math.hypot(*ab)
        seg = p[i + 1:j] - a
        dist = np.abs(ab[0] * seg[:, 1] - ab[1] * seg[:, 0]) / n if n > 1e-9 else np.hypot(seg[:, 0], seg[:, 1])
        k = int(np.argmax(dist))
        if dist[k] > tol:
            m = i + 1 + k
            keep[m] = True
            stack += [(i, m), (m, j)]
    return p[keep]


def linien(W, H, seed=7, anzahl=52, buendel=4, abstand=1.1):
    """Liste von Polylinien (np.array, mm) über die Fläche W × H.

    Die Höhen der Linien sind nicht gleichmäßig verteilt: In einigen Bändern liegen sie dichter
    (Bündel wie in der Vorlage), dazwischen bleibt Ruhe. Zwei Nachbarlinien liegen nie enger als
    `abstand` mm (Mitte zu Mitte), damit sie im Bündel nicht zusammenlaufen und der Lack sauber sitzt."""
    x, y, f, rng = _feld(W, H, seed)
    lo, hi = np.percentile(f, 0.5), np.percentile(f, 99.5)
    n = 4001
    c = np.linspace(lo, hi, n)
    dichte = np.full_like(c, 0.35)
    for m in rng.uniform(0.1, 0.9, buendel):
        dichte += np.exp(-((c - (lo + m * (hi - lo))) / ((hi - lo) * rng.uniform(0.035, 0.06))) ** 2)
    # größte Steigung je Höhe (nur im sichtbaren Bereich) → kleinster erlaubter Höhenabstand
    gy, gx = np.gradient(f, y, x)
    G = np.hypot(gx, gy)
    X, Y = np.meshgrid(x, y)
    sichtbar = (X >= 0) & (X <= W) & (Y >= 0) & (Y <= H)
    idx = np.clip(((f - lo) / (hi - lo) * (n - 1)).round().astype(int), 0, n - 1)
    gmax = np.zeros(n)
    np.maximum.at(gmax, idx[sichtbar], G[sichtbar])
    k = 25                                                    # Nachbarhöhen mitnehmen
    gmax = np.array([gmax[max(0, i - k):i + k + 1].max() for i in range(n)])
    soll = (hi - lo) / (anzahl * dichte / dichte.mean())      # gewünschter Abstand nach Dichte
    schritt = np.maximum(soll, abstand * gmax)
    # Sattelpunkte der Karte: Eine Linie genau auf Sattelhöhe bildet eine Acht oder eine Spitze.
    # Darum die Lage aller Linien so verschieben, dass die Sattelhöhen möglichst mittig zwischen
    # zwei Linien liegen.
    sattel = _sattelhoehen(x, y, f, gx, gy, W, H)

    def setzen(start):
        st, cur = [], lo + start * schritt[0]
        while cur < hi:
            st.append(cur)
            cur += float(np.interp(cur, c, schritt))
        return np.array(st)

    def guete(st):
        if not len(sattel):
            return 1.0
        werte = []
        for sv in sattel:
            i = np.searchsorted(st, sv)
            if 0 < i < len(st):
                werte.append(min(sv - st[i - 1], st[i] - sv) / (st[i] - st[i - 1]))
        return min(werte) if werte else 1.0

    stufen = max((setzen(s0) for s0 in np.linspace(0.05, 0.95, 61)), key=guete)
    gen = contourpy.contour_generator(x, y, f)
    out = []
    for lv in stufen:
        for seg in gen.lines(lv):
            if len(seg) < 8:
                continue
            laenge = np.sum(np.hypot(*np.diff(seg, axis=0).T))
            if laenge < 14:                                   # winzige Ringe weglassen
                continue
            out.append(_rdp(np.asarray(seg), 0.015))
    return out


def _d(p, dx, dy):
    s = f'M{p[0, 0] + dx:.2f} {p[0, 1] + dy:.2f}'
    return s + ''.join(f'L{a + dx:.2f} {b + dy:.2f}' for a, b in p[1:])


def topo_svg(breite=297, hoehe=210, beschnitt=3, art='farbe', hg='#F1EDE6', strich=0.35, seed=7,
             anzahl=52, nur_endformat=False):
    """SVG über die ganze Seite. Gerechnet wird immer mit Beschnitt, damit Bildschirm-PDF, Druck-PDF
    und Lackform exakt dieselben Linien haben. nur_endformat=True zeigt nur 297 × 210 mm (Bildschirm).
    art='farbe': Verlauf Pflaume → Hintergrund. art='lack': schwarze Linien auf Weiß, deckungsgleich."""
    B = beschnitt
    W, H = breite + 2 * B, hoehe + 2 * B
    pfade = linien(W, H, seed, anzahl)
    d = ' '.join(_d(p, 0, 0) for p in pfade)
    if art == 'lack':
        defs, stroke, grund = '', '#000000', f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>'
    else:
        # gleichmäßiger Verlauf vom linken bis zum rechten Rand des Endformats
        defs = (f'<defs><linearGradient id="topo-verlauf" gradientUnits="userSpaceOnUse" x1="{B}" y1="0" '
                f'x2="{B + breite}" y2="0"><stop offset="0" stop-color="{PFLAUME}"/>'
                f'<stop offset="1" stop-color="{hg}"/></linearGradient></defs>')
        stroke, grund = 'url(#topo-verlauf)', f'<rect x="0" y="0" width="{W}" height="{H}" fill="{hg}"/>'
    if nur_endformat:
        vb, w, h = f'{B} {B} {breite} {hoehe}', breite, hoehe
    else:
        vb, w, h = f'0 0 {W} {H}', W, H
    return (f'<svg class="topo" xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" '
            f'width="{w}mm" height="{h}mm">{defs}{grund}'
            f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{strich}" '
            f'stroke-linecap="round" stroke-linejoin="round"/></svg>')


if __name__ == '__main__':
    import sys
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    print(len(linien(303, 216, seed)), 'Linien')
