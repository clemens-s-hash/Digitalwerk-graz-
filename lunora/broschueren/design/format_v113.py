"""Nubo-Broschüren v11.3: neues Endformat 220 × 180 mm (quer), aus den druckfertigen v11.2.

Entscheidung des Gründers (14.12.): „Neu anordnen, 86 %“. Das Format ist quadratischer als A4 quer
(1,22 statt 1,41), darum wird nicht nur verkleinert:

- Inhalt (Text, Karten, Symbole, Regeln) auf 180/210 = 85,7 % verkleinert, damit die Höhe passt.
  Fließtext 10 → 8,6 pt.
- Spalten rücken je Seite enger zusammen (Seitenplan SEITEN). Ränder links und rechts 12,5 mm.
- Grafiken, die sonst nicht passen (Stempelkarten, Kreisdiagramm, Mitgliedskarte, Aufsteller, Tabelle
  der Bereiche), werden etwas stärker verkleinert. Text bleibt bei 86 %.
- Haarlinien, die bis zum rechten Satzrand liefen, enden wieder am neuen Satzrand.
- Wo eine Spalte zu breit bleibt (Seite 9 rechts), wird der Absatz mit derselben Schrift, Größe,
  Farbe und Sperrung schmaler umbrochen (Chromium, wie in v11.0).
- Hintergrund (Fotos, Flächen, Höhenlinien) wird als Ganzes auf 86,5 % verkleinert und seitlich
  beschnitten, damit er den neuen Beschnitt (3 mm) deckt. Der Ausschnitt folgt der Textspalte, damit
  Linien und Fotos zum Text so liegen wie vorher.
- Lackform: Titellinien mit genau derselben Transformation wie im Druck-PDF, 100 % K, hinter der
  Schrift 0,5 mm ausgespart (wie v11.2), nur Seite 1.
- Seiten 226 × 186 mm (3 mm Beschnitt), TrimBox 220 × 180 mm, BleedBox = MediaBox.
"""
import os
import re
import statistics
import sys
import tempfile

import fitz
import numpy as np
import pikepdf
from PIL import Image, ImageDraw, ImageFont

import bearbeite_nischen_v110 as v110
import druckfertig_v112 as v112
import ebenen_v113 as eb

HIER = os.path.dirname(os.path.abspath(__file__))
MM = 72 / 25.4

# alte Seite (Canva-Export): MediaBox 858,96 × 612 pt, TrimBox 297 × 210 mm (v11.2)
TX0, TY0, TX1, TY1 = 8.535098, 8.362183, 850.424866, 603.637795
ALT_W, ALT_H = 858.96, 612.0

# neue Seite
BREITE, HOEHE, BESCHNITT = 220.0, 180.0, 3.0            # mm
S = HOEHE / 210.0                                         # Inhalt 85,7 %
S_HG = 0.865                                              # Hintergrund, deckt 186 mm Höhe mit Reserve
RAND_L, RAND_R = 12.5, BREITE - 12.5                      # Satzrand in mm (neu)
O = 20.0 - RAND_L / S                                     # alt-mm-Versatz: x' = 20 → 12,5 mm
ZR = RAND_R / S + O                                       # rechter Satzrand in alt-mm (≈ 247,5)

NISCHEN = [('Nubo_Broschuere_Beauty_v11.2', 'Nubo_Broschuere_Beauty_v11.3_220x180'),
           ('Nubo_Broschuere_Sport_Recovery_v11.2', 'Nubo_Broschuere_Sport_Recovery_v11.3_220x180'),
           ('Nubo_Broschuere_Hotels_Retreats_v11.2', 'Nubo_Broschuere_Hotels_Retreats_v11.3_220x180')]
LACK_QUELLE = 'Nubo_Broschuere_Beauty_v11.0_Lackform.pdf'   # Titellinien ohne Aussparung (= v10.5)

