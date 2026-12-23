#!/usr/bin/env python3
"""Lunora – Broschüre 09 Weingüter & Manufakturen (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Johanna  Stammkundin und Trauzeugin: ihr fehlen 200 Punkte für die Hochsteckfrisur zur Hochzeit →
                      feiert den JGA ihrer besten Freundin bei Ihnen (Verkostung für acht); die Braut bestellt
                      danach den Hochzeitswein bei Ihnen
  5 Beispiel Amelie   neue Kundin aus Graz vergleicht Weingüter für den Jahrestag → wählt Sie wegen des Picknicks
                      im Weingarten, kauft 12 Flaschen und bestellt im Dezember die Weihnachtsgeschenke bei Ihnen
v1.1: kein Weinabo mehr (zu unbekannt) – stattdessen JGA, Hochzeitswein und Weihnachtsgeschenke.
Rechnung: Ab Hof gibt es keine Händlerspanne – bei ca. 30 % Herstellkosten bleiben rund 70 % des Umsatzes.
Bilder: design/img_wein (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen), ruhige, natürliche Mimik.
Bildplan: design/bildplan_wein.py.
Aufruf aus lunora/broschueren:  python3 design/build_wein.py && node design/render.js Lunora_Broschuere_09_Weingueter_Manufakturen_v1.1"""
from nischen import build

WEINGUT = 'Weingut Muster'      # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
SALONS = [('Salon Vera', '4,8', '78 €'), ('Haarwerk Lend', '4,7', '65 €'), ('Atelier Nova', '4,9', '75 €')]
WEINGUETER = [('Weingut Lindenhang', '4,7', '24 €'), ('Weinhof Kogelblick', '4,8', '22 €'), (WEINGUT, '4,8', '25 €')]

