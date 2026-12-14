"""Friseur-Broschüre v10.4 (Gründer, 14.12.2026).

Eingang: Nubo_Broschuere_01_Friseur_v10.3_Druck.pdf (unverändert). Ausgang: v10.4 Druck, Lackform,
Vorschau. Aufruf aus lunora/broschueren:  python3 design/bearbeite_friseur_v104.py

Auftrag: „Den Hintergrund, auf dem die Stempelkarten zu sehen sind, ebenfalls ändern, ähnlich wie auf
Seite 10. Ganze Seite einheitlich, leichte Linien, die den Text nicht stören.“
  - Seite 2: Das Foto (Stoff mit Licht und Schatten) und sein Farbfilter fallen weg. Die ganze Seite hat
    den Grund #EEE8E2 wie Seite 10. Stempelkarten mit Schatten und alle Texte bleiben unverändert.
  - Dazu ein leichtes Bündel aus 4 Linien wie auf Seite 10 (0,3 mm, Verlauf hell → etwas dunkler), mit
    eigenem Verlauf: von der Oberkante zwischen Karten und Textspalte nach unten, dann im weichen Bogen
    nach links unten aus der Unterkante. Kein Text und keine Karte wird berührt (Abstand geprüft).
"""
import os
import shutil

import numpy as np
import pikepdf

from bearbeite_friseur_v102 import catmull_rom, versatz, HELL10, DUNKEL10, ABSTAND, FAECHER

HIER = os.path.dirname(os.path.abspath(__file__))
EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.3_Druck.pdf')
LACK_EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.3_Lackform.pdf')
BASIS = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.4')

# Stützpunkte der Mittellinie in mm im Endformat (297 × 210, y nach unten), Lauf von oben nach unten:
# Oberkante bei x ≈ 149 (zwischen Karten rechts ≈ 139 und Textspalte ≈ 172), in leichtem Schwung nach unten,
# unter der Karte rechts unten im weiten Bogen nach links, Unterkante bei x ≈ 66.
STUETZ2 = [(149, -5), (155, 30), (158, 72), (156, 112), (153.5, 142), (146, 167), (128, 186), (100, 201), (66, 215)]
# Freizuhaltende Flächen in mm im Endformat (Texte aus der PDF, Karten mit Schatten)
MIN_ABSTAND = 10.0


def op(name, *werte):
    return ([float(w) if isinstance(w, (int, float)) else w for w in werte], pikepdf.Operator(name))


def gruppen(ops):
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


def linien2():
    P = catmull_rom(STUETZ2)
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    u = s / s[-1]
    auf = np.clip((u - 0.5) / 0.5, 0, 1)
    auf = auf * auf * (3 - 2 * auf)
    return [versatz(P, ABSTAND[k] + FAECHER[k] * auf) for k in range(4)], u


def seite2(pdf):
    s = pdf.pages[1]
    res = pikepdf.Dictionary({k: v for k, v in s.obj.Resources.items()})
    res.ExtGState = pikepdf.Dictionary({a: b for a, b in res.ExtGState.items()})
    s.obj.Resources = pdf.make_indirect(res)
    res.ExtGState['/GL2'] = pikepdf.Dictionary(BM=pikepdf.Name.Normal, CA=1, ca=1, LW=0.3, LC=1, LJ=1)
    ops = list(pikepdf.parse_content_stream(s))
    weg = []
    for a, b in gruppen(ops):
        namen = [str(o[0]) for o, o_p in ops[a:b + 1] if str(o_p) in ('Do', 'gs')]
        if '/X5' in namen:                                     # Foto
            weg.append((a, b))
        elif '/G6' in namen and float(res.ExtGState['/G6'].ca) < 0.6:   # Farbfilter über dem Foto (0,549)
            weg.append((a, b))
    assert len(weg) == 2 and weg[0][1] + 1 == weg[1][0], weg
    a0, b0 = weg[0][0], weg[1][1]
    linien, u = linien2()
    neu = [op('q'), op('re', 0.0, 0.0, 3578.125, 2550.0), op('W*'), op('n'), op('q'),
           op('cm', 11.8074894, 0.0, 0.0, 11.8102274, 35.422474, 35.51186),   # mm im Endformat, wie Seite 10
           op('gs', pikepdf.Name('/GL2'))]
    stuecke = 48
    for L in linien:
        grenzen = np.linspace(0, len(L) - 1, stuecke + 1).astype(int)
        for k in range(stuecke):
            a, b = grenzen[k], grenzen[k + 1]
            t = u[(a + b) // 2] ** 1.6
            f = HELL10 + (DUNKEL10 - HELL10) * t
            neu.append(op('RG', *[float(v) for v in f]))
            neu.append(op('m', float(L[a, 0]), float(L[a, 1])))
            for x, y in L[a + 1:b + 1]:
                neu.append(op('l', float(x), float(y)))
            neu.append(op('S'))
    neu += [op('Q'), op('Q')]
    ops = ops[:a0] + neu + ops[b0 + 1:]                      # Linien liegen unter Schatten, Karten, Text
    s.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(ops))
    return linien


def main():
    pdf = pikepdf.open(EIN)
    linien = seite2(pdf)
    pdf.remove_unreferenced_resources()
    pdf.save(BASIS + '_Druck.pdf')
    shutil.copyfile(LACK_EIN, BASIS + '_Lackform.pdf')      # Lack nur Seite 1, unverändert
    print('Seite 2: Foto und Filter entfernt, 4 Linien, Enden',
          [tuple(np.round(L[[0, -1]], 1).tolist()) for L in linien])


if __name__ == '__main__':
    main()
