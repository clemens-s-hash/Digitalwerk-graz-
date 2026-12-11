# Bildplan Broschüre 08 Day-Spa & Thermen – 17 Higgsfield-Prompts (gpt_image_2_6, quality high), ruhige, natürliche Mimik
# Aufruf: python3 -I design/bildplan_dayspa.py [ZIELORDNER]  → schreibt prompts.json (name, phase, aspect, res, refs, prompt)
# Phase 1 Porträts + Gruppenbild, Phase 2 Szenen (Ref = Porträts), Phase 3 mit Empfang aus c4 bzw. Wohnzimmer aus c5.
import json, os, sys

ENDE = ('Physically plausible poses and proportions, anatomically correct hands with exactly five fingers each, '
        'natural skin texture. No mirrors and no reflective glass anywhere in the frame. '
        'No text, no letters, no numbers, no logos, no watermark.')
RUHIG = ('Natural, candid, understated expression: a calm, soft, genuine smile with lips closed, relaxed shoulders '
         'and hands. No hand on her chin, mouth, cheek, heart or chest, no pointing, no wide laugh, no exaggerated '
         'emotion. Serious, premium editorial mood, still warm and friendly.')
RUHIG_ALLE = ('Natural, candid, understated expressions: calm, soft, genuine smiles, lips closed or only slightly '
              'parted while talking quietly, relaxed shoulders and hands. No hands on chins, mouths, cheeks or chests, '
              'no pointing, no wide laughs, no exaggerated emotion. Serious, premium editorial mood, still warm.')
RUHIG_LESEN = ('She reads attentively with a calm, neutral-friendly face, eyes on the phone, lips relaxed. Natural and '
               'candid, like an unposed moment: no hand on her chin, no lip biting, no glance to the side, no '
               'theatrical thinking gesture. Serious, premium editorial mood.')
CARLA = 'Carla, the 25-year-old woman from reference image 1 (long honey-blonde hair with soft waves, blue-grey eyes)'
ELENA = 'Elena, the 23-year-old woman from reference image 1 (black curly shoulder-length hair, brown eyes, warm olive skin)'
NORA = 'Nora, the receptionist from reference image 2 (dark-brown hair in a sleek low ponytail, sand-coloured linen jacket, no name badge)'
SCHWESTER = 'her younger sister (22 years old, honey-blonde hair in a ponytail, similar features to Carla, cream knit sweater)'
FREUNDIN = 'her best friend (25 years old, dark-brown hair in a sleek chin-length bob, soft grey cashmere sweater)'
SPA = ('an elegant urban day spa in Graz: warm sand-coloured plaster walls, light oak, natural travertine, soft indirect '
       'lighting, linen loungers, dried pampas grass in ceramic vases')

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
add('fig_carla', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Carla, a young woman from Graz who must clearly look between 23 and 25 years old, long honey-blonde hair with '
    'soft waves, blue-grey eyes, fresh clear skin, light natural makeup, wearing a burgundy fine-knit sweater and '
    'small gold stud earrings.')))
add('fig_elena', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Elena, a young nurse from Graz who must clearly look between 22 and 24 years old, black curly shoulder-length '
    'hair, brown eyes, warm olive skin, minimal makeup, wearing a soft light-grey cardigan over a white T-shirt.')))
add('fig_nora', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Nora, the receptionist of an elegant day spa in Graz, who must clearly look between 23 and 25 years old, youthful '
    'fresh face, dark-brown hair in a sleek low ponytail, brown eyes, light natural makeup, wearing a tailored '
    'sand-coloured linen jacket over a cream top, no name badge.')))
