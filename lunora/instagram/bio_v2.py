"""Nubo Instagram-Bio v2 (16.12.): fünf Varianten, nie gewinnorientiert.

Rückmeldung zu v1: „Es soll auf keinen Fall gewinnorientiert wirken, sondern so, dass Endkonsumenten denken, sie
bekommen exklusiven Zugriff und ausgewählte Locations.“ Darum in v2: keine Punkte, keine Stufen, kein Einlösen,
kein Vorrang, keine Angebote. Die Bio verkauft Zugang (geschlossener Kreis, auf Einladung) und Auswahl
(persönlich ausgewählte Locations). Aufbau weiter nach dem Reel von @msdigitalsunshine: Suchwort im Namen, Satz
„was du bekommst“, ein ehrlicher Beleg, ein nächster Schritt mit Link.

Ausgabe: `Nubo_Instagram_Bio_v2.md` und `Nubo_Instagram_Bio_v2_Vorschau.png`.
Aufruf: python3 bio_v2.py   (braucht Node mit Playwright für die Vorschau)
"""
import os
import subprocess
import tempfile

from PIL import Image

from bio_v1 import HIER, LINKS, MAX_BIO, MAX_NAME, PROFILBILD, _daten_url, _esc, zeichen

NAME = 'Nubo_Instagram_Bio_v2'
VARIANTEN = [
    dict(titel='Zugang', hebel='Zugang statt Vorteil: das Wort „Zugang“ macht aus einem Programm einen Kreis '
                               '(Cialdini: Knappheit über Exklusivität, nicht über Zahlen); „persönlich ausgewählt“ '
                               'als Beleg',
         name='Nubo · Beauty & Wellness Club Österreich',
         bio='Dein Zugang zu ausgewählten Locations.\n'
             'Beauty, Spa und Wellness in ganz Österreich.\n'
             'Jede Adresse persönlich ausgewählt.\n'
             '↓ Einladung anfragen'),
    dict(titel='Kreis', hebel='Geschlossene Gesellschaft (Cialdini „Unity“, Godin „Leute wie wir“): man will '
                              'dazugehören, nicht etwas bekommen',
         name='Nubo · Wellness Club Österreich',
         bio='Ein Kreis für alle, die sich Zeit für sich nehmen.\n'
             'Nur ausgewählte Salons, Spas und Hotels.\n'
             'Zugang nur für Mitglieder.\n'
             '↓ Einladung anfragen'),
    dict(titel='Warum', hebel='Erst das Warum (Sinek), der Leitsatz der Marke; danach Zugang und Auswahl',
         name='Nubo · Beauty, Spa & Wellness',
         bio='Zeit für deinen Körper ist der neue Luxus.\n'
             'Ausgewählte Locations, nur für Mitglieder.\n'
             'Persönlich geprüft, in ganz Österreich.\n'
             '↓ Einladung anfragen'),
    dict(titel='Passt zu dir', hebel='Verstanden werden (App-Erlebnis): Nubo zeigt nur, was zu dir passt; '
                                     '„handverlesen“ und „sichtbar nur für Mitglieder“ machen es privat',
         name='Nubo · Beauty, Pilates & Spa Österreich',
         bio='Nur Locations, die wirklich zu dir passen.\n'
             'Vom Facial bis zum Hotel-Spa, handverlesen.\n'
             'Sichtbar nur für Mitglieder.\n'
             '↓ Zugang anfragen'),
    dict(titel='Gästeliste', hebel='Insiderwissen und Neugier („die man kennen sollte“), Gästeliste als Bild für '
                                   'Zugang auf Einladung (Quiet Luxury, nie laut)',
         name='Nubo · Wellness & Beauty Club',
         bio='Die Adressen, die man kennen sollte.\n'
             'Salons, Studios & Hotels, persönlich ausgewählt.\n'
             'Zugang auf Einladung.\n'
             '↓ Auf die Gästeliste'),
]
HIGHLIGHTS = [('Warum Nubo', 'die Idee und wer dahintersteht (im Video: „My Story“)'),
              ('Locations', 'je eine Story pro ausgewählter Adresse: Raum, Atmosphäre, Menschen („Client Wins“)'),
              ('Stimmen', 'Mitglieder erzählen von ihrem Besuch, erst wenn es echte gibt („Testimonials“)'),
              ('Einladung', 'so bekommst du Zugang, mit Link („Apply Now“)')]
ANGEPINNT = [('Unsere Locations', 'die Auswahl als Bilderstrecke, das eigentliche Angebot (im Video: „Your Offer“)'),
             ('Ein Besuch bei …', 'eine echte Kundin oder eine Location erzählt („Your Best Client Stories“)'),
             ('Warum es Nubo gibt', 'die Geschichte dahinter („Your Story“)')]
NIE = ('Punkt', 'sammel', 'einlös', 'Stufe', 'Vorrang', 'Angebot', 'Vorteil', 'Bonus', 'Rabatt', 'gratis',
       'spar', 'gewinn', 'Gewinn', '€', 'Frauen', 'Elite', 'Luxury', 'Lunora')


def pruefen():
    for v in VARIANTEN:
        text = v['name'] + '\n' + v['bio']
        assert zeichen(v['name']) <= MAX_NAME, v['name']
        assert zeichen(v['bio']) <= MAX_BIO, (v['titel'], zeichen(v['bio']))
        assert v['bio'].count('\n') <= 3 and max(map(len, v['bio'].split('\n'))) <= 50, v['titel']
        for w in NIE:
            assert w not in text, (v['titel'], w)


def markdown():
    z = ['# Nubo Instagram-Bio v2 (16.12.2026)', '',
         'Fünf Varianten nach dem Reel von @msdigitalsunshine (Transkript in `lunora/inspiration/msdigitalsunshine/`). '
         'Nie gewinnorientiert: keine Punkte, Stufen, Angebote oder Vorteile. Die Bio verspricht Zugang und Auswahl. '
         'Für Mitglieder per Du. Bio höchstens 150 Zeichen, Name höchstens 64; der Name ist bei Instagram '
         'durchsuchbar, darum steht dort das Suchwort.', '']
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
    z += ['', '**Bewusst nicht im Profil:** Punkte, Stufen, Einlösen, Angebote, Vorrang. Das erleben Mitglieder erst '
          'in der App; nach außen zählt nur der Zugang.', '',
          '**Beleg:** Bis es echte Stimmen oder Namen von Locations gibt, tragen „persönlich ausgewählt“, „handverlesen“ '
          'und „nur für Mitglieder“ den Beleg. Keine erfundenen Zahlen.', '',
          '**Call-to-Action:** „Einladung anfragen“, „Zugang anfragen“ oder „Auf die Gästeliste“ funktionieren schon vor '
          'dem Start. Der Link muss auf eine Seite führen, auf der genau das geht.', '']
    with open(os.path.join(HIER, f'{NAME}.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(z))


def html():
    pb = Image.open(PROFILBILD).convert('RGB')
    avatar = _daten_url(pb.resize((240, 240), Image.LANCZOS))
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
        pins = (f'<div class="t t1"><b>{_esc(ANGEPINNT[0][0])}</b></div>'
                f'<div class="t t2" style="background-image:linear-gradient(rgba(238,232,226,0) 30%,#EEE8E2 62%),'
                f'url({linie})"><b>Ein Besuch bei&nbsp;…</b></div>'
                f'<div class="t t3"><b>{_esc(ANGEPINNT[2][0])}</b></div>')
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
        print(f'{v["titel"]:14s} Name {zeichen(v["name"]):2d}  Bio {zeichen(v["bio"]):3d}')
    print('fertig', NAME)
