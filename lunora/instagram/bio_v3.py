"""Nubo Instagram-Bio v3 (16.12.): fünf Varianten auf Englisch, mit Überbegriff statt Branchen.

Rückmeldung zu v2: „es soll englisch sein und nicht direkt wellness spa beauty ansprechen, eher einen Überbegriff“.
Darum in v3: Bio und Name auf Englisch, als Überbegriff „Self-Care“ (auch das Suchwort im Namen), dazu „places“
statt Branchen. Weiter wie v2: nie gewinnorientiert, nur Zugang (circle, members only, by invitation) und Auswahl
(hand-picked, personally selected). Aufbau nach dem Reel von @msdigitalsunshine.

Ausgabe: `Nubo_Instagram_Bio_v3.md` und `Nubo_Instagram_Bio_v3_Vorschau.png`.
Aufruf: python3 bio_v3.py   (braucht Node mit Playwright für die Vorschau)
"""
import os
import re
import subprocess
import tempfile

import bio_v2 as v2
from bio_v1 import HIER, MAX_BIO, MAX_NAME, zeichen

NAME = 'Nubo_Instagram_Bio_v3'
VARIANTEN = [
    dict(titel='Access', hebel='„Your access“: Zugang statt Vorteil; „personally selected“ als Beleg (Autorität)',
         name='Nubo · Self-Care Club Austria',
         bio='Your access to hand-picked places.\n'
             'Self-care, curated across Austria.\n'
             'Every address personally selected.\n'
             '↓ Request an invitation'),
    dict(titel='Circle', hebel='Geschlossene Gesellschaft (Cialdini „Unity“, Godin „people like us“): dazugehören, '
                               'nicht etwas bekommen',
         name='Nubo · Private Self-Care Club',
         bio='A circle for people who make time for themselves.\n'
             'Only hand-picked places, across Austria.\n'
             'Access for members only.\n'
             '↓ Request an invitation'),
    dict(titel='Why', hebel='Erst das Warum (Sinek), der Leitsatz der Marke auf Englisch; danach Zugang und Auswahl',
         name='Nubo · Curated Self-Care',
         bio='Time for yourself is the new luxury.\n'
             'Selected places, for members only.\n'
             'Personally chosen, across Austria.\n'
             '↓ Request an invitation'),
    dict(titel='Made for you', hebel='Verstanden werden (App-Erlebnis): nur, was zu dir passt; „one by one“ zeigt '
                                     'die Sorgfalt, „members only“ macht es privat',
         name='Nubo · Self-Care Austria',
         bio='Only places that truly fit you.\n'
             'Hand-picked, one by one.\n'
             'Visible to members only.\n'
             '↓ Request access'),
    dict(titel='Guest list', hebel='Insiderwissen und Neugier („worth knowing“), Gästeliste als Bild für Zugang auf '
                                   'Einladung (Quiet Luxury, nie laut)',
         name='Nubo · The Self-Care Club',
         bio='The places worth knowing.\n'
             'Hand-picked across Austria.\n'
             'Access by invitation.\n'
             '↓ Join the guest list'),
]
LINKS = [('nubobalance.com', 'Request an invitation'), ('nubobalance.com/partner', 'For partners')]
HIGHLIGHTS = [('Why Nubo', 'die Idee und wer dahintersteht (im Video: „My Story“)'),
              ('Places', 'je eine Story pro ausgewähltem Ort: Raum, Atmosphäre, Menschen („Client Wins“)'),
              ('Voices', 'Mitglieder erzählen von ihrem Besuch, erst wenn es echte gibt („Testimonials“)'),
              ('Invitation', 'so bekommst du Zugang, mit Link („Apply Now“)')]
ANGEPINNT = [('Our Places', 'die Auswahl als Bilderstrecke, das eigentliche Angebot (im Video: „Your Offer“)'),
             ('A Visit to …', 'eine echte Kundin oder ein Ort erzählt („Your Best Client Stories“)'),
             ('Why Nubo Exists', 'die Geschichte dahinter („Your Story“)')]
# Gewinn-Wörter und Branchen, die nicht vorkommen dürfen (ganze Wörter, ohne Groß/klein)
NIE = ('point', 'points', 'reward', 'rewards', 'perk', 'perks', 'deal', 'deals', 'offer', 'offers', 'discount',
       'earn', 'redeem', 'tier', 'tiers', 'level', 'levels', 'priority', 'save', 'free', 'bonus', 'cashback',
       'wellness', 'spa', 'spas', 'beauty', 'salon', 'salons', 'studio', 'studios', 'hotel', 'hotels', 'facial',
       'women', 'elite', 'lunora')


def pruefen():
    for v in VARIANTEN:
        text = v['name'] + '\n' + v['bio']
        assert zeichen(v['name']) <= MAX_NAME, v['name']
        assert zeichen(v['bio']) <= MAX_BIO, (v['titel'], zeichen(v['bio']))
        assert v['bio'].count('\n') <= 3 and max(map(len, v['bio'].split('\n'))) <= 50, v['titel']
        woerter = set(re.findall(r"[a-zäöüß]+", text.lower()))
        assert not woerter & set(NIE), (v['titel'], woerter & set(NIE))


def markdown():
    z = ['# Nubo Instagram-Bio v3 (16.12.2026)', '',
         'Fünf Varianten auf Englisch nach dem Reel von @msdigitalsunshine (Transkript in '
         '`lunora/inspiration/msdigitalsunshine/`). Überbegriff „Self-Care“ statt Beauty, Spa oder Wellness; „places“ '
         'statt Branchen. Nie gewinnorientiert: keine Points, Rewards, Tiers oder Perks, nur Zugang und Auswahl. Bio '
         'höchstens 150 Zeichen, Name höchstens 64; der Name ist bei Instagram durchsuchbar, darum steht dort '
         '„Self-Care“.', '']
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
    z += ['', '**Überbegriff:** „Self-Care“ fasst Haut, Haare, Körper, Bewegung und Auszeiten zusammen und wird auf '
          'Instagram gesucht. Alternative wäre „Wellbeing“, das klingt aber schon nach Wellness.', '',
          '**Bewusst nicht im Profil:** Points, Rewards, Tiers, Perks, Offers. Das erleben Mitglieder erst in der App; '
          'nach außen zählt nur der Zugang.', '',
          '**Beleg:** Bis es echte Stimmen oder Namen von Orten gibt, tragen „hand-picked“, „personally selected“ und '
          '„members only“ den Beleg. Keine erfundenen Zahlen.', '',
          '**Call-to-Action:** „Request an invitation“, „Request access“ oder „Join the guest list“ funktionieren schon '
          'vor dem Start. Der Link muss auf eine Seite führen, auf der genau das geht.', '']
    with open(os.path.join(HIER, f'{NAME}.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(z))


def html():
    """Handy-Vorschau wie v2, mit den englischen Texten."""
    v2.VARIANTEN, v2.HIGHLIGHTS, v2.ANGEPINNT = VARIANTEN, HIGHLIGHTS, ANGEPINNT
    seite = v2.html()
    assert seite.count('Ein Besuch bei&nbsp;…') == 5
    return seite.replace('Ein Besuch bei&nbsp;…', 'A visit to&nbsp;…')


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