add('zielgruppe', 1, '16:9', '2k', [], (
    f'Photorealistic lifestyle photo, 16:9, eye-level camera. Four stylish young women between 22 and 27 years old, '
    f'of diverse backgrounds, sit together in the relaxation area of {SPA}, on linen loungers in thick white '
    'bathrobes with soft blankets, holding cups of herbal tea, talking quietly. Warm, soft winter light. '
    'Calm, natural, genuine friendship mood with soft smiles, no wide laughs, no exaggerated gestures; all four faces '
    'clearly visible. Physically plausible poses and proportions, anatomically correct hands with exactly five '
    'fingers each, natural skin texture. No mirrors and no reflective glass anywhere in the frame. '
    'No text, no letters, no numbers, no logos, no watermark.'))

# ---------------------------------------------------------------- Phase 2: Szenen Carla (Ref 1 = Carla, 2 = Nora)
add('c1', 2, '16:9', '1k', ['fig_carla'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Cosy apartment in Graz on a December evening, warm lamp '
    'light, white walls, a light oak table. On the far right, a sparkly silver party dress hangs on a hanger on a '
    f'wardrobe door, warm fairy lights softly blurred beside it. {CARLA}, in a burgundy fine-knit sweater, sits at the '
    'table on the RIGHT side of the frame with a small notepad with blank pages (no writing) and a pen, looking at it '
    'with a calm, slightly busy but friendly face and a faint soft smile. ' + RUHIG + ' '
    + links(62, LEER_OBEN.format(x='a warm white wall in soft lamp light', y='the empty oak table top'))
    + ENDE))
add('c2', 2, '16:9', '1k', ['fig_carla'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Christmas market in the old town of Graz at dusk, warm '
    'string lights and wooden market stalls softly blurred in the background on the right, no signs and no lettering '
    f'anywhere. {CARLA}, in a camel wool coat with a burgundy scarf, stands on the RIGHT side of the frame holding her '
    'phone in one hand at a natural reading height with its back facing the camera so the screen is not visible, the '
    'other hand in her coat pocket. ' + RUHIG_LESEN + ' '
    + links(62, LEER_GANZ.format(x='the softly blurred, dark plain wooden wall of a market stall above and softly '
                                   'blurred cobblestones below, no lights there'))
    + ENDE))
add('c3', 2, '16:9', '1k', ['fig_carla'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Cosy apartment living room in Graz on a December evening, '
    'warm lamp light, white walls, a sand-coloured linen sofa, warm fairy lights softly blurred on the far right. '
    f'{CARLA}, in a burgundy fine-knit sweater, sits relaxed on the sofa on the RIGHT side of the frame, holding her '
    'phone with its back facing the camera so the screen is not visible, the other hand resting on her knee. She looks '
    'at the phone with a quiet, pleased smile, lips closed. ' + RUHIG + ' '
    + links(64, LEER_GANZ.format(x='a warm white wall above and plain sofa cushions below'))
    + ENDE))
add('c4', 2, '16:9', '1k', ['fig_carla', 'fig_nora'], (
    f'Photorealistic lifestyle photo, 16:9, eye-level camera. Reception of {SPA}; a wide light oak reception desk with '
    'a pale travertine top, a ceramic vase with dried pampas grass, warm indirect light. '
    f'{CARLA}, in a camel wool coat with a burgundy scarf, stands at the desk holding two cream gift envelopes tied '
    'with thin satin ribbons (no writing on them), looking at Nora with a calm, friendly smile, lips closed. '
    f'{NORA} stands behind the desk on the RIGHT, smiling softly at her. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Carla\'s face is at about 56 percent from the left edge, Nora\'s face at about 80 '
    'percent, both in the upper half. '
    + LEER_OBEN.format(x='the warm sand-coloured plaster wall with soft light', y='the oak floor')
    + ENDE))
