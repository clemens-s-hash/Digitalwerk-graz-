#!/usr/bin/env python3
"""Lunora – Broschüre 02 Beauty & Kosmetik (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Aufbau wie beim Friseur, neue Bilder und Texte (Fassung 2 aus Lunora_Angebote_und_Comics_v4.md):
  4 Beispiel Hannah  Stammkundin vergleicht Nagelstudios, ihr fehlen 80 Punkte → bucht bei Ihnen das Glow-Finish dazu
  5 Beispiel Selin   neue Kundin vergleicht Kosmetikstudios → wählt Sie wegen Ihres Angebots (4 Panels, 2 × 2)
Neu gegenüber dem Friseur: die Vergleichskarte (drei Anbieter, Sterne, Preis – in Lunora leuchtet einer hervor).
build_friseur.py bleibt unverändert; Zusatz-CSS steht in nischen.css.
Bilder: design/img_kosmetik (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen).
Aufruf aus lunora/broschueren:  python3 design/build_kosmetik.py && node design/render.js Lunora_Broschuere_02_Beauty_Kosmetik_v1.0"""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = 'Lunora_Broschuere_02_Beauty_Kosmetik_v1.0'
BILDER = 'img_kosmetik'
STUDIO = 'Studio Muster'          # Beispielname für die Test-Broschüre
STADT = 'Graz'
KAPITEL = ['Einladung', 'Warum Sie', 'Ihre Kundinnen', 'Beispiel Hannah', 'Beispiel Selin', 'Statt Werbung', 'Gut für alle', 'Start']


def t(s):
    """Text → HTML: Platzhalter füllen, geschützte Leerzeichen, [Platzhalter] markieren."""
    s = s.replace('[Name des Betriebs]', STUDIO).replace('[Stadt]', STADT)
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]*)\]', r'<span class="ph">\1</span>', s)
    s = re.sub(r'(\d) (€|%|Min\.|Minuten|Sekunden|Punkte|Punkten|Wochen|Tagen|Termine)', '\\1\u00a0\\2', s)
    s = s.replace('z. B.', 'z.\u00a0B.').replace(' – ', '\u00a0– ')
    return s


# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
# Anbieter: Name, Sterne, Preis. In der Lunora-Ansicht trägt einer das Angebot.
NAGEL = [('Nails am Platz', '4,8', '48 €'), ('Nagelstudio ums Eck', '4,7', '45 €'), ('Nail Lounge', '4,9', '50 €')]
LASH = [('Lash & Brow Bar', '4,8', '64 €'), (STUDIO, '4,8', '65 €'), ('Beauty Atelier', '4,7', '69 €')]