VOLL = (-10, -10, 310, 220)
# Seitenplan. Bereiche r in alt-mm (x ab Beschnittkante links der Endformat-Seite, y von oben).
# Jeder Vordergrund-Teil: links/rechts = Ziel des Inhaltsrands in alt-mm (20 = linker Satzrand,
# ZR = rechter Satzrand), dx/dy = Verschiebung in alt-mm, k = zusätzliche Verkleinerung (anker: 'ol'
# oben links, 'm' Mitte), breite = Absatz schmaler umbrechen (alt-mm), unter = (Teil, Abstand) für
# Lage unter einem anderen Teil. hg = linker Rand des Hintergrund-Ausschnitts in alt-mm, oder
# ('wie', Teil, x) = Ausschnitt so, dass Hintergrund und Teil an alt-x zueinander liegen wie vorher.
SEITEN = {
    1: dict(hg=('wie', 'rechts', 277.0), teile=[dict(n='rechts', r=VOLL, rechts=ZR)]),
    2: dict(hg=('wie', 'rechts', 172.0, 3.0), teile=[
        dict(n='karten', r=(-10, 25, 145, 158), k=0.86),
        dict(n='links', r=(-10, 158, 145, 220)),
        dict(n='rechts', r=(145, -10, 310, 220), rechts=ZR)]),
    3: dict(hg=22.0, teile=[
        dict(n='links', r=(-10, -10, 140, 220)),
        dict(n='kreis', r=(140, 40, 310, 166), k=0.87, anker='m', rechts=ZR),
        dict(n='unterschrift', r=(140, 166, 310, 190), mitte='kreis', unter=('kreis', 6.0))]),
    4: dict(hg=('wie', 'rechts', 172.0), teile=[dict(n='rechts', r=(140, -10, 310, 220), rechts=ZR)]),
    5: dict(hg=12.0, teile=[
        dict(n='links', r=(-10, -10, 138, 220)),
        dict(n='bereiche', r=(166, 23, 310, 50), k=0.80, rechts=ZR),
        dict(n='kopf', r=(138, -10, 310, 23), dx=-12.0),
        dict(n='marken', r=(138, 23, 166, 31), dx=-12.0),
        dict(n='start', r=(138, 31, 166, 40), dx=-12.0, y_wie=('bereiche', 'mitte')),
        dict(n='bald', r=(138, 40, 166, 50), dx=-12.0, y_wie=('bereiche', 'mitte')),
        dict(n='stufen', r=(138, 50, 310, 95), dx=-12.0),
        dict(n='karte', r=(138, 110, 246, 192), k=0.80, dx=-6.0),
        dict(n='kartentext', r=(246, 160, 310, 192), neben=('karte', 4.0)),
        dict(n='fuss', r=(138, 192, 310, 220), rechts=ZR)]),
    6: dict(hg=('wie', 'rechts', 168.0), teile=[dict(n='rechts', r=(140, -10, 310, 220), rechts=ZR)]),
    7: dict(hg=10.0, teile=[
        dict(n='links', r=(-10, -10, 170, 220)),
        dict(n='aufsteller', r=(170, 30, 310, 148), k=0.80, anker='m', rechts=ZR),
        dict(n='hinweis', r=(170, 148, 310, 165), mitte='aufsteller', unter=('aufsteller', 3.0))]),
    8: dict(hg=18.0, teile=[dict(n='rechts', r=(140, -10, 310, 220), rechts=ZR)]),
    9: dict(hg=('wie', 'titel', 160.0, 6.0), hg_zonen=[(140, 10, 175, 160)], teile=[
        dict(n='links', r=(-10, -10, 138, 220)),
        dict(n='trenner', r=(138, 10, 150, 160), dx=-8.0),
        dict(n='titel', r=(150, -10, 310, 47), dx=-14.5),
        dict(n='absatz', r=(150, 47, 310, 85), dx=-14.5, breite=97.5),
        dict(n='beispiel', r=(150, 85, 310, 116), dx=-14.5, breite=93.5, folgt='absatz'),
        dict(n='balken', r=(150, 116, 310, 135), dx=-14.5, folgt='beispiel'),
        dict(n='bonus', r=(150, 155, 310, 192), dx=-14.5, breite=97.5, dy=-8.0),
        dict(n='fuss', r=(150, 192, 310, 220), rechts=ZR)]),
    10: dict(hg=('wie', 'links', 20.0), teile=[
        dict(n='links', r=(-10, -10, 145, 220)),
        dict(n='zusage', r=(218, 70, 310, 140), dx=-22.0),
        dict(n='rechts', r=(145, -10, 310, 192), dx=-17.0),
        dict(n='fuss', r=(145, 192, 310, 220), rechts=ZR)]),
    11: dict(hg=20.0, teile=[dict(n='alles', r=VOLL)]),
    12: dict(hg=('wie', 'links', 20.0), teile=[dict(n='links', r=VOLL)]),
}


