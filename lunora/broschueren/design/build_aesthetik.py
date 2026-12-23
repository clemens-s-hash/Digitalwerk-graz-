#!/usr/bin/env python3
"""Lunora – Broschüre 04 Ästhetik & Privatmedizin (8 Seiten A4), gleiches Design wie die Friseur-Broschüre v4.0.

Inhalte aus Lunora_Angebote_und_Comics_v4.md (Fassung 2); Seitenaufbau in nischen.py, Zusatz-CSS in nischen.css.
  4 Beispiel Marlene  Stammpatientin vergleicht Day-Spas, ihr fehlen 150 Punkte → bucht das Medical Facial jetzt bei Ihnen
  5 Beispiel Emily    neue Kundin vergleicht Facials → wählt Sie wegen des Medical Facials zum Preis vom klassischen
Angebote, Punkte und Provision nur im Kosmetik-Bereich. Ärztliche Leistungen laufen nie über Lunora
(Botulinumtoxin nur als Hintergrund der Geschichte, kein Markenname). Vor dem Druck rechtlich prüfen lassen.
Bilder: design/img_aesthetik (Higgsfield, fotorealistisch, KI-generiert, fiktive Personen).
Aufruf aus lunora/broschueren:  python3 design/build_aesthetik.py && node design/render.js Lunora_Broschuere_04_Aesthetik_Privatmedizin_v1.0"""
from nischen import build

PRAXIS = 'Praxis Muster'          # Beispielname für die Test-Broschüre

# ----------------------------------------------------------------------------- Vergleich (Suche und Lunora)
# Anbieter: Name, Sterne, Preis. In der Lunora-Ansicht trägt einer das Angebot.
SPA = [('Spa am Ring', '4,8', '52 €'), ('Day-Spa ums Eck', '4,7', '49 €'), ('Urban Spa', '4,9', '55 €')]
FACIAL = [('Skin Studio', '4,7', '89 €'), ('Glow Bar', '4,8', '95 €'), (PRAXIS, '4,9', '160 €')]

