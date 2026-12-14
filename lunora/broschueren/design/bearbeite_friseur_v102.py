"""Friseur-Broschüre v10.2: Liniendesign auf den Seiten 3, 10 und 11 (Gründer, 14.12.2026).

Eingang: Nubo_Broschuere_01_Friseur_v10.1_Druck.pdf (unverändert). Ausgang: v10.2 Druck, Lackform,
Vorschau. Aufruf aus lunora/broschueren:  python3 design/bearbeite_friseur_v102.py

Auftrag:
  - Seite 3: die zarten Hintergrundlinien behalten Stärke (0,6 pt), Farbe (Pflaume #4C2C33) und
    Deckkraft (11 %), laufen aber wie die Linien der Titelseite. Anzahl bleibt (24 Linien).
  - Seite 11: statt der markanten Linien dasselbe zarte Muster wie auf der neuen Seite 3.
  - Seite 10: die vier Linien (0,3 mm, Verlauf hell → dunkler) bleiben vier, laufen aber anders
    als auf Seite 9: von der Unterkante nach oben, dann im weiten Bogen zur Außenkante links.
  - Seiten 1 und 12 (markante Linien) und alle übrigen Seiten bleiben 1:1.

Die Titellinien stammen aus muster_linien_v62.json (Mittellinien in mm auf 303 × 216 mm mit
Beschnitt, dieselbe Lage wie auf der Titelseite). Von den 34 Linien bleiben 24: alle, die auf
dem Titel sichtbar sind, dazu die äußeren der beiden Ringgruppen rechts. Weg fallen nur die
innersten Ringe dieser Gruppen, die auf dem Titel in Hintergrundfarbe liegen.
"""
import json
import os
import shutil

import numpy as np
import pikepdf

HIER = os.path.dirname(os.path.abspath(__file__))
EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.1_Druck.pdf')
LACK_EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.1_Lackform.pdf')
BASIS = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.2')
DATEN = os.path.join(HIER, 'muster_linien_v62.json')
MM = 72 / 25.4
PX = 1 / 0.24                                  # Skia-Einheit: 1 pt = 4,1667 px

# Linien der Titelseite, die auf Seite 3 und 11 bleiben (Nummern in muster_linien_v62.json)
WEG = (4, 3, 22, 13, 12, 11, 10, 2, 26, 25)    # innerste Ringe der beiden Gruppen rechts
STRICH = 0.6                                   # pt, wie bisher auf Seite 3
DECKKRAFT = 0.11                               # wie bisher auf Seite 3 (/G32)
PFLAUME = (0.298, 0.1725, 0.2)                 # #4C2C33, wie bisher


def op(name, *werte):
    return ([float(round(w, 4)) if isinstance(w, float) else w for w in werte], pikepdf.Operator(name))


def vereinfachen(P, tol):
    """Douglas-Peucker, damit die Linien schlank bleiben (Toleranz in mm, unsichtbar)."""
    behalten = np.zeros(len(P), bool)
    behalten[0] = behalten[-1] = True
    stapel = [(0, len(P) - 1)]
    while stapel:
        a, b = stapel.pop()
        if b <= a + 1:
            continue
        d = P[b] - P[a]
        n = np.hypot(*d)
        seg = P[a + 1:b] - P[a]
        abst = np.abs(seg[:, 0] * d[1] - seg[:, 1] * d[0]) / n if n > 0 else np.hypot(seg[:, 0], seg[:, 1])
        k = int(np.argmax(abst))
        if abst[k] > tol:
            m = a + 1 + k
            behalten[m] = True
            stapel += [(a, m), (m, b)]
    return P[behalten]


def titellinien():
    with open(DATEN, encoding='utf-8') as f:
        daten = json.load(f)
    linien = [np.array(l['p'], float) for nr, l in enumerate(daten['linien']) if nr not in WEG]
    return [vereinfachen(P, 0.02) for P in linien]


def muster_form(pdf):
    """Form-XObject in Skia-Einheiten der Seite (px, y nach unten), Linien in pt."""
    ops = [op('q'), op('cm', PX, 0.0, 0.0, PX, 0.0, 0.0),
           op('w', STRICH), op('J', 0), op('j', 1), op('RG', *PFLAUME)]
    linien = titellinien()
    for P in linien:
        P = P * MM
        ops.append(op('m', float(P[0, 0]), float(P[0, 1])))
        for x, y in P[1:]:
            ops.append(op('l', float(x), float(y)))
        ops.append(op('S'))
    ops.append(op('Q'))
    form = pikepdf.Stream(pdf, pikepdf.unparse_content_stream(ops))
    form.Type = pikepdf.Name.XObject
    form.Subtype = pikepdf.Name.Form
    form.BBox = [0, 0, 3579.0039, 2550]
    form.Group = pikepdf.Dictionary(Type=pikepdf.Name.Group, S=pikepdf.Name.Transparency, I=True)
    form.Resources = pikepdf.Dictionary()
    return pdf.make_indirect(form), len(linien)