# ---------- Koordinaten ----------
def alt_mm(x, y):
    """PDF-Punkt der alten Seite → alt-mm (x ab Trim links, y von Trim oben)."""
    return (x - TX0) / MM, (TY1 - y) / MM


def matrix_teil(ax, ay, k, kx, dx, dy):
    """PDF-Matrix alt-Seite → neue Seite für einen Vordergrund-Teil: p' = A + k·(p − A) + d,
    neu_mm = S·(x' − O), S·y'."""
    sx, sy = S * k * kx, S * k
    e = BESCHNITT * MM + MM * S * (ax * (1 - k * kx) + dx - O) - sx * TX0
    f = BESCHNITT * MM + HOEHE * MM - MM * S * (ay * (1 - k) + dy) - sy * TY1
    return [sx, 0, 0, sy, e, f]


def matrix_hg(w0):
    """Hintergrund: um S_HG verkleinert, links bei alt-x = w0 beschnitten, senkrecht mittig."""
    e = BESCHNITT * MM - S_HG * TX0 - MM * S_HG * w0
    f = BESCHNITT * MM + MM * (HOEHE / 2 - S_HG * (TY1 / MM - 105.0))
    return [S_HG, 0, 0, S_HG, e, f]


def neu_x_teil(t, x):          # alt-mm → neu-mm (x) für einen Teil
    return S * (t['ax'] + t['k'] * t['kx'] * (x - t['ax']) + t['dx'] - O)


def neu_y_teil(t, y):
    return S * (t['ay'] + t['k'] * (y - t['ay']) + t['dy'])


def drin(r, p):
    return r[0] <= p[0] < r[2] and r[1] <= p[1] < r[3]


# ---------- Seite zerlegen und planen ----------
def textzeilen(doc, pn):
    """fitz-Zeilen mit Ursprung und Ausdehnung in alt-mm."""
    out = []
    for b in doc[pn].get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            cs = [c for s in l['spans'] for c in s['chars']]
            t = ''.join(c['c'] for c in cs).strip()
            if not t:
                continue
            o = cs[0]['origin']
            x0, y0, x1, y1 = l['bbox']
            out.append(dict(text=t, o=((o[0] - TX0) / MM, (o[1] - (ALT_H - TY1)) / MM),
                            box=((x0 - TX0) / MM, (y0 - (ALT_H - TY1)) / MM,
                                 (x1 - TX0) / MM, (y1 - (ALT_H - TY1)) / MM)))
    return out


def ist_haarlinie(e):
    """Waagrechte Haarlinie(n): jeder Teilpfad ist flach, breit und hat dieselbe Breite wie die Einheit."""
    b = e['box']
    if e['art'] != 'pfad' or (b[2] - b[0]) <= 20 * MM:
        return False
    return all((t[3] - t[1]) < 0.7 * MM and abs(t[0] - b[0]) < 0.3 and abs(t[2] - b[2]) < 0.3
               for t in e['teilboxen'])


