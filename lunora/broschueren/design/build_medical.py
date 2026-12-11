#!/usr/bin/env python3
"""Lunora – Broschüre 07 Medical Retreats (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Ronja   Stammgast, Gründerin: ihr fehlen 500 Punkte fürs Kosmetik-Angebot in Wien → bleibt zehn statt sieben Nächte
  5 Beispiel Leonie  neuer Gast vergleicht Häuser am See → wählt Sie wegen des Seeblick-Zimmers, bucht im Frühling das Programm
Wie bei Hotels heißt es „Gäste“ statt „Kundinnen“ (Wörter aus build_hotel.py).
Punkte, Rabatt und Provision nur auf den Aufenthalt und nicht-ärztliche Leistungen. Ärztliche Leistungen laufen nie
über Lunora (keine Punkte, kein Rabatt, keine Provision, keine Werbung für Arzneimittel). Vor dem Druck rechtlich prüfen lassen.
Markenname „Hydrafacial“ bewusst ersetzt durch „Hydro-Facial“.
Bilder: design/img_medical (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen), ruhige, natürliche Mimik.
Stand: Texte und Layout fertig (mit Platzhaltern geprüft); Bilder nach Bildplan design/bildplan_medical.py, bisher nur fig_ronja.
Aufruf aus lunora/broschueren:  python3 design/build_medical.py && node design/render.js Lunora_Broschuere_07_Medical_Retreats_v1.0"""
from nischen import build
from build_hotel import WORTE as HOTEL_WORTE

RETREAT = 'Retreat Muster'          # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
STUDIOS = [('Skin Atelier', '4,8', '165 €'), ('Glow Room', '4,7', '160 €'), ('Studio Lumen', '4,9', '170 €')]
HAEUSER = [('Uferhaus Retreat', '4,8', '295 €'), ('Seegarten Balance', '4,7', '285 €'), (RETREAT, '4,8', '290 €')]

