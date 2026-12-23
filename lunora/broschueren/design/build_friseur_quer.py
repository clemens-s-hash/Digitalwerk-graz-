"""Lunora-Broschüre 01 Friseur – v5.0 im Querformat (A4 quer, 8 Seiten, Rückstichheftung).

Gold & Weiß, Art-Déco-Fächermuster auf Titel und Rückseite, ruhige Farbseiten.
Fotos nur auf den Seiten 2, 4, 5 und 7; sie verlaufen in die volle Seitenfarbe.

Aufruf aus lunora/broschueren:
  python3 design/build_friseur_quer.py          → Bildschirm-PDF-HTML (297 × 210 mm)
  python3 design/build_friseur_quer.py druck    → Druck-HTML mit 3 mm Beschnitt (303 × 216 mm)
  node design/render_quer.js <Name>
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from muster import muster, faecher_icon  # noqa: E402

DRUCK = len(sys.argv) > 1 and sys.argv[1] == 'druck'
B = 3 if DRUCK else 0                                   # Beschnitt in mm
NAME = 'Lunora_Broschuere_01_Friseur_v5.0' + ('_Druck' if DRUCK else '')
BILDER = 'img_quer' if DRUCK else 'img_quer/web'
SALON = 'Salon Muster'
STADT = 'Graz'

NISCHEN = ['Friseur', 'Beauty & Kosmetik', 'Pilates & Yoga', 'Ästhetik & Privatmedizin', 'Hotels',
           'Spa- & Wellnessresorts', 'Medical Retreats', 'Day-Spa & Thermen', 'Weingüter & Manufakturen']


def t(s):
    """Text → HTML: Platzhalter füllen, geschützte Leerzeichen, [Platzhalter] markieren."""
    s = s.replace('[Name des Betriebs]', SALON).replace('[Stadt]', STADT)
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]*)\]', r'<span class="ph">\1</span>', s)
    s = re.sub(r'(\d) (€|%|Min\.|Minuten|Sekunden|Sek\.|Punkte|Punkten|Wochen|Tagen|Farbtermine)', '\\1\u00a0\\2', s)
    s = s.replace('z. B.', 'z.\u00a0B.').replace(' – ', '\u00a0– ')
    return s


def kick(text):
    return f'<div class="kick">{faecher_icon(groesse="3.6mm")}<span>{t(text)}</span></div>'


def folio(nr, titel, seite):
    pos = 'right:20mm' if seite == 'r' else 'left:20mm'
    return f'<div class="folio" style="{pos}"><b>{nr:02d}</b><i></i><span>{t(titel)}</span></div>'


def verlauf(richtung, start, farbe):
    """Weicher Übergang vom Foto in die Seitenfarbe (S-Kurve, ohne Stufen)."""
    stops = []
    for i in range(11):
        u = i / 10
        a = u * u * (3 - 2 * u)
        pos = start + (97 - start) * u
        stops.append(f'rgba({farbe},{a:.3f}) {pos:.1f}%')
    stops.append(f'rgba({farbe},1) 100%')
    return f'linear-gradient({richtung},{",".join(stops)})'


RGB = {'champagner': '239,230,215', 'stein': '231,223,213', 'elfenbein': '247,243,236', 'rose': '238,226,217'}


def foto(seite, breite, bild, farbe, start=58, pos='50% 50%', extra=''):
    richtung = 'to right' if seite == 'l' else 'to left'
    return (f'<div class="foto {seite}" style="--w:{breite}mm"><img src="{BILDER}/{bild}" alt="" style="object-position:{pos}">'
            f'<div class="verlauf" style="background:{verlauf(richtung, start, RGB[farbe])}"></div>{extra}</div>')


# ----------------------------------------------------------------------------- Seite 1 · Titel
def seite1():
    m = muster(297, 210, 'links', kante=112, spanne=44, r=10, saat=7, beschnitt=B, id_='t')
    return f'''<section class="page weiss titel"><div class="trim">{m}
  <div class="titelblock">
    <h1>LUNORA</h1>
    <div class="titelregel"></div>
    <div class="einladung">Ihre persönliche Einladung</div>
  </div>
</div></section>'''


# ----------------------------------------------------------------------------- Seite 2 · Warum Sie
PUNKTE_2 = [('I', 'Ausgewählte Salons', 'Nur wenige bestehen unser Auswahlverfahren.'),
            ('II', 'Ihre Wunschkundinnen', 'Kundinnen, wie Sie sie sich wünschen.'),
            ('III', 'Sie prägen Lunora', 'Sie zeigen, wofür wir stehen – mit Partnern aus neun Bereichen:')]


def seite2():
    punkte = ''.join(f'<div class="pkt"><div class="nr">{n}</div><div><div class="caps">{t(a)}</div>'
                     f'<div class="tx">{t(b)}</div></div></div>' for n, a, b in PUNKTE_2)
    nischen = ''.join(f'<span class="{"an" if n == "Friseur" else ""}">{t(n)}</span>' for n in NISCHEN)
    return f'''<section class="page champagner s2">
{foto('l', 152, 'p2_mitglieder.jpg', 'champagner', start=56, pos='28% 50%')}
<div class="trim">
  <div class="inhalt fill" style="left:160mm;width:117mm">
    {kick('Warum Sie')}
    <h2>Unsere Mitglieder sind wählerisch.<br><em>Darum sind wir es auch.</em></h2>
    <p class="lead">Das ist Lunora – und Sie sind ein ausgewählter Salon.</p>
    <div class="unten"><div class="punkte">{punkte}</div>
    <div class="nischen">{nischen}</div></div>
  </div>
  {folio(2, 'Warum Sie', 'r')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 3 · Ihre Kundinnen
SCHRITTE_3 = [('I', 'Ihre Kundin zahlt wie immer.', 'Ihr Team scannt ihren Code.'),
              ('II', 'Sie sammelt Punkte.', 'Bei allen Partnern – und steigt auf:'),
              ('III', 'Sie gönnt sich ein Upgrade.', 'Lunora schreibt dem Partner die Punkte gut.')]
STUFEN = [('Sand', 'sand'), ('Travertin', 'trav'), ('Marmor', 'marm'), ('Onyx', 'onyx')]


def karte():
    stufen_muster = muster(92, 58, 'rechts', kante=24, spanne=12, r=5.2, saat=3, id_='k', weit=0.6)
    return f'''<div class="karte">
  <div class="km">{stufen_muster}</div>
  <div class="k-kopf"><span>LUNORA</span><span class="k-stufe">Travertin</span></div>
  <div class="k-punkte"><b>2.440</b><span>Punkte</span></div>
  <div class="k-balken"><i></i></div>
  <div class="k-ziel">Noch 60 bis Marmor</div>
  <div class="k-zeilen">
    <div><span>{t('[Name des Betriebs]')} · Farbe &amp; Glossing</span><b>+70</b></div>
    <div><span>Kosmetikstudio · Augenbrauen</span><b>+25</b></div>
  </div>
</div>'''


def seite3():
    stufen = ''.join(f'<div class="stufe"><i class="{k}"></i><span>{n}</span></div>' for n, k in STUFEN)
    schritte = ''
    for i, (n, a, b) in enumerate(SCHRITTE_3):
        extra = f'<div class="stufen">{stufen}</div>' if i == 1 else ''
        schritte += (f'<div class="schritt"><div class="nr">{n}</div><div><h3>{t(a)}</h3>'
                     f'<div class="tx">{t(b)}</div>{extra}</div></div>')
    return f'''<section class="page rose s3"><div class="trim">
  <div class="inhalt fill" style="left:20mm;width:112mm">
    {kick('Ihre Kundinnen')}
    <h2>Seinem Körper etwas Gutes zu tun, wird <em>immer beliebter.</em></h2>
    <p class="quelle klein">„Wellness wird Teil der Identität.“ – McKinsey, Future of Wellness</p>
    <p class="tx absatz">Gesundheit ist das schönste Geschenk: Zeit für Pflege, Bewegung und sich selbst.
      Dafür suchen Frauen Adressen ihres Vertrauens – Lunora bringt sie zu Ihnen.</p>
    <div class="grosszahl unten">
      <div class="gz">71<span>%</span></div>
      <div><p class="zitat">erwarten persönliche Angebote. 76&nbsp;% ärgern sich, wenn sie fehlen.</p>
      <p class="klein">McKinsey, Next in Personalization 2021</p></div>
    </div>
  </div>
  <div class="inhalt fill rechts3" style="left:150mm;width:127mm">
    <div class="caps">So funktioniert Lunora</div>
    <div class="schritte">{schritte}</div>
    <div class="kartenzeile unten">{karte()}<p class="klein">So sieht Ihre Kundin<br>ihre Punkte und ihre Stufe.</p></div>
  </div>
  {folio(3, 'Ihre Kundinnen', 'r')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 4 · Julia
JULIA = [
    ('Die Einladung', 'Julia ist auf eine Hochzeit eingeladen – und hat zwei Wünsche.',
     'Bis zur Hochzeit will ich frische Farbe – und schöne Augenbrauen.'),
    ('Sie sieht Ihr Angebot', 'Die Farbe bucht sie sowieso – mit Glossing gibt es auf Lunora 70 Punkte.',
     'Glossing wollte ich schon lange probieren. Mit Punkten erst recht!'),
    ('Sie findet ein zweites Angebot', 'Im alten Studio ist sie nur eine Nummer. Auf Lunora findet sie ein neues.',
     'Brow-Lifting zum Preis vom Zupfen? Perfekt für die Hochzeit!'),
    ('Sie kommt zu Ihnen', 'Julia nimmt das Glossing zum vollen Preis dazu. Ihr Team scannt – fertig.',
     'Dieser Glanz! Das Glossing nehme ich ab jetzt jedes Mal.'),
    ('Sie geht zum Brow-Lifting', 'Im neuen Studio zahlt sie nur das Zupfen – das Brow-Lifting zahlen die Punkte.',
     'Hier nimmt sich endlich jemand Zeit für mich.'),
    ('Sie bucht gleich wieder', 'Jetzt weiß Julia: Glossing und Brow-Lifting tun ihr wirklich gut.',
     'Hier komme ich auf jeden Fall wieder!'),
]
MIRA = [
    ('Sie sieht Ihr Angebot', 'Auf Lunora entdeckt Mira Ihren Salon – das Upgrade gibt es für ihre Punkte.',
     'Glossing und Kopfmassage zum Schnitt? Das probiere ich!'),
    ('Sie kommt zu Ihnen', 'Mira zahlt den Schnitt, das Upgrade übernehmen ihre Punkte. Lunora schreibt sie Ihnen gut.',
     'So viel Zeit hat sich lange niemand für mich genommen.'),
    ('Sie bucht wieder', 'Der nächste Termin: Farbe mit Glossing, zum vollen Preis. Mira ist Ihre neue Stammkundin.',
     'Die nächste Farbe mache ich hier.'),
]


def ablauf(schritte, klasse):
    out = ''
    for i, (titel, text, gedanke) in enumerate(schritte, 1):
        out += (f'<div class="ab"><div class="ab-kopf"><span class="ab-nr">{i:02d}</span><span class="ab-t">{t(titel)}</span></div>'
                f'<div class="tx">{t(text)}</div><div class="zitat">„{t(gedanke)}“</div></div>')
    return f'<div class="ablauf {klasse}">{out}</div>'


def zahlen(reihe):
    return '<div class="zahlen">' + ''.join(
        f'<div class="z"><div class="zahl">{t(a)}</div><div class="tx">{t(b)}</div></div>' for a, b in reihe) + '</div>'


def seite4():
    return f'''<section class="page stein s4">
{foto('l', 146, 'p4_julia.jpg', 'stein', start=60, pos='20% 50%')}
<div class="trim">
  <div class="inhalt fill" style="left:153mm;width:124mm">
    {kick('Beispiel · Ihre Stammkundin')}
    <h2>Julia <em>bucht mehr.</em></h2>
    <p class="lead">Julia, 25, kommt seit zwei Jahren alle sieben Wochen zur Farbe – zu Daniel, in Ihren Salon.</p>
    {ablauf(JULIA, 'zwei')}
    {zahlen([('+245 €', 'jährlich, nur durchs Glossing'), ('30 Sek.', 'Aufwand pro Besuch'), ('0 €', 'Werbung – Lunora zeigt das Extra')])}
    <div class="fusszeile"><span class="klein">{t('Beispielrechnung: 7 Farbtermine, Glossing à 35 €.')}</span>
      <span class="weiter">{t('Umgekehrt kommen Kundinnen anderer Partner zu Ihnen')}&nbsp;<b>→</b></span></div>
  </div>
  {folio(4, 'Beispiel Julia', 'r')}
</div></section>'''


def seite5():
    return f'''<section class="page stein s5">
{foto('r', 146, 'p5_mira.jpg', 'stein', start=60, pos='75% 50%')}
<div class="trim">
  <div class="inhalt fill" style="left:20mm;width:124mm">
    {kick('Beispiel · Ihre neue Kundin')}
    <h2>Mira wird Ihre neue Kundin – <em>und bleibt.</em></h2>
    <p class="lead">Mira, 27, ist Stammkundin im Kosmetikstudio ums Eck – mit ihrem Friseur aber unzufrieden.</p>
    {ablauf(MIRA, 'drei')}
    {zahlen([('+1.960 €', 'Erstes Jahr: 7 Farbtermine mit Glossing'), ('Nur bei Erfolg', 'Lunora kostet nur bei Neukundinnen'), ('0 €', 'fürs Upgrade – Lunora schreibt die Punkte gut')])}
    <div class="band unten"><div class="zahl">+2.205&nbsp;€</div>
      <div><div class="band-t">Julia und Mira im ersten Jahr. Ohne Werbekosten.</div>
      <div class="klein">Beispielrechnung, Seite 4–5</div></div></div>
  </div>
  {folio(5, 'Beispiel Mira', 'l')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 6 · Statt Werbung
VERGLEICH = [
    ('Sie zahlen', 'für Klicks, auch ohne Kundin', 'fürs Video, auch ohne Kundin', 'nur bei Erfolg'),
    ('Ihr Video läuft', 'solange Sie zahlen', 'bei Ihnen', 'bei Ihnen und allen Lunora-Kanälen'),
    ('Wer spricht', 'Anzeige', 'Creatorin', 'Creatorinnen aus Ihrer Zielgruppe'),
    ('Danach', 'Klick – und weg', 'Video – und vorbei', 'Punkte bringen sie wieder'),
]


def seite6():
    zeilen = ''.join(f'<tr><th>{t(a)}</th><td>{t(b)}</td><td>{t(c)}</td><td class="lu">{t(d)}</td></tr>'
                     for a, b, c, d in VERGLEICH)
    deko = muster(297, 210, 'links', kante=58, spanne=30, r=10, saat=11, beschnitt=B, id_='d')
    return f'''<section class="page espresso s6"><div class="trim">
  <div class="deko6">{deko}</div>
  <div class="inhalt fill" style="left:20mm;width:100mm">
    {kick('Statt Werbung')}
    <h2>Werbung wird weggewischt. <em>Empfehlungen nicht.</em></h2>
    <div class="unten"><div class="gz">83<span>%</span></div>
    <p class="zitat hell">vertrauen Empfehlungen aus ihrem Umfeld.</p>
    <p class="klein">Nielsen, Global Trust in Advertising 2015</p></div>
  </div>
  <div class="inhalt" style="left:134mm;width:143mm;top:46mm">
    <table class="vergleich">
      <thead><tr><th></th><th>Anzeigen</th><th>UGC-Video</th><th class="lu">{faecher_icon(groesse="4.2mm")}<span>Lunora</span></th></tr></thead>
      <tbody>{zeilen}</tbody>
    </table>
    <p class="klein notiz">Video und Creatorinnen: im Marketingpaket.</p>
  </div>
  {folio(6, 'Statt Werbung', 'l')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 7 · Gut für alle
BONUS = ['Ihre Arbeit behält ihren Wert.', 'Keiner wartet auf Aktionen.', 'Beschenkt statt rabattiert.',
         'Neues entdecken – und wieder buchen.']


def seite7():
    bonus = ''.join(f'<li>{t(b)}</li>' for b in BONUS)
    return f'''<section class="page elfenbein s7">
{foto('r', 140, 'p7_empfang.jpg', 'elfenbein', start=60, pos='70% 50%')}
<div class="trim">
  <div class="inhalt fill" style="left:20mm;width:132mm">
    {kick('Gut für alle')}
    <h2>Alle gewinnen.<br><em>Darum funktioniert es.</em></h2>
    <div class="paar">
      <div><div class="caps">Kundinnen</div><h3>Fühlen sich verstanden und steigen auf.</h3><div class="tx">Gratis oder Premium.</div></div>
      <div><div class="caps">Salons und Studios</div><h3>Stammkundinnen buchen mehr, neue kommen dazu.</h3><div class="tx">Ohne Rabattschlacht.</div></div>
    </div>
    <div class="unten"><div class="regel"></div>
    <h3 class="angebot">Ihr Angebot bestimmen Sie.</h3>
    <div class="tx">Kombinierbar: großer Bonus plus exklusiver Rabatt.</div>
    <div class="paar unten">
      <div><div class="caps">Was ein Bonus bringt</div><ul class="liste">{bonus}</ul></div>
      <div class="vgl">
        <div class="vk"><div class="caps grau">Rabatt</div><div class="vk-p">{t('Balayage 196 € statt 245 €')}</div><div class="zitat">Im Kopf: 196&nbsp;€.</div></div>
        <div class="vk an"><div class="caps">Bonus</div><div class="vk-p">{t('Balayage 245 € + Glossing gratis')}</div><div class="zitat">Im Kopf: 245&nbsp;€.</div></div>
      </div>
    </div></div>
  </div>
  {folio(7, 'Gut für alle', 'l')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 8 · Rückseite / Start
START = [('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
         ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder 10er-Block – wir zeigen, was wirkt.'),
         ('Ihr Team scannt', '30 Sekunden pro Besuch. Fertig.')]
VERSPRECHEN = ['Keine Fixkosten', 'Bezahlung nur bei Erfolg', 'Monatlich kündbar', 'Stammkundinnen geschützt']


def seite8():
    m = muster(297, 210, 'rechts', kante=50, spanne=26, r=10, saat=5, beschnitt=B, id_='r', weit=0.45)
    schritte = ''.join(f'<div class="st"><div class="nr">{n}</div><h3>{t(a)}</h3><div class="tx">{t(b)}</div></div>'
                       for n, (a, b) in zip(['I', 'II', 'III'], START))
    versprechen = ''.join(f'<span><i></i>{t(v)}</span>' for v in VERSPRECHEN)
    qr = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img', 'qr_lunoracare.svg')).read()
    return f'''<section class="page weiss s8"><div class="trim">{m}
  <div class="inhalt fill" style="left:20mm;width:188mm">
    {kick('Start')}
    <h2>Drei Schritte. <em>Den Rest machen wir.</em></h2>
    <div class="start">{schritte}</div>
    <div class="versprechen">{versprechen}</div>
    <div class="cta unten">
      <div class="cta-text">
        <p class="frage">{t('Spricht etwas dagegen, dass wir Ihnen in 15 Minuten zeigen, wie das für [Name des Betriebs] aussieht?')}</p>
        <p class="tx">{t('Geschenkt, auch ohne Teilnahme: Ihre Leerstands-Rechnung – was leere Termine kosten.')}</p>
        <div class="cta-zeile"><span class="knopf">Gespräch vereinbaren</span>
          <span class="kontakt">{t('[Ihr Ansprechpartner] · [Telefon] · [E-Mail]')}</span></div>
      </div>
      <div class="qr">{qr}<span>lunoracare.com</span></div>
    </div>
  </div>
</div></section>'''


SEITEN_CSS = '''
/* Titel */
.titelblock{position:absolute;left:150mm;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:4mm}
.titel h1{font:300 49pt/1 var(--serif);letter-spacing:.42em;margin-right:-.42em;color:var(--ink)}
.titelregel{width:15mm;height:.3mm;background:var(--gold);margin:8mm 0 6.5mm}
.einladung{font:400 7.2pt/1 var(--sans);letter-spacing:.44em;margin-right:-.44em;text-transform:uppercase;color:var(--gold-tief)}

/* Seite 2 */
.s2 .punkte{border-top:.25mm solid var(--linie)}
.s2 .pkt:last-child{border-bottom:0}
.s2 .pkt{display:grid;grid-template-columns:11mm 1fr;padding:4.4mm 0;border-bottom:.25mm solid var(--linie);align-items:baseline}
.s2 .pkt .caps{margin-bottom:1.2mm}
.s2 .nischen{margin-top:1mm;display:grid;grid-template-columns:repeat(3,auto);gap:2.2mm 5mm;justify-content:start;padding-left:11mm}
.s2 .nischen span{font:400 6.4pt/1.2 var(--sans);letter-spacing:.06em;color:var(--ink2);display:flex;align-items:center;gap:1.6mm}
.s2 .nischen span::before{content:'';width:1.1mm;height:1.1mm;transform:rotate(45deg);border:.2mm solid var(--gold);flex:none}
.s2 .nischen span.an{color:var(--gold-tief);font-weight:500}
.s2 .nischen span.an::before{background:var(--gold)}

/* Seite 3 */
.s3 .quelle{margin-top:3.5mm}
.s3 .absatz{margin-top:5.5mm;max-width:100mm}
.grosszahl{display:grid;grid-template-columns:auto 1fr;gap:6mm;align-items:end;
  border-top:.25mm solid var(--linie);padding-top:6mm}
.gz{font:300 104pt/.8 var(--serif);color:var(--gold-tief);letter-spacing:-.02em}
.gz span{font-size:.42em;letter-spacing:0;margin-left:1.5mm;vertical-align:.95em}
.grosszahl .zitat{font-size:13pt;margin-bottom:2mm}
.s3 .rechts3{top:20mm;height:168mm}
.s3 h2{font-size:37pt}
.s3 .absatz{font-size:8.8pt}
.s3 .schritte{margin-top:4mm;border-top:.25mm solid var(--linie)}
.schritt{display:grid;grid-template-columns:11mm 1fr;padding:5.4mm 0;border-bottom:.25mm solid var(--linie);align-items:baseline}
.schritt h3{font-size:16.5pt;margin-bottom:1mm}
.stufen{display:flex;gap:5mm;margin-top:2.6mm}
.stufe{display:flex;align-items:center;gap:1.8mm;font:500 5.8pt/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--ink2)}
.stufe i{width:5.4mm;height:5.4mm;border-radius:50%;box-shadow:inset 0 0 0 .2mm rgba(0,0,0,.08)}
.stufe .sand{background:radial-gradient(circle at 35% 30%,#F1E5CF,#D8C3A0)}
.stufe .trav{background:linear-gradient(170deg,#E8DAC3 0 30%,#D9C6A6 30% 34%,#E4D4BA 34% 62%,#CFBA98 62% 66%,#E2D1B5 66%)}
.stufe .marm{background:linear-gradient(135deg,#F7F5F1 0 40%,#C9C3BA 41%,#F2EFEA 43% 70%,#D5CFC6 71%,#F4F1EC 73%)}
.stufe .onyx{background:radial-gradient(circle at 35% 30%,#4A403A,#1E1916)}
.kartenzeile{display:flex;align-items:flex-end;gap:6mm}
.karte{position:relative;flex:none;width:92mm;height:58mm;border-radius:3.2mm;background:linear-gradient(150deg,#352B25,#211A16);
  color:#F3ECE2;padding:5mm 5.5mm;overflow:hidden;box-shadow:0 2.5mm 6mm rgba(42,34,30,.22)}
.km{position:absolute;inset:0;opacity:.28}
.km .muster{left:0;top:0;width:100%;height:100%}
.k-kopf{position:relative;display:flex;justify-content:space-between;font:500 6pt/1 var(--sans);letter-spacing:.38em;color:var(--gold-hell)}
.k-stufe{letter-spacing:.24em;text-transform:uppercase}
.k-punkte{position:relative;margin-top:6mm;display:flex;align-items:baseline;gap:2mm}
.k-punkte b{font:300 27pt/1 var(--serif);color:#F6EFE6}
.k-punkte span{font:400 6.5pt/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:rgba(243,236,226,.7)}
.k-balken{position:relative;margin-top:2.6mm;width:46mm;height:.5mm;background:rgba(243,236,226,.2)}
.k-balken i{position:absolute;left:0;top:0;bottom:0;width:86%;background:var(--gold-hell)}
.k-ziel{position:relative;margin-top:1.6mm;font:400 6pt/1 var(--sans);color:rgba(243,236,226,.7);letter-spacing:.04em}
.k-zeilen{position:absolute;left:5.5mm;right:5.5mm;bottom:4.6mm;font:400 6pt/1 var(--sans);color:rgba(243,236,226,.85)}
.k-zeilen div{display:flex;justify-content:space-between;padding:1.5mm 0;border-top:.2mm solid rgba(215,190,139,.28)}
.k-zeilen b{font-weight:500;color:var(--gold-hell)}
.kartenzeile .klein{padding-bottom:1mm}
.kartenzeile .ph{border-bottom-color:rgba(215,190,139,.6)}

/* Ablauf Julia / Mira */
.ablauf{margin-top:6mm;display:grid;gap:0 7mm}
.ablauf.zwei{grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(3,auto)}
.ablauf.drei{grid-template-columns:1fr}
.ablauf.drei .ab{display:grid;grid-template-columns:31mm 1fr 43mm;gap:5mm;align-items:baseline;padding:3mm 0 3.2mm}
.ablauf.drei .ab-kopf{margin:0}
.ablauf.drei .zitat{margin-top:0}
.ab{border-top:.25mm solid var(--linie);padding:2.6mm 0 3.2mm}
.ab-kopf{display:flex;align-items:baseline;gap:2.4mm;margin-bottom:1.2mm}
.ab-t{font:500 11.6pt/1.15 var(--serif);color:var(--ink)}
.ab-nr{font:italic 400 11pt/1 var(--serif);color:var(--gold)}
.ab .tx{font-size:7.7pt;line-height:1.5}
.ab .zitat{margin-top:1.4mm;font-size:10pt;color:var(--ink)}
.zahlen{display:grid;grid-template-columns:repeat(3,1fr);gap:7mm;margin-top:auto;border-top:.25mm solid var(--gold);padding-top:3.6mm}
.zahlen .zahl{font-size:24pt}
.s5 .zahlen{grid-template-columns:.85fr 1.35fr .8fr}
.s5 .zahlen .zahl{font-size:20.5pt}
.zahlen .tx{font-size:7pt;line-height:1.45;margin-top:1.4mm}
.fusszeile{display:flex;justify-content:space-between;align-items:baseline;margin-top:3.6mm;gap:4mm}
.weiter{white-space:nowrap}
.weiter{font:italic 400 10pt/1.2 var(--serif);color:var(--gold-tief);text-align:right}
.weiter b{font-style:normal;font-weight:400}
.s5 .ablauf{margin-top:6mm}
.s5 .zahlen{margin-top:6mm}
.band{display:flex;align-items:center;gap:6mm;margin-top:5mm;padding:4mm 0;border-top:.25mm solid var(--gold);border-bottom:.25mm solid var(--gold)}
.band .zahl{font-size:31pt}
.band-t{font:italic 400 12.6pt/1.25 var(--serif);color:var(--ink);margin-bottom:1mm;white-space:nowrap}

/* Seite 6 */
.deko6{position:absolute;inset:0;opacity:.06}
.s6 .gz{color:var(--gold-hell);font-size:104pt}
.zitat.hell{color:#F3ECE2;font-size:15pt;margin-top:3mm;margin-bottom:2mm}
.vergleich{width:100%;border-collapse:collapse;table-layout:fixed}
.vergleich th,.vergleich td{text-align:left;vertical-align:top;padding:6mm 3.4mm 6mm 0;border-bottom:.25mm solid rgba(215,190,139,.22)}
.vergleich thead th{font:500 6.2pt/1 var(--sans);letter-spacing:.28em;text-transform:uppercase;color:rgba(243,236,226,.55);padding-bottom:3.4mm;border-bottom:.25mm solid rgba(215,190,139,.5)}
.vergleich tbody th{font:500 6.2pt/1.4 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:var(--gold-hell);width:30mm}
.vergleich td{font:400 8.4pt/1.45 var(--sans);color:rgba(243,236,226,.62)}
.vergleich .lu{color:#F6EFE6;padding-left:3.6mm;background:rgba(215,190,139,.08)}
.vergleich td.lu{font:italic 400 12pt/1.25 var(--serif);color:#F6EFE6}
.vergleich thead th.lu{color:var(--gold-hell);border-top:.3mm solid var(--gold-hell);padding-top:3.2mm}
.vergleich thead th.lu .fi{vertical-align:-1mm;margin-right:1.8mm;color:var(--gold-hell)}
.vergleich thead th:first-child{width:30mm}
.vergleich tbody tr:last-child .lu{border-bottom:.3mm solid var(--gold-hell)}
.s6 .notiz{margin-top:4mm}

/* Seite 7 */
.paar{display:grid;grid-template-columns:1fr 1fr;gap:8mm;margin-top:9mm}
.paar .caps{margin-bottom:2mm}
.s7 .paar h3{font-size:17pt;line-height:1.15;margin-bottom:1.6mm}
.angebot{margin-top:5.5mm;font-size:19pt;margin-bottom:1mm}
.paar.unten{margin-top:6mm}
.liste{list-style:none;margin-top:1.4mm}
.liste li{font:400 8.2pt/1.5 var(--sans);color:var(--ink2);padding:1.3mm 0 1.3mm 6mm;position:relative;border-bottom:.2mm solid rgba(140,107,58,.18)}
.liste li::before{content:'';position:absolute;left:0;top:3.2mm;width:3.2mm;height:.25mm;background:var(--gold)}
.vgl{display:grid;gap:3mm}
.vk{border:.25mm solid rgba(140,107,58,.25);padding:3mm 4mm}
.vk.an{border:.35mm solid var(--gold);background:rgba(255,255,255,.55)}
.vk .caps.grau{color:var(--ink3)}
.vk-p{font:400 8.2pt/1.4 var(--sans);color:var(--ink2);margin:1.4mm 0 .6mm}
.vk .zitat{font-size:12pt}
.vk.an .zitat{color:var(--gold-tief)}

/* Seite 8 */
.start{display:grid;grid-template-columns:repeat(3,1fr);gap:8mm;margin-top:10mm}
.st{border-top:.25mm solid var(--linie);padding-top:3.4mm}
.st .nr{margin-bottom:2mm}
.st h3{font-size:16pt;margin-bottom:1.4mm}
.versprechen{display:flex;gap:7mm;margin-top:10mm;flex-wrap:wrap}
.versprechen span{display:flex;align-items:center;gap:2mm;font:500 6.2pt/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--ink2)}
.versprechen i{width:1.4mm;height:1.4mm;background:var(--gold);transform:rotate(45deg)}
.cta{height:68mm;background:var(--espresso);display:flex;justify-content:space-between;padding:8mm 8mm 8mm 9mm;gap:8mm}
.cta-text{display:flex;flex-direction:column;justify-content:space-between}
.frage{font:italic 300 19pt/1.25 var(--serif);color:#F6EFE6;max-width:128mm}
.cta .tx{color:rgba(243,236,226,.7);font-size:7.6pt}
.cta-zeile{display:flex;align-items:center;gap:6mm}
.knopf{font:500 6.4pt/1 var(--sans);letter-spacing:.3em;text-transform:uppercase;color:var(--espresso);background:var(--gold-hell);padding:3mm 5mm}
.kontakt{font:400 7.4pt/1 var(--sans);color:rgba(243,236,226,.8)}
.cta .ph{border-bottom-color:rgba(215,190,139,.7)}
.qr{flex:none;width:38mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2mm;background:#FBF8F3;padding:3.4mm}
.qr svg{width:30mm;height:30mm;display:block}
.qr span{font:500 5.4pt/1 var(--sans);letter-spacing:.2em;color:var(--ink2);text-transform:uppercase}

/* Versalziffern überall (Cormorant hat sonst Mediävalziffern) */
body *{font-variant-numeric:lining-nums proportional-nums!important}
'''


def bauen():
    page_css = (f':root{{--b:{B}mm}}\n@page{{size:{297 + 2 * B}mm {210 + 2 * B}mm;margin:0}}\n'
                f'html,body{{width:{297 + 2 * B}mm}}')
    seiten = [seite1(), seite2(), seite3(), seite4(), seite5(), seite6(), seite7(), seite8()]
    doc = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<title>Lunora – Ihre persönliche Einladung · Friseur</title>
<link rel="stylesheet" href="quer.css">
<style>{page_css}{SEITEN_CSS}</style>
</head><body>
{''.join(seiten)}
</body></html>'''
    ziel = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + '.html')
    with open(ziel, 'w', encoding='utf-8') as f:
        f.write(doc)
    print('geschrieben:', ziel)


if __name__ == '__main__':
    bauen()
