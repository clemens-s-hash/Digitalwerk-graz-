#!/usr/bin/env python3
"""Lunora – gestaltete Broschüre Friseur, Version 3 (8 Seiten A4) im Design der lunoracare-Website
(Design-Plan „nubo health“: Inter Tight, Creme/Sand/Onyx, Materialstufen, Wallet-Handy).

Leitidee: wenig Text, viel Bild – jede Seite trägt genau eine Botschaft und lässt sich in Sekunden erfassen.
  1 Einladung        Nicht jeder Salon bekommt diese Broschüre.
  2 Warum Sie        Ausgewählt, nicht zufällig: unsere Mitglieder, Gesundheit als Statussymbol
  3 Lunora           So funktioniert es in 3 Schritten + eine App, die versteht
  4 Beispiel Julia   Ihre Stammkundin bucht mehr (Comic – Texte unverändert aus v2)
  5 Beispiel Mira    Eine neue Kundin kommt und bleibt (Comic – Texte unverändert aus v2)
  6 Statt Werbung    Lunora im Vergleich mit Anzeigen und UGC-Videos
  7 Gut für alle     Kundinnen, Salons und Studios + Bonus oder Rabatt (Sie entscheiden)
  8 Start            3 Schritte, Versprechen, Gespräch

Das genaue Angebot (Provision, Pakete, Preise) steht bewusst nicht in der Broschüre – es kommt ins Erstgespräch.
Bilder: design/img (Higgsfield, Nano Banana Pro) – Regeln in higgsfield/01_Friseur_Bildprompts.md.
Aufruf aus lunora/broschueren:  python3 design/build_friseur.py && node design/render.js"""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = 'Lunora_Broschuere_01_Friseur_v3.1'   # v2 und v3 bleiben als eigene PDFs erhalten
SALON = 'Salon Muster'          # Beispielname für die Test-Broschüre
STADT = 'Graz'
KAPITEL = ['Einladung', 'Warum Sie', 'Lunora', 'Beispiel Julia', 'Beispiel Mira', 'Statt Werbung', 'Gut für alle', 'Start']


def t(s):
    """Text → HTML: Platzhalter füllen, geschützte Leerzeichen, [Platzhalter] markieren."""
    s = s.replace('[Name des Betriebs]', SALON).replace('[Stadt]', STADT)
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]*)\]', r'<span class="ph">\1</span>', s)
    s = re.sub(r'(\d) (€|%|Min\.|Minuten|Sekunden|Punkte|Punkten|Wochen|Tagen|Farbterminen|Farbtermine)', '\\1\u00a0\\2', s)
    s = s.replace('z. B.', 'z.\u00a0B.').replace(' – ', '\u00a0– ')
    return s