def planen(pdf, doc, pn, spec, ordner, name):
    einh = eb.einheiten(pdf, pn)
    zonen = [(TX0 + z[0] * MM, TY1 - z[3] * MM, TX0 + z[2] * MM, TY1 - z[1] * MM)
             for z in spec.get('hg_zonen', ())]
    hg = eb.hintergrund(einh, (TX0, TY0, TX1, TY1), 1.0 * MM, zonen)
    zl = textzeilen(doc, pn)
    teile = [dict(t, k=t.get('k', 1.0), kx=1.0, dx=t.get('dx', 0.0), dy=t.get('dy', 0.0),
                  ids=[], linien=[], zeilen=[], box=None) for t in spec['teile']]
    nach_name = {t['n']: t for t in teile}

    def finde(p):
        for t in teile:
            if drin(t['r'], p):
                return t
        raise AssertionError(f'Seite {pn + 1}: nichts zugeordnet bei {p}')

    for e in einh:
        if e['id'] in hg:
            continue
        b = e['box']
        if e['art'] == 'text':
            p = alt_mm(b[0], b[1])
        else:
            if b[2] - b[0] < 0.01 and b[3] - b[1] < 0.01:
                p = alt_mm(b[0], b[1])
            else:
                p = alt_mm((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        t = finde(p)
        if ist_haarlinie(e) and (b[2] - TX0) / MM > 270:
            t['linien'].append(e)       # endet am alten Satzrand: endet künftig am neuen
        else:
            t['ids'].append(e['id'])
    for z in zl:
        finde(z['o'])['zeilen'].append(z)

    # Umbruch
    for t in teile:
        if 'breite' in t:
            t['neu'] = umbruch(pdf, doc, pn, t, ordner, f'{name}_s{pn + 1}_{t["n"]}')

    # Ausdehnung je Teil (alt-mm, vor Verschiebung)
    for t in teile:
        bx = []
        for e in einh:
            if e['id'] in t['ids'] and e['art'] != 'text':
                b = e['box']
                x0, y1 = alt_mm(b[0], b[1])
                x1, y0 = alt_mm(b[2], b[3])
                bx.append((x0, y0, x1, y1))
        if 'neu' in t:
            bx += [z['box'] for z in t['neu']]
            bx += [z['box'] for z in t['zeilen']
                   if not any(abs(z['o'][0] - q[0]) < 0.6 and abs(z['o'][1] - q[1]) < 0.6 for q in t['ersetzt_y'])]
        else:
            bx += [z['box'] for z in t['zeilen']]
        if bx:
            t['box'] = (min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx))

    # Anker, Ausrichtung, Folge
    for t in teile:
        if t['box'] is None:
            t['ax'] = t['ay'] = 0.0
            continue
        b = t['box']
        if t.get('anker') == 'm':
            t['ax'], t['ay'] = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        else:
            t['ax'], t['ay'] = b[0], b[1]
        k = t['k']
        x0n = t['ax'] + k * (b[0] - t['ax'])
        x1n = t['ax'] + k * (b[2] - t['ax'])
        if t.get('rechts') is not None:
            t['dx'] = t['rechts'] - x1n
        elif t.get('links') is not None:
            t['dx'] = t['links'] - x0n
        if 'folgt' in t:          # Block rückt nach unten, wenn der Block darüber länger wurde
            v = nach_name[t['folgt']]
            t['dy'] += v['dy'] + v.get('zuwachs', 0.0)
    for t in teile:
        if t['box'] is None:
            continue
        b = t['box']
        k = t['k']
        if 'mitte' in t:
            m = nach_name[t['mitte']]
            mx = (lage(m)[0] + lage(m)[2]) / 2
            t['dx'] = mx - (b[0] + b[2]) / 2
        if 'unter' in t:
            m, abstand = nach_name[t['unter'][0]], t['unter'][1]
            t['dy'] = lage(m)[3] + abstand - b[1]
        if 'neben' in t:
            m, abstand = nach_name[t['neben'][0]], t['neben'][1]
            t['dx'] = lage(m)[2] + abstand - b[0]
            t['y_wie'] = (t['neben'][0], 'unten')
        if 'y_wie' in t:          # Höhe so, als würde der Teil mit dem anderen Teil mitskaliert
            m = nach_name[t['y_wie'][0]]
            ref = b[3] if t['y_wie'][1] == 'unten' else (b[1] + b[3]) / 2
            ziel = m['ay'] + m['k'] * (ref - m['ay']) + m['dy']
            t['dy'] = ziel - (t['ay'] + k * (ref - t['ay']))
    hgx = spec['hg']
    if isinstance(hgx, tuple):
        _, n, x, *versatz = hgx                     # versatz: Hintergrund zusätzlich nach rechts (neu-mm)
        t = nach_name[n]
        xn = neu_x_teil(t, x) + (versatz[0] if versatz else 0.0)
        hgx = x - xn / S_HG
    assert 0.4 <= hgx <= 42.2, ('Hintergrund-Ausschnitt außerhalb', pn + 1, hgx)
    return einh, hg, teile, hgx


def lage(t):
    """Lage eines Teils nach Verschiebung in alt-mm-Koordinaten x' (vor S, ohne O)."""
    b, k = t['box'], t['k']
    x0 = t['ax'] + k * (b[0] - t['ax']) + t['dx']
    x1 = t['ax'] + k * (b[2] - t['ax']) + t['dx']
    y0 = t['ay'] + k * (b[1] - t['ay']) + t['dy']
    y1 = t['ay'] + k * (b[3] - t['ay']) + t['dy']
    return (x0, y0, x1, y1)


# ---------- Absatz schmaler umbrechen ----------
def _html_ohne_raster(zeilen_neu, korr, w, h):
    # Chromium rastet „top“ auf ganze CSS-Pixel (0,75 pt) ein; eine Verschiebung per transform nicht.
    return re.sub(r'top:(-?[\d.]+)pt;', r'top:0;transform:translate(0,\1pt);',
                  v110.html(zeilen_neu, korr, w, h))


def ueberlagerung(zeilen_neu, ordner, name, w, h):
    p = v110.render(_html_ohne_raster(zeilen_neu, {}, w, h), ordner, name + '_1')
    mess, _ = v110.vermessen(p, zeilen_neu)
    korr = {k: (zeilen_neu[k]['x'] - mx, zeilen_neu[k]['y'] - my) for k, (mx, my, _) in mess.items()}
    p = v110.render(_html_ohne_raster(zeilen_neu, korr, w, h), ordner, name + '_2')
    mess, _ = v110.vermessen(p, zeilen_neu)
    fehler = max(max(abs(zeilen_neu[k]['x'] - mx), abs(zeilen_neu[k]['y'] - my))
                 for k, (mx, my, _) in mess.items())
    return p, mess, fehler


def umbruch(pdf, doc, pn, t, ordner, name):
    zl = [z for z in v110.zeilen(doc, pn)
          if drin(t['r'], ((z[1] - TX0) / MM, (z[2] - (ALT_H - TY1)) / MM)) and z[0].strip()]
    bl = v110.bloecke(pdf, pn)
    gruppen = {}
    for z in zl:
        b = min(bl, key=lambda e: (e['x'] - z[1]) ** 2 + (e['y'] - z[2]) ** 2)
        assert abs(b['x'] - z[1]) < 1.5 and abs(b['y'] - z[2]) < 1.5, (pn + 1, z[0])
        gruppen.setdefault((b['basis'], round(b['groesse'], 2)), []).append((z, b))
    # nur die Gruppe mit dem meisten Text wird umbrochen (Fließtext), der Rest bleibt
    haupt = max(gruppen.values(), key=lambda g: sum(len(z[0]) for z, _ in g))
    haupt.sort(key=lambda zb: zb[0][2])
    for z, _ in haupt:
        assert not z[0].rstrip().endswith('-'), ('Trennstrich am Zeilenende', z[0])
        assert abs(z[1] - haupt[0][0][1]) < 0.3, ('Absatz nicht bündig', z[0])
    z0, b0 = max(haupt, key=lambda zb: len(zb[0][0]))
    tt, ws = v110.sperrung(b0['basis'], b0['groesse'], z0[3])
    stil = dict(basis=b0['basis'], groesse=b0['groesse'], farbe=b0['farbe'], alpha=b0['alpha'], t=tt, ws=ws)
    text = ' '.join(z[0].strip() for z, _ in haupt)
    neu = v110.umbrechen(stil, text, t['breite'] * MM)
    ys = [z[2] for z, _ in haupt]
    abst = statistics.median([b - a for a, b in zip(ys, ys[1:])]) if len(ys) > 1 else stil['groesse'] * 1.3
    x = haupt[0][0][1]
    zeilen_neu = [dict(text=s, x=x, y=ys[0] + k * abst, stil=stil) for k, s in enumerate(neu)]
    t['zuwachs'] = (len(neu) - len(haupt)) * abst / MM
    # Ersetzte Zeilen: Text-Einheiten dieser Zeilen werden nicht gemalt
    t['ersetzt_y'] = [((z[1] - TX0) / MM, (z[2] - (ALT_H - TY1)) / MM) for z, _ in haupt]
    pfad, mess, fehler = ueberlagerung(zeilen_neu, ordner, name, ALT_W, ALT_H)
    assert fehler < 0.05, ('Lagefehler Umbruch', name, fehler)
    t['overlay'] = pfad
    out = []
    for k, z in enumerate(zeilen_neu):
        x0 = (z['x'] - TX0) / MM
        y = (z['y'] - (ALT_H - TY1)) / MM
        out.append(dict(text=z['text'], box=(x0, y - stil['groesse'] * 0.75 / MM,
                                             x0 + mess[k][2] / MM, y + stil['groesse'] * 0.25 / MM)))
    t['neu_zeilen_text'] = neu
    t['alt_zeilen_text'] = [z[0] for z, _ in haupt]
    return out


# ---------- Bauen ----------
def form(pdf, inhalt, res):
    return pdf.make_indirect(pdf.make_stream(inhalt, Type=pikepdf.Name.XObject, Subtype=pikepdf.Name.Form,
                                             BBox=[0, 0, ALT_W, ALT_H], Resources=res))


def cm(m):
    return ' '.join(f'{v:.6f}' for v in m)


def baue_druck(ein, aus, ordner, name):
    pdf = pikepdf.open(ein)
    doc = fitz.open(ein)
    plaene = {}
    neue = []
    for pn in range(len(pdf.pages)):
        spec = SEITEN[pn + 1]
        einh, hg, teile, w0 = planen(pdf, doc, pn, spec, ordner, name)
        plaene[pn] = (teile, w0)
        res_x, inhalt = {}, []
        c, r = eb.variante(pdf, pn, einh, hg)
        res_x['/HG'] = form(pdf, c, r)
        inhalt.append(f'q {cm(matrix_hg(w0))} cm /HG Do Q')
        for k, t in enumerate(teile):
            ids = set(t['ids'])
            if 'ersetzt_y' in t:      # umbrochene Zeilen: alte Text-Einheiten weglassen
                weg = set()
                for e in einh:
                    if e['id'] in ids and e['art'] == 'text':
                        p = alt_mm(e['box'][0], e['box'][1])
                        if any(abs(p[0] - q[0]) < 0.6 and abs(p[1] - q[1]) < 0.6 for q in t['ersetzt_y']):
                            weg.add(e['id'])
                assert len(weg) >= len(t['ersetzt_y']), (pn + 1, t['n'], len(weg), len(t['ersetzt_y']))
                ids -= weg
            if ids and t['box'] is not None:
                c, r = eb.variante(pdf, pn, einh, ids)
                res_x[f'/T{k}'] = form(pdf, c, r)
                m = matrix_teil(t['ax'], t['ay'], t['k'], 1.0, t['dx'], t['dy'])
                inhalt.append(f'q {cm(m)} cm /T{k} Do Q')
            if 'overlay' in t:
                ov = pikepdf.open(t['overlay'])
                res_x[f'/U{k}'] = pdf.copy_foreign(ov.pages[0].as_form_xobject())
                m = matrix_teil(t['ax'], t['ay'], t['k'], 1.0, t['dx'], t['dy'])
                inhalt.append(f'q {cm(m)} cm /U{k} Do Q')
            for j, e in enumerate(t['linien']):
                c, r = eb.variante(pdf, pn, einh, {e['id']})
                res_x[f'/L{k}_{j}'] = form(pdf, c, r)
                b = e['box']
                xl = (b[0] - TX0) / MM
                xr = (b[2] - TX0) / MM
                yl = alt_mm(b[0], b[3])[1]
                xl_neu = t['ax'] + t['k'] * (xl - t['ax']) + t['dx']
                kx = (ZR - xl_neu) / (t['k'] * (xr - xl))
                m = matrix_teil(xl, yl, t['k'], kx, xl_neu - xl, t['ay'] + t['k'] * (yl - t['ay']) + t['dy'] - yl)
                inhalt.append(f'q {cm(m)} cm /L{k}_{j} Do Q')
        neue.append((pn, '\n'.join(inhalt).encode(), res_x))
    W, H = (BREITE + 2 * BESCHNITT) * MM, (HOEHE + 2 * BESCHNITT) * MM
    for pn, inhalt, res_x in neue:
        pg = pdf.pages[pn]
        pg.obj.Contents = pdf.make_stream(inhalt)
        pg.obj.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(res_x))
        pg.obj.MediaBox = [0, 0, W, H]
        pg.obj.BleedBox = [0, 0, W, H]
        pg.obj.TrimBox = [BESCHNITT * MM, BESCHNITT * MM, (BREITE + BESCHNITT) * MM, (HOEHE + BESCHNITT) * MM]
        for k in ('/CropBox', '/ArtBox'):
            if k in pg.obj:
                del pg.obj[k]
    pdf.remove_unreferenced_resources()
    pdf.save(aus)
    return plaene


