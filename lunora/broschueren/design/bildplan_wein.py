# Bildplan Broschüre 09 Weingüter & Manufakturen – 17 Higgsfield-Prompts (gpt_image_2_6, quality high), ruhige Mimik
# Aufruf: python3 -I design/bildplan_wein.py [ZIELORDNER]  → schreibt prompts.json (name, phase, aspect, res, refs, prompt)
# Phase 1 Porträts + Gruppenbild, Phase 2 Szenen (Ref = Porträts), Phase 3 mit Hofladen aus j4 bzw. Braut aus j5.
# v1.1: Comic 1 = JGA im Weingut (j1, j2, j5, j6 neu; j3, j4 bleiben), kein Weinabo mehr.
# Weinflaschen und Gläser sind erlaubt (ohne Schrift auf den Etiketten); Spiegel und spiegelnde Türen/Fenster nicht.
import json, os, sys

ENDE = ('Physically plausible poses and proportions, anatomically correct hands with exactly five fingers each, '
        'natural skin texture. No mirrors and no glass doors or windows with reflections anywhere in the frame; '
        'any wine bottles have plain cream labels without any writing. '
        'No text, no letters, no numbers, no logos, no watermark.')
RUHIG = ('Natural, candid, understated expression: a calm, soft, genuine smile with lips closed, relaxed shoulders '
         'and hands. No hand on her chin, mouth, cheek, heart or chest, no pointing, no wide laugh, no exaggerated '
         'emotion. Serious, premium editorial mood, still warm and friendly.')
RUHIG_ALLE = ('Natural, candid, understated expressions: calm, soft, genuine smiles, lips closed or only slightly '
              'parted while talking quietly, relaxed shoulders and hands. No hands on chins, mouths, cheeks or chests, '
              'no pointing, no toasting, no wide laughs, no exaggerated emotion. Serious, premium editorial mood, '
              'still warm.')
RUHIG_LESEN = ('She reads attentively with a calm, neutral-friendly face, eyes on the phone, lips relaxed. Natural and '
               'candid, like an unposed moment: no hand on her chin, no lip biting, no glance to the side, no '
               'theatrical thinking gesture. Serious, premium editorial mood.')
JOHANNA = ('Johanna, the 27-year-old woman from reference image 1 (shoulder-length chestnut-brown hair with soft '
           'curtain bangs, green-hazel eyes, light freckles)')
AMELIE = ('Amelie, the 25-year-old woman from reference image 1 (long auburn-copper hair in loose waves, green eyes, '
          'light freckles)')
LENA = ('Lena, the young woman from reference image 2 (dark-blonde hair in a loose low side braid, white linen shirt '
        'with rolled sleeves under a sage-green linen apron, no name badge)')
FELIX = 'her partner Felix (29 years old, short dark-blond hair, light stubble, navy knit sweater)'
JONAS = 'her boyfriend Jonas (27 years old, short dark-brown hair, clean-shaven, olive overshirt over a white T-shirt)'
HOFLADEN = ('the tasting room and farm shop of a family winery in Southern Styria: whitewashed walls, light oak shelves '
            'with rows of wine bottles, a long oak counter, stacked wooden wine crates, warm daylight')

def links(prozent, unten):
    return (f'COMPOSITION IS ESSENTIAL: her face is at about {prozent} percent from the left edge, in the upper half. '
            + unten)

LEER_GANZ = ('The left 45 percent of the frame is completely calm from top to bottom: only {x}; '
             'no person, no head, no picture, no plant, no objects there. ')
LEER_OBEN = ('The left 40 percent of the frame, top half, is completely calm and empty: only {x}; '
             'no person, no head, no picture there. The lower left shows only {y}. ')

PORTRAIT = ('Photorealistic studio portrait, 3:4, waist-up, centred, plain smooth mauve-taupe backdrop in colour '
            '#B8A7A4, soft diffused window-like light. {wer} Looking into the camera with a calm, soft, genuine smile, '
            'lips closed, relaxed shoulders, arms relaxed. Premium editorial look, natural skin texture, understated '
            'and serious but warm. Physically plausible proportions, anatomically correct hands with exactly five '
            'fingers each if visible. No mirrors and no reflective glass anywhere in the frame. '
            'No text, no letters, no numbers, no logos, no watermark.')

P = []
def add(name, phase, aspect, res, refs, prompt):
    P.append(dict(name=name, phase=phase, aspect=aspect, res=res, refs=refs, prompt=prompt))

