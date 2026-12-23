"""Friseur-Broschüre v10.1, bearbeitet direkt in der Druck-PDF v10.0 (zu v10.0 gibt es kein Quellskript).

Wünsche des Gründers (14.12.):
  „Die Lackform soll nur auf der ersten Seite der Titelseite angewendet werden. Die dritte Seite in der
  Farbe Pflaume, die Seite 10 in der hochgeladenen Broschüre, soll ebenfalls im beigen Design gehalten
  sein. Es soll nur eine Doppelseite komplett in der Farbe Pflaume … sein. Füge auf der Seite (09) noch
  einen Punkt ein bei Angebote, in dem erwähnt wird, dass Stammkunden und Erstkunden andere Angebote
  bekommen … hochwertig, aber kurz.“

Umsetzung:
  Seite 10  Farben getauscht nach dem Schema der beigen Seiten 7 und 11: Grund #EEE8E2 ohne Pflaume-Verlauf,
            Überschriften #0A0A0A, Akzente, Kleinzeilen, Striche und Seitenzahl #4C2C33, Fließtext #4A4846
            (deckend), Fußzeile #6F6D6B, Linien über dem Text #4C2C33 mit 30 % Deckung. Die vier Zierlinien
            behalten Form und Helligkeitsabstand zum Grund, nur Richtung Pflaume statt Richtung Hell.
            Text, Lage und Größen bleiben 1:1.
  Seite 9   Unter den zwei Angebotskarten werden die drei Spalten (Dein Inhalt, Dein Tempo, Auch gemeinsam)
            zu einem Raster mit zwei mal zwei Feldern, bündig mit den Karten. Neu: „Neu und vertraut“.
            Gesetzt mit Chromium und denselben Schriftdateien wie das Original (Jost 400/500, Sperrung
            0,2 em, Zeilenabstand 19 px, Deckung 78 %), dann über die Seite gelegt.
  Lackform  Eigene PDF mit 12 Seiten, Lack nur auf Seite 1: alle Höhenlinien in 100 % Schwarz, auch die
            Linien, die im Druck in der Hintergrundfarbe stehen. Keine Schrift, keine Striche.

Aufruf (aus lunora/broschueren):  python3 design/bearbeite_friseur_v101.py
"""
import os
import subprocess
import tempfile

import fitz
import pikepdf

HIER = os.path.dirname(os.path.abspath(__file__))
EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.0_Druck.pdf')
BASIS = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.1')
MM = 72 / 25.4
H = 612.0                                    # Seitenhöhe in pt (216 mm mit Beschnitt)


def rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def gleich(o, farbe, tol=0.004):
    return len(o) == 3 and all(abs(float(a) - b) < tol for a, b in zip(o, farbe))


def zahlen(t):
    return [round(float(v), 4) for v in t]


# ---------- Position je Operator (für Auswahl nach Ort, nicht nach fester Nummer) ----------
def _mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2],
            a[2] * b[1] + a[3] * b[3], a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def _pt(m, x, y):
    return m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]


def orte(ops):
    """(art, index, x_mm, y_mm von oben, ende) für re+f, BT..ET und Do."""
    ctm, stapel, out = [1, 0, 0, 1, 0, 0], [], []
    for i, (o, op) in enumerate(ops):
        s = str(op)
        if s == 'q':
            stapel.append(ctm[:])
        elif s == 'Q':
            ctm = stapel.pop()
        elif s == 'cm':
            ctm = _mul([float(a) for a in o], ctm)
        elif s == 're' and i + 1 < len(ops) and str(ops[i + 1][1]) in ('f', 'f*'):
            x, y, w, h = [float(a) for a in o]
            (x0, y0), (x1, y1) = _pt(ctm, x, y), _pt(ctm, x + w, y + h)
            out.append(('rect', i, min(x0, x1) / MM, (H - max(y0, y1)) / MM, i + 1))
        elif s == 'BT':
            j = i
            while str(ops[j][1]) != 'ET':
                j += 1
            tm = next(([float(a) for a in oo] for oo, pp in ops[i:j] if str(pp) == 'Tm'), [1, 0, 0, 1, 0, 0])
            x, y = _pt(_mul(tm, ctm), 0, 0)
            out.append(('text', i, x / MM, (H - y) / MM, j))
        elif s == 'Do':
            x, y = _pt(ctm, 0, 0)
            out.append(('form', i, x / MM, (H - y) / MM, i))
    return out


