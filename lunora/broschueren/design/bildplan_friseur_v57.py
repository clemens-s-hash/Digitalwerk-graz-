"""Bildplan Friseur v5.7 (Querformat) – realistischere Raumbilder ohne Menschen auf den Seiten 2, 4 und 6.

Anlass: Die Bilder aus v5.1 (bildplan_friseur_v51.py) wirkten zu perfekt – Rundbögen, Stuck, Travertin, Messing,
alles symmetrisch, gleichmäßig weiches Licht, Oberflächen wie gerendert.

Vorbild: echte Fotos gehobener Salons (u. a. Bilir Salon Privé Stuttgart, Gregory Dean Hair, Ena Salon, Viktor
Leske, Kastor & Pollux Wien). Kein Salon wurde 1:1 nachgebaut und kein Foto als Vorlage hochgeladen (Urheberrecht
der Fotografen; die Broschüre soll keinen fremden Betrieb zeigen). Übernommen wurden nur die Merkmale, die echte
Fotos echt wirken lassen:
  - Kamera: 24 mm auf Augenhöhe, Senkrechte gerade, leicht schräger Blick in die Tiefe, nicht symmetrisch.
  - Licht: Tageslicht vom Fenster (Fenster leicht überstrahlt) gemischt mit warmen Stromschienen-Spots,
    ungleichmäßig, mit dunkleren Zonen.
  - Ausstattung wie im Betrieb: Hydraulikstühle mit Chromfuß, echte Rückwärtswaschbecken mit Lederliege,
    Rollwagen, Föhnhalter, Steckdose mit Kabel, Handtuchstapel, Pflanze. Altbau in Graz: Kastenfenster,
    weiße Kassettentüren, schlichtes Gesims statt Prunkstuck.
  - Materialien mit Gebrauchsspuren: Fischgrät-Eiche mit Farbunterschieden, Terrazzo, handgemachte Fliesen.
  - Natürliche, eher zurückhaltende Farbgebung, feines Korn, leichte Vignette.

Modell: gpt_image_2_6 · quality high · 4k · 3:4 (2480 × 3312 px). Je Motiv zwei Varianten (6 Bilder, 19,5 Credits).
Ablage: img_raum/<name>_v57.jpg (q93); Filter in Seitenfarbe: filterbilder_v57.py → img_raum/filter_v57/.
Offen: Vor dem Druck als „Symbolbilder, KI-generiert“ kennzeichnen (steht noch nicht in der Broschüre).
"""

