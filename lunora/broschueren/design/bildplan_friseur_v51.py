"""Bildplan Friseur v5.1 (Querformat) – drei Raumbilder ohne Menschen auf den Seiten 2, 4 und 6.

Modell: gpt_image_2_6 · quality high · 4k · 3:4 (2480 × 3312 px ≈ 379 ppi bei 216 mm Höhe). Je Motiv zwei
Varianten erzeugt (6 Bilder, 19,5 Credits), jeweils die stimmigere gewählt.
Regeln: keine Menschen, keine Detailbilder (keine Scheren, Kämme, Flaschen), weite Raumansicht, ruhige rechte
Bildseite – dort legt sich der Filter in Seitenfarbe darüber, bis er ganz deckt.
Ablage: img_raum/<name>.jpg (Druck, q90) und img_raum/web/<name>.jpg (Bildschirm-PDF, 1300 px breit).
"""

STIL = ('Shot on a medium-format camera with a 32mm tilt-shift lens at chest height, verticals perfectly straight, '
        'natural light, gentle shadows, true-to-life materials with subtle imperfections, editorial style of an '
        'architecture magazine, quiet and serene. Completely empty: no people, no reflections of people, no text, '
        'no logos, no signage. No close-ups, no hairdressing tools, no scissors, no combs, no brushes, no bottles or '
        'products on the surfaces, everything clear and tidy. Not a 3D render, no CGI gloss, no oversaturation, '
        'subtle natural film grain.')

BILDER = {
    'r2_salon': {   # Seite 2 · Auftakt (gewählt: Variante 1 – Variante 2 hatte Spiegel vor dem Fenster)
        'prompt': 'Real architectural interior photograph of an empty luxury hair salon in a historic Viennese building. '
                  'Wide view: high ceiling with fine white stucco cornices, two tall arched windows on the left letting in '
                  'soft morning daylight, pale herringbone oak parquet, a row of three styling stations along the wall, each '
                  'with a tall arched mirror in a slim brushed-brass frame and a cream boucle salon chair, a long honed '
                  'travertine console beneath the mirrors, a large handmade ceramic vase with dried olive branches. '
                  'Windows and mirrors in the left 60 percent, the right third a calm plain ivory wall.',
    },
    'r4_waschplatz': {   # Seite 4 · Dein Vorteil (die Empfangs-Variante ist als Reserve im Scratchpad geblieben)
        'prompt': 'Real architectural interior photograph of the hair-wash lounge of an empty luxury hair salon in a historic '
                  'Viennese building. Wide view: three cream leather reclining wash chairs with honed travertine basins, '
                  'a curved wall clad in warm travertine slabs, an arched niche with soft indirect warm light, a tall window '
                  'with sheer linen curtains on the left, fine white stucco, pale herringbone oak parquet, a sculptural plaster '
                  'pendant lamp. Chairs, basins and window in the left 60 percent, the right third a calm warm-sand wall.',
    },
    'r6_abend': {   # Seite 6 · Abrechnung, Mokka-Filter (gewählt: Variante 1 – Variante 2 hatte schwebende Fußstützen)
        'prompt': 'Real architectural interior photograph of an empty luxury hair salon in a historic Viennese building at '
                  'dusk, after closing time. Wide view: warm low light from slim brushed-brass wall sconces and two glowing '
                  'alabaster table lamps, dark walnut wall paneling, deep brown velvet salon chairs in front of tall arched '
                  'mirrors in brass frames, honed travertine floor, a tall arched window on the left showing a deep blue '
                  'evening sky. Mirrors, lamps and window in the left 60 percent, the right third falls off into a calm dark '
                  'brown wall. Rich brown, amber and bronze tones, moody, intimate and very calm.',
    },
}

if __name__ == '__main__':
    for name, b in BILDER.items():
        print(f'{name}: {b["prompt"]} {STIL}\n')
