"""Nubo Instagram-Bio v1 (16.12.): fünf Varianten nach dem Reel von @msdigitalsunshine („Profil-Pyramide“).

Das Reel: Profilbild sauber (Top 80 %), Name mit Suchwort (50 %), Bio mit „I help“-Satz, etwas Social Proof und
einem Call-to-Action in die Mitte des Funnels (30 %), Highlights mit Story, Erfolgen, Stimmen und Angebot (20 %),
angepinnt Angebot, beste Kundengeschichten und die eigene Story statt der meistgesehenen Videos (10 %).
Transkript: `lunora/inspiration/msdigitalsunshine/Transkript_Profil_Pyramide_v1.md`.

Für Nubo umgesetzt mit den Regeln aus dem Lunora-Skill: Du-Form für Mitglieder, kein Geld, keine Rabatt-Sprache,
„Kundinnen und Kunden“ nie „Frauen“, exklusiv ohne Spitze, keine erfundenen Zahlen als Social Proof.

Ausgabe: `Nubo_Instagram_Bio_v1.md` (Texte zum Kopieren, mit Zeichenzahl) und `Nubo_Instagram_Bio_v1_Vorschau.png`
(alle fünf am Handy, mit Profilbild v2, Highlights und angepinnten Beiträgen).
Aufruf: python3 bio_v1.py   (braucht Node mit Playwright für die Vorschau)
"""
import base64
import io
import os
import subprocess
import tempfile

from PIL import Image

HIER = os.path.dirname(os.path.abspath(__file__))
NAME = 'Nubo_Instagram_Bio_v1'
PROFILBILD = os.path.join(HIER, 'Nubo_Instagram_Profilbild_v2.png')
MAX_NAME, MAX_BIO = 64, 150   # Instagram: Namensfeld 64, Bio 150 Zeichen (Zeilenumbruch zählt mit)

VARIANTEN = [
    dict(titel='Klar', hebel='Was, für wen, wie in drei Zeilen (Hormozi: Traumergebnis, wenig Aufwand); '
                             '„persönlich geprüft“ als Beleg (Autorität)',
         name='Nubo · Beauty & Wellness Österreich',
         bio='Ausgewählte Adressen für Haut, Haare & Körper.\n'
             'Punkte sammeln, bei allen Partnern einlösen.\n'
             'Jede Adresse persönlich geprüft.\n'
             '↓ Einladung anfragen'),
    dict(titel='Kreis', hebel='Zugehörigkeit (Cialdini „Unity“, Godin „Leute wie wir“); Stufe als Ziel '
                              '(Zielgradient)',
         name='Nubo · Wellness Club Österreich',
         bio='Ein Kreis für alle, die sich Zeit für sich nehmen.\n'
             'Ausgewählte Salons, Studios & Hotels.\n'
             'Mit jedem Besuch eine Stufe höher.\n'
             '↓ Einladung anfragen'),
    dict(titel='Warum', hebel='Erst das Warum (Sinek), der Leitsatz der Marke; danach das Was in einer Zeile',
         name='Nubo · Beauty, Spa & Wellness',
         bio='Zeit für deinen Körper ist der neue Luxus.\n'
             'Ausgewählte Adressen in ganz Österreich.\n'
             'Punkte sammeln, aufsteigen, entdecken.\n'
             '↓ Einladung anfragen'),
    dict(titel='Passt zu dir', hebel='Weniger Auswahlstress (Sutherland): Nubo zeigt nur, was passt; '
                                     'konkrete Beispiele statt Abstraktion',
         name='Nubo · Beauty, Pilates & Spa Österreich',
         bio='Nur Adressen, die wirklich zu dir passen.\n'
             'Von Facial bis Pilates, jede persönlich geprüft.\n'
             'Bei jedem Besuch Punkte.\n'
             '↓ Jetzt entdecken'),
    dict(titel='Jeder Besuch zählt', hebel='Kurzer Hook, dann Status ohne Geld (Vorrang statt Rabatt, '
                                           'Veblen/Quiet Luxury); Zielgradient',
         name='Nubo · Wellness & Beauty Club',
         bio='Jeder Besuch zählt.\n'
             'Punkte sammeln, bei allen Partnern einlösen.\n'
             'Ab einer Stufe Vorrang bei beliebten Terminen.\n'
             '↓ Einladung anfragen'),
]
LINKS = [('nubobalance.com', 'Einladung anfragen'), ('nubobalance.com/partner', 'Für Studios, Salons und Hotels')]
HIGHLIGHTS = [('Warum Nubo', 'die Idee und wer dahintersteht (im Video: „My Story“)'),
              ('Partner', 'ausgewählte Adressen, je eine Story pro Partner („Client Wins“)'),
              ('Stimmen', 'Mitglieder erzählen von ihrem Besuch, erst wenn es echte gibt („Testimonials“)'),
              ('Einladung', 'so wirst du Mitglied, mit Link („Apply Now“)')]
