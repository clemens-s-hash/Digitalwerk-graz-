"""Nubo-Broschüre 01 Friseur – v7.0 im Querformat (A4 quer, 8 Seiten, Rückstichheftung).

Gegenüber v6.9 (Gründer, 13.12.2026: „noch mehr Farbfilter über den Hintergrundbildern Seite 2, 4, 6“):
- Seite 2, 4 und 6: noch dichterer Filter in der Seitenfarbe (filterbilder_v70.py, a0 0,82 / 0,82 / 0,86
  statt 0,70 / 0,70 / 0,74). Verlauf und Ausschnitt unverändert.
- Alles andere unverändert aus v6.9 (Texte wie v6.7).

Beschreibung v6.9:

Gegenüber v6.7 (Gründer, 13.12.2026: „wir verwenden wieder die ursprüngliche Variante, bevor du den Marketing
Skill verwendet hast. Ich hätte gerne noch mehr Farbfilter über den Hintergrundbildern auf Seite 2, 4 und 6“):
- Texte wie v6.7 (die Formulierungen aus v6.8 sind verworfen).
- Seite 2, 4 und 6: dichterer Filter in der Seitenfarbe (filterbilder_v69.py, a0 0,70 / 0,70 / 0,74 statt
  0,52 / 0,52 / 0,58). Verlauf und Ausschnitt wie v6.4.
- Alles andere unverändert aus v6.7.

Beschreibung v6.7:

Gegenüber v6.6 (Gründer, 12.12.2026: „Nur die Linien auf der letzten Seite umändern, geschmeidiger um den
Text, nicht so den Text einrahmen. Du kannst auch die Linien reduzieren, nur minimal machen.“):
- Seite 7: statt vieler Linien, die jeden Textblock umrahmten, ein einziges schlankes Bündel aus
  P7_ANZAHL Linien (muster_umfliessen.linien_buendel). Es kommt oben zwischen den Spalten herein, schwingt
  in weitem Bogen unter den Listen durch die freie Fläche unten rechts und läuft rechts aus der Seite.
  Keine Linie endet im Satzspiegel, Abstand zur Schrift mindestens 5 mm. Verlauf wie auf der Karte.
- Alles andere unverändert aus v6.6.

Beschreibung v6.6:

Gegenüber v6.5 (Gründer, 12.12.2026: „Schneide die Linien auf der vorletzten Seite nicht ab, sondern gestalte
sie so, dass sie an der Schrift vorbeilaufen, nicht unterbrochen werden.“):
- Seite 7: Die Linien werden am Text nicht mehr ausgeblendet. Sie fließen um die Textblöcke herum wie Wasser
  um Steine, durchgehend und ohne sich zu kreuzen (Höhenfeld aus den Titel-Linien, Textblöcke als Plateaus,
  Potentialströmung). Abstand zur Schrift mindestens 4,5 mm.
- Alles andere unverändert aus v6.5.

Beschreibung v6.5:

Gegenüber v6.4 (Gründer, 12.12.2026: „Designe die Seite 7 neu … ähnliches Design wie der Hintergrund der
Karte auf Seite 3 … die Pflaumenfarbe mit den Linien“ und „Achte darauf, dass die Linien den Text der Seite
nicht stören“):
- Seite 7 in dunklem Pflaume wie die Mitgliedskarte: waagrechter Verlauf #3D2329 → #4C2C33 (links genau
  die Farbe von Seite 6, damit die Doppelseite 6/7 am Falz nahtlos ineinander läuft), darauf ein
  vergrößerter Ausschnitt der Titel-Linien Ton in Ton (#7C5F63), rechts sichtbar, nach links verblassend
  (muster_linien.topo_seite).
- Die Linien weichen dem Text aus: In jedem Textblock (P7_FREI) und 3 mm darum haben sie genau die Farbe
  des Grunds, bis 9 mm darum werden sie weich wieder sichtbar. Die Blöcke sind im gerenderten Layout
  gemessen; ändert sich Text auf Seite 7, P7_FREI neu messen.
- Schrift auf Seite 7 hell (wie Seite 6), Angebotskarten als feine helle Rahmen ohne Fläche. Die ruhige
  Fläche „Gründungspartner“ entfällt. Texte, Lage und Größen unverändert. Seite 7 ohne Lack.
- Alles andere unverändert aus v6.4.

Beschreibung v6.4:

Gegenüber v6.3 (Gründer, 12.12.2026):
- Rückseite: Das sichtbare Pflaume der Linien reicht weiter nach links (rein bis 28 statt 18 mm vom
  Rücken, Enden zwischen 50 und 70 statt 40 und 62 mm). Die Textspalte endet 71 mm vor der Kante,
  dort sind alle Linien schon in der Grundfarbe und stören die Schrift nicht.
- Seite 2, 4, 6: stärkerer Filter in der Seitenfarbe über dem ganzen Foto, längerer und
  geschmeidigerer Verlauf; Seite 2 ohne Pflanze und Fenster (näher herangezoomt). Gerechnet in
  filterbilder_v64.py.
- Alles andere unverändert aus v6.3.

Beschreibung v6.3:

Gegenüber v5.8 (Gründer, 12.12.2026: „Titelblatt sieht gut aus, mache die komplette Broschüre in diesem
Design“ und „Hintergrund auf allen Seiten minimalst mehr in Richtung Taupe, damit es nicht wie Weiß aussieht“):
- Farben nach Website-Vorschlag 03 Pflaume: Akzent #4C2C33 statt Gold (Dachzeilen, kursive Hervorhebungen,
  Ziffern, Regeln, Rahmen), Schrift #0A0A0A, Grau #4A4846 und #6F6D6B. Auf dunklem Grund ein helles
  Taupe-Beige #DACFC4 statt Hellgold.
- Alle hellen Seiten minimal Richtung Taupe, keine wirkt mehr wie Weiß; weiter je Seite ein eigener,
  dezenter Ton (Titel/Rückseite #EEE8E2, S. 2 #EAE1D8, S. 3 #EAE4DE statt Rosé, S. 4 #EBE2D9,
  S. 5 #F3EEE8, S. 7 #EDE4D8 mit Fläche #E6DACB). Seite 6 dunkles Pflaume #3D2329 statt Mokka.
- Titel = Titel v6.2 (freigegeben), nur der Grund #EEE8E2; die Linien verlaufen in genau diesen Grund.
- Rückseite: dieselben Linien gespiegelt, das Pflaume liegt am Rücken. Aufgeklappt laufen die Linien über
  den Falz in die Vorderseite weiter. Sichtbares Pflaume nur im rechten Streifen (wie das Muster in v5.8),
  danach in der Grundfarbe, nur glänzend; die Texte bleiben ruhig.
- Mitgliedskarte und Aufsteller: dunkles Pflaume mit einem Ausschnitt der Linien, Ton in Ton, statt der
  Kacheln.
- Lackform (partieller UV-Lack) als eigenes PDF mit 8 Seiten: Linien von Titel und Rückseite.
- Name wieder Nubo (Gründer, 12.12.2026): NUBO auf Titel, Karte und Aufsteller, „Nubo“ im Text statt
  „lunoracare“. Domain nubobalance.com im Text, der QR-Code führt zu https://nubobalance.com
  (img/qr_nubobalance.svg, segno, Fehlerkorrektur H) mit dem Schriftzug NUBO in der Mitte.
- Rückseite ohne Kontaktformular; dort stehen nur noch Website, E-Mail und Instagram.
- Texte mit mehr Marketingpsychologie (Gründer, 12.12.): bewusst ausgewählt (Sympathie, Exklusivität),
  Nähe zur nächsten Stufe (Zielgradient), konkrete Beispiele statt Abstraktion (Glossing, Pflegekur in
  der Einwirkzeit, Vorrang bei beliebten Terminen), Aufwand und Risiko klein (ein Tipp am Handy,
  „Bezahlung nur bei Erfolg“, Profil wird gemeinsam eingerichtet), Status am Empfang („Ausgewählter
  Partner“), Geschenk (Aufsteller), ehrliche Knappheit (Gründungsstatus nur bis zum Start), Autonomie
  (Extra empfohlen, Nachlass erlaubt). Kein Besuchsversprechen mehr, kein „kein Nachlass“.
- Texte sonst, Bilder, Lage und Größen unverändert aus v5.8.

Aufruf aus lunora/broschueren:
  python3 design/filterbilder_v63.py                → Hintergrundbilder rechnen (img_raum/filter_v63/)
  python3 design/build_friseur_quer_v63.py          → Bildschirm-, Druck- und Lackform-HTML
  node design/render_quer.js <Name>

Gegenüber v5.7 (v5.8):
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
"""
import html
import math
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from muster_linien import PFLAUME, topo_fenster, topo_seite_linien, topo_svg  # noqa: E402
from muster_umfliessen import linien_buendel  # noqa: E402