def eigene_resources(pdf, seite):
    """Resources der Seite kopieren, damit Änderungen keine andere Seite treffen."""
    res = pikepdf.Dictionary({k: v for k, v in seite.obj.Resources.items()})
    for k in ('/ExtGState', '/XObject'):
        if k in res:
            res[k] = pikepdf.Dictionary({a: b for a, b in res[k].items()})
    seite.obj.Resources = pdf.make_indirect(res)
    return seite.obj.Resources


def gruppen(ops):
    """Oberste q…Q-Gruppen als (start, ende)."""
    tiefe, start, out = 0, None, []
    for i, (o, o_p) in enumerate(ops):
        s = str(o_p)
        if s == 'q':
            if tiefe == 0:
                start = i
            tiefe += 1
        elif s == 'Q':
            tiefe -= 1
            if tiefe == 0:
                out.append((start, i))
    return out


# ---------- Seite 3: X33 (Ringe) → Titellinien ----------
def seite3(pdf, form):
    s = pdf.pages[2]
    res = eigene_resources(pdf, s)
    ops = list(pikepdf.parse_content_stream(s))
    i = next(k for k, (o, o_p) in enumerate(ops) if str(o_p) == 'Do' and str(o[0]) == '/X33')
    # davor: q, cm 1 0 0 1 58 0, RG, rg, /G32 gs  → Verschiebung weg, Deckkraft /G32 (0,11) bleibt
    assert str(ops[i - 4][1]) == 'cm' and str(ops[i - 1][0][0]) == '/G32'
    assert abs(float(res.ExtGState['/G32'].ca) - DECKKRAFT) < 1e-6
    ops[i - 4] = op('cm', 1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    ops[i] = ([pikepdf.Name('/NL')], pikepdf.Operator('Do'))
    xo = res.XObject
    del xo['/X33']
    xo['/NL'] = form
    s.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(ops))


# ---------- Seite 11: markante Linien → zartes Muster wie Seite 3 ----------
def seite11(pdf, form):
    s = pdf.pages[10]
    res = eigene_resources(pdf, s)
    ops = list(pikepdf.parse_content_stream(s))
    weg = []
    for a, b in gruppen(ops):
        pfad, linie = 0, False
        for o, o_p in ops[a:b + 1]:
            t = str(o_p)
            if t in ('m', 'l', 'c', 'v', 'y'):
                pfad += 1
            elif t in ('W', 'W*') and pfad > 50:
                linie = True
            elif t in ('n', 'f', 'f*', 'S'):
                pfad = 0
        if linie:
            weg.append((a, b))
    assert len(weg) == 34, len(weg)
    erst = weg[0][0]
    raus = set()
    for a, b in weg:
        raus.update(range(a, b + 1))
    res.ExtGState['/GNL'] = pikepdf.Dictionary(BM=pikepdf.Name.Normal, ca=DECKKRAFT)
    if '/XObject' not in res:
        res.XObject = pikepdf.Dictionary()
    res.XObject['/NL'] = form
    neu_gruppe = [op('q'), op('RG', 0.0, 0.0, 0.0), op('rg', 0.0, 0.0, 0.0),
                  op('gs', pikepdf.Name('/GNL')), ([pikepdf.Name('/NL')], pikepdf.Operator('Do')), op('Q')]
    neu = []
    for k, x in enumerate(ops):
        if k == erst:
            neu += neu_gruppe                    # an der Stelle der alten Linien: über dem Grund, unter Text
        if k not in raus:
            neu.append(x)
    # Muster ohne Pattern-Verläufe: die Verläufe der alten Linien werden nicht mehr gebraucht
    if '/Pattern' in res:
        del res['/Pattern']
    s.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(neu))
    return len(weg), len(raus)


