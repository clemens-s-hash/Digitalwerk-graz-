"""Höhenlinien für den Titel der Lunora-Broschüre ab v6.1: die Linien der Vorlage des Gründers, 1:1.

Herkunft der Linien (muster_linien_v61.json):
  Vorlage = Bild des Gründers (goldene Höhenlinien auf Schwarz, 1206 × 1844 px), um 90 Grad im
  Uhrzeigersinn gedreht und auf 303 : 216 zugeschnitten (links 214 px weg, dort saßen Logo und eine
  Linienkreuzung). Die Goldlinien wurden als Mittellinien nachgezeichnet (Goldanteil R−B, Grat-Filter,
  Skelett), Lücken im Schatten entlang der schwachen Goldspur geschlossen, leicht geglättet und in mm
  umgerechnet. Nur die Linien, kein Relief, keine Schatten. Engster Abstand zweier Linien: 1,7 mm.
  Koordinaten in mm auf der Fläche mit Beschnitt (303 × 216, Endformat beginnt bei 3/3).

Gestaltung (Gründer, 12.12.2026):
  - Linien links im Akzentton Pflaume #4C2C33, nach rechts heller; ab der Seitenmitte (148,5 mm) nur
    noch Weiß.
  - Pflaume muss als Pflaume erkennbar sein, nicht als Schwarz oder Grau: einzelne Linien werden
    stellenweise minimal dicker (0,35 → höchstens 0,6 mm) und dann wieder dünn, fast nur im linken
    Bereich.
  - Druck: alle Linien glänzend (partieller UV-Lack), Fläche matt. Die Lackform enthält dieselben
    Flächen in 100 % Schwarz auf Weiß.

Ab v6.2 (stil='v62', Daten muster_linien_v62.json, Feedback vom 12.12.2026):
  - Keine Linie hört mitten im Bild auf. Die vier Linien, die in der Vorlage im Schatten
    verschwinden, laufen zwischen ihren Nachbarn weiter bis zum Rand (Mittellinie der Gasse, wo
    sie sich öffnet parallel zur Nachbarlinie), stark geglättet.
  - Jede Linie hat ihren eigenen Verlauf: im linken Sechstel (bis 49,5 mm) alle reines Pflaume,
    dann verblasst jede Linie bis zu ihrem eigenen Endpunkt zwischen 125 und 222,75 mm. Ab dem
    rechten Viertel (222,75 mm) haben alle Linien genau die Farbe des Hintergrunds, sichtbar nur
    durch den Glanzlack. Nicht heller als der Hintergrund.

topo_svg(beschnitt, art='farbe'|'lack', hg, stil='v61'|'v62') → SVG-String in mm.
"""
import json
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
DATEN = os.path.join(HIER, 'muster_linien_v61.json')
DATEN_V62 = os.path.join(HIER, 'muster_linien_v62.json')
PFLAUME = '#4C2C33'
WEISS = '#FFFFFF'
GRUND = 0.35          # Grundstärke in mm
MAX = 0.60            # stärkste Stelle in mm
MITTE = 148.5         # ab hier (Endformat) nur noch Weiß


# ---------- Farbe: Pflaume → Weiß in OKLab ----------
def _lin(c):
    c = c / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _srgb(c):
    c = np.clip(c, 0, 1)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055) * 255


def _oklab(hexf):
    r, g, b = _lin(np.array([int(hexf[i:i + 2], 16) for i in (1, 3, 5)], float))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = np.cbrt([l, m, s])
    return np.array([0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
                     1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
                     0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s])


def _hex(lab):
    L, a, b = lab
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    rgb = _srgb(np.array([4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
                          -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
                          -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s]))
    return '#%02X%02X%02X' % tuple(int(round(v)) for v in rgb)


def anteil_weiss(x_end):
    """0 = reines Pflaume, 1 = Weiß. x_end in mm ab linker Endformatkante.
    Die ersten 12 mm bleiben reines Pflaume, bis 138 mm langsam heller (Exponent 1,6 → links bleibt
    mehr Pflaume). Die letzten 10,5 mm bis zur Mitte gehen zügig auf Weiß: So ist der Streifen kurz,
    in dem die Linie so hell ist wie der Hintergrund. Ab der Seitenmitte Weiß."""
    knick, bei = 138.0, 0.79
    if x_end <= 12:
        return 0.0
    if x_end <= knick:
        return bei * ((x_end - 12) / (knick - 12)) ** 1.6
    return min(bei + (1 - bei) * (x_end - knick) / (MITTE - knick), 1.0)