# ----------------------------------------------------------------------------- Comic-Texte
RONJA = [
    dict(titel='Der Vorsatz', ort='Im Büro', img='r1.jpg', pos='50% 40%',
         text='Nach dem Retreat will Ronja auch in Wien auf sich achten.',
         denkt='Ein Facial im Monat. Nur wo?',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm'))),
    dict(titel='Sie vergleicht', ort='Am Balkon', img='r2.jpg', pos='50% 35%',
         text='Drei Kosmetikstudios, alle gut bewertet, alle ähnlich teuer.',
         denkt='Welches davon passt zu mir?',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Hydro-Facial · in Wien', rows=STUDIOS, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='r3.jpg', pos='50% 35%',
         text='Auf Lunora hat eines der drei ein Angebot. Ihr fehlen noch 500 Punkte.',
         denkt='Mit meinen Punkten? Das nehme ich.',
         bub=('left:3mm;top:2.3mm;width:31mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Kosmetik', rows=STUDIOS, lu=True, on='Studio Lumen',
                  angebot='Hydro-Facial zum Preis vom Express',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 500 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:43mm')),
    dict(titel='Sie bucht bei Ihnen', ort='Am Laptop', img='r4.jpg', pos='50% 35%',
         text='Statt sieben Nächten bei Ihnen nimmt sie zehn – das bringt 600 Punkte.',
         denkt='Drei Tage mehr am See – und ich steige auf. Dann warten noch bessere Angebote.',
         bub=('left:3mm;top:3mm;width:37mm', ('right:-3mm;top:3.6mm', 'right:-4.8mm;top:5.6mm')),
         karte=dict(c1=RETREAT, c2='Oktober · auf 10 Nächte verlängern', pills=[('Bringt 600 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Tag acht', ort='Am Steg', img='r5.jpg', pos='50% 40%',
         text='Am achten Tag spürt sie es: Jetzt kommt die Erholung wirklich an.',
         denkt='Früher wäre ich heute heimgefahren.',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='600 Punkte gesammelt', c2='Drei Nächte mehr · 1.140 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Check-out', ort='Rezeption', img='r6.jpg', pos='50% 40%',
         text='Den nächsten Oktober bucht sie gleich mit – wieder zehn Nächte.',
         denkt='Zehn Nächte – ab jetzt immer.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         karte=dict(c1='Nächster Aufenthalt gebucht', c2='Oktober · 10 Nächte', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

LEONIE = [
    dict(titel='Sie vergleicht', ort='Spätabends in der Kanzlei', img='l1.jpg', pos='50% 35%',
         text='Drei Häuser am See, alle gut bewertet, alle ähnlich teuer.',
         denkt='Welches tut mir wirklich gut?',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Wörthersee · pro Nacht', rows=HAEUSER, style='left:3mm;bottom:3mm;width:42mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='l2.jpg', pos='50% 35%',
         text='Bei Ihnen gibt es das Zimmer mit Seeblick zum Preis vom Standardzimmer.',
         denkt='Mit Seeblick aufwachen? Das gönne ich mir.',
         bub=('left:3mm;top:3mm;width:29mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Wörthersee', rows=HAEUSER, lu=True, on=RETREAT,
                  angebot='Seeblick zum Preis vom Standard', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:3mm;width:42mm')),
    dict(titel='Die Auszeit', ort='Im Zimmer mit Seeblick', img='l3.jpg', pos='50% 40%',
         text='Den Seeblick übernehmen ihre Punkte. Dazu bucht sie zwei Behandlungen.',
         denkt='Zum ersten Mal seit Monaten durchgeschlafen.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Zwei Behandlungen gebucht', c2='voller Preis · 120 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie kommt wieder', ort='Rezeption', img='l4.jpg', pos='25% 40%',
         text='Für den Frühling bucht sie das volle Programm – sieben Nächte, voller Preis.',
         denkt='Im Frühling dann die ganze Woche.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Nächster Aufenthalt gebucht', c2='Frühling · 7 Nächte', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('l3.jpg', '60% 30%', 'Gäste',
     'Erholen sich tiefer, steigen auf. Gratis oder Premium.'),
    ('r5.jpg', '62% 30%', 'Retreats',
     'Stammgäste bleiben länger, neue Gäste kommen wieder.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Geschenk – wir zeigen, was wirkt.'),
    ('Ihre Rezeption scannt', '30 Sekunden beim Check-out. Fertig.'),
]

WORTE = dict(HOTEL_WORTE, ohne='Ohne Werbekosten, ohne Folgebuchungen.')

INHALT = dict(
    name='Lunora_Broschuere_07_Medical_Retreats_v1.0', titel='Lunora – Einladung für Medical Retreats',
    bilder='img_medical', betrieb=RETREAT, stadt='Kärnten', worte=WORTE,
    einladung='Sie sind ein ausgewähltes Retreat.', ausgewaehlt='Ausgewählte Retreats',
    wallet=dict(tip=f'{RETREAT}: 10 statt 7 Nächte', pill='Bringt 600 Punkte',
                rows=[('Day-Spa', 'Massage 30 Min.', '+30'), ('Pilates-Studio', 'Reformer-Stunde', '+25')]),
    passt=f'{RETREAT} · Seeblick zum Preis vom Standard',
    s4=dict(name='Ronja', titel='Ihr Stammgast Ronja bleibt länger.',
            intro='Jeden Oktober sieben Nächte bei Ihnen – ihr einziger echter Urlaub.',
            figs=[('ronja', 'Ronja, 28', 'Ihr Stammgast'), ('valerie', 'Valerie', 'Ihre Gästebetreuung')],
            panels=RONJA,
            stats=('Das bringt Ihnen Ronja', [
                ('+960 €', 'bleiben für drei Nächte mehr – nach Kosten'),
                ('Nächster Oktober', 'schon gebucht – wieder zehn Nächte'),
                ('0 € Provision', 'Ronja ist Ihr Stammgast'),
            ], 'Beispielrechnung: 3 Nächte à 380 € − Kosten ca. 180 € · Ärztliches läuft nie über Lunora',
                'Und neue Gäste vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Leonie', titel='Leonie wählt Ihr Haus – und kommt wieder.',
            intro='Konzipientin in Wien, seit Monaten erschöpft. Eine Kur? Dafür fühlt sie sich zu jung.',
            figs=[('leonie', 'Leonie, 26', 'Neuer Gast'), ('valerie', 'Valerie', 'Ihre Gästebetreuung')],
            panels=LEONIE, h='57mm',
            stats=('Das bringt Ihnen Leonie', [
                ('+721 €', 'bleiben – nach Kosten und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr, nur Aufenthalt'),
                ('0 € Upgrade', 'Lunora schreibt Ihnen die Punkte gut'),
            ], 'Beispielrechnung: 3 Nächte 870 € + Spa 120 € − Kosten ca. 150 €'),
            band=('+1.681&nbsp;€', 'bleiben Ihnen – Ronja und Leonie.')),
    fuer_alle=FUER_ALLE,
    rabatt=('3 Nächte 696 € statt 870 €', 'Im Kopf: 696 €.'),
    bonus=('3 Nächte 870 € + Seeblick gratis', 'Im Kopf: 870 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
