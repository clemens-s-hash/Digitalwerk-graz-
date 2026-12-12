"""Lunora-Broschüre 01 Friseur – v5.8 im Querformat (A4 quer, 8 Seiten, Rückstichheftung).

Gegenüber v5.7:
- Seite 4 und 6: neue Bilder im Look der beiden Fotos, die der Kunde ausgesucht hat (Seite 4: helle
  Ladenzone mit schwarzen Lederstühlen, Fensterbank und Glühbirnen; Seite 6: graue Wände mit Leisten,
  beleuchtete Rundspiegel, Wandlaternen, Kronleuchter, Samtsessel – links eng geschnitten, Fokus auf
  Sessel). Neu erzeugt, keine Kopie der Fotos. Filter wie bisher, gerechnet in filterbilder_v58.py.
- Seite 2 und alles andere unverändert aus v5.7.

Gegenüber v5.6 (v5.7):
- Kein grauer Rand mehr um Karte (Seite 3) und Aufsteller (Seite 5) in Apple Vorschau, WhatsApp und
  der Claude-App: Die weichen CSS-Schatten (box-shadow mit Unschärfe) landeten im PDF als Softmaske,
  die Apple PDFKit als grauen Kasten zeichnet. Der Schatten ist jetzt ein Stapel abgerundeter
  Rechtecke in Volltonfarben (schatten()), ganz ohne Transparenz.
- Seiten 2, 4, 6: neue, realistischere Salonbilder (Altbau in Graz, echte Bedienplätze und
  Waschplätze, gemischtes Tages- und Kunstlicht). Filter wie v5.3, gerechnet in filterbilder_v57.py.
Alles andere unverändert aus v5.6.

Aufruf aus lunora/broschueren:
  python3 design/filterbilder_v58.py                → Hintergrundbilder rechnen (img_raum/filter_v58/)
  python3 design/build_friseur_quer_v58.py          → Bildschirm-HTML (297 × 210 mm)
  python3 design/build_friseur_quer_v58.py druck    → Druck-HTML mit 3 mm Beschnitt (303 × 216 mm)
  node design/render_quer.js <Name>
"""
import html
import math
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from muster_hex import HELL, hexmuster  # noqa: E402

DRUCK = len(sys.argv) > 1 and sys.argv[1] == 'druck'
B = 3 if DRUCK else 0                                   # Beschnitt in mm
NAME = 'Lunora_Broschuere_01_Friseur_v5.8' + ('_Druck' if DRUCK else '')
ART = 'druck' if DRUCK else 'web'                 # Hintergrundbilder aus filterbilder_v58.py
SALON = 'Salon Muster'

W_HEX = 11.0          # Streifenbreite des Musters (halbe Sechseckbreite) in mm
Y0_HEX = 14.0         # senkrechte Lage der Reihen, gleich auf Vorder- und Rückseite

# Seitenfarben (RGB). Der Bildfilter in filterbilder_v58.py verwendet genau diese Werte.
FARBE = {
    'sand': '236,227,216',      # Seite 2
    'rose': '238,226,217',      # Seite 3 (wie v5.0)
    'leinen': '238,229,217',    # Seite 4
    'elfenbein': '247,243,236', # Seite 5
    'mokka': '58,44,35',        # Seite 6 (warmes Dunkelbraun wie in der Montelucia-Vorlage)
    'champagner': '239,230,215',# Seite 7
}


def t(s):
    """Text → HTML: geschützte Leerzeichen, [Platzhalter] markieren."""
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]*)\]', r'<span class="ph">\1</span>', s)
    s = s.replace(' – ', ' – ')
    return s


def kick(text):
    return f'<div class="kick">{t(text)}</div>'


def folio(nr, seite):
    pos = 'right:20mm' if seite == 'r' else 'left:20mm'
    return f'<div class="folio" style="{pos}"><b>{nr:02d}</b><i></i><span>Das Programm für Body Care</span></div>'


def hintergrund(seite):
    """Fertig gerechnetes Seitenbild (Foto + Filter in Seitenfarbe), deckt die ganze Seite inkl. Beschnitt."""
    return f'<div class="hgbild"><img src="img_raum/filter_v58/{seite}_{ART}.jpg" alt=""></div>'


