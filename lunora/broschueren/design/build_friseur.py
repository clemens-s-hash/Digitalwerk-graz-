#!/usr/bin/env python3
"""Lunora – gestaltete Test-Broschüre Friseur (4 Seiten A4) im Design der lunoracare-Website
(Design-Plan „nubo health“: Inter Tight, Creme/Sand/Onyx, Materialstufen, Wallet-Handy).
Texte kommen aus src/inhalt.py und src/comic.py, Bilder aus design/img (Higgsfield, Nano Banana Pro).
Aufruf aus lunora/broschueren:  python3 design/build_friseur.py && node design/render.js"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'src'))
import inhalt as I
from comic import FALL

N = I.NISCHEN[0]
F = FALL['01']
W = N['w']
SALON = 'Salon Muster'          # Beispielname für die Test-Broschüre
STADT = 'Graz'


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
    s = re.sub(r'(\d) (€|%|Min\.|Minuten|Sekunden|Punkte|Wochen|Tagen)', '\\1\u00a0\\2', s)
    s = s.replace('z. B.', 'z.\u00a0B.').replace(' – ', '\u00a0– ')
    return s


def gedanke(s):
    name, rest = s.split(' denkt: ', 1)
    return name, rest


# ----------------------------------------------------------------------------- Bausteine
def pill(txt, kind='creme'):
    return f'<span class="pill {kind}">{txt}</span>'


def wallet():
    rows = [('Salon Muster', 'Farbe & Schnitt', '+190'), ('Salon Muster', 'Pflege-Treatment', '+45'),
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
  <div class="wtip"><b>Mit Glossing heute: Marmor</b>{pill('Bringt 70 Punkte')}</div>
  <div class="wlab">Zuletzt</div>{zuletzt}
</div></div>'''


def bubble(text, style, trail):
    name, rest = gedanke(text)
    return (f'<div class="bub" style="{style}"><div class="bl">{name} denkt</div><p>{t(rest)}</p>'
            f'<i class="d1" style="{trail[0]}"></i><i class="d2" style="{trail[1]}"></i></div>')


def chip(lines, pills, style):
    inner = ''.join(f'<div{" class=c1" if i == 0 else ""}>{l}</div>' for i, l in enumerate(lines))
    return f'<div class="chip" style="{style}">{inner}<div class="cp">{"".join(pills)}</div></div>'


def panel(i, img, h, bub, ch='', pos='50% 50%'):
    zeit, _, txt, _ = F['panels'][i]
    b = bubble(*bub)
    return (f'<figure class="pan"><div class="pimg" style="height:{h}"><img src="img/{img}" style="object-position:{pos}">'
            f'{b}{ch}</div><figcaption><span class="time">{i + 1:02d} · {t(zeit)}</span>{t(txt)}</figcaption></figure>')


def foot(n):
    return (f'<div class="foot"><span><b>lunoracare</b> · Curated with Intention</span>'
            f'<span>Für Friseursalons · {n} / 4</span></div>')


# ----------------------------------------------------------------------------- Seiten
def seite1():
    schmerz = ''.join(f'<li><span>{i + 1:02d}</span>{t(s)}</li>' for i, s in enumerate(N['schmerz']))
    motor = ''.join(f'<div class="motor"><div class="num">{i + 1:02d}</div><h3>{t(a)}</h3><p>{t(b)}</p></div>'
                    for i, (a, b) in enumerate([N['motor1'], N['motor2']]))
    args = ''.join(f'<div class="arg"><h4>{t(a)}</h4><p>{t(b)}</p></div>' for a, b in N['args'])
    return f'''
<section class="page p1">
  <header class="top"><div class="logo">lunoracare</div>
    <div class="topr">Persönliche Einladung · Für Friseursalons {pill('Gründungsphase', 'sand')}</div></header>
  <div class="hero">
    <div class="htxt">
      <div class="kick">Für {SALON} – weil Ihre Balayage-Arbeiten zu den besten in {STADT} gehören.</div>
      <h1>{t(N['titel'])}</h1>
      <p class="lead">{t(N['unter'])}</p>
      <div class="cta"><span class="btn">Gespräch vereinbaren</span><span class="ctas">0&nbsp;€ Fixkosten · monatlich kündbar</span></div>
      <div class="pains"><div class="lab">Kennen Sie das?</div><ol>{schmerz}</ol></div>
    </div>
    <div class="hvis"><img class="cover" src="img/cover.jpg">{wallet()}</div>
  </div>
  <blockquote class="warum"><div class="lab">Unser Warum</div>{t(I.WARUM)}</blockquote>
  <h2 class="sec">Lunora macht zwei Dinge für Sie.</h2>
  <div class="motors">{motor}</div>
  <h2 class="sec">Warum Lunora funktioniert.</h2>
  <div class="args">{args}</div>
  {foot(1)}
</section>'''


def seite2():
    plan = ''.join(f'<div class="step"><div class="num">{i + 1:02d}</div><h3>{t(a)}</h3><p>{t(b)}</p></div>'
                   for i, (a, b) in enumerate(I.PLAN))
    stufen = ''.join(f'<div class="tier {c}" style="height:{h}mm"><span>{n}</span></div>'
                     for n, c, h in [('Sand', 'sand', 20), ('Travertin', 'trav', 26), ('Marmor', 'marm', 32), ('Onyx', 'onyx', 38)])
    mitglied = t(I.MITGLIED).split(': ', 1)
    punkte = [p.strip() for p in mitglied[1].rstrip('.').split('·')]
    mlist = ''.join(f'<li>{p[0].upper() + p[1:]}</li>' for p in punkte)
    kond = ''.join(f'<div class="kv"><span>{t(a)}</span><b>{t(b)}</b></div>' for a, b in I.KOND_STUDIO)
    stack = ''.join(f'<div class="sv"><span>{t(a)}</span><b>{t(b)}</b></div>' for a, b in I.STACK)
    gar = ''.join(f'<div class="gar"><div class="gi">{i + 1}</div><h4>{t(a)}</h4><p>{t(b)}</p></div>'
                  for i, (a, b) in enumerate(I.GARANTIEN))
    (r1, r2), (b1, b2) = N['bonus_rabatt']
    return f'''
<section class="page p2">
  <h2 class="big">So einfach sind Sie dabei.</h2>
  <div class="steps">{plan}</div>
  <div class="ladder">
    <div class="ltxt"><div class="lab">Für Ihre Kundinnen</div><h3>Sammeln, einlösen, aufsteigen.</h3>
      <ul>{mlist}</ul></div>
    <div class="tiers">{stufen}</div>
  </div>
  <div class="deal">
    <div class="kond"><div class="lab">Ihre Konditionen</div>{kond}</div>
    <div class="stack"><div class="lab">Ihr Gründungspaket</div>{stack}
      <div class="sum"><span>{t(I.STACK_SUMME[0])}</span><b>{t(I.STACK_SUMME[1])}</b></div>
      <div class="price"><b>Ihr Preis: 0&nbsp;€</b><span>{t(I.STACK_PREIS.split(': ', 1)[1])}</span></div></div>
  </div>
  <h2 class="sec">Das Risiko liegt bei uns.</h2>
  <div class="gars">{gar}</div>
  <div class="vs">
    <div class="rab"><div class="lab">Rabatt</div><h4>{t(r1)}</h4><p>{t(r2)}</p></div>
    <div class="bon"><div class="lab">Bonus mit Lunora</div><h4>{t(b1)}</h4><p>{t(b2)}</p></div>
    <p class="vsnote">{t(I.BONUS_NOTIZ)}</p>
  </div>
  {foot(2)}
</section>'''


def seite3():
    figs = ''.join(f'<div class="fig"><img src="img/fig_{k}.jpg"><span><b>{n}</b>{d}</span></div>' for k, n, d in [
        ('julia', 'Julia, 34', 'Ihre Stammkundin seit 2 Jahren'),
        ('mira', 'Mira, 41', 'Stammkundin eines Kosmetikstudios'),
        ('daniel', 'Daniel', 'Ihr Salon in Graz')])
    p1 = panel(0, 'p1.jpg', '72mm',
               (F['panels'][0][3], 'right:5mm;top:6mm;width:66mm', ('left:-3.2mm;bottom:3mm', 'left:-6.2mm;bottom:-.4mm')),
               chip(['Mit Glossing heute', 'erreichst du Marmor.'], [pill('Bringt 70 Punkte')], 'left:50%;bottom:6mm'),
               '50% 25%')
    p2 = panel(1, 'p2.jpg', '63mm',
               (F['panels'][1][3], 'left:3mm;top:3mm;width:33mm', ('right:-3mm;top:9mm', 'right:-5.8mm;top:12.5mm')),
               chip(['Kosmetikstudio ums Eck', 'Brow-Lifting statt Zupfen'], [pill('Für 900 Punkte', 'black')], 'right:3mm;bottom:3mm'))
    p3 = panel(2, 'p3.jpg', '63mm',
               (F['panels'][2][3], 'left:3mm;top:3mm;width:32mm', ('right:-3mm;top:15mm', 'right:-5.8mm;top:18.5mm')),
               chip(['Nächster Termin', 'in 6 Wochen'], [], 'right:3mm;bottom:3mm'))
    einw = ''.join(f'<div class="ew"><h4>{t(a)}</h4><p>{t(b)}</p></div>' for a, b in I.EINWAENDE + N['einwaende'])
    return f'''
<section class="page p3">
  <div class="chead">
    <div><div class="lab">Ein Fall aus Ihrem Salon</div><h2 class="big">{t(F['titel'])}</h2></div>
    <div class="figs">{figs}</div>
  </div>
  <div class="reihe"><span>Reihe 1</span>{t(F['reihe1'])}</div>
  {p1}
  <div class="two">{p2}{p3}</div>
  <div class="why"><b>Warum es wirkt</b>{t(F['psych1'])}</div>
  <h2 class="sec">Was Salons uns fragen.</h2>
  <div class="ews">{einw}</div>
  {foot(3)}
</section>'''


def seite4():
    p4 = panel(3, 'p4.jpg', '78mm',
               (F['panels'][3][3], 'left:2.5mm;top:3mm;width:31mm', ('right:-2.8mm;top:8mm', 'right:-5.2mm;top:11mm')),
               chip(['Ihr Salon', 'Schnitt + Glossing + Kopfmassage'], [pill('Für 1.000 Punkte', 'black'), pill('Ab Travertin', 'sand')],
                    'left:2.5mm;bottom:2.5mm'), '50% 40%')
    p5 = panel(4, 'p5.jpg', '78mm',
               (F['panels'][4][3], 'left:2.5mm;bottom:2.5mm;width:46mm', ('right:21mm;top:-3mm', 'right:19mm;top:-5.8mm')),
               '', '50% 30%')
    p6 = panel(5, 'p6.jpg', '78mm',
               (F['panels'][5][3], 'right:2.5mm;bottom:2.5mm;width:36mm', ('left:5mm;top:-3mm', 'left:2mm;top:-5.8mm')),
               '', '40% 50%')
    erg = ''.join(f'<div class="er"><span>{t(a)}</span><b>{t(b)}</b></div>' for a, b in F['ergebnis'])
    ang = ''.join(f'<div class="an"><span>{t(a)}</span><div class="line">{t(b)}</div></div>' for a, b in F['angebot'])
    gruendung = I.GRUENDUNG.split(' Bereits dabei')[0]
    ps = ('P.S. Für Friseursalons in Ihrem Bezirk sind Sie unsere erste Wahl. Die Gründungskonditionen gelten nur für die '
          'ersten Partner – wer später dazukommt, bekommt sie nicht mehr.')
    return f'''
<section class="page p4">
  <div class="reihe"><span>Reihe 2</span>{t(F['reihe2'])}</div>
  <div class="three">{p4}{p5}{p6}</div>
  <div class="why"><b>Warum es wirkt</b>{t(F['psych2'])}</div>
  <div class="res">
    <div class="erg"><div class="lab">Das Ergebnis für Ihren Salon</div>{erg}<p>{t(F['ergebnis_text'])}</p></div>
    <div class="ang"><div class="lab">Ihr Angebot – Sie bestimmen</div>{ang}</div>
  </div>
  <div class="close">
    <h2>{t(I.CLOSE['frage'])}</h2>
    <div class="cgrid"><p>{t(I.CLOSE['geschenk'])}</p><p>{t(I.CLOSE['fall'])}</p></div>
    <div class="cfoot"><span class="btn light">Gespräch vereinbaren</span>
      <span class="contact">{t('[Ihr Ansprechpartner] · [Telefon] · [E-Mail]')}</span>
      <span class="frei">{t(I.CLOSE['frei'])}</span></div>
  </div>
  <div class="hand"><div class="seal"><span>Hand&shy;verlesen</span><small>von Lunora</small></div>
    <div><p>{t(gruendung)}</p><p class="ps">{t(ps)}</p></div></div>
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
