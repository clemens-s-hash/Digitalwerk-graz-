"""Nubo Instagram: Post 1 „Places worth knowing.“ v4 (17.12.), 1080 × 1350 px (4:5).

Kritik zu v3: „Linien dezenter, nur ungefähr das gleiche Design wie auf Seite 12, muss nicht 1:1 sein. Der Schriftzug
soll mittig platziert sein.“
- Linien: Seite 12 (Rückseite) der Beauty-v11.8-Druckdatei ohne Schrift und Striche, auf volle Bildhöhe skaliert.
  Die ruhige Fläche der Rückseite (dort, wo „nubo“ steht) liegt in der Bildmitte; links davon ist Seite 12 leer, das
  Bild wird dort nahtlos mit dem Grund verlängert. Dezenter: Abstand jeder Farbe zum Grund × DEZENT.
- Schrift wie v2: „Places worth / knowing.“, 58 px, mittig. Keine Linie näher als 24 px, alles in der sicheren Mitte.
Ausgabe: `Nubo_Instagram_Post1_Places_worth_knowing_v4.png`, `Nubo_Instagram_Post_Bilder_v4_Raster.jpg`
(Profilvorschau mit Post 3 v2). Aufruf: python3 post_bilder_v4.py   (braucht Node mit Playwright)
"""
import base64
import io
import os
import tempfile

import fitz
import numpy as np
import pikepdf
from PIL import Image

import post_bilder_v2 as v2
import posts_v1 as pv
import profilbild_v1 as pb

HIER = pv.HIER
SEITE = 11                 # Seite 12
DEZENT = 0.6               # Linien behalten 60 % ihres Kontrasts zum Grund
VERSATZ = 36               # px: linke Seitenkante im Bild (per Suche: meiste Linien bei freier Mitte)
GRUND = np.array([238, 232, 226], dtype=np.float64)
P1 = os.path.join(HIER, 'Nubo_Instagram_Post1_Places_worth_knowing_v4.png')
P3 = os.path.join(HIER, 'Nubo_Instagram_Post3_Time_for_yourself_v2.png')


def seite12_ohne_schrift():
    pdf = pikepdf.open(pb.QUELLE)
    for i in range(len(pdf.pages) - 1, -1, -1):
        if i != SEITE:
            del pdf.pages[i]
    p = pdf.pages[0]
    gezaehlt = {}
    for name in ('/HG', '/T0'):
        x = p.resources.XObject[name]
        ops = pikepdf.parse_content_stream(x)
        neu, im_text, bt, striche, k = [], False, 0, 0, 0
        while k < len(ops):
            o, op = ops[k]
            if str(op) == 'BT':
                im_text, bt = True, bt + 1
            if not im_text:
                if (str(op) == 're' and len(o) == 4 and abs(float(o[3])) < 1.5 and abs(float(o[2])) < 80
                        and k + 1 < len(ops) and str(ops[k + 1][1]) == 'f'):
                    striche, k = striche + 1, k + 2
                    continue
                neu.append((o, op))
            if str(op) == 'ET':
                im_text = False
            k += 1
        x.write(pikepdf.unparse_content_stream(neu))
        gezaehlt[name] = (bt, striche)
    assert gezaehlt == {'/HG': (3, 0), '/T0': (3, 2)}, gezaehlt
    b = io.BytesIO()
    pdf.save(b)
    return b.getvalue()


def linienfeld():
    doc = fitz.open(stream=seite12_ohne_schrift(), filetype='pdf')
    s = 1350 / doc[0].rect.height                                # ganze Seitenhöhe = Bildhöhe
    pm = doc[0].get_pixmap(matrix=fitz.Matrix(s, s))
    a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, 3).astype(np.float64)[:1350]
    doc.close()
    links = a[:, :300].reshape(-1, 3)
    seitengrund = np.median(links, axis=0)
    assert np.abs(links - seitengrund).max() <= 1, 'linker Seitenrand nicht leer, Verlängerung wäre sichtbar'
    a = a - seitengrund + GRUND        # Grundton der Seite exakt auf #EEE8E2, sonst Kante an der Verlängerung
    bild = np.tile(GRUND, (1350, 1080, 1))
    n = min(1080 - VERSATZ, a.shape[1])
    bild[:, VERSATZ:VERSATZ + n] = a[:, :n]
    bild = GRUND + DEZENT * (bild - GRUND)
    im = Image.fromarray(np.clip(np.rint(bild), 0, 255).astype(np.uint8))
    b = io.BytesIO()
    im.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


def post1(linie, unsichtbar=False):
    return v2.seite(f'<div class="b" style="background-image:url({linie});background-size:100% 100%"></div>'
                    f'<div class="t" id="t" style="left:50%;top:50%;transform:translate(-50%,-50%);font-size:29px">'
                    f'Places worth<br>knowing.</div>', unsichtbar)


if __name__ == '__main__':
    linie = linienfeld()
    with tempfile.TemporaryDirectory() as tmp:
        leer = os.path.join(tmp, 'p1_ohne_text.png')
        v2.render(post1(linie, unsichtbar=True), leer)
        v2.pruefen('Post 1 v4', v2.render(post1(linie), P1), leer)
    v2.raster([P1, P3], os.path.join(HIER, 'Nubo_Instagram_Post_Bilder_v4_Raster.jpg'))
    print('fertig')
