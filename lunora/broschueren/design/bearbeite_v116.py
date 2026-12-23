"""Nubo-Broschüren v11.6 (14.12.2026): Beauty mit transparenterem Filter über den echten Fotos.

Grundlage ist die v11.5 (220 × 180 mm, RGB, neuer QR-Code). In Beauty werden nur die gebackenen
Hintergrundbilder der Seiten 4, 6 und 8 durch die Fassung aus filterbilder_v116.py ersetzt (gleiche Fotos und
Ausschnitte, Filter am linken Rand weniger deckend). Sport und Hotels sind inhaltlich gleich wie v11.5 und
werden nur als v11.6 kopiert, damit alle drei Druckdateien dieselbe Versionsnummer tragen.
Lackform unverändert (Kopie). Danach: druck_cmyk_v116.py (4c, PSO Coated v3, Pflaume wie im Original).

Aufruf aus lunora/broschueren/design:  python3 bearbeite_v116.py
"""
import os
import shutil

import pikepdf

import bearbeite_v115 as v115
import filterbilder_v116 as bilder
import format_v113 as f113

HIER = os.path.dirname(os.path.abspath(__file__))
EIN = 'Nubo_Broschuere_{}_v11.5_220x180'
AUS = 'Nubo_Broschuere_{}_v11.6_220x180'
BILDER_JE_NISCHE = {'Beauty': {4: 'b4', 6: 'b6', 8: 'b8'}}


def main():
    v115.bilder = bilder                      # Bildtausch aus v11.5 mit den neuen Filtern
    for n in v115.NISCHEN:
        ein, aus = os.path.join(HIER, EIN.format(n)), os.path.join(HIER, AUS.format(n))
        print(AUS.format(n))
        if n in BILDER_JE_NISCHE:
            pdf = pikepdf.open(ein + '_Druck.pdf')
            v115.bilder_tauschen(pdf, BILDER_JE_NISCHE[n])
            pdf.save(aus + '_Druck.pdf')
        else:
            shutil.copyfile(ein + '_Druck.pdf', aus + '_Druck.pdf')
        shutil.copyfile(ein + '_Lackform.pdf', aus + '_Lackform.pdf')
        f113.vorschau(aus + '_Druck.pdf', aus + '_Vorschau.png')


if __name__ == '__main__':
    main()
