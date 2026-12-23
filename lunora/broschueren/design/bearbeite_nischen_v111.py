"""Nubo-Broschüren v11.1 (14.12.2026): neues Hintergrundbild auf Seite 8 in zwei Nischen.

Auftrag des Gründers: Auf der Pflaumen-Seite (Seite 8) der Hotel-Broschüre das Alpenresort aus seiner Vorlage zeigen,
in der Sport-und-Recovery-Broschüre eine Rotlichtliege im Design der Trendliege aus seiner Vorlage, ohne Logos.

Grundlage ist die fertige Druck-PDF v11.0 der jeweiligen Nische. Getauscht wird nur der Bildstrom /X82 auf Seite 8,
also das voll gebackene Hintergrundbild (Foto + Pflaumen-Filter, 3579 × 2551 px, 300 ppi). Texte, Linien, Schriften,
Seitengröße und alle anderen Seiten bleiben Byte für Byte im Inhalt gleich.
  Sport und Recovery   v11.0 → v11.1   Seite 8: sr8 → sr8b (Rotlichtliege nach Vorlage)
  Hotels und Retreats  v11.0 → v11.1   Seite 8: h8 → h8b (Alpenresort mit rundem Pool nach Vorlage)
  Beauty bleibt v11.0.
Lackform: nur Seite 1, unverändert → Kopie der v11.0-Lackform.

Aufruf aus lunora/broschueren:  python3 design/bearbeite_nischen_v111.py
"""
import io
import os
import shutil

import pikepdf

import bearbeite_nischen_v110 as v110
import filterbilder_v111 as bilder

HIER = os.path.dirname(os.path.abspath(__file__))

NISCHEN = [   # (Quelle v11.0, Ziel v11.1, {Seite: Bildschlüssel})
    ('Nubo_Broschuere_Sport_Recovery_v11.0', 'Nubo_Broschuere_Sport_Recovery_v11.1', {8: 'sr8b'}),
    ('Nubo_Broschuere_Hotels_Retreats_v11.0', 'Nubo_Broschuere_Hotels_Retreats_v11.1', {8: 'h8b'}),
]


def bauen(quelle, ziel, bildschluessel):
    pdf = pikepdf.open(os.path.join(HIER, quelle + '_Druck.pdf'))
    for seite, key in bildschluessel.items():
        x = pdf.pages[seite - 1].Resources.XObject[v110.BILDSEITEN[seite]]
        im = bilder.backen(key)
        assert im.size == (int(x.Width), int(x.Height)), (im.size, x.Width, x.Height)
        buf = io.BytesIO()
        im.save(buf, 'JPEG', quality=92, subsampling=0, dpi=(300, 300), optimize=True)
        x.write(buf.getvalue(), filter=pikepdf.Name.DCTDecode)
        print(f'{ziel}: Seite {seite} ← {key} ({bilder.BILDER[key]["bild"]})')
    pdf.save(os.path.join(HIER, ziel + '_Druck.pdf'))


def main():
    for quelle, ziel, bs in NISCHEN:
        bauen(quelle, ziel, bs)
        shutil.copyfile(os.path.join(HIER, quelle + '_Lackform.pdf'), os.path.join(HIER, ziel + '_Lackform.pdf'))
        v110.vorschau(os.path.join(HIER, ziel + '_Druck.pdf'), os.path.join(HIER, ziel + '_Vorschau.png'))


if __name__ == '__main__':
    main()
