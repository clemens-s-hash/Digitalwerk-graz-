"""Nubo Instagram: Einzelbilder zum Hochladen (17.12.), 1080 × 1350 px (4:5).

Aus `posts_v1.py`, 1:1 wie in der Vorschau:
- Post 1, Slide 1 „Places worth knowing.“ (Linienfeld des Covers, Text in der ruhigen Lücke)
- Post 3 „Time for yourself is the new luxury.“ (Pflaume, kleines „nubo“ unten links)
Aufruf: python3 post_bilder_v1.py   (braucht Node mit Playwright)
"""
import os
import subprocess
import tempfile

import posts_v1 as pv

HIER = pv.HIER
W, H = 540, 675            # CSS-Pixel, mit deviceScaleFactor 2 → 1080 × 1350


def seite(kachel):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{pv.css()}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:{pv.BEIGE}}}
</style></head><body>{kachel}</body></html>'''


def render(html, ziel):
    with tempfile.TemporaryDirectory() as tmp:
        datei = os.path.join(tmp, 's.html')
        with open(datei, 'w', encoding='utf-8') as f:
            f.write(html)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{deviceScaleFactor:2,viewport:{{width:{W},height:{H}}}}});"
              "await p.goto('file://'+process.argv[1]);await p.waitForLoadState('networkidle');"
              "await p.evaluate(()=>document.fonts.ready);"
              f"await p.screenshot({{path:process.argv[2],clip:{{x:0,y:0,width:{W},height:{H}}}}});"
              "await b.close();})();")
        subprocess.run(['node', '-e', js, datei, ziel], check=True)


if __name__ == '__main__':
    linie = pv._url(pv.linien(190, 237, 15, 171.5, W * 2), 'PNG')   # gleicher Ausschnitt wie Karussell Slide 1
    render(seite(pv.kachel('linien', W, H, 'Places worth knowing.', linie=linie, eng=True)),
           os.path.join(HIER, 'Nubo_Instagram_Post1_Places_worth_knowing_v1.png'))
    render(seite(pv.kachel('pflaume', W, H, 'Time for yourself is the new luxury.')),
           os.path.join(HIER, 'Nubo_Instagram_Post3_Time_for_yourself_v1.png'))
    print('fertig')
