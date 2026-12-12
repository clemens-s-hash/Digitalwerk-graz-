# Marke Lunora: Fakten, Stand und offene Entscheidungen

Stand 12.12.2026. Wenn sich hier etwas ändert, aktualisieren und im Lernprotokoll vermerken.

## Name und Auftritt

- **Lunora.** Domain: www.lunoracare.com. In den Unterlagen des Partners heißt es „lunoracare“.
- **Früher:** Nubo bzw. „nubo health“ (bis 08.12.). Alte Dateien unter `nubo/` tragen noch den
  alten Namen.
- **Offen:** Ob Broschüren „Lunora“ oder „lunoracare“ schreiben. Das sollte einheitlich werden.
- **Kein Logo** bis auf Weiteres. Das Logo entsteht später.
- **Domains für Nubo (12.12.):** nubocare.com ist vergeben. nubo-care.com (die Idee des Partners)
  ist noch frei. Den vollständigen Prüfstand mit 78 Domains enthält
  `nubo/naming/domain_nubo_zusatz_v2.csv`, die ältere Liste mit über 260 Zusätzen
  `nubo/naming/domain_nubo_zusatz.csv` (Stand 04.12.).
- **Offen:** Ob Nubo als Name wieder aktuell ist oder neben Lunora weiterläuft, etwa als Firma
  oder Plattform „nubo health“ in den Unterlagen des Partners.

## Was Lunora ist

- Ein kuratiertes Bonusprogramm für Body Care, gedacht als geschlossene Gesellschaft. Man kann es
  sich wie eine Payback-Karte für die gehobene Klasse vorstellen.
- **Mitglieder** sammeln bei jedem Besuch Punkte, steigen in Stufen auf und lösen Punkte und
  Angebote bei allen Partnern ein.
- **Partner** sind Studios, Salons, Hotels, Spas und Ärzt:innen. Sie gewinnen neue Kundinnen über
  Punkte und Angebote, und ihre Stammkundinnen kaufen mehr.
- **Bereiche:** zum Start Haut, Haare und Nägel, Wohlfühlen sowie Bewegung und Sport. Bald folgen
  Body Detox, Longevity und Retreats.
- **Broschüren-Nischen (01–09):** Friseur, Beauty und Kosmetik, Pilates und Yoga, Ästhetik und
  Privatärzt:innen, Hotels, Spa und Wellnessresorts, Medical Retreats, Day-Spa und Thermen,
  Genuss und Weingüter.
- **Stärkstes Verkaufsargument (intern, für Hotels und Ärzt:innen):** Die Stufe zeigt, wie
  zahlungskräftig ein Mitglied ist. Partner können freie Termine und Zimmer gezielt an
  High-Ticket-Kundinnen vergeben. Sie können ihr Profil auch nur für hohe Stufen sichtbar machen.
- **Bonus statt Rabatt:** Das ist unsere Empfehlung, das Studio entscheidet. Ein Beispiel: zwei
  Nächte zu 800 € mit einer Massage um 50 € gratis, statt zwei Nächte zu 750 €.
- **Alle Verbesserungen nach Hormozi wurden übernommen** (siehe `nubo/Nubo_Angebot_nach_Hormozi.pdf`).

## Stufen

| Stufe | Bisher | Neu (Stand 12.12.) | Schwelle (Punkte im Quartal) |
|---|---|---|---|
| 1 | Sand | **Satin** | Start |
| 2 | Travertin | **offen** (kein Stoff) | 750 |
| 3 | Marmor | **Cashmere** | 2.500 |
| 4 | Onyx | **Noir** (kein Stoff) | 6.000 oder auf Einladung |

- Eine neue Stufe gilt sofort und bleibt zwölf Monate.
- **Umsetzung offen:** Die neuen Namen stehen noch nicht in den Broschüren. Betroffen sind
  Seite 3 (Farbkreise und Karte „Noch 60 bis …“), `nischen.py` (02–09) und die
  Higgsfield-Prompts.
- **Kollision prüfen:** Im Plattform-Plan des Partners ist „Noir“ bereits eine eigene
  Mitgliedschaft („kommt später, auf Einladung“). Die Mitgliedschaften heißen außerdem Leinen
  (kostenlos) und Seide (19 € im Monat, zum Launch nur angekündigt). Satin und Cashmere sind
  ebenfalls Stoffe. Das kann Mitglieder verwirren, deshalb vor der Umsetzung mit dem Partner
  abstimmen.

