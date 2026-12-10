"""Lunora – gemeinsamer Aufbau der Nischen-Broschüren 02–09 (8 Seiten A4, gleiches Design wie Friseur v4.0).

Jede Nische liefert in build_<nische>.py nur ihre Inhalte als Dict (Texte, Bilder, Comic-Panels, Zahlen)
und ruft build(INHALT) auf. build_friseur.py bleibt eigenständig und unverändert.
Neu gegenüber dem Friseur: die Vergleichskarte (drei Anbieter mit Sternen und Preis – in Lunora leuchtet einer
mit seinem Angebot hervor) und Seite 5 mit vier Panels (2 × 2). Zusatz-CSS: nischen.css.

Panel-Dict: titel, ort, img, pos, text, denkt, bub=(Stil, (Punkt1, Punkt2)),
            karte=dict(c1, c2, pills, style | big, c2 | check)  und/oder
            vgl=dict(kopf, rows=[(Name, Sterne, Preis)], style [, lu, on, angebot, pills, neu])"""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
B = {}   # Inhalte der gerade gebauten Broschüre (von build() gesetzt)

NISCHEN = ['Friseur', 'Beauty & Kosmetik', 'Pilates & Yoga', 'Ästhetik & Privatmedizin', 'Hotels',
           'Spa- & Wellnessresorts', 'Medical Retreats', 'Day-Spa & Thermen', 'Weingüter & Manufakturen']

VERGLEICH = [   # Zeile, Anzeigen, UGC-Video, Lunora
    ('Sie zahlen', 'für Klicks, auch ohne Kundin', 'fürs Video, auch ohne Kundin', 'nur bei Erfolg'),
    ('Ihr Video läuft', 'solange Sie zahlen', 'bei Ihnen', 'bei Ihnen und allen Lunora-Kanälen'),
    ('Wer spricht', 'Anzeige', 'Creatorin', 'Creatorinnen aus Ihrer Zielgruppe'),
    ('Danach', 'Klick – und weg', 'Video – und vorbei', 'Punkte bringen sie wieder'),
]

VERSPRECHEN = ['Keine Fixkosten', 'Bezahlung nur bei Erfolg', 'Monatlich kündbar', 'Stammkundinnen geschützt']

EINHEITEN = ('€|%|Min\\.|Minuten|Sekunden|Punkte|Punkten|Wochen|Tagen|Termine|Stunden|Nächte|Nächten')


def W(key, default):
    """Branchenwort: Standard (Kundinnen) oder aus INHALT['worte'] (z. B. Gäste bei Hotels)."""
    return B.get('worte', {}).get(key, default)


def t(s):
    """Text → HTML: Platzhalter füllen, geschützte Leerzeichen, [Platzhalter] markieren."""
    s = s.replace('[Name des Betriebs]', B['betrieb']).replace('[Stadt]', B['stadt'])
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]*)\]', r'<span class="ph">\1</span>', s)
    s = re.sub(r'(\d) (' + EINHEITEN + ')', '\\1\u00a0\\2', s)
    s = s.replace('z. B.', 'z.\u00a0B.').replace(' – ', '\u00a0– ')
    return s


# ----------------------------------------------------------------------------- Bausteine
def pill(txt, kind='creme'):
    return f'<span class="pill {kind}">{t(txt)}</span>'


CHECK = ('<svg class="ck" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="6"/>'
         '<path d="M3.4 6.2l1.8 1.8 3.5-3.7" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
STERN = ('<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 .8l1.6 3.3 3.6.5-2.6 2.5.6 3.6L6 9l-3.2 1.7.6-3.6L.8 4.6l3.6-.5z"/></svg>')
LUPE = ('<svg viewBox="0 0 12 12" aria-hidden="true"><circle cx="5" cy="5" r="3.6" fill="none" stroke="currentColor" stroke-width="1.4"/>'
        '<path d="M7.7 7.7l3 3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>')


def kapitel():
    return ['Einladung', 'Warum Sie', W('kapitel3', 'Ihre Kundinnen'), 'Beispiel ' + B['s4']['name'], 'Beispiel ' + B['s5']['name'],
            'Statt Werbung', 'Gut für alle', 'Start']


def top(n):
    k = kapitel()
    dots = ''.join(f'<i class="{"on" if i == n else ""}"></i>' for i in range(1, len(k) + 1))
    return (f'<header class="top"><div class="logo">lunoracare</div>'
            f'<div class="prog"><span>{k[n - 1]}</span><span class="dots">{dots}</span></div></header>')


def foot(n):
    return (f'<div class="foot"><span><b>lunoracare</b></span>'
            f'<span>{n} / {len(kapitel())}</span></div>')


def wallet():
    w = B['wallet']
    zuletzt = ''.join(f'<div class="wrow"><div><b>{a}</b><span>{b}</span></div><em>{c}</em></div>' for a, b, c in w['rows'])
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
  <div class="wtip"><b>{w['tip']}</b>{pill(w['pill'])}</div>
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
            f'<div class="pimg" style="height:{h}"><img src="{B["bilder"]}/{p["img"]}" style="object-position:{p["pos"]}">'
            f'{bubble(name, p["denkt"], p["bub"])}{karte(p.get("karte"))}{vergleich(p.get("vgl"))}</div>'
            f'<figcaption>{t(p["text"])}</figcaption></figure>')


