"""Hexagon-Muster (Gold & Weiß) für die Querformat-Broschüren ab v5.1.

Nachgebaut nach dem Cover-Muster der Referenzbroschüre: hohe, spitze Sechsecke mit senkrechten
Seiten, im Wabenverband (jede Reihe um ein halbes Sechseck versetzt). Jedes Sechseck ist senkrecht
geteilt – links helle Hälfte, rechts flaches Gold. Dazwischen feine helle Fugen.

Das Raster läuft über den Rücken hinweg weiter: Vorder- und Rückseite liegen beim Drucken auf
demselben Bogen, deshalb messen alle Streifen ab dem Rücken (ruecken = x-Lage des Rückens auf der Seite).
Das Muster endet immer an einer Streifengrenze. In der letzten Spalte stehen die goldenen Hälften
vor, die hellen verschwinden fast im Papierweiß – so entsteht der ruhige, gezackte Rand der Vorlage.

Maße in mm. Proportionen aus der Vorlage gemessen: Spitze (Kappe) 0,82 × Streifenbreite,
senkrechte Seite 2,23 × Streifenbreite, Reihenabstand 3,05 × Streifenbreite.
"""
import math

GOLD = '#CDA472'      # flaches, helles Kamelgold wie in der Vorlage
HELL = '#F1EDE6'      # helle Hälften: eine Spur dunkler als das Papier


def _stueck(xl, xr, oben_l, oben_r, unten_l, unten_r, fuge):
    """Viereck mit zwei senkrechten Seiten, um die halbe Fuge nach innen versetzt (SVG-Punkte)."""
    d = fuge / 2
    w = xr - xl
    m_o = (oben_r - oben_l) / w
    m_u = (unten_r - unten_l) / w
    k_o = d * math.sqrt(1 + m_o * m_o)
    k_u = d * math.sqrt(1 + m_u * m_u)
    a, b = xl + d, xr - d
    pkt = [(a, oben_l + m_o * d + k_o), (b, oben_r - m_o * d + k_o),
           (b, unten_r - m_u * d - k_u), (a, unten_l + m_u * d - k_u)]
    return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pkt)


def hexmuster(breite, hoehe, x_von, x_bis, w=11.0, ruecken=0.0, y0=0.0, beschnitt=0.0, fuge=0.55,
              gold=GOLD, hell=HELL, gold_op=1.0, hell_op=1.0, kappe=0.82, seite=2.23, id_='h', klasse='muster'):
    """SVG mit dem Hexagon-Muster.

    breite, hoehe   – Fläche im Endformat (die SVG deckt zusätzlich den Beschnitt ab)
    x_von, x_bis    – Bereich, in dem ganze Streifen gezeichnet werden (darf in den Beschnitt reichen)
    w               – Streifenbreite = halbe Sechseckbreite
    ruecken         – x-Lage des Rückens; dort liegt eine Streifengrenze, und das Raster läuft weiter
    y0              – senkrechte Lage der Reihen
    """
    b = beschnitt
    c, s = kappe * w, seite * w
    takt = s + c
    k_min = math.ceil((x_von - ruecken) / w - 1e-6)
    k_max = math.floor((x_bis - ruecken) / w + 1e-6) - 1
    r_min = math.floor((-b - y0) / takt) - 2
    r_max = math.ceil((hoehe + b - y0) / takt) + 2
    hell_teile, gold_teile = [], []
    for r in range(r_min, r_max + 1):
        cy = y0 + r * takt
        for k in range(k_min, k_max + 1):
            xl = ruecken + k * w
            xr = xl + w
            # Mittellinie eines Sechsecks in dieser Reihe? Mitten liegen bei (2j + r) · w ab dem Rücken.
            if (k - r) % 2 == 0:
                # Streifen beginnt an einer Mittellinie → rechte Hälfte (Gold), Spitze links
                pts = _stueck(xl, xr, cy - s / 2 - c, cy - s / 2, cy + s / 2 + c, cy + s / 2, fuge)
                gold_teile.append(pts)
            else:
                # Streifen endet an einer Mittellinie → linke Hälfte (hell), Spitze rechts
                pts = _stueck(xl, xr, cy - s / 2, cy - s / 2 - c, cy + s / 2, cy + s / 2 + c, fuge)
                hell_teile.append(pts)
    poly = lambda pts: f'<polygon points="{pts}"/>'
    vb = f'{-b:.2f} {-b:.2f} {breite + 2 * b:.2f} {hoehe + 2 * b:.2f}'
    return (f'<svg class="{klasse}" id="{id_}" viewBox="{vb}" preserveAspectRatio="none" aria-hidden="true">'
            f'<defs><clipPath id="{id_}c"><rect x="{-b:.2f}" y="{-b:.2f}" width="{breite + 2 * b:.2f}" height="{hoehe + 2 * b:.2f}"/></clipPath></defs>'
            f'<g clip-path="url(#{id_}c)">'
            f'<g fill="{hell}" fill-opacity="{hell_op}">{"".join(poly(p) for p in hell_teile)}</g>'
            f'<g fill="{gold}" fill-opacity="{gold_op}">{"".join(poly(p) for p in gold_teile)}</g>'
            f'</g></svg>')


if __name__ == '__main__':
    # Probeansicht: Titelseite 297 × 210 mm
    svg = hexmuster(297, 210, -3, 143, beschnitt=0)
    print(svg[:300])