## Interne Zahlen (nie in Broschüren)

- 1 Punkt je Euro (Leinen), 2 je Euro (Seide), in der Gründungsphase einer Stadt +1 (6 Monate).
- 100 Punkte = 1 €. Punkte gelten 24 Monate.
- Willkommens-Bonus 200 Punkte, Entdecker-Bonus 100 Punkte.
- Provision und Konditionen werden im Erstgespräch festgelegt. Lunora verdient auch an
  Stammkundinnen.
- **Provisions-Vorschlag (12.12., noch nicht entschieden):** „Lunora-Kreislauf“. Das Studio zahlt
  15 % auf den Erstbesuch einer Neukundin und 3 % auf jeden weiteren Umsatz mit Mitgliedern
  (der erste Punkt je Euro ist darin enthalten). Eingelöste Punkte zahlt Lunora zu 100 % in Geld
  aus, in der Gründungsphase zu 110 %; auf den Punkte-Anteil gibt es keine Provision.
  Empfehlungen: 20 % und 5 % von Lunoras Anteil für 24 Monate, Kundenbringer-Bonus 1 %. Den
  zweiten Punkt für Seide zahlt das Abo. Details stehen in
  `lunora/strategie/Lunora_Provisionssysteme_v1.pdf`.

## Zielgruppe

- Kundinnen und Kunden mit gutem Einkommen, die Wert auf Luxus, Gesundheit und Pflege legen und
  regelmäßig in sich investieren. Der Schwerpunkt liegt auf Frauen. Das wird nie so
  ausgeschrieben.
- **Bildwelt:** junge Frauen um 21–28, gepflegt, Designer-Look, ruhig und selbstbewusst.
- Sie vergleichen Anbieter und wollen sich verstanden fühlen. Gesundheit und Zeit für den eigenen
  Körper sind für sie der neue Luxus.

## Tonalität

- **Leitsatz der Partner-Broschüre:** „Zeit für deinen Körper ist der neue Luxus.“
- **Ton:** einladend, ruhig, selbstbewusst, exklusiv ohne Arroganz. Kein Verkaufsdruck, keine
  Rabatt-Sprache.
- **Du oder Sie (offen):** Der Design-Plan sagt „Mitglieder per Du, Partner per Sie“. Die
  Partner-Broschüre „Für Studios“ und Friseur v5.x sind per Du, die Broschüren 02–09 per Sie.
  Das sollte vereinheitlicht werden.

## Design

**Broschüren-Linie (Friseur v5.x, Referenz für alle weiteren):**

- A4 quer: Bildschirm-PDF 297 × 210 mm, Druck-PDF mit 3 mm Beschnitt.
- **Schriften:** Cormorant Garamond (Serifen, Überschriften und Zahlen) und Jost (Fließtext). Die
  Dateien liegen in `lunora/broschueren/design/fonts`.
- **Gold:** #C9AE80 (Linien, Ziffern), #D7BE8B (Muster).
- **Text:** #4B4039 (mittel), #706358 (leise).
- **Seitenfarben:**

  | Seite | Farbe | Wert |
  |---|---|---|
  | 2 | Sand | rgb(236,227,216) |
  | 3 | Rosé | rgb(238,226,217) |
  | 4 | Leinen | rgb(238,229,217) |
  | 5 | Elfenbein | rgb(247,243,236) |
  | 6 | Mokka | #3A2C23 |
  | 7 | Champagner | rgb(239,230,215), Fläche #E8DCC8 |

- **Titel und Rückseite:** helle Kacheln #F1EDE6 mit Gold-Kachelmuster.
- **Mitgliedskarte und Aufsteller:** dunkel, #352B25 → #211A16, Schrift #F3ECE2.
- **Raumbilder:** mit eingerechnetem Farbfilter, siehe `kritik.md` Abschnitt 7.

**Neue Linie ab v6.0 (12.12., in Arbeit, zuerst nur der Titel):**

- Farben wie Website-Vorschlag 03 Pflaume: Akzent #4C2C33 (Hover #3D2329, Hauch #EAE6E7), Schrift
  #0A0A0A, Grau #4A4846 und #6F6D6B, Grund Beige und Weiß.
