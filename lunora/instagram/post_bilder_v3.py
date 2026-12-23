"""Nubo Instagram: Post 1 „Places worth knowing.“ v3 (17.12.), 1080 × 1350 px (4:5).

Kritik zu v2: „Das Linienmuster soll anders verlaufen. Ähnlich wie das auf Seite 12 der Broschüre.“
Nur das Linienfeld ist neu: Ausschnitt aus Seite 12 (Rückseite) der Beauty-v11.8-Druckdatei, Vektor, ohne Schrift und
Striche, Verlauf 1:1 wie dort (rechts dunkel, nach links in den Grund). Schrift, Größe und Regeln wie v2: alles in der
sicheren Mitte fürs Profilraster, keine Linie näher als 24 px an der Schrift. Der Text steht oben links in der ruhigen
Fläche, gleicher linker Rand wie Post 3 (190 px). Ausschnitt und Textlage per Suche gewählt: das dichteste Linienfeld,
bei dem die Schrift frei bleibt.

Ausgabe: `Nubo_Instagram_Post1_Places_worth_knowing_v3.png` und `Nubo_Instagram_Post_Bilder_v3_Raster.jpg`
(Profilvorschau mit Post 3 v2). Post 3 bleibt v2.
Aufruf: python3 post_bilder_v3.py   (braucht Node mit Playwright)
"""
import io
import os
import tempfile
import base64

import fitz
import pikepdf
from PIL import Image

import post_bilder_v2 as v2
import posts_v1 as pv
import profilbild_v1 as pb

HIER = pv.HIER
SEITE = 11                                   # Seite 12 (Index 11)
BESCHNITT = 8.5039                           # pt, TrimBox-Rand
LINKS = 135.8                                # pt, linker Rand (= 283 px bei 150 dpi); Schleife rechts bleibt draußen
TEXT_X, TEXT_Y = 190, 199                    # px, linke obere Ecke des Textrahmens in der fertigen Datei
P1 = os.path.join(HIER, 'Nubo_Instagram_Post1_Places_worth_knowing_v3.png')
P3 = os.path.join(HIER, 'Nubo_Instagram_Post3_Time_for_yourself_v2.png')


def linien_seite12():
    """Seite 12 ohne Schrift und Striche, Ausschnitt 4:5 über die volle beschnittene Höhe, 1080 × 1350 px."""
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
    assert gezaehlt == {'/HG': (3, 0), '/T0': (3, 2)}, gezaehlt   # nubo, Satz, Domain; zwei Striche
    b = io.BytesIO()
    pdf.save(b)
    doc = fitz.open(stream=b.getvalue(), filetype='pdf')
    seite = doc[0]
    hoehe = seite.rect.height - 2 * BESCHNITT
    breite = hoehe * 4 / 5
    z = 1350 / hoehe
    clip = fitz.Rect(LINKS, BESCHNITT, LINKS + breite, BESCHNITT + hoehe)
    pm = seite.get_pixmap(matrix=fitz.Matrix(z, z), clip=clip)
    doc.close()
    assert 1080 <= pm.width <= 1081 and 1350 <= pm.height <= 1351, (pm.width, pm.height)   # Rundung
    bild = Image.frombytes('RGB', (pm.width, pm.height), pm.samples).crop((0, 0, 1080, 1350))
    b = io.BytesIO()
    bild.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


def post1(linie, unsichtbar=False):
    return v2.seite(f'<div class="b" style="background-image:url({linie});background-size:100% 100%"></div>'
                    f'<div class="t" id="t" style="left:{TEXT_X / 2}px;top:{TEXT_Y / 2}px;font-size:29px">'
                    f'Places worth<br>knowing.</div>', unsichtbar)


if __name__ == '__main__':
    linie = linien_seite12()
    with tempfile.TemporaryDirectory() as tmp:
        leer = os.path.join(tmp, 'p1_ohne_text.png')
        v2.render(post1(linie, unsichtbar=True), leer)
        v2.pruefen('Post 1 v3', v2.render(post1(linie), P1), leer)
    v2.raster([P1, P3], os.path.join(HIER, 'Nubo_Instagram_Post_Bilder_v3_Raster.jpg'))
    print('fertig')