def baue_lack(druck, aus, w0):
    """Lackform: Titellinien mit derselben Transformation wie im Druck-PDF, Aussparung hinter der Schrift."""
    pdf = pikepdf.open(os.path.join(HIER, LACK_QUELLE))
    pg = pdf.pages[0]
    alt = pg.obj.Contents.read_bytes()
    weiss = b'q\n1 1 1 rg\n0 0 858.96 612 re\nf\nQ\n'
    kopf = b'0 0 0 rg\n0 0 0 RG\n'
    assert alt.startswith(weiss + kopf) and alt.count(b' rg') == 2 and alt.count(b' RG') == 1
    rest = alt[len(weiss) + len(kopf):]
    doc = fitz.open(druck)
    flaeche = v112.schriftflaeche(doc).buffer(v112.SCHLIESSEN, join_style='round', quad_segs=8) \
        .buffer(-(v112.SCHLIESSEN - v112.ABSTAND), join_style='round', quad_segs=8)
    W, H = (BREITE + 2 * BESCHNITT) * MM, (HOEHE + 2 * BESCHNITT) * MM
    ringe = [f'0 0 {W:.4f} {H:.4f} re']
    for g in getattr(flaeche, 'geoms', [flaeche]):
        ringe.append(v112._pfad(g.exterior))
        ringe += [v112._pfad(i) for i in g.interiors]
    clip = '\n'.join(ringe) + '\nW* n\n'
    neu = (b'q\n' + clip.encode() + b'0 0 0 1 k\n0 0 0 1 K\nq\n' + cm(matrix_hg(w0)).encode() + b' cm\n'
           + rest + b'\nQ\nQ\n')
    pg.obj.Contents = pdf.make_stream(neu)
    for p in pdf.pages[1:]:
        p.obj.Contents = pdf.make_stream(b'')
    for p in pdf.pages:
        p.obj.MediaBox = [0, 0, W, H]
        p.obj.BleedBox = [0, 0, W, H]
        p.obj.TrimBox = [BESCHNITT * MM, BESCHNITT * MM, (BREITE + BESCHNITT) * MM, (HOEHE + BESCHNITT) * MM]
        for k in ('/CropBox', '/ArtBox'):
            if k in p.obj:
                del p.obj[k]
    pdf.remove_unreferenced_resources()
    pdf.save(aus)
    return flaeche


