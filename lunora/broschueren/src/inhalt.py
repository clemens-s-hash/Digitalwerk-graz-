# Lunora – Broschüren-Texte je Nische (Entwurf v3, 9. Dezember 2026)
#
# Überzeugungs-Architektur (je Broschüre 4 Seiten):
#   S. 1  Persönliche Einladung (Cialdini: Pre-Suasion, Sympathie, Unity) → Warum (Sinek)
#         → Problem (StoryBrand/Schwartz) → zwei Wachstumsmotoren (Hormozi: Traum-Ergebnis)
#         → 6 Gründe mit Belegen (Autorität, Studien)
#   S. 2  Plan in 3 Schritten (StoryBrand, Fogg: Einfachheit) → Konditionen (Ariely: 0 €)
#         → Gründungspaket mit Wert (Hormozi: Value Stack, Anker) → Risiko liegt bei uns
#         (Hormozi: Garantien) → Bonus statt Rabatt → Auswahl: nur ausgewählte Partner (Cialdini, Greene)
#   S. 3  Fallbeispiel als Comic: Upselling der Stammkundin + neue Kundin über Punkte
#   S. 4  Ergebnis in Euro → vorweggenommene Einwände (Voss: Accusation Audit)
#         → eigenes Angebot ausfüllen (IKEA-Effekt, Commitment) → Abschluss mit No-Frage (Voss),
#         Geschenk vorab (Reziprozität), „Sie entscheiden“ (But-you-are-free) → P.S. Knappheit
#
# [Eckige Klammern] = Platzhalter: vor dem Einsatz mit echten Werten füllen.
# Partnernamen und Wert-Angaben nur verwenden, wenn sie stimmen (UWG).

W_STUDIO = dict(k='Kundinnen', k1='Kundin', st='Stammkundinnen', neu='neue Kundinnen')
W_GAST = dict(k='Gäste', k1='Gast', st='Stammgäste', neu='neue Gäste')
W_KUNDE = dict(k='Kunden', k1='Kunden', st='Stammkunden', neu='neue Kunden')

WARUM = ('Wir glauben: Die besten Adressen sollten nicht mit Rabatten um Kundschaft kämpfen müssen. '
         'Wer Qualität liefert, verdient Stammgäste – keine Schnäppchenjäger. Darum gibt es Lunora: '
         'den Club der besten Beauty-, Wellness- und Gesundheitsadressen Österreichs.')
WARUM_ARZT = ('Wir glauben: Die besten Praxen sollten nicht um Aufmerksamkeit werben müssen. '
              'Wer exzellent arbeitet, verdient die richtigen Patientinnen – diskret und ohne Werbung. '
              'Darum gibt es Lunora: den Club der besten Beauty-, Wellness- und Gesundheitsadressen Österreichs.')

PERSOENLICH = 'Für [Name des Betriebs] – weil [ehrlicher, konkreter Grund, z. B. {bsp}].'
PERS_BSP = {
    '01': '„Ihre Balayage-Arbeiten gehören zu den besten in Graz“',
    '02': '„Ihre Bewertungen gehören zu den besten im 7. Bezirk“',
    '03': '„Ihr Reformer-Studio gehört zu den schönsten in Graz“',
    '04': '„Ihre Praxis wird uns von Mitgliedern immer wieder genannt“',
    '05': '„Ihr Haus gehört zu den schönsten Boutique-Hotels in Wien“',
    '06': '„Ihr Spa gehört zu den besten in Tirol“',
    '07': '„Ihr Programm wird uns von Gästen immer wieder empfohlen“',
    '08': '„Ihr Dampfbad ist das schönste in Graz“',
    '09': '„Ihre Lagenweine stehen in den besten Restaurants von Graz“',
}

MITGLIED = ('So funktioniert es für Ihre {k}: Sie zahlen ganz normal · sammeln 1 Punkt pro Euro (in der Gründungsphase 2) · '
            'steigen auf von Sand über Travertin und Marmor bis Onyx · lösen Punkte bei Partnern für Boni ein.')

PLAN = [
    ('15 Minuten bei Ihnen', 'Wir kommen vorbei und richten Profil, Fotos und Scan ein. Ihren Profil-Entwurf bringen wir schon mit.'),
    ('Sie legen Ihren Bonus fest', 'Welches Upgrade es gibt, wie viele Punkte es kostet und ab welcher Stufe es sichtbar ist.'),
    ('Ihr Team scannt', 'Bei jedem Besuch den Lunora-Code – 30 Sekunden. Alles andere macht Lunora.'),
]
PLAN_ARZT = [
    ('15 Minuten in der Praxis', 'Wir richten ein sachliches Profil ein. Den Entwurf bringen wir schon mit.'),
    ('Sie legen die Regeln fest', 'Welche Termine, für welche Stufen, in welchem Zeitfenster.'),
    ('Ein Klick pro Termin', 'Ihre Assistenz gibt freie Termine frei. Alles andere macht Lunora.'),
]

