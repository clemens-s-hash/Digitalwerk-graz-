#!/usr/bin/env python3
"""Lunora – Broschüre 08 Day-Spa & Thermen (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Carla  Stammkundin: ihr fehlen 200 Punkte fürs Silvester-Angebot beim Friseur → kauft zwei Spa-Gutscheine
                    für Schwester und beste Freundin, die beiden kommen seitdem auch allein
  5 Beispiel Elena  neue Kundin (Pflegerin, frei unter der Woche) vergleicht Day-Spas → wählt Sie wegen der langen
                    Massage am Vormittag und kommt jeden Monat dienstags wieder
Bilder: design/img_dayspa (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen), ruhige, natürliche Mimik.
Bildplan: design/bildplan_dayspa.py.
Aufruf aus lunora/broschueren:  python3 design/build_dayspa.py && node design/render.js Lunora_Broschuere_08_Day_Spa_Thermen_v1.0"""
from nischen import build

SPA = 'Day-Spa Muster'          # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
SALONS = [('Salon Mila', '4,8', '75 €'), ('Haaratelier Nord', '4,7', '65 €'), ('Studio Sola', '4,9', '80 €')]
SPAS = [('Spa Mariengarten', '4,7', '65 €'), ('Aqua Lounge', '4,8', '75 €'), (SPA, '4,8', '69 €')]

