"""Nubo Instagram-Posts v1 (16.12.): Vorschau für Feed und ein Beispiel-Karussell aus vorhandenem Material.

Zu `Nubo_Instagram_Posts_v1.md` (10 Post-Vorschläge nach Aman, Aesop, Soho House, Equinox, Alo, Rhode). Es wird
kein neues KI-Bild erzeugt: Fotos sind die echten Fotos des Gründers (Beauty v11.5) und die KI-Räume der
Broschüren, Textkacheln nutzen das Linienfeld des Covers (Vektor) und die Markenfarben.

Ausgabe: `Nubo_Instagram_Posts_v1_Feed.jpg` (Raster 3 × 4, Kacheln 3:4 wie im Profil) und
`Nubo_Instagram_Posts_v1_Karussell.jpg` (Post 1 „Places worth knowing“, 6 Slides 4:5).
Aufruf: python3 posts_v1.py   (braucht Node mit Playwright)
"""
import base64
import io
import os
import subprocess
import tempfile

import fitz
import numpy as np
import pikepdf
from PIL import Image

import profilbild_v1 as pb

HIER = os.path.dirname(os.path.abspath(__file__))
NAME = 'Nubo_Instagram_Posts_v1'
DESIGN = os.path.join(HIER, '..', 'broschueren', 'design')
RAUM = os.path.join(DESIGN, 'img_raum')
FONTS = os.path.join(DESIGN, 'fonts')
BEIGE, PFLAUME, SCHWARZ, GRAU = '#EEE8E2', '#3D2329', '#0A0A0A', '#6F6D6B'
FOTOS = {   # Datei, Ortszeile (Beispiele), echt oder KI
    'spa': ('h4_spa_v110.jpg', 'Vienna · Hotel spa', 'KI'),
    'alpen': ('h8_alpen_v111.jpg', 'Tyrol · Alpine retreat', 'KI'),
    'pilates': ('sr4_pilates_v110.jpg', 'Graz · Pilates studio', 'KI'),
    'rotlicht': ('sr8_rotlicht_v111.jpg', 'Salzburg · Recovery', 'KI'),
    'salon': ('r4_salon_v58.jpg', 'Vienna · Salon', 'KI'),
    'abend': ('r6_salon_v58.jpg', 'Graz · Salon', 'KI'),
    'facial': ('b4_hydrafacial_v115.jpg', 'Graz · Facial studio', 'echt'),
    'laser': ('b6_laser_v115.jpg', 'Graz · Aesthetic clinic', 'echt'),
    'maske': ('b8_maske_v115.jpg', 'Graz · Facial studio', 'echt'),
}


def linien(breite_pt, hoehe_pt, links_pt, oben_pt, px):
    """Ausschnitt des Cover-Linienfelds ohne Schrift und Striche, Grund #EEE8E2, als PNG-Bytes."""
    pdf = pikepdf.open(pb.QUELLE)
    for i in range(len(pdf.pages) - 1, 0, -1):
        del pdf.pages[i]
    pb.ohne_schrift(pdf)
    p = pdf.pages[0]
    h = float(p.MediaBox[3])
    x0, y1 = links_pt, h - oben_pt
    x1, y0 = x0 + breite_pt, y1 - hoehe_pt
    vorne = pikepdf.Stream(pdf, b'q %.4f %.4f %.4f rg %.2f %.2f %.2f %.2f re f Q' % (
        *pb.GRUND, x0 - 20, y0 - 20, breite_pt + 40, hoehe_pt + 40))
    c = p.obj.Contents
    p.obj.Contents = pikepdf.Array([vorne] + (list(c) if isinstance(c, pikepdf.Array) else [c]))
    for key in ('/CropBox', '/TrimBox', '/BleedBox', '/ArtBox'):
        if key in p.obj:
            del p.obj[key]
    p.obj.MediaBox = pikepdf.Array([x0, y0, x1, y1])
    zwischen = os.path.join(HIER, f'.{NAME}_linien.pdf')
    pdf.save(zwischen)
    try:
        doc = fitz.open(zwischen)
        z = px / breite_pt
        pm = doc[0].get_pixmap(matrix=fitz.Matrix(z, z))
        a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, 3).astype(np.float64)
        doc.close()
    finally:
        os.remove(zwischen)
    # Verlauf wie Profilbild v2: Linien laufen nach rechts in den Grund aus
    grund = np.array(pb.GRUND) * 255
    x = np.linspace(0, 1, a.shape[1])
    w = np.clip(1.15 - 1.3 * x, 0, 1)[None, :, None]
    a = grund + w * (a - grund)
    return Image.fromarray(np.clip(np.rint(a), 0, 255).astype(np.uint8))


