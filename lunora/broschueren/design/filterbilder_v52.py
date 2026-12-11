"""Friseur v5.2: Bildfilter fest ins Bild eingerechnet (Montelucia-/„From the Grill“-Prinzip).

Warum: In v5.1 lag der Filter als transparenter CSS-Verlauf über dem Foto. Chromium schreibt so etwas als
transparentes Kachelmuster ins PDF, und manche PDF-Viewer (z. B. die Vorschau in der Claude-App) zeigen es
falsch an – dort erschien der sandfarbene Verlauf knallpink. Druckerei-RIPs können ähnlich stolpern.
Deshalb wird hier pro Bildseite EIN fertiges Hintergrundbild in Seitengröße (inkl. Beschnitt) gerechnet:

  - über dem ganzen Foto liegt ein leichter Filter in genau der Seitenfarbe (a0),
  - ab x0 wird er weich dichter (Smoothstep, ohne Anfangs- oder Endkante),
  - ab x1 deckt er vollständig; dahinter ist die Fläche reine Seitenfarbe, auf der der Text steht.

Im PDF steht danach nur noch ein normales, deckendes JPEG – keine Transparenz, kein Verlauf-Objekt.

Aufruf aus lunora/broschueren:  python3 design/filterbilder_v52.py
Ergebnis: design/img_raum/filter/{s2,s4,s6}_druck.jpg (303 × 216 mm, 300 ppi)
          design/img_raum/filter/{s2,s4,s6}_web.jpg   (297 × 210 mm, 200 ppi)
"""
import os

import numpy as np
from PIL import Image, ImageFilter

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(HIER, 'img_raum')
ZIEL = os.path.join(HIER, 'img_raum', 'filter')
MM = 25.4

# Maße in mm ab der linken Schnittkante. Textspalte: Seite 2 ab 172, Seite 4 ab 168, Seite 6 ab 158 mm.
SEITEN = {
    's2': dict(bild='r2_salon.jpg', farbe=(236, 227, 216), pos=(0.30, 0.50),
               a0=0.22, x0=66, x1=160, foto_bis=172, weich=5),
    's4': dict(bild='r4_waschplatz.jpg', farbe=(238, 229, 217), pos=(0.30, 0.50),
               a0=0.22, x0=60, x1=156, foto_bis=168, weich=5),
    's6': dict(bild='r6_abend.jpg', farbe=(58, 44, 35), pos=(0.30, 0.50),
               a0=0.24, x0=44, x1=142, foto_bis=160, weich=5),
}


def backen(seite, beschnitt, ppi, **anders):
    """Gibt das fertige Hintergrundbild (PIL, RGB) für eine Seite zurück."""
    p = dict(SEITEN[seite], **anders)
    farbe = np.array(p['farbe'], dtype=np.float64)
    breite = round((297 + 2 * beschnitt) / MM * ppi)
    hoehe = round((210 + 2 * beschnitt) / MM * ppi)

    # Foto wie object-fit:cover in den Bereich [−Beschnitt, foto_bis] legen
    fw = round((beschnitt + p['foto_bis']) / MM * ppi)
    foto = Image.open(os.path.join(QUELLE, p['bild'])).convert('RGB')
    massstab = max(fw / foto.width, hoehe / foto.height)
    gw, gh = round(foto.width * massstab + .5), round(foto.height * massstab + .5)
    foto = foto.resize((gw, gh), Image.LANCZOS)
    ox, oy = round((gw - fw) * p['pos'][0]), round((gh - hoehe) * p['pos'][1])
    foto = foto.crop((ox, oy, ox + fw, oy + hoehe))
    weich = np.asarray(foto.filter(ImageFilter.GaussianBlur(p['weich'] / MM * ppi)), dtype=np.float64)
    foto = np.asarray(foto, dtype=np.float64)

    bild = np.empty((hoehe, breite, 3), dtype=np.float64)
    bild[:] = farbe
    # Filterdichte je Spalte (x in mm ab Schnittkante)
    x_mm = (np.arange(breite) + .5) / ppi * MM - beschnitt
    t = np.clip((x_mm - p['x0']) / (p['x1'] - p['x0']), 0, 1)

    # Im Übergang wird das Foto zusätzlich weich (wie die Unschärfe in der Vorlage): harte Kanten im Bild
    # – etwa eine Wandkante – laufen so nicht als Linie in die Fläche.
    w = np.clip(t * 1.4, 0, 1)[None, :fw, None]
    w = w * w * (3 - 2 * w)
    bild[:, :fw] = foto * (1 - w) + weich * w
    alpha = p['a0'] + (1 - p['a0']) * t * t * (3 - 2 * t)
    alpha[x_mm >= p['x1']] = 1.0
    alpha = alpha[None, :, None]
    bild = bild * (1 - alpha) + farbe * alpha

    # feines Rauschen gegen Stufen im Verlauf; die deckende Fläche bleibt exakt Seitenfarbe
    rauschen = np.random.default_rng(7).uniform(-.5, .5, bild.shape) * (alpha < 1)
    bild = np.clip(np.round(bild + rauschen), 0, 255).astype(np.uint8)
    return Image.fromarray(bild, 'RGB')


def alle():
    os.makedirs(ZIEL, exist_ok=True)
    for seite in SEITEN:
        for art, b, ppi, q in (('druck', 3, 300, 92), ('web', 0, 200, 86)):
            pfad = os.path.join(ZIEL, f'{seite}_{art}.jpg')
            backen(seite, b, ppi).save(pfad, quality=q, subsampling=0, dpi=(ppi, ppi), optimize=True)
            print('geschrieben:', os.path.relpath(pfad, HIER))


if __name__ == '__main__':
    alle()
