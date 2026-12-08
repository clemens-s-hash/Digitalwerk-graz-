# Lunora – Broschüren-Skripte je Nische (Entwurf v1, 8. Dezember 2026)
# Seite 1–2: Vorteile · Seite 3: Fallbeispiel als Comic (comic.py) · Seite 4: Was das für Sie bedeutet
# [eckige Klammern] = Platzhalter, vor dem Einsatz mit echten Werten füllen.
# Alle Zahlen in Fallbeispielen sind Beispielwerte.

GRUNDLAGE = {
    'claim': 'Lunora – die besten Adressen. Überall Stammgast.',
    'club': 'Lunora ist der Club der besten Beauty-, Wellness- und Gesundheitsadressen Österreichs – handverlesen.',
    'abschluss': ('Im besten Fall gewinnen Sie neue Stammgäste und zahlen nur für diese. '
                  'Im schlechtesten Fall kommt niemand – und Sie haben nichts bezahlt.'),
}

# --------------------------------------------------------------------------------------
# Gemeinsame Bausteine Seite 2
# --------------------------------------------------------------------------------------
SO_GEHTS = [
    ('Bezahlen', 'Das Mitglied zahlt bei Ihnen ganz normal – Ihre Kassa, Ihre Preise.'),
    ('Scannen', 'Ihr Team scannt den Lunora-Code mit Handy oder Tablet. Dauert 30 Sekunden.'),
    ('Sammeln', 'Das Mitglied bekommt Punkte und steigt in der Stufe: Sand, Travertin, Marmor, Onyx.'),
    ('Einlösen', 'Punkte werden bei Partnern eingelöst – für einen Bonus, den jeder Partner selbst festlegt.'),
]
SO_GEHTS_ARZT = [
    ('Freigeben', 'Ihre Assistenz gibt einen freien Termin mit einem Klick frei.'),
    ('Auswählen', 'Sie bestimmen, wer ihn sieht: z. B. nur Mitglieder ab Onyx.'),
    ('Buchen', 'Das Mitglied bucht direkt bei Ihnen. Sie sehen Vorname und Stufe – nie Beträge.'),
    ('Fertig', 'Sie zahlen eine feste Monatsgebühr. Keine Provision, keine Rabatte.'),
]

KOND_STUDIO = [
    ('Fixkosten & Einrichtung', 'keine – wir richten alles in 15 Minuten bei Ihnen ein'),
    ('Laufzeit', 'monatlich kündbar'),
    ('Ihre Stammgäste', '0 %, bis wir Ihnen 10 neue Gäste gebracht haben – danach 3 %'),
    ('Neue Gäste über Lunora', '12 %, nur in den ersten 12 Monaten – danach 3 %'),
    ('Kund:innen von vor Lunora', 'nie 12 % – egal, wo sie sich angemeldet haben'),
    ('Netzwerk-Provision', '+2 % für Sie, wenn Ihre Kund:innen bei anderen Partnern neu buchen'),
    ('Eingelöste Punkte', 'schreibt Lunora Ihnen gut – 1 Punkt = 1 Cent'),
]
KOND_HOTEL = [
    ('Fixkosten & Einrichtung', 'keine – wir richten alles in 15 Minuten bei Ihnen ein'),
    ('Laufzeit', 'monatlich kündbar'),
    ('Ihre Stammgäste', '0 %, bis wir Ihnen 10 neue Gäste gebracht haben – danach 3 %'),
    ('Neue Gäste über Lunora', '12 %, nur 12 Monate lang – danach 3 %. Buchung direkt bei Ihnen.'),
    ('Zum Vergleich', 'Buchungsportale: rund 15 % – bei jeder Buchung, ohne Ende'),
    ('Netzwerk-Provision', '+2 % für Sie, wenn Ihre Gäste bei anderen Partnern neu buchen'),
    ('Eingelöste Punkte', 'schreibt Lunora Ihnen gut – 1 Punkt = 1 Cent'),
]
KOND_ARZT = [
    ('Kosten', 'feste Monatsgebühr [ ] € – sonst nichts'),
    ('Provision', 'keine – auch keine Netzwerk-Provision (Ärztegesetz)'),
    ('Rabatte & Aktionen', 'keine – Ihre Honorare bleiben unberührt'),
    ('Sichtbarkeit', 'nur für die Stufen, die Sie wählen (z. B. Onyx und Noir)'),
    ('Einrichtung', 'gratis – Profil, Fotos, Leistungen richten wir ein'),
    ('Laufzeit', 'monatlich kündbar'),
    ('Daten', 'Sie sehen Vorname und Stufe – nur mit Zustimmung, nie Beträge'),
]
KOND_RETREAT = [
    ('Fixkosten & Einrichtung', 'keine – wir richten alles ein'),
    ('Laufzeit', 'monatlich kündbar'),
    ('Aufenthalt (Hotelanteil)', '12 % für neue Gäste, nur 12 Monate – danach 3 %'),
    ('Ihre Stammgäste', '0 %, bis wir 10 neue Gäste gebracht haben – danach 3 %'),
    ('Ärztliche Leistungen', 'keine Provision – auf Wunsch feste Pauschale [vor Start rechtlich prüfen]'),
    ('Eingelöste Punkte', 'schreibt Lunora Ihnen gut – 1 Punkt = 1 Cent'),
]

GARANTIEN = [
    ('Erst-liefern-dann-kassieren-Garantie', '0 % auf Ihre Stammgäste, bis wir Ihnen 10 neue Gäste gebracht haben.'),
    ('Bestandskunden-Schutz', 'Wer schon vor Lunora bei Ihnen war, kostet nie die Neukunden-Provision.'),
    ('Wohlfühl-Garantie', 'War ein erster Besuch nicht gut, bekommt das Mitglied 10 € Guthaben – von Lunora, nicht von Ihnen.'),
    ('Gäste-Garantie (optional)', 'Marketing-Pool 350 €/Monat: [10] neue Gäste in 60 Tagen – sonst nächster Monat gratis.'),
]
GARANTIEN_ARZT = [
    ('Diskretions-Versprechen', 'Ihr Profil ist nicht öffentlich. Es sehen nur die Stufen, die Sie wählen.'),
    ('Monatlich kündbar', 'Kein Vertrag mit Laufzeit. Wenn es nichts bringt, hören Sie einfach auf.'),
    ('Keine Rabatt-Logik', 'Lunora bewirbt bei Ärzt:innen nie Preise oder Nachlässe.'),
    ('Mitgestalten', 'Die ersten Praxen bestimmen mit, wie der Ärzte-Bereich aussieht.'),
]

GRUENDUNG = ('25 Partner je Stadt, höchstens 3 pro Bereich und Bezirk. '
             'Gründungspartner behalten ihre Konditionen für immer, bekommen die Plakette „Handverlesen von Lunora“, '
             'bevorzugte Platzierung und den ersten Creator-Besuch mit Video gratis. '
             'In [Bezirk] sind für [Bereich] noch [X] von 3 Plätzen frei.')