def schreibe(pdf, ziel, ops):
    ziel.write(pikepdf.unparse_content_stream(ops))


# ---------- Seite 10: Pflaume → Beige ----------
PFLAUME_GRUND = rgb('#3D2329')
HELL = rgb('#EEE8E2')
TAUPE = rgb('#DACFC4')
BEIGE = HELL
SCHWARZ = rgb('#0A0A0A')
AKZENT = rgb('#4C2C33')
FLIESS = rgb('#4A4846')
FUSS = rgb('#6F6D6B')


def zierlinie(o):
    """Zierlinie auf Pflaume (Mischung Grund → Taupe) auf denselben Anteil Beige → Akzent umrechnen."""
    r = float(o[0]) * 255
    t = max(0.0, min(1.0, (r - 61) / (218 - 61)))
    return tuple(b + t * (a - b) for a, b in zip(AKZENT, BEIGE))


def seite10(pdf):
    pg = pdf.pages[9]
    res = pg.obj.Resources
    eg = pikepdf.Dictionary({k: v for k, v in res.ExtGState.items()})
    eg['/GN30'] = pikepdf.Dictionary(Type=pikepdf.Name.ExtGState, BM=pikepdf.Name.Normal,
                                     ca=0.302, CA=0.302)
    neu_res = pikepdf.Dictionary({k: v for k, v in res.items()})
    neu_res['/ExtGState'] = eg
    pg.obj.Resources = neu_res

    ops = list(pikepdf.parse_content_stream(pg))
    lage = {e[1]: e for e in orte(ops) if e[0] == 'form'}
    neu, zaehler = [], {'grund': 0, 'muster': 0, 'schrift': 0, 'akzent': 0, 'linie': 0, 'gs': 0}
    for i, (o, op) in enumerate(ops):
        s = str(op)
        if s in ('rg', 'RG'):
            if gleich(o, PFLAUME_GRUND):
                o = zahlen(BEIGE); zaehler['grund'] += 1
            elif gleich(o, HELL):
                o = zahlen(SCHWARZ); zaehler['schrift'] += 1
            elif gleich(o, TAUPE):
                o = zahlen(AKZENT); zaehler['akzent'] += 1
            elif 0.3 < float(o[0]) < 0.52 and float(o[0]) > float(o[1]):
                o = zahlen(zierlinie(o)); zaehler['linie'] += 1
        elif s in ('cs', 'CS') and str(o[0]) == '/Pattern':
            continue                                           # Pflaume-Verlauf entfällt
        elif s in ('scn', 'SCN') and str(o[-1]) == '/P96':
            o, op = zahlen(BEIGE), pikepdf.Operator('rg' if s == 'scn' else 'RG'); zaehler['muster'] += 1
        elif s == 'gs' and str(o[0]) in ('/G98', '/G99'):
            o = [pikepdf.Name('/GN30')]; zaehler['gs'] += 1      # Linien 30 % wie auf Seite 7
        elif s == 'gs' and str(o[0]) in ('/G100', '/G92'):
            o = [pikepdf.Name('/G3')]; zaehler['gs'] += 1        # Fließtext und Fußzeile deckend
        neu.append((o, op))
    pg.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(neu))

    # Fließtext in den Formularen: #EEE8E2 → #4A4846, Fußzeile → #6F6D6B
    for i, e in lage.items():
        name = str(ops[i][0][0])
        x = pg.obj.Resources.XObject[name]
        ziel = FUSS if e[3] > 195 else FLIESS
        fops = []
        for o, op in pikepdf.parse_content_stream(x):
            if str(op) in ('rg', 'RG') and gleich(o, HELL):
                o = zahlen(ziel)
            fops.append((o, op))
        x.write(pikepdf.unparse_content_stream(fops))
    return zaehler