BASIS = 'Nubo_Broschuere_01_Friseur_v7.0'
B = 0                 # Beschnitt in mm; bauen() setzt 0 (Bildschirm) oder 3 (Druck, Lackform)
ART = 'web'           # Hintergrundbilder aus filterbilder_v70.py: 'web' oder 'druck'
SALON = 'Salon Muster'

# Seitenfarben v6.3: Beige minimal Richtung Taupe (nie wie Weiß), je Seite ein eigener dezenter Ton.
# Der Bildfilter in filterbilder_v63.py verwendet für Seite 2, 4 und 6 genau diese Werte.
GRUND = '#EEE8E2'                # Titel und Rückseite (v6.2: #F1EDE6)
FARBE = {
    'sand': '#EAE1D8',           # Seite 2
    'stein': '#EAE4DE',          # Seite 3 (statt Rosé: kühleres Taupe, kein Rosa neben Pflaume)
    'leinen': '#EBE2D9',         # Seite 4
    'hell': '#F3EEE8',           # Seite 5 (hellste Seite, aber kein Weiß)
    'pflaumedunkel': '#3D2329',  # Seite 6 (dunkles Pflaume statt Mokka)
    'champagner': '#EDE4D8',     # Seite 7
}
AKZENT_HELL = '#DACFC4'          # Akzent auf dunklem Grund (statt Hellgold)
SCHRIFT_HELL = '#EEE8E2'         # Schrift auf dunklem Grund
# Mitgliedskarte und Aufsteller: Grund von links (Schrift) nach rechts (Linien), Linien Ton in Ton
KARTE_LINKS, KARTE_RECHTS, KARTE_LINIE = '#331C21', '#4C2C33', '#7C5F63'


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
    return f'<div class="hgbild"><img src="img_raum/filter_v70/{seite}_{ART}.jpg" alt=""></div>'


