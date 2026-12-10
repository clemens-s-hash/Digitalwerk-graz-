#!/usr/bin/env python3
"""Lunora – Broschüre 02 Beauty & Kosmetik (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Hannah  Stammkundin vergleicht Nagelstudios, ihr fehlen 80 Punkte → bucht bei Ihnen das Glow-Finish dazu
  5 Beispiel Selin   neue Kundin vergleicht Kosmetikstudios → wählt Sie wegen Ihres Angebots (4 Panels, 2 × 2)
Bilder: design/img_kosmetik (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen).
Aufruf aus lunora/broschueren:  python3 design/build_kosmetik.py && node design/render.js Lunora_Broschuere_02_Beauty_Kosmetik_v1.0"""
from nischen import build

STUDIO = 'Studio Muster'          # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
# Anbieter: Name, Sterne, Preis. In der Lunora-Ansicht trägt einer das Angebot.
NAGEL = [('Nails am Platz', '4,8', '48 €'), ('Nagelstudio ums Eck', '4,7', '45 €'), ('Nail Lounge', '4,9', '50 €')]
LASH = [('Lash & Brow Bar', '4,8', '64 €'), (STUDIO, '4,8', '65 €'), ('Beauty Atelier', '4,7', '69 €')]

# ----------------------------------------------------------------------------- Comic-Texte
# Panel: Titel, Ort, Bild, Bildausschnitt, Bildtext, Gedanke, Denkblase (Stil, Punkte), Lunora-Karte, Vergleichskarte
HANNAH = [
    dict(titel='Der Anlass', ort='Zu Hause', img='h1.jpg', pos='50% 40%',
         text='In drei Wochen ist Hannahs Sponsion – mit Fotos für die ganze Familie.',
         denkt='Für die Fotos will ich auch schöne Nägel.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:7mm', 'right:-6mm;top:10.5mm'))),
    dict(titel='Sie vergleicht', ort='Auf dem Sofa', img='h2.jpg', pos='50% 35%',
         text='Drei Nagelstudios in der Nähe – alle ähnlich teuer, alle gut bewertet.',
         denkt='Welches soll ich nehmen?',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='Gel-Maniküre · in der Nähe', rows=NAGEL, style='left:3mm;bottom:3mm;width:43mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='h3.jpg', pos='50% 35%',
         text='Auf Lunora hat eines der drei ein Angebot. Ihr fehlen nur noch 80 Punkte.',
         denkt='Damit ist klar, wohin ich gehe.',
         bub=('left:3mm;top:2.3mm;width:34mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Gel-Maniküre', rows=NAGEL, lu=True, on='Nagelstudio ums Eck',
                  angebot='Gel zum Preis vom Lack + French',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 80 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:43mm')),
    dict(titel='Sie bucht bei Ihnen', ort='Auf Lunora', img='h4.jpg', pos='50% 35%',
         text='Die Gesichtsbehandlung bucht sie sowieso – das Glow-Finish bringt 80 Punkte.',
         denkt='Perfekt – und mit den Punkten steige ich auch noch auf. Dann warten noch bessere Angebote.',
         bub=('left:3mm;top:3mm;width:40mm', ('right:-3.2mm;top:8mm', 'right:-6mm;top:11.5mm')),
         karte=dict(c1=STUDIO, c2='Gesichtsbehandlung + Glow-Finish', pills=[('Bringt 80 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Bei Ihnen', ort='Bei Ihnen', img='h5.jpg', pos='50% 45%',
         text='Hannah zahlt das Glow-Finish zum vollen Preis. Ihr Team scannt – fertig.',
         denkt='So glatt war meine Haut noch nie.',
         bub=('left:3mm;top:3mm;width:27mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(big='+80 Punkte', c2=f'{STUDIO} · gutgeschrieben', pills=[], style='left:3mm;bottom:3mm')),
    dict(titel='Die Sponsion', ort='In der Aula', img='h6.jpg', pos='50% 30%',
         text='Frische Haut, schöne Nägel – auf jedem Foto.',
         denkt='Das Glow-Finish gehört ab jetzt dazu.',
         bub=('right:2.5mm;top:2.5mm;width:22mm', ('left:-2.8mm;top:9mm', 'left:-4.4mm;top:12.6mm')),
         karte=dict(c1='Nächster Termin gebucht', c2='Gesicht + Glow-Finish · in 6 Wochen', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

SELIN = [
    dict(titel='Sie vergleicht', ort='In der Straßenbahn', img='s1.jpg', pos='50% 35%',
         text='Drei Studios, alle um 65 €, alle mit guten Bewertungen.',
         denkt='Welches ist wirklich gut?',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='Lash-Lifting · in der Nähe', rows=LASH, style='left:3mm;bottom:3mm;width:38mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='s2.jpg', pos='50% 35%',
         text='Bei Ihnen gibt es das Lash-Lifting zum Preis vom Färben – mit ihren Punkten.',
         denkt='18 € statt 65 €? Entschieden.',
         bub=('left:3mm;top:3mm;width:26mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Lash-Lifting', rows=LASH, lu=True, on=STUDIO, neu='18 €',
                  angebot='Lash-Lifting zum Preis vom Färben', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:3mm;width:38mm')),
    dict(titel='Sie kommt zu Ihnen', ort='Bei Ihnen', img='s3.jpg', pos='50% 40%',
         text='Selin zahlt das Färben, das Lifting übernehmen ihre Punkte. Lunora schreibt sie Ihnen gut.',
         denkt='Ich wache auf und sehe aus wie geschminkt.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Punkte eingelöst', c2='Lash-Lifting statt Färben', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie bleibt', ort='Bei Ihnen', img='s4.jpg', pos='50% 35%',
         text='Selin kommt jetzt alle sieben Wochen – zum vollen Preis. Dazu einmal die Gesichtsbehandlung.',
         denkt='Endlich habe ich meine Kosmetikerin.',
         bub=('left:3mm;top:3mm;width:28mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Nächster Termin gebucht', c2='Lash-Lifting · in 7 Wochen', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]


FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('s4.jpg', '62% 30%', 'Kundinnen',
     'Fühlen sich verstanden, steigen auf. Gratis oder Premium.'),
    ('h5.jpg', '72% 40%', 'Studios und Salons',
     'Stammkundinnen buchen mehr, neue kommen dazu.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Kur-Paket – wir zeigen, was wirkt.'),
    ('Ihr Team scannt', '30 Sekunden pro Besuch. Fertig.'),
]


INHALT = dict(
    name='Lunora_Broschuere_02_Beauty_Kosmetik_v1.0', titel='Lunora – Einladung für Kosmetikstudios',
    bilder='img_kosmetik', betrieb=STUDIO, stadt='Graz',
    einladung='Sie sind ein ausgewähltes Studio.', ausgewaehlt='Ausgewählte Studios',
    wallet=dict(tip=f'{STUDIO}: Glow-Finish', pill='Bringt 80 Punkte',
                rows=[(STUDIO, 'Lash-Lifting', '+40'), ('Nagelstudio', 'Gel-Maniküre', '+30')]),
    passt=f'{STUDIO} · Hydrafacial',
    s4=dict(name='Hannah', titel='Ihre Stammkundin Hannah bucht mehr.',
            intro='Seit zwei Jahren alle sechs Wochen zur Gesichtsbehandlung.',
            figs=[('hannah', 'Hannah, 26', 'Ihre Stammkundin'), ('vanessa', 'Vanessa', 'Ihr Studio')],
            panels=HANNAH,
            stats=('Das bringt Ihnen Hannah', [
                ('+376 €', 'bleiben jährlich, nur durchs Glow-Finish'),
                ('ca. 2 €', 'Material pro Glow-Finish'),
                ('0 € Provision', 'Hannah ist Ihre Stammkundin'),
            ], 'Beispielrechnung: 8 Termine, Glow-Finish à 49 €',
                'Und neue Kundinnen vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Selin', titel='Selin wählt Ihr Studio – und bleibt.',
            intro='Selin will endlich ein Lash-Lifting – aber wo?',
            figs=[('selin', 'Selin, 24', 'Neue Kundin'), ('vanessa', 'Vanessa', 'Ihr Studio')],
            panels=SELIN,
            stats=('Das bringt Ihnen Selin', [
                ('+395 €', 'bleiben im 1. Jahr – nach Material und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr'),
                ('0 € fürs Upgrade', 'Lunora schreibt die Punkte gut'),
            ], 'Beispielrechnung: 6 × Lash-Lifting à 65 €, 1 × Gesichtsbehandlung'),
            band=('+771&nbsp;€', 'bleiben Ihnen – Hannah und Selin im ersten Jahr.')),
    fuer_alle=FUER_ALLE,
    rabatt=('Hydrafacial 135 € statt 169 €', 'Im Kopf: 135 €.'),
    bonus=('Hydrafacial 169 € + LED gratis', 'Im Kopf: 169 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
