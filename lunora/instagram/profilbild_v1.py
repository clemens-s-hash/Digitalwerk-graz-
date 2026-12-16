"""Nubo Instagram-Profilbild v1 (16.12.): wie das Cover der Broschüre, als Quadrat für den runden Profilkreis.

Auftrag: „im Prinzip gleich wie das Cover. Der Name Nubo etwas mehr in die Mitte, damit das Liniendesign im
Hintergrund auch am Profilbild gut zu sehen ist. Strich unter dem Namen entfernen, nur der Name frei,
Schriftzug etwas größer.“

- Quelle: Seite 1 der `Nubo_Broschuere_Beauty_v11.8_220x180_Druck.pdf` (Cover, für alle drei Nischen gleich).
  Höhenlinien, Farben und Grund (#EEE8E2) bleiben unverändert, als Vektor gerechnet.
- Entfernt: der kurze Strich unter dem Namen, der Strich über der Einladungszeile und die Einladungszeile.
- Name „nubo“ in derselben Schrift (Inter Tight SemiBold, #0A0A0A, gleiche Buchstabenabstände) mittig im
  Bild, 40 % der Bildbreite. Er steht in einer ruhigen Lücke zwischen den Linien; keine Linie berührt ihn.
- Ausschnitt näher am Linienfeld (210 × 210 pt des Covers), damit die Linien auch im kleinen Kreis
  (ca. 110 px) sichtbar bleiben.

Ausgabe: `Nubo_Instagram_Profilbild_v1.png` (1080 × 1080, sRGB) und `…_Vorschau.png` (Kreis groß und klein).
Aufruf: python3 profilbild_v1.py
"""
import os

import fitz
import pikepdf
from PIL import Image, ImageDraw

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(HIER, '..', 'broschueren', 'design', 'Nubo_Broschuere_Beauty_v11.8_220x180_Druck.pdf')
NAME = 'Nubo_Instagram_Profilbild_v1'
PX = 1080
GRUND = (0.9333, 0.9098, 0.8863)            # #EEE8E2 wie im Cover
SCHRIFT = (0.0392, 0.0392, 0.0392)         # #0A0A0A wie im Cover
# Ausschnitt in pt (Ursprung oben links der Coverseite inkl. Beschnitt), Name relativ zum Ausschnitt
SEITE, OBEN, LINKS = 210.0, 185.0, 0.0
NAME_BREITE, NAME_X = 0.40, 0.52           # Tintenbreite und Mitte des Namens, Anteil der Bildbreite
GLYPHEN = ('00b7', '00d4', '008b', '00bb')  # n u b o im eingebetteten Inter Tight SemiBold
VORSCHUB = (33.345825, 33.166153, 34.094452)  # Abstände wie im Cover (bei Größe 61.33)
TINTE = (2.143, 0.735, 0.033)              # Tintenbreite, Oberlänge, Vorsprung des n, je × Schriftgröße


def ohne_schrift(pdf):
    """Name, beide Striche und die Einladungszeile aus der Textebene /T0 entfernen."""
    t0 = pdf.pages[0].resources.XObject['/T0']
    ops = pikepdf.parse_content_stream(t0)
    i = next(k for k, (o, op) in enumerate(ops) if str(op) == 're' and len(o) == 4
             and abs(float(o[3]) - 0.75) < 0.01 and abs(float(o[2]) - 36.746094) < 0.01)
    assert [str(ops[i + k][1]) for k in range(4)] == ['re', 'f', 're', 'f'], 'Striche nicht gefunden'
    ops = ops[:i] + ops[i + 4:]
    neu, im_text, bloecke = [], False, 0
    for o, op in ops:
        if str(op) == 'BT':
            im_text = True
            bloecke += 1
        if not im_text:
            neu.append((o, op))
        if str(op) == 'ET':
            im_text = False
    assert bloecke == 2, 'erwartet: Name und Einladungszeile'
    font = t0.Resources.Font['/F24']
    t0.write(pikepdf.unparse_content_stream(neu))
    return font


def bauen():
    pdf = pikepdf.open(QUELLE)
    for i in range(len(pdf.pages) - 1, 0, -1):
        del pdf.pages[i]
    font = ohne_schrift(pdf)
    p = pdf.pages[0]
    h = float(p.MediaBox[3])
    x0, x1 = LINKS, LINKS + SEITE
    y1, y0 = h - OBEN, h - OBEN - SEITE
    breite = NAME_BREITE * SEITE
    groesse = breite / TINTE[0]
    mitte_x, mitte_y = x0 + NAME_X * SEITE, y0 + SEITE / 2
    ox = mitte_x - breite / 2 - TINTE[2] * groesse
    grundlinie = mitte_y - TINTE[1] * groesse / 2
    k = groesse / 61.33
    text = b'q %.4f %.4f %.4f rg BT /FN %.4f Tf %.4f %.4f Td ' % (*SCHRIFT, groesse, ox, grundlinie)
    for i, g in enumerate(GLYPHEN):
        text += b'<' + g.encode() + b'> Tj '
        if i < 3:
            text += b'%.4f 0 Td ' % (VORSCHUB[i] * k)
    text += b'ET Q'
    vorne = pikepdf.Stream(pdf, b'q %.4f %.4f %.4f rg %.2f %.2f %.2f %.2f re f Q' % (
        *GRUND, x0 - 20, y0 - 20, SEITE + 40, SEITE + 40))
    c = p.obj.Contents
    p.obj.Contents = pikepdf.Array([vorne] + (list(c) if isinstance(c, pikepdf.Array) else [c])
                                   + [pikepdf.Stream(pdf, text)])
    p.resources.Font = pikepdf.Dictionary(FN=font)
    for key in ('/CropBox', '/TrimBox', '/BleedBox', '/ArtBox'):
        if key in p.obj:
            del p.obj[key]
    p.obj.MediaBox = pikepdf.Array([x0, y0, x1, y1])
    zwischen = os.path.join(HIER, f'.{NAME}.pdf')
    pdf.save(zwischen)
    try:
        doc = fitz.open(zwischen)
        z = PX / SEITE
        pm = doc[0].get_pixmap(matrix=fitz.Matrix(z, z))
        bild = Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
        doc.close()
    finally:
        os.remove(zwischen)
    assert bild.size == (PX, PX), bild.size
    bild.save(os.path.join(HIER, f'{NAME}.png'), optimize=True)
    return bild


def vorschau(bild):
    """So sieht es im runden Profilkreis aus: groß, 110 px (Profil) und 40 px (Kommentare)."""
    flaeche = Image.new('RGB', (1200, 600), (255, 255, 255))
    x = 40
    for d in (520, 110, 40):
        maske = Image.new('L', (d * 4, d * 4), 0)
        ImageDraw.Draw(maske).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
        maske = maske.resize((d, d), Image.LANCZOS)
        flaeche.paste(bild.resize((d, d), Image.LANCZOS), (x, (600 - d) // 2), maske)
        x += d + 80
    flaeche.save(os.path.join(HIER, f'{NAME}_Vorschau.png'), optimize=True)


if __name__ == '__main__':
    vorschau(bauen())
    print('fertig', NAME)
