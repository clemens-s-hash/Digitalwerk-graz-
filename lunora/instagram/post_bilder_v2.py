"""Nubo Instagram: Einzelbilder v2 (17.12.), 1080 × 1350 px (4:5), sicher fürs Profilraster.

Kritik zu v1: Im Profil (Raster) war die Hälfte abgeschnitten, Schrift und alles zu groß. Ursache: Der Beitrag wurde
1:1 hochgeladen, das Raster zeigt davon nur die Mitte 3:4. Sichtbar bleibt in jedem Fall (4:5 oder 1:1 hochgeladen)
die Mitte x 135–945, y 135–1215 (SICHER). Schrift und Zeichen stehen mit Abstand darin; Schrift kleiner, Linienfeld
herausgezoomt (feinere Linien, mehr Feld).

Ausgabe: `Nubo_Instagram_Post1_Places_worth_knowing_v2.png`, `Nubo_Instagram_Post3_Time_for_yourself_v2.png` und
`Nubo_Instagram_Post_Bilder_v2_Raster.jpg` (so sieht es im Profil aus, hochgeladen als 4:5 und als 1:1).
Aufruf: python3 post_bilder_v2.py   (braucht Node mit Playwright)
"""
import base64
import json
import os
import subprocess
import tempfile

import numpy as np
from PIL import Image

import posts_v1 as pv

HIER = pv.HIER
W, H = 540, 675                       # CSS-Pixel, deviceScaleFactor 2 → 1080 × 1350
SICHER = (135, 135, 945, 1215)        # in Pixeln der fertigen Datei
ZOOM = 1.15                           # Linienfeld 15 % weiter herausgezoomt als v1 (gleiche Mitte, gleiche Lücke)
P1 = os.path.join(HIER, 'Nubo_Instagram_Post1_Places_worth_knowing_v2.png')
P3 = os.path.join(HIER, 'Nubo_Instagram_Post3_Time_for_yourself_v2.png')


def seite(inhalt, unsichtbar=False):
    farbe = 'color:transparent!important;' if unsichtbar else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{pv.css()}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:{pv.BEIGE}}}