# --------------------------------------------------------------------------------------
# Die Nischen
# --------------------------------------------------------------------------------------
NISCHEN = [
# ===================================================================== 01 FRISEUR
{
 'nr': '01', 'slug': 'Friseur', 'name': 'Friseur', 'fuer': 'Für Friseursalons', 'kond': 'studio',
 'titel': 'Neue Stammkundinnen, die den vollen Preis zahlen.',
 'unter': ('Lunora bringt Ihnen Kundinnen, die regelmäßig für Beauty und Wellness zahlen – '
           'und Sie zahlen nur, wenn sie wirklich bei Ihnen waren.'),
 'bild1': 'Salon-Atmosphäre: Kundin im Spiegel nach dem Färben, Lunora-Karte im Wallet am Handy daneben.',
 'top': ('Stammkundinnen statt Schnäppchenjägerinnen',
         'Rabattportale bringen Gäste, die beim nächsten Rabatt weiterziehen. Lunora belohnt das Wiederkommen: '
         'Kommt eine neue Kundin innerhalb von 60 Tagen ein zweites Mal, bekommt sie 10 % in Punkten zurück – '
         'bezahlt von Lunora, nicht von Ihnen. Und an ihrer Stufe sehen Sie schon bei der Anfrage, '
         'wie viel sie regelmäßig in sich investiert.'),
 'args': [
  ('Erst liefern, dann kassieren', 'Keine Fixkosten, keine Einrichtungsgebühr, monatlich kündbar. Auf Ihre Stammkundinnen zahlen Sie 0 %, bis wir Ihnen 10 neue gebracht haben.'),
  ('Ihre Stammkundinnen sind geschützt', 'Wer schon vor Lunora bei Ihnen war, kostet nie die Neukunden-Provision – egal, wo sie sich anmeldet.'),
  ('Sie verdienen mit, wenn sie woanders bucht', 'Meldet sich eine Kundin über Ihren QR-Code an, bekommen Sie 2 % von allem, was sie als neue Kundin bei anderen Partnern ausgibt – Hotel, Kosmetik, Day-Spa.'),
  ('Bonus statt Rabatt', 'Ihr Preis bleibt Ihr Preis. Sie bestimmen selbst, welchen Bonus es für Punkte gibt – etwa Pflege-Treatment oder Kopfmassage – und wie viele Punkte er kostet.'),
  ('Ein Treueprogramm, das Sie nicht bauen müssen', 'Punkte, Stufen und Karte im Wallet gibt es fertig. Kundinnen kommen öfter, weil jeder Termin sie der nächsten Stufe näher bringt.'),
  ('Leere Termine füllen', 'Freie Slots am Dienstagvormittag geben Sie als Last-Minute-Termin frei – zuerst für Seide- und Onyx-Mitglieder.'),
  ('Kein Aufwand', 'Wir richten alles in 15 Minuten vor Ort ein. Ihr Team scannt nur einen Code – 30 Sekunden pro Kundin.'),
  ('Exklusiv in Ihrem Bezirk', 'Höchstens 3 Salons pro Bezirk. Ihre Konkurrenz ums Eck ist nicht automatisch dabei.'),
 ],
 'bonus_rabatt': (('Balayage 196 € statt 245 € (−20 %)', 'Die Kundin merkt sich 196 €. Beim nächsten Mal wirken 245 € teuer.'),
                  ('Balayage 245 € + Pflege-Treatment gratis (Wert 35 €)', 'Die Kundin merkt sich 245 € – und lernt Ihre Pflege kennen.')),
 'bild2': 'Ablauf in 4 Icons (Bezahlen, Scannen, Sammeln, Einlösen) und die vier Stufen-Steine Sand, Travertin, Marmor, Onyx.',
 'fall': {
  'titel': 'Die neue Kundin, die geblieben ist',
  'personen': 'Julia, 34, Marketingleiterin, neu in Graz · Stufe Marmor  |  Ihr Salon: Coloristen-Salon in Graz-Geidorf',
  'ausgang': ('Dienstag- und Mittwochvormittag hat Ihr Salon Lücken. Instagram-Werbung bringt Klicks, '
              'aber kaum Kundinnen, die ein zweites Mal kommen.'),
  'ergebnis': [
   ('Umsatz mit Julia in 12 Monaten', '1.715 €'),
   ('Provision 12 % (nur im 1. Jahr)', '205,80 €'),
   ('Ihr Upgrade beim ersten Besuch', 'ca. 6 €'),
   ('Ab dem 2. Jahr', '3 % statt 12 %'),
   ('Ohne Lunora', 'leerer Mittwochvormittag'),
  ],
  'ergebnis_text': 'Sie haben nur gezahlt, weil Julia wirklich gekommen ist – keine Werbekosten vorab, kein Rabatt, kein Risiko.',
  'warum': [
   ('Ein Höhepunkt beim ersten Besuch', 'Menschen erinnern sich an den besten Moment eines Erlebnisses. Das Upgrade macht den ersten Termin besonders – genau dann entscheidet sich, ob jemand wiederkommt.'),
   ('Das Ziel vor Augen', 'Julia sieht in der App, wie nah sie der nächsten Stufe ist. Je näher ein Ziel, desto mehr strengen wir uns an. Deshalb kommt sie öfter.'),
   ('Der Preis bleibt im Kopf', 'Weil es einen Bonus statt Rabatt gab, ist 245 € für Julia der normale Preis – auch beim siebten Besuch.'),
   ('Weniger Risiko beim ersten Mal', 'Handverlesene Auswahl, echte Bewertungen und die Wohlfühl-Garantie machen es leicht, einen neuen Salon zu probieren.'),
  ],
  'angebot': [
   ('Willkommens-Upgrade', 'Pflege-Treatment, Kopfmassage oder Glossing beim ersten Besuch'),
   ('Bonus für Punkte', 'z. B. Event-Styling gratis zu jedem Farbtermin – für [1.500] Punkte'),
   ('Vorteil nach Stufe', 'z. B. Onyx: Termin innerhalb von 72 Stunden'),
  ],
 },
},
# ===================================================================== 02 BEAUTY
{
 'nr': '02', 'slug': 'Beauty_Kosmetik', 'name': 'Beauty & Kosmetik', 'fuer': 'Für Kosmetik-, Nagel-, Lash- und Brow-Studios', 'kond': 'studio',
 'titel': 'Volle Kalender – auch am Dienstagnachmittag.',
 'unter': ('Lunora füllt Ihre freien Termine mit Kundinnen, die gern und regelmäßig in ihre Haut investieren – '
           'und Sie zahlen nur, wenn sie wirklich bei Ihnen waren.'),
 'bild1': 'Ruhiger Behandlungsraum, warmes Licht, Kundin unter der LED-Maske.',
 'top': ('Freie Termine in Minuten füllen – mit den richtigen Kundinnen',
         'Sagt jemand ab, stellen Sie den Termin in Lunora ein. Lunora zeigt ihn sofort passenden Mitgliedern in Ihrer Nähe – '
         'Seide- und Onyx-Mitgliedern zuerst. Sie bestimmen, ab welcher Stufe er sichtbar ist und ob es einen Bonus dazu gibt. '
         'So wird aus einer Absage ein voll bezahlter Termin mit einer neuen Stammkundin.'),
 'args': [
  ('Aus der ersten Behandlung wird die zweite', 'Kommt eine neue Kundin innerhalb von 60 Tagen wieder, bekommt sie 10 % in Punkten zurück – bezahlt von Lunora. Genau beim zweiten Besuch verlieren Studios sonst die meisten Kundinnen.'),
  ('Erst liefern, dann kassieren', 'Keine Fixkosten, keine Einrichtungsgebühr, monatlich kündbar. 0 % auf Ihre Stammkundinnen, bis wir Ihnen 10 neue gebracht haben.'),
  ('Ihre Stammkundinnen sind geschützt', 'Wer schon vor Lunora bei Ihnen war, kostet nie die Neukunden-Provision.'),
  ('Sie verdienen mit', 'Kundinnen, die sich über Ihren QR-Code anmelden, bringen Ihnen 2 % von dem, was sie als neue Kundin bei anderen Partnern ausgeben.'),
  ('Bonus statt Rabatt', 'Sie bestimmen selbst, welchen Bonus es gibt – LED-Maske, Augenbrauen-Styling, Hand-Ritual – und wie viele Punkte er kostet. Ihr Preis bleibt.'),
  ('Patientinnen aus der Ästhetik', 'Praxen im Lunora-Netz empfehlen Pflege-Partner für die Zeit nach der Behandlung. Das sind Kundinnen mit hohem Budget.'),
  ('Kein Aufwand', 'Einrichtung in 15 Minuten vor Ort. An der Kassa dauert ein Scan 30 Sekunden.'),
  ('Exklusiv in Ihrem Bezirk', 'Höchstens 3 Studios pro Bereich und Bezirk. Nur Premium-Adressen – auch bei Nägeln und Lashes.'),
 ],
 'bonus_rabatt': (('Hydrafacial 112 € statt 140 € (−20 %)', 'Die Kundin merkt sich 112 € und wartet auf die nächste Aktion.'),
                  ('Hydrafacial 140 € + LED-Maske gratis (Wert 30 €)', 'Die Kundin merkt sich 140 € – und will die LED-Maske wieder.')),
 'bild2': 'Ablauf in 4 Icons und die vier Stufen-Steine; daneben ein Push „Heute 15:30 frei – nur für Marmor“.',
 'fall': {
  'titel': 'Die Absage um 13:40',
  'personen': 'Anna, 31, Juristin, arbeitet zwei Straßen weiter · Stufe Marmor  |  Ihr Studio: Kosmetikstudio in Wien 1070',
  'ausgang': ('Dienstag, 13:40: Eine Kundin sagt ihr Hydrafacial um 15:30 ab. Normalerweise bleibt dieser Termin leer – '
              'oder Sie posten eine Story und hoffen.'),
  'ergebnis': [
   ('Termin ohne Lunora', '0 €'),
   ('Termin mit Lunora', '140 € + 65 € Serum'),
   ('Provision 12 % (neue Kundin)', '24,60 €'),
   ('Ihr Bonus (LED-Maske, 15 Min.)', 'Strom und Zeit'),
   ('Annas Wert im ersten Jahr', 'ca. 1.700 € bei 10 Besuchen'),
  ],
  'ergebnis_text': 'Aus einer Absage wurde eine Stammkundin. Ohne Werbung, ohne Rabatt – und bezahlt haben Sie nur, weil Anna wirklich da war.',
  'warum': [
   ('Knappheit und ein klarer Zeitpunkt', '„Heute, 1 Termin frei“ verlangt eine schnelle Entscheidung. Echte Knappheit bewegt mehr als jeder Rabatt.'),
   ('„Nur für dich sichtbar“', 'Exklusiver Zugang fühlt sich wie ein Privileg an – Anna fühlt sich ausgewählt, nicht beworben.'),
   ('Bequemlichkeit gewinnt', 'Zwei Straßen weiter, sofort buchbar: Je kleiner der Aufwand, desto eher handeln wir.'),
   ('Die nächste Buchung gleich mitnehmen', 'Wer sich an der Kassa auf einen Termin festlegt, kommt mit hoher Wahrscheinlichkeit wieder. Der 10-%-Bonus gibt den Anstoß.'),
  ],
  'angebot': [
   ('Willkommens-Upgrade', 'LED-Maske, Augenbrauen-Styling, Hand-Ritual oder 10 Minuten extra'),
   ('Bonus für Punkte', 'z. B. Peeling-Upgrade zu jeder Gesichtsbehandlung – für [1.000] Punkte'),
   ('Last-Minute-Regeln', 'Sie wählen Stufe, Umkreis und ob es einen Bonus dazu gibt'),
  ],
 },
},
# ===================================================================== 03 PILATES
{
 'nr': '03', 'slug': 'Pilates_Yoga', 'name': 'Pilates & Yoga', 'fuer': 'Für Pilates-, Reformer- und Yoga-Studios', 'kond': 'studio',
 'titel': 'Ihre Kundinnen kommen öfter – und bringen Ihnen Geld, wenn sie verreisen.',
 'unter': ('Mit Lunora wird jede Stunde in Ihrem Studio zu einem Schritt Richtung Hotelwochenende oder Spa-Tag. '
           'Das hält Kundinnen bei der Stange – und Sie verdienen mit, wenn sie die Punkte woanders einlösen.'),
 'bild1': 'Helles Reformer-Studio am Morgen, Kundin auf dem Reformer, Sonnenlicht durch große Fenster.',
 'top': ('Jede Stunde bringt Ihre Kundin einem großen Ziel näher',
         'Das größte Problem von Studios ist nicht die erste Stunde, sondern die zwanzigste. Mit Lunora sammelt Ihre Kundin '
         'mit jeder Stunde Punkte und steigt in der Stufe. Einlösen kann sie die Punkte bei Hotels, Resorts und Spas im ganzen Land. '
         'So hat jede Woche bei Ihnen ein Ziel. Und weil sie sich über Ihren QR-Code angemeldet hat, bekommen Sie 2 % von dem, '
         'was sie dort ausgibt.'),
 'args': [
  ('Weniger Pausen, weniger Kündigungen', 'Die App zeigt: „Noch 2 Stunden bis Marmor.“ Wer ein Ziel vor Augen hat, lässt keine Woche aus.'),
  ('Sie verdienen mit – automatisch', 'Netzwerk-Provision: 2 % von allem, was Ihre angemeldeten Kundinnen als neue Gäste bei anderen Partnern ausgeben. Ein Hotelwochenende Ihrer Kundin bringt Ihnen Geld.'),
  ('Neue Kundinnen aus dem Beauty-Netz', 'Wer regelmäßig zur Kosmetik und zum Friseur geht, ist fast immer auch Ihre Zielgruppe. Lunora zeigt Ihr Studio genau diesen Frauen.'),
  ('Erst liefern, dann kassieren', 'Keine Fixkosten, monatlich kündbar. 0 % auf Ihre Stammkundinnen, bis wir Ihnen 10 neue gebracht haben. Blöcke und Abos werden einfach beim Kauf gescannt.'),
  ('Ihre Stammkundinnen sind geschützt', 'Wer schon vor Lunora bei Ihnen trainiert hat, kostet nie die Neukunden-Provision.'),
  ('Bonus statt Rabatt', 'Ihr Block-Preis bleibt. Sie bestimmen den Bonus – z. B. 15 Minuten Privat-Session oder Grip-Socken – und wie viele Punkte er kostet.'),
  ('Randzeiten füllen', 'Leere Plätze um 6:30 oder 13:00 geben Sie gezielt frei – zuerst für Seide-Mitglieder.'),
  ('Exklusiv in Ihrem Bezirk', 'Höchstens 3 Studios pro Bezirk. 15 Minuten Einrichtung, 30 Sekunden pro Scan.'),
 ],
 'bonus_rabatt': (('10er-Block 250 € statt 300 €', 'Die Kundin merkt sich 250 € und wartet auf die nächste Aktion.'),
                  ('10er-Block 300 € + Privat-Session 30 Minuten gratis (Wert 45 €)', 'Die Kundin merkt sich 300 € – und erlebt Ihre beste Trainerin.')),
 'bild2': 'Ablauf in 4 Icons; Fortschrittsbalken „Noch 2 Stunden bis Marmor“; Netzwerk-Grafik Studio → Hotel → 2 % zurück.',
 'fall': {
  'titel': 'Lena, ihr Reformer – und ein Wochenende in Wien',
  'personen': 'Lena, 29, Architektin aus Graz, 2× pro Woche Reformer · Stufe Marmor  |  Ihr Studio: Reformer-Studio in Graz',
  'ausgang': ('Lena trainiert gern bei Ihnen. Aber wie viele Kundinnen macht sie im Sommer und vor Weihnachten Pause – '
              'und manchmal kommt sie danach nicht mehr wieder.'),
  'ergebnis': [
   ('Lenas Stunden pro Monat', '8 statt vorher 5–6'),
   ('Mehrumsatz bei Ihnen (Mai–Dez.)', 'ca. [600] €'),
   ('Ihre Netzwerk-Provision vom Hotel', '2 % von 640 € = 12,80 €'),
   ('Ihre Kosten für Lenas Bonus', '0 € – den gab das Hotel'),
   ('Ihre Provision auf Lenas Stunden', '0 %, bis 10 neue Gäste da sind – danach 3 %'),
  ],
  'ergebnis_text': 'Lena trainiert öfter, bleibt länger und hat einen Grund, Ihnen treu zu sein. Ihre Preise blieben unberührt – und Sie haben an ihrem Wochenende in Wien sogar mitverdient.',
  'warum': [
   ('Das Ziel zieht', 'Je näher ein Ziel, desto mehr strengen wir uns an. Die nächste Stufe und das Hotelwochenende machen aus „heute keine Lust“ ein „nur noch zwei Stunden“.'),
   ('Punkte fühlen sich wie Geschenk-Geld an', 'Geld, das sich „geschenkt“ anfühlt, geben Menschen lieber für Genuss aus als für Alltag. Darum löst Lena ihre Punkte für ein Luxus-Erlebnis ein – nicht als Rabatt bei Ihnen.'),
   ('Gewohnheit durch Belohnung', 'Studio, Scan, Punkte: Jede Stunde endet mit einer kleinen Belohnung. So wird Training zur Gewohnheit.'),
   ('Verlust tut mehr weh als Gewinn', 'Wer Marmor erreicht hat, will die Stufe nicht wieder verlieren. Das hält Lena auch im Sommer im Studio.'),
  ],
  'angebot': [
   ('Willkommens-Upgrade', 'Grip-Socken, 15 Minuten Privat-Korrektur oder ein Smoothie nach der Stunde'),
   ('Bonus für Punkte', 'z. B. Privat-Session 30 Minuten – für [2.000] Punkte'),
   ('Umgekehrt', 'Hotelgäste in Ihrer Nähe sehen Ihr Studio beim Check-in – mit Ihrem Willkommens-Upgrade'),
  ],
 },
},
# ===================================================================== 04 ÄSTHETIK / ÄRZTE
{
 'nr': '04', 'slug': 'Aesthetik_Aerzte', 'name': 'Ästhetik & Privatärzt:innen', 'fuer': 'Für Privatpraxen und Kliniken: Ästhetik, Haut, Vorsorge', 'kond': 'arzt',
 'titel': 'Ihre freien Termine – für Patientinnen, die Sie sich wünschen.',
 'unter': ('Lunora macht Ihre Praxis diskret sichtbar – nur für Mitglieder mit hoher Stufe. '
           'So füllen Sie Lücken im Kalender mit Selbstzahlerinnen statt mit Zufall.'),
 'bild1': 'Ruhige, hochwertige Ordination: Empfang mit Marmor, Blumen, keine Patient:innen im Bild.',
 'top': ('Diskret sichtbar – nur für die Stufen, die Sie wählen',
         'Auch gefragte Praxen haben jede Woche Lücken: Absagen, Verschiebungen, Termine, die an Zufallspatient:innen gehen. '
         'Bei Lunora geben Sie genau diese freien Termine frei – sichtbar nur für Mitglieder ab Onyx oder Noir. '
         'Die Stufe zeigt, dass jemand regelmäßig und viel in Beauty, Wellness und Gesundheit investiert. '
         'Ganz ohne öffentliche Werbung, ohne Rabatte und ohne Provision.'),
 'args': [
  ('Lücken füllen statt Lückenfüller', 'Abgesagte Termine gehen nicht an den, der zufällig anruft, sondern an Selbstzahlerinnen, die Sie sich aussuchen.'),
  ('Die Stufe als Signal', 'Onyx erreicht nur, wer über Monate viel bei Premium-Adressen ausgibt. Ein glaubwürdigeres Signal gibt es nicht – und Sie sehen trotzdem nie Beträge.'),
  ('Berufsrechtlich sauber', 'Sachliches Profil statt Werbung. Feste Monatsgebühr statt Provision pro Patient:in. Keine Werbung für verschreibungspflichtige Mittel.'),
  ('Wunschpatientinnen, die Sie schon kennen', 'Viele Mitglieder kennen Ihren Namen aus dem Freundeskreis – und haben nie einen Termin bekommen. Lunora bringt sie im richtigen Moment zu Ihnen.'),
  ('Nachsorge im Netz', 'Nach der Behandlung empfehlen Sie Pflege-Partner aus dem Netz. Ihre Patientin ist gut versorgt – und bleibt bei Ihnen als medizinische Adresse.'),
  ('Kein Aufwand', 'Profil, Fotos und Leistungen richten wir ein. Ihre Assistenz gibt freie Termine mit einem Klick frei.'),
  ('Exklusiv', 'In der Gründungsphase höchstens [2] Praxen pro Fachrichtung und Stadt.'),
  ('Mitgestalten', 'Die ersten Praxen bestimmen mit, wie der Ärzte-Bereich von Lunora aussieht – und behalten ihre Konditionen für immer.'),
 ],
 'bonus_rabatt': None,
 'bild2': 'Ablauf in 4 Icons (Freigeben, Auswählen, Buchen, Fertig); Onyx-Karte in Stein-Optik.',
 'fall': {
  'titel': 'Der freie Termin am Donnerstag',
  'personen': 'Sophie, 38, Unternehmerin · erreicht gerade Onyx  |  Ihre Praxis: Privatpraxis für Haut und Ästhetik, Wien 1010',
  'ausgang': ('Neue Patientinnen warten bei Ihnen vier Monate. Trotzdem bleiben jede Woche zwei, drei Termine durch Absagen frei – '
              'sie gehen an den, der gerade anruft, oder bleiben leer.'),
  'ergebnis': [
   ('Termin ohne Lunora', 'leer oder Zufall'),
   ('Termin mit Lunora', 'neue Selbstzahlerin mit Behandlungsplan'),
   ('Ihre Kosten für diese Patientin', '0 € extra – nur die feste Monatsgebühr'),
   ('Öffentliche Werbung', 'keine'),
   ('Rabatt', 'keiner'),
  ],
  'ergebnis_text': 'Ein Termin, der leer geblieben wäre, ging an eine Patientin, die Sie sich gewünscht hätten – diskret, ohne Werbung und ohne Provision.',
  'warum': [
   ('Der Freischalt-Moment', 'Der Zugang zu Ihrer Praxis ist eine Belohnung für Onyx. Was man sich verdient hat, schätzt man mehr als alles, was man geschenkt bekommt.'),
   ('Ein vorhandener Wunsch, eine Hürde weniger', 'Sophie wollte längst zu Ihnen. Lunora hat nur die Hürde entfernt: den Termin. Am stärksten wirkt, was einen bestehenden Wunsch sofort möglich macht.'),
   ('Echte Knappheit', '„1 Termin frei“ ist wahr – und genau deshalb entscheidet Sophie in zwei Minuten.'),
   ('Ein Signal, das nicht lügt', 'Onyx kann man nicht behaupten, man muss es erreichen. Für Sie ist das verlässlicher als jede Selbstauskunft.'),
  ],
  'angebot': [
   ('Freigabe nach Stufe', 'z. B. Erstberatungen nur für Onyx und Noir'),
   ('Zeitfenster', 'z. B. nur Termine, die in den nächsten 72 Stunden frei werden'),
   ('Nachsorge-Partner', 'Sie wählen Kosmetik- und Spa-Partner, die Sie Ihren Patientinnen empfehlen'),
  ],
  'hinweis': 'Beispiel bewusst ohne konkrete Behandlung: Für verschreibungspflichtige Mittel darf gegenüber Laien nicht geworben werden. Ärztliche Leistungen ohne Provision und ohne Punkte-Rabatt – vor dem Start rechtlich prüfen lassen.',
 },
},
# ===================================================================== 05 HOTELS
{
 'nr': '05', 'slug': 'Hotels', 'name': 'Hotels', 'fuer': 'Für Stadt- und Boutique-Hotels', 'kond': 'hotel',
 'titel': 'Ihre freien Zimmer – für Gäste, die zahlen können und wollen.',
 'unter': ('Lunora bringt Ihnen Gäste, die das ganze Jahr bei Premium-Adressen Punkte sammeln – '
           'und sie bei Ihnen einlösen. Sie zahlen nur, wenn jemand wirklich bei Ihnen war.'),
 'bild1': 'Hotelzimmer am Samstagmorgen: Bademantel, Frühstück am Fenster, Blick über die Stadt.',
 'top': ('Sie sehen, wer zahlen kann – bevor Sie zusagen',
         'Jedes Mitglied hat eine Stufe von Sand bis Onyx, je nachdem, wie viel es über Lunora ausgibt. '
         'Sie entscheiden, wem Sie freie Nächte geben, und können Ihr Angebot nur für hohe Stufen sichtbar machen. '
         'Ist Ihr Haus zu 85 % zum vollen Preis belegt, füllen Sie die letzten 15 % mit Gästen, die zahlen können – '
         'statt sie leer zu lassen oder billig herzugeben.'),
 'args': [
  ('Neue Gäste aus der Stadt', 'Menschen, die regelmäßig für Beauty und Wellness zahlen – ideal für Wochenenden außerhalb der Saison und Spa-Tage unter der Woche.'),
  ('Günstiger als Buchungsportale', '12 % nur für echte Neukunden und nur 12 Monate lang, danach 3 %. Der Gast bucht direkt bei Ihnen – die Beziehung gehört Ihnen.'),
  ('Bonus statt Rabatt', 'Ihr Zimmerpreis bleibt auf allen Kanälen gleich. Sie bestimmen den Bonus – Massage, Upgrade, Late-Checkout – und wie viele Punkte er kostet. Eingelöste Punkte schreibt Lunora Ihnen gut.'),
  ('Erst liefern, dann kassieren', 'Keine Fixkosten, keine Einrichtungsgebühr, monatlich kündbar. 0 % auf Stammgäste, bis wir 10 neue Gäste gebracht haben.'),
  ('Stammgäste sind geschützt', 'Wer schon vor Lunora bei Ihnen war, kostet nie 12 %. Wir gleichen Ihre Gästeliste zum Start verschlüsselt ab.'),
  ('Ihre Gäste verdienen Ihnen Geld', 'Gäste, die sich beim Check-in über Ihren QR-Code anmelden, bringen Ihnen 2 % von allem, was sie neu bei Partnern in der Stadt ausgeben.'),
  ('Ein Concierge-Service ohne Arbeit', 'Ihre Gäste sehen die besten Studios und Spas der Umgebung – mit Willkommens-Upgrade. Das wertet Ihr Haus auf.'),
  ('Exklusiv', 'Höchstens 3 Hotels pro Bezirk. 15 Minuten Einrichtung, 30 Sekunden pro Scan an der Rezeption.'),
 ],
 'bonus_rabatt': (('2 Nächte um 430 € statt 480 €', 'Der Gast merkt sich 430 €. Beim nächsten Mal wirken 480 € teuer.'),
                  ('2 Nächte um 480 € + Massage 50 Min. gratis (Wert 90 €)', 'Der Gast merkt sich 480 € – und lernt Ihr Spa kennen.')),
 'bild2': 'Ablauf in 4 Icons; Gegenüberstellung Rabatt vs. Bonus als zwei Preisschilder.',
 'fall': {
  'titel': 'Das Wochenende, das es ohne Lunora nicht gegeben hätte',
  'personen': 'Lena, 29, Architektin aus Graz, geht 2× pro Woche zum Reformer-Pilates · Stufe Marmor  |  Ihr Hotel: Boutique-Hotel mit Spa, Wien 1010',
  'ausgang': ('Unter der Woche ist Ihr Haus mit Geschäftsreisenden gut belegt. An manchen Wochenenden außerhalb der Saison '
              'bleiben 15 % der Zimmer frei – und Ihr Spa ist am Sonntagvormittag leer.'),
  'ergebnis': [
   ('Umsatz mit Lena', '640 €'),
   ('Provision 12 % (neuer Gast)', '−76,80 €'),
   ('Gutschrift für 2.500 eingelöste Punkte', '+25,00 €'),
   ('Ihre Kosten für die Massage (ruhige Zeit)', 'ca. −[35] €'),
   ('Kosten für den neuen Gast', 'ca. 87 € = 13,6 %'),
  ],
  'ergebnis_text': 'Weniger als beim Buchungsportal – und Lena gehört Ihnen: Sie bucht beim nächsten Mal direkt. Übrigens: Lenas Pilates-Studio in Graz bekommt 2 % von ihrem Wochenende. Genau deshalb erzählen Studios ihren Kundinnen von Lunora – und so kommen Gäste wie Lena zu Ihnen.',
  'warum': [
   ('Der Bonus gibt den Ausschlag', 'Lena wollte ohnehin nach Wien. Zwischen ähnlichen Hotels entscheidet oft ein kleines Extra. Die Gratis-Massage war dieses Extra.'),
   ('Punkte fühlen sich wie Geschenk-Geld an', 'Geld, das sich „geschenkt“ anfühlt, gibt man für Genuss aus. Deshalb lösen Mitglieder Punkte lieber für ein Hotelwochenende ein als für Alltägliches.'),
   ('Wer etwas geschenkt bekommt, gibt gern zurück', 'Nach der Gratis-Massage isst Lena im Hotelrestaurant und kauft im Spa-Shop ein.'),
   ('Ihr Preis bleibt im Kopf', '240 € pro Nacht ist für Lena der normale Preis – auch beim nächsten Besuch.'),
  ],
  'angebot': [
   ('Bonus', 'Massage, Zimmer-Upgrade, Late-Checkout, Spa-Zugang, Frühstück im Zimmer'),
   ('Punkte & Stufe', 'Sie bestimmen, wie viele Punkte der Bonus kostet und ab welcher Stufe er sichtbar ist'),
   ('Zeitraum', 'z. B. nur Wochenenden außerhalb der Saison oder nur So–Do'),
  ],
 },
},
# ===================================================================== 06 RESORTS
{
 'nr': '06', 'slug': 'Spa_Wellnessresorts', 'name': 'Spa- & Wellnessresorts', 'fuer': 'Für Spa- und Wellnessresorts in den Bergen und am See', 'kond': 'hotel',
 'titel': 'Die Nebensaison füllen – mit Gästen, die das ganze Jahr für Sie sammeln.',
 'unter': ('Mitglieder sammeln in der Stadt Punkte – beim Friseur, in der Kosmetik, beim Pilates. '
           'Das große Ziel, für das sie sammeln, ist ein Aufenthalt bei Ihnen.'),
 'bild1': 'Infinity-Pool im Herbst, Nebel über dem Tal, eine Person im Bademantel am Beckenrand.',
 'top': ('Gesammelt wird in der Stadt – eingelöst bei Ihnen',
         'Ihre zukünftigen Gäste geben jeden Monat Geld für Beauty und Wellness in Wien, Graz oder Salzburg aus. '
         'Mit Lunora wird jeder dieser Einkäufe zu einem Schritt in Richtung Auszeit bei Ihnen. '
         'Sie legen Kontingente für ruhige Zeiten fest – sichtbar nur für Marmor und Onyx. '
         'So füllen Sie die Nebensaison mit Gästen, die zahlen können, statt mit Rabatt-Jägern.'),
 'args': [
  ('Kontingente nur für hohe Stufen', 'Sie bestimmen, wie viele Zimmer, wann und für wen. Ein Zähler zeigt: „Noch 3 von 12 Zimmern.“'),
  ('Bonus statt Rabatt', 'Private-Spa-Ritual, Upgrade oder Late-Checkout statt Nachlass. Ihr Preis bleibt auf allen Kanälen gleich. Eingelöste Punkte schreibt Lunora Ihnen gut.'),
  ('Günstiger als Buchungsportale', '12 % nur für neue Gäste und nur 12 Monate lang, danach 3 %. Gebucht wird direkt bei Ihnen.'),
  ('Erst liefern, dann kassieren', 'Keine Fixkosten, monatlich kündbar. 0 % auf Stammgäste, bis wir 10 neue Gäste gebracht haben.'),
  ('Stammgäste sind geschützt', 'Wer schon vor Lunora bei Ihnen war, kostet nie 12 %.'),
  ('Ihre Gäste verdienen Ihnen Geld', 'Melden sich Ihre Gäste über Ihren QR-Code an, bekommen Sie 2 % von allem, was sie danach neu bei Partnern in der Stadt ausgeben – das ganze Jahr.'),
  ('Wiederkehr statt Einmal-Besuch', 'Wer im November kommt, bucht oft auch die Wintersaison – direkt bei Ihnen, als Stammgast.'),
  ('Exklusiv in Ihrer Region', 'Höchstens 3 Resorts pro Region in der Gründungsphase. Einrichtung in 15 Minuten.'),
 ],
 'bonus_rabatt': (('4 Nächte −15 %', 'Der Gast merkt sich den reduzierten Preis und bucht nur noch mit Aktion.'),
                  ('4 Nächte + Private-Spa-Ritual für zwei (Wert 180 €)', 'Der Gast merkt sich Ihren vollen Preis – und ein Erlebnis, von dem er erzählt.')),
 'bild2': 'Ablauf in 4 Icons; Landkarte: Punkte in Wien, Graz, Salzburg → Pfeile zu einem Resort in den Bergen.',
 'fall': {
  'titel': 'Vier Nächte im November',
  'personen': 'Clara, 41, Ärztin aus Wien, mit ihrem Mann Markus · Stufe Onyx  |  Ihr Resort: Spa-Resort in Tirol',
  'ausgang': ('Von Mitte Oktober bis Mitte Dezember stehen unter der Woche bis zu 40 % Ihrer Zimmer leer. '
              'Rabatte auf Portalen bringen Gäste, die nur mit Rabatt wiederkommen.'),
  'ergebnis': [
   ('Umsatz im November', '1.900 €'),
   ('Provision 12 % (neue Gäste)', '−228 €'),
   ('Gutschrift für 4.000 eingelöste Punkte', '+40 €'),
   ('Ihre Kosten für das Ritual (ruhige Zeit)', 'ca. −[50] €'),
   ('Folgebuchung Februar', '[3.200] € zum vollen Preis'),
  ],
  'ergebnis_text': 'Zimmer, die leer geblieben wären, wurden zum vollen Preis belegt – und aus einem Nebensaison-Gast wurde ein Gast für die Hauptsaison.',
  'warum': [
   ('Ein großes Ziel motiviert', 'Menschen sammeln lieber, wenn sie wissen, wofür. Ihr Resort ist das Ziel, auf das Clara das ganze Jahr hinarbeitet.'),
   ('Knappheit, die stimmt', '„Noch 3 von 12 Zimmern“ ist echt – und bringt die Entscheidung am selben Abend.'),
   ('Nebensaison wird Privileg', 'Nur Marmor und Onyx sehen das Angebot. So wird aus „billiger November“ ein „exklusiver November“.'),
   ('Ein Erlebnis bleibt', 'Ein Ritual für zwei erzählt man weiter. Einen Rabatt nicht.'),
  ],
  'angebot': [
   ('Bonus', 'Private-Spa-Ritual, Zimmer-Upgrade, Late-Checkout, Picknick am Berg'),
   ('Kontingent', 'Sie bestimmen Zimmer, Zeitraum, Stufe und Punkte'),
   ('Für Ihre Gäste', 'Seide- und Noir-Mitglieder bekommen auf Wunsch eigene Kontingente'),
  ],
 },
},
# ===================================================================== 07 MEDICAL RETREATS
{
 'nr': '07', 'slug': 'Medical_Retreats', 'name': 'Medical Retreats', 'fuer': 'Für Medical Retreats, Mayr- und Longevity-Kuren', 'kond': 'retreat',
 'titel': 'Ihre Kuren – für Menschen, die in ihre Gesundheit investieren.',
 'unter': ('Lunora bringt Ihnen die zahlungskräftigsten Mitglieder: Onyx und Noir. '
           'Persönlich empfohlen, diskret und genau dann, wenn sie bereit für eine Veränderung sind.'),
 'bild1': 'Klare, helle Retreat-Architektur am See, Morgennebel, Teetasse auf Holz.',
 'top': ('Die zahlungskräftigsten Mitglieder – gezielt',
         'Ihr Angebot sehen nur Mitglieder ab Onyx und Noir. Noir-Mitglieder zahlen rund 3.000 € im Jahr für ihre Mitgliedschaft '
         'und haben eine persönliche Concierge. Diese Concierge empfiehlt Ihr Haus, wenn es passt – '
         'die stärkste Form der Empfehlung, die es gibt.'),
 'args': [
  ('Nur Onyx und Noir', 'Ihr Profil ist für alle anderen unsichtbar. Keine Masse, keine Preisvergleiche.'),
  ('Persönliche Empfehlung', 'Die Noir-Concierge kennt ihre Mitglieder und empfiehlt Ihr Haus im richtigen Moment – per WhatsApp, in 15 Minuten.'),
  ('Exklusive Kontingente', 'Sie bestimmen Plätze und Zeiträume, z. B. „2 Plätze im März, nur für Noir“.'),
  ('Bonus statt Rabatt', 'Ein Private-Spa-Abend oder ein Late-Checkout statt Nachlass. Ihr Kurpreis bleibt Ihr Kurpreis.'),
  ('Das Ergebnis hält länger', 'Zurück in der Stadt empfiehlt Lunora Partner, die das Programm fortsetzen: Pilates, Kosmetik, Ernährung. Wer dranbleibt, kommt im nächsten Jahr wieder.'),
  ('Saubere Konditionen', 'Auf den Aufenthalt wie bei Hotels: 12 % für neue Gäste, 12 Monate lang, danach 3 %. Auf ärztliche Leistungen keine Provision.'),
  ('Kein Aufwand', 'Profil, Fotos und Programm richten wir ein. Freie Plätze geben Sie mit einem Klick frei.'),
  ('Exklusiv', 'In der Gründungsphase nur eine Handvoll Häuser in ganz Österreich.'),
 ],
 'bonus_rabatt': (('Kur −10 %', 'Der Gast vergleicht Preise und wartet auf das nächste Angebot.'),
                  ('Kur + Private-Spa-Abend und Late-Checkout (Wert 200 €)', 'Der Gast bleibt bei Ihrem Preis – und fühlt sich als besonderer Gast.')),
 'bild2': 'Ablauf in 4 Icons; Noir-Karte in Metall-Optik; Chat-Bubble der Concierge.',
 'fall': {
  'titel': 'Der Reset nach dem Jahresabschluss',
  'personen': 'Thomas, 52, Unternehmer aus Wien · Noir-Mitglied  |  Ihr Haus: Medical Retreat in Kärnten',
  'ausgang': ('Ihr Haus ist im Sommer und Herbst voll. Im März und April sind Plätze frei – '
              'gerade dann, wenn viele Unternehmer nach dem Jahresabschluss erschöpft sind.'),
  'ergebnis': [
   ('Platz im März', 'belegt statt leer'),
   ('Aufenthalt (Beispiel)', '[4.200] €'),
   ('Provision auf den Hotelanteil (12 %)', 'nur auf den Aufenthalt, nicht auf Ärztliches'),
   ('Folgejahr', '2 Gäste, direkt gebucht'),
   ('Werbung', 'keine – persönliche Empfehlung'),
  ],
  'ergebnis_text': 'Ein freier Platz in der Vorsaison wurde zu einem Stammgast – über die persönlichste Empfehlung, die es gibt.',
  'warum': [
   ('Der Neustart im Jänner', 'Zu Jahresbeginn, nach Geburtstagen oder großen Projekten sind Menschen besonders bereit, etwas zu ändern. Lunora ist genau dann da.'),
   ('Vertrauen durch eine Person', 'Eine Empfehlung von jemandem, der einen kennt, wirkt stärker als jede Anzeige.'),
   ('Exklusiver Zugang', '„2 Plätze, nur für Noir“ macht die Entscheidung leicht – und wertet Ihr Haus auf.'),
   ('Dranbleiben macht treu', 'Wer nach der Kur Ergebnisse sieht, verbindet sie mit Ihrem Haus – und kommt wieder.'),
  ],
  'angebot': [
   ('Kontingent', 'z. B. 2 Plätze pro Monat, nur für Noir'),
   ('Bonus', 'Private-Spa-Abend, Late-Checkout, Transfer'),
   ('Nachsorge', 'Sie empfehlen Partner, die Ihr Programm in der Stadt fortsetzen'),
  ],
  'hinweis': 'Ärztliche Leistungen: keine Provision, keine Punkte-Rabatte, keine Werbung für verschreibungspflichtige Mittel. Abgrenzung Hotel- und Arztanteil vor dem Start rechtlich prüfen lassen.',
 },
},
# ===================================================================== 08 DAY-SPA
{
 'nr': '08', 'slug': 'Day_Spa_Thermen', 'name': 'Day-Spa & Thermen', 'fuer': 'Für Day-Spas, Hammams und Thermen', 'kond': 'studio',
 'titel': 'Ruhige Wochentage – voll mit Gästen, die wiederkommen.',
 'unter': ('Lunora füllt Ihre Randzeiten mit Gästen, die regelmäßig in Wellness investieren – '
           'ohne dass Sie den Preis senken.'),
 'bild1': 'Dampfbad mit Lichtstrahl, Marmor, Handtücher, Ruhe.',
 'top': ('Randzeiten füllen, ohne den Preis zu senken',
         'Dienstag bis Donnerstag, 10 bis 15 Uhr: Ihr Spa ist halb leer. Mit Lunora geben Sie genau diese Zeiten frei – '
         'mit einem Bonus statt Rabatt, zuerst für Seide-Mitglieder. Dazu wird Ihr Spa Teil der Lunora-Pakete '
         'mit Kosmetik, Friseur und Pilates. So kommen Gäste genau dann, wenn bei Ihnen Platz ist.'),
 'args': [
  ('Pakete mit anderen Partnern', 'Reset-Programm im Jänner, Glow-Wochenende, Ball-Ready: Ihr Spa ist fester Teil der Lunora-Pakete. Andere Partner schicken Ihnen ihre Kundinnen.'),
  ('Bonus statt Rabatt', 'Sie bestimmen den Bonus – Peeling, Aufguss-Ritual, Tee-Zeremonie – und wie viele Punkte er kostet. Ihr Ticketpreis bleibt.'),
  ('Aus dem ersten Besuch wird der zweite', 'Kommt ein neuer Gast innerhalb von 60 Tagen wieder, bekommt er 10 % in Punkten zurück – bezahlt von Lunora.'),
  ('Erst liefern, dann kassieren', 'Keine Fixkosten, monatlich kündbar. 0 % auf Stammgäste, bis wir Ihnen 10 neue gebracht haben.'),
  ('Stammgäste sind geschützt', 'Wer schon vor Lunora bei Ihnen war, kostet nie die Neukunden-Provision.'),
  ('Sie verdienen mit', 'Gäste, die sich über Ihren QR-Code anmelden, bringen Ihnen 2 % von dem, was sie neu bei anderen Partnern ausgeben.'),
  ('Kein Aufwand', 'Einrichtung in 15 Minuten. An der Rezeption dauert der Scan 30 Sekunden.'),
  ('Exklusiv', 'Höchstens 3 Day-Spas pro Bezirk in der Gründungsphase.'),
 ],
 'bonus_rabatt': (('Day-Spa-Ticket 69 € statt 89 €', 'Der Gast merkt sich 69 € und kommt nur noch zur Aktion.'),
                  ('Day-Spa-Ticket 89 € + Peeling-Ritual gratis (Wert 45 €)', 'Der Gast merkt sich 89 € – und probiert eine Behandlung, die er wieder bucht.')),
 'bild2': 'Ablauf in 4 Icons; Wochenplan, in dem Di–Do 10–15 Uhr von grau zu voll wechselt.',
 'fall': {
  'titel': 'Mittwoch, 11 Uhr – im Jänner',
  'personen': 'Marie, 33, Lehrerin in Karenz, Graz · Stufe Travertin, mit ihrer Freundin Nina  |  Ihr Spa: Day-Spa in Graz',
  'ausgang': ('Im Jänner sind Ihre Wochenenden voll, aber Dienstag bis Donnerstag bleibt Ihr Spa bis 15 Uhr fast leer.'),
  'ergebnis': [
   ('Umsatz am Mittwochvormittag', '2 × 89 € + 60 € + 50 € = 288 €'),
   ('Provision 12 % (neue Gäste)', '−34,56 €'),
   ('Gutschrift für 800 eingelöste Punkte', '+8 €'),
   ('Ihre Kosten für das Ritual', 'ca. −[12] €'),
   ('Neues Mitglied über Ihren QR-Code', 'Nina – 2 % auf ihre Neubuchungen'),
  ],
  'ergebnis_text': 'Zwei neue Gäste an Ihrem ruhigsten Tag, ein voller Preis – und ein neues Mitglied, das Ihnen künftig mitverdient.',
  'warum': [
   ('Fast am Ziel', '„Noch 1 Ritual bis Marmor“: Kurz vor dem Ziel wollen Menschen unbedingt abschließen.'),
   ('Der Neustart im Jänner', 'Zum Jahresbeginn sind Menschen besonders offen für neue Gewohnheiten. Das Reset-Programm nutzt genau das.'),
   ('Gemeinsam ist leichter', 'Wer eine Freundin mitnimmt, sagt nicht ab – und die Freundin wird selbst Mitglied.'),
   ('Pakete nehmen Entscheidungen ab', 'Ein fertiges Programm ist leichter als drei einzelne Buchungen. Darum machen so viele mit.'),
  ],
  'angebot': [
   ('Randzeiten-Bonus', 'z. B. Peeling, Aufguss-Ritual oder Tee-Zeremonie Di–Do bis 15 Uhr'),
   ('Pakete', 'Sie entscheiden, bei welchen Lunora-Paketen Sie mitmachen'),
   ('Punkte & Stufe', 'Sie bestimmen, wie viele Punkte der Bonus kostet und für wen er sichtbar ist'),
  ],
 },
},
# ===================================================================== 09 GENUSS
{
 'nr': '09', 'slug': 'Genuss_Weingueter', 'name': 'Genuss: Weingüter & Manufakturen', 'fuer': 'Für Weingüter, Manufakturen und Genuss-Betriebe', 'kond': 'studio',
 'titel': 'Zahlungskräftige Gäste aus der Stadt – auch unter der Woche.',
 'unter': ('Lunora bringt Ihnen Menschen, die gern für Qualität zahlen. Sie lösen ihre Punkte für ein Erlebnis bei Ihnen ein – '
           'und kaufen danach ein.'),
 'bild1': 'Weingarten in der Südsteiermark am späten Nachmittag, zwei Gläser auf einem Holzfass.',
 'top': ('Erlebnis gegen Punkte – und danach kaufen Ihre Gäste ein',
         'Mitglieder lösen ihre Punkte für eine Verkostung oder Kellerführung bei Ihnen ein. Sie bestimmen, was es gibt, '
         'wann und wie viele Punkte es kostet. Wer etwas geschenkt bekommt, kauft gern – Ihre Gäste fahren mit vollem Kofferraum heim. '
         'Dazu verbinden wir Sie mit Hotels und Resorts in der Nähe zu fertigen Genuss-Paketen.'),
 'args': [
  ('Gäste unter der Woche', 'Sie legen Erlebnisse für Montag bis Donnerstag an – genau dann, wenn bei Ihnen Platz ist.'),
  ('Genuss & Spa', 'Verkostung, Spa-Tag und Nacht im Weingartenhotel als Paket mit Partnern in der Nähe. Das gibt es nur in Ihrer Region.'),
  ('Bonus statt Rabatt', 'Magnum ab 12 Flaschen, Raritäten-Verkostung, Kellerführung mit dem Winzer: Sie bestimmen Bonus und Punkte. Ihre Preise bleiben.'),
  ('Sie sehen, wer kommt', 'Die Stufe zeigt, ob ein Gast regelmäßig für Premium-Adressen zahlt.'),
  ('Erst liefern, dann kassieren', 'Keine Fixkosten, monatlich kündbar. 0 % auf Ihre Stammkunden, bis wir Ihnen 10 neue Gäste gebracht haben.'),
  ('Stammkunden sind geschützt', 'Wer schon vor Lunora bei Ihnen gekauft hat, kostet nie die Neukunden-Provision.'),
  ('Sie verdienen mit', 'Ab-Hof-Kunden, die sich über Ihren QR-Code anmelden, bringen Ihnen 2 % von dem, was sie neu bei Partnern in der Stadt ausgeben.'),
  ('Exklusiv', 'In der Gründungsphase höchstens [5] Weingüter pro Region.'),
 ],
 'bonus_rabatt': (('Alle Weine −15 %', 'Der Gast merkt sich den Aktionspreis – und kauft nur noch dann.'),
                  ('Ab 12 Flaschen eine Magnum gratis (Wert 48 €)', 'Der Gast bleibt bei Ihrem Preis – und kauft eher 12 als 6.')),
 'bild2': 'Ablauf in 4 Icons; Karte Graz → Südsteiermark mit Weingut und Weingartenhotel.',
 'fall': {
  'titel': 'Donnerstag in der Südsteiermark',
  'personen': 'Eva, 45, Steuerberaterin aus Graz, mit ihrem Mann Paul · Stufe Marmor  |  Ihr Betrieb: Weingut in der Südsteiermark',
  'ausgang': ('Am Wochenende ist Ihr Verkostungsraum voll. Von Montag bis Donnerstag kommen kaum Gäste – '
              'obwohl Graz nur eine Stunde entfernt ist.'),
  'ergebnis': [
   ('Umsatz am Donnerstag', '420 €'),
   ('Folgebestellung', '[360] €'),
   ('Provision 12 % (neue Kunden)', '−93,60 €'),
   ('Gutschrift für 1.200 eingelöste Punkte', '+12 €'),
   ('Ihre Kosten', 'Verkostungswein, Magnum, 45 Minuten Zeit'),
  ],
  'ergebnis_text': 'Ein ruhiger Donnerstag wurde zu 780 € Umsatz mit zwei neuen Stammkunden – und vielleicht einer Firmenfeier.',
  'warum': [
   ('Wer etwas geschenkt bekommt, gibt gern zurück', 'Nach einer persönlichen Führung kauft man nicht 2 Flaschen, sondern 18.'),
   ('Erlebnis statt Rabatt', 'Eine Geschichte vom Winzer bleibt im Gedächtnis – und wird bei jedem Glas weitererzählt.'),
   ('Ein Anlass macht die Entscheidung leicht', 'Hochzeitstag, Geburtstag, Firmenfeier: Lunora zeigt das passende Erlebnis genau dann, wenn jemand danach sucht.'),
   ('Das Paket senkt die Hürde', 'Mit Hotel und Spa nebenan ist der Ausflug schon fertig geplant. Eine Stunde Fahrt wird kein Hindernis.'),
  ],
  'angebot': [
   ('Erlebnis für Punkte', 'Verkostung, Kellerführung, Raritäten-Probe, Picknick im Weingarten'),
   ('Bonus beim Kauf', 'z. B. Magnum ab 12 Flaschen'),
   ('Zeiten', 'Sie bestimmen Tage, Plätze und Punkte – z. B. nur Mo–Do'),
  ],
 },
},
]