# ----------------------------------------------------------------------------- Seite 1 · Titel
def seite1():
    m = hexmuster(297, 210, -B - W_HEX, 13 * W_HEX, w=W_HEX, ruecken=0, y0=Y0_HEX, beschnitt=B, id_='t')
    # Weißer Fugengrund nur unter dem Muster (bis zur letzten Streifenkante bei 13 Streifen = 143 mm)
    grund = f'<div class="fugengrund" style="width:{B + 13 * W_HEX}mm"></div>'
    return f'''<section class="page kachelhell titel">{grund}<div class="trim">{m}
  <div class="titelblock">
    <h1>LUNORA</h1>
    <div class="titelregel"></div>
  </div>
  <div class="einladung"><div class="einl-regel"></div><p>Deine persönliche Einladung</p></div>
</div></section>'''


# ----------------------------------------------------------------------------- Seite 2 · Auftakt
def seite2():
    return f'''<section class="page sand s2">
{hintergrund('s2')}
<div class="trim">
  <div class="inhalt fill" style="left:172mm;width:105mm">
    {kick('Für Studios')}
    <h2 class="auftakt">Gäste, die wiederkommen. <em>Und neue dazu.</em></h2>
    <p class="lead">lunoracare ist das Programm für Body Care. Diese Broschüre zeigt, was es für dein Studio bedeutet.</p>
    <div class="unten motto"><div class="regel kurz"></div>
      <p class="zitat">Zeit für deinen Körper ist der neue Luxus.</p>
      <p class="klein">{t('[DOMAIN]')}</p></div>
  </div>
  {folio(2, 'r')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 3 · Das Programm (Kartenseite)
STUFEN = [('Sand', 'sand'), ('Travertin', 'trav'), ('Marmor', 'marm'), ('Onyx', 'onyx')]


def schatten(w, h, r, dy, sigma, alpha, bg, farbe=(42, 34, 30), schritt=0.25):
    """Opaker Ersatz für box-shadow: 0 {dy}mm {2·sigma}mm rgba(farbe, alpha) – v5.7.

    Apple PDFKit (Vorschau, WhatsApp, Claude-App) zeichnet die Softmaske weicher CSS-Schatten als
    grauen Kasten. Darum hier ein Stapel abgerundeter Rechtecke in Volltonfarben: jede Lage ist die
    Seitenfarbe bg, gemischt mit der Schattenfarbe nach dem Gauß-Profil einer Kante (erfc).
    Maße in mm; die Lagen werden von außen nach innen gezeichnet, gleiche Farben zusammengefasst.
    """
    d_max = 3.3 * sigma
    rand = d_max + abs(dy)
    lagen, letzte, d = [], tuple(bg), d_max
    while d > -2 * sigma:
        a = alpha * 0.5 * math.erfc((d - schritt / 2) / (sigma * math.sqrt(2)))
        f = tuple(round(b + (c - b) * a) for b, c in zip(bg, farbe))
        if f != letzte:
            lagen.append(f'<rect x="{rand - d:.3f}" y="{rand + dy - d:.3f}" width="{w + 2 * d:.3f}" '
                         f'height="{h + 2 * d:.3f}" rx="{max(r + d, 0):.3f}" fill="#{f[0]:02X}{f[1]:02X}{f[2]:02X}"/>')
            letzte = f
        d -= schritt
    bw, bh = w + 2 * rand, h + 2 * rand
    return (f'<svg class="schatten" style="left:-{rand:.3f}mm;top:-{rand:.3f}mm;width:{bw:.3f}mm;height:{bh:.3f}mm" '
            f'viewBox="0 0 {bw:.3f} {bh:.3f}" aria-hidden="true">{"".join(lagen)}</svg>')


def rgb(name):
    return tuple(int(x) for x in FARBE[name].split(','))


def karte():
    m = hexmuster(92, 58, 92 - 10 * 3.4, 92, w=3.4, ruecken=92, y0=4, fuge=0.32,
                  gold='#D7BE8B', gold_op=0.34, hell='#F3ECE2', hell_op=0.06, id_='k')
    sch = schatten(92, 58, 3.2, dy=2.5, sigma=3.0, alpha=0.22, bg=rgb('rose'))
    return f'''<div class="schattenbox" style="width:92mm;height:58mm">{sch}<div class="karte">
  <div class="km">{m}</div>
  <div class="k-kopf"><span>LUNORA</span><span class="k-stufe">Travertin</span></div>
  <div class="k-punkte"><b>2.440</b><span>Punkte</span></div>
  <div class="k-balken"><i></i></div>
  <div class="k-ziel">Noch 60 bis Marmor</div>
  <div class="k-zeilen">
    <div><span>{SALON} · Farbe &amp; Glossing</span><b>+70</b></div>
    <div><span>Kosmetikstudio · Augenbrauen</span><b>+25</b></div>
  </div>