KOND_STUDIO = [
    ('Fixkosten & Einrichtung', '0 € – wir richten alles in 15 Minuten ein'),
    ('Laufzeit', 'monatlich kündbar'),
    ('Ihre {st}', '0 %, bis wir Ihnen 10 {neu} gebracht haben – danach 3 %'),
    ('{Neu} über Lunora', '12 %, nur in den ersten 12 Monaten – danach 3 %'),
    ('{K} von vor Lunora', 'nie 12 % – egal, wo sie sich anmelden'),
    ('Netzwerk-Provision', '+2 % für Sie, wenn Ihre {k} bei anderen Partnern neu buchen'),
    ('Eingelöste Punkte', 'schreibt Lunora Ihnen gut – 1 Punkt = 1 Cent'),
]
KOND_HOTEL = [
    ('Fixkosten & Einrichtung', '0 € – wir richten alles in 15 Minuten ein'),
    ('Laufzeit', 'monatlich kündbar'),
    ('Ihre Stammgäste', '0 %, bis wir Ihnen 10 neue Gäste gebracht haben – danach 3 %'),
    ('Neue Gäste über Lunora', '12 %, nur 12 Monate lang – danach 3 %. Gebucht wird direkt bei Ihnen.'),
    ('Zum Vergleich', 'Buchungsportale in Österreich: meist 12 bis über 20 % – bei jeder Buchung, ohne Ende'),
    ('Gäste von vor Lunora', 'nie 12 % – wir gleichen Ihre Gästeliste verschlüsselt ab'),
    ('Eingelöste Punkte', 'schreibt Lunora Ihnen gut – 1 Punkt = 1 Cent'),
]
KOND_ARZT = [
    ('Kosten', 'feste Monatsgebühr [ ] € – sonst nichts'),
    ('Ärztliche Leistungen', 'keine Provision, keine Punkte, keine Rabatte'),
    ('Kosmetik-Bereich (nicht ärztlich)', 'auf Wunsch wie bei Studios: Punkte, Upgrade-Bonus [rechtlich prüfen]'),
    ('Sichtbarkeit', 'nur für die Stufen, die Sie wählen (z. B. Onyx und Noir)'),
    ('Einrichtung', '0 € – Profil und Fotos richten wir ein'),
    ('Laufzeit', 'monatlich kündbar'),
    ('Daten', 'Sie sehen Vorname und Stufe – nur mit Zustimmung, nie Beträge'),
]
KOND_RETREAT = [
    ('Fixkosten & Einrichtung', '0 € – wir richten alles ein'),
    ('Laufzeit', 'monatlich kündbar'),
    ('Aufenthalt (Hotelanteil)', '12 % für neue Gäste, nur 12 Monate – danach 3 %'),
    ('Ihre Stammgäste', '0 %, bis wir 10 neue Gäste gebracht haben – danach 3 %'),
    ('Ärztliche Leistungen', 'keine Provision, keine Punkte, keine Rabatte'),
    ('Eingelöste Punkte', 'schreibt Lunora Ihnen gut – 1 Punkt = 1 Cent'),
]

STACK = [
    ('Einrichtung vor Ort, Profil mit Fotos und Texten', '[490] €'),
    ('Creator-Besuch mit Kurzvideo für Profil und Instagram', '[600] €'),
    ('Bevorzugte Platzierung in Ihrer Stadt, 12 Monate', '[1.200] €'),
    ('Plakette „Handverlesen von Lunora“ und Startpaket mit QR-Aufstellern', '[120] €'),
    ('Leerstands-Rechnung: wie viel Umsatz in Ihren freien Zeiten liegt', '[250] €'),
    ('Ihre Gründungskonditionen – für immer festgeschrieben', 'für immer'),
]
STACK_SUMME = ('Gesamtwert', '[2.660] €')
STACK_PREIS = 'Ihr Preis als Gründungspartner: 0 € – Sie zahlen nur Provision auf neue {k}, die wirklich kommen.'
STACK_ARZT = [
    ('Einrichtung, sachliches Profil mit professionellen Fotos', '[690] €'),
    ('Bevorzugte Platzierung für Onyx und Noir, 12 Monate', '[1.200] €'),
    ('Rechnung: wie viel Honorar in abgesagten Terminen liegt', '[250] €'),
    ('Mitsprache beim Aufbau des Ärzte-Bereichs', 'exklusiv'),
    ('Ihre Gründungs-Monatsgebühr – für immer festgeschrieben', 'für immer'),
]
STACK_SUMME_ARZT = ('Gesamtwert', '[2.140] €')
STACK_PREIS_ARZT = 'Ihr Preis: nur die feste Monatsgebühr von [ ] € – keine Provision, monatlich kündbar.'

GARANTIEN = [
    ('0 % auf Ihre {st}', 'Auf Ihre {st} zahlen Sie keine Provision, bis wir Ihnen 10 {neu} gebracht haben.'),
    ('Bestandskunden-Schutz', 'Wer schon vor Lunora bei Ihnen war, kostet nie 12 %. 90 Tage lang gibt es zusätzlich den Knopf „Kenne ich schon“.'),
    ('Gäste-Garantie (optional)', 'Mit dem Marketing-Pool (350 €/Monat): [10] {neu} in 60 Tagen – sonst ist der nächste Monat gratis und wir arbeiten weiter.'),
]
GARANTIEN_ARZT = [
    ('Diskretion', 'Ihr Profil ist nicht öffentlich. Es sehen nur die Stufen, die Sie wählen.'),
    ('Monatlich kündbar', 'Kein Vertrag mit Laufzeit. Bringt es nichts, hören Sie einfach auf.'),
    ('Keine Rabatt-Logik', 'Lunora bewirbt ärztliche Leistungen nie mit Preisen, Nachlässen oder Punkten.'),
]