def farbe(x_end):
    """Helligkeit gleitet linear zu Weiß, die Buntheit bleibt etwas länger erhalten (Exponent 0,7):
    so wirken die hellen Töne noch nach Pflaume und nicht grau."""
    p, w = _oklab(PFLAUME), _oklab(WEISS)
    t = anteil_weiss(x_end)
    L = p[0] + (w[0] - p[0]) * t
    k = (1 - t) ** 0.7
    return _hex(np.array([L, p[1] * k, p[2] * k]))


# ---------- Linienstärke ----------
def _gewicht_links(x_end):
    """1 im linken Drittel, fällt bis 135 mm auf 0: dort keine Verdickungen mehr."""
    if x_end <= 55:
        return 1.0
    if x_end >= 135:
        return 0.0
    return 0.5 + 0.5 * math.cos(math.pi * (x_end - 55) / 80)


def staerke(P, frei, nr, B=3.0, seed=61):
    """Breite je Punkt: Grundstärke + vereinzelte sanfte Schwellungen, fast nur links."""
    rng = np.random.default_rng(seed * 1000 + nr)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    w = np.full(len(P), GRUND)
    c = rng.uniform(0, 18)
    while c < s[-1]:
        k = int(np.searchsorted(s, c))
        g = _gewicht_links(P[min(k, len(P) - 1), 0] - B)
        if g > 0 and rng.random() < 0.58 * g:
            a = rng.uniform(0.14, 0.24) * (0.55 + 0.45 * g)
            sig = rng.uniform(7.0, 13.0)           # lang und sanft an- und abschwellend
            w += a * np.exp(-0.5 * ((s - c) / sig) ** 2)
        c += rng.uniform(26, 42)
    w = np.minimum(w, MAX)
    # freie Enden im Bild laufen weich aus
    for ende, ist_frei in enumerate(frei):
        if not ist_frei:
            continue
        dist = s if ende == 0 else s[-1] - s
        u = np.clip(dist / 6.0, 0, 1)
        w *= 0.35 + 0.65 * u * u * (3 - 2 * u)
    return w


# ---------- Umriss ----------
def _umriss(P, w, ring):
    if ring:
        T = np.roll(P, -1, 0) - np.roll(P, 1, 0)
    else:
        T = np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12
    N = np.stack([-T[:, 1], T[:, 0]], 1)
    links, rechts = P + N * (w[:, None] / 2), P - N * (w[:, None] / 2)
    if ring:
        return [links, rechts[::-1]]
    def kappe(m, t, r, n=7):
        a0 = math.atan2(t[0], -t[1])   # von der linken Normalen über die Spitze zur rechten
        return [m + r * np.array([math.cos(a0 - math.pi * k / n), math.sin(a0 - math.pi * k / n)]) for k in range(1, n)]
    ende = kappe(P[-1], T[-1], w[-1] / 2)
    anfang = kappe(P[0], -T[0], w[0] / 2)
    return [np.vstack([links, np.array(ende).reshape(-1, 2), rechts[::-1], np.array(anfang).reshape(-1, 2)])]


def _d(polys, dx, dy):
    out = []
    for Q in polys:
        pts = ' '.join(f'{x + dx:.3f} {y + dy:.3f}' for x, y in Q)
        out.append(f'M{pts}Z')
    return ''.join(out)


# ---------- v6.2: eigener Verlauf je Linie, Ziel ist die Hintergrundfarbe ----------
SECHSTEL = 297 / 6          # 49,5 mm: bis hier alle Linien reines Pflaume
VIERTEL = 297 * 3 / 4       # 222,75 mm: ab hier alle Linien in der Hintergrundfarbe
FRUEHESTES_ENDE = 125.0     # die früheste Linie ist hier schon in der Hintergrundfarbe


def farbe_zu_hg(a, hg):
    """a = 0 Pflaume, a = 1 Hintergrund. Helligkeit gleichmäßig, Buntheit bleibt länger."""
    p, h = _oklab(PFLAUME), _oklab(hg)
    if a >= 1:
        return hg.upper()
    L = p[0] + (h[0] - p[0]) * a
    k = (1 - a) ** 0.7
    return _hex(np.array([L, h[1] + (p[1] - h[1]) * k, h[2] + (p[2] - h[2]) * k]))


