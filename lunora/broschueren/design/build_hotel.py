#!/usr/bin/env python3
"""Lunora – Broschüre 05 Hotels (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Theresa  Stammgast (beruflich) vergleicht Hotels fürs private Wochenende → bleibt wegen Late Check-out
  5 Beispiel Jana     neuer Gast vergleicht Hotels → wählt Sie wegen der Massage ab 2 Nächten, kommt im Advent wieder
Bei Hotels heißt es „Gäste“ statt „Kundinnen“ (INHALT['worte']).
Bilder: design/img_hotel (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen).
Aufruf aus lunora/broschueren:  python3 design/build_hotel.py && node design/render.js Lunora_Broschuere_05_Hotels_v1.0"""
from nischen import build, VERGLEICH, VERSPRECHEN

HOTEL = 'Hotel Muster'            # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
# Anbieter: Name, Sterne, Preis fürs Doppelzimmer. In der Lunora-Ansicht trägt einer das Angebot.
HOTELS = [('Palais Nord', '4,8', '199 €'), ('Altstadt Loft', '4,7', '185 €'), (HOTEL, '4,8', '190 €')]

# ----------------------------------------------------------------------------- Comic-Texte
THERESA = [
    dict(titel='Ein Wochenende in Wien', ort='Zu Hause', img='t1.jpg', pos='50% 40%',
         text='Konzert in Wien – Theresa sucht ein Hotel für das Wochenende mit Lukas.',
         denkt='Privat probiere ich mal etwas Neues.',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm'))),
    dict(titel='Sie vergleicht', ort='Am Laptop', img='t2.jpg', pos='50% 35%',
         text='Drei Hotels, ähnliche Preise, alle schön.',
         denkt='Ich kann mich nicht entscheiden.',
         bub=('left:3mm;top:3mm;width:28mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Wien · Doppelzimmer', rows=HOTELS, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='t3.jpg', pos='50% 35%',
         text='Bei Ihnen gibt es den Late Check-out bis 16 Uhr – mit ihren Punkten.',
         denkt='Sonntag ausschlafen? Dann doch mein Hotel.',
         bub=('left:3mm;top:2.3mm;width:31mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Wien', rows=HOTELS, lu=True, on=HOTEL,
                  angebot='Late Check-out bis 16 Uhr', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:2.3mm;width:41mm')),
    dict(titel='Sie bucht direkt', ort='Am Laptop', img='t4.jpg', pos='50% 35%',
         text='Zwei Nächte zum vollen Preis, direkt bei Ihnen – ohne Portal.',
         denkt='Die Nächte bringen Punkte – damit steige ich auf. Dann warten noch bessere Angebote.',
         bub=('left:3mm;top:3mm;width:35mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1=HOTEL, c2='Direkt gebucht · 2 Nächte', pills=[('Bringt 300 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sonntag, 14 Uhr', ort='Im Zimmer', img='t5.jpg', pos='50% 40%',
         text='Andere Gäste reisen ab – die beiden frühstücken in Ruhe, danach Spa.',
         denkt='So fühlt sich Wochenende an.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Late Check-out mit Punkten', c2='Spa und Mittagessen · +80 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie kommt wieder', ort='Rezeption', img='t6.jpg', pos='50% 40%',
         text='Ab jetzt bucht Theresa auch privat nur noch bei Ihnen.',
         denkt='Warum woanders hin?',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Nächster Aufenthalt gebucht', c2='Privat · im März', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

JANA = [
    dict(titel='Sie vergleicht', ort='Auf dem Sofa', img='j1.jpg', pos='50% 35%',
         text='Drei Hotels, alle um 190 €, alle gut bewertet.',
         denkt='Welches nehmen wir?',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Wien · Doppelzimmer', rows=HOTELS, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='j2.jpg', pos='0% 35%',
         text='Bei Ihnen gibt es ab zwei Nächten eine Massage – mit ihren Punkten.',
         denkt='Eine Massage zum Geburtstag? Entschieden.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Wien', rows=HOTELS, lu=True, on=HOTEL,
                  angebot='Ab 2 Nächten: Massage 50 Min.', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:3mm;width:42mm')),
    dict(titel='Der Geburtstag', ort='Im Spa', img='j3.jpg', pos='50% 40%',
         text='Die Massage übernehmen Janas Punkte. Die Schwester bucht auch eine.',
         denkt='Mein schönster Geburtstag seit Jahren.',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Zweite Massage gebucht', c2='Schwester · 85 € voller Preis', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie kommt wieder', ort='Rezeption', img='j4.jpg', pos='0% 40%',
         text='Im Advent kommt Jana wieder – direkt gebucht, zum vollen Preis.',
         denkt='Unser Wien-Hotel ist gefunden.',
         bub=('left:3mm;top:3mm;width:28mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Direkt gebucht', c2='Advent · 2 Nächte · 380 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('j3.jpg', '50% 30%', 'Gäste',
     'Fühlen sich verwöhnt, steigen auf. Gratis oder Premium.'),
    ('t6.jpg', '85% 30%', 'Hotels',
     'Stammgäste buchen auch privat, neue Gäste kommen dazu.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Geschenk – wir zeigen, was wirkt.'),
    ('Ihre Rezeption scannt', '30 Sekunden beim Check-out. Fertig.'),
]

WORTE = dict(   # Hotel-Wörter statt der Standard-Wörter in nischen.py
    kapitel3='Ihre Gäste',
    wunsch=('Ihre Wunschgäste', 'Gäste, wie Sie sie sich wünschen.'),
    schritt1=('Ihr Gast zahlt wie immer.', 'Die Rezeption scannt den Code.'),
    vergleichen='Gäste vergleichen. Auf Lunora gewinnt Ihr Angebot.',
    ohne='Ohne Portal, ohne Werbekosten.',
    vergleich=[tuple(x.replace('ohne Kundin', 'ohne Gast') for x in z) for z in VERGLEICH],
    versprechen=[v.replace('Stammkundinnen', 'Stammgäste') for v in VERSPRECHEN],
    geschenkt='Geschenkt, auch ohne Teilnahme: Ihre Leerstands-Rechnung – was leere Zimmer kosten.',
)

INHALT = dict(
    name='Lunora_Broschuere_05_Hotels_v1.0', titel='Lunora – Einladung für Hotels',
    bilder='img_hotel', betrieb=HOTEL, stadt='Wien', worte=WORTE,
    einladung='Sie sind ein ausgewähltes Hotel.', ausgewaehlt='Ausgewählte Hotels',
    wallet=dict(tip=f'{HOTEL}: direkt buchen', pill='Bringt 150 Punkte pro Nacht',
                rows=[('Day-Spa', 'Massage 30 Min.', '+30'), ('Pilates-Studio', 'Reformer-Stunde', '+25')]),
    passt=f'{HOTEL} · Late Check-out bis 16 Uhr',
    s4=dict(name='Theresa', titel='Ihr Stammgast Theresa bucht auch privat.',
            intro='Viermal im Jahr beruflich bei Ihnen. Privat sucht sie trotzdem woanders.',
            figs=[('theresa', 'Theresa, 28', 'Ihr Stammgast'), ('mia', 'Mia', 'Ihre Rezeption')],
            panels=THERESA,
            stats=('Das bringt Ihnen Theresa', [
                ('+365 €', 'bleiben pro Wochenende – nach allen Kosten'),
                ('0 € Late Check-out', 'Lunora schreibt Ihnen die Punkte gut'),
                ('0 € Provision', 'Theresa ist Ihr Stammgast'),
            ], 'Beispielrechnung: 2 Nächte à 190 € + Spa und Restaurant 80 € − Kosten ca. 95 €',
                'Und neue Gäste vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Jana', titel='Jana wählt Ihr Hotel – und kommt wieder.',
            intro='Aus Graz. Sie sucht ein Hotel in Wien für ihren Geburtstag mit ihrer Schwester.',
            figs=[('jana', 'Jana, 27', 'Neuer Gast'), ('mia', 'Mia', 'Ihre Rezeption')],
            panels=JANA, h='57mm',
            stats=('Das bringt Ihnen Jana', [
                ('+677 €', 'bleiben im 1. Jahr – nach Kosten und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr'),
                ('0 € Massage', 'Lunora schreibt Ihnen die Punkte gut'),
            ], 'Beispielrechnung: Geburtstag 545 € + Advent 480 € − Kosten ca. 225 €'),
            band=('+1.042&nbsp;€', 'bleiben Ihnen – Theresa und Jana im 1. Jahr.')),
    fuer_alle=FUER_ALLE,
    rabatt=('2 Nächte 304 € statt 380 €', 'Im Kopf: 304 €.'),
    bonus=('2 Nächte 380 € + Massage gratis', 'Im Kopf: 380 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