def _url(bild, fmt='JPEG', q=88):
    b = io.BytesIO()
    bild.save(b, fmt, quality=q) if fmt == 'JPEG' else bild.save(b, fmt)
    return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()


def foto(key, w, h):
    """Foto beschnitten auf w:h, leicht warm und entsättigt wie im Raster gewünscht."""
    im = Image.open(os.path.join(RAUM, FOTOS[key][0])).convert('RGB')
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    im = im.crop((x, y, x + w, y + h))
    a = np.asarray(im).astype(np.float64)
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * 0.82                     # etwas entsättigt
    a = a * np.array([1.0, 0.985, 0.95])       # Hauch warm
    return _url(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))


def _font(name):
    with open(os.path.join(FONTS, name), 'rb') as f:
        return 'data:font/woff2;base64,' + base64.b64encode(f.read()).decode()


def css():
    return f'''
@font-face{{font-family:IT;font-weight:400;src:url({_font('inter-tight-latin-400-normal.woff2')}) format('woff2')}}
@font-face{{font-family:IT;font-weight:500;src:url({_font('inter-tight-latin-500-normal.woff2')}) format('woff2')}}
@font-face{{font-family:IT;font-weight:600;src:url({_font('inter-tight-latin-600-normal.woff2')}) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#fff;font-family:IT,Inter,sans-serif;color:{SCHWARZ}}}
.k{{position:relative;overflow:hidden;background:{BEIGE};background-size:cover;background-position:center}}
.k.pf{{background:{PFLAUME};color:{BEIGE}}}
.k .s{{position:absolute;left:9%;right:9%;top:50%;transform:translateY(-50%);font-weight:500;line-height:1.18;
      letter-spacing:-0.01em}}
.k .o{{position:absolute;left:7%;bottom:6%;font-size:0.62em;font-weight:500;color:#fff;letter-spacing:0.02em;
      text-shadow:0 0 14px rgba(0,0,0,.45)}}
.k .n{{position:absolute;left:9%;bottom:7%;font-size:0.55em;font-weight:600;letter-spacing:0.01em}}
.k .s.eng{{left:24%;right:24%;top:50%;font-size:0.78em}}
'''


def kachel(art, w, h, text='', key=None, groesse=1.0, linie=None, ort=True, eng=False):
    """eng=True: Text in der ruhigen Lücke des Linienfelds (Lage wie der Name auf dem Profilbild)."""
    st = f'width:{w}px;height:{h}px;font-size:{groesse * w / 10:.1f}px;'
    if art == 'foto':
        st += f'background-image:url({foto(key, w * 2, h * 2)});'
        o = f'<div class="o">{FOTOS[key][1]}</div>' if ort else ''
        return f'<div class="k" style="{st}">{o}</div>'
    if art == 'linien':
        st += f'background-image:url({linie});'
        return f'<div class="k" style="{st}"><div class="s{" eng" if eng else ""}">{text}</div></div>'
    if art == 'pflaume':
        return f'<div class="k pf" style="{st}"><div class="s">{text}</div><div class="n">nubo</div></div>'
    raise ValueError(art)