def verlauf_enden(linien, B=3.0, rein_bis=SECHSTEL, ende_min=FRUEHESTES_ENDE, ende_max=VIERTEL):
    """Eigener Endpunkt je Linie. Nachbarlinien bekommen deutlich verschiedene Enden: Linien nach
    ihrer Lage im Verlaufsbereich sortieren, dann Werte aus der Goldener-Schnitt-Folge."""
    lage = []
    for nr, l in enumerate(linien):
        P = np.array(l['p'])
        x = P[:, 0] - B
        m = (x > rein_bis) & (x < ende_max)
        lage.append((float(np.mean(P[m, 1] - 0.35 * x[m])) if m.any() else 1e9, nr))
    enden = {}
    for rang, (_, nr) in enumerate(sorted(lage)):
        r = (0.381966 * rang + 0.27) % 1.0
        enden[nr] = ende_min + (ende_max - ende_min) * r
    return enden


def _verlauf_linie(nr, ende, hg, x0, n=17, rein_bis=SECHSTEL, praefix='v'):
    stops = []
    for k in range(n):
        u = k / (n - 1)
        a = 0.6 * u + 0.4 * u * u * (3 - 2 * u)          # sanfter Anfang und sanftes Ende
        stops.append(f'<stop offset="{u:.4f}" stop-color="{farbe_zu_hg(a, hg)}"/>')
    return (f'<linearGradient id="{praefix}{nr}" gradientUnits="userSpaceOnUse" x1="{x0 + rein_bis:.2f}" y1="0" '
            f'x2="{x0 + ende:.2f}" y2="0">{"".join(stops)}</linearGradient>')


def topo_svg(breite=297, hoehe=210, beschnitt=3, art='farbe', hg='#F1EDE6', nur_endformat=False, stil='v61',
             spiegel=False, rein_bis=SECHSTEL, ende_min=FRUEHESTES_ENDE, ende_max=VIERTEL, aussparen=(),
             praefix='v'):
    """Ab v6.3 zusätzlich (Standardwerte = Titel v6.2, unverändert):
    spiegel  – Linien an der Senkrechten gespiegelt (Rückseite: das Pflaume liegt dann am Rücken,
               die Linien laufen über den Falz in die Vorderseite weiter).
    rein_bis, ende_min, ende_max – Verlauf in mm, gemessen von der Kante, an der das Pflaume liegt.
    aussparen – Rechtecke (x, y, b, h in mm im Endformat) ohne Lack, z. B. das Kontaktfeld zum
               Beschreiben. Nur für art='lack'.
    praefix  – Präfix der Verlaufs-IDs, damit mehrere Muster in einem Dokument eindeutig bleiben."""
    with open(DATEN_V62 if stil == 'v62' else DATEN, encoding='utf-8') as f:
        daten = json.load(f)
    B = 3.0                                   # die Daten haben immer 3 mm Beschnitt
    dx = dy = beschnitt - B                   # bei beschnitt = 3 keine Verschiebung
    W, H = breite + 2 * beschnitt, hoehe + 2 * beschnitt
    pfade = []
    for nr, l in enumerate(daten['linien']):
        P = np.array(l['p'])
        w = staerke(P, l['frei'], nr, B)
        pfade.append(_d(_umriss(P, w, l['ring']), dx, dy))
    vb = f'{beschnitt} {beschnitt} {breite} {hoehe}' if nur_endformat else f'0 0 {W} {H}'
    gw, gh = (breite, hoehe) if nur_endformat else (W, H)
    g_auf = f'<g transform="matrix(-1 0 0 1 {W} 0)">' if spiegel else ''
    g_zu = '</g>' if spiegel else ''
    if art == 'lack':
        weg = ''.join(f'<rect x="{x + beschnitt:.2f}" y="{y + beschnitt:.2f}" width="{b:.2f}" height="{h:.2f}" fill="#FFFFFF"/>'
                      for x, y, b, h in aussparen)
        return (f'<svg class="topo" xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{gw}mm" height="{gh}mm">'
                f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>'
                f'{g_auf}<path fill="#000000" fill-rule="nonzero" d="{"".join(pfade)}"/>{g_zu}{weg}</svg>')
    if stil == 'v62':
        enden = verlauf_enden(daten['linien'], B, rein_bis, ende_min, ende_max)
        x0 = beschnitt
        defs = ''.join(_verlauf_linie(nr, enden[nr], hg, x0, rein_bis=rein_bis, praefix=praefix)
                       for nr in range(len(pfade)))
        wege = ''.join(f'<path fill="url(#{praefix}{nr})" d="{d}"/>' for nr, d in enumerate(pfade))
        return (f'<svg class="topo" xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{gw}mm" height="{gh}mm">'
                f'<defs>{defs}</defs><rect x="0" y="0" width="{W}" height="{H}" fill="{hg}"/>{g_auf}{wege}{g_zu}</svg>')
    stops = []
    for k in range(49):
        x_end = MITTE * k / 48
        stops.append(f'<stop offset="{k / 48:.4f}" stop-color="{farbe(x_end)}"/>')
    x0 = beschnitt                            # Endformatkante links
    grad = (f'<linearGradient id="pflaume" gradientUnits="userSpaceOnUse" x1="{x0}" y1="0" '
            f'x2="{x0 + MITTE}" y2="0">{"".join(stops)}</linearGradient>')
    return (f'<svg class="topo" xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{gw}mm" height="{gh}mm">'
            f'<defs>{grad}</defs><rect x="0" y="0" width="{W}" height="{H}" fill="{hg}"/>'
            f'<path fill="url(#pflaume)" fill-rule="nonzero" d="{"".join(pfade)}"/></svg>')