def figur(k, name, rolle):
    return f'<div class="fig"><img src="{B["bilder"]}/fig_{k}.jpg"><span><b>{name}</b>{rolle}</span></div>'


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
  <div class="cvis"><img src="{B['bilder']}/cover.jpg">
    <div class="invite"><b>Persönliche Einladung</b>
      <span class="is">{B['einladung']}</span></div>
  </div>
</section>'''


def seite2():
    duo = [(B['ausgewaehlt'], 'Nur wenige bestehen unser Auswahlverfahren.'),
           W('wunsch', ('Ihre Wunschkundinnen', 'Kundinnen, wie Sie sie sich wünschen.'))]
    duo = ''.join(f'<div><span class="tn">0{i + 1}</span><h3>{t(a)}</h3><p>{t(b)}</p></div>' for i, (a, b) in enumerate(duo))
    nischen = ' <i>·</i> '.join(f'<span>{t(n)}</span>' for n in NISCHEN)
    return f'''
<section class="page p2">
  {top(2)}
  <h2 class="big">Unsere Mitglieder sind wählerisch.<br>Darum sind wir es auch.</h2>
  <div class="wide"><img src="{B['bilder']}/zielgruppe.jpg"></div>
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
    schritte = [W('schritt1', ('Ihre Kundin zahlt wie immer.', 'Ihr Team scannt ihren Code.')) + ('',),
                ('Sie sammelt Punkte.', 'Bei allen Partnern – und steigt auf:', f'<div class="sws">{swatch}</div>'),
                ('Sie gönnt sich ein Upgrade.', 'Lunora schreibt dem Partner die Punkte gut.', '')]
    schritte = ''.join(f'<div class="ls"><span class="bn">{i + 1}</span><div><h3>{t(a)}</h3><p>{t(b)}</p>{x}</div></div>'
                       for i, (a, b, x) in enumerate(schritte))
    chip = karte(dict(c1='Passt zu dir', c2=B['passt'], pills=[], check=True, style='left:4mm;bottom:22mm'))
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


def figs(liste):
    return ''.join(figur(k, n, r) for k, n, r in liste)


def seite4():
    s = B['s4']
    pans = ''.join(panel(i + 1, p, s['name'], s.get('h', '48.2mm')) for i, p in enumerate(s['panels']))
    titel, rows, notiz, weiter = s['stats']
    box = stats(titel, rows, notiz, f'<div class="next">{t(weiter)} <b>→</b></div>')
    return f'''
<section class="page p4">
  {top(4)}
  <div class="chead">
    <div>
      <h2 class="big">{t(s['titel'])}</h2>
      <p class="intro">{t(s['intro'])}</p></div>
    <div class="figs">{figs(s['figs'])}</div>
  </div>
  <div class="grid2">{pans}</div>
  {box}
  {foot(4)}
</section>'''


def seite5():
    s = B['s5']
    pans = ''.join(panel(i + 1, p, s['name'], s.get('h', '55mm')) for i, p in enumerate(s['panels']))
    titel, rows, notiz = s['stats']
    betrag, satz = s['band']
    return f'''
<section class="page p5">
  {top(5)}
  <div class="chead">
    <div>
      <h2 class="big">{t(s['titel'])}</h2>
      <p class="intro"><b>{t(W('vergleichen', 'Kundinnen vergleichen. Auf Lunora gewinnt Ihr Angebot.'))}</b><br>
        {t(s['intro'])}</p></div>
    <div class="figs">{figs(s['figs'])}</div>
  </div>
  <div class="grid2">{pans}</div>
  {stats(titel, rows, notiz)}
  <div class="band"><b>{betrag}</b><p><strong>{t(satz)}</strong><br>
    {t(W('ohne', 'Ohne Werbekosten.'))}<small>Beispielrechnung, Seite 4–5</small></p></div>
  {foot(5)}
</section>'''