# ----------------------------------------------------------------------------- Seite 1 · Titel
def seite1():
    """Titel wie Titel v6.2 (freigegeben), Grund #EEE8E2, Name NUBO."""
    m = topo_svg(beschnitt=3, art='farbe', hg=GRUND, nur_endformat=(B == 0), stil='v62', praefix='t')
    return f'''<section class="page grund titel">{m}<div class="trim">
  <div class="titelblock">
    <h1>NUBO</h1>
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
    <p class="lead">Nubo ist das Programm für Body Care. Dein Studio haben wir bewusst ausgewählt, weil unsere Mitglieder genau so einen Ort suchen.</p>
    <div class="unten motto"><div class="regel kurz"></div>
      <p class="zitat">Zeit für deinen Körper ist der neue Luxus.</p>
      <p class="klein">nubobalance.com</p></div>
  </div>
  {folio(2, 'r')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 3 · Das Programm (Kartenseite)
STUFEN = [('Sand', 'sand'), ('Travertin', 'trav'), ('Marmor', 'marm'), ('Onyx', 'onyx')]


def schatten(w, h, r, dy, sigma, alpha, bg, farbe=(38, 22, 27), schritt=0.25):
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
    h = FARBE[name]
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def karte():
    # Ausschnitt der Titel-Linien, rechts Ton in Ton sichtbar, nach links in den Grund verblassend
    m = topo_fenster((100, 58, 110, 110 * 58 / 92), 92, 58, KARTE_LINKS, KARTE_RECHTS, KARTE_LINIE,
                     voll_ab=68, ende_min=34, ende_max=54, strich=0.2, praefix='k')
    sch = schatten(92, 58, 3.2, dy=2.5, sigma=3.0, alpha=0.22, bg=rgb('stein'))
    return f'''<div class="schattenbox" style="width:92mm;height:58mm">{sch}<div class="karte">
  <div class="km">{m}</div>
  <div class="k-kopf"><span>NUBO</span><span class="k-stufe">Travertin</span></div>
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
    return f'''<section class="page stein s3"><div class="trim">
  <div class="inhalt fill" style="left:20mm;width:112mm">
    {kick('Das Programm')}
    <h2>Zeit für deinen Körper <em>ist der neue Luxus.</em></h2>
    <p class="tx absatz">Nubo verbindet Pflege, Erholung, Bewegung und Longevity in einem Programm.
      Mitglieder sammeln bei jedem Besuch Punkte, steigen in Stufen auf und entdecken dabei ausgewählte Studios.</p>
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
    ('Stammgäste bleiben', 'Deine Gäste sammeln bei jedem Besuch Punkte und sehen, wie nah die nächste Stufe ist. Das bringt sie wieder zu dir.'),
    ('Neue Gäste finden dich', 'Mitglieder aus Kosmetik, Pilates oder Spa entdecken dein Studio in der App, als ausgewählten Partner.'),
    ('Extras, die Lust machen', 'Ein Angebot für Punkte macht Lust auf mehr. Aus dem Schnitt wird gern Schnitt und Glossing.'),
    ('Wenig Aufwand', 'Kein Umbau, keine neue Kasse. Du arbeitest wie bisher, Nubo läuft am Handy mit.'),
]
NOTIZEN_4 = [('Du bestimmst', 'Leistungen, Preise und Termine legst du fest wie bisher.'),
             ('In guter Gesellschaft', 'Aufgenommen werden nur Studios, die zum Programm passen.')]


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
ALLTAG = [('Einladen', 'Du lädst deine Gäste ein, der Aufsteller am Empfang hilft dir dabei. Die Anmeldung dauert nur einen Moment.'),
          ('Bestätigen', 'Nach dem Besuch bestätigst du ihn mit einem Tipp am Handy. Dein Gast bekommt seine Punkte sofort.'),
          ('Fertig', 'Alles Weitere läuft von selbst. In deinem Dashboard siehst du, wer wiederkommt und wer neu ist.')]
NOTIZEN_5 = [('Kein neues Gerät', 'Ein Handy oder Tablet reicht.'),
             ('Wir sind für dich da', 'Bei der Einrichtung und danach, wenn du Fragen hast.')]


QR_GRUND = '#F3EEE8'      # Farbe des hellen QR-Feldes auf dem Aufsteller


def qr():
    """QR-Code (Fehlerkorrektur H, 29 × 29 Module) mit dem Schriftzug NUBO in der Mitte.
    Das Feld deckt 13 × 5 Module (knapp 8 % der Fläche); Stufe H stellt bis zu 30 % wieder her."""
    svg = open(os.path.join(HIER, 'img', 'qr_nubobalance.svg'), encoding='utf-8').read()
    n = int(re.search(r'viewBox="0 0 (\d+) ', svg).group(1))
    bw, bh = 13, 5
    x0, y0 = (n - bw) // 2, (n - bh) // 2
    feld = (f'<rect x="{x0}" y="{y0}" width="{bw}" height="{bh}" fill="{QR_GRUND}"/>'
            f'<text x="{n / 2 + 0.33:.2f}" y="{n / 2 + 0.8:.2f}" text-anchor="middle" font-family="Cormorant Garamond" '
            f'font-weight="500" font-size="2.55" letter-spacing="0.66" fill="{PFLAUME}">NUBO</text>')
    return svg.replace('</svg>', feld + '</svg>')


def aufsteller():
    m = topo_fenster((148, 48, 72, 72 * 104 / 74), 74, 104, KARTE_LINKS, KARTE_RECHTS, KARTE_LINIE,
                     voll_ab=56, ende_min=26, ende_max=44, strich=0.22, praefix='a')
    sch = schatten(74, 104, 2.6, dy=3.0, sigma=4.0, alpha=0.28, bg=rgb('hell'))
    return f'''<div class="schattenbox" style="width:74mm;height:104mm">{sch}<div class="aufsteller">
  <div class="km">{m}</div>
  <div class="a-kopf">NUBO</div>
  <p class="a-satz">Hier sammelst du Punkte bei jedem Besuch.</p>
  <div class="a-qr">{qr()}</div>
  <div class="a-fuss">Ausgewählter Partner<br>von Nubo</div>
