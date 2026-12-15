"""Nubo-Broschüren v11.8 (15.12.2026): Seite 8 und 9 mit exakt gleicher Hintergrundfarbe.

Auftrag des Gründers: „Seite 8 und Seite 9 sollen die exakt gleiche Hintergrundfarbe haben. Den Pflaumeton wie
ursprünglich besprochen, wie in den alten Dateien. Auf keinen Fall unterschiedlich sein.“

Bisher: Seite 8 deckend #3D2329 („Pflaume dunkel“, im Foto-JPEG gebacken, dekodiert #3D2229), Seite 9 ein
waagrechter Verlauf #3D2329 → #4C2C33 (Muster /P96, zum Außenrand heller).
Jetzt, in allen drei Varianten, sonst unverändert (Grundlage v11.7):
  - Seite 9: der Verlauf wird zur Fläche #3D2329 (alle Teilfunktionen des Pflaume-Verlaufs C0 = C1 = #3D2329).
  - Seite 8: über dem voll gedeckten Teil des Hintergrundbilds (ab x1 = 198 mm, Bildspalte 2374 von 3579) liegt
    dieselbe Farbe #3D2329 als Vektorfläche, direkt nach dem Bild und vor Text und Linien. So haben beide Seiten
    dieselbe Farbangabe statt Bild- gegen Vektorfarbe, auch nach der 4c-Umrechnung.
Danach: druck_cmyk_v118.py.

Aufruf aus lunora/broschueren/design:  python3 bearbeite_v118.py
"""
import os
import shutil

import pikepdf
from pikepdf import Operator

import bearbeite_v117 as v117
import format_v113 as f113

HIER = os.path.dirname(os.path.abspath(__file__))
NISCHEN = ['Beauty', 'Sport_Recovery', 'Hotels_Retreats']
EIN = 'Nubo_Broschuere_{}_v11.7_220x180'
AUS = 'Nubo_Broschuere_{}_v11.8_220x180'
PFLAUME = (0x3D, 0x23, 0x29)                 # „Pflaume dunkel“, Filterfarbe Seite 8
BILD_BREITE, AB_SPALTE = 3579, 2374          # ab hier deckt der Filter zu 100 % (x ≥ 198 mm)


def _pflaume():
    return [round(v / 255, 6) for v in PFLAUME]


def verlauf_flach(pdf, seite):
    """Alle Pflaume-Verläufe der Seite (auch in Formularen) zur Fläche #3D2329 machen."""
    farbe, n, gesehen = _pflaume(), 0, set()

    def ist_pflaume(c):
        return all(0x20 / 255 <= float(v) <= 0x50 / 255 for v in c)   # Pflaume-Bereich #3D2329 … #4C2C33

    def lauf(res):
        nonlocal n
        for _, pat in (res.get('/Pattern') or {}).items():
            sh = pat.get('/Shading')
            if sh is None or sh.objgen in gesehen and sh.objgen != (0, 0):
                continue
            gesehen.add(sh.objgen)
            f = sh.Function
            teile = list(f.Functions) if '/Functions' in f else [f]
            if all(ist_pflaume(t.C0) and ist_pflaume(t.C1) for t in teile):
                for t in teile:
                    t.C0, t.C1 = pikepdf.Array(farbe), pikepdf.Array(farbe)
                n += 1
        for _, x in (res.get('/XObject') or {}).items():
            if x.Subtype == pikepdf.Name.Form and x.objgen not in gesehen:
                gesehen.add(x.objgen)
                lauf(x.get('/Resources') or {})

    lauf(pdf.pages[seite - 1].Resources)
    return n


def flaeche_ueber_bild(pdf, seite):
    """Nach dem Hintergrundbild (3579 px breit) die deckende Fläche als Vektor in PFLAUME zeichnen."""
    x0 = AB_SPALTE / BILD_BREITE
    zusatz = [([], Operator('q')), (_pflaume(), Operator('rg')),
              ([x0, 0, 1 - x0, 1], Operator('re')), ([], Operator('f')), ([], Operator('Q'))]
    treffer, gesehen = 0, set()

    def bearbeite(besitzer, res, schreiben):
        nonlocal treffer
        neu, geaendert = [], False
        for operands, op in pikepdf.parse_content_stream(besitzer):
            neu.append((operands, op))
            if str(op) == 'Do':
                x = res.XObject[str(operands[0])]
                if x.Subtype == pikepdf.Name.Image and int(x.Width) == BILD_BREITE:
                    neu.extend(zusatz)
                    treffer += 1
                    geaendert = True
                elif x.Subtype == pikepdf.Name.Form and x.objgen not in gesehen:
                    gesehen.add(x.objgen)
                    bearbeite(x, x.get('/Resources') or res, lambda daten, x=x: x.write(daten))
        if geaendert:
            schreiben(pikepdf.unparse_content_stream(neu))

    pg = pdf.pages[seite - 1]
    bearbeite(pg.obj, pg.Resources, lambda daten: setattr(pg.obj, 'Contents', pdf.make_stream(daten)))
    return treffer


def main():
    for n in NISCHEN:
        ein, aus = os.path.join(HIER, EIN.format(n)), os.path.join(HIER, AUS.format(n))
        pdf = pikepdf.open(ein + '_Druck.pdf')
        v = verlauf_flach(pdf, 9)
        f = flaeche_ueber_bild(pdf, 8)
        assert v >= 1 and f == 1, (n, v, f)
        print(AUS.format(n), '| Seite 9 Verläufe flach:', v, '| Seite 8 Fläche über Bild:', f)
        pdf.save(aus + '_Druck.pdf')
        shutil.copyfile(ein + '_Lackform.pdf', aus + '_Lackform.pdf')
        f113.vorschau(aus + '_Druck.pdf', aus + '_Vorschau.png')
        v117.ansicht(aus + '_Druck.pdf', aus + '_Ansicht.pdf', f'Nubo Broschüre {n.replace("_", " & ")} v11.8 – Ansicht')


if __name__ == '__main__':
    main()