# ----------------------------------------------------------------------------- Comic-Texte
# Panel: Titel, Ort, Bild, Bildausschnitt, Bildtext, Gedanke, Denkblase (Stil, Punkte), Lunora-Karte
JULIA = [
    dict(titel='Die Einladung', ort='Zu Hause', img='j1.jpg', pos='50% 50%',
         text='Julia ist auf eine Hochzeit eingeladen. Bis dahin will sie zur Farbe – und die Augenbrauen machen lassen.',
         denkt='Bis zur Hochzeit will ich frische Farbe – und schöne Augenbrauen.',
         bub=('left:3mm;top:3mm;width:37mm', ('right:-3.2mm;top:7mm', 'right:-6mm;top:10.5mm'))),
    dict(titel='Sie sieht Ihr Angebot', ort='Auf Lunora', img='j2.jpg', pos='50% 35%',
         text='Den Farbtermin bei Ihnen wollte sie sowieso buchen. Auf Lunora sieht sie: Mit einem Glossing dazu bekommt sie 70 Punkte.',
         denkt='Glossing wollte ich schon lange probieren. Mit Punkten erst recht!',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:7mm', 'right:-5.4mm;top:10.2mm')),
         karte=dict(c1=SALON, c2='Farbe + Glossing', pills=[('Bringt 70 Punkte', 'creme')], style='right:3mm;top:3mm')),
    dict(titel='Sie findet ein zweites Angebot', ort='Auf Lunora', img='j3.jpg', pos='50% 50%',
         text='In ihrem Kosmetikstudio fühlt sie sich nur wie eine Nummer. Auf Lunora findet sie ein anderes: Brow-Lifting statt Zupfen – mit ihren Punkten.',
         denkt='Brow-Lifting zum Preis vom Zupfen? Perfekt für die Hochzeit!',
         bub=('left:3mm;top:3mm;width:36mm', ('right:-3.2mm;top:7mm', 'right:-6mm;top:10.5mm')),
         karte=dict(c1='Kosmetikstudio ums Eck', c2='Brow-Lifting statt Zupfen', pills=[('Mit deinen Punkten', 'black')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie kommt zu Ihnen', ort='Bei Ihnen', img='j4.jpg', pos='50% 50%',
         text='Bei Ihnen nimmt Julia das Glossing dazu – zum vollen Preis. Ihr Team scannt ihren Code: Die 70 Punkte sind sofort auf ihrem Konto.',
         denkt='Dieser Glanz! Das Glossing nehme ich ab jetzt jedes Mal.',
         bub=('left:3mm;top:3mm;width:33mm', ('right:-3.2mm;top:9mm', 'right:-6mm;top:12.5mm')),
         karte=dict(big='+70 Punkte', c2=f'{SALON} · gutgeschrieben', pills=[], style='left:3mm;bottom:3mm')),
    dict(titel='Sie geht zum Brow-Lifting', ort='Kosmetikstudio', img='j5.jpg', pos='50% 20%',
         text='Ein paar Tage später im neuen Studio: Julia zahlt nur den Preis fürs Zupfen. Das Brow-Lifting bekommt sie für ihre Punkte.',
         denkt='Hier nimmt sich endlich jemand Zeit für mich.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:9mm', 'right:-6mm;top:12.5mm')),
         karte=dict(c1='Punkte eingelöst', c2='Brow-Lifting statt Zupfen', pills=[], check=True, style='left:3mm;bottom:3mm')),
    dict(titel='Sie bucht gleich wieder', ort='Kosmetikstudio', img='j6.jpg', pos='50% 50%',
         text='Julia ist begeistert und bucht gleich den nächsten Termin. Das Kosmetikstudio hat eine neue Stammkundin.',
         denkt='Hier komme ich auf jeden Fall wieder!',
         bub=('left:3mm;top:3mm;width:24.5mm', ('right:-3mm;top:1.5mm', 'right:-5.6mm;top:-.5mm')),
         karte=dict(c1='Nächster Termin', c2='in 6 Wochen · gebucht', pills=[], check=True, style='left:3mm;bottom:3mm')),
]