add('c5', 2, '16:9', '1k', ['fig_carla'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Cosy living room on Christmas Eve, warm lamp light, white '
    'walls, a decorated Christmas tree with warm lights on the far right. On a sand-coloured linen sofa sit three young '
    f'women: {CARLA}, in a burgundy fine-knit sweater, on the left of the three; next to her {SCHWESTER}; and on the '
    f'right {FREUNDIN}. The sister and the friend each hold an opened cream gift envelope (no writing) and smile '
    'warmly and quietly; Carla watches them with a calm, happy, soft smile. ' + RUHIG_ALLE + ' '
    'COMPOSITION IS ESSENTIAL: Carla\'s face is at about 52 percent from the left edge, the sister\'s at about 68 '
    'percent, the friend\'s at about 84 percent, all in the upper half. '
    + LEER_OBEN.format(x='a warm white wall in soft lamp light', y='the sofa armrest and a soft rug')
    + ENDE))

# ---------------------------------------------------------------- Phase 2: Szenen Elena (Ref 1 = Elena, 2 = Nora)
add('e1', 2, '16:9', '1k', ['fig_elena'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Staff locker room of a hospital in Graz in the early '
    'morning after a night shift: plain light-grey walls, a wooden bench, on the far right plain pale lockers without '
    f'any numbers or labels, soft cool light. {ELENA}, in light-blue nurse scrubs with a soft grey cardigan over them, '
    'her curly hair in a loose bun, sits on the bench on the RIGHT side of the frame holding her phone in one hand with '
    'its back facing the camera so the screen is not visible, the other hand resting on her knee. She looks tired but '
    'composed. ' + RUHIG_LESEN + ' '
    + links(62, LEER_GANZ.format(x='the plain light-grey wall above and the empty wooden bench below'))
    + ENDE))
add('e2', 2, '16:9', '1k', ['fig_elena'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Small bright apartment in Graz on a weekday morning: '
    'matte warm-white plaster wall, a small light wooden table with a cup of tea, soft daylight. '
    f'{ELENA}, in a soft light-grey cardigan over a white T-shirt, her curly hair loose, sits at the table on the '
    'RIGHT side of the frame holding her phone with its back facing the camera so the screen is not visible, the other '
    'hand around the tea cup. She looks at the phone with a soft, pleased smile, lips closed. ' + RUHIG + ' '
    + links(62, LEER_GANZ.format(x='the plain plaster wall above and the empty wooden table top below'))
    + ENDE))
add('e3', 2, '16:9', '1k', ['fig_elena'], (
    f'Photorealistic lifestyle photo, 16:9, eye-level camera. Indoor thermal pool of {SPA} on a quiet weekday morning: '
    'natural travertine walls, warm soft indirect light, gentle steam rising above calm turquoise water, a few empty '
    f'linen loungers softly blurred in the background on the right. {ELENA}, her curly hair pinned up, in a simple '
    'dark-green one-piece swimsuit, stands in the water up to her shoulders on the RIGHT side of the frame, forearms '
    'resting on the pool edge, completely relaxed, with a calm, peaceful, soft smile. Modest framing, only head, '
    'shoulders and forearms above the water. ' + RUHIG + ' '
    + links(62, LEER_OBEN.format(x='soft steam and the plain travertine wall', y='the calm water surface'))
    + 'Quiet, restorative mood. ' + ENDE))
add('creator', 2, '16:9', '2k', ['fig_elena'], (
    f'Photorealistic behind-the-scenes photo, 16:9, eye-level camera. Relaxation area of {SPA}: linen loungers with '
    f'soft blankets, a small travertine side table with herbal tea. {ELENA}, in a thick white bathrobe, sits on a '
    'lounger in the middle of the frame holding a tea cup, looking ahead with a calm, soft smile. At the RIGHT edge of '
    'the frame, a young female content creator (about 25, dark bob, black blazer), seen from behind over her shoulder, '
    'films the scene with a phone on a small handheld gimbal; the phone shows its back to the camera, the screen is '
    'not visible. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Elena and the lounger are in the middle of the frame, the creator at the right edge. '
    'The left third of the frame is completely calm and empty: only the warm sand-coloured plaster wall and a ceramic '
    'vase with dried pampas grass at the far left; no person there. ' + ENDE))