BILDER = {
    'r2_salon_v57': {   # Seite 2 · Auftakt (gewählt: Variante A – schwarze Lederstühle, Feigenbaum am Fenster;
                        # Variante B mit Cognac-Stühlen und angelehnten Spiegeln war gleichwertig, Cognac kommt auf Seite 6)
        'prompt': 'Real editorial interior photograph, not a render: an empty upscale hair salon in a renovated Gründerzeit '
                  'apartment building in Graz, Austria, on a weekday morning before opening. Shot by an architectural '
                  'photographer on a full-frame camera with a 24 mm lens at eye level, verticals corrected, slightly '
                  'off-centre one-point perspective looking down the length of the room. High ceiling with only a simple '
                  'plain cornice (no ornate stucco), white painted walls with slight real-world unevenness. On the LEFT side '
                  'of the frame: original white double-casement windows with thin sheer curtains, cool daylight falling in, '
                  'the window area slightly overexposed. Along the left wall, receding into depth: four styling stations, '
                  'each a tall rectangular mirror with a thin matte black metal frame fixed to the wall, a narrow walnut '
                  'console shelf below holding a few unlabeled amber bottles and a brush, and a black leather hydraulic '
                  'salon chair on a chrome round base, each chair turned at a slightly different angle. A black rolling '
                  'trolley with drawers between two stations, one hair dryer hanging in a wall holder, a power socket with '
                  'a neatly routed cable. Black ceiling track rail with small spotlights, some switched on, warm 3000K '
                  'light pools mixing with daylight. Light oak herringbone parquet with natural colour variation and faint '
                  'wear marks. A tall fiddle-leaf fig in a terracotta pot near the window. Far back: an open white panelled '
                  'double door with brass handles, a glimpse of a reception desk in the next room. The RIGHT third of the '
                  'frame is calmer: a plain white wall with a small framed black-and-white photograph. Lived-in but tidy, '
                  'asymmetric, muted natural colour grading, realistic white balance, fine grain, subtle lens vignetting. '
                  'No people, no text, no logos, no gold arches, no travertine, no CGI gloss.',
    },
    'r4_waschplatz_v57': {   # Seite 4 · Dein Vorteil (gewählt: Variante A – Terrazzo, Opalglas-Kugeln, Fliesen;
                             # Variante B mit Fischgrät und Monstera wirkte gewöhnlicher)
        'prompt': 'Real editorial interior photograph, not a render: the empty washing area of an upscale hair salon in a '
                  'renovated old apartment building in Graz, Austria, daytime. Full-frame camera, 24 mm lens, eye level, '
                  'verticals corrected, slight diagonal view, composition weighted to the LEFT half of the frame. Along the '
                  'left wall: three professional backwash units in a row, white ceramic tilting basins on black frames with '
                  'integrated black leather reclining seats and leg rests, small chrome mixer taps and hand showers with '
                  'black hoses. Above them a long open walnut shelf with neatly rolled beige towels and a few amber pump '
                  'bottles without labels. Wall painted warm greige, the lower part tiled with small handmade off-white '
                  'glazed tiles with slight irregularities and visible grout lines. Floor: grey-beige terrazzo with small '
                  'stone chips, slightly matte. At the far end one tall original window with a sheer curtain, soft '
                  'daylight, slightly overexposed. Two simple opal glass globe pendant lights above the basins, switched '
                  'on, warm. A small wheeled towel trolley, a black stool, a linen laundry hamper in the corner, a power '
                  'socket on the wall. The right third of the image is a calm plain greige wall. Muted natural colour '
                  'grading, mixed daylight and warm light, uneven realistic shadows, fine grain, subtle lens vignetting, '
                  'tidy but in real use. No people, no text, no logos, no travertine, no gold, no ornate stucco, no CGI gloss.',
    },
    'r6_abend_v57': {   # Seite 6 · Abrechnung, Mokka-Filter (gewählt: Variante A – warmes Lampenlicht, Fenster hinten;
                        # Variante B hatte das kalte Blau des Fensters ganz links, das durch den Filter durchscheint)
        'prompt': 'Real editorial interior photograph, not a render: an upscale hair salon in an old Graz city building '
                  'photographed in the evening after closing, empty and quiet. Full-frame camera on a tripod, 24 mm lens, '
                  'eye level, verticals corrected, composition weighted to the LEFT half of the frame. Dark warm palette: '
                  'walls painted deep warm brown, the lower half clad in dark stained oak panelling. Along the left wall a '
                  'long dark walnut styling counter with three tall mirrors in thin dark bronze frames, cognac-brown '
                  'leather hydraulic salon chairs on dark bases, each slightly turned. Only a few lights on: two small brass '
                  'table lamps with linen shades on the counter and two dimmed ceiling spots, warm 2700K pools of light, '
                  'most of the room falling off into shadow. At the back a tall original window showing blue hour outside, '
                  'a street lamp and the facade of an old building across the street, slightly soft. Dark oak herringbone '
                  'floor with soft reflections and wear. A small side table with a dried flower arrangement, an empty coat '
                  'stand, a black trolley. The right third of the frame is a dark plain brown wall in shadow. Natural noise '
                  'in the shadows, muted realistic grading, subtle vignetting, uneven light. No people, no text, no logos, '
                  'no gold arches, no ornate stucco, no CGI gloss.',
    },
}

EINSTELLUNGEN = dict(model='gpt_image_2_6', quality='high', resolution='4k', aspect_ratio='3:4')