.b{{position:absolute;inset:0;background-size:cover;background-position:center}}
.t{{position:absolute;font-weight:500;line-height:1.2;letter-spacing:-0.01em;{farbe}}}
.pf{{background:{pv.PFLAUME};color:{pv.BEIGE}}}
.m{{position:absolute;font-weight:600;letter-spacing:0.01em;{farbe}}}
</style></head><body>{inhalt}</body></html>'''


def post1(linie, unsichtbar=False):
    # Mitte der ruhigen Lücke = Bildmitte; Textblock dort zentriert, linksbündig gesetzt
    return seite(f'<div class="b" style="background-image:url({linie})"></div>'
                 f'<div class="t" id="t" style="left:50%;top:50%;transform:translate(-50%,-50%);font-size:29px">'
                 f'Places worth<br>knowing.</div>', unsichtbar)


def post3(unsichtbar=False):
    return seite(f'<div class="b pf"></div>'
                 f'<div class="t" id="t" style="left:95px;top:50%;transform:translateY(-50%);font-size:31px;'
                 f'color:{pv.BEIGE}">Time for yourself<br>is the new luxury.</div>'
                 f'<div class="m" id="m" style="left:95px;bottom:92px;font-size:17px;color:{pv.BEIGE}">nubo</div>',
                 unsichtbar)


def render(html, ziel):
    """Screenshot 1080 × 1350; gibt die Textrahmen (in Datei-Pixeln) zurück."""
    with tempfile.TemporaryDirectory() as tmp:
        datei = os.path.join(tmp, 's.html')
        with open(datei, 'w', encoding='utf-8') as f:
            f.write(html)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{deviceScaleFactor:2,viewport:{{width:{W},height:{H}}}}});"
              "await p.goto('file://'+process.argv[1]);await p.waitForLoadState('networkidle');"
              "await p.evaluate(()=>document.fonts.ready);"
              "const r=await p.evaluate(()=>[...document.querySelectorAll('#t,#m')].map(e=>{"
              "const g=document.createRange();g.selectNodeContents(e);const q=g.getBoundingClientRect();"
              "return [q.left*2,q.top*2,q.right*2,q.bottom*2]}));"
              f"await p.screenshot({{path:process.argv[2],clip:{{x:0,y:0,width:{W},height:{H}}}}});"
              "console.log(JSON.stringify(r));await b.close();})();")
        out = subprocess.run(['node', '-e', js, datei, ziel], check=True, capture_output=True, text=True)
        return json.loads(out.stdout.strip().splitlines()[-1])


def pruefen(name, rahmen, ohne_text=None):
    for x0, y0, x1, y1 in rahmen:
        assert SICHER[0] + 40 <= x0 and x1 <= SICHER[2] - 40 and SICHER[1] + 40 <= y0 and y1 <= SICHER[3] - 40, \
            (name, 'außerhalb der sicheren Mitte', rahmen)
    if ohne_text:
        a = np.asarray(Image.open(ohne_text).convert('RGB')).astype(int)
        grund = np.array([238, 232, 226])
        for x0, y0, x1, y1 in rahmen:
            feld = a[int(y0) - 24:int(y1) + 24, int(x0) - 24:int(x1) + 24]
            abw = np.abs(feld - grund).max()
            assert abw <= 6, (name, 'Linie zu nah an der Schrift', abw)
    print(name, 'Text', [[round(v) for v in r] for r in rahmen], 'ok')


def raster(bilder, ziel):
    """Profilansicht dunkel wie im Screenshot: oben hochgeladen als 4:5, unten als 1:1 (je Kachel 3:4)."""
    def url(p):
        return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    k45 = ''.join(f'<div class="k" style="background-image:url({url(p)});background-size:cover"></div>' for p in bilder)
    # 1:1: Instagram schneidet die Mitte 1080 × 1080 aus, das Raster zeigt davon 810 × 1080 → Maßstab 360/1080
    k11 = ''.join(f'<div class="k" style="background-image:url({url(p)});background-size:360px auto;'
                  f'background-position:center"></div>' for p in bilder)
    leer = '<div class="k leer"></div>'
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{pv.css()}
body{{background:#0C1014;color:#F5F5F5;padding:28px;width:{3 * 270 + 8 + 56}px;font-family:IT,sans-serif}}
.g{{display:grid;grid-template-columns:repeat(3,270px);gap:4px;margin-bottom:26px}}
.k{{width:270px;height:360px;background-position:center;background-repeat:no-repeat}}
.leer{{background:#1A1F24}}
h2{{font-size:13px;font-weight:500;color:#A8A8A8;margin:0 0 8px}}
</style></head><body>
<h2>Im Profil, hochgeladen als 4:5 (empfohlen)</h2><div class="g">{k45}{leer}</div>
<h2>Im Profil, hochgeladen als 1:1</h2><div class="g">{k11}{leer}</div></body></html>'''
    with tempfile.TemporaryDirectory() as tmp:
        datei = os.path.join(tmp, 'r.html')
        with open(datei, 'w', encoding='utf-8') as f:
            f.write(html)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{deviceScaleFactor:2,viewport:{{width:{3 * 270 + 8 + 56},height:600}}}});"
              "await p.goto('file://'+process.argv[1]);await p.waitForLoadState('networkidle');"
              "await p.evaluate(()=>document.fonts.ready);"
              "await p.screenshot({path:process.argv[2],fullPage:true,type:'jpeg',quality:90});await b.close();})();")
        subprocess.run(['node', '-e', js, datei, ziel], check=True)


if __name__ == '__main__':
    bw, bh = 190 * ZOOM, 237 * ZOOM
    # Mitte wie v1 (110 pt, 290 pt), 11 pt nach rechts, damit kein Bogenrest oben links ins Bild ragt
    links, oben = 15 + 95 + 11 - bw / 2, 171.5 + 118.5 - bh / 2
    linie = pv._url(pv.linien(bw, bh, links, oben, W * 2), 'PNG')
    with tempfile.TemporaryDirectory() as tmp:
        leer = os.path.join(tmp, 'p1_ohne_text.png')
        render(post1(linie, unsichtbar=True), leer)
        pruefen('Post 1', render(post1(linie), P1), leer)
    pruefen('Post 3', render(post3(), P3))
    raster([P1, P3], os.path.join(HIER, 'Nubo_Instagram_Post_Bilder_v2_Raster.jpg'))
    print('fertig')