</div></div>'''


def seite5():
    schritte = ''.join(f'<div class="schritt"><div class="nr">{i}</div><div><h3>{t(a)}</h3><div class="tx">{t(b)}</div></div></div>'
                       for i, (a, b) in enumerate(ALLTAG, 1))
    return f'''<section class="page hell s5"><div class="trim">
  <div class="inhalt fill" style="left:20mm;width:142mm">
    {kick('Im Alltag')}
    <h2>Einladen, bestätigen, <em>fertig.</em></h2>
    <p class="lead">Im Studio ändert sich wenig. Deine Gäste bezahlen wie bisher bei dir.</p>
    <div class="schritte mitte">{schritte}</div>
    <div class="unten">{notizen(NOTIZEN_5)}</div>
  </div>
  <div class="aufbau">{aufsteller()}<p class="klein">Den Aufsteller bekommst du von uns.</p></div>
  {folio(5, 'l')}
</div></section>'''


# ----------------------------------------------------------------------------- Seite 6 · Abrechnung
ABRECHNUNG = [
    ('Nach Buchungen', 'Du zahlst einen Anteil an dem, was Mitglieder bei dir buchen.'),
    ('Fair verteilt', 'Für Gäste, die du schon hast, ist der Anteil kleiner als für Gäste, die neu über Nubo zu dir finden.'),
    ('Automatisch', 'Die Abrechnung läuft von selbst. Du bekommst eine übersichtliche Rechnung.'),
    ('Ohne lange Bindung', 'Du kannst pausieren oder aufhören. Die Punkte deiner Gäste bleiben.'),
]


def seite6():
    zeilen = ''.join(f'<tr><th>{t(a)}</th><td>{t(b)}</td></tr>' for a, b in ABRECHNUNG)
    return f'''<section class="page espresso pflaumedunkel s6">
{hintergrund('s6')}
<div class="trim">
  <div class="inhalt fill" style="left:158mm;width:119mm">
    {kick('Abrechnung')}
    <h2>Bezahlung nur<br><em>bei Erfolg.</em></h2>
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
             'Mitglieder lösen dafür ihre Punkte ein. Zum Beispiel eine Pflegekur während der Einwirkzeit.'),
            ('Ab Travertin', 'Ein Angebot ab einer Stufe',
             'Es steht Mitgliedern ab einer bestimmten Stufe offen. Zum Beispiel Vorrang bei den beliebtesten Terminen.')]