</div></div>'''


def seite3():
    stufen = ''.join(f'<div class="stufe"><i class="{k}"></i><span>{n}</span></div>' for n, k in STUFEN)
    start = ''.join(f'<span>{t(b)}</span>' for b in ['Haut, Haare, Nägel', 'Wohlfühlen', 'Bewegung und Sport'])
    bald = ''.join(f'<span>{t(b)}</span>' for b in ['Body Detox', 'Longevity', 'Retreats'])
    return f'''<section class="page rose s3"><div class="trim">
  <div class="inhalt fill" style="left:20mm;width:112mm">
    {kick('Das Programm')}
    <h2>Zeit für deinen Körper <em>ist der neue Luxus.</em></h2>
    <p class="tx absatz">lunoracare ist das Programm für Body Care. Es verbindet Pflege, Erholung, Bewegung
      und Longevity. Mitglieder sammeln bei jedem Besuch Punkte, steigen in Stufen auf und entdecken dabei neue Studios.</p>
    <div class="heisst unten">
      <div class="caps">Für dein Studio heißt das</div>
      <p class="zitat">Deine Gäste haben einen Grund wiederzukommen. Und Mitglieder aus anderen Bereichen entdecken dich.</p>
    </div>
  </div>
  <div class="inhalt fill rechts3" style="left:150mm;width:127mm">
    <div class="block">
      <div class="caps">Sechs Bereiche</div>
      <div class="bereiche"><span class="bl">Zum Start</span><div class="bw">{start}</div></div>
      <div class="bereiche bald"><span class="bl">Bald</span><div class="bw">{bald}</div></div>
    </div>
    <div class="block">
      <div class="caps">Vier Stufen</div>
      <div class="stufen">{stufen}</div>
      <p class="tx">Wer öfter kommt, steigt auf. Mit jeder Stufe stehen mehr Angebote offen.</p>
    </div>
    <div class="kartenzeile unten">{karte()}<p class="klein">So sehen Mitglieder<br>ihre Punkte und ihre Stufe.</p></div>
  </div>
  {folio(3, 'r')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 4 · Dein Vorteil
VORTEILE = [
    ('Stammgäste bleiben', 'Deine Gäste sammeln bei jedem Besuch Punkte. Das gibt ihnen einen Grund, wiederzukommen.'),
    ('Neue Gäste finden dich', 'Mitglieder aus anderen Bereichen entdecken dein Studio in der App und auf der Website.'),
    ('Angebote, die mehr verkaufen', 'Mit eigenen Angeboten gibst du Mitgliedern einen Anlass, mehr bei dir zu buchen.'),
    ('Wenig Aufwand', 'Du brauchst kein neues Gerät und keinen Umbau. lunoracare läuft am Handy mit.'),
]
NOTIZEN_4 = [('Du bestimmst', 'Leistungen, Preise und Termine legst du fest wie bisher.'),
             ('In guter Gesellschaft', 'Aufgenommen werden Studios, die zum Programm passen.')]


def notizen(paare, klasse=''):
    return f'<div class="notizen {klasse}">' + ''.join(
        f'<div><div class="caps">{t(a)}</div><div class="tx">{t(b)}</div></div>' for a, b in paare) + '</div>'


def seite4():
    vorteile = ''.join(f'<div class="vt"><h3>{t(a)}</h3><div class="tx">{t(b)}</div></div>' for a, b in VORTEILE)
    return f'''<section class="page leinen s4">
{hintergrund('s4')}
<div class="trim">
  <div class="inhalt fill" style="left:168mm;width:109mm">
    {kick('Dein Vorteil')}
    <h2>Was dein Studio<br><em>davon hat</em></h2>
    <div class="vorteile mitte">{vorteile}</div>
    <div class="unten">{notizen(NOTIZEN_4)}</div>
  </div>
  {folio(4, 'r')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 5 · Im Alltag
ALLTAG = [('Einladen', 'Du lädst deine Gäste im Studio ein. Die Anmeldung dauert nur einen Moment.'),
          ('Bestätigen', 'Nach dem Besuch bestätigst du ihn am Handy. Dein Gast bekommt seine Punkte.'),
          ('Fertig', 'Alles Weitere läuft von selbst. Den Überblick behältst du in deinem Dashboard.')]
NOTIZEN_5 = [('Kein neues Gerät', 'Ein Handy oder Tablet reicht.'),
             ('Wir sind für dich da', 'Bei der Einrichtung und danach, wenn du Fragen hast.')]


def qr():
    return open(os.path.join(HIER, 'img', 'qr_lunoracare.svg'), encoding='utf-8').read()


def aufsteller():
    m = hexmuster(74, 104, 74 - 6 * 3.4, 74, w=3.4, ruecken=74, y0=6, fuge=0.32,
                  gold='#D7BE8B', gold_op=0.34, hell='#F3ECE2', hell_op=0.06, id_='a')
    sch = schatten(74, 104, 2.6, dy=3.0, sigma=4.0, alpha=0.28, bg=rgb('elfenbein'))
    return f'''<div class="schattenbox" style="width:74mm;height:104mm">{sch}<div class="aufsteller">
  <div class="km">{m}</div>
  <div class="a-kopf">LUNORA</div>
  <p class="a-satz">Hier sammelst du Punkte bei jedem Besuch.</p>
  <div class="a-qr">{qr()}</div>
  <div class="a-fuss">Dein Studio ist Partner<br>von lunoracare</div>
</div></div>'''


def seite5():
    schritte = ''.join(f'<div class="schritt"><div class="nr">{i}</div><div><h3>{t(a)}</h3><div class="tx">{t(b)}</div></div></div>'
                       for i, (a, b) in enumerate(ALLTAG, 1))
    return f'''<section class="page elfenbein s5"><div class="trim">
  <div class="inhalt fill" style="left:20mm;width:142mm">
    {kick('Im Alltag')}
    <h2>Einladen, bestätigen, <em>fertig.</em></h2>
    <p class="lead">Im Studio ändert sich wenig. Bezahlt wird wie bisher bei dir, lunoracare läuft am Handy mit.</p>
    <div class="schritte mitte">{schritte}</div>
    <div class="unten">{notizen(NOTIZEN_5)}</div>
  </div>
  <div class="aufbau">{aufsteller()}<p class="klein">Der Aufsteller für dein Studio</p></div>
  {folio(5, 'l')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 6 · Abrechnung
ABRECHNUNG = [
    ('Nach Buchungen', 'Du zahlst einen Anteil an dem, was Mitglieder bei dir buchen.'),
    ('Fair verteilt', 'Für Gäste, die du schon hast, ist der Anteil kleiner als für Gäste, die neu über lunoracare zu dir finden.'),
    ('Automatisch', 'Die Abrechnung läuft von selbst. Du bekommst eine übersichtliche Rechnung.'),
    ('Ohne lange Bindung', 'Du kannst pausieren oder aufhören. Die Punkte deiner Gäste bleiben.'),
]


def seite6():
    zeilen = ''.join(f'<tr><th>{t(a)}</th><td>{t(b)}</td></tr>' for a, b in ABRECHNUNG)
    return f'''<section class="page espresso mokka s6">
{hintergrund('s6')}
<div class="trim">
  <div class="inhalt fill" style="left:158mm;width:119mm">
    {kick('Abrechnung')}
    <h2>Abgerechnet wird<br><em>je Buchung.</em></h2>
    <table class="abrechnung"><tbody>{zeilen}</tbody></table>
    <div class="unten konditionen">
      <h3>Die Konditionen besprechen wir persönlich</h3>
      <div class="tx">Vor deiner Zusage bekommst du sie schriftlich, passend zu deinem Studio.</div>
    </div>
  </div>
  {folio(6, 'r')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 7 · Angebote + Gründungspartner
ANGEBOTE = [('Für Punkte', 'Ein Angebot mit Punkten',
             'Mitglieder lösen dafür ihre Punkte ein. Das kann ein Extra zu einer Leistung sein oder etwas zum Kennenlernen.'),
            ('Ab Travertin', 'Ein Angebot ab einer Stufe',
             'Es steht Mitgliedern ab einer bestimmten Stufe offen. Das kann ein Vorzug sein, den es sonst nicht gibt.')]
NOTIZEN_7 = [('Dein Inhalt', 'Was du anbietest, legst du selbst fest.'),
             ('Dein Tempo', 'Zum Start reichen zwei. Weitere kommen dazu, wenn du möchtest.'),
             ('Auch gemeinsam', 'Auf Wunsch zusammen mit Studios aus anderen Bereichen.')]
BEKOMMST = ['das Kennzeichen Gründungspartner', 'einen Platz in unserer Startkampagne',
            'Sichtbarkeit im Magazin und auf unseren Kanälen', 'mehr Punkte für deine Gäste in der Gründungsphase']
ZUSAGST = ['deine Zusage als Gründungspartner', 'zwei Angebote zum Start', 'die Einladung an deine Gäste']


def liste(punkte):
    return '<ul class="liste">' + ''.join(f'<li>{t(p)}</li>' for p in punkte) + '</ul>'


# Seite 7: ruhige Fläche „Gründungspartner“ (ohne Muster), etwas tiefer als die Seite (Champagner #EFE6D7)
P7_X = 143.0                     # linke Kante der Fläche in mm
P7_FLAECHE = '#E8DCC8'


def seite7():
    angebote = ''.join(f'<div class="ang"><div class="ang-nr">{nr}</div><span class="etikett">{t(a)}</span>'
                       f'<h3>{t(b)}</h3><div class="tx">{t(c)}</div></div>'
                       for nr, (a, b, c) in zip(('I', 'II'), ANGEBOTE))
    return f'''<section class="page champagner s7"><div class="trim">
  <div class="flaeche7" style="left:{P7_X}mm;background:{P7_FLAECHE}"></div>
  <div class="inhalt fill" style="left:20mm;width:111mm">
    {kick('Angebote')}
    <h2>Zwei Angebote <em>zum Start.</em></h2>
    <p class="tx intro">Mitglieder lösen ihre Punkte für Angebote ein. Jedes Studio bringt deshalb zwei eigene mit.
      Ein Angebot kann ein Extra sein, kein Nachlass. Den Inhalt bestimmst du.</p>
    <div class="angebote mitte">{angebote}</div>
    <div class="unten">{notizen(NOTIZEN_7, 'drei')}</div>
  </div>
  <div class="inhalt fill" style="left:160mm;width:117mm">
    {kick('Gründungspartner')}
    <h2>Von Anfang an <em>dabei.</em></h2>
    <p class="tx intro">Die ersten Studios in jedem Gebiet starten als Gründungspartner. Die Plätze sind begrenzt.</p>
    <div class="listen mitte">
      <div><div class="caps">Was du bekommst</div>{liste(BEKOMMST)}</div>
      <div><div class="caps">Was du zusagst</div>{liste(ZUSAGST)}</div>
    </div>
    <div class="unten pool">
      <h3>Auf Wunsch: der Marketing-Pool</h3>
      <div class="tx">Zusätzliche Sichtbarkeit für dein Studio, mit Inhalten für unsere Kanäle und für deine. Freiwillig und eigens vereinbart.</div>
    </div>
  </div>
  {folio(7, 'r')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 8 · So geht es weiter (Rückseite)
WEITER = [('Gespräch', 'Wir kommen zu dir ins Studio und zeigen dir, wie lunoracare aussieht.'),
          ('Zusage', 'Du bekommst die Konditionen schriftlich. Passt es für dich, sagst du zu.'),
          ('Einrichtung', 'Du richtest dein Studio Schritt für Schritt ein, in deinem Tempo. Wir helfen dabei.'),
          ('Start', 'Dein Studio ist dabei, sobald lunoracare in deinem Gebiet startet.')]
MITBRINGEN = ['deine Leistungen', 'zwei Angebote für Mitglieder', 'ein paar Bilder und die Eckdaten deines Studios',
              'etwas Zeit für die Einrichtung']


def seite8():
    m = hexmuster(297, 210, 297 - 5 * W_HEX, 297 + B + W_HEX, w=W_HEX, ruecken=297, y0=Y0_HEX, beschnitt=B, id_='r')
    schritte = ''.join(f'<div class="st"><div class="nr">{i}</div><h3>{t(a)}</h3><div class="tx">{t(b)}</div></div>'
                       for i, (a, b) in enumerate(WEITER, 1))
    # wie der Titel: Seite in der Farbe der hellen Kacheln, weißer Fugengrund nur unter dem Muster
    grund = f'<div class="fugengrund" style="left:{B + 297 - 5 * W_HEX}mm;right:0"></div>'
    return f'''<section class="page kachelhell s8">{grund}<div class="trim">{m}
  <div class="inhalt fill" style="left:20mm;width:206mm">
    {kick('So geht es weiter')}
    <h2>In vier Schritten <em>dabei.</em></h2>
    <div class="start mitte">{schritte}</div>
    <div class="abschluss unten">
      <div class="mitbringen"><div class="caps">Was du mitbringst</div>{liste(MITBRINGEN)}
        <p class="zitat motto8">Zeit für deinen Körper ist der neue Luxus.</p></div>
      <div class="kontakt">
        <div class="k-titel">Dein Kontakt</div>
        <div class="feld">Name</div><div class="feld">Telefon</div><div class="feld">E-Mail</div>
        <div class="k-daten">{t('[E-MAIL]')}<br>{t('[DOMAIN]')}/partner<br>Instagram {t('[@KANAL]')}</div>
      </div>
    </div>
  </div>
</div></section>'''


SEITEN_CSS = '''
/* v5.6 Lesbarkeit: Grundschriften größer, Schriftgrau dunkler */
:root{--ink2:#4B4039;--ink3:#706358}
.tx{font-size:10pt;line-height:1.55}
.klein{font-size:7.8pt}
.caps{font-size:7.2pt;letter-spacing:.22em}
.kick{font-size:7.2pt;letter-spacing:.3em}
.folio{font-size:6.4pt}
.folio b{font-size:9.5pt}
.lead{font-size:13.8pt}
.zitat{font-size:12pt}
.kachelhell{--bg:@HELL@}   /* Titel: Hintergrund in der Farbe der hellen Kacheln */
.fugengrund{position:absolute;left:0;top:0;bottom:0;background:#FFFFFF}
.sand{--bg:#ECE3D8} .leinen{--bg:#EEE5D9} .mokka{--bg:#3A2C23}

/* Titel */
.titelblock{position:absolute;left:143mm;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:2mm}
.titel h1{font:400 40pt/1 var(--serif);letter-spacing:.36em;margin-right:-.36em;color:var(--ink)}
.titelregel{width:13mm;height:.3mm;background:var(--gold);margin-top:7.5mm}
.einladung{position:absolute;right:20mm;bottom:19mm;text-align:right}
.einl-regel{width:9mm;height:.3mm;background:var(--gold);margin:0 0 4.2mm auto}
.einladung p{font:italic 400 19pt/1.2 var(--serif);color:var(--ink2);letter-spacing:.005em}

/* allgemein */
.hgbild{position:absolute;left:0;top:0;width:100%;height:100%}
.hgbild img{display:block;width:100%;height:100%}
.inhalt.fill > .mitte{margin-top:auto}
.kick{display:block}
.regel.kurz{width:12mm;background:var(--gold);height:.3mm;margin-bottom:5mm}
.notizen{display:grid;grid-template-columns:1fr 1fr;gap:8mm}
.notizen.drei{grid-template-columns:repeat(3,1fr);gap:6mm}
.notizen > div{border-top:.25mm solid var(--linie);padding-top:3.4mm}
.notizen .caps{margin-bottom:1.6mm}
.notizen .tx{font-size:9.6pt;line-height:1.5}

/* Seite 2 */
.s2 h2.auftakt{font-size:38pt;line-height:1.04;margin-top:7mm}
.s2 .lead{margin-top:7mm;font-size:14.6pt;max-width:102mm}
.s2 .motto .zitat{font-size:15pt;color:var(--gold-tief)}
.s2 .motto .klein{margin-top:2mm}

/* Seite 3 */
.s3 h2{font-size:37pt}
.s3 .absatz{margin-top:6mm;max-width:106mm;font-size:10pt}
.heisst{border-top:.25mm solid var(--linie);padding-top:5.5mm}
.heisst .caps{margin-bottom:3mm}
.heisst .zitat{font-size:17pt;line-height:1.28;max-width:104mm}
.s3 .rechts3{top:20mm;height:168mm}
.s3 .block{border-top:.25mm solid var(--linie);padding:5mm 0 6mm}
.s3 .block:nth-child(2){border-bottom:.25mm solid var(--linie)}
.s3 .block > .caps{margin-bottom:4mm}
.bereiche{display:grid;grid-template-columns:19mm 1fr;align-items:baseline;margin-top:2.2mm}
.bereiche .bl{font:500 6.4pt/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--ink3)}
.bereiche .bw{display:flex;flex-wrap:nowrap;gap:0;white-space:nowrap}
.bereiche .bw span{font:400 13pt/1.3 var(--serif);color:var(--ink);padding-right:3.2mm;margin-right:3.2mm;border-right:.25mm solid var(--linie)}
.bereiche .bw span:last-child{border-right:0;margin-right:0;padding-right:0}
.bereiche.bald .bw span{font-style:italic;color:var(--ink3)}
.stufen{display:flex;gap:6mm;margin:1mm 0 4mm}
.stufe{display:flex;align-items:center;gap:2mm;font:500 6.6pt/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--ink2)}
.stufe i{width:6.4mm;height:6.4mm;border-radius:50%;box-shadow:inset 0 0 0 .2mm rgba(0,0,0,.08)}
.stufe .sand{background:radial-gradient(circle at 35% 30%,#F1E5CF,#D8C3A0)}
.stufe .trav{background:linear-gradient(170deg,#E8DAC3 0 30%,#D9C6A6 30% 34%,#E4D4BA 34% 62%,#CFBA98 62% 66%,#E2D1B5 66%)}
.stufe .marm{background:linear-gradient(135deg,#F7F5F1 0 40%,#C9C3BA 41%,#F2EFEA 43% 70%,#D5CFC6 71%,#F4F1EC 73%)}
.stufe .onyx{background:radial-gradient(circle at 35% 30%,#4A403A,#1E1916)}
.kartenzeile{display:flex;align-items:flex-end;gap:6mm}
.schattenbox{position:relative;flex:none}
.schatten{position:absolute;overflow:visible}
.kartenzeile .klein,.aufbau .klein{position:relative}  /* Bildunterschrift über der Schattenfläche */
.karte{position:relative;width:92mm;height:58mm;border-radius:3.2mm;background:linear-gradient(150deg,#352B25,#211A16);
  color:#F3ECE2;padding:5mm 5.5mm;overflow:hidden}
.km{position:absolute;inset:0}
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

/* Seite 4 */
.s4 h2{font-size:34pt}
.vorteile{display:grid;grid-template-columns:1fr 1fr;gap:9mm 8mm;margin-top:11mm}
.vt h3{font-size:15.5pt;line-height:1.15;margin-bottom:2.2mm}
.vt .tx{font-size:9.8pt;line-height:1.55}

/* Seite 5 */
.s5 .lead{max-width:120mm}
.s5 .schritte{margin-top:8mm;border-top:.25mm solid var(--linie)}
.schritt{display:grid;grid-template-columns:11mm 1fr;padding:5mm 0 5.4mm;border-bottom:.25mm solid var(--linie);align-items:baseline}
.schritt .nr{font-size:15pt}
.schritt h3{font-size:17pt;margin-bottom:1.2mm}
.aufbau{position:absolute;left:186mm;top:42mm;width:74mm;display:flex;flex-direction:column;align-items:center;gap:5mm}
.aufsteller{position:relative;width:74mm;height:104mm;border-radius:2.6mm;background:linear-gradient(155deg,#362C26,#1F1915);
  color:#F3ECE2;overflow:hidden;padding:7mm 6.5mm}
.a-kopf{position:relative;font:500 6.2pt/1 var(--sans);letter-spacing:.4em;color:var(--gold-hell)}
.a-satz{position:relative;margin-top:7mm;font:300 17pt/1.2 var(--serif);color:#F6EFE6;max-width:46mm}
.a-qr{position:absolute;left:6.5mm;bottom:15mm;width:31mm;height:31mm;background:#FBF8F3;border-radius:1.4mm;padding:3mm}
.a-qr svg{width:100%;height:100%;display:block}
.a-fuss{position:absolute;left:6.5mm;right:6.5mm;bottom:7mm;font:500 5.8pt/1.3 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:rgba(215,190,139,.9)}
.aufbau .klein{text-align:center}

/* Seite 6 */
.s6 h2{font-size:34pt}
.abrechnung{width:100%;border-collapse:collapse;margin-top:10mm}
.abrechnung th,.abrechnung td{text-align:left;vertical-align:baseline;padding:5.6mm 0;border-bottom:.25mm solid rgba(215,190,139,.22)}
.abrechnung tr:first-child th,.abrechnung tr:first-child td{border-top:.25mm solid rgba(215,190,139,.45)}
.abrechnung th{width:42mm;font:500 7.6pt/1.4 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--gold-hell);padding-right:4mm}
.abrechnung td{font:400 11pt/1.5 var(--sans);color:rgba(243,236,226,.82)}
.konditionen{border-left:.35mm solid var(--gold-hell);padding:1mm 0 1mm 6mm}
.konditionen h3{font-size:17pt;color:#F6EFE6;margin-bottom:1.6mm}
.konditionen .tx{color:rgba(243,236,226,.7)}

/* Seite 7 */
.s7 h2{font-size:29pt}
.s7 .intro{margin-top:5mm}
.flaeche7{position:absolute;top:calc(-1 * var(--b));bottom:calc(-1 * var(--b));right:calc(-1 * var(--b))}
.angebote{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:8mm}
.ang{position:relative;background:#F6F0E6;border:.25mm solid #C9AE80;padding:6.2mm 5.6mm 6mm}
.ang::before{content:'';position:absolute;left:1.3mm;top:1.3mm;right:1.3mm;bottom:1.3mm;border:.2mm solid #E2D2B4}
.ang-nr{position:absolute;right:5.2mm;top:4.4mm;font:italic 300 24pt/1 var(--serif);color:#C9AE80}
.etikett{display:inline-block;font:500 6.6pt/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--gold-tief);
  border:.25mm solid var(--gold);border-radius:4mm;padding:1.3mm 2.6mm 1.2mm}
.ang h3{font-size:14.5pt;line-height:1.15;margin:3.4mm 0 1.6mm}
.ang .tx{font-size:9.4pt;line-height:1.5}
.listen{display:grid;grid-template-columns:1fr 1fr;gap:7mm;margin-top:8mm}
.listen .caps{margin-bottom:2mm}
.liste{list-style:none}
.liste li{font:400 9.6pt/1.45 var(--sans);color:var(--ink2);padding:1.5mm 0 1.5mm 5.5mm;position:relative}
.liste li::before{content:'';position:absolute;left:0;top:3.4mm;width:3mm;height:.25mm;background:var(--gold)}
.pool{border-top:.25mm solid var(--gold);padding-top:4.6mm}
.pool h3{font-size:15pt;margin-bottom:1.6mm}

/* Seite 8 */
.start{display:grid;grid-template-columns:repeat(4,1fr);gap:7mm;margin-top:10mm}
.st{border-top:.25mm solid var(--linie);padding-top:3.4mm}
.st .nr{margin-bottom:2.2mm;font-size:14pt}
.st h3{font-size:16pt;margin-bottom:1.6mm}
.abschluss{display:grid;grid-template-columns:1fr 84mm;gap:12mm;align-items:end}
.mitbringen .liste{margin-top:1mm}
.motto8{margin-top:7mm;font-size:16pt;color:var(--gold-tief)}
.kontakt{border:.3mm solid var(--gold);background:#FCFAF6;padding:5.4mm 6mm 5.6mm}
.k-titel{font:400 15pt/1 var(--serif);color:var(--ink);margin-bottom:3mm}
.feld{font:400 7pt/1 var(--sans);letter-spacing:.18em;text-transform:uppercase;color:var(--ink3);border-bottom:.25mm solid var(--linie);padding:4.6mm 0 1.3mm}
.k-daten{margin-top:4.4mm;font:400 9pt/1.65 var(--sans);color:var(--ink2)}

/* Versalziffern überall (Cormorant hat sonst Mediävalziffern) */
body *{font-variant-numeric:lining-nums proportional-nums!important}
'''


def bauen():
    page_css = (f':root{{--b:{B}mm}}\n@page{{size:{297 + 2 * B}mm {210 + 2 * B}mm;margin:0}}\n'
                f'html,body{{width:{297 + 2 * B}mm}}')
    seiten = [seite1(), seite2(), seite3(), seite4(), seite5(), seite6(), seite7(), seite8()]
    doc = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<title>lunoracare – Deine persönliche Einladung · Friseur</title>
<link rel="stylesheet" href="quer.css">
<style>{page_css}{SEITEN_CSS.replace('@HELL@', HELL)}</style>
</head><body>
{''.join(seiten)}
</body></html>'''
    ziel = os.path.join(HIER, NAME + '.html')
    with open(ziel, 'w', encoding='utf-8') as f:
        f.write(doc)
    print('geschrieben:', ziel)


if __name__ == '__main__':
    bauen()