- Titel (Stand v6.2): Hintergrund #F1EDE6 wie bisher. Höhenlinien 1:1 aus der Vorlage des
  Gründers, um 90 Grad im Uhrzeigersinn gedreht (`muster_linien.py`, `stil='v62'`, Daten
  `muster_linien_v62.json`). Vier Linien, die in der Vorlage im Schatten enden, laufen bis zum
  Rand weiter. Grundstärke 0,35 mm, links stellenweise sanft bis 0,6 mm. Farbe je Linie
  eigen: bis 49,5 mm (linkes Sechstel) reines Pflaume, dann zur Hintergrundfarbe #F1EDE6 bis zu
  einem eigenen Endpunkt zwischen 125 und 222,75 mm (Nachbarn deutlich verschieden). Ab 222,75 mm
  (rechtes Viertel) alle Linien in #F1EDE6, nur der Glanz zeigt sie. Schriften und Lage der Texte
  wie v5.8. Verworfen: die gerechneten Linien von v6.0 (`muster_topo.py`) und Weiß ab der Mitte
  (v6.1).
- Druck: Linien mit partiellem UV-Lack (glänzend) auf mattem Grund. Die Lackform liegt als eigenes
  PDF bei. Die Mindest-Linienstärke für den Lack mit der Druckerei klären.
- Dateien: `lunora/broschueren/design/build_titel_v62.py`, `Lunora_Broschuere_01_Friseur_v6.2_Titel*.pdf`
  (v6.0 und v6.1 bleiben zum Vergleich liegen).

**App und Website (Design-Plan des Partners, Stand 06.12.):**

- Hell, weiß, ruhig. Schrift Inter Tight (400, 500, 600). Text #0A0A0A.
- Flächen: Creme #F7F2EE, Sand #EADFD7, Onyx #171614.
- Bereichstöne: #F1E6DF, #EADFD2, #E2DDD5, #EEE9E1, #DDD5CA.
- Grundsätze: Ein Screen hat eine Aufgabe. Zahlen zuerst. Überschriften dürfen werben,
  Erklärungen sind genau.

## Dateien im Repo

- **Aktuelle Friseur-Broschüre:** `lunora/broschueren/design/build_friseur_quer_v58.py`. Bilder
  über `filterbilder_v58.py`, Rendern mit `render_quer.js`. Die Ausgaben liegen in
  `lunora/broschueren/design/`.
- **Broschüren 02–09:** `lunora/broschueren/design/nischen.py` und die
  `build_*.py`-Dateien im selben Ordner.
- **Angebote und Comics 02–09:** `lunora/broschueren/Lunora_Angebote_und_Comics_v4.md`.
- **Text-Skripte v3:** `lunora/broschueren/Lunora_Broschueren_Skripte.md`.
- **Psychologie-Leitfaden:** `lunora/broschueren/Lunora_Leitfaden_Psychologie.pdf`.
- **Bild-Prompts:** `lunora/broschueren/higgsfield/`.
- **Partnerlisten, Route, Hormozi und Gesprächsskripte:** `nubo/`.
- **Strategie (Provisionen):** `lunora/strategie/`.

## Offene Entscheidungen

Wenn eine davon entschieden ist: hier löschen, in `kritik.md` oder oben eintragen und im
Lernprotokoll vermerken.

1. Name der Stufe 2. Dazu der Abgleich mit Leinen, Seide und Noir aus dem Plattform-Plan.
2. Du oder Sie in Partner-Broschüren.
3. „Lunora“ oder „lunoracare“.
4. 8 oder 12 Seiten.
5. „Studio“ oder „Salon“ in der Friseur-Broschüre.
6. Platzhalter [DOMAIN], [E-MAIL] und [@KANAL] sowie das Ziel des QR-Codes.
7. Der Hinweis „Symbolbilder, KI-generiert“ steht noch nicht in der Broschüre.
8. Muster: Höhenlinien für den Titel sind in Arbeit (v6.2, 1:1 aus der Vorlage). Offen sind
   Rückseite und Karte. Rechte an der Vorlage klären, falls sie aus Pinterest oder einer
   Bildagentur stammt.
9. Akzentfarbe (12.12.): Für die Broschüre ist Pflaume #4C2C33 gewählt (Vorschlag 03). Ob die
   Website dieselbe Farbe bekommt, ist noch zu bestätigen. Vorschau aller 10 Brauntöne:
   `lunora/website/Lunora_Akzentfarben_Espresso_v2.png`.
10. Provisionssystem (12.12.). Vorgeschlagen ist der Lunora-Kreislauf. Vor dem Start brauchen
    der Netzwerk-Teil (UWG, § 168a StGB) und das Auszahlen der Punkte (ZaDiG, FMA) eine
    rechtliche Prüfung.