NOTIZEN_7 = [('Dein Inhalt', 'Was du anbietest, ob Extra oder Nachlass, legst du selbst fest.'),
             ('Dein Tempo', 'Zum Start reichen zwei. Weitere kommen dazu, wenn du möchtest.'),
             ('Auch gemeinsam', 'Auf Wunsch zusammen mit Studios aus anderen Bereichen.')]
BEKOMMST = ['das Kennzeichen Gründungspartner', 'einen Platz in unserer Startkampagne',
            'Sichtbarkeit im Magazin und auf unseren Kanälen', 'mehr Punkte für deine Gäste in der Gründungsphase']
ZUSAGST = ['deine Zusage als Gründungspartner', 'zwei Angebote zum Start', 'die Einladung an deine Gäste']


def liste(punkte):
    return '<ul class="liste">' + ''.join(f'<li>{t(p)}</li>' for p in punkte) + '</ul>'


# Seite 7 (v6.5): dunkles Pflaume wie die Mitgliedskarte, Linien Ton in Ton.
P7_LINKS = FARBE['pflaumedunkel']   # = Seite 6, nahtlos am Falz
P7_VERLAUF = dict(voll_ab=190.0, ende_min=80.0, ende_max=140.0)
P7_SPALTEN = ((20.0, 111.0), (160.0, 117.0))   # (links, Breite) der beiden Textspalten in mm
# Textblöcke (x0, y0, x1, y1 in mm im Endformat), gemessen im gerenderten Layout
P7_FREI = [   # Textblöcke, gemessen mit Playwright (Kinder von .inhalt); Grundlage für die Prüfung
    (20.0, 19.0, 131.0, 21.5), (20.0, 27.0, 131.0, 37.8), (20.0, 42.8, 131.0, 59.2),     # Angebote: Kopf
    (20.0, 81.2, 73.0, 137.1), (78.0, 81.2, 131.0, 137.1),                               # Angebotskarten
    (20.0, 159.1, 53.0, 188.0), (59.0, 159.1, 92.0, 188.0), (98.0, 159.1, 131.0, 188.0),  # Notizen
    (160.0, 19.0, 277.0, 21.5), (160.0, 27.0, 277.0, 37.8), (160.0, 42.8, 277.0, 53.7),  # Gründungspartner: Kopf
    (160.0, 80.9, 215.0, 137.5), (222.0, 80.9, 277.0, 114.8),                            # Listen
    (160.0, 164.7, 277.0, 188.0),                                                        # Marketing-Pool
    (206.0, 196.6, 277.0, 200.0),                                                        # Seitenzahl
    # schmale Lücken, in denen sonst nur kurze Linienstücke aufblitzen würden
    (215.0, 80.9, 222.0, 114.8), (206.0, 188.0, 277.0, 196.6),
]


# v6.7: ein schlankes Bündel aus wenigen Linien statt vieler Linien um alle Blöcke (die den Text einrahmten).
# Mittellinie durch die freien Flächen: oben zwischen den Spalten herein, in weitem Bogen unter den Listen
# durch die freie Fläche unten rechts und rechts aus der Seite hinaus (mm im Endformat).
P7_MITTE = [(145, -12), (146.5, 30), (144.5, 75), (145, 105), (146, 127), (150, 141), (160, 149), (178, 152),
            (210, 151), (242, 143), (273, 129), (312, 114)]
P7_ANZAHL, P7_ABSTAND_LINIEN = 4, 2.8   # Linien im Bündel, mittlerer Abstand in mm (schwankt ± 25 %)


def muster7():
    linien, _ = linien_buendel(P7_MITTE, anzahl=P7_ANZAHL, abstand=P7_ABSTAND_LINIEN, schwankung=0.25)
    return topo_seite_linien(linien, P7_LINKS, KARTE_RECHTS, KARTE_LINIE, beschnitt=B, praefix='s7', **P7_VERLAUF)


