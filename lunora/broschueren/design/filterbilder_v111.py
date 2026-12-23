"""Nischen v11.1 (14.12.2026): neues Hintergrundbild für Seite 8 (Pflaume) in zwei Nischen.

Auftrag des Gründers:
  Hotels und Retreats  Seite 8: das Alpenresort aus seiner Vorlage (Instagram-Screenshot) oder eine sehr ähnliche
                       Szene: luxuriöses Hotel, viele Berge, Pool, möglichst nah an der Vorlage.
  Sport und Recovery   Seite 8: eine Rotlichtliege, die 1:1 wie die Trendliege aus seiner zweiten Vorlage aussieht,
                       aber ohne die Logos des Herstellers.

Vorgehen: Beide Screenshots wurden beschnitten, Schrift, Symbole und Logos wurden entfernt. Danach dienten sie bei
Higgsfield als Bildreferenz (gpt_image_2_6, high, 4k, 3:4). Die Bilder sind neu erzeugt und keine Pixelkopie.
Hotel: 2 Varianten, gewählt ist Variante 2 (am nächsten an der Vorlage). Liege: 3 Varianten, gewählt ist
Variante 2: gleiches Design wie die Vorlage, LEDs rot, Sockel ohne Logo und ohne Schrift. Die Liege steht dort kleiner
und weiter links, so ist sie unter dem Filter ganz zu sehen.

Auf Seite 8 ist das Foto nur im linken Drittel der Seite zu sehen. Deshalb gibt es diese Ausschnitte:
  Hotel  links 30 % weg, damit Hotel, runder Pool und Berge alle im sichtbaren Teil liegen.
  Liege  oben 10 % und rechts 10 % weg, damit die Liege etwas größer wird.

Filter, Verlauf, Weichzeichnung und Farbe sind unverändert die der Seite 8 aus der v10.5/v11.0
(#3D2329, a0 0,86). Alle übrigen Bilder kommen unverändert aus filterbilder_v110.py.
KI-Bilder: vor Druck oder Veröffentlichung kennzeichnen.

Aufruf aus lunora/broschueren:  python3 design/filterbilder_v111.py
Ergebnis: design/img_raum/filter_v111/{sr8b,h8b}_druck.jpg (303 × 216 mm, 300 ppi)
"""
import os

import filterbilder_v70 as f70
import filterbilder_v110 as v110

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, 'img_raum', 'filter_v111')

FILTER = v110.FILTER

NEU = {
    'sr8b': dict(seite=8, bild='sr8_rotlicht_v111.jpg', pos=(0.5, 0.50), ausschnitt=(0, 0.10, 0.90, 1)),
    'h8b': dict(seite=8, bild='h8_alpen_v111.jpg', pos=(0.5, 0.30), ausschnitt=(0.30, 0, 1, 1)),
}
BILDER = dict(v110.BILDER, **NEU)

PROMPTS = {  # Kern der gewählten Prompts; Referenz jeweils die bereinigte Vorlage des Gründers
    'sr8b': 'Real photograph. The exact light therapy bed from the reference image, reproduced as faithfully as '
            'possible in shape and materials: off-white matte base with a zigzag lounger top line, thick transparent '
            'acrylic lying surface with engraved concentric oval rings and glowing edges, one square white support '
            'column, large wide V-shaped gull-wing canopy with a perforated LED underside. Red light therapy mode. '
            'Remove every logo and every letter. Bed in the left half of the frame. Dark penthouse, city lights.',
    'h8b': 'Real photograph, high-end hotel photography. A luxurious modern alpine resort in Salzburg, very close to '
           'the reference image: contemporary multi-storey hotel with glass, warm wood and stone on the left, '
           'terraces with white loungers; a large round infinity pool cantilevered over a snowy cliff edge; a wide '
           'panorama of snow-covered Alps; snowy rocks and fir trees below; sunset, pink and orange sky.',
}
EINSTELLUNGEN = v110.EINSTELLUNGEN


def backen(schluessel, beschnitt=3, ppi=300):
    b = BILDER[schluessel]
    p = dict(FILTER[b['seite']], bild=b['bild'], pos=b['pos'])
    if 'ausschnitt' in b:
        p['ausschnitt'] = b['ausschnitt']
    f70.SEITEN[schluessel] = p
    return f70.backen(schluessel, beschnitt, ppi)


def alle():
    os.makedirs(ZIEL, exist_ok=True)
    for k in NEU:
        pfad = os.path.join(ZIEL, f'{k}_druck.jpg')
        backen(k).save(pfad, quality=92, subsampling=0, dpi=(300, 300), optimize=True)
        print('geschrieben:', os.path.relpath(pfad, HIER))


if __name__ == '__main__':
    alle()
