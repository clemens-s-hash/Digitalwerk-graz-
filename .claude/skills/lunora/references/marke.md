# Marke Nubo (vom 08. bis 12.12. Lunora): Fakten, Stand und offene Entscheidungen

Stand 12.12.2026. Wenn sich hier etwas ändert, aktualisieren und im Lernprotokoll vermerken.

## Name und Auftritt

- **Nubo (seit 12.12. wieder).** Domain: nubobalance.com (am 12.12. als frei geprüft). QR-Codes
  führen seit v11.7 (15.12.) zu https://nubobalance.com/partner (v11.5/v11.6: nubocare.com/partner, vom
  Gründer beim Scannen bemerkt); Text und Link auf Seite 11 nennen nubobalance.com, passt also. Im Text „Nubo“, auf Titel, Karte und Aufsteller „NUBO“.
- **Zwischendurch:** Lunora bzw. „lunoracare“ (08.–12.12., Domain www.lunoracare.com). Davor Nubo
  bzw. „nubo health“. Alte Dateien tragen noch die alten Namen und bleiben unverändert.
- **Kein Logo** bis auf Weiteres. Das Logo entsteht später.
- **Domains für Nubo (12.12.):** nubocare.com ist vergeben. nubo-care.com (die Idee des Partners)
  ist noch frei. Den vollständigen Prüfstand mit 78 Domains enthält
  `nubo/naming/domain_nubo_zusatz_v2.csv`, die ältere Liste mit über 260 Zusätzen
  `nubo/naming/domain_nubo_zusatz.csv` (Stand 04.12.).
- **Offen:** Ob die Broschüren 02–09 und die Website auch auf Nubo umgestellt werden.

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
- **In der Broschüre v10/v11 (vom Gründer in Canva gesetzt, bemerkt 23.12.):** Satin · Ivoire · Ambre · Noir
  (Seite 5 und 9, „ab Ivoire“). Ob das die endgültigen Namen sind, hat der Gründer nicht ausdrücklich gesagt;
  vor neuem Material bestätigen lassen.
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

**Neue Linie ab v6.0 (12.12.; ganze Friseur-Broschüre seit v6.3):**

- Farben wie Website-Vorschlag 03 Pflaume: Akzent #4C2C33 (Hover #3D2329, Hauch #EAE6E7), Schrift
  #0A0A0A, Grau #4A4846 und #6F6D6B. Auf dunklem Grund: Schrift #EEE8E2, Akzent #DACFC4.
- **Seitenfarben v6.3** (alle hellen minimal Richtung Taupe, keine wirkt wie Weiß):

  | Seite | Farbe | Wert |
  |---|---|---|
  | 1 und 8 | Grund | #EEE8E2 |
  | 2 | Sand | #EAE1D8 |
  | 3 | Stein (statt Rosé) | #EAE4DE |
  | 4 | Leinen | #EBE2D9 |
  | 5 | Hell | #F3EEE8 |
  | 6 | Pflaume dunkel | #3D2329 |
  | 7 | Pflaume wie die Karte (ab v6.5) | Verlauf #3D2329 → #4C2C33, Linien #7C5F63 (v6.3/v6.4: Champagner #EDE4D8, Fläche #E6DACB) |

- Karte und Aufsteller: Grund #331C21 → #4C2C33 (waagrecht), Linien #7C5F63 Ton in Ton, rechts
  sichtbar, nach links verblassend (`topo_fenster` in `muster_linien.py`).
- Rückseite (v6.4): die Titel-Linien gespiegelt, reines Pflaume am Rücken (rechts) bis 28 mm,
  sichtbar bis etwa 50–70 mm vom Rand, danach in der Grundfarbe und nur glänzend. Aufgeklappt laufen die Linien über den Falz.