# ----------------------------------------------------------------------------- Comic-Texte
CARLA = [
    dict(titel='Weihnachten und Silvester', ort='Zu Hause', img='c1.jpg', pos='50% 40%',
         text='Carla braucht noch zwei Geschenke – und für Silvester eine Frisur.',
         denkt='Und das alles bis Silvester.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm'))),
    dict(titel='Sie vergleicht', ort='Am Christkindlmarkt', img='c2.jpg', pos='50% 35%',
         text='Drei Salons, alle gut bewertet, alle ähnlich teuer.',
         denkt='Wo gehe ich da hin?',
         bub=('left:3mm;top:3mm;width:24mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Hochsteckfrisur · in Graz', rows=SALONS, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='c3.jpg', pos='50% 35%',
         text='Auf Lunora hat einer der drei ein Angebot. Ihr fehlen noch 200 Punkte.',
         denkt='Mit meinen Punkten? Gern.',
         bub=('left:3mm;top:2.3mm;width:38mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='lunoracare · Friseur', rows=SALONS, lu=True, on='Studio Sola',
                  angebot='Hochsteckfrisur zum Preis vom Föhnen',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 200 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:43mm')),
    dict(titel='Sie kauft bei Ihnen', ort='Rezeption', img='c4.jpg', pos='50% 35%',
         text='Zwei Spa-Gutscheine für Schwester und Freundin bringen genau 200 Punkte.',
         denkt='Geschenke erledigt – und ich steige auf.',
         bub=('left:3mm;top:3mm;width:24mm', ('right:-3mm;top:3mm', 'right:-4.6mm;top:4.6mm')),
         karte=dict(c1=SPA, c2='Spa-Gutschein ab 150 €', pills=[('Bringt 100 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Heiliger Abend', ort='Wohnzimmer', img='c5.jpg', pos='50% 40%',
         text='Unterm Christbaum: zwei Gutscheine für Ihr Spa.',
         denkt='Die zwei freuen sich richtig.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Hochsteckfrisur gebucht', c2='Silvester · mit deinen Punkten', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Im Jänner', ort='Ruhebereich', img='c6.jpg', pos='50% 40%',
         text='Schwester und Freundin kommen jetzt auch allein – zum vollen Preis.',
         denkt='Unser Spa-Tag ist jetzt Tradition.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Nächster Spa-Tag gebucht', c2='zu dritt · in 6 Wochen', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

ELENA = [
    dict(titel='Sie vergleicht', ort='Nach dem Nachtdienst', img='e1.jpg', pos='50% 35%',
         text='Drei Spas für ihren freien Dienstag, alle ähnlich teuer.',
         denkt='Welches lohnt sich?',
         bub=('left:3mm;top:3mm;width:24mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Day-Spa · Tagesticket', rows=SPAS, style='left:3mm;bottom:3mm;width:42mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='e2.jpg', pos='50% 35%',
         text='Bei Ihnen gibt es Di–Do vormittags 50 statt 25 Minuten Massage.',
         denkt='50 Minuten an meinem freien Tag? Ja, bitte.',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Graz', rows=SPAS, lu=True, on=SPA,
                  angebot='Di–Do: Massage 50 statt 25 Min.', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:3mm;width:42mm')),
    dict(titel='Dienstag, 9:30', ort='Im Becken', img='e3.jpg', pos='50% 40%',
         text='Sie zahlt Ticket und 25 Minuten. Die Verlängerung übernehmen ihre Punkte.',
         denkt='Das ganze Becken für mich allein.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Ticket und Massage', c2='voller Preis · 118 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie bleibt', ort='Rezeption', img='e4.jpg', pos='25% 40%',
         text='Elena kommt jetzt jeden Monat dienstags – 50 Minuten, zum vollen Preis.',
         denkt='Mein Dienstag gehört jetzt mir.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1='Nächster Termin gebucht', c2='Di 9:30 · in 4 Wochen', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('c6.jpg', '60% 30%', 'Kundinnen',
     'Fühlen sich verwöhnt, steigen auf. Gratis oder Premium.'),
    ('e3.jpg', '62% 30%', 'Spas und Thermen',
     'Stammkundinnen bringen neue, Vormittage füllen sich.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Geschenk – wir zeigen, was wirkt.'),
    ('Ihre Rezeption scannt', '30 Sekunden pro Besuch. Fertig.'),
]

INHALT = dict(
    name='Lunora_Broschuere_08_Day_Spa_Thermen_v1.0', titel='Lunora – Einladung für Day-Spas und Thermen',
    bilder='img_dayspa', betrieb=SPA, stadt='Graz',
    einladung='Sie sind ein ausgewähltes Spa.', ausgewaehlt='Ausgewählte Spas',
    wallet=dict(tip=f'{SPA}: Spa-Gutschein', pill='Bringt 100 Punkte',
                rows=[('Pilates-Studio', 'Reformer-Stunde', '+25'), ('Friseur', 'Schnitt und Föhnen', '+20')]),
    passt=f'{SPA} · Di–Do: Massage 50 statt 25 Min.',
    s4=dict(name='Carla', titel='Ihre Stammkundin Carla bringt zwei neue.',
            intro='Jeden Monat einen Samstag bei Ihnen.',
            figs=[('carla', 'Carla, 25', 'Ihre Stammkundin'), ('nora', 'Nora', 'Ihre Rezeption')],
            panels=CARLA,
            stats=('Das bringt Ihnen Carla', [
                ('+346 €', 'bleiben im Dezember – nach Kosten'),
                ('2 neue Kundinnen', 'kommen seitdem auch allein'),
                ('0 € Provision', 'Carla ist Ihre Stammkundin'),
            ], 'Beispielrechnung: 2 Gutscheine à 150 € + Essen und Getränke 80 € − Kosten ca. 34 €',
                'Und neue Kundinnen vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Elena', titel='Elena wählt Ihr Spa – und bleibt.',
            intro='Pflegerin, arbeitet am Wochenende. Frei hat sie unter der Woche.',
            figs=[('elena', 'Elena, 23', 'Neue Kundin'), ('nora', 'Nora', 'Ihre Rezeption')],
            panels=ELENA, h='57mm',
            stats=('Das bringt Ihnen Elena', [
                ('+1.491 €', 'bleiben im 1. Jahr – nach Kosten und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr'),
                ('0 € Upgrade', 'Lunora schreibt Ihnen die Punkte gut'),
            ], 'Beispielrechnung: 12 × Tagesticket 69 € + Massage 79 € − Kosten ca. 72 €'),
            band=('+1.837&nbsp;€', 'bleiben Ihnen – Carla und Elena im ersten Jahr.')),
    fuer_alle=FUER_ALLE,
    rabatt=('Tagesticket 55 € statt 69 €', 'Im Kopf: 55 €.'),
    bonus=('Tagesticket 69 € + Massage-Upgrade gratis', 'Im Kopf: 69 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