# ---------- Seite 9: zwei mal zwei Felder unter den Angeboten ----------
FELDER = [  # (Kleinzeile, Text) in Lesereihenfolge: oben links, oben rechts, unten links, unten rechts
    ('Dein Inhalt', 'Was du anbietest, ob Extra oder Nachlass, legst du selbst fest.'),
    ('Neu und vertraut', 'Wer neu kommt, erhält andere Angebote als deine Stammgäste.'),
    ('Dein Tempo', 'Zum Start reichen zwei. Weitere kommen dazu, wenn du möchtest.'),
    ('Auch gemeinsam', 'Auf Wunsch zusammen mit Studios aus anderen Bereichen.'),
]
SPALTEN = [(23.02, 75.67), (81.23, 133.88)]   # bündig mit den Außenkanten der beiden Karten
KARTE_UNTEN = 124.88                           # Unterkante der Karten (mit Strich)
REIHE2_LINIE = 162.19                          # wie bisher
ZU_KLEIN = 5.82                                # Linie → Grundlinie Kleinzeile (gemessen in v10.0)
ZU_TEXT = 6.35                                 # Grundlinie Kleinzeile → erste Textzeile
ZEILE = 5.03                                   # Zeilenabstand Fließtext


def overlay_html(reihe1, dk, dt):
    fonts = os.path.join(HIER, 'fonts')
    teile = []
    for n, (klein, text) in enumerate(FELDER):
        x0, x1 = SPALTEN[n % 2]
        y = reihe1 if n < 2 else REIHE2_LINIE
        teile.append(f'<div class="r" style="left:{x0}mm;top:{y}mm;width:{x1 - x0:.2f}mm"></div>'
                     f'<div class="k" style="left:{x0 - 0.02}mm;top:{y + ZU_KLEIN + dk:.3f}mm">{klein}</div>'
                     f'<div class="t" style="left:{x0 - 0.02}mm;top:{y + ZU_KLEIN + ZU_TEXT + dt:.3f}mm;'
                     f'width:{x1 - x0 + 0.02:.2f}mm">{text}</div>')
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>
@font-face{{font-family:Jost;font-weight:400;src:url("file://{fonts}/jost-latin-400-normal.woff2")}}
@font-face{{font-family:Jost;font-weight:500;src:url("file://{fonts}/jost-latin-500-normal.woff2")}}
@page{{size:303mm 216mm;margin:0}}
html,body{{margin:0;background:transparent}}
body{{width:303mm;height:216mm;position:relative}}
.r{{position:absolute;height:1px;background:rgba(218,207,196,.2784)}}
.k{{position:absolute;font:500 9.6px/1 Jost;letter-spacing:.2em;text-transform:uppercase;color:#DACFC4;white-space:nowrap}}
.t{{position:absolute;font:400 12.8px/19px Jost;color:#EEE8E2;opacity:.78}}
</style></head><body>{"".join(teile)}</body></html>'''


def render(html, ordner, name):
    h, p = os.path.join(ordner, name + '.html'), os.path.join(ordner, name + '.pdf')
    with open(h, 'w', encoding='utf-8') as f:
        f.write(html)
    subprocess.run(['node', os.path.join(HIER, 'render_overlay.js'), h, p], check=True)
    return p


def vermessen(pfad):
    """Grundlinien je Feld: {(spalte, reihe): (klein_y, [text_y …])}"""
    seite = fitz.open(pfad)[0]
    out = {}
    for b in seite.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                x, y = s['origin'][0] / MM, s['origin'][1] / MM
                sp = min(range(2), key=lambda k: abs(SPALTEN[k][0] - x))
                out.setdefault(sp, []).append((y, 'Medium' in s['font']))
    return out


def seite9_overlay(ordner):
    # 1. Durchlauf: Lage messen und auf die Grundlinien von v10.0 korrigieren
    p = render(overlay_html(140.0, 0, 0), ordner, 'probe')
    m = vermessen(p)
    klein = sorted(y for y, med in m[0] if med)
    text = sorted(y for y, med in m[0] if not med)
    dk = (140.0 + ZU_KLEIN) - klein[0]
    dt = (140.0 + ZU_KLEIN + ZU_TEXT) - text[0]
    # Zeilen der oberen Reihe zählen (beide Spalten), Reihe 1 mittig zwischen Karten und Reihe 2
    zeilen = max(sum(1 for y, med in m[k] if not med and y < 140.0 + 15 + 3 * ZEILE) for k in (0, 1))
    hoehe = ZU_KLEIN + ZU_TEXT + (zeilen - 1) * ZEILE + 1.6
    luft = (REIHE2_LINIE - KARTE_UNTEN - hoehe) / 2
    reihe1 = round(KARTE_UNTEN + luft, 2)
    p = render(overlay_html(reihe1, dk, dt), ordner, 'final')
    return p, reihe1, zeilen, luft


def seite9(pdf, overlay_pfad):
    pg = pdf.pages[8]
    ops = list(pikepdf.parse_content_stream(pg))
    weg = set()
    for art, i, x, y, ende in orte(ops):
        if x < 140 and 158 < y < 192:                  # die drei alten Spalten unten links
            weg.update(range(i, ende + 1))
    assert len(weg) > 0
    rest = [e for k, e in enumerate(ops) if k not in weg]
    pg.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(rest))
    ov = pikepdf.open(overlay_pfad)
    pg.add_overlay(pdf.copy_foreign(ov.pages[0].as_form_xobject()), pikepdf.Rectangle(0, 0, float(pg.mediabox[2]), float(pg.mediabox[3])))
    return len(weg)


# ---------- Lackform: nur Seite 1 ----------
def lackform():
    src = pikepdf.open(EIN)
    pg = src.pages[0]
    ops = list(pikepdf.parse_content_stream(pg))
    neu = [([], pikepdf.Operator('q')), (zahlen((1, 1, 1)), pikepdf.Operator('rg')),
           (zahlen((0, 0, 858.96, 612)), pikepdf.Operator('re')), ([], pikepdf.Operator('f')),
           ([], pikepdf.Operator('Q')),
           (zahlen((0, 0, 0)), pikepdf.Operator('rg')), (zahlen((0, 0, 0)), pikepdf.Operator('RG'))]
    linie, stapel, pfad = False, [], 0
    lack = 0
    i = 0
    while i < len(ops):
        o, op = ops[i]
        s = str(op)
        if s == 'BT':                                    # Schrift fällt weg
            while str(ops[i][1]) != 'ET':
                i += 1
            i += 1
            continue
        if s == 'q':
            stapel.append(linie)
        elif s == 'Q':
            linie = stapel.pop()
        elif s in ('m', 'l', 'c', 'v', 'y'):
            pfad += 1
        elif s in ('W', 'W*'):
            if pfad > 50:                                # Umriss einer Höhenlinie als Beschneidung
                linie = True
        elif s == 'n':
            pfad = 0
        elif s in ('cs', 'CS', 'scn', 'SCN', 'rg', 'RG', 'k', 'K', 'g', 'G', 'sc', 'SC'):
            i += 1
            continue                                     # alle Farben weg: es bleibt 100 % Schwarz von oben
        elif s in ('f', 'f*') and linie:
            lack += 1                                    # Fläche innerhalb des Linienumrisses → Lack
            pfad = 0
        elif s in ('f', 'f*', 'S', 's', 'B', 'B*', 'b', 'b*'):
            op = pikepdf.Operator('n')                   # Grund, Striche am Logo: ohne Lack
            pfad = 0
        neu.append((o, op))
        i += 1
    pg.obj.Contents = src.make_stream(pikepdf.unparse_content_stream(neu))
    # ungenutzte Schriften und Verläufe raus, damit die Lackform bei der Druckerei sauber durch die Prüfung geht
    pg.obj.Resources = pikepdf.Dictionary({k: v for k, v in pg.obj.Resources.items() if k in ('/ExtGState',)})
    # Seiten 2 bis 12 leer (weiß, ohne Lack)
    for p in src.pages[1:]:
        p.obj.Contents = src.make_stream(b'q 1 1 1 rg 0 0 858.96 612 re f Q')
        p.obj.Resources = pikepdf.Dictionary()
        if '/Annots' in p.obj:
            del p.obj['/Annots']
    src.save(BASIS + '_Lackform.pdf')
    return lack


def main():
    with tempfile.TemporaryDirectory() as ordner:
        overlay, reihe1, zeilen, luft = seite9_overlay(ordner)
        pdf = pikepdf.open(EIN)
        z10 = seite10(pdf)
        weg = seite9(pdf, overlay)
        pdf.save(BASIS + '_Druck.pdf')
    lack = lackform()
    print('Seite 10 getauscht:', z10)
    print(f'Seite 9: {weg} alte Operatoren entfernt, Reihe 1 bei {reihe1} mm, {zeilen} Zeilen, Luft {luft:.2f} mm')
    print('Lackform Seite 1: Höhenlinien', lack)


if __name__ == '__main__':
    main()