BONUS_NOTIZ = ('Was es als Bonus gibt und wie viele Punkte dafür nötig sind, legen Sie selbst fest. Rabatt geht auch – '
               'wir empfehlen den Bonus: Studien zeigen, dass „gratis“ stärker wirkt als ein gleich großer Preisnachlass, '
               'und Ihr Preis bleibt im Kopf.')

GRUENDUNG = ('Wir arbeiten nur mit ausgewählten Partnern, die in unser Portfolio passen: Adressen, die sich unsere Mitglieder '
             'wünschen und die zu Lunora passen. Wer in der Gründungsphase dabei ist, behält seine Konditionen für immer. '
             'Bereits dabei in [Stadt]: [nur echte Partner nennen].')
GRUENDUNG_ARZT = ('Wir arbeiten nur mit ausgewählten Praxen, die zu unseren Mitgliedern und zu Lunora passen. Die ersten Praxen behalten ihre Monatsgebühr für immer '
                  'und gestalten den Ärzte-Bereich mit. Der Stufen-Filter für Praxen startet [Monat Jahr].')

EINWAENDE = [
    ('„Noch eine App, um die sich mein Team kümmern muss.“', 'Ein Scan, 30 Sekunden. Profil, Fotos und Angebote richten wir ein.'),
    ('„Da kommen doch nur Schnäppchenjäger.“', 'Lunora kennt keine Rabatte, nur Boni. Und Sie sehen bei jeder Anfrage die Stufe.'),
    ('„Dann zahle ich für meine eigenen {st}.“', 'Nie 12 %. Wir gleichen verschlüsselt ab, und 90 Tage lang gibt es den Knopf „Kenne ich schon“.'),
    ('„Und wenn es nichts bringt?“', 'Dann zahlen Sie nichts – und kündigen mit einem Klick.'),
]
EINWAENDE_ARZT = [
    ('„Ist das berufsrechtlich zulässig?“', 'Sachliches Profil, feste Monatsgebühr, keine Provision und keine Rabatte auf ärztliche Leistungen. [Vor dem Start rechtlich geprüft.]'),
    ('„Meine Patientinnen sind keine Kundinnen.“', 'Eben. Darum sehen Sie nur Vorname und Stufe – mit Zustimmung, nie Beträge.'),
    ('„Ich habe ohnehin eine Warteliste.“', 'Die füllt keine Absage von heute auf morgen. Lunora schon – mit Patientinnen ab Onyx.'),
    ('„Werbung passt nicht zu meiner Praxis.“', 'Lunora ist keine Werbung: Ihr Profil sehen nur die Stufen, die Sie wählen.'),
    ('„Noch ein System für meine Assistenz.“', 'Ein Klick pro freiem Termin. Den Rest machen wir.'),
    ('„Und wenn es nichts bringt?“', 'Dann kündigen Sie nach einem Monat.'),
]

CLOSE = {
    'frage': 'Spricht etwas dagegen, dass wir Ihnen in 15 Minuten zeigen, wie das für [Name des Betriebs] aussieht?',
    'geschenk': ('Wir bringen ein Geschenk mit: Ihre Leerstands-Rechnung – wie viel Umsatz jeden Monat in {frei} liegt. '
                 'Die gehört Ihnen, auch wenn Sie nicht mitmachen.'),
    'fall': ('Im besten Fall gewinnen Sie neue {st} und zahlen nur für diese. '
             'Im schlechtesten Fall kommt niemand – und Sie haben nichts bezahlt.'),
    'frei': 'Ob Sie dabei sind, entscheiden natürlich Sie.',
}
CLOSE_ARZT = {
    'frage': 'Spricht etwas dagegen, dass wir Ihnen in 15 Minuten zeigen, wie Ihr Profil aussehen würde?',
    'geschenk': ('Wir bringen eine Rechnung mit: wie viel Honorar jeden Monat in abgesagten Terminen liegt. '
                 'Die gehört Ihnen, auch wenn Sie nicht mitmachen.'),
    'fall': ('Im besten Fall füllen Sie abgesagte Termine mit Patientinnen, die Sie sich wünschen. '
             'Im schlechtesten Fall kündigen Sie nach einem Monat.'),
    'frei': 'Ob Sie dabei sind, entscheiden natürlich Sie.',
}
PS = ('P.S. Sie sind unsere erste Wahl für [{bereich}] in [{gebiet_name}]. Die Gründungskonditionen gelten nur für die '
      'ersten Partner – wer später dazukommt, bekommt sie nicht mehr.')