def vorschau(ein, aus):
    doc = fitz.open(ein)
    W = 640
    H = round(W * HOEHE / BREITE)
    M, GAP = 40, 26

    def seite(i):
        p = doc[i]
        clip = fitz.Rect(BESCHNITT * MM, BESCHNITT * MM, p.rect.width - BESCHNITT * MM,
                         p.rect.height - BESCHNITT * MM)
        pix = p.get_pixmap(clip=clip, dpi=200)
        return Image.frombytes('RGB', (pix.w, pix.h), pix.samples).resize((W, H), Image.LANCZOS)

    reihen = [[None, 0]] + [[i, i + 1] for i in range(1, 11, 2)] + [[11, None]]
    C = Image.new('RGB', (2 * M + 2 * W, M * 2 + len(reihen) * H + (len(reihen) - 1) * GAP), (214, 209, 203))
    d = ImageDraw.Draw(C)
    try:
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
    except OSError:
        f = ImageFont.load_default()
    for r, (a, b) in enumerate(reihen):
        y = M + r * (H + GAP)
        for k, i in enumerate((a, b)):
            if i is not None:
                x = M + k * W
                C.paste(seite(i), (x, y))
                d.text((x + 8, y + H - 26), str(i + 1), fill=(110, 105, 100), font=f)
    C.save(aus)


def main(nur=None):
    ordner = tempfile.mkdtemp(prefix='nubo_v113_')
    for ein, aus in NISCHEN:
        if nur and nur not in ein:
            continue
        e, a = os.path.join(HIER, ein), os.path.join(HIER, aus)
        plaene = baue_druck(e + '_Druck.pdf', a + '_Druck.pdf', ordner, os.path.basename(aus))
        baue_lack(a + '_Druck.pdf', a + '_Lackform.pdf', plaene[0][1])
        vorschau(a + '_Druck.pdf', a + '_Vorschau.png')
        for pn, (teile, w0) in plaene.items():
            for t in teile:
                if 'neu_zeilen_text' in t:
                    print(f'{aus}: Seite {pn + 1} {t["n"]}: {len(t["alt_zeilen_text"])} → '
                          f'{len(t["neu_zeilen_text"])} Zeilen')
        print('fertig', aus)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