# ----------------------------------------------------------------------------- Comic-Texte
JOHANNA = [
    dict(titel='Sophie heiratet', ort='Zu Hause', img='j1.jpg', pos='50% 40%',
         text='Johanna ist Trauzeugin und plant den JGA ihrer besten Freundin.',
         denkt='Und ich brauche noch eine Frisur.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm'))),
    dict(titel='Sie vergleicht', ort='Auf dem Sofa', img='j2.jpg', pos='50% 35%',
         text='Drei Salons, alle gut bewertet, alle ähnlich teuer.',
         denkt='Welcher soll es sein?',
         bub=('left:3mm;top:3mm;width:24mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Hochsteckfrisur · in Graz', rows=SALONS, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='j3.jpg', pos='50% 35%',
         text='Auf Lunora hat einer der drei ein Angebot. Ihr fehlen noch 200 Punkte.',
         denkt='Das gönne ich mir.',
         bub=('left:3mm;top:2.3mm;width:30mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='lunoracare · Friseur', rows=SALONS, lu=True, on='Atelier Nova',
                  angebot='Hochsteckfrisur + Probetermin',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 200 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:43mm')),
    dict(titel='Sie bucht bei Ihnen', ort='Ab Hof', img='j4.jpg', pos='50% 35%',
         text='JGA bei Ihnen: Verkostung für acht. Das bringt 200 Punkte.',
         denkt='JGA geplant – und ich steige auf.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1=WEINGUT, c2='Verkostung ab 8 Personen', pills=[('Bringt 200 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Der JGA', ort='Im Weinkeller', img='j5.jpg', pos='50% 40%',
         text='Acht Frauen, gute Weine – und danach 12 Flaschen zum Mitnehmen.',
         denkt='Sophie liebt es.',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Hochsteckfrisur gebucht', c2='zur Hochzeit · mit deinen Punkten', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Die Hochzeit', ort='Im Juni', img='j6.jpg', pos='50% 40%',
         text='Den Hochzeitswein bestellt Sophie bei Ihnen – 60 Flaschen.',
         denkt='Derselbe Wein wie beim JGA.',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Hochzeitswein bestellt', c2='60 Flaschen · voller Preis', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

AMELIE = [
    dict(titel='Sie vergleicht', ort='In der Mittagspause', img='a1.jpg', pos='50% 35%',
         text='Drei Weingüter für den Jahrestag, alle schön gelegen, alle gut bewertet.',
         denkt='Wo fahren wir hin?',
         bub=('left:3mm;top:3mm;width:24mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Südsteiermark · Verkostung', rows=WEINGUETER, style='left:3mm;bottom:3mm;width:44mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='a2.jpg', pos='50% 35%',
         text='Bei Ihnen gibt es Mo–Fr ein Picknick in den Reben statt der Verkostung.',
         denkt='Picknick in den Reben? Das wird schön.',
         bub=('left:3mm;top:3mm;width:33mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Südsteiermark', rows=WEINGUETER, lu=True, on=WEINGUT,
                  angebot='Mo–Fr: Picknick statt Verkostung', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:3mm;width:44mm')),
    dict(titel='Freitag, 16 Uhr', ort='Im Weingarten', img='a3.jpg', pos='20% 40%',
         text='Sie zahlen die Verkostung, das Picknick übernehmen ihre Punkte.',
         denkt='Hier bleiben wir bis zum Sonnenuntergang.',
         bub=('left:3mm;top:3mm;width:34mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Verkostung für zwei', c2='voller Preis · 50 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie bleibt', ort='Ab Hof', img='a4.jpg', pos='25% 40%',
         text='Sie nimmt 12 Flaschen mit. Im Dezember bestellt sie 6 Geschenkboxen.',
         denkt='Jede Flasche bringt diesen Abend zurück.',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Geschenke bestellt', c2='6 Geschenkboxen · Weihnachten', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('a3.jpg', '48% 30%', 'Kundinnen',
     'Fühlen sich verwöhnt, steigen auf. Gratis oder Premium.'),
    ('j4.jpg', '88% 30%', 'Weingüter und Manufakturen',
     'Feiern und Gruppen, ruhige Wochentage füllen sich.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Geschenk – wir zeigen, was wirkt.'),
    ('Ihr Hofladen scannt', '30 Sekunden pro Einkauf. Fertig.'),
]

WORTE = dict(   # Weingut-Wörter statt der Standard-Wörter in nischen.py
    ohne='Ohne Werbekosten, ohne Händlerspanne.',
    geschenkt='Geschenkt, auch ohne Teilnahme: Ihre Wochentags-Rechnung – was ruhige Tage kosten.',
)

INHALT = dict(
    name='Lunora_Broschuere_09_Weingueter_Manufakturen_v1.1',
    titel='Lunora – Einladung für Weingüter und Manufakturen',
    bilder='img_wein', betrieb=WEINGUT, stadt='Südsteiermark', worte=WORTE,
    einladung='Sie sind ein ausgewähltes Weingut.', ausgewaehlt='Ausgewählte Weingüter',
    wallet=dict(tip=f'{WEINGUT}: Verkostung ab 8', pill='Bringt 200 Punkte',
                rows=[('Day-Spa', 'Tagesticket', '+35'), ('Friseur', 'Schnitt und Föhnen', '+20')]),
    passt=f'{WEINGUT} · Mo–Fr: Picknick statt Verkostung',
    s4=dict(name='Johanna', titel='Stammkundin Johanna bringt sieben neue.',
            intro='Zweimal im Jahr sechs Flaschen ab Hof.',
            figs=[('johanna', 'Johanna, 27', 'Ihre Stammkundin'), ('lena', 'Lena', 'Ihr Hofladen')],
            panels=JOHANNA,
            stats=('Das bringt Ihnen Johanna', [
                ('+308 €', 'bleiben vom JGA – nach Kosten'),
                ('60 Flaschen', 'Hochzeitswein – obendrauf'),
                ('0 € Provision', 'Johanna ist Ihre Stammkundin'),
            ], 'Beispielrechnung: Verkostung 8 × 39 € + 12 Flaschen 216 € − Kosten ca. 220 €',
                'Und neue Kundinnen vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Amelie', titel='Amelie wählt Ihr Weingut – und bleibt.',
            intro='Aus Graz. Sie sucht einen Ausflug zum Jahrestag.',
            figs=[('amelie', 'Amelie, 25', 'Neue Kundin'), ('lena', 'Lena', 'Ihr Hofladen')],
            panels=AMELIE, h='57mm',
            stats=('Das bringt Ihnen Amelie', [
                ('+307 €', 'bleiben im 1. Jahr – nach Kosten und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr'),
                ('0 € Picknick', 'Lunora schreibt Ihnen die Punkte gut'),
            ], 'Beispielrechnung: Verkostung 50 € + 12 Flaschen 216 € + 6 Geschenkboxen 270 €'),
            band=('+615&nbsp;€', 'bleiben Ihnen – Johanna und Amelie im ersten Jahr.')),
    fuer_alle=FUER_ALLE,
    rabatt=('Verkostung 31 € statt 39 €', 'Pro Person, ab 8. Im Kopf: 31 €.'),
    bonus=('Verkostung 39 € + Frizzante gratis', 'Pro Person, ab 8. Im Kopf: 39 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