def _basis(w, gebiet, bonus_bsp, mehrzahl):
    """Gemeinsame Argument-Karten (S. 1), angepasst an Ansprache und Nische."""
    return {
        'ergebnis': ('Sie zahlen nur für Ergebnisse',
                     f'0 € Fixkosten, 0 € Einrichtung, monatlich kündbar. Auf Ihre {w["st"]} 0 %, bis wir Ihnen 10 {w["neu"]} '
                     f'gebracht haben. 12 % nur auf {w["neu"]} – und nur 12 Monate lang.'),
        'bonus': ('Bonus statt Rabatt',
                  f'Ihr Preis bleibt Ihr Preis. Sie bestimmen das Upgrade – {bonus_bsp} – und wie viele Punkte es kostet. '
                  f'Eingelöste Punkte schreibt Lunora Ihnen gut.'),
        'studie': ('Ein Treueprogramm mit Studienbeleg',
                   'Jedes Mitglied startet mit 200 Punkten Vorsprung. In einer Studie lösten Kund:innen mit Vorsprung ihre '
                   'Treuekarte fast doppelt so oft ein: 34 % statt 19 %. Und je näher die Belohnung, desto öfter kommen sie.'),
        'schutz': (f'Ihre {w["st"]} sind geschützt',
                   f'Wer schon vor Lunora bei Ihnen war, kostet nie 12 % – egal, wo die Anmeldung passiert.'),
        'hand': ('Handverlesen – mit Plakette',
                 f'Wir arbeiten nur mit ausgewählten {mehrzahl}, die zu Lunora passen. Die Plakette „Handverlesen von Lunora“ zeigt Ihren {w["k"]}: '
                 f'Hier sind Sie bei den Besten.'),
    }


def _args(w, gebiet, bonus_bsp, mehrzahl, extra):
    b = _basis(w, gebiet, bonus_bsp, mehrzahl)
    return [b['ergebnis'], extra, b['bonus'], b['studie'], b['schutz'], b['hand']]