MIRA = [
    dict(titel='Sie sieht Ihr Angebot', ort='Auf Lunora', img='m1.jpg', pos='50% 50%',
         text='Auf Lunora sieht Mira Ihren Salon: Schnitt mit Glossing und Kopfmassage – das Upgrade gibt es für ihre Punkte.',
         denkt='Glossing und Kopfmassage zum Schnitt? Das probiere ich!',
         bub=('left:2.5mm;top:3mm;width:33mm', ('right:-3.2mm;top:10mm', 'right:-6mm;top:13.5mm')),
         karte=dict(c1=SALON, c2='Schnitt + Glossing + Kopfmassage', pills=[('Mit deinen Punkten', 'black')],
                    style='left:2.5mm;bottom:2.5mm;width:31mm')),
    dict(titel='Sie kommt zu Ihnen', ort='Bei Ihnen', img='m2.jpg', pos='50% 30%',
         text='Mira zahlt den Schnitt. Glossing und Kopfmassage bekommt sie für ihre Punkte – Lunora schreibt sie Ihnen gut.',
         denkt='So viel Zeit hat sich lange niemand für mich genommen.',
         bub=('left:2.5mm;bottom:2.5mm;width:40mm', ('right:15mm;top:-3.2mm', 'right:13mm;top:-6mm'))),
    dict(titel='Sie bucht wieder', ort='Bei Ihnen', img='m3.jpg', pos='40% 50%',
         text='Mira bucht gleich den nächsten Termin: Farbe mit Glossing, zum vollen Preis. Sie ist Ihre neue Stammkundin.',
         denkt='Die nächste Farbe mache ich hier.',
         bub=('right:2.5mm;bottom:2.5mm;width:30mm', ('left:5mm;top:-3.2mm', 'left:2mm;top:-6mm')),
         karte=dict(c1='Nächster Termin gebucht', c2='Farbe + Glossing · in 7 Wochen', pills=[], check=True,
                    style='right:2.5mm;top:2.5mm')),
]


# ----------------------------------------------------------------------------- Texte der übrigen Seiten
VERGLEICH = [   # Zeile, Anzeigen, UGC-Video, Lunora
    ('Sie zahlen', 'für Klicks, auch ohne Kundin', 'fürs Video, auch ohne Kundin', 'nur bei Erfolg'),
    ('Ihr Video läuft', 'solange Sie zahlen', 'auf Ihrem Account', 'bei Ihnen – und bei uns: Account, Story, App'),
    ('Es spricht', 'eine Anzeige', 'eine Creatorin', 'Creatorinnen aus Ihrer Zielgruppe'),
    ('Danach', 'Klick – und weg', 'Video – und vorbei', 'Punkte bringen sie wieder'),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('m2.jpg', '50% 25%', 'Kundinnen',
     'Fühlen sich verstanden, sammeln Punkte, steigen auf. Gratis – oder Premium für mehr.'),
    ('j4.jpg', '85% 30%', 'Salons und Studios',
     'Stammkundinnen buchen mehr, neue kommen dazu. Sie zahlen nur bei Erfolg.'),
]

START = [
    ('Wir richten Ihr Profil ein und beraten Sie', '15 Minuten. Profil, Fotos und Scan richten wir für Sie ein.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder z. B. ein 10er-Block. Wir zeigen Ihnen, was wirkt.'),
    ('Ihr Team scannt', '30 Sekunden pro Besuch. Fertig.'),
]

VERSPRECHEN = ['Keine Fixkosten', 'Bezahlung nur bei Erfolg', 'Monatlich kündbar', 'Stammkundinnen geschützt']


# ----------------------------------------------------------------------------- Bausteine
def pill(txt, kind='creme'):
    return f'<span class="pill {kind}">{t(txt)}</span>'