def feed():
    w, h = 360, 480
    # ruhige Lücke des Covers (wie Profilbild v1: Name bei x 68–152 pt, y 276–305 pt) in die Kachelmitte legen
    l1 = _url(linien(190, 253, 15, 163.5, w * 2), 'PNG')
    l2 = _url(linien(190, 253, 60, 230, w * 2), 'PNG')
    k = [
        kachel('linien', w, h, 'Places worth knowing.', linie=l1, eng=True),
        kachel('foto', w, h, key='salon'),
        kachel('foto', w, h, key='maske'),
        kachel('foto', w, h, key='alpen'),
        kachel('pflaume', w, h, 'Time for yourself is the new luxury.'),
        kachel('foto', w, h, key='pilates'),
        kachel('foto', w, h, key='spa'),
        kachel('linien', w, h, 'The edit · January', linie=l2, groesse=0.9),
        kachel('foto', w, h, key='facial'),
        kachel('foto', w, h, key='rotlicht'),
        kachel('pflaume', w, h, 'Some places are visible to members only.', groesse=0.85),
        kachel('foto', w, h, key='laser'),
    ]
    titel = ['Post 1', 'Post 2 · KI', 'Post 4 · echt', 'Post 5 · KI', 'Post 3', 'Post 7 · KI', 'Post 1 · KI',
             'Post 9', 'Post 2 · echt', 'Post 9 · KI', 'Post 6', 'Post 10 · echt']
    zellen = ''.join(f'<div class="z"><div class="t">{t}</div>{x}</div>' for t, x in zip(titel, k))
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css()}
body{{background:{BEIGE};padding:28px;width:{3 * w + 2 * 4 + 56}px}}
.g{{display:grid;grid-template-columns:repeat(3,{w}px);gap:4px}}
.t{{font-size:12px;color:{GRAU};margin:0 0 4px 2px;font-weight:500}}
h1{{font-size:16px;font-weight:600;margin-bottom:14px}}
</style></head><body><h1>nubobalance · Raster (Kacheln 3:4, Beispielorte)</h1><div class="g">{zellen}</div>
</body></html>'''


def karussell():
    w, h = 432, 540
    l1 = _url(linien(190, 237, 15, 171.5, w * 2), 'PNG')
    s = [
        (kachel('linien', w, h, 'Places worth knowing.', linie=l1, eng=True), ''),
        (kachel('foto', w, h, key='spa'), ' · KI'),
        (kachel('foto', w, h, key='facial'), ' · echt'),
        (kachel('foto', w, h, key='alpen'), ' · KI'),
        (kachel('foto', w, h, key='pilates'), ' · KI'),
        (kachel('pflaume', w, h, 'Access by invitation.'), ''),
    ]
    zellen = ''.join(f'<div class="z"><div class="t">Slide {i}{t}</div>{x}</div>' for i, (x, t) in enumerate(s, 1))
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css()}
body{{background:{BEIGE};padding:28px;width:{6 * w + 5 * 16 + 56}px}}
.r{{display:flex;gap:16px}}
.t{{font-size:12px;color:{GRAU};margin:0 0 6px 2px;font-weight:500}}
h1{{font-size:16px;font-weight:600;margin-bottom:14px}}
.c{{font-size:13px;margin-top:14px;color:{SCHWARZ}}}
</style></head><body><h1>Post 1 · Places worth knowing (Karussell 4:5)</h1><div class="r">{zellen}</div>
<div class="c"><b>nubobalance</b> Hand-picked across Austria. Members see them all. ↓ Request an invitation</div>
</body></html>'''


def render(html, ziel, breite):
    with tempfile.TemporaryDirectory() as tmp:
        seite = os.path.join(tmp, 'v.html')
        with open(seite, 'w', encoding='utf-8') as f:
            f.write(html)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{deviceScaleFactor:2,viewport:{{width:{breite},height:600}}}});"
              "await p.goto('file://'+process.argv[1]);await p.waitForLoadState('networkidle');"
              "await p.evaluate(()=>document.fonts.ready);"
              "await p.screenshot({path:process.argv[2],fullPage:true,type:'jpeg',quality:90});"
              "await b.close();})();")
        subprocess.run(['node', '-e', js, seite, ziel], check=True)


if __name__ == '__main__':
    render(feed(), os.path.join(HIER, f'{NAME}_Feed.jpg'), 3 * 360 + 8 + 56)
    render(karussell(), os.path.join(HIER, f'{NAME}_Karussell.jpg'), 6 * 432 + 80 + 56)
    print('fertig', NAME)