NISCHEN = [
# ===================================================================== 01 FRISEUR
dict(
 nr='01', slug='Friseur', name='Friseur', fuer='Friseursalons', kond='studio', w=W_STUDIO,
 gebiet='Bezirk', gebiet_name='Bezirk', bereich='Friseur', frei='leeren Terminen',
 titel='Ihre Stammkundinnen buchen mehr. Neue kommen dazu – und bleiben.',
 unter=('Lunora bringt Ihnen Kundinnen und Kunden, die regelmäßig in sich investieren. Einrichtung in 15 Minuten, '
        'ein Scan dauert 30 Sekunden.'),
 schmerz=['Neue Kundinnen kommen über Aktionen – und ziehen beim nächsten Rabatt weiter.',
          'Ihre Stammkundinnen buchen seit Jahren dasselbe: Farbe, Schnitt, fertig.',
          'Werbung kostet jeden Monat – egal, ob jemand kommt.'],
 motor1=('Ihre Stammkundinnen buchen mehr',
         'Lunora zeigt ihnen, welches Extra sie zur nächsten Stufe bringt: Pflege-Treatment, Glossing, Styling. '
         'Sie kaufen mehr – ohne einen Cent Rabatt.'),
 motor2=('Neue Kundinnen kommen über Punkte',
         'Mitglieder lösen ihre Punkte bei Ihnen für ein Upgrade ein, das Sie festlegen – und buchen danach die '
         'größere Leistung zum vollen Preis.'),
 args=_args(W_STUDIO, 'Bezirk', 'Glossing, Kopfmassage, Pflege-Treatment', 'Salons',
            ('Leere Termine füllen', 'Freie Slots am Dienstagvormittag geben Sie als Last-Minute-Termin frei – nur für die Stufen, die Sie wählen.')),
 bonus_rabatt=(('Balayage 196 € statt 245 € (−20 %)', 'Die Kundin merkt sich 196 €. Beim nächsten Mal wirken 245 € teuer.'),
               ('Balayage 245 € + Glossing gratis (Wert 35 €)', 'Die Kundin merkt sich 245 € – und will das Glossing wieder.')),
 einwaende=[('„Meine Kundinnen gehen dann zur Konkurrenz.“', 'Wir nehmen nur ausgewählte Salons auf. Und ihre Punkte lösen Ihre Kundinnen vor allem in anderen Bereichen ein: Kosmetik, Spa, Hotel.'),
            ('„Für Extras haben wir keine Zeit.“', 'Sie wählen Extras, die in Ihren Ablauf passen – etwa ein Treatment während der Einwirkzeit. Oder Sie vergeben Bonus-Termine dann, wenn in Ihrem Salon mehr Luft ist: So sind 5 bis 10 Minuten mehr kein Problem.')],
 bild1='Salon-Atmosphäre: Kundin im Spiegel nach dem Färben, Lunora-Karte im Wallet am Handy daneben.',
),
# ===================================================================== 02 BEAUTY
dict(
 nr='02', slug='Beauty_Kosmetik', name='Beauty & Kosmetik', fuer='Kosmetik-, Nagel-, Lash- und Brow-Studios', kond='studio', w=W_STUDIO,
 gebiet='Bezirk', gebiet_name='Bezirk', bereich='Kosmetik', frei='abgesagten und freien Terminen',
 titel='Kuren statt Einzeltermine. Neue Stammkundinnen. Kein Cent Rabatt.',
 unter=('Lunora füllt Ihren Kalender mit Kundinnen und Kunden, die gern in ihre Haut investieren. Einrichtung in 15 Minuten, '
        'ein Scan dauert 30 Sekunden.'),
 schmerz=['Neue Kundinnen kommen einmal – und probieren dann das nächste Studio.',
          'Stammkundinnen buchen Einzeltermine statt Kuren.',
          'Abgesagte Termine bleiben leer – und das Geld ist weg.'],
 motor1=('Ihre Stammkundinnen buchen mehr',
         'Lunora zeigt ihnen, wann eine Kur sie zur nächsten Stufe bringt. Aus Einzelterminen werden Kuren, aus 30 Minuten 60.'),
 motor2=('Neue Kundinnen kommen über Punkte',
         'Mitglieder anderer Partner lösen ihre Punkte bei Ihnen für ein Upgrade ein – und bleiben bei der großen Behandlung.'),
 args=_args(W_STUDIO, 'Bezirk', 'LED-Maske, 60 statt 30 Minuten', 'Studios',
            ('Absagen in Minuten füllen', 'Sagt jemand ab, stellen Sie den Termin ein. Lunora zeigt ihn sofort passenden Mitgliedern in der Nähe – Marmor und Onyx zuerst.')),
 bonus_rabatt=(('Hydrafacial 112 € statt 140 € (−20 %)', 'Die Kundin merkt sich 112 € und wartet auf die nächste Aktion.'),
               ('Hydrafacial 140 € + LED-Maske gratis (Wert 30 €)', 'Die Kundin merkt sich 140 € – und will die LED-Maske wieder.')),
 einwaende=[('„Ich will meine Preise nicht verwässern.“', 'Müssen Sie nicht. Bonus statt Rabatt: Ihr Preis bleibt, das Upgrade bestimmen Sie.'),
            ('„Last-Minute ist mir zu hektisch.“', 'Sie geben nur frei, was Sie wollen – und nur für die Stufen, die Sie wählen.')],
 bild1='Ruhiger Behandlungsraum, warmes Licht, Kundin unter der LED-Maske.',
),
# ===================================================================== 03 PILATES
dict(
 nr='03', slug='Pilates_Yoga', name='Pilates & Yoga', fuer='Pilates-, Reformer- und Yoga-Studios', kond='studio', w=W_STUDIO,
 gebiet='Bezirk', gebiet_name='Bezirk', bereich='Pilates', frei='leeren Plätzen und Randzeiten',
 titel='Größere Blöcke, weniger Pausen – und neue Kundinnen, die bleiben.',
 unter=('Mit Lunora bringt jede Stunde in Ihrem Studio Punkte und eine höhere Stufe. Einrichtung in 15 Minuten, '
        'ein Scan beim Blockkauf reicht.'),
 schmerz=['Kundinnen kaufen den kleinsten Block – und machen dann Pause.',
          'Probestunden-Rabatte bringen Kundinnen, die nach einem Monat weg sind.',
          'Um 6:30 und 13:00 bleiben Plätze leer.'],
 motor1=('Ihre Stammkundinnen kaufen größer',
         'Ist der Block voll, zeigt Lunora: „Mit dem 20er erreichst du Marmor.“ Ihre Kundinnen kaufen größer und machen weniger Pausen.'),
 motor2=('Neue Kundinnen kommen über Punkte',
         'Kundinnen von Massage-, Kosmetik- und Spa-Partnern lösen ihre Punkte bei Ihnen ein – Probestunde mit Privat-Korrektur – '
         'und kaufen danach einen Block.'),
 args=_args(W_STUDIO, 'Bezirk', 'Privat-Korrektur, Grip-Socken', 'Studios',
            ('Randzeiten füllen', 'Leere Plätze um 6:30 oder 13:00 geben Sie gezielt frei – mit einem Bonus statt Rabatt.')),
 bonus_rabatt=(('10er-Block 250 € statt 300 €', 'Die Kundin merkt sich 250 € und wartet auf die nächste Aktion.'),
               ('10er-Block 300 € + Privat-Session 30 Min. gratis (Wert 45 €)', 'Die Kundin merkt sich 300 € – und erlebt Ihre beste Trainerin.')),
 einwaende=[('„Ich habe schon ein Buchungssystem.“', 'Das bleibt. Lunora ersetzt nichts – ein Scan beim Blockkauf reicht.'),
            ('„Meine Kundinnen lösen ihre Punkte dann woanders ein.“', 'Genau das hält sie bei Ihnen: Für das nächste Ziel trainieren sie weiter – in Ihrem Studio.')],
 bild1='Helles Reformer-Studio am Morgen, Kundin auf dem Reformer, Sonnenlicht durch große Fenster.',
),
# ===================================================================== 04 ÄRZTE
dict(
 nr='04', slug='Aesthetik_Aerzte', name='Ästhetik & Privatärzt:innen', fuer='Privatpraxen: Ästhetik, Haut, Vorsorge', kond='arzt', w=W_STUDIO,
 gebiet='Stadt', gebiet_name='Stadt', bereich='Fachrichtung', frei='abgesagten Terminen',
 titel='Ihre freien Termine – für Patientinnen, die Sie sich wünschen.',
 unter=('Lunora macht Ihre Praxis diskret sichtbar – nur für Mitglieder mit hoher Stufe. '
        'Ohne Werbung, ohne Rabatte, ohne Provision.'),
 schmerz=['Neue Patientinnen warten Monate – trotzdem bleiben abgesagte Termine leer.',
          'Wer zufällig anruft, bekommt den Termin – nicht, wer am besten zu Ihnen passt.',
          'Werbung ist für Ärzt:innen heikel – und passt nicht zu Ihrem Haus.'],
 motor1=('Ihre Patientinnen nutzen Ihr Kosmetik-Team öfter',
         'Im nicht-ärztlichen Kosmetik-Bereich sammeln sie Punkte – und entscheiden sich eher für die Kur als für Einzeltermine.'),
 motor2=('Wunschpatientinnen finden zu Ihnen',
         'Mitglieder ab Onyx lösen Punkte bei Ihrem Kosmetik-Team ein, lernen Ihr Haus kennen und buchen die ärztliche Beratung – '
         'zum vollen Honorar.'),
 args=[
  ('Lücken füllen statt Lückenfüller', 'Abgesagte Termine gehen nicht an den, der zufällig anruft, sondern an Selbstzahlerinnen ab der Stufe, die Sie wählen.'),
  ('Die Stufe als Signal', 'Onyx erreicht nur, wer über Monate viel bei Premium-Adressen ausgibt – ein Signal, das man nicht fälschen kann. Beträge sehen Sie nie.'),
  ('Berufsrechtlich sauber', 'Sachliches Profil statt Werbung. Feste Monatsgebühr statt Provision. Keine Werbung für verschreibungspflichtige Mittel.'),
  ('Diskret statt öffentlich', 'Ihr Profil sehen nur die Stufen, die Sie wählen. Keine Preise, keine Aktionen.'),
  ('Kein Aufwand', 'Profil und Fotos richten wir ein. Ihre Assistenz gibt freie Termine mit einem Klick frei.'),
  ('Ausgewählt', 'Wir arbeiten nur mit Praxen, die zu unseren Mitgliedern und zu Lunora passen. Die ersten behalten ihre Monatsgebühr für immer.'),
 ],
 bonus_rabatt=None, einwaende=[],
 bild1='Ruhige, hochwertige Ordination: Empfang mit Marmor, Blumen, keine Patient:innen im Bild.',
),
# ===================================================================== 05 HOTELS
dict(
 nr='05', slug='Hotels', name='Hotels', fuer='Stadt- und Boutique-Hotels', kond='hotel', w=W_GAST,
 gebiet='Bezirk', gebiet_name='Bezirk', bereich='Hotel', frei='leeren Zimmern und ruhigen Spa-Zeiten',
 titel='Stammgäste, die länger bleiben. Neue Gäste, die direkt buchen.',
 unter=('Lunora bringt Ihnen Gäste, die das ganze Jahr bei Premium-Adressen Punkte sammeln. Einrichtung in 15 Minuten, '
        'ein Scan an der Rezeption dauert 30 Sekunden.'),
 schmerz=['Buchungsportale nehmen in Österreich meist 12 bis über 20 % – bei jeder Buchung, Jahr für Jahr.',
          'Stammgäste buchen immer dasselbe Zimmer, nur unter der Woche.',
          'An manchen Wochenenden bleiben Zimmer und Spa leer.'],
 motor1=('Ihre Stammgäste bleiben länger',
         'Lunora zeigt ihnen, wann eine Zusatznacht sie zur nächsten Stufe bringt. Aus Dienstag bis Donnerstag wird Dienstag bis Samstag.'),
 motor2=('Neue Gäste kommen über Punkte',
         'Mitglieder lösen ihre Punkte für ein Upgrade ein – etwa Junior-Suite statt Classic – und buchen beim nächsten Mal '
         'direkt die größere Kategorie.'),
 args=_args(W_GAST, 'Bezirk', 'Junior-Suite statt Classic, Late-Checkout', 'Hotels',
            ('Günstiger als Portale', 'Lunora: 12 % nur im ersten Jahr, danach 3 %. Gebucht wird direkt bei Ihnen – die Beziehung gehört Ihnen.')),
 bonus_rabatt=(('2 Nächte um 430 € statt 480 €', 'Der Gast merkt sich 430 €. Beim nächsten Mal wirken 480 € teuer.'),
               ('2 Nächte um 480 € + Junior-Suite statt Classic', 'Der Gast merkt sich 480 € – und will nie wieder Classic.')),
 einwaende=[('„Wir haben schon Booking.com.“', 'Behalten Sie es. Lunora bringt Gäste, die direkt bei Ihnen buchen – und ab dem 2. Jahr nur 3 % kosten.'),
            ('„Upgrades verschenken wir nicht.“', 'Sie geben nur, was sonst leer bliebe – und Lunora schreibt Ihnen die Punkte gut.')],
 bild1='Hotelzimmer am Samstagmorgen: Bademantel, Frühstück am Fenster, Blick über die Stadt.',
),
# ===================================================================== 06 RESORTS
dict(
 nr='06', slug='Spa_Wellnessresorts', name='Spa- & Wellnessresorts', fuer='Spa- und Wellnessresorts', kond='hotel', w=W_GAST,
 gebiet='Region', gebiet_name='Region', bereich='Resort', frei='leeren Zimmern der Nebensaison',
 titel='Längere Aufenthalte Ihrer Stammgäste. Eine volle Nebensaison – ohne Rabatt.',
 unter=('Mitglieder sammeln in Wien, Graz und Salzburg Punkte – beim Friseur, in der Kosmetik, beim Pilates. '
        'Das große Ziel, für das sie sammeln: ein Aufenthalt bei Ihnen.'),
 schmerz=['Von Oktober bis Dezember stehen unter der Woche Zimmer leer.',
          'Rabatte auf Portalen bringen Gäste, die nur mit Rabatt wiederkommen.',
          'Ihre Stammgäste kommen jedes Jahr – aber immer gleich lang.'],
 motor1=('Ihre Stammgäste bleiben länger',
         'Lunora zeigt ihnen, wann zwei Nächte mehr zur nächsten Stufe führen. Aus fünf Nächten werden sieben.'),
 motor2=('Neue Gäste kommen über Punkte',
         'Mitglieder aus der Stadt lösen ihre Punkte in Ihrer Nebensaison ein – Upgrade statt Rabatt – und kommen zur Hauptsaison wieder.'),
 args=_args(W_GAST, 'Region', 'Suite statt Doppelzimmer, Spa-Ritual', 'Resorts',
            ('Kontingente nur für hohe Stufen', 'Sie bestimmen Zimmer, Zeitraum und Stufe. Ein Zähler zeigt: „Noch 3 von 12 Zimmern.“')),
 bonus_rabatt=(('4 Nächte −15 %', 'Der Gast merkt sich den reduzierten Preis und bucht nur noch mit Aktion.'),
               ('4 Nächte + Upgrade in die Suite', 'Der Gast merkt sich Ihren vollen Preis – und will die Suite wieder.')),
 einwaende=[('„Wir sind in der Hauptsaison ohnehin voll.“', 'Genau. Lunora füllt die Wochen, in denen Sie es nicht sind.'),
            ('„Unsere Gäste kommen von weiter her.“', 'Lunora bringt zusätzlich Städter aus Österreich – für Kurzurlaube und die Nebensaison.')],
 bild1='Infinity-Pool im Herbst, Nebel über dem Tal, eine Person im Bademantel am Beckenrand.',
),
# ===================================================================== 07 RETREATS
dict(
 nr='07', slug='Medical_Retreats', name='Medical Retreats', fuer='Medical Retreats, Mayr- und Longevity-Kuren', kond='retreat', w=W_GAST,
 gebiet='Region', gebiet_name='Region', bereich='Retreat', frei='freien Plätzen der Vorsaison',
 titel='Längere Aufenthalte, neue Gäste aus der Stadt – diskret und ohne Werbung.',
 unter=('Lunora bringt Ihnen die zahlungskräftigsten Mitglieder: Onyx und Noir. Persönlich empfohlen – '
        'und genau dann, wenn sie bereit für eine Veränderung sind.'),
 schmerz=['Neue Gäste zu finden ist teuer – und Werbung passt nicht zu Ihrem Haus.',
          'Die Vorsaison bleibt schwach.',
          'Nach der Kur verlieren Gäste den Faden – und kommen nicht wieder.'],
 motor1=('Ihre Stammgäste bleiben länger',
         'Die Noir-Concierge schlägt ihnen längere Aufenthalte vor – mit einem Bonus, den Sie bestimmen.'),
 motor2=('Neue Gäste kommen über Punkte',
         'Onyx- und Noir-Mitglieder lernen Sie über eine Kurzauszeit mit Upgrade kennen – und buchen danach das volle Programm.'),
 args=[
  ('Sie zahlen nur für Ergebnisse', '0 € Fixkosten, monatlich kündbar. Provision nur auf den Aufenthalt neuer Gäste: 12 % im ersten Jahr, danach 3 %.'),
  ('Persönliche Empfehlung', 'Die Noir-Concierge empfiehlt Ihr Haus im richtigen Moment – per WhatsApp, persönlich, diskret.'),
  ('Bonus statt Rabatt', 'Seezimmer, Spa-Abend, Late-Checkout statt Nachlass. Ihr Kurpreis bleibt. Eingelöste Punkte schreibt Lunora Ihnen gut.'),
  ('Nur Onyx und Noir', 'Ihr Profil ist für alle anderen unsichtbar. Keine Masse, keine Preisvergleiche.'),
  ('Ärztliches bleibt unberührt', 'Auf ärztliche Leistungen: keine Provision, keine Punkte, keine Rabatte.'),
  ('Handverlesen', 'Wir arbeiten nur mit ausgewählten Häusern, die zu unseren Mitgliedern und zu Lunora passen.'),
 ],
 bonus_rabatt=(('Kur −10 %', 'Der Gast vergleicht Preise und wartet auf das nächste Angebot.'),
               ('Kur + Upgrade ins Seezimmer und Spa-Abend', 'Der Gast bleibt bei Ihrem Preis – und fühlt sich als besonderer Gast.')),
 einwaende=[('„Unsere Gäste wollen Diskretion.“', 'Ihr Profil sehen nur Onyx und Noir. Keine öffentliche Werbung.'),
            ('„Ärztliches darf nicht rabattiert werden.“', 'Wird es nicht. Punkte und Bonus gelten nur für den Aufenthalt.')],
 bild1='Klare, helle Retreat-Architektur am See, Morgennebel, Teetasse auf Holz.',
),
# ===================================================================== 08 DAY-SPA
dict(
 nr='08', slug='Day_Spa_Thermen', name='Day-Spa & Thermen', fuer='Day-Spas, Hammams und Thermen', kond='studio', w=W_GAST,
 gebiet='Bezirk', gebiet_name='Bezirk', bereich='Day-Spa', frei='ruhigen Wochentagen',
 titel='Volle Wochentage. Zehnerkarten statt Einzeltickets. Ihr Preis bleibt.',
 unter=('Lunora füllt Ihre ruhigen Zeiten mit Gästen, die regelmäßig in Wellness investieren. Einrichtung in 15 Minuten, '
        'ein Scan dauert 30 Sekunden.'),
 schmerz=['Am Wochenende ist es voll, Dienstag bis Donnerstag fast leer.',
          'Stammgäste kaufen Einzeltickets – und kommen, wenn sie gerade daran denken.',
          'Aktionspreise holen Gäste, die nur zur Aktion kommen.'],
 motor1=('Ihre Stammgäste kommen öfter',
         'Lunora zeigt ihnen, wann die Zehnerkarte zur nächsten Stufe führt. Aus Einzeltickets werden Karten, aus Wochenend-Gästen Mittwochs-Gäste.'),
 motor2=('Neue Gäste kommen über Punkte',
         'Mitglieder von Pilates- und Kosmetik-Partnern lösen Punkte bei Ihnen ein – Massage-Upgrade an ruhigen Tagen – und kommen wieder.'),
 args=_args(W_GAST, 'Bezirk', 'Massage 60 statt 30 Minuten, Peeling-Ritual', 'Day-Spas',
            ('Pakete mit anderen Partnern', 'Neujahrs-Reset, Glow-Wochenende, Ball-Ready: Ihr Spa wird Teil der Lunora-Pakete – andere Partner schicken Ihnen Gäste.')),
 bonus_rabatt=(('Day-Spa-Ticket 69 € statt 89 €', 'Der Gast merkt sich 69 € und kommt nur noch zur Aktion.'),
               ('Day-Spa-Ticket 89 € + Massage 60 statt 30 Min.', 'Der Gast merkt sich 89 € – und bucht ab jetzt die lange Massage.')),
 einwaende=[('„Unter der Woche kommt ohnehin niemand.“', 'Doch: Mitglieder in Karenz, im Homeoffice, mit freien Tagen. Lunora zeigt ihnen Ihre ruhigen Zeiten.'),
            ('„Zehnerkarten haben wir schon.“', 'Lunora sorgt dafür, dass sie öfter gekauft werden – im richtigen Moment.')],
 bild1='Dampfbad mit Lichtstrahl, Marmor, Handtücher, Ruhe.',
),
# ===================================================================== 09 GENUSS
dict(
 nr='09', slug='Genuss_Weingueter', name='Genuss: Weingüter & Manufakturen', fuer='Weingüter, Manufakturen und Genuss-Betriebe', kond='studio', w=W_KUNDE,
 gebiet='Region', gebiet_name='Region', bereich='Weingut', frei='ruhigen Wochentagen',
 titel='Die Kiste statt der Flasche – und neue Stammkunden aus der Stadt.',
 unter=('Lunora bringt Ihnen Menschen, die gern für Qualität zahlen. Sie lösen Punkte für ein Erlebnis bei Ihnen ein – '
        'und kaufen danach ein.'),
 schmerz=['Unter der Woche kommt kaum jemand – obwohl die Stadt nah ist.',
          'Stammkunden kaufen ein paar Flaschen, zweimal im Jahr.',
          'Rabatte machen Ihren Wein billiger, nicht begehrter.'],
 motor1=('Ihre Stammkunden kaufen mehr',
         'Lunora zeigt ihnen, wann die ganze Kiste zur nächsten Stufe führt. Aus sechs Flaschen werden zwölf, aus Einzelkäufen ein Abo.'),
 motor2=('Neue Kunden kommen über Punkte',
         'Mitglieder aus der Stadt lösen Punkte für ein Erlebnis bei Ihnen ein – Kellerführung statt Standard-Verkostung – und kaufen danach ein.'),
 args=_args(W_KUNDE, 'Region', 'Kellerführung statt Standard-Verkostung, Magnum ab 12 Flaschen', 'Weingüter',
            ('Genuss-Pakete mit Hotels', 'Verkostung, Spa und Nacht im Weingartenhotel als fertiges Paket – das senkt die Hürde für den Ausflug.')),
 bonus_rabatt=(('Alle Weine −15 %', 'Der Gast merkt sich den Aktionspreis – und kauft nur noch dann.'),
               ('Ab 12 Flaschen eine Magnum gratis (Wert 48 €)', 'Der Gast bleibt bei Ihrem Preis – und kauft eher 12 als 6.')),
 einwaende=[('„Wir sind kein Beauty-Betrieb.“', 'Eben. Ihre Gäste sind Menschen, die sich Genuss leisten – Lunora bringt sie aus der Stadt zu Ihnen.'),
            ('„Verkostungen machen wir ohnehin.“', 'Lunora bringt die Gäste dazu – unter der Woche und mit Anlass.')],
 bild1='Weingarten in der Südsteiermark am späten Nachmittag, zwei Gläser auf einem Holzfass.',
),
]