# ---------------------------------------------------------------- Phase 1: Porträts + Gruppenbild
add('fig_johanna', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Johanna, a young woman from Graz who must clearly look between 24 and 26 years old, shoulder-length chestnut-brown '
    'hair with soft curtain bangs, green-hazel eyes, light freckles, fresh clear skin, light natural makeup, wearing a '
    'cream cable-knit sweater and small gold hoop earrings.')))
add('fig_amelie', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Amelie, a young woman from Graz who must clearly look between 23 and 25 years old, long auburn-copper hair in '
    'loose waves, green eyes, light freckles, fresh clear skin, minimal makeup, wearing a soft ivory blouse.')))
add('fig_lena', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Lena, who runs the farm shop of a family winery in Southern Styria, who must clearly look between 23 and 25 years '
    'old, youthful fresh face, dark-blonde hair in a loose low side braid, blue eyes, light natural makeup, wearing a '
    'white linen shirt with rolled sleeves under a sage-green linen apron, no name badge.')))
add('zielgruppe', 1, '16:9', '2k', [], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Four stylish young women between 22 and 27 years old, of '
    'diverse backgrounds, sit together at a long wooden table on the terrace of a family winery in Southern Styria in '
    'warm late-afternoon autumn light, gentle green vineyard hills softly blurred behind them, glasses of white wine and '
    'a wooden board with bread and cheese on the table, talking quietly. Calm, natural, genuine friendship mood with '
    'soft smiles, no wide laughs, no toasting gestures; all four faces clearly visible. Each woman sits upright and '
    'either holds her wine glass by the stem or rests her hands on the table: no hand near the face, no hand on the '
    'chin or cheek, no head propped on a hand, no gesturing hands. ' + ENDE))

# ---------------------------------------------------------------- Phase 2: Szenen Johanna (Ref 1 = Johanna, 2 = Lena)
add('j1', 2, '16:9', '1k', ['fig_johanna'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Bright living room of a flat in Graz on a weekend '
    'afternoon: plain warm-white wall, a light oak dining table, a green plant softly blurred on the far right. '
    f'{JOHANNA}, in a cream cable-knit sweater, sits at the table on the RIGHT side of the frame; in front of her lie an '
    'opened cream wedding invitation card with a small dried-flower sprig and no writing, and a small notepad with '
    'blank pages and a pen. She looks down at the invitation with a calm, warm, soft smile, lips closed. ' + RUHIG + ' '
    + links(62, LEER_GANZ.format(x='the plain warm-white wall above and the empty oak table top below'))
    + ENDE))
add('j2', 2, '16:9', '1k', ['fig_johanna'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. The same flat in Graz in the evening: a light linen sofa, '
    'a plain warm-white wall, a floor lamp with warm light on the far right. '
    f'{JOHANNA}, in a soft grey knit sweater and jeans, sits on the sofa on the RIGHT side of the frame with her legs '
    'tucked up, holding her phone in one hand at a natural reading height with its back facing the camera so the '
    'screen is not visible. ' + RUHIG_LESEN + ' '
    + links(62, LEER_GANZ.format(x='the plain warm-white wall above and the empty sofa cushions below'))
    + ENDE))
add('j3', 2, '16:9', '1k', ['fig_johanna'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Early evening on the small balcony of the new apartment in '
    'Graz: warm string lights softly blurred on the far right, a few potted herbs. '
    f'{JOHANNA}, in a cream cable-knit sweater with a light blanket over her legs, sits relaxed on a wooden balcony '
    'chair on the RIGHT side of the frame, holding her phone with its back facing the camera so the screen is not '
    'visible. She looks at the phone with a quiet, pleased smile, lips closed. ' + RUHIG + ' '
    + links(64, LEER_GANZ.format(x='the plain light plaster wall of the building above and the plain wooden balcony '
                                   'floor below'))
    + ENDE))
add('j4', 2, '16:9', '1k', ['fig_johanna', 'fig_lena'], (
    f'Photorealistic lifestyle photo, 16:9, eye-level camera. Inside {HOFLADEN}, the shelves only on the right side. '
    f'{JOHANNA}, in a light camel trench coat over a cream sweater, stands at the oak counter in the RIGHT half of the '
    'frame with one hand resting on two closed, stacked wooden wine crates, looking at Lena with a calm, friendly '
    f'smile, lips closed. {LENA} stands behind the counter at the far right, smiling softly at her. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Johanna\'s face is at about 62 percent from the left edge, Lena\'s face at about 84 '
    'percent, both in the upper half. '
    + LEER_GANZ.format(x='the plain whitewashed wall above and the plain stone floor below')
    + ENDE))

