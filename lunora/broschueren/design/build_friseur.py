#!/usr/bin/env python3
"""Lunora – gestaltete Test-Broschüre Friseur (4 Seiten A4) im Design der lunoracare-Website
(Design-Plan „nubo health“: Inter Tight, Creme/Sand/Onyx, Materialstufen, Wallet-Handy).

Aufbau – jede Seite hat genau eine Aufgabe:
  1 Die Idee          Versprechen, Lunora in 3 Schritten, Ihr Nutzen, Bonus statt Rabatt
  2 Beispiel Julia    Ihre Stammkundin bucht mehr (6 Bilder, Schritt für Schritt)
  3 Beispiel Mira     Eine neue Kundin kommt und bleibt (3 Bilder) + Ergebnis + Fragen
  4 So starten Sie    3 Schritte, Konditionen, Gründungspaket, Garantien, Abschluss

Gemeinsame Texte kommen aus src/inhalt.py, die Comic-Texte stehen unten in JULIA/MIRA.
Bilder: design/img (Higgsfield, Nano Banana Pro) – Regeln in higgsfield/01_Friseur_Bildprompts.md.
Aufruf aus lunora/broschueren:  python3 design/build_friseur.py && node design/render.js"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'src'))
import inhalt as I

N = I.NISCHEN[0]
W = N['w']
SALON = 'Salon Muster'          # Beispielname für die Test-Broschüre
STADT = 'Graz'
SEITEN = ['Die Idee', 'Beispiel Julia', 'Beispiel Mira', 'So starten Sie']


def fmt(s):
    return s.format(k=W['k'], k1=W['k1'], st=W['st'], neu=W['neu'], Neu=W['neu'][0].upper() + W['neu'][1:],
                    K=W['k'][0].upper() + W['k'][1:], frei=N['frei'], gebiet=N['gebiet'],
                    gebiet_name=N['gebiet_name'], bereich=N['bereich'], max='3')


def t(s):
    """Text → HTML: Platzhalter füllen, Zahlen-Klammern lösen, geschützte Leerzeichen."""
    s = fmt(s).replace('[Name des Betriebs]', SALON).replace('[Stadt]', STADT)
    s = re.sub(r'\[([\d.]+)\]', r'\1', s)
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

FAQ = [
    ('„Noch eine App für mein Team?“', 'Ein Scan, 30 Sekunden. Profil, Fotos und Angebote richten wir für Sie ein.'),
    ('„Kommen da nur Schnäppchenjäger?“', 'Nein. Lunora kennt keine Rabatte, nur Boni. Und Sie sehen bei jeder Anfrage die Stufe.'),
    ('„Was bringt das bei meinen Stammkundinnen?“', 'Sie buchen mehr: Lunora zeigt ihnen, wofür es bei Ihnen Punkte gibt – so wie bei Julia.'),
    ('„Gehen meine Kundinnen dann zur Konkurrenz?“', 'Wir nehmen nur ausgewählte Salons auf. Punkte lösen Ihre Kundinnen vor allem anderswo ein: Kosmetik, Spa, Hotel.'),
    ('„Für Extras haben wir keine Zeit.“', 'Wählen Sie Extras, die in Ihren Ablauf passen – etwa ein Treatment während der Einwirkzeit.'),
    ('„Und wenn es nichts bringt?“', 'Dann kündigen Sie mit einem Klick. Keine Fixkosten, keine Laufzeit.'),
]

WARUM_WIRKT = [
    ('Das Ziel in Sicht', 'Kurz vor einer Belohnung sagen Menschen leichter Ja. In einer Studie lösten Kundinnen mit Punkte-Vorsprung '
                          'ihre Treuekarte fast doppelt so oft ein.'),
    ('Gratis wirkt stärker', 'Ein Upgrade wirkt stärker als ein gleich großer Rabatt – und Ihr Preis bleibt im Kopf.'),
    ('Einmal erlebt', 'Wer die bessere Leistung einmal erlebt hat, will nicht mehr zurück. Darum bleibt Mira.'),
]


# ----------------------------------------------------------------------------- Bausteine
def pill(txt, kind='creme'):
    return f'<span class="pill {kind}">{t(txt)}</span>'


CHECK = ('<svg class="ck" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="6"/>'
         '<path d="M3.4 6.2l1.8 1.8 3.5-3.7" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def top(n):
    nav = ''.join(f'<span class="{"on" if i == n else ""}"><i>{i}</i>{s}</span>' for i, s in enumerate(SEITEN, 1))
    return f'<header class="top"><div class="logo">lunoracare</div><nav class="nav">{nav}</nav></header>'


def foot(n):
    return (f'<div class="foot"><span><b>lunoracare</b> · Curated with Intention</span>'
            f'<span>Für Friseursalons · {n} / 4</span></div>')


def wallet():
    rows = [(SALON, 'Farbe & Glossing', '+70'), (SALON, 'Farbe & Schnitt', '+190'),
            ('Kosmetikstudio', 'Augenbrauen', '+25')]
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
    schmerz = ''.join(f'<li><span>{i + 1:02d}</span>{t(s)}</li>' for i, s in enumerate(N['schmerz']))
    swatch = ''.join(f'<span class="sw {c}"><i></i>{n}</span>' for n, c in
                     [('Sand', 'sand'), ('Travertin', 'trav'), ('Marmor', 'marm'), ('Onyx', 'onyx')])
    how = [
        ('Ihre Kundin zahlt wie immer', 'Ihr Preis bleibt Ihr Preis. Ihr Team scannt ihren Lunora-Code – das dauert 30 Sekunden.', ''),
        ('Sie sammelt Punkte', 'Bei jedem Besuch, bei Ihnen und bei allen Partnern. Mit mehr Punkten steigt sie auf:',
         f'<div class="sws">{swatch}</div>'),
        ('Sie löst Punkte ein', 'Für ein Upgrade bei einem Partner – z. B. Glossing zum Schnitt. Die Punkte schreibt Lunora dem Partner gut.', ''),
    ]
    how = ''.join(f'<div class="hw"><span class="bn">{i + 1}</span><h3>{t(a)}</h3><p>{t(b)}</p>{x}</div>'
                  for i, (a, b, x) in enumerate(how))
    gain = [
        ('julia', 'Ihre Stammkundinnen buchen mehr',
         'Lunora zeigt ihnen, wofür es bei Ihnen Punkte gibt – zum Beispiel Glossing zur Farbe. Sie verdienen mehr, ohne einen Cent Rabatt.',
         'So läuft es ab: Beispiel Julia, Seite 2'),
        ('mira', 'Neue Kundinnen kommen – und bleiben',
         'Kundinnen anderer Partner lösen ihre Punkte bei Ihnen ein. Sie lernen Ihren Salon kennen – und buchen danach zum vollen Preis.',
         'So läuft es ab: Beispiel Mira, Seite 3'),
    ]
    gain = ''.join(f'<div class="gc"><img src="img/fig_{k}.jpg"><div><div class="num">0{i + 1}</div><h3>{t(a)}</h3>'
                   f'<p>{t(b)}</p><div class="go">{t(c)} →</div></div></div>' for i, (k, a, b, c) in enumerate(gain))
    (r1, r2), (b1, b2) = N['bonus_rabatt']
    return f'''
<section class="page p1">
  {top(1)}
  <div class="hero">
    <div class="htxt">
      <div class="tags">{pill('Persönliche Einladung', 'sand')}{pill('Gründungsphase')}</div>
      <div class="kick">Für {SALON} – weil Ihre Balayage-Arbeiten zu den besten in {STADT} gehören.</div>
      <h1>{t(N['titel'])}</h1>
      <p class="lead">Lunora ist der Club der besten Beauty- und Wellness-Adressen. Ihre Kundinnen sammeln bei Ihnen Punkte und lösen
        sie bei anderen Partnern für Upgrades ein – und deren Kundinnen bei Ihnen. Ohne Rabatt, ohne Fixkosten.</p>
      <div class="cta"><span class="btn">Gespräch vereinbaren</span><span class="ctas">0&nbsp;€ Fixkosten · monatlich kündbar</span></div>
      <div class="pains"><div class="lab">Kennen Sie das?</div><ol>{schmerz}</ol></div>
    </div>
    <div class="hvis"><img class="cover" src="img/cover.jpg">{wallet()}</div>
  </div>
  <h2 class="sec">So funktioniert Lunora – in drei Schritten.</h2>
  <div class="how">{how}</div>
  <h2 class="sec">Was Sie davon haben.</h2>
  <div class="gain">{gain}</div>
  <div class="vs">
    <div class="rab"><div class="lab">Rabatt</div><h4>{t(r1)}</h4><p>{t(r2)}</p></div>
    <div class="bon"><div class="lab">Bonus mit Lunora</div><h4>{t(b1)}</h4><p>{t(b2)}</p></div>
  </div>
  {foot(1)}
</section>'''


def seite2():
    pans = ''.join(panel(i + 1, p, 'Julia', '45.5mm') for i, p in enumerate(JULIA))
    box = stats('Das bringt Ihnen Julia', [
        ('+245 €', 'mehr Umsatz im Jahr: Glossing bei 7 Farbterminen à 35 €'),
        ('0 € Rabatt', 'Julia zahlt den vollen Preis'),
        ('0 € Werbung', 'Lunora zeigt ihr das Extra'),
    ], 'Beispielrechnung', '<div class="next">Und umgekehrt? Die Kundinnen des Kosmetikstudios entdecken Ihren Salon – '
                           'wie Mira. <b>Seite 3 →</b></div>')
    return f'''
<section class="page p2">
  {top(2)}
  <div class="chead">
    <div><div class="lab">Beispiel 1 · Ihre Stammkundin bucht mehr</div>
      <h2 class="big">Julia bucht mehr – ohne einen Cent Rabatt.</h2>
      <p class="intro">Julia, 34, kommt seit zwei Jahren alle sieben Wochen zur Farbe zu Ihnen. So läuft es mit Lunora ab:</p></div>
    <div class="figs">{figur('julia', 'Julia, 34', 'Ihre Stammkundin')}{figur('daniel', 'Daniel', 'Ihr Salon')}</div>
  </div>
  <div class="grid2">{pans}</div>
  {box}
  {foot(2)}
</section>'''


def seite3():
    pans = ''.join(panel(i + 1, p, 'Mira', '76mm') for i, p in enumerate(MIRA))
    box = stats('Das bringt Ihnen Mira', [
        ('+1.900 €', 'Umsatz im ersten Jahr: 7 Farbtermine mit Glossing'),
        ('12 % Provision', 'nur im ersten Jahr (ca. 228 €), danach 3 %'),
        ('0 € fürs Upgrade', 'Lunora schreibt Ihnen die Punkte gut'),
    ], 'Beispielrechnung', '<div class="next">Julia und Mira zusammen: <b>über 1.900 € mehr Umsatz im ersten Jahr</b> – '
                           'schon nach Abzug der Provision. Ohne Rabatt, ohne Werbung, ohne Fixkosten.</div>')
    wirkt = ''.join(f'<div class="wk"><h4>{t(a)}</h4><p>{t(b)}</p></div>' for a, b in WARUM_WIRKT)
    faq = ''.join(f'<div class="ew"><h4>{t(a)}</h4><p>{t(b)}</p></div>' for a, b in FAQ)
    return f'''
<section class="page p3">
  {top(3)}
  <div class="chead">
    <div><div class="lab">Beispiel 2 · Eine neue Kundin kommt – und bleibt</div>
      <h2 class="big">Mira kommt über ihre Punkte zu Ihnen – und bleibt.</h2>
      <p class="intro">Mira, 41, ist Stammkundin im Kosmetikstudio ums Eck. Mit ihrem Friseur ist sie schon lange unzufrieden.</p></div>
    <div class="figs">{figur('mira', 'Mira, 41', 'Neue Kundin')}{figur('daniel', 'Daniel', 'Ihr Salon')}</div>
  </div>
  <div class="grid3">{pans}</div>
  {box}
  <h2 class="sec">Warum das funktioniert.</h2>
  <div class="wks">{wirkt}</div>
  <h2 class="sec">Was Salons uns fragen.</h2>
  <div class="ews">{faq}</div>
  {foot(3)}
</section>'''


def seite4():
    plan = [(a, b) for a, b in I.PLAN]
    plan[1] = (plan[1][0], plan[1][1].rstrip('.') + ' – z. B. Glossing und Kopfmassage zum Schnitt.')
    plan = ''.join(f'<div class="step"><span class="bn">{i + 1}</span><h3>{t(a)}</h3><p>{t(b)}</p></div>'
                   for i, (a, b) in enumerate(plan))
    kond = ''.join(f'<div class="kv"><span>{t(a)}</span><b>{t(b)}</b></div>' for a, b in I.KOND_STUDIO)
    stack = ''.join(f'<div class="sv"><span>{t(a)}</span><b>{t(b)}</b></div>' for a, b in I.STACK)
    gar = ''.join(f'<div class="gar"><div class="gi">{i + 1}</div><h4>{t(a)}</h4><p>{t(b)}</p></div>'
                  for i, (a, b) in enumerate(I.GARANTIEN))
    gruendung = I.GRUENDUNG.split(' Bereits dabei')[0]
    ps = ('P.S. Für Friseursalons in Ihrem Bezirk sind Sie unsere erste Wahl. Die Gründungskonditionen gelten nur für die '
          'ersten Partner – wer später dazukommt, bekommt sie nicht mehr.')
    return f'''
<section class="page p4">
  {top(4)}
  <h2 class="big">So einfach sind Sie dabei.</h2>
  <div class="steps">{plan}</div>
  <div class="deal">
    <div class="kond"><div class="lab">Ihre Konditionen</div>{kond}
      <div class="hand"><div class="seal"><span>Hand&shy;verlesen</span><small>von Lunora</small></div><p>{t(gruendung)}</p></div></div>
    <div class="stack"><div class="lab">Ihr Gründungspaket</div>{stack}
      <div class="sum"><span>{t(I.STACK_SUMME[0])}</span><b>{t(I.STACK_SUMME[1])}</b></div>
      <div class="price"><b>Ihr Preis: 0&nbsp;€</b><span>{t(I.STACK_PREIS.split(': ', 1)[1])}</span></div></div>
  </div>
  <h2 class="sec">Das Risiko liegt bei uns.</h2>
  <div class="gars">{gar}</div>
  <div class="close">
    <h2>{t(I.CLOSE['frage'])}</h2>
    <div class="cgrid"><p>{t(I.CLOSE['geschenk'])}</p><p>{t(I.CLOSE['fall'])}</p></div>
    <div class="cfoot"><span class="btn light">Gespräch vereinbaren</span>
      <span class="contact">{t('[Ihr Ansprechpartner] · [Telefon] · [E-Mail]')}</span>
      <span class="frei">{t(I.CLOSE['frei'])}</span></div>
  </div>
  <p class="ps">{t(ps)}</p>
  {foot(4)}
</section>'''


CSS = open(os.path.join(HERE, 'broschuere.css')).read()


def main():
    doc = (f'<!doctype html><html lang="de"><head><meta charset="utf-8">'
           f'<title>Lunora – Einladung für Friseursalons</title><style>{CSS}</style></head><body>'
           f'{seite1()}{seite2()}{seite3()}{seite4()}</body></html>')
    out = os.path.join(HERE, 'Lunora_Broschuere_01_Friseur.html')
    open(out, 'w').write(doc)
    print(out)


if __name__ == '__main__':
    main()
