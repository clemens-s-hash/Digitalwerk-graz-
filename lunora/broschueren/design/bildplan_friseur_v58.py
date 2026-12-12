"""Bildplan Friseur v5.8 (Querformat) – Seite 4 und 6 im Look der beiden Fotos, die der Kunde ausgesucht hat.

Seite 2 bleibt wie in v5.7 (bildplan_friseur_v57.py, r2_salon_v57.jpg).
Seite 4: helle Ladenzone im Erdgeschoss – schwarze Leder-Bedienstühle mit Chromfuß, grauer Spiegelturm,
         Schaufenster mit Fensterbank (Eichenlatten, salbeigrüne Kissen), Glühbirnen an langen Kabeln.
Seite 6: graue Kalkputzwände mit weißen Leisten, beleuchtete Rundspiegel, schwarze Wandlaternen, Kronleuchter,
         Samtsessel auf weißen Matten, schwarzer Rollwagen; Gang links weggelassen, Fokus auf den Sesseln.
Die Fotos selbst wurden weder kopiert noch hochgeladen: neu erzeugt nach Beschreibung (ein Generator kann kein
Foto pixelgleich nachbauen, und eine exakte Kopie würde die Rechte der Fotografen verletzen).

Modell: gpt_image_2_6 · quality high · 4k · 3:4. Je Motiv zwei Varianten (4 Bilder, 13 Credits), jeweils Variante A
gewählt (näher an der Vorlage). Ablage: img_raum/r4_salon_v58.jpg, img_raum/r6_salon_v58.jpg (q93).
Zuschnitt in filterbilder_v58.py: Seite 4 pos=(0.30, 0.80) – die dunklen Bildecken oben fallen weg, der Stuhlfuß
bleibt; Seite 6 ausschnitt links 12 % weg, pos=(0.30, 0.70).
Offen: Vor dem Druck als „Symbolbilder, KI-generiert“ kennzeichnen (steht noch nicht in der Broschüre).
"""

BILDER = {
    'r4_salon_v58': {'prompt': 'Real photograph, not a render: a bright modern hair salon on the ground floor of an old city building, empty, daytime. Shot at eye level with a 35 mm lens from slightly left, portrait orientation. Foreground left: two black leather hydraulic styling chairs with rounded shell-shaped backs and a small round chrome button on the side of each armrest, on polished chrome round bases with chrome footrests, the front chair large and close to the camera, the second one further back near the window, both turned slightly. Behind the front chair a freestanding styling station in warm grey stained wood with a tall frameless rectangular mirror, a small grey console in front of it with a few small glass serum bottles without labels and a long blonde hair extension sample hanging over the edge. Far left edge: part of a light grey counter with a few dark grooming product tubes. Right half: a large floor-to-ceiling shop window with a slim grey aluminium frame; outside, parked cars and the facade of an old building opposite, the glass showing cool blue reflections. In front of the window a built-in bench with a light oak top and vertical oak slats below, two sage-green linen cushions leaning against the glass. Two bare amber glass Edison bulbs on long black cords hanging near the window, glowing warm. White walls, a small framed print in a thin oak frame, a small white sensor high on the wall. Light oak plank floor with soft patches of sunlight. Natural slightly cool daylight mixed with warm bulb light, realistic colours, true-to-life materials, fine grain, slight lens vignetting. No people, no text, no logos.'},
    'r6_salon_v58': {'prompt': 'Real photograph, not a render: an elegant hair salon in an old city building, empty, early evening. Eye level, 28 mm lens, portrait orientation, framed tightly on the styling area with the two chairs as the focus. Walls finished in soft light grey limewash with slim white classical panel mouldings, a white decorative ceiling cornice. A large sparkling crystal chandelier with candle bulbs hanging in the upper right. On the back wall two tall arched mirrors with a soft white LED glow around their edges, each flanked by a black metal lantern-style wall sconce. In front of the mirrors two styling chairs upholstered in grey-blue velvet with round seats on black star bases, each standing on a small white rectangular floor mat. A small white console under the left mirror with a few hair products without readable labels, a black rolling trolley with drawers between the chairs. Black ceiling track rail with black spotlights, switched on. Light oak strip parquet. On the right edge a grey cabinet with a softly lit display shelf of products, slightly out of focus. No corridor and no doorway: the left edge of the frame is the grey panelled wall with a small black light switch. Realistic mixed light, muted colours, true-to-life materials, fine grain. No people, no text, no logos.'},
}

EINSTELLUNGEN = dict(model='gpt_image_2_6', quality='high', resolution='4k', aspect_ratio='3:4')