def seite7():
    angebote = ''.join(f'<div class="ang"><div class="ang-nr">{nr}</div><span class="etikett">{t(a)}</span>'
                       f'<h3>{t(b)}</h3><div class="tx">{t(c)}</div></div>'
                       for nr, (a, b, c) in zip(('I', 'II'), ANGEBOTE))
    return f'''<section class="page espresso s7" style="--bg:{P7_LINKS}">{muster7()}<div class="trim">
  <div class="inhalt fill" style="left:{P7_SPALTEN[0][0]}mm;width:{P7_SPALTEN[0][1]}mm">
    {kick('Angebote')}
    <h2>Zwei Angebote <em>zum Start.</em></h2>
    <p class="tx intro">Mitglieder lösen ihre Punkte für Angebote ein. Jedes Studio bringt dafür zwei eigene mit.
      Wir empfehlen ein Extra statt eines Nachlasses: So bleibt der Wert deiner Leistung.</p>
    <div class="angebote mitte">{angebote}</div>
    <div class="unten">{notizen(NOTIZEN_7, 'drei')}</div>
  </div>
  <div class="inhalt fill" style="left:{P7_SPALTEN[1][0]}mm;width:{P7_SPALTEN[1][1]}mm">
    {kick('Gründungspartner')}
    <h2>Von Anfang an <em>dabei.</em></h2>
    <p class="tx intro">Die ersten Studios in jedem Gebiet starten als Gründungspartner. Diesen Status gibt es nur bis zum Start.</p>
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
WEITER = [('Gespräch', 'In einem kurzen Gespräch zeigen wir dir, wie Nubo für dein Studio aussieht.'),
          ('Zusage', 'Du bekommst die Konditionen schriftlich. Passt es für dich, sagst du zu.'),
          ('Einrichtung', 'Wir richten dein Profil gemeinsam mit dir ein, Schritt für Schritt.'),
          ('Start', 'Sobald Nubo in deinem Gebiet startet, finden dich die ersten Mitglieder.')]
MITBRINGEN = ['deine Leistungen', 'zwei Angebote für Mitglieder', 'ein paar Bilder und die Eckdaten deines Studios',
              'etwas Zeit für die Einrichtung']


# Rückseite: die Titel-Linien gespiegelt, das Pflaume liegt am Rücken (rechte Kante). Gemessen von dort:
# bis 28 mm reines Pflaume, jede Linie verblasst bis zu ihrem eigenen Punkt zwischen 50 und 70 mm in den
# Grund (v6.3: 18 / 40–62 mm). Die Texte enden 71 mm vor der Kante (Textspalte bis 226 mm), sie bleiben ruhig.
RUECKSEITE = dict(spiegel=True, rein_bis=28.0, ende_min=50.0, ende_max=70.0)


def seite8():
    m = topo_svg(beschnitt=3, art='farbe', hg=GRUND, nur_endformat=(B == 0), stil='v62', praefix='r', **RUECKSEITE)
    schritte = ''.join(f'<div class="st"><div class="nr">{i}</div><h3>{t(a)}</h3><div class="tx">{t(b)}</div></div>'
                       for i, (a, b) in enumerate(WEITER, 1))
    return f'''<section class="page grund s8">{m}<div class="trim">
  <div class="inhalt fill" style="left:20mm;width:206mm">
    {kick('So geht es weiter')}
    <h2>In vier Schritten <em>dabei.</em></h2>
    <div class="start mitte">{schritte}</div>
    <div class="abschluss unten">
      <div class="mitbringen"><div class="caps">Was du mitbringst</div>{liste(MITBRINGEN)}
        <p class="zitat motto8">Zeit für deinen Körper ist der neue Luxus.</p></div>
      <div class="kontakt8">
        <div class="k-web">nubobalance.com</div>
        <div class="k-daten">{t('[E-MAIL]')}<br>Instagram {t('[@KANAL]')}</div>
      </div>
    </div>
  </div>
</div></section>'''


SEITEN_CSS = '''
/* v6.3 Farben nach Website-Vorschlag 03 Pflaume. Die Namen der Variablen stammen aus quer.css (Gold-Linie);
   die Werte sind hier überschrieben: --gold / --gold-tief = Pflaume, --gold-hell = helles Taupe-Beige auf Dunkel. */
:root{--gold:@PFLAUME@;--gold-tief:@PFLAUME@;--gold-hell:@AKZENT_HELL@;--ink:#0A0A0A;--ink2:#4A4846;--ink3:#6F6D6B;
  --linie:rgba(76,44,51,.30);--espresso:@DUNKEL@}
.tx{font-size:10pt;line-height:1.55}
.klein{font-size:7.8pt}
.caps{font-size:7.2pt;letter-spacing:.22em}
.kick{font-size:7.2pt;letter-spacing:.3em}
.folio{font-size:6.4pt}
.folio b{font-size:9.5pt}
.lead{font-size:13.8pt}
.zitat{font-size:12pt}
.grund{--bg:@GRUND@} .sand{--bg:@SAND@} .stein{--bg:@STEIN@} .leinen{--bg:@LEINEN@}
.hell{--bg:@HELLSEITE@} .champagner{--bg:@CHAMPAGNER@} .pflaumedunkel{--bg:@DUNKEL@}
.topo{position:absolute;left:0;top:0;display:block}

