#!/usr/bin/env python3
"""Lunora – Broschüre 06 Spa- & Wellnessresorts (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Katharina  Stammgast, Trauzeugin: ihr fehlen 300 Punkte fürs Salon-Angebot → bleibt bei Ihnen vier statt drei Nächte
  5 Beispiel Pia        neuer Gast vergleicht Wellnesshotels → wählt Sie wegen der Suite im November, kommt im April wieder
Wie bei Hotels heißt es „Gäste“ statt „Kundinnen“ (Wörter aus build_hotel.py).
Bilder: design/img_spa (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen).
v1.1: ruhigere, natürlichere Mimik in k1–k4 und p2 (keine übertriebene Freude, keine Denk-Gesten).
Aufruf aus lunora/broschueren:  python3 design/build_spa.py && node design/render.js Lunora_Broschuere_06_Spa_Wellnessresorts_v1.1"""
from nischen import build
from build_hotel import WORTE as HOTEL_WORTE

RESORT = 'Resort Muster'          # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
SALONS = [('Salon Linde', '4,8', '89 €'), ('Haarwerk', '4,7', '85 €'), ('Studio Belle', '4,9', '95 €')]
RESORTS = [('Talblick Resort', '4,8', '340 €'), ('Almlicht Spa', '4,7', '320 €'), (RESORT, '4,8', '330 €')]