# ---------- v6.3: Ausschnitt für Karte und Aufsteller ----------
def _hex_rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def _mix_srgb(c1, c2, t):
    """Wie ein SVG-Verlauf mischt (sRGB, linear zwischen zwei Stopps)."""
    return '#%02X%02X%02X' % tuple(int(round(v)) for v in _hex_rgb(c1) + (_hex_rgb(c2) - _hex_rgb(c1)) * t)


def _mix_oklab(c1, c2, a):
    if a <= 0:
        return c1.upper()
    if a >= 1:
        return c2.upper()
    return _hex(_oklab(c1) + (_oklab(c2) - _oklab(c1)) * a)


def topo_fenster(fenster, breite, hoehe, bg_links, bg_rechts, linie, voll_ab, ende_min, ende_max,
                 strich=0.2, praefix='f'):
    """Ausschnitt der Titel-Linien (fenster = x, y, b, h in mm der Datenfläche 303 × 216) auf
    breite × hoehe mm verkleinert, für Mitgliedskarte und Aufsteller.
    Grund: waagrechter Verlauf bg_links → bg_rechts (alles deckend, keine Transparenz).
    Linien ab voll_ab (mm ab linker Kante) ganz in der Farbe 'linie'; nach links verblasst jede Linie
    bis zu ihrem eigenen Punkt zwischen ende_min und ende_max genau in den Grund – wie auf dem Titel,
    nur gespiegelt, damit links Platz für die Schrift bleibt."""
    with open(DATEN_V62, encoding='utf-8') as f:
        daten = json.load(f)
    fx, fy, fb, fh = fenster
    s = breite / fb
    linien = []
    for l in daten['linien']:
        P = (np.array(l['p']) - [fx, fy]) * s
        innen = (P[:, 0] > -2) & (P[:, 0] < breite + 2) & (P[:, 1] > -2) & (P[:, 1] < hoehe + 2)
        if innen.sum() > 3:
            linien.append((float(np.mean(P[innen, 1])), P))
    linien.sort(key=lambda e: e[0])
    defs, wege = [], []
    for rang, (_, P) in enumerate(linien):
        ende = ende_min + (ende_max - ende_min) * ((0.381966 * rang + 0.27) % 1.0)
        xs = sorted(set([0.0, breite, ende, voll_ab] + list(np.linspace(ende, voll_ab, 15))))
        stops = []
        for x in xs:
            grund = _mix_srgb(bg_links, bg_rechts, x / breite)
            u = np.clip((x - ende) / (voll_ab - ende), 0, 1)
            a = 0.6 * u + 0.4 * u * u * (3 - 2 * u)
            stops.append(f'<stop offset="{x / breite:.4f}" stop-color="{_mix_oklab(grund, linie, a)}"/>')
        defs.append(f'<linearGradient id="{praefix}{rang}" gradientUnits="userSpaceOnUse" x1="0" y1="0" '
                    f'x2="{breite}" y2="0">{"".join(stops)}</linearGradient>')
        pts = ' '.join(f'{x:.3f} {y:.3f}' for x, y in P[::2])
        wege.append(f'<path fill="none" stroke="url(#{praefix}{rang})" stroke-width="{strich}" '
                    f'stroke-linecap="round" stroke-linejoin="round" d="M{pts}"/>')
    bg = (f'<linearGradient id="{praefix}g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{breite}" y2="0">'
          f'<stop offset="0" stop-color="{bg_links}"/><stop offset="1" stop-color="{bg_rechts}"/></linearGradient>')
    return (f'<svg class="kmuster" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {breite} {hoehe}" '
            f'width="{breite}mm" height="{hoehe}mm" aria-hidden="true"><defs>{bg}{"".join(defs)}</defs>'
            f'<rect x="0" y="0" width="{breite}" height="{hoehe}" fill="url(#{praefix}g)"/>{"".join(wege)}</svg>')


