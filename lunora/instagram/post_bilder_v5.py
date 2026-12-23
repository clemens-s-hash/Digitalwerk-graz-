"""Nubo Instagram: Post 1 „Places worth knowing.“ v5 (17.12.), 1080 × 1350 px (4:5).

Kritik zu v4: „Die Linien sind zu dezent, sie sollen nur nicht den Schriftzug stören und ähnlich aussehen wie auf
Seite 12.“
- Linien: Ausschnitt aus dem dichten Linienfeld von Seite 12 (Rückseite, Beauty v11.8), volle Farbe wie dort.
  Ausschnitt per Suche: eine freie Stelle mitten im Feld, um die die Linien in Bögen laufen, mit mindestens 64 px
  Luft rund um den Schriftzug (ZOOM 2,5 × gegenüber 150 dpi, Mitte bei MITTE).
- Weil der Zoom die Striche verdoppelt, werden sie auf die Stärke der Broschüre verdünnt (Graustufen-Erosion vor dem
  Verkleinern, etwa 3,5 px statt 6,75 px; v3 hatte 3 px).
- Schrift wie v2/v4: „Places worth / knowing.“, 58 px, mittig. Alles in der sicheren Mitte fürs Profilraster.
Ausgabe: `Nubo_Instagram_Post1_Places_worth_knowing_v5.png`, `Nubo_Instagram_Post_Bilder_v5_Raster.jpg`.
Aufruf: python3 post_bilder_v5.py   (braucht Node mit Playwright)
"""
import base64
import io
import os
import tempfile

import fitz
import numpy as np
from PIL import Image

import post_bilder_v2 as v2
import post_bilder_v4 as v4
import posts_v1 as pv

HIER = pv.HIER
ZOOM = 2.5                     # Bildpixel je Seitenpixel bei 150 dpi
MITTE = (1067, 645)            # Bildmitte auf Seite 12, in Seitenpixeln bei 150 dpi
SS = 2                         # Überabtastung
DUENNER = 3                    # Erosionsradius in überabgetasteten Pixeln
LUFT_MIN = 64                  # px freier Rand um den Schriftzug
GRUND = np.array([238, 232, 226], dtype=np.float64)
TEXT = (378, 603, 702, 743)
P1 = os.path.join(HIER, 'Nubo_Instagram_Post1_Places_worth_knowing_v5.png')
P3 = os.path.join(HIER, 'Nubo_Instagram_Post3_Time_for_yourself_v2.png')


def erosion(d, r):
    """Graustufen-Erosion mit Kreis vom Radius r, Ränder fortgesetzt (kein Umbruch)."""
    p = np.pad(d, r, mode='edge')
    e = d.copy()
    h, w = d.shape
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r:
                e = np.minimum(e, p[r + dy:r + dy + h, r + dx:r + dx + w])
    return e


def linienfeld():
    doc = fitz.open(stream=v4.seite12_ohne_schrift(), filetype='pdf')
    z = ZOOM * 150 / 72 * SS
    cx, cy = MITTE[0] * 72 / 150, MITTE[1] * 72 / 150
    halb_w, halb_h = 540 * SS / z, 675 * SS / z
    seite = doc[0].rect
    assert cx - halb_w >= 0 and cx + halb_w <= seite.width and cy - halb_h >= 0 and cy + halb_h <= seite.height
    pm = doc[0].get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(cx - halb_w, cy - halb_h, cx + halb_w, cy + halb_h))
    doc.close()
    a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, 3)[:1350 * SS, :1080 * SS].astype(np.float64)
    a = a - np.median(a.reshape(-1, 3), axis=0) + GRUND       # Grundton exakt #EEE8E2
    d = np.abs(a - GRUND).max(axis=2)
    f = np.where(d > 0, erosion(d, DUENNER) / np.maximum(d, 1e-9), 0)[..., None]
    a = GRUND + f * (a - GRUND)
    im = Image.fromarray(np.clip(np.rint(a), 0, 255).astype(np.uint8)).resize((1080, 1350), Image.LANCZOS)
    return im


def luft(im):
    """Kleinster Abstand (px) zwischen Textrahmen und einer sichtbaren Linie."""
    d = np.abs(np.asarray(im).astype(int) - GRUND.astype(int)).max(axis=2)
    x0, y0, x1, y1 = TEXT
    for g in range(0, 200, 2):
        if d[max(0, y0 - g):y1 + g, max(0, x0 - g):x1 + g].max() > 6:
            return g
    return 200


def post1(linie, unsichtbar=False):
    return v2.seite(f'<div class="b" style="background-image:url({linie});background-size:100% 100%"></div>'
                    f'<div class="t" id="t" style="left:50%;top:50%;transform:translate(-50%,-50%);font-size:29px">'
                    f'Places worth<br>knowing.</div>', unsichtbar)


if __name__ == '__main__':
    feld = linienfeld()
    abstand = luft(feld)
    assert abstand >= LUFT_MIN, ('zu wenig Luft um den Schriftzug', abstand)
    b = io.BytesIO()
    feld.save(b, 'PNG')
    linie = 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
    with tempfile.TemporaryDirectory() as tmp:
        leer = os.path.join(tmp, 'p1_ohne_text.png')
        v2.render(post1(linie, unsichtbar=True), leer)
        v2.pruefen('Post 1 v5', v2.render(post1(linie), P1), leer)
    print('Luft um den Schriftzug:', abstand, 'px')
    v2.raster([P1, P3], os.path.join(HIER, 'Nubo_Instagram_Post_Bilder_v5_Raster.jpg'))
    print('fertig')
