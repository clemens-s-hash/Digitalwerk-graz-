"""Lunora-Broschüre 01 Friseur – v6.2, zunächst nur die Titelseite (A4 quer).

Gegenüber v6.1 (Feedback des Gründers vom 12.12.2026, nur zum Design der Linien):
- Jede Linie hat ihren eigenen Verlauf: Manche Linien zeigen Pflaume weiter nach rechts als
  andere. Das linke Sechstel (bis 49,5 mm) ist bei allen Linien reines Pflaume #4C2C33.
- Ziel des Verlaufs ist die Hintergrundfarbe #F1EDE6, nicht mehr Weiß: Spätestens ab dem rechten
  Viertel (222,75 mm) haben alle Linien genau die Farbe des Hintergrunds. Sichtbar sind sie dort
  im Druck nur durch den Glanz (partieller UV-Lack), die Fläche bleibt matt.
- Der Verlauf verteilt sich über die ganze Mitte (49,5 bis 222,75 mm) statt über ein Fünftel.
- Keine Linie hört mitten im Bild auf: Die vier Linien, die in der Vorlage im Schatten
  verschwinden, laufen zwischen ihren Nachbarn bis zum Rand weiter (muster_linien_v62.json).
- Verdickungen, Hintergrund, Texte, Lage und Schriftfarben wie v6.1.

Aufruf aus lunora/broschueren:
  python3 design/build_titel_v62.py            → Bildschirm, Druck (3 mm Beschnitt) und Lackform
  node design/render_quer.js <Name>            → je HTML ein PDF
"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from muster_linien import PFLAUME, topo_svg  # noqa: E402

HG = '#F1EDE6'          # Hintergrund wie Titel v5.8 (helle Kacheln)
SCHWARZ = '#0A0A0A'
GRAU = '#4A4846'
BASIS = 'Lunora_Broschuere_01_Friseur_v6.2_Titel'

CSS = '''
.titel{--bg:@HG@}
.topo{position:absolute;left:0;top:0;display:block}
.titelblock{position:absolute;left:143mm;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:2mm}
.titel h1{font:400 40pt/1 var(--serif);letter-spacing:.36em;margin-right:-.36em;color:@SCHWARZ@}
.titelregel{width:13mm;height:.3mm;background:@PFLAUME@;margin-top:7.5mm}
.einladung{position:absolute;right:20mm;bottom:19mm;text-align:right}
.einl-regel{width:9mm;height:.3mm;background:@PFLAUME@;margin:0 0 4.2mm auto}
.einladung p{font:italic 400 19pt/1.2 var(--serif);color:@GRAU@;letter-spacing:.005em}
'''.replace('@HG@', HG).replace('@SCHWARZ@', SCHWARZ).replace('@GRAU@', GRAU).replace('@PFLAUME@', PFLAUME)


def seite(B, art):
    if art == 'lack':
        svg = topo_svg(beschnitt=3, art='lack', stil='v62')
        return f'<section class="page titel" style="--bg:#FFFFFF">{svg}<div class="trim"></div></section>'
    svg = topo_svg(beschnitt=3, art='farbe', hg=HG, nur_endformat=(B == 0), stil='v62')
    return f'''<section class="page titel">{svg}<div class="trim">
  <div class="titelblock">
    <h1>LUNORA</h1>
    <div class="titelregel"></div>
  </div>
  <div class="einladung"><div class="einl-regel"></div><p>Deine persönliche Einladung</p></div>
</div></section>'''


def bauen():
    for name, B, art in ((BASIS, 0, 'farbe'), (BASIS + '_Druck', 3, 'farbe'), (BASIS + '_Lackform', 3, 'lack')):
        page_css = (f':root{{--b:{B}mm}}\n@page{{size:{297 + 2 * B}mm {210 + 2 * B}mm;margin:0}}\n'
                    f'html,body{{width:{297 + 2 * B}mm}}')
        doc = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<title>lunoracare – Deine persönliche Einladung · Friseur · Titel v6.2</title>
<link rel="stylesheet" href="quer.css">
<style>{page_css}{CSS}</style>
</head><body>
{seite(B, art)}
</body></html>'''
        ziel = os.path.join(HIER, name + '.html')
        with open(ziel, 'w', encoding='utf-8') as f:
            f.write(doc)
        print('geschrieben:', ziel)


if __name__ == '__main__':
    bauen()