# ----------------------------------------------------------------------------- Comic-Texte
MARLENE = [
    dict(titel='Wieder mehr gute Tage', ort='Zu Hause', img='m1.jpg', pos='50% 40%',
         text='Seit der Behandlung hat Marlene deutlich weniger Migräne-Tage.',
         denkt='Endlich kann ich wieder Pläne machen.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm'))),
    dict(titel='Sie vergleicht', ort='Auf dem Sofa', img='m2.jpg', pos='50% 35%',
         text='Ein Spa-Tag zum Geburtstag ihrer Schwester – drei Spas, alle ähnlich.',
         denkt='Welches nehmen wir?',
         bub=('left:3mm;top:3mm;width:25mm', ('right:-3.2mm;top:5mm', 'right:-5.6mm;top:8mm')),
         vgl=dict(kopf='Day-Spa · Massage 30 Min.', rows=SPA, style='left:3mm;bottom:3mm;width:41mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='m3.jpg', pos='50% 35%',
         text='Auf Lunora hat eines der drei ein Angebot. Ihr fehlen noch 150 Punkte.',
         denkt='Damit ist klar, wohin wir gehen.',
         bub=('left:3mm;top:2.3mm;width:31mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Day-Spa', rows=SPA, lu=True, on='Day-Spa ums Eck',
                  angebot='Massage 60 statt 30 Min.',
                  pills=[('Mit deinen Punkten', 'black'), ('Noch 150 Punkte', 'creme')],
                  style='left:3mm;bottom:2.3mm;width:41mm')),
    dict(titel='Sie bucht bei Ihnen', ort='Auf Lunora', img='m4.jpg', pos='50% 35%',
         text='Ihr Facial machte sie bisher woanders. Bei Ihnen bringt es 200 Punkte.',
         denkt='In meiner Praxis? Perfekt – und ich steige auf. Dann warten noch bessere Angebote.',
         bub=('left:3mm;top:3mm;width:35mm', ('right:-3.2mm;top:6mm', 'right:-5mm;top:9.4mm')),
         karte=dict(c1=PRAXIS, c2='Kosmetik-Team · Medical Facial', pills=[('Bringt 200 Punkte', 'creme')],
                    style='left:3mm;bottom:3mm')),
    dict(titel='Das Medical Facial', ort='Bei Ihnen', img='m5.jpg', pos='50% 45%',
         text='Marlene zahlt den vollen Preis. Ihr Team scannt ihren Code – fertig.',
         denkt='Warum war ich damit eigentlich woanders?',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='200 Punkte gesammelt', c2='Medical Facial · 160 €', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Der Spa-Tag', ort='Im Day-Spa', img='m6.jpg', pos='50% 40%',
         text='Die Massage übernehmen ihre Punkte. Das nächste Facial ist schon gebucht.',
         denkt='Ein Tag nur für uns – ohne Kopfweh.',
         bub=('left:3mm;top:3mm;width:28mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Nächster Termin gebucht', c2=f'{PRAXIS} · Medical Facial', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

EMILY = [
    dict(titel='Sie vergleicht', ort='Im Café', img='e1.jpg', pos='50% 35%',
         text='Zwei Studios mit klassischem Facial – und Ihre Praxis mit Medical Facial.',
         denkt='Was ist eigentlich der Unterschied?',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='Facial · in der Nähe', rows=FACIAL, style='left:3mm;bottom:3mm;width:40mm')),
    dict(titel='Sie checkt Lunora', ort='Auf Lunora', img='e2.jpg', pos='50% 35%',
         text='Skin-Scan, Fruchtsäure, Hyaluron, LED-Licht – zum Preis vom klassischen.',
         denkt='Das volle Programm zum normalen Preis? Entschieden.',
         bub=('left:3mm;top:3mm;width:33mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         vgl=dict(kopf='lunoracare · Facial', rows=FACIAL, lu=True, on=PRAXIS, neu='95 €',
                  angebot='Medical Facial zum Preis vom klassischen', pills=[('Mit deinen Punkten', 'black')],
                  style='left:3mm;bottom:3mm;width:42mm')),
    dict(titel='Bei Ihnen', ort='Kosmetik-Team', img='e3.jpg', pos='50% 40%',
         text='Emily zahlt 95 €, das Upgrade übernehmen ihre Punkte – Sie bekommen 160 €.',
         denkt='Endlich erklärt mir jemand meine Haut.',
         bub=('left:3mm;top:3mm;width:30mm', ('right:-3.2mm;top:6mm', 'right:-5.6mm;top:9mm')),
         karte=dict(c1='Upgrade mit Punkten', c2='Medical Facial · 95 € bezahlt', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
    dict(titel='Sie bleibt', ort='Bei Ihnen', img='e4.jpg', pos='0% 40%',
         text='Emily kommt jetzt alle acht Wochen zum Medical Facial – zum vollen Preis.',
         denkt='Ein normales Facial reicht mir nicht mehr.',
         bub=('left:3mm;top:3mm;width:28mm', ('right:-3.2mm;top:4mm', 'right:-5.4mm;top:6.4mm')),
         karte=dict(c1='Nächster Termin gebucht', c2='Medical Facial · in 8 Wochen', pills=[], check=True,
                    style='left:3mm;bottom:3mm')),
]

FUER_ALLE = [   # Bild, Bildausschnitt, Titel, Text
    ('e4.jpg', '50% 30%', 'Kundinnen',
     'Fühlen sich verstanden, steigen auf. Gratis oder Premium.'),
    ('e3.jpg', '85% 30%', 'Praxen und Studios',
     'Stammpatientinnen buchen mehr, neue Kundinnen kommen dazu.'),
]

START = [
    ('Wir übernehmen Profil und Beratung', '15 Minuten, samt Fotos und Scan.'),
    ('Sie wählen Ihr Angebot', 'Bonus, Rabatt oder Geschenk – wir zeigen, was wirkt.'),
    ('Ihr Team scannt', '30 Sekunden pro Besuch. Fertig.'),
]

INHALT = dict(
    name='Lunora_Broschuere_04_Aesthetik_Privatmedizin_v1.0', titel='Lunora – Einladung für Ästhetik- und Privatpraxen',
    bilder='img_aesthetik', betrieb=PRAXIS, stadt='Wien',
    einladung='Sie sind eine ausgewählte Praxis.', ausgewaehlt='Ausgewählte Praxen',
    wallet=dict(tip=f'{PRAXIS}: Medical Facial', pill='Bringt 200 Punkte',
                rows=[('Day-Spa', 'Massage 30 Min.', '+30'), ('Pilates-Studio', 'Reformer-Stunde', '+25')]),
    passt=f'{PRAXIS} · Medical Facial',
    s4=dict(name='Marlene', titel='Ihre Stammpatientin Marlene bucht mehr.',
            intro='Seit einem Jahr alle zwölf Wochen bei Ihrer Ärztin – Botulinumtoxin gegen Migräne.',
            figs=[('marlene', 'Marlene, 27', 'Ihre Stammpatientin'), ('clara', 'Clara', 'Ihr Kosmetik-Team')],
            panels=MARLENE,
            stats=('Das bringt Ihnen Marlene', [
                ('+870 €', 'im Jahr – Facials, die bisher woanders liefen'),
                ('ca. 90 €', 'Material für 6 Medical Facials'),
                ('0 € Provision', 'Marlene ist Ihre Stammpatientin'),
            ], 'Beispielrechnung: 6 × Medical Facial à 160 € · Ärztliches läuft nie über Lunora',
                'Und neue Kundinnen vergleichen – auf Lunora gewinnt Ihr Angebot.')),
    s5=dict(name='Emily', titel='Emily wählt Ihre Praxis – und bleibt.',
            intro='Emily will ein richtig gutes Facial – und weiß nicht, wo.',
            figs=[('emily', 'Emily, 25', 'Neue Kundin'), ('clara', 'Clara', 'Ihr Kosmetik-Team')],
            panels=EMILY, h='57mm',
            stats=('Das bringt Ihnen Emily', [
                ('+755 €', 'bleiben im 1. Jahr – nach Material und Provision'),
                ('Nur bei Erfolg', '12 % Provision, nur im 1. Jahr, nur Kosmetik'),
                ('0 € Upgrade', 'Lunora schreibt Ihnen die Punkte gut'),
            ], 'Beispielrechnung: 6 × Medical Facial à 160 €'),
            band=('+1.625&nbsp;€', 'bleiben Ihnen – Marlene und Emily im 1. Jahr.')),
    fuer_alle=FUER_ALLE,
    rabatt=('4er-Kur 512 € statt 640 €', 'Im Kopf: 512 €.'),
    bonus=('4er-Kur 640 € + Heimpflege-Starter gratis', 'Im Kopf: 640 €.'),
    start=START,
)

if __name__ == '__main__':
    build(INHALT)