# ---------------------------------------------------------------- Phase 3: mit Raum aus c4 bzw. c5 (letzte Referenz)
add('c6', 3, '16:9', '1k', ['fig_carla', 'c5'], (
    f'Photorealistic lifestyle photo, 16:9, eye-level camera. Relaxation area of {SPA} on a January afternoon. The '
    'same three young women as in reference image 2 (keep their faces and hair exactly): Carla, the woman from '
    'reference image 1 (long honey-blonde wavy hair), her sister (honey-blonde ponytail) and her best friend '
    '(dark-brown sleek bob), all in thick white bathrobes, sit side by side on wide linen loungers with cups of herbal '
    'tea and small bowls of a light lunch on a travertine side table, talking quietly. ' + RUHIG_ALLE + ' '
    'COMPOSITION IS ESSENTIAL: Carla\'s face is at about 52 percent from the left edge, the sister\'s at about 68 '
    'percent, the friend\'s at about 84 percent, all in the upper half. '
    + LEER_OBEN.format(x='the warm sand-coloured plaster wall with soft light', y='a linen lounger with a folded blanket')
    + ENDE))
add('e4', 3, '16:9', '1k', ['fig_elena', 'fig_nora', 'c4'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. The same day-spa reception as in reference image 3 (keep '
    f'the room, the oak desk with travertine top, the pampas grass and the light). {ELENA}, in a dark-green wool coat, '
    'her curly hair still slightly damp, a canvas tote bag on her shoulder, stands at the desk looking relaxed, with a '
    f'calm, friendly smile, lips closed. {NORA} stands behind the desk on the RIGHT, smiling softly at her. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Elena\'s face is at about 56 percent from the left edge, Nora\'s face at about 80 '
    'percent, both in the upper half. '
    + LEER_OBEN.format(x='the warm sand-coloured plaster wall with soft light', y='the oak floor')
    + ENDE))
add('cover', 3, '4:5', '2k', ['fig_carla', 'fig_nora', 'c4'], (
    'Photorealistic editorial cover photo, 4:5, eye-level camera. The reception and lounge of the day spa from '
    'reference image 3 (keep its warm sand-coloured plaster, light oak, travertine and pampas grass), soft warm winter '
    f'light. In the foreground, slightly right of centre, {CARLA}, looking at the camera with a calm, soft, genuine '
    'smile, lips closed, wearing a camel wool coat worn open over a burgundy fine-knit sweater and tailored cream '
    'trousers, holding a small cream gift envelope tied with a satin ribbon (no writing). Framed from the top of her '
    f'head to mid-thigh, her face in the upper third. In the soft-focus background on the left, {NORA} stands behind '
    'the reception desk, smiling softly. Modest, elegant, calm premium mood, no exaggerated emotion. ' + ENDE))
add('abschluss', 3, '9:16', '2k', ['fig_elena', 'fig_nora', 'c4'], (
    'Photorealistic portrait photo, 9:16, eye-level camera. The reception of the day spa from reference image 3 (keep '
    f'the oak desk with travertine top, the pampas grass and the warm light). {ELENA}, in a dark-green wool coat, '
    f'stands in front of the desk, and {NORA} stands right beside her, slightly behind, holding a tablet with its back '
    'facing the camera. Both look at the camera with calm, soft, genuine smiles, lips closed. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: both women are close together in the CENTRAL 60 percent of the frame width, faces in '
    'the upper 40 percent, framed from head to knees. ' + ENDE))

if __name__ == '__main__':
    out = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '.', 'prompts.json')
    json.dump(P, open(out, 'w'), ensure_ascii=False, indent=1)
    kosten = {'1k': 1.25, '2k': 2.0}
    for p in P:
        print(f"{p['phase']} {p['name']:11s} {p['aspect']:5s} {p['res']}  refs={p['refs']}  {len(p['prompt'])} Zeichen")
    print(len(P), 'Bilder, geschätzt', sum(kosten[p['res']] for p in P), 'Credits')
