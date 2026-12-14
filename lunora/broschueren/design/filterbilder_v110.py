"""Nischen v11.0 (14.12.2026): Hintergrundbilder der Seiten 4, 6 und 8 für die Broschüren
„Sport und Recovery“ und „Hotels und Retreats“.

Auftrag des Gründers: Design der v10.5 1:1 übernehmen, nur die Hintergrundbilder, die auf den Seiten 4, 6 und 8
leicht zu sehen sind, an die Nische anpassen.
  Sport und Recovery   Seite 4 Pilates-Studio, Seite 6 Kältekammer, Seite 8 Rotlichtliege
  Hotels und Retreats  Seite 4 Hotel-Spa, Seite 6 Ausblick aus einer Hotelvilla auf Bali,
                       Seite 8 Outdoor-Spa in den Alpen im Winter

Filter, Verlauf, Weichzeichnung und Farben sind genau die der v10.5 (filterbilder_v70.py):
  Seite 4 = v7.0-Seite 2  #EAE1D8, a0 0,82
  Seite 6 = v7.0-Seite 4  #EBE2D9, a0 0,82
  Seite 8 = v7.0-Seite 6  #3D2329, a0 0,86
Nur Bild, Bildausschnitt und Lage (pos) sind je Motiv gewählt, damit das Motiv im sichtbaren linken Teil liegt.

Bilder: Higgsfield, Modell gpt_image_2_6, Qualität high, 4k, Format 3:4, je Motiv zwei Varianten, die bessere
ist gewählt (Prompts unten). KI-Bilder: vor Druck oder Veröffentlichung kennzeichnen.

Aufruf aus lunora/broschueren:  python3 design/filterbilder_v110.py
Ergebnis: design/img_raum/filter_v110/{sr4,sr6,sr8,h4,h6,h8}_druck.jpg (303 × 216 mm, 300 ppi)
"""
import os

import filterbilder_v70 as f70

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, 'img_raum', 'filter_v110')

FILTER = {   # Seite der Broschüre → Filter der v10.5
    4: dict(farbe=(0xEA, 0xE1, 0xD8), a0=0.82, m0=0.45, x1=198, foto_bis=204, weich=5, weich_ab=0.30),
    6: dict(farbe=(0xEB, 0xE2, 0xD9), a0=0.82, m0=0.45, x1=198, foto_bis=204, weich=5, weich_ab=0.30),
    8: dict(farbe=(0x3D, 0x23, 0x29), a0=0.86, m0=0.45, x1=198, foto_bis=204, weich=5, weich_ab=0.30),
}

BILDER = {   # Schlüssel: (Seite, Bild in img_raum, Lage im Bild, optional Ausschnitt)
    'sr4': dict(seite=4, bild='sr4_pilates_v110.jpg', pos=(0.5, 0.75), ausschnitt=(0.22, 0.15, 1, 1)),
    'sr6': dict(seite=6, bild='sr6_kaelte_v110.jpg', pos=(0.5, 0.55)),
    'sr8': dict(seite=8, bild='sr8_rotlicht_v110.jpg', pos=(0.5, 0.60)),
    'h4': dict(seite=4, bild='h4_spa_v110.jpg', pos=(0.5, 0.70), ausschnitt=(0.25, 0.15, 1, 1)),
    'h6': dict(seite=6, bild='h6_bali_v110.jpg', pos=(0.5, 0.45)),
    'h8': dict(seite=8, bild='h8_alpen_v110.jpg', pos=(0.5, 0.60), ausschnitt=(0.15, 0, 1, 1)),
}

STIL = ('Real photograph, not a render: {}. Realistic muted colours, true-to-life materials, fine grain. '
        'No people, no text, no logos.')
PROMPTS = {  # gekürzt auf den Kern; voller Wortlaut im Sitzungsprotokoll vom 14.12.2026
    'sr4': 'an empty boutique Pilates studio on the first floor of an old Viennese city building, morning; three '
           'light maple reformers with cream carriages on pale oak herringbone parquet, tall old windows with sheer '
           'linen curtains, stucco cornice, ladder barrel, rolled mats, towels on an oak bench',
    'sr6': 'a calm premium recovery studio with a modern walk-in whole-body cryotherapy cabin (brushed steel, matte '
           'white, frosted glass door, faint cool mist, blank dark control panel); limewashed beige walls, light oak '
           'floor, oak bench with white towels and slippers, waffle robe on a hook',
    'sr8': 'a dimly lit treatment room in a premium recovery studio with a modern clamshell full-body red light '
           'therapy bed, dense rows of red LEDs; dark aubergine-brown plaster walls, dark oak floor, round side table '
           'with towel, glass of water and protective goggles',
    'h4': 'the indoor spa of a luxury hotel, late afternoon; calm indoor pool with a warm beige stone rim, two '
          'lounge beds with cream cushions and towels, teak side table with a carafe, travertine walls, oak slat '
          'ceiling with indirect light, tall windows to a green garden, candles on a stone ledge',
    'h6': 'the view from a luxury hotel villa in Bali, early morning; daybed with cream linen cushions on a dark '
          'teak floor under a thatched alang-alang roof, carved wooden column, private infinity pool, jungle valley '
          'with palms, morning mist and rice terraces',
    'h8': 'the heated outdoor infinity pool of a luxury alpine hotel in winter at blue hour; steam over the softly '
          'lit water, snow on the stone deck and two wooden loungers, warm windows in a larch wood facade, '
          'snow-covered mountains and fir forests',
}
EINSTELLUNGEN = dict(model='gpt_image_2_6', quality='high', resolution='4k', aspect_ratio='3:4')


def backen(schluessel, beschnitt=3, ppi=300):
    b = BILDER[schluessel]
    p = dict(FILTER[b['seite']], bild=b['bild'], pos=b['pos'])
    if 'ausschnitt' in b:
        p['ausschnitt'] = b['ausschnitt']
    f70.SEITEN[schluessel] = p
    return f70.backen(schluessel, beschnitt, ppi)


def alle():
    os.makedirs(ZIEL, exist_ok=True)
    for k in BILDER:
        pfad = os.path.join(ZIEL, f'{k}_druck.jpg')
        backen(k).save(pfad, quality=92, subsampling=0, dpi=(300, 300), optimize=True)
        print('geschrieben:', os.path.relpath(pfad, HIER))


if __name__ == '__main__':
    alle()
