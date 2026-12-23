"""Bildplan Friseur v5.0 (Querformat) – die vier Fotos auf den Seiten 2, 4, 5 und 7.

Modell: gpt_image_2_6 · quality high · 4k · 3:4 (2480 × 3312 px ≈ 379 ppi bei 216 mm Höhe).
Referenzen: img_foto_jung/fig_julia.jpg, fig_mira.jpg, fig_daniel.jpg (hochgeladen als image_references).
Jedes Motiv lässt die Seite frei, auf der das Foto in die Seitenfarbe verläuft.
Ablage: img_quer/<name>.jpg (Druck, q90) und img_quer/web/<name>.jpg (Bildschirm-PDF, 1300 px breit).
"""

STIL = ('Editorial photograph, photorealistic, shot on a medium-format camera with an 80–85 mm lens, soft natural light, '
        'warm muted palette of cream, champagne, warm taupe and soft brass, quiet-luxury mood, fine film grain, '
        'shallow depth of field, natural skin texture, not airbrushed. No text, no logos, no watermark.')

BILDER = {
    'p2_mitglieder': {
        'refs': [],
        'frei': 'rechts',
        'prompt': 'Three young women friends, clearly 22 to 27, walk slowly side by side along a sunlit pedestrian street '
                  'of an old Central European city with baroque cream and ochre facades (like the old town of Graz). '
                  'Elegant understated outfits (cream wool coat, camel knit, beige trench), glossy healthy hair. '
                  'Soft genuine closed-mouth smiles, relaxed, no gestures, no hands near the face. '
                  'Women from the knees up in the LEFT two-thirds; the RIGHT third is a calm, blurred cream facade.',
    },
    'p4_julia': {
        'refs': ['fig_julia', 'fig_daniel'],
        'frei': 'rechts',
        'prompt': 'Julia (reference 1, 25) sits relaxed in a cream leather styling chair in an elegant boutique salon; '
                  'freshly coloured warm chestnut hair with a mirror-like gloss after a glossing treatment. Daniel '
                  '(reference 2) stands behind her, calmly smoothing one lock. Calm soft closed-mouth smile, hands in her lap. '
                  'People in the LEFT 60 percent; the RIGHT 40 percent is a calm blurred cream wall with a dried-flower vase.',
    },
    'p5_mira': {
        'refs': ['fig_mira', 'fig_daniel', 'Job d86791ea (Raum und Licht)'],
        'frei': 'links',
        'prompt': 'Mira (reference 1, 27) wears a soft cream salon cape (no coat). She reclines in a cream backwash chair, '
                  'head resting back in the ceramic basin, hair damp, eyes gently closed, faint serene smile. Daniel '
                  '(reference 2) stands behind the basin and calmly massages her scalp, gaze lowered. '
                  'People and basin in the RIGHT 60 percent; the LEFT 40 percent is a calm blurred cream plaster wall.',
    },
    'p7_empfang': {
        'refs': ['fig_mira', 'fig_daniel'],
        'frei': 'links',
        'prompt': 'Mira (reference 1, 27) with freshly coloured glossy hair stands at a travertine reception counter with a '
                  'brass lamp and dried flowers, phone loosely at waist height. Daniel (reference 2) behind the counter '
                  'books her next appointment on a tablet. Friendly calm look, soft closed-mouth smiles. '
                  'People in the RIGHT 60 percent; the LEFT 40 percent is a calm blurred cream plaster wall.',
    },
}

# Kosten: 4 Bilder + 2 Varianten für Seite 5 à 3,25 Credits = 19,5 Credits.
