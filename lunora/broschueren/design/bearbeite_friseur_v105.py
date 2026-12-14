"""Friseur-Broschüre v10.5 (Gründer, 14.12.2026).

Eingang: Nubo_Broschuere_01_Friseur_v10.4_Druck.pdf (unverändert). Ausgang: v10.5 Druck, Lackform,
Vorschau. Aufruf aus lunora/broschueren:  python3 design/bearbeite_friseur_v105.py

Auftrag: „Um die Stempelkarten ist wieder der graue Rand zu sehen, wenn ich sie auf WhatsApp teile und in
der Vorschau öffne.“
  - Ursache: Die Schatten der vier Karten auf Seite 2 stammen aus der v10-Vorlage und sind Softmasken
    (je ein Rechteck in Pflaume mit 10,2 % Deckkraft, geformt durch ein unscharfes Graustufenbild).
    Apple PDFKit (Vorschau, WhatsApp) zeichnet die Maske nicht, dann bleibt das ganze Rechteck als grauer
    Kasten stehen. Auf dem Foto fiel das kaum auf, auf dem einheitlichen Grund seit v10.4 schon.
  - Lösung wie v5.7: Jeder Schatten wird ein Stapel abgerundeter Rechtecke in Volltonfarben, ganz ohne
    Transparenz. Jede Lage ist der Seitengrund #EEE8E2, gemischt mit der Schattenfarbe nach dem Profil
    des alten Schattens. Profil aus den Masken gemessen (alle vier gleich): im Kartenraum 2 px nach unten
    versetzt, Unschärfe σ = 5,1 px (≈ 1,35 mm), Ausdehnung 0,9 px über die Kante der Vorlagen-Karte
    (198 × 110 px, Radius 3), Deckkraft 0,102, Farbe (60, 30, 40).
  - Wo sich zwei Schatten überlagern (Massage und Spa), bekommt jede Teilfläche die Mischfarbe beider
    Deckkräfte, sonst würde der spätere Schatten den früheren hart abschneiden. Bereits gezeichnete Karten
    werden ausgespart, falls ein Schatten sie erreicht (hier nicht der Fall).
  - Karten, Linien, Texte und alle anderen Seiten bleiben unverändert. Danach enthält die Datei keine
    Softmaske mehr.
"""
import math
import os
import shutil

import numpy as np
import pikepdf

HIER = os.path.dirname(os.path.abspath(__file__))
EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.4_Druck.pdf')
LACK_EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.4_Lackform.pdf')
BASIS = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.5')

GRUND = (238, 232, 226)                 # #EEE8E2, Seite 2 (RG/rg 0.9333 0.9098 0.8863)
FARBE = (60, 30, 40)                    # Schattenfarbe der Vorlage (rg 0.235 0.118 0.157)
DECKKRAFT = 0.102                       # /G8 ca
# Form der Vorlagen-Karte im Kartenraum (CSS-px, y nach unten) und gemessenes Schattenprofil
FORM = (1.0, 1.0, 199.0, 111.0, 3.0)    # x0, y0, x1, y1, Radius
KARTE = (0.0, 0.0, 200.0, 112.0, 4.0)   # sichtbare Stempelkarte seit v10.3
DY, SIGMA, SPREAD = 2.0, 5.09, 0.86
SCHRITT = 0.1                           # px; gleiche Farben werden zusammengefasst
KAPPA = 0.5522847498


def op(name, *werte):
    return ([float(w) if isinstance(w, (int, float)) else w for w in werte], pikepdf.Operator(name))


