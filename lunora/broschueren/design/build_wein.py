#!/usr/bin/env python3
"""Lunora – Broschüre 09 Weingüter & Manufakturen (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Johanna  Stammkundin: ihr fehlen 200 Punkte fürs Friseur-Angebot vor der Einweihungsfeier → nimmt
                      24 statt 6 Flaschen ab Hof und bestellt danach als Weinabo
  5 Beispiel Amelie   neue Kundin aus Graz vergleicht Weingüter für den Jahrestag → wählt Sie wegen des Picknicks
                      im Weingarten, kauft 12 Flaschen und schließt das Weinabo ab
Rechnung: Ab Hof gibt es keine Händlerspanne – bei ca. 30 % Herstellkosten bleiben rund 70 % des Umsatzes.
Bilder: design/img_wein (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen), ruhige, natürliche Mimik.
Bildplan: design/bildplan_wein.py.
Aufruf aus lunora/broschueren:  python3 design/build_wein.py && node design/render.js Lunora_Broschuere_09_Weingueter_Manufakturen_v1.0"""
from nischen import build

WEINGUT = 'Weingut Muster'      # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
SALONS = [('Salon Vera', '4,8', '68 €'), ('Haarwerk Lend', '4,7', '60 €'), ('Atelier Nova', '4,9', '70 €')]
WEINGUETER = [('Weingut Lindenhang', '4,7', '24 €'), ('Weinhof Kogelblick', '4,8', '22 €'), (WEINGUT, '4,8', '25 €')]

# ----------------------------------------------------------------------------- Comic-Texte
JOHANNA = [
    dict(titel='Die Einweihung', ort='Neue Wohnung', img='j1.jpg', pos='50% 40%',
         text='Johanna und Felix feiern die erste Wohnung – mit zwanzig Gästen.',
         denkt='Vorher muss ich noch zum Friseur.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm'))),
    dict(titel='Sie vergleicht', ort='Zwischen den Kartons', img='j2.jpg', pos='50% 35%',
         text='Drei Salons, alle gut bewertet, alle ähnlich teuer.',
         denkt='Welcher soll es sein?',
         bub=('left:3mm;top:3mm;width:24mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Damenschnitt · in Graz', rows=SALONS, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='j3.jpg', pos='50% 35%',
         text='Auf Lunora hat einer der drei ein Angebot. Ihr fehlen noch 200 Punkte.',
         denkt='Das gönne ich mir.',
         bub=('left:3mm;top:2.3mm;width:30mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='lunoracare · Friseur', rows=SALONS, lu=True, on='Atelier Nova',
                  angebot='Schnitt + Glossing + Kopfmassage',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 200 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:43mm')),
    dict(titel='Sie kauft bei Ihnen', ort='Ab Hof', img='j4.jpg', pos='50% 35%',
         text='Statt sechs Flaschen nimmt sie 24 für die Feier. Das bringt 240 Punkte.',
         denkt='Wein für alle – und ich steige auf.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1=WEINGUT, c2='Ab 12 Flaschen', pills=[('Bringt 120 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Die Feier', ort='In der Wohnung', img='j5.jpg', pos='50% 40%',
         text='Frische Haare, guter Wein – und alle fragen nach dem Weingut.',
         denkt='So soll eine Einweihung sein.',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Schnitt + Glossing', c2='mit deinen Punkten', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie bestellt wieder', ort='Zu Hause', img='j6.jpg', pos='50% 40%',
         text='Johanna bestellt jetzt viermal im Jahr – als Weinabo, zum vollen Preis.',
         denkt='Nie wieder ein leeres Weinregal.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Weinabo gestartet', c2='4 × im Jahr · je 6 Flaschen', pills=[], check=True,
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
         text='Danach nimmt sie 12 Flaschen mit und schließt das Weinabo ab.',
         denkt='Jedes Paket bringt diesen Abend zurück.',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Weinabo gestartet', c2='4 × im Jahr · voller Preis', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('a3.jpg', '48% 30%', 'Kundinnen',
     'Fühlen sich verwöhnt, steigen auf. Gratis oder Premium.'),
    ('j4.jpg', '88% 30%', 'Weingüter und Manufakturen',
     'Größere Einkäufe, ruhige Wochentage füllen sich.'),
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
    name='Lunora_Broschuere_09_Weingueter_Manufakturen_v1.0',
    titel='Lunora – Einladung für Weingüter und Manufakturen',
    bilder='img_wein', betrieb=WEINGUT, stadt='Südsteiermark', worte=WORTE,
    einladung='Sie sind ein ausgewähltes Weingut.', ausgewaehlt='Ausgewählte Weingüter',
    wallet=dict(tip=f'{WEINGUT}: ab 12 Flaschen', pill='Bringt 120 Punkte',
                rows=[('Day-Spa', 'Tagesticket', '+35'), ('Friseur', 'Schnitt und Föhnen', '+20')]),
    passt=f'{WEINGUT} · Mo–Fr: Picknick statt Verkostung',
    s4=dict(name='Johanna', titel='Ihre Stammkundin Johanna kauft mehr.',
            intro='Zweimal im Jahr sechs Flaschen ab Hof.',
            figs=[('johanna', 'Johanna, 27', 'Ihre Stammkundin'), ('lena', 'Lena', 'Ihr Hofladen')],
            panels=JOHANNA,
            stats=('Das bringt Ihnen Johanna', [
                ('+363 €', 'bleiben im Jahr – nach Kosten'),
                ('20 Gäste', 'kennen jetzt Ihren Wein'),
                ('0 € Provision', 'Johanna ist Ihre Stammkundin'),
            ], 'Beispielrechnung: 24 Flaschen + 3 Abo-Pakete statt 2 × 6 Flaschen − Kosten ca. 177 €',
                'Und neue Kundinnen vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Amelie', titel='Amelie wählt Ihr Weingut – und bleibt.',
            intro='Aus Graz. Sie sucht einen Ausflug zum Jahrestag.',
            figs=[('amelie', 'Amelie, 25', 'Neue Kundin'), ('lena', 'Lena', 'Ihr Hofladen')],
            panels=AMELIE, h='57mm',
            stats=('Das bringt Ihnen Amelie', [
                ('+339 €', 'bleiben im 1. Jahr – nach Kosten und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr'),
                ('0 € Picknick', 'Lunora schreibt Ihnen die Punkte gut'),
            ], 'Beispielrechnung: Verkostung 50 € + 12 Flaschen 216 € + 3 Abo-Pakete 324 €'),
            band=('+702&nbsp;€', 'bleiben Ihnen – Johanna und Amelie im ersten Jahr.')),
    fuer_alle=FUER_ALLE,
    rabatt=('Flasche 15 € statt 18 €', 'Ab 12 Flaschen. Im Kopf: 15 €.'),
    bonus=('Flasche 18 € + gereifter Jahrgang gratis', 'Ab 12 Flaschen. Im Kopf: 18 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