- QR-Code bis v11.4: `img/qr_nubobalance.svg` (Fehlerkorrektur H, 29 × 29 Module) mit NUBO in der Mitte
  (Feld 13 × 5 Module). Seit v11.5 Version 4 (v11.7: https://nubobalance.com/partner), Version 4 (33 × 33 Module), Stufe H,
  Pflaume #392025 auf Weiß (4c: C60 M81 Y37 K72 auf Papierweiß), abgerundete Augen, Punkte, Logo „nubo“
  14,5 × 5 Module (gut 7,5 mm breit), freie Fläche 10,9 % (`bearbeite_v115.py`).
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
- Dateien: Titel `lunora/broschueren/design/build_titel_v62.py`, `Lunora_Broschuere_01_Friseur_v6.2_Titel*.pdf`;
  ganze Broschüre `build_friseur_quer_v63.py`, `filterbilder_v63.py`,
  `Nubo_Broschuere_01_Friseur_v6.3.pdf`, `…_Druck.pdf`, `…_Lackform.pdf` (8 Seiten, Lack auf
  Seite 1 und 8), `…_Vorschau.png`. v6.4: `build_friseur_quer_v64.py`, `filterbilder_v64.py`
  (Bilder in `img_raum/filter_v64/`). v6.5: `build_friseur_quer_v65.py` (Seite 7 neu, Linien
  am Text ausgeblendet, verworfen). v6.6: `build_friseur_quer_v66.py`, viele Linien um die
  Textblöcke (`muster_umfliessen.linien_umfliessen`, verworfen: rahmte den Text ein). Aktuell
  v6.7: `build_friseur_quer_v67.py`, ein Bündel aus 4 Linien (`muster_umfliessen.linien_buendel`,
  Mittellinie `P7_MITTE`). v6.8: `build_friseur_quer_v68.py`, Formulierungen nach
  Marketing Psychology Kit (verworfen). v6.9: `build_friseur_quer_v69.py`, Texte wie v6.7,
  dichterer Bildfilter auf Seite 2, 4, 6 (`filterbilder_v69.py`). Aktuell v7.0:
  `build_friseur_quer_v70.py`, wie v6.9 mit noch dichterem Filter (`filterbilder_v70.py`, a0 0,82 /
  0,82 / 0,86, Bilder in `img_raum/filter_v70/`), `Nubo_Broschuere_01_Friseur_v7.0*.pdf`.
  Ältere Versionen bleiben zum Vergleich liegen.
- **Ab 14.12. gilt die 12-seitige Fassung v10.** v10.0 kam als fertige Druck-PDF vom Gründer, ohne
  Quellskript (neues Logo „nubo“ in Kleinbuchstaben, Text „nubobalance“). Ablage:
  `lunora/broschueren/design/Nubo_Broschuere_01_Friseur_v10.0_Druck.pdf`. v10.1 bearbeitet direkt in
  der PDF mit `bearbeite_friseur_v101.py` (+ `render_overlay.js`): Seite 10 beige, Seite 9 neuer Punkt,
  Lack nur Seite 1 (`…_v10.1_Lackpruefung.png`). v10.2 mit `bearbeite_friseur_v102.py`: zarte
  Titel-Linien auf Seite 3 und 11 (aus `muster_linien_v62.json`, 24 von 34 Linien), neuer Verlauf der
  4 Linien auf Seite 10. v10.3 mit `bearbeite_friseur_v103.py`: neue Stempelkarten auf Seite 2 (gesetzt
  mit Chromium, Jost), auf Seite 11 nur die Domain verlinkt. v10.4 mit
  `bearbeite_friseur_v104.py`: Seite 2 ohne Foto, einheitlich #EEE8E2, 4 leichte Linien. v10.5
  mit `bearbeite_friseur_v105.py`: Kartenschatten auf Seite 2 als Volltonlagen statt Softmasken, die Datei
  enthält keine Softmaske mehr. **Aktuell v11.0 (14.12.): drei Nischenfassungen aus der v10.5** mit
  `bearbeite_nischen_v110.py` und `filterbilder_v110.py`: `Nubo_Broschuere_Beauty_v11.0_…` (= v10.5),
  `Nubo_Broschuere_Sport_Recovery_v11.0_…` (Bilder Pilates, Kältekammer, Rotlichtliege),
  `Nubo_Broschuere_Hotels_Retreats_v11.0_…` (Bilder Hotel-Spa, Bali, Alpen im Winter), je `_Druck.pdf`,
  `_Lackform.pdf` (= v10.5) und `_Vorschau.png`. Die Texte jeder Nische stehen als Listen im Skript.
  Weitere Nischen: dort eine Liste ergänzen. **Aktuell v11.1 (14.12.):** Sport_Recovery und
  Hotels_Retreats mit neuem Bild nur auf Seite 8 (`bearbeite_nischen_v111.py`, `filterbilder_v111.py`,
  Eingang die v11.0): Rotlichtliege im Design der Trendliege ohne Logos bzw. Alpenresort mit rundem Pool.
  Alles andere ist pixelgleich mit v11.0. **Aktuell v11.2 (14.12., druckfertig):** alle drei Nischen
  (`Nubo_Broschuere_{Beauty,Sport_Recovery,Hotels_Retreats}_v11.2_…`) mit `druckfertig_v112.py`
  (Eingang Beauty v11.0, die anderen v11.1): Seite 11 ohne E-MAIL und Instagram, TrimBox 297 × 210 mm,
  Lackform in 100 % K und hinter der Titelschrift ausgespart. Sonst pixelgleich. **Aktuell v11.3
  (14.12., Endformat 220 × 180 mm quer):** `Nubo_Broschuere_{…}_v11.3_220x180_{Druck,Lackform}.pdf` aus
  den v11.2 mit `format_v113.py` (+ `ebenen_v113.py`): Inhalt auf 86 % (Fließtext 8,6 pt), Spalten je
  Seite enger, Ränder 12,5 mm, Hintergrund auf 86,5 % und seitlich beschnitten, Stempelkarten,
  Kreisdiagramm, Mitgliedskarte, Bereiche und Aufsteller kleiner, Seite 9 rechts schmaler umbrochen.
  Medien 226 × 186 mm, 3 mm Beschnitt. Lacklinien jetzt ab ca. 0,30 mm (Druckerei fragen). **Aktuell
  v11.4 (14.12., an Medienfabrik Graz, Auftrag 23.118/2026, je Variante 65 Stück):**
  `Nubo_Broschuere_{…}_v11.4_220x180_Druck_4c_FOGRA52.pdf` (CMYK, PSO Uncoated v3 FOGRA52, ungestrichenes
  Papier) und `Nubo_Broschueren_v11.4_220x180_Titel_Blindpraegung.pdf` (Vollton „Blindpraegung“,
  Ersatzfarbe Magenta, für alle drei gleich) mit `druck_cmyk_v114.py`. Die Druckerei plant Blindprägung
  statt UV-Lack auf den Titellinien. **Aktuell v11.5 (14.12.):** alle drei mit neuem QR-Code auf Seite 7
  (https://nubocare.com/partner, Pflaume auf Weiß, Logo größer), Beauty zusätzlich mit echten Fotos des
  Gründers auf Seite 4 (Gesichtsbehandlung mit Gerät), 6 (Lasergerät) und 8 (Goldmaske), also ohne
  KI-Bilder; Sport und Hotels haben auf 4, 6, 8 weiter KI-Bilder. `bearbeite_v115.py`,
  `filterbilder_v115.py`, `druck_cmyk_v115.py`: `Nubo_Broschuere_{…}_v11.5_220x180_Druck.pdf` (RGB),
  `…_Druck_4c_FOGRA52.pdf`, `…_Lackform.pdf`, `…_Vorschau.png`. Die Blindprägung der v11.4 gilt weiter.
  **Aktuell v11.6 (14.12.):** Beauty mit leichterem Filter über den echten Fotos (a0 0,64 / 0,64 / 0,72,
  `filterbilder_v116.py`, `bearbeite_v116.py`), Sport und Hotels gleich wie v11.5. 4c-Dateien jetzt
  `Nubo_Broschuere_{…}_v11.6_220x180_Druck_4c_FOGRA51_gestrichen.pdf` (PSO Coated v3 ohne
  Tiefenkompensierung, Pflaume wie im Original, `druck_cmyk_v116.py`), nur für gestrichenes Papier.
  Zum Ansehen: `Nubo_Broschuere_{…}_v11.6_220x180_Ansicht.pdf` (RGB, 220 × 180 mm, 160 dpi, je 1,2 MB).
  **Aktuell v11.7 (15.12.):** QR-Code auf https://nubobalance.com/partner (`bearbeite_v117.py`, sonst wie v11.6),
  4c neu mit Tiefenkompensierung und ICCBased (`druck_cmyk_v117.py`), Pflaume am Bildschirm wie das Original.
  Dateien `Nubo_Broschuere_{…}_v11.7_220x180_{Druck,Druck_4c_FOGRA51_gestrichen,Lackform,Vorschau,Ansicht}`.
  **Aktuell v11.8 (15.12.):** Seite 8 und 9 exakt gleich in „Pflaume dunkel“ #3D2329 (Seite 9 ohne Verlauf,
  Seite 8 deckende Fläche als Vektor), sonst wie v11.7. `bearbeite_v118.py`, `druck_cmyk_v118.py`, Dateien
  `Nubo_Broschuere_{…}_v11.8_220x180_{Druck,Druck_4c_FOGRA51_gestrichen,Lackform,Vorschau,Ansicht}`.
  **Aktuell v11.9 (15.12.):** nur neue 4c-Dateien `Nubo_Broschuere_{…}_v11.9_220x180_Druck_4c_FOGRA51_gestrichen.pdf`
  (`druck_cmyk_v119.py`, aus der v11.8-4c): alle Farben DeviceN C/M/Y/K mit sRGB-Ersatz, damit jeder Viewer das
  Original zeigt (Pflaume genau #3D2329, Seite 8 ohne Kante). Druck (RGB), Lackform, Vorschau und Ansicht bleiben
  v11.8, die Blindprägung v11.4. An die Druckerei gehen die drei v11.9-4c-Dateien und die Blindprägung.
  Beschreibung der v10.5: KI-Bilder nur
  noch auf Seite 4, 6 und 8. Dateien: `Nubo_Broschuere_01_Friseur_v10.5_Druck.pdf`, `…_Lackform.pdf` (12 Seiten, Lack nur Seite 1, identisch
  mit v10.1), `…_Vorschau.png` (Doppelseiten). Aufbau: 1 Titel, 2/3 Warum jetzt + Die Idee,
  4/5 Für Studios + Das Programm, 6/7 Dein Vorteil + Im Alltag, 8/9 Abrechnung + Angebote (Pflaume),
  10/11 Gründungspartner + So geht es weiter, 12 Rückseite. Für weitere Änderungen ein Quell-HTML von v10
  besorgen oder weiter in der PDF arbeiten.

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
- **Instagram-Profilbild (16.12.):** `lunora/instagram/Nubo_Instagram_Profilbild_v1.png` (1080 × 1080) und
  `…_Vorschau.png`, gebaut mit `lunora/instagram/profilbild_v1.py` aus Seite 1 der Beauty-v11.8-Druckdatei.
  **Aktuell v2** (`Nubo_Instagram_Profilbild_v2.png`, `profilbild_v2.py`): wie v1, Linienverlauf wie am Cover
  bis in den Grund.
- **Instagram-Bio (16.12.):** aktuell `lunora/instagram/Nubo_Instagram_Bio_v3.md` (fünf Varianten auf Englisch,
  Überbegriff „Self-Care“, Highlights, angepinnte Beiträge, mit Zeichenzahl) und `…_v3_Vorschau.png`, gebaut mit
  `bio_v3.py`. Verworfen: v1 (Punkte, Stufen), v2 (Deutsch, Branchen genannt).
  Konto (16.12.): Nutzername **nubobalance** bleibt; als Name (Feld unter dem Nutzername) hat der Gründer
  „Nubo | Self-Care Club“ gewählt. Der Name wird in der App unter „Profil bearbeiten“ → „Name“ geändert, im Browser
  über die Kontenübersicht (Meta-Konto → Profile → Name), nicht im Feld „Bio“. Vorlage: Reel von @msdigitalsunshine, Transkript in
  `lunora/inspiration/msdigitalsunshine/Transkript_Profil_Pyramide_v1.md`. Noch offen: welche Variante, und ob
  nubobalance.com eine Seite zum Einladung-Anfragen hat (aus der Cloud nicht erreichbar).
- **Instagram-Posts (16.12.):** `lunora/instagram/Nubo_Instagram_Posts_v1.md` (Vorbild-Marken mit Quellen,
  Regeln, zehn Post-Vorschläge, Vier-Wochen-Reihenfolge), Vorschauen `Nubo_Instagram_Posts_v1_Feed.jpg` (Raster
  3 × 4) und `…_Karussell.jpg` (Post 1, sechs Slides), gebaut mit `posts_v1.py` aus den Raumbildern der
  Broschüren (`lunora/broschueren/design/img_raum/`) und dem Linienfeld der Beauty-v11.8-Druckdatei. Noch offen:
  welche Posts zuerst gebaut werden; Post 4 und 5 brauchen neue KI-Bilder (Higgsfield, Kosten vorher schätzen).
  Fertig zum Hochladen (17.12.): `Nubo_Instagram_Post1_Places_worth_knowing_v1.png` und
  `Nubo_Instagram_Post3_Time_for_yourself_v1.png`, je 1080 × 1350 (4:5), gebaut mit `post_bilder_v1.py`.
  **Aktuell v2** (17.12.): `…_Post1_Places_worth_knowing_v2.png`, `…_Post3_Time_for_yourself_v2.png` und die
  Rastervorschau `Nubo_Instagram_Post_Bilder_v2_Raster.jpg`, gebaut mit `post_bilder_v2.py` (sichere Mitte, kleinere
  Schrift). v1 war im Profil abgeschnitten, weil 1:1 hochgeladen wurde.
  **Post 1 aktuell v5** (17.12.): `Nubo_Instagram_Post1_Places_worth_knowing_v5.png`, Linien von Seite 12 in voller
  Farbe, verdünnt auf Broschürenstärke, Schriftzug mittig mit 68 px Luft, Rastervorschau
  `Nubo_Instagram_Post_Bilder_v5_Raster.jpg`, gebaut mit `post_bilder_v5.py`. Verworfen: v3 (zu kräftig, Text oben
  links), v4 (zu dezent). Post 3 bleibt v2.
- **Druckereien (14.12.):** `lunora/druck/Nubo_Druckereien_Graz_v1.md` mit Rangliste (1 Medienfabrik Graz,
  2 Klampfer, 3 Druckhaus Thalerhof, 4 Dorrong) und fertigem Anfragetext.

- **Skill weitergeben (23.12.):** Link für Empfänger, immer der neueste Stand:
  https://github.com/clemens-s-hash/Digitalwerk-graz-/raw/claude/compassionate-hawking-d1h293/lunora/skill/Nubo_Skill.zip
  Die ZIP enthält `lunora/` mit SKILL.md und references/ (ohne evals/) und wird mit `lunora/skill/pack_skill.py`
  gebaut. Ein Stop-Hook (`.claude/settings.json`) blockiert das Turn-Ende, solange die ZIP nicht zum Skill passt.
  Fester Dateiname ohne Versionsnummer, damit der Link gleich bleibt; alte Stände liegen in der Git-Historie.

- **Claude-Projekt (23.12.):** `lunora/projekt/Nubo_Projektwissen_v1.md` (alles bisher in einer Datei: Marke,
  Modell, Design, Ergebnisse, Broschürentext v11.8, Regeln, offene Punkte, Pfade) und
  `lunora/projekt/Nubo_Projekt_Anweisungen_v1.md` (Text für das Feld „Anweisungen“). Projektdateien lernen nicht
  von selbst: neue Regeln aus dem Projekt holt der Gründer mit „Regeln sammeln“ und bringt sie hierher.

## Offene Entscheidungen

Wenn eine davon entschieden ist: hier löschen, in `kritik.md` oder oben eintragen und im
Lernprotokoll vermerken.

1. Name der Stufe 2. Dazu der Abgleich mit Leinen, Seide und Noir aus dem Plattform-Plan.
2. Du oder Sie in Partner-Broschüren.
3. (entschieden 12.12.: Der Name ist wieder Nubo, Domain nubobalance.com)
4. 8 oder 12 Seiten.
5. „Studio“ oder „Salon“ in der Friseur-Broschüre.
6. (entschieden 14.12.: Beide Platzhalterzeilen „E-MAIL“ und „Instagram @KANAL“ sind entfernt; als
   Kontakt steht nur nubobalance.com, verlinkt. Umgesetzt in v11.2.)
7. (entschieden 14.12.: Kein KI-Hinweis in der Broschüre, der Gründer kennzeichnet selbst.)
8. Muster: Höhenlinien auf Titel, Rückseite, Karte und Aufsteller (v6.3). Rückseite und Karte
   noch ohne Rückmeldung. Rechte an der Vorlage klären, falls sie aus Pinterest oder einer
   Bildagentur stammt.
9. Akzentfarbe (12.12.): Für die Broschüre ist Pflaume #4C2C33 gewählt (Vorschlag 03). Ob die
   Website dieselbe Farbe bekommt, ist noch zu bestätigen. Vorschau aller 10 Brauntöne:
   `lunora/website/Lunora_Akzentfarben_Espresso_v2.png`.
   Neu (13.12.): Der Gründer will einen anderen Pflaumeton prüfen, noch nicht einbauen. Tafel mit 20
   Tönen neben Sand #EAE1D8: `lunora/broschueren/design/farben/Nubo_Pflaume_20_Toene_v1.png` (.html).
   Heute im Einsatz: Seite 6 #3D2329, Karte #331C21 → #4C2C33, Linien #7C5F63.
   Dazu als mögliche Zweitfarbe (13.12., noch nicht eingebaut): 20 Pistazientöne mit Pflaume und Beige,
   `lunora/broschueren/design/farben/Nubo_Pistazie_20_Toene_v1.png` (.html).
   Ebenso 20 Olivetöne mit Pflaume und Beige: `lunora/broschueren/design/farben/Nubo_Olive_20_Toene_v1.png`.
10. Provisionssystem (12.12.). Vorgeschlagen ist der Lunora-Kreislauf. Vor dem Start brauchen
    der Netzwerk-Teil (UWG, § 168a StGB) und das Auszahlen der Punkte (ZaDiG, FMA) eine
    rechtliche Prüfung.
11. (entschieden 14.12.: Lack nur auf dem Titel, hinter Logo „nubo“ und Einladungszeile 0,5 mm
    ausgespart, Lücken unter 3 mm ohne Lack. Umgesetzt in v11.2, Prüfbild
    `lunora/broschueren/design/Nubo_Broschueren_v11.2_Titel_Lackpruefung.png`.)
    Noch mit der Druckerei klären (Kandidaten und Anfragetext: `lunora/druck/Nubo_Druckereien_Graz_v1.md`):
    Mattfolie oder Soft-Touch unter dem Lack, Mindeststärke (unsere Linien
    mindestens 0,35 mm), Passer, Datenformat (eigenes Lack-PDF oder Sonderfarbe im Druck-PDF), Lackmuster,
    Proof (die Dateien sind RGB, Pflaume und Beige werden umgerechnet; zarte 0,21-mm-Linien auf Seite 3
    und 11), Beschnitt oben und unten nur 2,95 mm (Canva-Format 215,9 mm hoch).
12. Hotel-Broschüre v11.0 (14.12.): Auf Seite 5 steht „Hotels und Retreats“ wie in der v10-Vorlage unter
    „Bald“. Starten Hotels schon zum Start, kommt die Kachel in „Zum Start“ (dafür reicht der Platz nur,
    wenn die Zeile umgebaut wird). Der Gründer hat dazu noch nichts gesagt.
13. (entschieden 14.12.: Die Rotlichtliege folgt jetzt der Vorlage des Gründers, Trendliege mit V-Dach,
    Säule und Acrylfläche, ohne Logos. Umgesetzt in Sport_Recovery v11.1.)