add('j5', 2, '16:9', '1k', ['fig_johanna', 'fig_lena'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Bachelorette wine tasting in the vaulted wine cellar of a '
    'family winery in Southern Styria: a whitewashed brick vault, warm candlelight and soft warm lamps, a long rustic '
    'oak table with white wine glasses, a few bottles with plain cream labels and a wooden board with Styrian cold cuts, '
    f'bread and cheese. {JOHANNA}, in a simple black top, sits at the table holding a glass of white wine by the stem; '
    'next to her the bride Sophie (27 years old, long light-brown hair in soft waves, a white blouse, a short white '
    'tulle veil clipped in her hair) listens with a calm, happy, soft smile; two more friends (25 and 26 years old, one '
    'with dark curly hair, one with a blonde bob) sit further right, the rest of the group out of frame. '
    f'{LENA} stands at the far right end of the table, pouring white wine into a glass. ' + RUHIG_ALLE + ' '
    'COMPOSITION IS ESSENTIAL: Johanna\'s face is at about 52 percent from the left edge, Sophie\'s at about 64 '
    'percent, Lena\'s at about 88 percent, all faces in the upper half. '
    + LEER_OBEN.format(x='the plain whitewashed brick vault in soft warm light', y='the end of the oak table')
    + ENDE))

# ---------------------------------------------------------------- Phase 2: Szenen Amelie (Ref 1 = Amelie)
add('a1', 2, '16:9', '1k', ['fig_amelie'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Stadtpark in Graz at midday in early autumn: a wooden park '
    'bench, softly blurred trees with golden leaves in the background on the right. '
    f'{AMELIE}, in a light-grey blazer over an ivory blouse, on her lunch break, sits on the bench on the RIGHT side of '
    'the frame holding her phone in one hand with its back facing the camera so the screen is not visible, a plain '
    'paper coffee cup without print beside her. ' + RUHIG_LESEN + ' '
    + links(62, LEER_GANZ.format(x='a softly blurred, plain dark-green hedge above and the empty bench and gravel path '
                                   'below'))
    + ENDE))
add('a2', 2, '16:9', '1k', ['fig_amelie'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Small bright office in Graz in the afternoon: plain '
    'warm-white wall, a light wooden desk, a closed laptop seen only as a lid and a green plant on the far right. '
    f'{AMELIE}, in a light-grey blazer over an ivory blouse, sits at the desk on the RIGHT side of the frame holding her '
    'phone with its back facing the camera so the screen is not visible. She looks at the phone with a soft, pleased '
    'smile, lips closed. ' + RUHIG + ' '
    + links(62, LEER_GANZ.format(x='the plain warm-white wall above and the empty desk top below'))
    + ENDE))
add('a3', 2, '16:9', '1k', ['fig_amelie'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Picnic in a vineyard in Southern Styria on a Friday in late '
    'September, 4 pm: rows of green vines with ripe grapes, gentle rolling hills softly blurred in the background on '
    'the right, warm golden light. On a linen blanket between the vines: a wicker basket, a wooden board with Styrian '
    'cold cuts, bread and cheese, a bottle of white wine and two wine glasses. '
    f'{AMELIE}, in a light sage linen dress with a cream cardigan, sits on the blanket on the RIGHT side of the frame '
    f'holding a glass of white wine, with a calm, happy, soft smile; {JONAS} sits beside her further right, smiling '
    'softly at her. ' + RUHIG_ALLE + ' '
    'COMPOSITION IS ESSENTIAL: Amelie\'s face is at about 58 percent from the left edge, Jonas\'s face at about 80 '
    'percent, both in the upper half. '
    + LEER_OBEN.format(x='softly blurred vine leaves and pale sky above the hills, very calm',
                       y='the linen blanket and grass')
    + ENDE))
add('creator', 2, '16:9', '2k', ['fig_amelie'], (
    'Photorealistic behind-the-scenes photo, 16:9, eye-level camera. Terrace of a family winery in Southern Styria in '
    'golden late-afternoon light: a wooden table, vineyard hills softly blurred behind. '
    f'{AMELIE}, in a cream cardigan over a sage linen dress, sits at the table in the middle of the frame holding a '
    'glass of white wine, looking ahead with a calm, soft smile. At the RIGHT edge of the frame, a young female content '
    'creator (about 25, dark bob, black blazer), seen from behind over her shoulder, films the scene with a phone on a '
    'small handheld gimbal; the phone shows its back to the camera, the screen is not visible. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Amelie and the table are in the middle of the frame, the creator at the right edge. '
    'The left third of the frame is completely calm and empty: only the whitewashed wall of the winery building and a '
    'wooden wine barrel at the far left; no person there. ' + ENDE))

