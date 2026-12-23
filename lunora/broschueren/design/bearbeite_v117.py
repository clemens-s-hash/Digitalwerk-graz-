"""Nubo-Broschüren v11.7 (15.12.2026): QR-Code führt auf nubobalance.com/partner.

Auftrag des Gründers: „Der QR-Code leitet an nobocare.com weiter. Der QR-Code soll an nobobalance.com/Partner
weiterleiten. Ich habe ihn gerade mit meinem Handy gescannt.“

Gleicher Aufbau wie v11.5/v11.6 (bearbeite_v115.py), nur mit neuem Ziel:
  - Inhalt https://nubobalance.com/partner (Pfad klein wie bisher), Fehlerkorrektur H, Byte-Modus, Version 4
    (33 × 33 Module) wie zuvor: Größe, Pflaume auf Weiß, runde Augen, Punkte und Logo bleiben gleich.
  - Grundlage ist die v11.3 (alter QR im Raster 0…29), damit der Tausch wie in v11.5 greift; Beauty bekommt
    dabei die Hintergrundbilder aus filterbilder_v116.py (leichter Filter), Sport und Hotels bleiben wie v11.6.
  - Zusätzlich die leichte Ansicht-PDF je Variante (RGB, Endformat, 160 dpi) zum Öffnen in der Vorschau.
Danach: druck_cmyk_v117.py (4c, PSO Coated v3, Pflaume wie im Original).

Aufruf aus lunora/broschueren/design:  python3 bearbeite_v117.py
"""
import io
import os
import shutil

import fitz
import pikepdf
from PIL import Image

import bearbeite_v115 as v115
import filterbilder_v116 as bilder
import format_v113 as f113

HIER = os.path.dirname(os.path.abspath(__file__))
EIN = 'Nubo_Broschuere_{}_v11.3_220x180'
AUS = 'Nubo_Broschuere_{}_v11.7_220x180'
ZIEL_URL = 'https://nubobalance.com/partner'
ANSICHT_DPI = 160


def ansicht(druck, ziel, titel):
    """Leichte RGB-Ansicht im Endformat (TrimBox), Links bleiben erhalten."""
    src, out = fitz.open(druck), fitz.open()
    for pg in src:
        tb = pg.trimbox
        pix = pg.get_pixmap(dpi=ANSICHT_DPI, clip=tb)
        b = io.BytesIO()
        Image.frombytes('RGB', (pix.width, pix.height), pix.samples).save(b, 'JPEG', quality=86, optimize=True, progressive=True)
        neu = out.new_page(width=tb.width, height=tb.height)
        neu.insert_image(neu.rect, stream=b.getvalue())
        for l in pg.get_links():
            if l.get('uri'):
                neu.insert_link({'kind': fitz.LINK_URI, 'from': fitz.Rect(l['from']) - (tb.x0, tb.y0, tb.x0, tb.y0), 'uri': l['uri']})
    out.set_metadata({'title': titel})
    out.save(ziel, garbage=4, deflate=True)


def main():
    v115.ZIEL_URL = ZIEL_URL
    v115.bilder = bilder
    qr = v115.qr_matrix()
    assert qr[0] == 4, qr[0]
    for n in v115.NISCHEN:
        ein, aus = os.path.join(HIER, EIN.format(n)), os.path.join(HIER, AUS.format(n))
        print(AUS.format(n))
        pdf = pikepdf.open(ein + '_Druck.pdf')
        v115.bilder_tauschen(pdf, v115.BILDER_JE_NISCHE.get(n, {}))
        print('  QR:', v115.qr_tauschen(pdf, qr))
        pdf.save(aus + '_Druck.pdf')
        shutil.copyfile(ein + '_Lackform.pdf', aus + '_Lackform.pdf')
        f113.vorschau(aus + '_Druck.pdf', aus + '_Vorschau.png')
        ansicht(aus + '_Druck.pdf', aus + '_Ansicht.pdf', f'Nubo Broschüre {n.replace("_", " & ")} v11.7 – Ansicht')


if __name__ == '__main__':
    main()