def abgerundet(cm, x0, y0, x1, y1, r):
    """Pfad eines abgerundeten Rechtecks im Kartenraum, umgerechnet in Seiteneinheiten (m/l/c/h)."""
    a, b, c, d, e, f = cm
    r = max(0.0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    k = KAPPA * r

    def t(*xy):
        return [w for x, y in zip(xy[::2], xy[1::2]) for w in (a * x + c * y + e, b * x + d * y + f)]

    return [op('m', *t(x0 + r, y0)), op('l', *t(x1 - r, y0)),
            op('c', *t(x1 - r + k, y0, x1, y0 + r - k, x1, y0 + r)), op('l', *t(x1, y1 - r)),
            op('c', *t(x1, y1 - r + k, x1 - r + k, y1, x1 - r, y1)), op('l', *t(x0 + r, y1)),
            op('c', *t(x0 + r - k, y1, x0, y1 - r + k, x0, y1 - r)), op('l', *t(x0, y0 + r)),
            op('c', *t(x0, y0 + r - k, x0 + r - k, y0, x0 + r, y0)), op('h')]


def farbe(a):
    return tuple(round(g + (c - g) * a) for g, c in zip(GRUND, FARBE))


def schatten_lagen():
    """Lagen von außen nach innen: (Abstand d zur Kante in px, Deckkraft, Farbe)."""
    lagen, letzte, d = [], GRUND, 4.0 * SIGMA
    while d > -(DY + SPREAD + 2.0):              # innere Lagen liegen ganz unter der Karte
        a = DECKKRAFT * 0.5 * math.erfc((d - SPREAD - SCHRITT / 2) / (SIGMA * math.sqrt(2)))
        if farbe(a) != letzte:
            lagen.append((d, a, farbe(a)))
            letzte = farbe(a)
        d -= SCHRITT
    return lagen


def lage(d):
    x0, y0, x1, y1, r = FORM
    return (x0 - d, y0 + DY - d, x1 + d, y1 + DY + d, r + d)


def sdf(cm, P, form):
    """Vorzeichenbehafteter Abstand (Kartenraum-px) der Seitenpunkte P zur Form im Kartenraum von cm."""
    a, b, c, d, e, f = cm
    det = a * d - b * c
    x = (d * (P[:, 0] - e) - c * (P[:, 1] - f)) / det
    y = (-b * (P[:, 0] - e) + a * (P[:, 1] - f)) / det
    x0, y0, x1, y1, r = form
    qx = np.abs(x - (x0 + x1) / 2) - ((x1 - x0) / 2 - r)
    qy = np.abs(y - (y0 + y1) / 2) - ((y1 - y0) / 2 - r)
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r


def rand(cm, form, n=1200):
    x0, y0, x1, y1, r = form
    w, h = x1 - x0, y1 - y0
    p = np.linspace(0, 2 * (w + h), n, endpoint=False)
    x = np.select([p < w, p < w + h, p < 2 * w + h], [x0 + p, x1 + 0 * p, x1 - (p - w - h)], x0 + 0 * p)
    y = np.select([p < w, p < w + h, p < 2 * w + h], [y0 + 0 * p, y0 + (p - w), y1 + 0 * p], y1 - (p - 2 * w - h))
    a, b, c, d, e, f = cm
    return np.c_[a * x + c * y + e, b * x + d * y + f]


def beruehrt(cm1, form1, cm2, form2, rand_px=1.0):
    """Überlappen sich zwei Formen (mit kleiner Reserve)?"""
    return (sdf(cm2, rand(cm1, form1), form2).min() < rand_px or
            sdf(cm1, rand(cm2, form2), form1).min() < rand_px)


def schatten_ops(k, cms, lagen):
    """Schatten der Karte k als Volltonlagen in Seiteneinheiten.

    Frühere Karten j (schon gezeichnet) werden ausgespart, wo der Schatten sie erreicht. Wo sich der Schatten
    mit dem Schatten von j überlagert, bekommt jede Teilfläche die Mischfarbe beider Deckkräfte
    1 − (1 − a_j)(1 − a_k), wie bei den alten transparenten Schatten.
    """
    aussen = lage(lagen[0][0])
    ops, info = [op('q')], []
    for j in range(k):
        if beruehrt(cms[k], aussen, cms[j], KARTE):
            ops += [op('re', 0, 0, 3578.125, 2550)] + abgerundet(cms[j], *KARTE) + [op('W*'), op('n')]
            info.append(f'Karte {j + 1} ausgespart')
    misch = [j for j in range(k) if beruehrt(cms[k], aussen, cms[j], lage(lagen[0][0]))]
    info += [f'Mischfarbe mit Schatten {j + 1}' for j in misch]
    for d, a, f in lagen:
        ops += [op('rg', *[c / 255 for c in f])] + abgerundet(cms[k], *lage(d)) + [op('f')]
        for j in misch:
            if not beruehrt(cms[k], lage(d), cms[j], lage(lagen[0][0])):
                continue
            teil, letzte = [], f
            for dj, aj, _ in lagen:
                fm = farbe(1 - (1 - aj) * (1 - a))
                if fm == letzte:
                    continue
                if not beruehrt(cms[k], lage(d), cms[j], lage(dj)):
                    break
                teil += [op('rg', *[c / 255 for c in fm])] + abgerundet(cms[j], *lage(dj)) + [op('f')]
                letzte = fm
            if teil:
                ops += [op('q')] + abgerundet(cms[k], *lage(d)) + [op('W'), op('n')] + teil + [op('Q')]
    ops.append(op('Q'))
    return ops, info


def seite2(pdf):
    s = pdf.pages[1]
    ops = pikepdf.parse_content_stream(s)
    # Karten-cm (gedreht) in Reihenfolge; davor liegt je eine Schattengruppe:
    #   … W* n  rg  /G8 gs  /Gx gs  re  f  /G11 gs  Q
    cms = [list(map(float, o)) for o, o_p in ops if str(o_p) == 'cm' and abs(float(o[1])) > 0.01]
    assert len(cms) == 4, cms
    lagen = schatten_lagen()
    neu, k, i, info = [], 0, 0, []
    while i < len(ops):
        o, o_p = ops[i]
        if str(o_p) == 'gs' and str(o[0]) == '/G8':
            # vorher: rg; nachher: /Gx gs, re, f, /G11 gs
            assert str(neu[-1][1]) == 'rg', neu[-1]
            assert str(ops[i + 1][1]) == 'gs' and '/SMask' in s.Resources.ExtGState[ops[i + 1][0][0]]
            assert [str(ops[i + n][1]) for n in (2, 3, 4)] == ['re', 'f', 'gs'], ops[i:i + 5]
            assert str(ops[i + 4][0][0]) == '/G11'
            neu.pop()                                          # rg der Schattenfarbe
            s_ops, s_info = schatten_ops(k, cms, lagen)
            neu += s_ops
            info.append(f'Karte {k + 1}: ' + (', '.join(s_info) or 'frei'))
            k += 1
            i += 5
            continue
        neu.append((o, o_p))
        i += 1
    assert k == 4, k
    s.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(neu))
    # Nicht mehr genutzte Grafikzustände (Softmasken, alte Filter) ausdrücklich entfernen;
    # remove_unreferenced_resources lässt sie auf dieser Seite stehen.
    genutzt = {str(o[0]) for o, o_p in neu if str(o_p) == 'gs'}
    egs = s.Resources.ExtGState
    for name in [n for n in egs.keys() if n not in genutzt]:
        del egs[name]
    return lagen, info


def main():
    pdf = pikepdf.open(EIN)
    lagen, info = seite2(pdf)
    pdf.remove_unreferenced_resources()
    pdf.save(BASIS + '_Druck.pdf')
    shutil.copyfile(LACK_EIN, BASIS + '_Lackform.pdf')      # Lack nur Seite 1, unverändert
    print(f'Seite 2: 4 Schatten als je {len(lagen)} Volltonlagen, außen {lagen[0][2]} bei d = '
          f'{lagen[0][0]:.1f} px, innen {lagen[-1][2]}')
    print('\n'.join(info))


if __name__ == '__main__':
    main()