# ---------------------------------------------------------------- Phase 3: mit Braut aus j5 bzw. Hofladen aus j4
add('j6', 3, '16:9', '1k', ['fig_johanna', 'j5'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Wedding dinner in early summer on the terrace of a '
    'restaurant in Southern Styria at golden hour: a long table with a white linen tablecloth, small white flowers, '
    'candles, white wine glasses and bottles of white wine with plain cream labels, green vineyard hills softly blurred '
    f'in the background on the right. {JOHANNA}, as the maid of honour, in a simple sage-green satin dress, her hair in '
    'an elegant low updo with soft curtain bangs framing her face, sits at the table holding a glass of white wine by '
    'the stem; beside her, further right, the bride Sophie, the young woman with the short white veil from reference '
    'image 2 (long light-brown hair, now in a simple elegant ivory wedding dress and a long veil), smiles softly at her. '
    'Calm, elegant, quietly joyful mood. ' + RUHIG_ALLE + ' '
    'COMPOSITION IS ESSENTIAL: Johanna\'s face is at about 58 percent from the left edge, Sophie\'s at about 78 '
    'percent, both in the upper half. '
    + LEER_OBEN.format(x='softly blurred green vineyard hills and pale evening sky, very calm',
                       y='the end of the white table')
    + ENDE))
add('a4', 3, '16:9', '1k', ['fig_amelie', 'fig_lena', 'j4'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. The same winery farm shop as in reference image 3 (keep the '
    f'room, the oak counter, the shelves and the light). {AMELIE}, in a cream cardigan over a sage linen dress, stands '
    'at the counter with one hand on a closed wooden wine crate, relaxed, with a calm, friendly smile, lips closed. '
    f'{LENA} stands behind the counter on the RIGHT, smiling softly at her. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Amelie\'s face is at about 58 percent from the left edge, Lena\'s face at about 82 '
    'percent, both in the upper half. '
    + LEER_OBEN.format(x='the plain whitewashed wall', y='the stone floor')
    + ENDE))
add('cover', 3, '4:5', '2k', ['fig_johanna', 'fig_lena', 'j4'], (
    'Photorealistic editorial cover photo, 4:5, eye-level camera. The farm shop of the winery from reference image 3 '
    '(keep its whitewashed walls, oak shelves with bottles, the oak counter and the warm daylight). In the foreground, '
    f'slightly right of centre, {JOHANNA}, looking at the camera with a calm, soft, genuine smile, lips closed, wearing '
    'a light camel trench coat open over a cream cable-knit sweater and straight light-blue jeans, holding a bottle of '
    'white wine in both hands at waist height. Framed from the top of her head to mid-thigh, her face in the upper '
    f'third. In the soft-focus background on the left, {LENA} stands behind the counter, smiling softly. Modest, '
    'elegant, calm premium mood, no exaggerated emotion. ' + ENDE))
add('abschluss', 3, '9:16', '2k', ['fig_amelie', 'fig_lena', 'j4'], (
    'Photorealistic portrait photo, 9:16, eye-level camera. The farm shop of the winery from reference image 3 (keep the '
    f'oak counter, the shelves and the warm daylight). {AMELIE}, in a cream cardigan over a sage linen dress, stands in '
    f'front of the counter, and {LENA} stands right beside her, slightly behind, holding a tablet with its back facing '
    'the camera. Both look at the camera with calm, soft, genuine smiles, lips closed. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: both women are close together in the CENTRAL 60 percent of the frame width, faces in '
    'the upper 40 percent, framed from head to knees. ' + ENDE))

if __name__ == '__main__':
    out = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '.', 'prompts.json')
    json.dump(P, open(out, 'w'), ensure_ascii=False, indent=1)
    kosten = {'1k': 1.25, '2k': 2.0}
    for p in P:
        print(f"{p['phase']} {p['name']:11s} {p['aspect']:5s} {p['res']}  refs={p['refs']}  {len(p['prompt'])} Zeichen")
    print(len(P), 'Bilder, geschätzt', sum(kosten[p['res']] for p in P), 'Credits')