ANGEPINNT = [('So funktioniert Nubo', 'Punkte, Stufen, einlösen bei allen Partnern (im Video: „Your Offer“)'),
             ('Ein Besuch bei …', 'eine echte Kundin oder ein Partner erzählt („Your Best Client Stories“)'),
             ('Warum es Nubo gibt', 'die Geschichte dahinter („Your Story“)')]


def zeichen(text):
    """Zeichen wie Instagram: Zeilenumbrüche zählen mit; „↓“ und „·“ sind je ein Zeichen."""
    return len(text)


def pruefen():
    verboten = ('Frauen', 'Rabatt', '€', 'Euro', 'gratis', 'Elite', 'Luxury', 'Lunora', 'Sie ', 'Ihr')
    for v in VARIANTEN:
        assert zeichen(v['name']) <= MAX_NAME, v['name']
        assert zeichen(v['bio']) <= MAX_BIO, (v['titel'], zeichen(v['bio']))
        assert v['bio'].count('\n') <= 3, v['titel']
        for w in verboten:
            assert w not in v['bio'] + v['name'], (v['titel'], w)


def markdown():
    z = ['# Nubo Instagram-Bio v1 (16.12.2026)', '',
         'Fünf Varianten nach dem Reel von @msdigitalsunshine (Profil-Pyramide, Transkript in '
         '`lunora/inspiration/msdigitalsunshine/`). Für Mitglieder per Du. Bio höchstens 150 Zeichen, Name höchstens '
         '64; der Name ist bei Instagram durchsuchbar, darum steht dort das Suchwort.', '']
    for i, v in enumerate(VARIANTEN, 1):
        z += [f'## Variante {i} · {v["titel"]}', '', f'*Hebel:* {v["hebel"]}', '',
              f'**Name** ({zeichen(v["name"])} Zeichen)', '', '```', v['name'], '```', '',
              f'**Bio** ({zeichen(v["bio"])} Zeichen)', '', '```', v['bio'], '```', '']
    z += ['## Für alle Varianten gleich', '', '**Links** (der erste steht in der Bio, der zweite unter „und 1 weiterer“):',
          '']
    z += [f'- `{u}`, Titel „{t}“' for u, t in LINKS]
    z += ['', '**Highlights** (vier wie im Video, Cover aus dem Linienfeld des Profilbilds):', '']
    z += [f'{i}. **{n}**: {b}' for i, (n, b) in enumerate(HIGHLIGHTS, 1)]
    z += ['', '**Angepinnt** (drei, nicht die meistgesehenen):', '']
    z += [f'{i}. **{n}**: {b}' for i, (n, b) in enumerate(ANGEPINNT, 1)]
    z += ['', '**Social Proof:** Bis es echte Stimmen oder Partnernamen gibt, trägt „ausgewählt“ bzw. „persönlich '
          'geprüft“ den Beleg. Keine erfundenen Zahlen. Sobald es Echtes gibt, ersetzt es die dritte Zeile.', '',
          '**Call-to-Action:** „Einladung anfragen“ passt zur geschlossenen Gesellschaft und funktioniert schon vor dem '
          'Start. Ist die App offen, „Mitglied werden“. Der Link muss auf eine Seite führen, auf der genau das geht.', '']
    with open(os.path.join(HIER, f'{NAME}.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(z))


def _daten_url(bild, fmt='PNG'):
    b = io.BytesIO()
    bild.save(b, fmt)
    return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()


def _esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def html():
    pb = Image.open(PROFILBILD).convert('RGB')
    avatar = _daten_url(pb.resize((240, 240), Image.LANCZOS))
    # Highlight-Cover: Ausschnitte aus dem Linienfeld (ohne Name)
    kacheln = [(0, 230, 340, 570), (0, 690, 390, 1080), (600, 0, 990, 390), (300, 690, 690, 1080)]
    cover = [_daten_url(pb.crop(k).resize((140, 140), Image.LANCZOS)) for k in kacheln]
    linie = _daten_url(pb.crop((0, 640, 330, 1080)).resize((240, 320), Image.LANCZOS))   # unter dem Namen
    link = ('<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#0A0A0A" stroke-width="2.2" '
            'stroke-linecap="round"><path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/>'
            '<path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/></svg>')
    spalten = []
    for i, v in enumerate(VARIANTEN, 1):
        hl = ''.join(f'<div class="hl"><img src="{c}"><span>{_esc(n)}</span></div>'
                     for c, (n, _) in zip(cover, HIGHLIGHTS))
        pins = (f'<div class="t t1"><b>So funktioniert Nubo</b></div>'
                f'<div class="t t2" style="background-image:linear-gradient(rgba(238,232,226,0) 30%,#EEE8E2 62%),'
                f'url({linie})"><b>Ein Besuch bei&nbsp;…</b></div>'
                f'<div class="t t3"><b>Warum es Nubo gibt</b></div>')
        spalten.append(f'''
<div class="sp"><div class="kopf">Variante {i} · {_esc(v["titel"])}<em>{zeichen(v["bio"])} / 150 Zeichen</em></div>
<div class="handy">
 <div class="oben"><img class="av" src="{avatar}"><div><div class="nm">{_esc(v["name"])}</div>
 <div class="st"><span><b>–</b>Beiträge</span><span><b>–</b>Follower</span><span><b>–</b>Gefolgt</span></div></div></div>
 <div class="bio">{_esc(v["bio"])}</div>
 <div class="ln">{link}<span>{LINKS[0][0]} und 1 weiterer</span></div>
 <div class="hls">{hl}</div>
 <div class="raster">{pins}</div>
</div></div>''')
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#EEE8E2;font-family:Inter,system-ui,sans-serif;color:#0A0A0A;padding:28px;width:{5 * 360 + 4 * 20 + 56}px}}
.reihe{{display:flex;gap:20px}}
.sp{{width:360px}}
.kopf{{font-size:13px;font-weight:600;margin:0 0 10px 4px;color:#3D2329;display:flex;justify-content:space-between}}
.kopf em{{font-style:normal;font-weight:400;color:#6F6D6B;margin-right:4px}}
.handy{{background:#fff;border-radius:22px;padding:18px 0 0;overflow:hidden;box-shadow:0 0 0 1px #DDD5CA}}
.oben{{display:flex;gap:16px;align-items:center;padding:0 16px}}
.av{{width:80px;height:80px;border-radius:50%;flex:none}}
.nm{{font-size:14px;font-weight:600;line-height:18px}}
.st{{display:flex;gap:18px;margin-top:6px;font-size:12px;color:#4A4846}}
.st b{{display:block;font-size:14px;color:#0A0A0A}}
.bio{{white-space:pre-line;font-size:13.5px;line-height:18px;padding:12px 16px 0}}
.ln{{display:flex;gap:5px;align-items:center;font-size:13px;font-weight:600;padding:4px 16px 0}}
.hls{{display:flex;gap:14px;padding:16px 16px 14px}}
.hl{{width:64px;text-align:center;font-size:11px}}
.hl img{{width:62px;height:62px;border-radius:50%;border:1px solid #DDD5CA;padding:2px;background:#fff}}
.hl span{{display:block;margin-top:4px;white-space:nowrap}}
.raster{{display:grid;grid-template-columns:repeat(3,1fr);gap:2px}}
.t{{aspect-ratio:3/4;display:flex;align-items:flex-end;padding:10px;background-size:cover;background-position:center}}
.t b{{font-size:13px;line-height:16px;font-weight:600}}
.t1{{background:#3D2329;color:#EEE8E2}} .t2{{background-color:#EEE8E2}} .t3{{background:#EAE1D8}}
</style></head><body><div class="reihe">{"".join(spalten)}</div></body></html>'''


def vorschau():
    with tempfile.TemporaryDirectory() as tmp:
        seite = os.path.join(tmp, 'v.html')
        with open(seite, 'w', encoding='utf-8') as f:
            f.write(html())
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({deviceScaleFactor:2,viewport:{width:1000,height:600}});"
              "await p.goto('file://'+process.argv[1]);await p.waitForLoadState('networkidle');"
              "await p.screenshot({path:process.argv[2],fullPage:true});await b.close();})();")
        subprocess.run(['node', '-e', js, seite, os.path.join(HIER, f'{NAME}_Vorschau.png')], check=True)


if __name__ == '__main__':
    pruefen()
    markdown()
    vorschau()
    for v in VARIANTEN:
        print(f'{v["titel"]:20s} Name {zeichen(v["name"]):2d}  Bio {zeichen(v["bio"]):3d}')
    print('fertig', NAME)