/* Titel */
.titelblock{position:absolute;left:143mm;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:2mm}
.titel h1{font:400 40pt/1 var(--serif);letter-spacing:.36em;margin-right:-.36em;color:#0A0A0A}
.titelregel{width:13mm;height:.3mm;background:var(--gold);margin-top:7.5mm}
.einladung{position:absolute;right:20mm;bottom:19mm;text-align:right}
.einl-regel{width:9mm;height:.3mm;background:var(--gold);margin:0 0 4.2mm auto}
.einladung p{font:italic 400 19pt/1.2 var(--serif);color:var(--ink2);letter-spacing:.005em}

/* dunkle Seite 6 in Pflaume: Schrift helles Beige, Akzent Taupe-Beige */
.espresso{color:@SCHRIFT_HELL@}
.espresso h2{color:@SCHRIFT_HELL@} .espresso .tx{color:rgba(238,232,226,.78)}
.espresso .klein{color:rgba(238,232,226,.5)} .espresso .folio{color:rgba(238,232,226,.45)}
.espresso .regel{background:rgba(218,207,196,.3)}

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
.karte{position:relative;width:92mm;height:58mm;border-radius:3.2mm;background:@KARTE_LINKS@;
  color:@SCHRIFT_HELL@;padding:5mm 5.5mm;overflow:hidden}
.km{position:absolute;inset:0}
.km .kmuster{position:absolute;left:0;top:0;width:100%;height:100%;display:block}
.k-kopf{position:relative;display:flex;justify-content:space-between;font:500 6pt/1 var(--sans);letter-spacing:.38em;color:var(--gold-hell)}
.k-stufe{letter-spacing:.24em;text-transform:uppercase}
.k-punkte{position:relative;margin-top:6mm;display:flex;align-items:baseline;gap:2mm}
.k-punkte b{font:300 27pt/1 var(--serif);color:@SCHRIFT_HELL@}
.k-punkte span{font:400 6.5pt/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:rgba(238,232,226,.7)}
.k-balken{position:relative;margin-top:2.6mm;width:46mm;height:.5mm;background:rgba(238,232,226,.2)}
.k-balken i{position:absolute;left:0;top:0;bottom:0;width:86%;background:var(--gold-hell)}
.k-ziel{position:relative;margin-top:1.6mm;font:400 6pt/1 var(--sans);color:rgba(238,232,226,.7);letter-spacing:.04em}
.k-zeilen{position:absolute;left:5.5mm;right:5.5mm;bottom:4.6mm;font:400 6pt/1 var(--sans);color:rgba(238,232,226,.85)}
.k-zeilen div{display:flex;justify-content:space-between;padding:1.5mm 0;border-top:.2mm solid rgba(218,207,196,.28)}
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
.aufsteller{position:relative;width:74mm;height:104mm;border-radius:2.6mm;background:@KARTE_LINKS@;
  color:@SCHRIFT_HELL@;overflow:hidden;padding:7mm 6.5mm}
.a-kopf{position:relative;font:500 6.2pt/1 var(--sans);letter-spacing:.4em;color:var(--gold-hell)}
.a-satz{position:relative;margin-top:7mm;font:300 17pt/1.2 var(--serif);color:@SCHRIFT_HELL@;max-width:46mm}
.a-qr{position:absolute;left:6.5mm;bottom:15mm;width:31mm;height:31mm;background:@QR_GRUND@;border-radius:1.4mm;padding:3mm}
.a-qr svg{width:100%;height:100%;display:block}
.a-fuss{position:absolute;left:6.5mm;right:6.5mm;bottom:7mm;font:500 5.8pt/1.3 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--gold-hell)}
.aufbau .klein{text-align:center}

/* Seite 6 */
.s6 h2{font-size:34pt}
.abrechnung{width:100%;border-collapse:collapse;margin-top:10mm}
.abrechnung th,.abrechnung td{text-align:left;vertical-align:baseline;padding:5.6mm 0;border-bottom:.25mm solid rgba(218,207,196,.22)}
.abrechnung tr:first-child th,.abrechnung tr:first-child td{border-top:.25mm solid rgba(218,207,196,.45)}
.abrechnung th{width:42mm;font:500 7.6pt/1.4 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--gold-hell);padding-right:4mm}
.abrechnung td{font:400 11pt/1.5 var(--sans);color:rgba(238,232,226,.82)}
.konditionen{border-left:.35mm solid var(--gold-hell);padding:1mm 0 1mm 6mm}
.konditionen h3{font-size:17pt;color:@SCHRIFT_HELL@;margin-bottom:1.6mm}
.konditionen .tx{color:rgba(238,232,226,.7)}

