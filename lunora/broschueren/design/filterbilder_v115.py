"""Beauty v11.5 (14.12.2026): echte Fotos des Gründers als Hintergrundbilder auf Seite 4, 6 und 8.

Auftrag des Gründers: „Verwende auf Seite 4 Bild 3. Auf Seite 6 das zweite Bild, Fokus auf das Lasergerät. Und auf
Seite 8 das Bild 1, das ich eingefügt habe. Diese Bilder sind frei verwendbar, ohne Lizenz. Füge sie unverändert ein.“
  Seite 4  b4_hydrafacial_v115.jpg  (Bild 3: Gesichtsbehandlung, Gerät auf dem Wagen)
  Seite 6  b6_laser_v115.jpg        (Bild 2: Lasergerät auf der Haut)
  Seite 8  b8_maske_v115.jpg        (Bild 1: Schale mit Goldmaske unter der Lupenleuchte)

Die Fotos liegen Byte für Byte so in img_raum, wie der Gründer sie geschickt hat (sRGB). Kein Retusch, keine KI.
Gewählt sind nur Ausschnitt und Lage, damit das Motiv im sichtbaren linken Teil der Seite liegt; auf Seite 6
liegt das Lasergerät mit Kopf und Hautkontakt dort. Filter, Verlauf, Weichzeichnung und Farbe sind unverändert
die der bisherigen Seiten 4, 6 und 8 (filterbilder_v110.FILTER = v10.5).

Aufruf aus lunora/broschueren:  python3 design/filterbilder_v115.py
Ergebnis: design/img_raum/filter_v115/{b4,b6,b8}_druck.jpg (303 × 216 mm, 300 ppi)
"""
import os

import filterbilder_v70 as f70
import filterbilder_v110 as v110

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, 'img_raum', 'filter_v115')

FILTER = v110.FILTER

BILDER = {   # Schlüssel: (Seite, Bild in img_raum, Lage im Bild, optional Ausschnitt links/oben/rechts/unten)
    'b4': dict(seite=4, bild='b4_hydrafacial_v115.jpg', pos=(0.5, 0.55), ausschnitt=(0.12, 0, 1, 1)),
    'b6': dict(seite=6, bild='b6_laser_v115.jpg', pos=(0.5, 0.45), ausschnitt=(0.18, 0, 1, 1)),
    'b8': dict(seite=8, bild='b8_maske_v115.jpg', pos=(0.5, 0.62)),
}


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
