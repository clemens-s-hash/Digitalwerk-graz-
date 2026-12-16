"""Nubo Instagram-Profilbild v2 (16.12.): wie v1, aber mit deutlicherem Farbverlauf auf den Linien.

Auftrag: „Mach den Farbverlauf auf den Linien etwas deutlicher, sodass sie nicht so stark zu sehen sind,
gleich wie am Cover.“

- Ausschnitt, Name, Schrift, Grund und Linienform bleiben exakt wie in v1.
- Am Cover laufen die Linien von links Pflaume nach rechts in den Grund aus (bei ca. 300 pt Seitenbreite).
  Der v1-Ausschnitt (210 pt) zeigte davon nur den dunklen Anfang. In v2 läuft derselbe Verlauf über das
  Quadrat: links Pflaume wie am Cover, zur Mitte hin heller, am rechten Rand fast im Grund.
- Umsetzung: Jede Linie behält ihren Verlauf aus dem Cover; die Seitenposition wird für die Farbe um
  VERLAUF gestreckt (gleiches Verhältnis dunkel → hell wie im Cover, nur auf die Quadratbreite verdichtet).
  Der Name bleibt unverändert #0A0A0A.

Ausgabe: `Nubo_Instagram_Profilbild_v2.png` (1080 × 1080, sRGB) und `…_Vorschau.png`.
Aufruf: python3 profilbild_v2.py
"""
import os

import fitz
import numpy as np
import pikepdf
from PIL import Image

import profilbild_v1 as v1

NAME = 'Nubo_Instagram_Profilbild_v2'
# Verlauf der Coverlinien in Seiten-pt: ab DUNKEL_BIS beginnt er, bei HELL_AB ist er im Grund (Mittel der
# Linien, die am linken Rand beginnen: P6, P18, P19, P21, P22)
DUNKEL_BIS, HELL_AB = 18.0, 315.0
VERLAUF = 1.6    # Streckung der Farbposition; 1.0 = v1


def _seite(mit_name):
    """Coverseite 1 als Quadrat-PDF, wie v1; ohne Name nur Grund und Linien."""
    pdf = pikepdf.open(v1.QUELLE)
    for i in range(len(pdf.pages) - 1, 0, -1):
        del pdf.pages[i]
    font = v1.ohne_schrift(pdf)
    p = pdf.pages[0]
    h = float(p.MediaBox[3])
    x0, x1 = v1.LINKS, v1.LINKS + v1.SEITE
    y1, y0 = h - v1.OBEN, h - v1.OBEN - v1.SEITE
    breite = v1.NAME_BREITE * v1.SEITE
    groesse = breite / v1.TINTE[0]
    mitte_x, mitte_y = x0 + v1.NAME_X * v1.SEITE, y0 + v1.SEITE / 2
    ox = mitte_x - breite / 2 - v1.TINTE[2] * groesse
    grundlinie = mitte_y - v1.TINTE[1] * groesse / 2
    k = groesse / 61.33
    text = b'q %.4f %.4f %.4f rg BT /FN %.4f Tf %.4f %.4f Td ' % (*v1.SCHRIFT, groesse, ox, grundlinie)
    for i, g in enumerate(v1.GLYPHEN):
        text += b'<' + g.encode() + b'> Tj '
        if i < 3:
            text += b'%.4f 0 Td ' % (v1.VORSCHUB[i] * k)
    text += b'ET Q'
    vorne = pikepdf.Stream(pdf, b'q %.4f %.4f %.4f rg %.2f %.2f %.2f %.2f re f Q' % (
        *v1.GRUND, x0 - 20, y0 - 20, v1.SEITE + 40, v1.SEITE + 40))
    c = p.obj.Contents
    inhalt = [vorne] + (list(c) if isinstance(c, pikepdf.Array) else [c])
    if mit_name:
        inhalt.append(pikepdf.Stream(pdf, text))
    p.obj.Contents = pikepdf.Array(inhalt)
    p.resources.Font = pikepdf.Dictionary(FN=font)
    for key in ('/CropBox', '/TrimBox', '/BleedBox', '/ArtBox'):
        if key in p.obj:
            del p.obj[key]
    p.obj.MediaBox = pikepdf.Array([x0, y0, x1, y1])
    zwischen = os.path.join(v1.HIER, f'.{NAME}_{int(mit_name)}.pdf')
    pdf.save(zwischen)
    try:
        doc = fitz.open(zwischen)
        z = v1.PX / v1.SEITE
        pm = doc[0].get_pixmap(matrix=fitz.Matrix(z, z))
        a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, 3).astype(np.float64)
        doc.close()
    finally:
        os.remove(zwischen)
    assert a.shape[:2] == (v1.PX, v1.PX), a.shape
    return a


def staerke(verlauf=VERLAUF):
    """Faktor je Bildspalte: Linienkontrast mit gestrecktem Verlauf / Linienkontrast wie im Cover."""
    x = v1.LINKS + (np.arange(v1.PX) + 0.5) * v1.SEITE / v1.PX          # Seiten-pt
    lang = HELL_AB - DUNKEL_BIS
    vorher = np.clip(1 - (x - DUNKEL_BIS) / lang, 0, 1)
    nachher = np.clip(1 - (x - DUNKEL_BIS) * verlauf / lang, 0, 1)
    return np.where(vorher > 0, nachher / np.maximum(vorher, 1e-9), 0.0)


def bauen(verlauf=VERLAUF, name=NAME):
    voll = _seite(True)
    linien = _seite(False)
    werte, anzahl = np.unique(linien.reshape(-1, 3), axis=0, return_counts=True)
    grund = werte[anzahl.argmax()]
    assert np.abs(grund - np.array(v1.GRUND) * 255).max() < 2.5, grund
    w = staerke(verlauf)[None, :, None]
    bild = voll + (w - 1) * (linien - grund)
    bild = Image.fromarray(np.clip(np.rint(bild), 0, 255).astype(np.uint8))
    bild.save(os.path.join(v1.HIER, f'{name}.png'), optimize=True)
    return bild


if __name__ == '__main__':
    b = bauen()
    v1.NAME = NAME
    v1.vorschau(b)
    print('fertig', NAME)
