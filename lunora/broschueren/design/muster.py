"""Art-Déco-Fächermuster (Gold auf Weiß) für die Querformat-Broschüren.

Jede Schuppe ist ein eigener Pfad: der obere Halbkreis plus zwei nach innen gewölbte Bögen der
darunterliegenden Reihe. So bleibt beim Auflösen Weiß stehen, wo eine Schuppe fehlt – wie bei
ausgebrochenen Fliesen. Zum Rand hin werden die Schuppen erst zu feinen Goldlinien, dann verschwinden sie.
"""
import math
import random

GOLD_HELL, GOLD_MITTE, GOLD_TIEF = '#DCC48F', '#BE9A5E', '#9B7841'


def _schuppe(x, y, r):
    """Umriss einer Schuppe mit Mittelpunkt (x, y) und Radius r (SVG-Pfad)."""
    return (f'M{x - r:.2f} {y:.2f}A{r:.2f} {r:.2f} 0 0 1 {x + r:.2f} {y:.2f}'
            f'A{r:.2f} {r:.2f} 0 0 0 {x:.2f} {y + r:.2f}A{r:.2f} {r:.2f} 0 0 0 {x - r:.2f} {y:.2f}Z')


def _faecher(x, y, r):
    """Innenzeichnung: zwei Bögen parallel zum oberen Rand, darunter ein Strahlenfächer aus dem Fußpunkt."""
    teile = []
    for q in (0.84, 0.70):                              # obere Halbbögen, liegen ganz in der Schuppe
        teile.append(f'M{x - q * r:.2f} {y:.2f}A{q * r:.2f} {q * r:.2f} 0 0 1 {x + q * r:.2f} {y:.2f}')
    fx, fy = x, y + r                                   # Fußpunkt
    q = 0.70 * r
    for k in range(-3, 4):                              # 7 Strahlen bis an den inneren Bogen
        th = k * 0.16                                   # Winkel zur Senkrechten
        dx, dy = math.sin(th), -math.cos(th)
        ox, oy = fx - x, fy - y
        bb = ox * dx + oy * dy
        t = -bb + math.sqrt(max(bb * bb - (ox * ox + oy * oy - q * q), 0))
        s0 = 0.34 * r
        teile.append(f'M{fx + dx * s0:.2f} {fy + dy * s0:.2f}L{fx + dx * t:.2f} {fy + dy * t:.2f}')
    return ''.join(teile)


def _rauschen(v, saat):
    """Glatter Verlauf aus Sinuswellen für einen unregelmäßigen, aber ruhigen Rand."""
    return (math.sin(v * 0.045 + saat) * 0.55 + math.sin(v * 0.11 + saat * 2.3) * 0.30
            + math.sin(v * 0.23 + saat * 4.1) * 0.15)


def muster(breite, hoehe, seite, kante, spanne=34, r=11.0, saat=7, beschnitt=0.0, id_='m', weit=1.0):
    """SVG mit Schuppenmuster.

    breite/hoehe: Endformat in mm; seite: Kante, an der das Muster voll ist ('links' oder 'rechts');
    kante: Abstand der Auflösung vom vollen Rand in mm; spanne: Breite der Auflösungszone in mm.
    beschnitt: zusätzlicher Rand in mm (Druck-PDF), das Muster läuft in den Beschnitt.
    weit: wie weit einzelne Schuppen vor die Kante streuen (1 = normal, kleiner = ruhiger).
    """
    zufall = random.Random(saat)
    b = beschnitt
    voll, linie = [], []
    zeile = 0
    y = -r
    while y < hoehe + 2 * r:
        versatz = r if zeile % 2 else 0
        x = -2 * r + versatz
        while x < breite + 2 * r:
            abstand = x if seite == 'links' else breite - x       # Abstand vom vollen Rand
            grenze = kante + _rauschen(y, saat) * spanne * 0.55
            streu = zufall.uniform(-1, 1) * r * 1.6
            d = abstand + streu - grenze
            if d < -r * 0.6:
                voll.append((x, y))
            elif d < r * 0.9:
                (voll if zufall.random() < 0.35 else linie).append((x, y))
            elif d < r * 3.2 * weit and zufall.random() < 0.16:
                linie.append((x, y))
            elif d < r * 4.2 * weit and zufall.random() < 0.035:
                voll.append((x, y))                                   # einzelne „ausgebrochene“ Schuppen
            x += 2 * r
        y += r
        zeile += 1

    # Zeichenreihenfolge: von oben nach unten, damit Umrisse sauber überlappen
    voll.sort(key=lambda p: (p[1], p[0]))
    linie.sort(key=lambda p: (p[1], p[0]))
    form_voll = ''.join(_schuppe(x, y, r) for x, y in voll)
    einzeln = ''.join(f'<path d="{_schuppe(x, y, r)}"/>' for x, y in voll)
    deko_voll = ''.join(_faecher(x, y, r) for x, y in voll)
    form_linie = ''.join(_schuppe(x, y, r * 0.96) for x, y in linie)
    deko_linie = ''.join(_faecher(x, y, r) for x, y in linie)
    vb = f'{-b} {-b} {breite + 2 * b} {hoehe + 2 * b}'
    return f'''<svg class="muster" xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs>
 <linearGradient id="{id_}g" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{GOLD_HELL}"/><stop offset=".55" stop-color="{GOLD_MITTE}"/><stop offset="1" stop-color="{GOLD_TIEF}"/>
 </linearGradient>
 <linearGradient id="{id_}s" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{breite}" y2="{hoehe}">
  <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity=".16"/>
  <stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset=".78" stop-color="#fff" stop-opacity=".12"/>
  <stop offset="1" stop-color="#fff" stop-opacity="0"/>
 </linearGradient>
</defs>
<g fill="url(#{id_}g)" stroke="#fff" stroke-width="{r * 0.075:.2f}" stroke-linejoin="round">{einzeln}</g>
<path d="{form_voll}" fill="url(#{id_}s)"/>
<path d="{deko_voll}" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="{r * 0.028:.2f}" stroke-linecap="round"/>
<path d="{form_linie}" fill="none" stroke="{GOLD_MITTE}" stroke-width="{r * 0.03:.2f}"/>
<path d="{deko_linie}" fill="none" stroke="{GOLD_MITTE}" stroke-opacity=".55" stroke-width="{r * 0.02:.2f}" stroke-linecap="round"/>
</svg>'''


def faecher_icon(farbe='currentColor', groesse='4mm'):
    """Kleiner Einzelfächer als Ornament (Linienzeichnung)."""
    r = 10
    return (f'<svg class="fi" viewBox="-11 -11 22 22" style="width:{groesse};height:{groesse}" aria-hidden="true">'
            f'<path d="{_schuppe(0, -0.5, r)}" fill="none" stroke="{farbe}" stroke-width="0.9"/>'
            f'<path d="{_faecher(0, -0.5, r)}" fill="none" stroke="{farbe}" stroke-width="0.6" stroke-linecap="round"/></svg>')