/* Seite 7 */
.s7 h2{font-size:29pt}
.s7 .intro{margin-top:5mm}
/* v6.5: Seite 7 dunkel wie die Karte, Schrift hell wie Seite 6 */
.s7{--gold:@AKZENT_HELL@;--gold-tief:@AKZENT_HELL@;--gold-hell:@AKZENT_HELL@;--ink:@SCHRIFT_HELL@;
  --ink2:rgba(238,232,226,.78);--ink3:rgba(238,232,226,.55);--linie:rgba(218,207,196,.28)}
.s7 .ang{background:transparent!important;border-color:rgba(218,207,196,.5)!important}
.s7 .ang::before{border-color:rgba(218,207,196,.18)!important}
.s7 .ang-nr{color:rgba(218,207,196,.7)!important}
.s7 .etikett{border-color:rgba(218,207,196,.6)}
.s7 .pool{border-top-color:rgba(218,207,196,.55)}
.angebote{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:8mm}
.ang{position:relative;background:#F4EFE9;border:.25mm solid @ANG_RAND@;padding:6.2mm 5.6mm 6mm}
.ang::before{content:'';position:absolute;left:1.3mm;top:1.3mm;right:1.3mm;bottom:1.3mm;border:.2mm solid @ANG_INNEN@}
.ang-nr{position:absolute;right:5.2mm;top:4.4mm;font:italic 300 24pt/1 var(--serif);color:@ANG_RAND@}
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
.kontakt8{text-align:right;padding-bottom:1mm}
.k-web{font:400 16pt/1 var(--serif);color:var(--ink);letter-spacing:.01em}
.k-daten{margin-top:3mm;font:400 9pt/1.65 var(--sans);color:var(--ink2)}

/* Versalziffern überall (Cormorant hat sonst Mediävalziffern) */
body *{font-variant-numeric:lining-nums proportional-nums!important}
'''


# Seite 7: Rahmen der Angebotskarten
ANG_RAND, ANG_INNEN = '#8C7174', '#DDD3CC'


def css():
    ersatz = {'@PFLAUME@': PFLAUME, '@AKZENT_HELL@': AKZENT_HELL, '@SCHRIFT_HELL@': SCHRIFT_HELL,
              '@GRUND@': GRUND, '@SAND@': FARBE['sand'], '@STEIN@': FARBE['stein'], '@LEINEN@': FARBE['leinen'],
              '@HELLSEITE@': FARBE['hell'], '@CHAMPAGNER@': FARBE['champagner'], '@DUNKEL@': FARBE['pflaumedunkel'],
              '@KARTE_LINKS@': KARTE_LINKS, '@QR_GRUND@': QR_GRUND, '@ANG_RAND@': ANG_RAND, '@ANG_INNEN@': ANG_INNEN}
    c = SEITEN_CSS
    for k, v in ersatz.items():
        c = c.replace(k, v)
    assert '@' not in c.replace('@page', '').replace('@font-face', ''), 'Platzhalter übrig'
    return c


def lackform():
    """Partieller UV-Lack: Linien von Titel und Rückseite in 100 % Schwarz auf Weiß, deckungsgleich mit
    dem Druck-PDF (3 mm Beschnitt). Seiten 2–7 ohne Lack."""
    leer = '<section class="page" style="--bg:#FFFFFF"><div class="trim"></div></section>'
    titel = f'<section class="page" style="--bg:#FFFFFF">{topo_svg(beschnitt=3, art="lack", stil="v62")}<div class="trim"></div></section>'
    rueck = topo_svg(beschnitt=3, art='lack', stil='v62', **RUECKSEITE)
    rueck = f'<section class="page" style="--bg:#FFFFFF">{rueck}<div class="trim"></div></section>'
    return [titel] + [leer] * 6 + [rueck]


def bauen():
    global B, ART
    for name, b, art, lack in ((BASIS, 0, 'web', False), (BASIS + '_Druck', 3, 'druck', False),
                               (BASIS + '_Lackform', 3, 'druck', True)):
        B, ART = b, art
        page_css = (f':root{{--b:{B}mm}}\n@page{{size:{297 + 2 * B}mm {210 + 2 * B}mm;margin:0}}\n'
                    f'html,body{{width:{297 + 2 * B}mm}}')
        if lack:
            seiten = lackform()
        else:
            seiten = [seite1(), seite2(), seite3(), seite4(), seite5(), seite6(), seite7(), seite8()]
        doc = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<title>Nubo – Deine persönliche Einladung · Friseur</title>
<link rel="stylesheet" href="quer.css">
<style>{page_css}{css()}</style>
</head><body>
{''.join(seiten)}
</body></html>'''
        ziel = os.path.join(HIER, name + '.html')
        with open(ziel, 'w', encoding='utf-8') as f:
            f.write(doc)
        print('geschrieben:', ziel)


if __name__ == '__main__':
    bauen()