# ----------------------------------------------------------------------------- Comic-Texte
# Panel: Titel, Ort, Bild, Bildausschnitt, Bildtext, Gedanke, Denkblase (Stil, Punkte), Lunora-Karte, Vergleichskarte
HANNAH = [
    dict(titel='Der Anlass', ort='Zu Hause', img='h1.jpg', pos='50% 40%',
         text='In drei Wochen ist Hannahs Sponsion – mit Fotos für die ganze Familie.',
         denkt='Für die Fotos will ich auch schöne Nägel.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:7mm', 'right:-6mm;top:10.5mm'))),
    dict(titel='Sie vergleicht', ort='Auf dem Sofa', img='h2.jpg', pos='50% 35%',
         text='Drei Nagelstudios in der Nähe – alle ähnlich teuer, alle gut bewertet.',
         denkt='Welches soll ich nehmen?',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='Gel-Maniküre · in der Nähe', rows=NAGEL, style='left:3mm;bottom:3mm;width:43mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='h3.jpg', pos='50% 35%',
         text='Auf Lunora hat eines der drei ein Angebot. Ihr fehlen nur noch 80 Punkte.',
         denkt='Damit ist klar, wohin ich gehe.',
         bub=('left:3mm;top:2.3mm;width:34mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Gel-Maniküre', rows=NAGEL, lu=True, on='Nagelstudio ums Eck',
                  angebot='Gel zum Preis vom Lack + French',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 80 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:43mm')),
    dict(titel='Sie bucht bei Ihnen', ort='Auf Lunora', img='h4.jpg', pos='50% 35%',
         text='Die Gesichtsbehandlung bucht sie sowieso – das Glow-Finish bringt 80 Punkte.',
         denkt='Perfekt – und mit den Punkten steige ich auch noch auf. Dann warten noch bessere Angebote.',
         bub=('left:3mm;top:3mm;width:40mm', ('right:-3.2mm;top:8mm', 'right:-6mm;top:11.5mm')),
         karte=dict(c1=STUDIO, c2='Gesichtsbehandlung + Glow-Finish', pills=[('Bringt 80 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Bei Ihnen', ort='Bei Ihnen', img='h5.jpg', pos='50% 45%',
         text='Hannah zahlt das Glow-Finish zum vollen Preis. Ihr Team scannt – fertig.',
         denkt='So glatt war meine Haut noch nie.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(big='+80 Punkte', c2=f'{STUDIO} · gutgeschrieben', pills=[], style='left:3mm;bottom:3mm')),
    dict(titel='Die Sponsion', ort='In der Aula', img='h6.jpg', pos='50% 30%',
         text='Frische Haut, schöne Nägel – auf jedem Foto.',
         denkt='Das Glow-Finish gehört ab jetzt dazu.',
         bub=('right:2.5mm;top:2.5mm;width:22mm', ('left:-2.8mm;top:9mm', 'left:-4.4mm;top:12.6mm')),
         karte=dict(c1='Nächster Termin gebucht', c2='Gesicht + Glow-Finish · in 6 Wochen', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

SELIN = [
    dict(titel='Sie vergleicht', ort='In der Straßenbahn', img='s1.jpg', pos='50% 35%',
         text='Drei Studios, alle um 65 €, alle mit guten Bewertungen.',
         denkt='Welches ist wirklich gut?',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='Lash-Lifting · in der Nähe', rows=LASH, style='left:3mm;bottom:3mm;width:38mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='s2.jpg', pos='50% 35%',
         text='Bei Ihnen gibt es das Lash-Lifting zum Preis vom Färben – mit ihren Punkten.',
         denkt='18 € statt 65 €? Entschieden.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Lash-Lifting', rows=LASH, lu=True, on=STUDIO, neu='18 €',
                  angebot='Lash-Lifting zum Preis vom Färben', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:3mm;width:38mm')),
    dict(titel='Sie kommt zu Ihnen', ort='Bei Ihnen', img='s3.jpg', pos='50% 40%',
         text='Selin zahlt das Färben, das Lifting übernehmen ihre Punkte. Lunora schreibt sie Ihnen gut.',
         denkt='Ich wache auf und sehe aus wie geschminkt.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Punkte eingelöst', c2='Lash-Lifting statt Färben', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie bleibt', ort='Bei Ihnen', img='s4.jpg', pos='50% 35%',
         text='Selin kommt jetzt alle sieben Wochen – zum vollen Preis. Dazu einmal die Gesichtsbehandlung.',
         denkt='Endlich habe ich meine Kosmetikerin.',
         bub=('left:3mm;top:3mm;width:28mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Nächster Termin gebucht', c2='Lash-Lifting · in 7 Wochen', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]


# ----------------------------------------------------------------------------- Texte der übrigen Seiten
VERGLEICH = [   # Zeile, Anzeigen, UGC-Video, Lunora
    ('Sie zahlen', 'für Klicks, auch ohne Kundin', 'fürs Video, auch ohne Kundin', 'nur bei Erfolg'),
    ('Ihr Video läuft', 'solange Sie zahlen', 'bei Ihnen', 'bei Ihnen und allen Lunora-Kanälen'),
    ('Wer spricht', 'Anzeige', 'Creatorin', 'Creatorinnen aus Ihrer Zielgruppe'),
    ('Danach', 'Klick – und weg', 'Video – und vorbei', 'Punkte bringen sie wieder'),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('s4.jpg', '62% 30%', 'Kundinnen',
     'Fühlen sich verstanden, steigen auf. Gratis oder Premium.'),
    ('h5.jpg', '72% 40%', 'Studios und Salons',
     'Stammkundinnen buchen mehr, neue kommen dazu.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Kur-Paket – wir zeigen, was wirkt.'),
    ('Ihr Team scannt', '30 Sekunden pro Besuch. Fertig.'),
]

VERSPRECHEN = ['Keine Fixkosten', 'Bezahlung nur bei Erfolg', 'Monatlich kündbar', 'Stammkundinnen geschützt']

NISCHEN = ['Friseur', 'Beauty & Kosmetik', 'Pilates & Yoga', 'Ästhetik & Privatmedizin', 'Hotels',
           'Spa- & Wellnessresorts', 'Medical Retreats', 'Day-Spa & Thermen', 'Weingüter & Manufakturen']


# ----------------------------------------------------------------------------- Bausteine
def pill(txt, kind='creme'):
    return f'<span class="pill {kind}">{t(txt)}</span>'


CHECK = ('<svg class="ck" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="6"/>'
         '<path d="M3.4 6.2l1.8 1.8 3.5-3.7" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
STERN = ('<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 .8l1.6 3.3 3.6.5-2.6 2.5.6 3.6L6 9l-3.2 1.7.6-3.6L.8 4.6l3.6-.5z"/></svg>')
LUPE = ('<svg viewBox="0 0 12 12" aria-hidden="true"><circle cx="5" cy="5" r="3.6" fill="none" stroke="currentColor" stroke-width="1.4"/>'
        '<path d="M7.7 7.7l3 3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>')


def top(n):
    dots = ''.join(f'<i class="{"on" if i == n else ""}"></i>' for i in range(1, len(KAPITEL) + 1))
    return (f'<header class="top"><div class="logo">lunoracare</div>'
            f'<div class="prog"><span>{KAPITEL[n - 1]}</span><span class="dots">{dots}</span></div></header>')


def foot(n):
    return (f'<div class="foot"><span><b>lunoracare</b></span>'
            f'<span>{n} / {len(KAPITEL)}</span></div>')


def wallet():
    rows = [(STUDIO, 'Lash-Lifting', '+40'), ('Nagelstudio', 'Gel-Maniküre', '+30')]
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
  <div class="wtip"><b>{STUDIO}: Glow-Finish</b>{pill('Bringt 80 Punkte')}</div>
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


def vergleich(v):
    """Drei Anbieter wie in einer Suche. Mit lu=True die Lunora-Ansicht: einer trägt das Angebot."""
    if not v:
        return ''
    lu = v.get('lu')
    kopf = f'<div class="ct">{"" if lu else LUPE}{t(v["kopf"])}</div>'
    zeilen = ''
    for name, sterne, preis in v['rows']:
        on = lu and name == v.get('on')
        p = f'<s>{t(preis)}</s>{t(v["neu"])}' if on and v.get('neu') else t(preis)
        extra = ''
        if on:
            extra = (f'<div class="vo">{t(v["angebot"])}</div>'
                     f'<div class="vp">{"".join(pill(a, b) for a, b in v["pills"])}</div>')
        zeilen += (f'<div class="vr{" on" if on else ""}"><b>{t(name)}</b><span class="sr">{STERN}{sterne}</span>'
                   f'<em>{p}</em>{extra}</div>')
    return f'<div class="vgl{" lu" if lu else ""}" style="{v["style"]}">{kopf}{zeilen}</div>'


def panel(i, p, name, h):
    return (f'<figure class="pan"><div class="phd"><span class="n">{i}</span><b>{t(p["titel"])}</b><em>{t(p["ort"])}</em></div>'
            f'<div class="pimg" style="height:{h}"><img src="{BILDER}/{p["img"]}" style="object-position:{p["pos"]}">'
            f'{bubble(name, p["denkt"], p["bub"])}{karte(p.get("karte"))}{vergleich(p.get("vgl"))}</div>'
            f'<figcaption>{t(p["text"])}</figcaption></figure>')


def figur(k, name, rolle):
    return f'<div class="fig"><img src="{BILDER}/fig_{k}.jpg"><span><b>{name}</b>{rolle}</span></div>'


def stats(titel, rows, notiz, extra=''):
    cells = ''.join(f'<div class="st"><b>{t(a)}</b><span>{t(b)}</span></div>' for a, b in rows)
    return (f'<div class="gainbox"><div class="gh"><div class="lab">{titel}</div>'
            f'<small>{t(notiz)}</small></div><div class="sts">{cells}</div>{extra}</div>')


# ----------------------------------------------------------------------------- Seiten
def seite1():
    return f'''
<section class="page p1">
  <header class="top"><div class="logo">lunoracare</div></header>
  <h1 class="mega">Das ist Lunora.</h1>
  <p class="sub">Wofür wir stehen – und warum es Ihnen<br>eine einzigartige Möglichkeit bietet.</p>
  <div class="cvis"><img src="{BILDER}/cover.jpg">
    <div class="invite"><b>Persönliche Einladung</b>
      <span class="is">Sie sind ein ausgewähltes Studio.</span></div>
  </div>
</section>'''


def seite2():
    duo = [('Ausgewählte Studios', 'Nur wenige bestehen unser Auswahlverfahren.'),
           ('Ihre Wunschkundinnen', 'Kundinnen, wie Sie sie sich wünschen.')]
    duo = ''.join(f'<div><span class="tn">0{i + 1}</span><h3>{t(a)}</h3><p>{t(b)}</p></div>' for i, (a, b) in enumerate(duo))
    nischen = ' <i>·</i> '.join(f'<span>{t(n)}</span>' for n in NISCHEN)
    return f'''
<section class="page p2">
  {top(2)}
  <h2 class="big">Unsere Mitglieder sind wählerisch.<br>Darum sind wir es auch.</h2>
  <div class="wide"><img src="{BILDER}/zielgruppe.jpg"></div>
  <div class="trio">{duo}
    <div class="t3"><span class="tn">03</span><h3>Sie prägen Lunora</h3>
      <p>{t('Sie zeigen, wofür wir stehen – mit Partnern aus neun Bereichen:')}</p>
      <p class="nl">{nischen}</p></div>
  </div>
  {foot(2)}
</section>'''


def seite3():
    swatch = ''.join(f'<span class="sw {c}"><i></i>{n}</span>' for n, c in
                     [('Sand', 'sand'), ('Travertin', 'trav'), ('Marmor', 'marm'), ('Onyx', 'onyx')])
    schritte = [('Ihre Kundin zahlt wie immer.', 'Ihr Team scannt ihren Code.', ''),
                ('Sie sammelt Punkte.', 'Bei allen Partnern – und steigt auf:', f'<div class="sws">{swatch}</div>'),
                ('Sie gönnt sich ein Upgrade.', 'Lunora schreibt dem Partner die Punkte gut.', '')]
    schritte = ''.join(f'<div class="ls"><span class="bn">{i + 1}</span><div><h3>{t(a)}</h3><p>{t(b)}</p>{x}</div></div>'
                       for i, (a, b, x) in enumerate(schritte))
    chip = karte(dict(c1='Passt zu dir', c2=f'{STUDIO} · Hydrafacial', pills=[], check=True, style='left:4mm;bottom:22mm'))
    return f'''
<section class="page p3">
  {top(3)}
  <div class="kgrid">
    <div class="kleft">
      <div class="kintro">
        <h2 class="big">Seinem Körper etwas Gutes zu tun, wird immer beliebter.</h2>
        <p class="src">Wellness wird Teil der Identität. McKinsey, Future of Wellness</p>
        <div class="body"><p>{t('Gesundheit ist das schönste Geschenk: Zeit für Pflege, Bewegung und sich selbst.')}</p>
          <p>{t('Dafür suchen Frauen Adressen ihres Vertrauens – Lunora bringt sie zu Ihnen.')}</p></div>
      </div>
      <div class="lsteps">{schritte}</div>
    </div>
    <div class="stage">{wallet()}{chip}</div>
  </div>
  <div class="exp">
    <b class="hero">71&nbsp;%</b>
    <div class="bigstat"><span><b>{t('erwarten persönliche Angebote.')}</b><br>{t('76 % ärgern sich, wenn sie fehlen.')}</span>
      <small>McKinsey, Next in Personalization 2021</small></div>
  </div>
  {foot(3)}
</section>'''


def seite4():
    pans = ''.join(panel(i + 1, p, 'Hannah', '48.2mm') for i, p in enumerate(HANNAH))
    box = stats('Das bringt Ihnen Hannah', [
        ('+376 €', 'bleiben jährlich, nur durchs Glow-Finish'),
        ('ca. 2 €', 'Material pro Glow-Finish'),
        ('0 € Provision', 'Hannah ist Ihre Stammkundin'),
    ], 'Beispielrechnung: 8 Termine, Glow-Finish à 49 €',
        '<div class="next">Und neue Kundinnen vergleichen – auf Lunora gewinnt Ihr Angebot. <b>→</b></div>')
    return f'''
<section class="page p4">
  {top(4)}
  <div class="chead">
    <div>
      <h2 class="big">Ihre Stammkundin Hannah bucht mehr.</h2>
      <p class="intro">{t('Seit zwei Jahren alle sechs Wochen zur Gesichtsbehandlung.')}</p></div>
    <div class="figs">{figur('hannah', 'Hannah, 26', 'Ihre Stammkundin')}{figur('vanessa', 'Vanessa', 'Ihr Studio')}</div>
  </div>
  <div class="grid2">{pans}</div>
  {box}
  {foot(4)}
</section>'''


def seite5():
    pans = ''.join(panel(i + 1, p, 'Selin', P5_H) for i, p in enumerate(SELIN))
    box = stats('Das bringt Ihnen Selin', [
        ('+395 €', 'bleiben im 1. Jahr – nach Material und Provision'),
        ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr'),
        ('0 € fürs Upgrade', 'Lunora schreibt die Punkte gut'),
    ], 'Beispielrechnung: 6 × Lash-Lifting à 65 €, 1 × Gesichtsbehandlung')
    return f'''
<section class="page p5">
  {top(5)}
  <div class="chead">
    <div>
      <h2 class="big">Selin wählt Ihr Studio – und bleibt.</h2>
      <p class="intro"><b>{t('Kundinnen vergleichen. Auf Lunora gewinnt Ihr Angebot.')}</b><br>
        {t('Selin will endlich ein Lash-Lifting – aber wo?')}</p></div>
    <div class="figs">{figur('selin', 'Selin, 24', 'Neue Kundin')}{figur('vanessa', 'Vanessa', 'Ihr Studio')}</div>
  </div>
  <div class="grid2">{pans}</div>
  {box}
  <div class="band"><b>+771&nbsp;€</b><p><strong>{t('bleiben Ihnen – Hannah und Selin im ersten Jahr.')}</strong><br>
    {t('Ohne Werbekosten.')}<small>Beispielrechnung, Seite 4–5</small></p></div>
  {foot(5)}
</section>'''


P5_H = '55mm'   # Bildhöhe der vier Panels auf Seite 5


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
  <h2 class="big">Werbung wird weggewischt.<br>Empfehlungen nicht.</h2>
  <div class="adtop">
    <div class="adimg"><img src="{BILDER}/creator.jpg"></div>
    <div class="bigstat"><b>83&nbsp;%</b><span>{t('vertrauen Empfehlungen aus ihrem Umfeld.')}</span>
      <small>Nielsen, Global Trust in Advertising 2015</small></div>
  </div>
  <div class="cmp">{kopf}{zeilen}</div>
  <p class="note">{t('Video und Creatorinnen: im Marketingpaket.')}</p>
  {foot(6)}
</section>'''


def seite7():
    vorteile = ''.join(f'<li>{CHECK}<span>{t(v)}</span></li>' for v in [
        'Ihre Arbeit behält ihren Wert.',
        'Keiner wartet auf Aktionen.',
        'Beschenkt statt rabattiert.',
        'Neues entdecken – und wieder buchen.'])
    who = ''.join(f'<div class="wc"><img src="{BILDER}/{img}" style="object-position:{pos}"><div><h3>{t(a)}</h3><p>{t(b)}</p></div></div>'
                  for img, pos, a, b in FUER_ALLE)
    return f'''
<section class="page p7">
  {top(7)}
  <h2 class="big">Alle gewinnen.<br>Darum funktioniert es.</h2>
  <div class="who">{who}</div>
  <div class="bonus">
    <div class="bhead"><h3 class="xl">Ihr Angebot bestimmen Sie.</h3>
      <p class="klein">{t('Kombinierbar: großer Bonus plus exklusiver Rabatt.')}</p>
      <div class="lab vt">Was ein Bonus bringt</div>
      <ul class="vorteile">{vorteile}</ul></div>
    <div class="vs">
      <div class="rab"><div class="lab">Rabatt</div><h4>{t('Hydrafacial 135 € statt 169 €')}</h4>
        <p>{t('Im Kopf: 135 €.')}</p></div>
      <div class="bon"><div class="lab">Bonus</div><h4>{t('Hydrafacial 169 € + LED gratis')}</h4>
        <p>{t('Im Kopf: 169 €.')}</p></div>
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
    <div>
      <h2 class="big">Drei Schritte.<br>Den Rest machen wir.</h2>
      <div class="steps">{steps}</div></div>
    <div class="simg"><img src="{BILDER}/abschluss.jpg" style="object-position:45% 50%"></div>
  </div>
  <div class="proms">{proms}</div>
  <div class="close mitqr">
    <h2>{t('Spricht etwas dagegen, dass wir Ihnen in 15 Minuten zeigen, wie das für [Name des Betriebs] aussieht?')}</h2>
    <p>{t('Geschenkt, auch ohne Teilnahme: Ihre Leerstands-Rechnung – was leere Termine kosten.')}</p>
    <div class="cfoot"><span class="btn light">Gespräch vereinbaren</span>
      <span class="contact">{t('[Ihr Ansprechpartner] · [Telefon] · [E-Mail]')}</span></div>
    <img class="qr" src="img/qr_lunoracare.svg" alt="QR-Code: www.lunoracare.com">
  </div>
  {foot(8)}
</section>'''


CSS = open(os.path.join(HERE, 'broschuere.css')).read() + open(os.path.join(HERE, 'nischen.css')).read()


def main():
    seiten = [seite1, seite2, seite3, seite4, seite5, seite6, seite7, seite8]
    doc = (f'<!doctype html><html lang="de"><head><meta charset="utf-8">'
           f'<title>Lunora – Einladung für Kosmetikstudios</title><style>{CSS}</style></head><body>'
           f'{"".join(s() for s in seiten)}</body></html>')
    out = os.path.join(HERE, NAME + '.html')
    open(out, 'w').write(doc)
    print(out)


if __name__ == '__main__':
    main()