def seite6():
    kopf = ('<div class="c h"></div><div class="c h">Anzeigen</div><div class="c h">UGC-Video</div>'
            '<div class="c h lu first">lunoracare</div>')
    zeilen = ''
    vergleich_ = W('vergleich', VERGLEICH)
    for i, (z, a, u, l) in enumerate(vergleich_):
        last = ' last' if i == len(vergleich_) - 1 else ''
        zeilen += (f'<div class="c rl">{t(z)}</div><div class="c">{t(a)}</div><div class="c">{t(u)}</div>'
                   f'<div class="c lu{last}">{CHECK}<span>{t(l)}</span></div>')
    return f'''
<section class="page p6 dark">
  {top(6)}
  <h2 class="big">Werbung wird weggewischt.<br>Empfehlungen nicht.</h2>
  <div class="adtop">
    <div class="adimg"><img src="{B['bilder']}/creator.jpg"></div>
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
    who = ''.join(f'<div class="wc"><img src="{B["bilder"]}/{img}" style="object-position:{pos}"><div><h3>{t(a)}</h3><p>{t(b)}</p></div></div>'
                  for img, pos, a, b in B['fuer_alle'])
    (rab_h, rab_p), (bon_h, bon_p) = B['rabatt'], B['bonus']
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
      <div class="rab"><div class="lab">Rabatt</div><h4>{t(rab_h)}</h4>
        <p>{t(rab_p)}</p></div>
      <div class="bon"><div class="lab">Bonus</div><h4>{t(bon_h)}</h4>
        <p>{t(bon_p)}</p></div>
    </div>
  </div>
  {foot(7)}
</section>'''


def seite8():
    steps = ''.join(f'<div class="step"><span class="bn">{i + 1}</span><div><h3>{t(a)}</h3><p>{t(b)}</p></div></div>'
                    for i, (a, b) in enumerate(B['start']))
    proms = ''.join(f'<span class="prom">{CHECK}{t(v)}</span>' for v in W('versprechen', VERSPRECHEN))
    return f'''
<section class="page p8">
  {top(8)}
  <div class="sgrid">
    <div>
      <h2 class="big">Drei Schritte.<br>Den Rest machen wir.</h2>
      <div class="steps">{steps}</div></div>
    <div class="simg"><img src="{B['bilder']}/abschluss.jpg" style="object-position:{B.get('abschluss_pos', '45% 50%')}"></div>
  </div>
  <div class="proms">{proms}</div>
  <div class="close mitqr">
    <h2>{t('Spricht etwas dagegen, dass wir Ihnen in 15 Minuten zeigen, wie das für [Name des Betriebs] aussieht?')}</h2>
    <p>{t(W('geschenkt', 'Geschenkt, auch ohne Teilnahme: Ihre Leerstands-Rechnung – was leere Termine kosten.'))}</p>
    <div class="cfoot"><span class="btn light">Gespräch vereinbaren</span>
      <span class="contact">{t('[Ihr Ansprechpartner] · [Telefon] · [E-Mail]')}</span></div>
    <img class="qr" src="img/qr_lunoracare.svg" alt="QR-Code: www.lunoracare.com">
  </div>
  {foot(8)}
</section>'''


def build(inhalt):
    B.clear()
    B.update(inhalt)
    css = open(os.path.join(HERE, 'broschuere.css')).read() + open(os.path.join(HERE, 'nischen.css')).read()
    seiten = [seite1, seite2, seite3, seite4, seite5, seite6, seite7, seite8]
    doc = (f'<!doctype html><html lang="de"><head><meta charset="utf-8">'
           f'<title>{B["titel"]}</title><style>{css}</style></head><body>'
           f'{"".join(s() for s in seiten)}</body></html>')
    out = os.path.join(HERE, B['name'] + '.html')
    open(out, 'w').write(doc)
    print(out)
    return out