CHECK = ('<svg class="ck" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="6"/>'
         '<path d="M3.4 6.2l1.8 1.8 3.5-3.7" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def top(n):
    dots = ''.join(f'<i class="{"on" if i == n else ""}"></i>' for i in range(1, len(KAPITEL) + 1))
    return (f'<header class="top"><div class="logo">lunoracare</div>'
            f'<div class="prog"><span>{KAPITEL[n - 1]}</span><span class="dots">{dots}</span></div></header>')


def foot(n):
    return (f'<div class="foot"><span><b>lunoracare</b></span>'
            f'<span>{n} / {len(KAPITEL)}</span></div>')


def wallet():
    rows = [(SALON, 'Farbe & Glossing', '+70'), ('Kosmetikstudio', 'Augenbrauen', '+25')]
    zuletzt = ''.join(f'<div class="wrow"><div><b>{a}</b><span>{b}</span></div><em>{c}</em></div>' for a, b, c in rows)
    return f'''
<div class="phone"><div class="screen">
  <div class="sbar"><span>9:41</span><span class="isl"></span><span>●●●</span></div>
  <div class="wtitle">Wallet</div>
  <div class="wcard">
    <div class="wtop"><span>lunoracare</span><span>Travertin</span></div>
    <div class="wpts">2.440</div><div class="wsub">Punkte</div>
    <div class="wbar"><i style="width:97.6%"></i></div>
    <div class="wnext">Noch 60 bis Marmor</div>
  </div>
  <div class="wtip"><b>{SALON}: Farbe + Glossing</b>{pill('Bringt 70 Punkte')}</div>
  <div class="wlab">Zuletzt</div>{zuletzt}
</div></div>'''


def bubble(name, text, spec):
    style, (d1, d2) = spec
    return (f'<div class="bub" style="{style}"><div class="bl">{name} denkt</div><p>{t(text)}</p>'
            f'<i class="d1" style="{d1}"></i><i class="d2" style="{d2}"></i></div>')


def karte(k):
    if not k:
        return ''
    kopf = f'<div class="ct">lunoracare</div>'
    if 'big' in k:
        inner = f'<div class="cbig">{CHECK}{t(k["big"])}</div><div class="c2">{t(k["c2"])}</div>'
    else:
        ck = CHECK if k.get('check') else ''
        inner = f'<div class="c1">{ck}{t(k["c1"])}</div><div class="c2">{t(k["c2"])}</div>'
    pills = ''.join(pill(a, b) for a, b in k['pills'])
    return f'<div class="chip" style="{k["style"]}">{kopf}{inner}<div class="cp">{pills}</div></div>'


def panel(i, p, name, h):
    return (f'<figure class="pan"><div class="phd"><span class="n">{i}</span><b>{t(p["titel"])}</b><em>{t(p["ort"])}</em></div>'
            f'<div class="pimg" style="height:{h}"><img src="img/{p["img"]}" style="object-position:{p["pos"]}">'
            f'{bubble(name, p["denkt"], p["bub"])}{karte(p.get("karte"))}</div>'
            f'<figcaption>{t(p["text"])}</figcaption></figure>')


def figur(k, name, rolle):
    return f'<div class="fig"><img src="img/fig_{k}.jpg"><span><b>{name}</b>{rolle}</span></div>'


def stats(titel, rows, notiz, extra=''):
    cells = ''.join(f'<div class="st"><b>{t(a)}</b><span>{t(b)}</span></div>' for a, b in rows)
    return (f'<div class="gainbox"><div class="gh"><div class="lab">{titel}</div>'
            f'<small>{t(notiz)}</small></div><div class="sts">{cells}</div>{extra}</div>')


# ----------------------------------------------------------------------------- Seiten
def seite1():
    return f'''
<section class="page p1">
  <header class="top"><div class="logo">lunoracare</div>{pill('Persönliche Einladung', 'sand')}</header>
  <h1 class="mega">Wir stellen uns vor.</h1>
  <p class="sub">Und zeigen Ihnen, wofür lunoracare steht.</p>
  <div class="cvis"><img src="img/cover.jpg">
    <div class="invite"><b>Persönliche Einladung</b>
      <span class="is">Sie sind ein ausgewählter Salon von lunoracare.</span></div>
  </div>
</section>'''


def seite2():
    trio = [('Ausgewählte Salons', 'Nur ein Bruchteil der Salons kommt für uns in Frage – unsere Community soll genau '
                                   'das finden, wonach sie sucht. Sie haben unser Auswahlverfahren bestanden.'),
            ('Ihre Wunschkundinnen', 'Jedes Mitglied ist eine Kundin, wie Sie sie sich wünschen.'),
            ('Sie prägen Lunora', 'Ihr Salon zeigt, wofür wir stehen. Darum ist uns Ihre Mitgliedschaft wichtig.')]
    trio = ''.join(f'<div><span class="tn">0{i + 1}</span><h3>{t(a)}</h3><p>{t(b)}</p></div>' for i, (a, b) in enumerate(trio))
    return f'''
<section class="page p2">
  {top(2)}
  <h2 class="big">Unsere Mitglieder sind wählerisch.<br>Darum sind wir es auch.</h2>
  <div class="wide"><img src="img/zielgruppe.jpg"></div>
  <div class="split">
    <div class="state"><b>Seinem Körper etwas Gutes zu tun, wird immer beliebter.</b>
      <small>Für immer mehr Menschen gehört Wellness zu dem, wer sie sind. McKinsey, Future of Wellness</small></div>
    <div class="body"><p>{t('Gesundheit ist das Schönste, was man sich schenken kann. Immer mehr Frauen nehmen sich bewusst Zeit für ihren Körper – für Pflege, Bewegung und Momente nur für sich.')}</p>
      <p>{t('Dafür suchen sie Adressen, denen sie vertrauen. Genau diese Frauen bringt Lunora zu Ihnen.')}</p></div>
  </div>
  <div class="trio">{trio}</div>
  {foot(2)}
</section>'''


def seite3():
    swatch = ''.join(f'<span class="sw {c}"><i></i>{n}</span>' for n, c in
                     [('Sand', 'sand'), ('Travertin', 'trav'), ('Marmor', 'marm'), ('Onyx', 'onyx')])
    schritte = [('Sie zahlt wie immer.', 'Ihr Team scannt ihren Code. 30 Sekunden.', ''),
                ('Sie sammelt Punkte.', 'Bei Ihnen und allen Partnern – und steigt auf:', f'<div class="sws">{swatch}</div>'),
                ('Sie gönnt sich ein Upgrade.', 'Bei einem Partner. Lunora schreibt ihm die Punkte gut.', '')]
    schritte = ''.join(f'<div class="ls"><span class="bn">{i + 1}</span><div><h3>{t(a)}</h3><p>{t(b)}</p>{x}</div></div>'
                       for i, (a, b, x) in enumerate(schritte))
    chip = karte(dict(c1='Passt zu dir', c2=f'{SALON} · Balayage', pills=[], check=True, style='left:4mm;bottom:9mm'))
    return f'''
<section class="page p3">
  {top(3)}
  <div class="lab first">So funktioniert Lunora</div>
  <h2 class="big">Ein Club für die besten Adressen.</h2>
  <div class="lgrid">
    <div class="lsteps">{schritte}</div>
    <div class="stage">{wallet()}{chip}</div>
  </div>
  <div class="exp">
    <div><h3 class="xl">Ausgewählte Salons für ausgewählte Kundinnen.</h3>
      <p>{t('Wir achten darauf, dass unsere Salons genau den Wünschen unserer Kundinnen entsprechen. So erreichen Sie auf Lunora nur Menschen, die wirklich Ihre Zielgruppe sind.')}</p></div>
    <div class="bigstat"><b>71&nbsp;%</b><span>{t('erwarten persönliche Angebote. 76 % ärgern sich, wenn sie fehlen.')}</span>
      <small>McKinsey, Next in Personalization 2021</small></div>
  </div>
  {foot(3)}
</section>'''


def seite4():
    pans = ''.join(panel(i + 1, p, 'Julia', '45.6mm') for i, p in enumerate(JULIA))
    box = stats('Das bringt Ihnen Julia', [
        ('+245 €', 'mehr Umsatz im Jahr – nur durchs Glossing'),
        ('30 Sekunden', 'pro Besuch: Ihr Team scannt'),
        ('0 € Werbung', 'Lunora zeigt ihr das Extra'),
    ], 'Beispielrechnung: 7 Farbtermine, Glossing à 35 €',
        '<div class="next">Und umgekehrt? Kundinnen anderer Partner entdecken Ihren Salon – wie Mira. <b>Seite 5 →</b></div>')
    return f'''
<section class="page p4">
  {top(4)}
  <div class="chead">
    <div><div class="lab">Beispiel 1 · Ihre Stammkundin</div>
      <h2 class="big">Ihre Stammkundin Julia bucht mehr.</h2>
      <p class="intro">{t('Julia, 34, ist seit zwei Jahren Stammkundin bei Ihnen und kommt alle sieben Wochen zur Farbe.')}</p></div>
    <div class="figs">{figur('julia', 'Julia, 34', 'Ihre Stammkundin')}{figur('daniel', 'Daniel', 'Ihr Salon')}</div>
  </div>
  <div class="grid2">{pans}</div>
  {box}
  {foot(4)}
</section>'''


def seite5():
    pans = ''.join(panel(i + 1, p, 'Mira', '118mm') for i, p in enumerate(MIRA))
    box = stats('Das bringt Ihnen Mira', [
        ('+1.960 €', 'Umsatz im ersten Jahr: 7 Farbtermine mit Glossing'),
        ('Nur bei Erfolg', 'Sie zahlen nur, wenn eine neue Kundin kommt'),
        ('0 € fürs Upgrade', 'Lunora schreibt Ihnen die Punkte gut'),
    ], 'Beispielrechnung',
        '<div class="next">Einmal erlebt, will sie nicht mehr zurück. <b>Darum bleibt Mira.</b></div>')
    return f'''
<section class="page p5">
  {top(5)}
  <div class="chead">
    <div><div class="lab">Beispiel 2 · Ihre neue Kundin</div>
      <h2 class="big">Mira wird Ihre neue Kundin – und bleibt.</h2>
      <p class="intro">{t('Mira, 41, war noch nie bei Ihnen. Sie ist Stammkundin im Kosmetikstudio ums Eck – mit ihrem Friseur ist sie unzufrieden.')}</p></div>
    <div class="figs">{figur('mira', 'Mira, 41', 'Neue Kundin')}{figur('daniel', 'Daniel', 'Ihr Salon')}</div>
  </div>
  <div class="grid3">{pans}</div>
  {box}
  <div class="band"><b>+2.205&nbsp;€</b><p><strong>Julia und Mira zusammen – im ersten Jahr.</strong><br>
    {t('Ohne einen Cent für Werbung.')}<small>Beispielrechnung von Seite 4 und 5</small></p></div>
  {foot(5)}
</section>'''


def seite6():
    kopf = ('<div class="c h"></div><div class="c h">Anzeigen</div><div class="c h">UGC-Video</div>'
            '<div class="c h lu first">lunoracare</div>')
    zeilen = ''
    for i, (z, a, u, l) in enumerate(VERGLEICH):
        last = ' last' if i == len(VERGLEICH) - 1 else ''
        zeilen += (f'<div class="c rl">{t(z)}</div><div class="c">{t(a)}</div><div class="c">{t(u)}</div>'
                   f'<div class="c lu{last}">{CHECK}<span>{t(l)}</span></div>')
    return f'''
<section class="page p6 dark">
  {top(6)}
  <div class="lab first">Statt Werbung</div>
  <h2 class="big">Werbung wird weggewischt.<br>Empfehlungen nicht.</h2>
  <div class="adtop">
    <div class="adimg"><img src="img/creator.jpg"></div>
    <div class="bigstat"><b>83&nbsp;%</b><span>{t('vertrauen Empfehlungen von Menschen, die sie kennen – Werbung deutlich weniger.')}</span>
      <small>Nielsen, Global Trust in Advertising 2015</small></div>
  </div>
  <div class="cmp">{kopf}{zeilen}</div>
  <p class="note">{t('Video und Creatorinnen: im Marketingpaket, einmalig oder laufend. Details zeigen wir Ihnen persönlich.')}</p>
  {foot(6)}
</section>'''


def seite7():
    vorteile = ''.join(f'<li>{CHECK}<span>{t(v)}</span></li>' for v in [
        'Der Wert Ihrer Arbeit bleibt erhalten.',
        'Kundinnen warten nicht auf die nächste Aktion.',
        'Ihre Kundin fühlt sich beschenkt – nicht rabattiert.',
        'Sie lernt Neues kennen und bucht es wieder.'])
    who = ''.join(f'<div class="wc"><img src="img/{img}" style="object-position:{pos}"><div><h3>{t(a)}</h3><p>{t(b)}</p></div></div>'
                  for img, pos, a, b in FUER_ALLE)
    return f'''
<section class="page p7">
  {top(7)}
  <div class="lab first">Gut für alle</div>
  <h2 class="big">Alle gewinnen.<br>Darum funktioniert es.</h2>
  <div class="who">{who}</div>
  <div class="bonus">
    <div class="bhead"><div class="lab">Bonus oder Rabatt?</div>
      <h3 class="xl">Sie entscheiden selbst über Ihr Angebot.</h3>
      <p class="klein">{t('Sie wählen Bonus oder Rabatt – oder kombinieren beides: z. B. einen größeren Bonus und darauf einen Rabatt, den es sonst nicht gibt.')}</p>
      <div class="lab vt">Was ein Bonus bringt</div>
      <ul class="vorteile">{vorteile}</ul></div>
    <div class="vs">
      <div class="rab"><div class="lab">Rabatt</div><h4>{t('Balayage 196 € statt 245 €')}</h4>
        <p>{t('Die Kundin merkt sich 196 €.')}</p></div>
      <div class="bon"><div class="lab">Bonus</div><h4>{t('Balayage 245 € + Glossing gratis')}</h4>
        <p>{t('Die Kundin merkt sich 245 € – Ihr Preis bleibt Ihr Preis.')}</p></div>
    </div>
  </div>
  {foot(7)}
</section>'''


def seite8():
    steps = ''.join(f'<div class="step"><span class="bn">{i + 1}</span><div><h3>{t(a)}</h3><p>{t(b)}</p></div></div>'
                    for i, (a, b) in enumerate(START))
    proms = ''.join(f'<span class="prom">{CHECK}{t(v)}</span>' for v in VERSPRECHEN)
    return f'''
<section class="page p8">
  {top(8)}
  <div class="sgrid">
    <div><div class="lab first">So einfach geht's</div>
      <h2 class="big">Drei Schritte.<br>Den Rest machen wir.</h2>
      <div class="steps">{steps}</div></div>
    <div class="simg"><img src="img/m3.jpg"></div>
  </div>
  <div class="proms">{proms}</div>
  <div class="close">
    <h2>{t('Spricht etwas dagegen, dass wir Ihnen in 15 Minuten zeigen, wie das für [Name des Betriebs] aussieht?')}</h2>
    <p>{t('Wir bringen ein Geschenk mit: Ihre Leerstands-Rechnung – wie viel Umsatz in leeren Terminen liegt. Sie gehört Ihnen, auch wenn Sie nicht mitmachen.')}</p>
    <div class="cfoot"><span class="btn light">Gespräch vereinbaren</span>
      <span class="contact">{t('[Ihr Ansprechpartner] · [Telefon] · [E-Mail]')}</span>
      <span class="frei">Ob Sie dabei sind, entscheiden natürlich Sie.</span></div>
  </div>
  {foot(8)}
</section>'''


CSS = open(os.path.join(HERE, 'broschuere.css')).read()


def main():
    seiten = [seite1, seite2, seite3, seite4, seite5, seite6, seite7, seite8]
    doc = (f'<!doctype html><html lang="de"><head><meta charset="utf-8">'
           f'<title>Lunora – Einladung für Friseursalons</title><style>{CSS}</style></head><body>'
           f'{"".join(s() for s in seiten)}</body></html>')
    out = os.path.join(HERE, NAME + '.html')
    open(out, 'w').write(doc)
    print(out)


if __name__ == '__main__':
    main()
