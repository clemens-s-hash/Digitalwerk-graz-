#!/usr/bin/env python3
"""Lunora – Broschüre 03 Pilates & Yoga (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Laura  Stammkundin vergleicht Massage-Studios, ihr fehlen 200 Punkte → kauft bei Ihnen den 10er-Block jetzt
  5 Beispiel Ella   neue Kundin vergleicht Reformer-Studios → wählt Sie wegen der Schnupperstunde zum 10er-Block
Bilder: design/img_pilates (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen).
Aufruf aus lunora/broschueren:  python3 design/build_pilates.py && node design/render.js Lunora_Broschuere_03_Pilates_Yoga_v1.1"""
from nischen import build

STUDIO = 'Studio Muster'          # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
# Anbieter: Name, Sterne, Preis. In der Lunora-Ansicht trägt einer das Angebot.
MASSAGE = [('Massage am Park', '4,8', '49 €'), ('Massage ums Eck', '4,7', '45 €'), ('Body & Soul', '4,9', '55 €')]
REFORMER = [('Reformer Lounge', '4,8', '29 €'), (STUDIO, '4,8', '29 €'), ('Core Studio', '4,7', '30 €')]

# ----------------------------------------------------------------------------- Comic-Texte
LAURA = [
    dict(titel='Verspannt', ort='Im Büro', img='l1.jpg', pos='50% 40%',
         text='Lange Bürotage – Lauras Schultern sind hart wie Stein.',
         denkt='Ich brauche dringend eine Massage.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:7mm', 'right:-6mm;top:10.5mm'))),
    dict(titel='Sie vergleicht', ort='Zu Hause', img='l2.jpg', pos='50% 35%',
         text='Drei Massage-Studios in ihrer Nähe – alle ähnlich, alle gut bewertet.',
         denkt='Alle gleich – welches nehme ich?',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='Massage 30 Min. · in der Nähe', rows=MASSAGE, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='l3.jpg', pos='50% 35%',
         text='Auf Lunora hat eines der drei ein Angebot. Ihr fehlen noch 200 Punkte.',
         denkt='60 Minuten mit Hot Stone? Das ist es!',
         bub=('left:3mm;top:2.3mm;width:36mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Massage', rows=MASSAGE, lu=True, on='Massage ums Eck',
                  angebot='60 statt 30 Min. + Hot Stone',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 200 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:41mm')),
    dict(titel='Sie kauft bei Ihnen', ort='Auf Lunora', img='l4.jpg', pos='50% 35%',
         text='Ihr Block ist fast leer. Der nächste 10er bringt genau 250 Punkte.',
         denkt='Den hätte ich sowieso gekauft – und ich steige auf. Dann warten noch bessere Angebote.',
         bub=('left:3mm;top:3mm;width:40mm', ('right:-3.2mm;top:8mm', 'right:-6mm;top:11.5mm')),
         karte=dict(c1=STUDIO, c2='10er-Block · noch 1 Stunde offen', pills=[('Bringt 250 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Hot Stone', ort='Im Massage-Studio', img='l5.jpg', pos='50% 45%',
         text='Laura zahlt 30 Minuten, den Rest übernehmen ihre Punkte.',
         denkt='Meine Schultern sind wie neu.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Punkte eingelöst', c2='60 statt 30 Min. + Hot Stone', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Zurück bei Ihnen', ort='Bei Ihnen', img='l6.jpg', pos='50% 40%',
         text='Ab jetzt nimmt sie den 20er – und kommt dreimal statt zweimal die Woche.',
         denkt='Dreimal die Woche – hätte ich schon längst machen sollen.',
         bub=('left:3mm;top:3mm;width:33mm', ('right:-3.2mm;top:7mm', 'right:-6mm;top:10.5mm')),
         karte=dict(c1='20er-Block gekauft', c2=STUDIO, pills=[('Bringt 600 Punkte', 'creme')], check=True,
                    style='left:3mm;bottom:3mm')),
]

ELLA = [
    dict(titel='Sie vergleicht', ort='Auf dem Sofa', img='e1.jpg', pos='50% 35%',
         text='Drei Studios, alle um 29 € pro Stunde, alle gut bewertet.',
         denkt='Wo fange ich an – und wer zeigt mir, wie das geht?',
         bub=('left:3mm;top:3mm;width:34mm', ('right:-3.2mm;top:7mm', 'right:-6mm;top:10.5mm')),
         vgl=dict(kopf='Reformer-Pilates · in der Nähe', rows=REFORMER, style='left:3mm;bottom:3mm;width:44mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='e2.jpg', pos='50% 35%',
         text='Bei Ihnen gibt es zum 10er-Block eine private Schnupperstunde gratis.',
         denkt='Erst allein mit der Trainerin? Dann trau ich mich.',
         bub=('left:3mm;top:3mm;width:33mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Reformer-Pilates', rows=REFORMER, lu=True, on=STUDIO,
                  angebot='Private Schnupperstunde gratis', pills=[('Beim 10er-Block', 'black')],
                  style='left:3mm;bottom:3mm;width:40mm')),
    dict(titel='Die Schnupperstunde', ort='Bei Ihnen', img='e3.jpg', pos='50% 40%',
         text='Ella kauft den Block zum vollen Preis. In der Schnupperstunde lernt sie jeden Handgriff.',
         denkt='Ich habe mir das viel leichter vorgestellt.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='10er-Block gekauft', c2='+ private Schnupperstunde', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie bleibt', ort='Bei Ihnen', img='e4.jpg', pos='50% 40%',
         text='Ella kommt jetzt jeden Donnerstag – nach dem ersten Block kauft sie gleich den nächsten.',
         denkt='Donnerstag ist ab jetzt mein Reformer-Tag.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:4mm', 'right:-5.4mm;top:6.4mm')),
         karte=dict(c1='Nächste Stunde gebucht', c2='Reformer · Do 18:00', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('e4.jpg', '66% 30%', 'Kundinnen',
     'Fühlen sich verstanden, steigen auf. Gratis oder Premium.'),
    ('e3.jpg', '78% 30%', 'Studios und Salons',
     'Stammkundinnen buchen mehr, neue kommen dazu.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Geschenk – wir zeigen, was wirkt.'),
    ('Ihr Team scannt', '30 Sekunden pro Besuch. Fertig.'),
]

INHALT = dict(
    name='Lunora_Broschuere_03_Pilates_Yoga_v1.1', titel='Lunora – Einladung für Pilates- und Yoga-Studios',
    bilder='img_pilates', betrieb=STUDIO, stadt='Graz',
    einladung='Sie sind ein ausgewähltes Studio.', ausgewaehlt='Ausgewählte Studios',
    wallet=dict(tip=f'{STUDIO}: 10er-Block', pill='Bringt 250 Punkte',
                rows=[(STUDIO, 'Reformer-Stunde', '+25'), ('Massage-Studio', 'Massage 30 Min.', '+30')]),
    passt=f'{STUDIO} · Reformer am Abend',
    s4=dict(name='Laura', titel='Ihre Stammkundin Laura kauft mehr.',
            intro='Seit einem Jahr zweimal pro Woche, immer mit dem 10er-Block.',
            figs=[('laura', 'Laura, 26', 'Ihre Stammkundin'), ('sophie', 'Sophie', 'Ihr Studio')],
            panels=LAURA,
            stats=('Das bringt Ihnen Laura', [
                ('+1.170 €', 'jährlich – 45 Stunden mehr, im Voraus bezahlt'),
                ('0 € Kosten', 'füllt Reformer, die sonst frei wären'),
                ('0 € Provision', 'Laura ist Ihre Stammkundin'),
            ], 'Beispielrechnung: 45 Stunden à 26 € im 20er-Block',
                'Und neue Kundinnen vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Ella', titel='Ella wählt Ihr Studio – und bleibt.',
            intro='Ella will mit Reformer-Pilates anfangen – und hat ein bisschen Respekt davor.',
            figs=[('ella', 'Ella, 23', 'Neue Kundin'), ('sophie', 'Sophie', 'Ihr Studio')],
            panels=ELLA,
            stats=('Das bringt Ihnen Ella', [
                ('+930 €', 'bleiben im 1. Jahr – nach Trainerzeit und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr'),
                ('ca. 20 €', 'Trainerzeit für die Schnupperstunde'),
            ], 'Beispielrechnung: 4 × 10er-Block à 270 €'),
            band=('+2.100&nbsp;€', 'bleiben Ihnen – Laura und Ella im ersten Jahr.')),
    fuer_alle=FUER_ALLE,
    rabatt=('10er-Block 216 € statt 270 €', 'Im Kopf: 216 €.'),
    bonus=('10er-Block 270 € + Haltungs-Check gratis', 'Im Kopf: 270 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
