"""Beauty v11.6 (14.12.2026): Farbfilter über den echten Fotos etwas transparenter.

Auftrag des Gründers: „Mach den Farbfilter über die neuen Bilder der Beauty-Broschüre auch etwas transparenter,
sodass man etwas besser erkennen kann, was es im Hintergrund ist.“

Gleiche Fotos, Ausschnitte und Lagen wie v11.5 (filterbilder_v115.py). Nur die Deckkraft des Filters am linken
Rand (a0) ist kleiner; der Verlauf nach rechts bleibt, ab x1 = 198 mm deckt die Seitenfarbe wie bisher voll,
die Textspalten liegen also weiter auf ruhigem Grund.
  Seite 4 und 6  a0 0,82 → 0,64   (Foto am linken Rand zu 36 % statt 18 % sichtbar)
  Seite 8        a0 0,86 → 0,72   (28 % statt 14 %, Pflaume)
Die Hintergrundbilder der anderen Nischen bleiben unverändert.

Aufruf aus lunora/broschueren/design:  python3 filterbilder_v116.py
Ergebnis: img_raum/filter_v116/{b4,b6,b8}_druck.jpg (303 × 216 mm, 300 ppi)
"""
import os

import filterbilder_v70 as f70
import filterbilder_v115 as v115

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, 'img_raum', 'filter_v116')

A0 = {4: 0.64, 6: 0.64, 8: 0.72}
FILTER = {s: dict(v115.FILTER[s], a0=A0[s]) for s in A0}
BILDER = v115.BILDER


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