# ----------------------------------------------------------------------------- Comic-Texte
KATHARINA = [
    dict(titel='Die Trauzeugin', ort='Zu Hause', img='k1.jpg', pos='50% 40%',
         text='Im März heiratet Katharinas beste Freundin – Katharina ist Trauzeugin.',
         denkt='Frisur und Make-up müssen perfekt sitzen.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm'))),
    dict(titel='Sie vergleicht', ort='Auf dem Sofa', img='k2.jpg', pos='50% 35%',
         text='Drei Salons, alle gut bewertet, alle ähnlich teuer.',
         denkt='Wem vertraue ich so einen Tag an?',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Hochsteckfrisur · in der Nähe', rows=SALONS, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='k3.jpg', pos='50% 35%',
         text='Auf Lunora hat einer der drei ein Angebot. Ihr fehlen noch 300 Punkte.',
         denkt='Frisur und Make-up in einem? Genau das.',
         bub=('left:3mm;top:2.3mm;width:31mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Friseur', rows=SALONS, lu=True, on='Studio Belle',
                  angebot='Hochsteckfrisur + Make-up',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 300 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:43mm')),
    dict(titel='Sie bucht bei Ihnen', ort='Am Laptop', img='k4.jpg', pos='50% 35%',
         text='Statt drei Nächten bei Ihnen nehmen sie vier – das bringt 400 Punkte.',
         denkt='Eine Nacht mehr – und wir steigen auf. Dann warten noch bessere Angebote.',
         bub=('left:3mm;top:3mm;width:34mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1=RESORT, c2='Winterurlaub · ab 4 Nächten', pills=[('Bringt 400 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Die vierte Nacht', ort='Im Spa', img='k5.jpg', pos='50% 40%',
         text='Die vierte Nacht zahlen sie zum vollen Preis – und sie ist die schönste.',
         denkt='Erst am vierten Tag kommen wir richtig an.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='400 Punkte gesammelt', c2='Vierte Nacht · 380 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Die Hochzeit', ort='Bei der Feier', img='k6.jpg', pos='50% 40%',
         text='Frisur und Make-up sitzen. Der nächste Winter bei Ihnen ist schon gebucht.',
         denkt='Heute sitzt einfach alles.',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         karte=dict(c1='Nächster Urlaub gebucht', c2='4 Nächte · Februar', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

PIA = [
    dict(titel='Sie vergleicht', ort='Im Regen', img='p1.jpg', pos='50% 35%',
         text='Drei Wellnesshotels in Tirol, alle traumhaft, alle ähnlich teuer.',
         denkt='Hauptsache raus aus dem Grau.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Tirol · DZ mit Halbpension', rows=RESORTS, style='left:3mm;bottom:3mm;width:42mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='p2.jpg', pos='50% 35%',
         text='Bei Ihnen gibt es im November die Suite zum Preis vom Doppelzimmer.',
         denkt='Eine Suite für uns zwei? Entschieden.',
         bub=('left:3mm;top:3mm;width:28mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Tirol', rows=RESORTS, lu=True, on=RESORT,
                  angebot='November: Suite zum Preis vom DZ', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:3mm;width:42mm')),
    dict(titel='November', ort='In der Suite', img='p3.jpg', pos='50% 40%',
         text='Die Suite übernehmen ihre Punkte. Dazu buchen beide eine Behandlung.',
         denkt='Draußen Nebel, drinnen Ruhe – perfekt.',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Zwei Behandlungen gebucht', c2='voller Preis · 190 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie kommt wieder', ort='Rezeption', img='p4.jpg', pos='25% 40%',
         text='Für April bucht Pia gleich wieder – zum vollen Preis, mit ihrem Freund.',
         denkt='Die Nebensaison ist ab jetzt unsere Saison.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Nächster Aufenthalt gebucht', c2='April · 3 Nächte', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('p3.jpg', '38% 30%', 'Gäste',
     'Fühlen sich verwöhnt, steigen auf. Gratis oder Premium.'),
    ('k5.jpg', '83% 30%', 'Resorts',
     'Stammgäste bleiben länger, neue Gäste füllen die Nebensaison.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Geschenk – wir zeigen, was wirkt.'),
    ('Ihre Rezeption scannt', '30 Sekunden beim Check-out. Fertig.'),
]

WORTE = dict(HOTEL_WORTE, ohne='Ohne Werbekosten, ohne Folgebuchungen.')

INHALT = dict(
    name='Lunora_Broschuere_06_Spa_Wellnessresorts_v1.1', titel='Lunora – Einladung für Spa- und Wellnessresorts',
    bilder='img_spa', betrieb=RESORT, stadt='Tirol', worte=WORTE,
    einladung='Sie sind ein ausgewähltes Resort.', ausgewaehlt='Ausgewählte Resorts',
    wallet=dict(tip=f'{RESORT}: ab 4 Nächten', pill='Bringt 400 Punkte',
                rows=[('Day-Spa', 'Massage 30 Min.', '+30'), ('Pilates-Studio', 'Reformer-Stunde', '+25')]),
    passt=f'{RESORT} · Suite zum Preis vom DZ',
    s4=dict(name='Katharina', titel='Ihr Stammgast Katharina bleibt länger.',
            intro='Jeden Winter drei Nächte bei Ihnen – mit ihrem Freund Jonas.',
            figs=[('katharina', 'Katharina, 27', 'Ihr Stammgast'), ('jonas', 'Jonas', 'Katharinas Freund')],
            panels=KATHARINA,
            stats=('Das bringt Ihnen Katharina', [
                ('+355 €', 'bleiben für eine Nacht mehr – nach Kosten'),
                ('Nächster Winter', 'schon gebucht – wieder vier Nächte'),
                ('0 € Provision', 'Katharina ist Ihr Stammgast'),
            ], 'Beispielrechnung: vierte Nacht 380 € + Bar und Spa 60 € − Kosten ca. 85 €',
                'Und neue Gäste vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Pia', titel='Pia wählt Ihr Resort – und kommt wieder.',
            intro='Aus Wien. Im November will sie mit ihrer besten Freundin raus aus dem Grau.',
            figs=[('pia', 'Pia, 24', 'Neuer Gast'), ('lena', 'Lena', 'Ihre Rezeption')],
            panels=PIA, h='57mm',
            stats=('Das bringt Ihnen Pia', [
                ('+833 €', 'bleiben – nach Kosten und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr'),
                ('0 € Upgrade', 'Lunora schreibt Ihnen die Punkte gut'),
            ], 'Beispielrechnung: 3 Nächte 990 € + Behandlungen 190 € − Kosten ca. 205 €'),
            band=('+1.188&nbsp;€', 'bleiben Ihnen – Katharina und Pia.')),
    fuer_alle=FUER_ALLE,
    rabatt=('4 Nächte 1.216 € statt 1.520 €', 'Im Kopf: 1.216 €.'),
    bonus=('4 Nächte 1.520 € + Suite-Upgrade gratis', 'Im Kopf: 1.520 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