# ---------- v6.5: ganze Seite im Look der Mitgliedskarte, Linien weichen dem Text aus ----------
def _glatt(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


def _abstand_rechtecke(P, frei):
    """Kleinster Abstand jedes Punkts zu den Rechtecken (x0, y0, x1, y1), innen 0."""
    d = np.full(len(P), np.inf)
    for x0, y0, x1, y1 in frei:
        dx = np.maximum(np.maximum(x0 - P[:, 0], P[:, 0] - x1), 0)
        dy = np.maximum(np.maximum(y0 - P[:, 1], P[:, 1] - y1), 0)
        d = np.minimum(d, np.hypot(dx, dy))
    return d


def topo_seite(fenster, frei, bg_links, bg_rechts, linie, voll_ab, ende_min, ende_max, beschnitt=3,
               abstand=(3.0, 12.0), neigung=0.0, strich=0.3, schritt=0.5, stufen=40, praefix='p'):
    """Ganze Seite (297 × 210 mm) wie der Grund der Mitgliedskarte: waagrechter Verlauf
    bg_links → bg_rechts, darauf ein Ausschnitt der Titel-Linien Ton in Ton (Farbe 'linie').

    fenster  – Ausschnitt x, y, b der Datenfläche 303 × 216; er wird auf die Seite samt 3 mm Beschnitt
               vergrößert (Bildschirm und Druck liegen so deckungsgleich).
    voll_ab, ende_min, ende_max – wie bei topo_fenster: ab voll_ab (mm ab linker Kante) volle
               Linienfarbe, nach links verblasst jede Linie bis zu ihrem eigenen Punkt in den Grund.
    frei     – Rechtecke (x0, y0, x1, y1 in mm im Endformat) mit Text. Dort und bis abstand[0] mm
               darum haben die Linien genau die Farbe des Grunds; bis abstand[1] mm werden sie weich
               wieder sichtbar. Die Linien stören die Schrift dadurch nicht.
    neigung  – Grad; > 0 kippt den Verlauf, sodass die Linien unten weiter links sichtbar sind
               (mehr Linien zur rechten unteren Ecke hin, oben weniger).
    Alles deckend: jede Linie besteht aus kurzen Stücken in Volltonfarben (keine Transparenz,
    keine Softmaske, keine Maske)."""
    with open(DATEN_V62, encoding='utf-8') as f:
        daten = json.load(f)
    fx, fy, fb = fenster
    s = 303.0 / fb
    W, H = 297.0, 210.0

    def grund(x):
        return _mix_srgb(bg_links, bg_rechts, float(np.clip((x + 3) / 303.0, 0, 1)))

    linien = []
    for l in daten['linien']:
        P = (np.array(l['p'], float) - [fx, fy]) * s - 3.0
        seg = np.hypot(*np.diff(P, axis=0).T)
        lang = np.concatenate([[0], np.cumsum(seg)])
        t = np.arange(0, lang[-1], schritt)
        P = np.column_stack([np.interp(t, lang, P[:, 0]), np.interp(t, lang, P[:, 1])])
        innen = (P[:, 0] > -5) & (P[:, 0] < W + 5) & (P[:, 1] > -5) & (P[:, 1] < H + 5)
        if innen.sum() > 3:
            linien.append((float(np.mean(P[innen, 1])), P))
    linien.sort(key=lambda e: e[0])
    return _seite_svg([P for _, P in linien], frei, bg_links, bg_rechts, linie, voll_ab, ende_min, ende_max,
                      beschnitt, abstand, neigung, strich, schritt, stufen, praefix)


def topo_seite_linien(linien, bg_links, bg_rechts, linie, voll_ab, ende_min, ende_max, beschnitt=3,
                      strich=0.3, schritt=0.5, stufen=40, praefix='p'):
    """Wie topo_seite, aber mit fertigen Linien (Punktlisten in mm im Endformat), z. B. Linien, die um den
    Text herumfließen (muster_umfliessen.py). Kein Ausblenden am Text, nur der waagrechte Verlauf wie auf
    der Karte."""
    neu = []
    for P in linien:
        P = np.asarray(P, float)
        seg = np.hypot(*np.diff(P, axis=0).T)
        lang = np.concatenate([[0], np.cumsum(seg)])
        t = np.arange(0, lang[-1], schritt)
        neu.append(np.column_stack([np.interp(t, lang, P[:, 0]), np.interp(t, lang, P[:, 1])]))
    neu.sort(key=lambda P: float(np.mean(P[:, 1])))
    return _seite_svg(neu, [], bg_links, bg_rechts, linie, voll_ab, ende_min, ende_max, beschnitt,
                      (0.0, 1.0), 0.0, strich, schritt, stufen, praefix)


def _seite_svg(linien, frei, bg_links, bg_rechts, linie, voll_ab, ende_min, ende_max, beschnitt, abstand,
               neigung, strich, schritt, stufen, praefix):
    W, H = 297.0, 210.0

    def grund(x):
        return _mix_srgb(bg_links, bg_rechts, float(np.clip((x + 3) / 303.0, 0, 1)))

    m0, m1 = abstand
    nach_farbe = {}
    for rang, P in enumerate(linien):
        ende = ende_min + (ende_max - ende_min) * ((0.381966 * rang + 0.27) % 1.0)
        pos = P[:, 0] + (P[:, 1] - H / 2) * math.tan(math.radians(neigung))
        u = np.clip((pos - ende) / (voll_ab - ende), 0, 1)
        a = 0.6 * u + 0.4 * _glatt(u)
        if frei:
            a = a * _glatt((_abstand_rechtecke(P, frei) - m0) / (m1 - m0))
        q = np.rint(a * stufen).astype(int)
        i = 0
        while i < len(P):
            j = i
            while j + 1 < len(P) and q[j + 1] == q[i] and (j + 1 - i) * schritt < 8:
                j += 1
            if q[i] > 0:
                stueck = P[max(i - 1, 0):min(j + 2, len(P))]
                farbe_ = _mix_oklab(grund(float(np.mean(stueck[:, 0]))), linie, q[i] / stufen)
                nach_farbe.setdefault(farbe_, []).append('M' + ' '.join(f'{x:.2f} {y:.2f}' for x, y in stueck))
            i = j + 1
    wege = ''.join(f'<path fill="none" stroke="{c}" stroke-width="{strich}" stroke-linecap="round" '
                   f'stroke-linejoin="round" d="{"".join(d)}"/>' for c, d in sorted(nach_farbe.items()))
    b = beschnitt
    bg = (f'<linearGradient id="{praefix}g" gradientUnits="userSpaceOnUse" x1="-3" y1="0" x2="300" y2="0">'
          f'<stop offset="0" stop-color="{bg_links}"/><stop offset="1" stop-color="{bg_rechts}"/></linearGradient>')
    return (f'<svg class="topo" xmlns="http://www.w3.org/2000/svg" viewBox="{-b} {-b} {W + 2 * b} {H + 2 * b}" '
            f'width="{W + 2 * b}mm" height="{H + 2 * b}mm" aria-hidden="true"><defs>{bg}</defs>'
            f'<rect x="-3" y="-3" width="303" height="216" fill="url(#{praefix}g)"/>{wege}</svg>')

if __name__ == '__main__':
    for x in (0, 12, 30, 50, 75, 100, 125, 148.5, 200):
        print(x, farbe(x), round(anteil_weiss(x), 2))