# ---------- Seite 10: vier Linien, neuer Verlauf ----------
HELL10 = np.array([211, 201, 197]) / 255       # Anfang der Linien (wie bisher)
DUNKEL10 = np.array([173, 157, 156]) / 255     # Ende der Linien (wie bisher)
ABSTAND = (0.0, 1.75, 3.45, 5.3)               # mm, leicht unregelmäßig wie auf Seite 9
FAECHER = (0.0, 1.0, 2.15, 3.4)                # mm zusätzlich zum Ende hin (die Linien fächern auf)


# Stützpunkte der Mittellinie in mm im Endformat (297 × 210, y nach unten): aus der Unterkante
# zwischen „Wer früh dabei ist“ und „Auf Wunsch“ nach oben, im weiten Bogen zur Außenkante links,
# unter dem Einleitungstext durch (Variante 2 von 3, 14.12.2026).
STUETZ10 = [(138, 214), (134, 182), (124, 148), (104, 120), (74, 104), (40, 96), (-5, 92)]


def catmull_rom(punkte, n=60):
    P = np.array(punkte, float)
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    t = np.linspace(0, 1, n, endpoint=False)[:, None]
    teile = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        teile.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2
                            + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    teile.append(P[-2][None])
    return np.vstack(teile)


def grundlinie10():
    return catmull_rom(STUETZ10)


def versatz(P, d):
    t = np.gradient(P, axis=0)
    t /= np.hypot(t[:, 0], t[:, 1])[:, None]
    n = np.column_stack([-t[:, 1], t[:, 0]])     # links der Laufrichtung (Laufrichtung: unten → links)
    return P - n * d[:, None]                     # Versatz nach außen (rechts/unten des Bogens)


def linien10():
    P = grundlinie10()
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    u = s / s[-1]
    auf = np.clip((u - 0.5) / 0.5, 0, 1)
    auf = auf * auf * (3 - 2 * auf)               # weich auffächern in der zweiten Hälfte
    return [versatz(P, ABSTAND[k] + FAECHER[k] * auf) for k in range(4)], u


def seite10(pdf):
    s = pdf.pages[9]
    ops = list(pikepdf.parse_content_stream(s))
    alt = [(a, b) for a, b in gruppen(ops)
           if any(str(o_p) == 'gs' and str(o[0]) == '/G97' for o, o_p in ops[a:b + 1])]
    assert len(alt) == 10 and all(alt[k][1] + 1 == alt[k + 1][0] for k in range(9)), alt
    a0, b0 = alt[0][0], alt[-1][1]
    cm = [x for x in ops[a0:b0] if str(x[1]) == 'cm'][0]   # 11,807 px/mm, Ursprung = Endformatecke
    linien, u = linien10()
    neu = [op('q'), op('re', 0.0, 0.0, 3578.125, 2550.0), op('W*'), op('n'), op('q'), cm,
           op('gs', pikepdf.Name('/G97'))]       # /G97: 0,3 mm, runde Enden, volle Deckkraft
    stuecke = 48
    for L in linien:
        grenzen = np.linspace(0, len(L) - 1, stuecke + 1).astype(int)
        for k in range(stuecke):
            a, b = grenzen[k], grenzen[k + 1]
            t = u[(a + b) // 2] ** 1.6            # vorne lange hell, dunkler zur Außenkante
            f = HELL10 + (DUNKEL10 - HELL10) * t
            neu.append(op('RG', *[float(v) for v in f]))
            neu.append(op('m', float(L[a, 0]), float(L[a, 1])))
            for x, y in L[a + 1:b + 1]:
                neu.append(op('l', float(x), float(y)))
            neu.append(op('S'))
    neu += [op('Q'), op('Q')]
    ops = ops[:a0] + neu + ops[b0 + 1:]
    s.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(ops))
    return linien


def main():
    pdf = pikepdf.open(EIN)
    form, n = muster_form(pdf)
    seite3(pdf, form)
    weg11, ops11 = seite11(pdf, form)
    linien = seite10(pdf)
    pdf.remove_unreferenced_resources()
    pdf.save(BASIS + '_Druck.pdf')
    shutil.copyfile(LACK_EIN, BASIS + '_Lackform.pdf')   # Lack nur Seite 1, die bleibt unverändert
    print(f'Seite 3 und 11: {n} Titellinien, {STRICH} pt, Deckkraft {DECKKRAFT}')
    print(f'Seite 11: {weg11} markante Liniengruppen entfernt ({ops11} Operatoren)')
    print('Seite 10: 4 Linien, Enden', [tuple(np.round(L[[0, -1]], 1).tolist()) for L in linien])


if __name__ == '__main__':
    main()
