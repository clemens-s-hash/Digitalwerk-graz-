# Bildplan Broschüre 07 Medical Retreats – 17 Higgsfield-Prompts (gpt_image_2_6, quality high), ruhige, natürliche Mimik
# Aufruf: python3 -I design/bildplan_medical.py [ZIELORDNER]  → schreibt prompts.json (name, phase, aspect, res, refs, prompt)
# Phase 1 Porträts, Phase 2 Szenen (Ref = Porträts), Phase 3 mit dem Empfangsraum aus r6 als zusätzlicher Referenz.
import json, os

ENDE = ('Physically plausible poses and proportions, anatomically correct hands with exactly five fingers each, '
        'natural skin texture. No mirrors and no reflective glass anywhere in the frame. '
        'No text, no letters, no numbers, no logos, no watermark.')
RUHIG = ('Natural, candid, understated expression: a calm, soft, genuine smile with lips closed, relaxed shoulders '
         'and hands. No hand on her chin, mouth, cheek, heart or chest, no pointing, no wide laugh, no exaggerated '
         'emotion. Serious, premium editorial mood, still warm and friendly.')
RUHIG_LESEN = ('She reads attentively with a calm, neutral-friendly face, eyes on the phone, lips relaxed. Natural and '
               'candid, like an unposed moment: no hand on her chin, no lip biting, no glance to the side, no '
               'theatrical thinking gesture. Serious, premium editorial mood.')
RONJA = 'Ronja, the 27-year-old woman from reference image 1 (copper-auburn shoulder-length hair with a centre parting, green-hazel eyes)'
LEONIE = 'Leonie, the 25-year-old woman from reference image 1 (long straight dark-brown hair with a centre parting, dark-brown eyes)'
VALERIE = 'Valerie, the guest host from reference image 2 (light-brown hair in a neat low bun, sage-green linen jacket, no name badge)'
HAUS = ('a modern medical retreat on Lake Wörthersee in Carinthia: calm alpine-Scandinavian design, light oak, '
        'white lime-plaster walls, natural linen, pale travertine stone, eucalyptus in ceramic vases, soft daylight')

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

# ---------------------------------------------------------------- Phase 1: Porträts
add('fig_ronja', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Ronja, a young Austrian start-up founder from Vienna who must clearly look between 25 and 27 years old, '
    'copper-auburn shoulder-length hair with a centre parting, tucked behind one ear, green-hazel eyes, clear natural '
    'skin, light natural makeup, wearing a navy fine-knit crewneck sweater over a white collared shirt and small gold '
    'hoop earrings.')))
add('fig_leonie', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Leonie, a young Austrian law trainee from Vienna who must clearly look between 23 and 25 years old, long '
    'straight dark-brown hair with a centre parting, dark-brown eyes, clear natural skin, minimal makeup, wearing a '
    'soft light-grey merino turtleneck and small gold stud earrings.')))
add('fig_valerie', 1, '3:4', '1k', [], PORTRAIT.format(wer=(
    'Valerie, the guest host of a modern medical retreat on Lake Wörthersee, who must clearly look between 24 and 26 '
    'years old, light-brown hair in a neat low bun, blue-grey eyes, fresh natural skin, light natural makeup, wearing '
    'a tailored sage-green linen jacket over a white top, no name badge.')))

# ---------------------------------------------------------------- Phase 2: Szenen Ronja (Ref 1 = Ronja, 2 = Valerie)
add('r1', 2, '16:9', '1k', ['fig_ronja'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Bright modern loft office of a small start-up in Vienna '
    'in the early evening, warm desk lamp, white brick wall, a few green plants on the far right. '
    f'{RONJA}, in a navy fine-knit sweater over a white collared shirt, sits at her oak desk on the RIGHT side of the '
    'frame in front of an open laptop; the camera sees only the back of the laptop lid, the screen is not visible. A '
    'cup of cold coffee beside her. She leans back slightly in her chair, hands resting on the desk, looking at the '
    'laptop with a calm, slightly tired but friendly face and a faint soft smile. ' + RUHIG + ' '
    + links(62, LEER_OBEN.format(x='the plain white brick wall in warm evening light', y='the empty oak desk top'))
    + ENDE))
add('r2', 2, '16:9', '1k', ['fig_ronja'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Small balcony of a Viennese old-building apartment in '
    'the evening at blue hour, warm light from the open balcony door behind her (no glass visible), a few potted '
    f'herbs on the far right. {RONJA}, in a cream wool cardigan over a navy sweater, sits in a wooden balcony chair '
    'on the RIGHT side of the frame holding her phone in one hand at a natural reading height with its back facing '
    'the camera so the screen is not visible, the other hand resting on her lap. ' + RUHIG_LESEN + ' '
    + links(64, LEER_GANZ.format(x='the plain cream facade wall of the building above and the plain balcony floor '
                                   'below, in soft dusk light'))
    + ENDE))
add('r3', 2, '16:9', '1k', ['fig_ronja'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Bright minimalist office kitchen in Vienna in the '
    'morning: plain warm-white plaster wall, a light oak counter, a white ceramic coffee cup. '
    f'{RONJA}, in a navy fine-knit sweater over a white collared shirt, stands leaning against the counter on the '
    'RIGHT side of the frame, holding her phone with its back facing the camera so the screen is not visible, the '
    'other hand holding the coffee cup. She looks at the phone with a quiet, pleased smile, lips closed, eyebrows '
    'relaxed. ' + RUHIG + ' '
    + links(64, LEER_GANZ.format(x='the plain plaster wall above and the empty oak counter top below'))
    + ENDE))
add('r4', 2, '16:9', '1k', ['fig_ronja'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Cosy Viennese apartment in the evening, warm pendant '
    f'light, white walls, a small pale oak dining table with a cup of tea. {RONJA}, in a cream wool cardigan over a '
    'navy sweater, sits at the table in front of an open laptop; the camera sees only the back of the laptop lid, the '
    'screen is not visible. One hand rests on the trackpad, she looks at the screen with a calm, content smile, lips '
    'closed. ' + RUHIG + ' '
    + links(62, LEER_OBEN.format(x='a warm white wall', y='the empty oak table top'))
    + ENDE))
add('r5', 2, '16:9', '1k', ['fig_ronja'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Early October morning at Lake Wörthersee in Carinthia: '
    'a long wooden jetty, soft morning mist drifting over the calm turquoise-grey water, autumn-coloured forested '
    f'hills faintly visible in the mist. {RONJA}, in a thick cream knit cardigan over soft grey loungewear, a light '
    'wool blanket around her shoulders, sits at the end of the jetty on the RIGHT side of the frame holding a cup of '
    'tea in both hands, looking out over the lake with a calm, peaceful, soft smile. ' + RUHIG + ' '
    + links(62, LEER_OBEN.format(x='soft morning mist over the water and pale sky', y='the wooden planks of the jetty'))
    + 'Quiet, restorative mood. ' + ENDE))
add('r6', 2, '16:9', '1k', ['fig_ronja', 'fig_valerie'], (
    f'Photorealistic lifestyle photo, 16:9, eye-level camera. Reception of {HAUS}. On the right, wide wooden doors '
    'stand fully open (no glass visible) to a terrace with a view of the turquoise lake and autumn hills. '
    f'{RONJA}, in a long camel wool coat over a navy sweater, a small suitcase beside her, stands at the light oak '
    'reception desk with a pale travertine top, looking at Valerie with a calm, friendly smile, lips closed. '
    f'{VALERIE} stands behind the desk on the RIGHT, smiling softly at her. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Ronja\'s face is at about 56 percent from the left edge, Valerie\'s face at about 80 '
    'percent, both in the upper half. '
    + LEER_OBEN.format(x='the white lime-plaster wall with soft daylight', y='the oak floor and the small suitcase')
    + ENDE))

# ---------------------------------------------------------------- Phase 2: Szenen Leonie
add('l1', 2, '16:9', '1k', ['fig_leonie'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Late evening in a classic Viennese law office: a '
    'dark-green painted wall, a warm brass desk lamp, a heavy wooden desk, on the far right stacks of plain beige '
    f'file folders without any labels. {LEONIE}, in a white blouse and a charcoal blazer, sits at the desk on the '
    'RIGHT side of the frame holding her phone in one hand with its back facing the camera so the screen is not '
    'visible, the other hand resting on the desk. She looks tired but composed. ' + RUHIG_LESEN + ' '
    + links(62, LEER_GANZ.format(x='the plain dark-green wall above and the empty wooden desk top below'))
    + ENDE))
add('l2', 2, '16:9', '1k', ['fig_leonie'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Small bright Viennese kitchen on a Sunday morning: '
    'matte warm-white plaster wall, a light wooden counter, a white coffee cup, soft daylight. '
    f'{LEONIE}, in a soft light-grey merino turtleneck, stands at the counter on the RIGHT side of the frame, holding '
    'her phone with its back facing the camera so the screen is not visible, the other hand around the coffee cup. '
    'She looks at the phone with a soft, pleased smile, lips closed. ' + RUHIG + ' '
    + links(62, LEER_GANZ.format(x='the plain plaster wall above and the empty wooden counter top below'))
    + ENDE))
add('l3', 2, '16:9', '1k', ['fig_leonie'], (
    f'Photorealistic lifestyle photo, 16:9, eye-level camera. Bright guest room of {HAUS} on a clear winter morning: '
    'a white linen bed, light oak, on the right wide wooden balcony doors stand fully open (no glass visible) to a '
    f'view of the calm lake and soft hills, sunlight falling across the bed. {LEONIE}, in a soft white waffle '
    'bathrobe, sits on the edge of the bed on the RIGHT side of the frame with a cup of tea in both hands, looking '
    'out at the lake with a quiet, rested smile, lips closed. ' + RUHIG + ' '
    + links(62, LEER_OBEN.format(x='the white lime-plaster wall with soft morning sunlight', y='the white linen bed cover'))
    + ENDE))
add('zielgruppe', 2, '16:9', '2k', [], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. Four stylish young women between 22 and 27 years old, '
    'of diverse backgrounds, sit together on the sunny wooden lakeside terrace of a modern retreat on Lake Wörthersee '
    'in early autumn, on linen loungers with soft wool blankets, holding cups of tea, talking quietly. Background: '
    'the turquoise lake and autumn-coloured hills, softly blurred. They wear relaxed elegant clothes: cream knit '
    'cardigan, camel coat, soft grey cashmere, white linen shirt. Calm, natural, genuine friendship mood with soft '
    'smiles, no wide laughs, no exaggerated gestures; all four faces clearly visible. Physically plausible poses and '
    'proportions, anatomically correct hands with exactly five fingers each, natural skin texture. No mirrors and no '
    'reflective glass anywhere in the frame, no sunglasses. No text, no letters, no numbers, no logos, no watermark.'))
add('creator', 2, '16:9', '2k', ['fig_leonie'], (
    f'Photorealistic behind-the-scenes photo, 16:9, eye-level camera. Relaxation room of {HAUS}: linen loungers with '
    'wool blankets, wide wooden doors fully open (no glass visible) to the lake, a small table with herbal tea. '
    f'{LEONIE}, in a soft white waffle bathrobe, sits on a lounger in the middle of the frame holding a tea cup, '
    'looking towards the lake with a calm, soft smile. At the RIGHT edge of the frame, a young female content '
    'creator (about 25, dark bob, black blazer), seen from behind over her shoulder, films the scene with a phone on '
    'a small handheld gimbal; the phone shows its back to the camera, the screen is not visible. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Leonie and the lounger are in the middle of the frame, the creator at the right edge. '
    'The left third of the frame is completely calm and empty: only the white lime-plaster wall and a ceramic vase '
    'with eucalyptus at the far left; no person there. ' + ENDE))

# ---------------------------------------------------------------- Phase 3: mit Raum aus r6 (Ref 3 = r6)
add('l4', 3, '16:9', '1k', ['fig_leonie', 'fig_valerie', 'r6'], (
    'Photorealistic lifestyle photo, 16:9, eye-level camera. The same reception as in reference image 3 (keep the '
    'room, the oak desk with travertine top, the open wooden doors to the lake and the light), now on a bright winter '
    f'morning. {LEONIE}, in a long light-grey wool coat with a cream scarf, a small suitcase beside her, stands at '
    f'the desk looking rested, with a calm, friendly smile, lips closed. {VALERIE} stands behind the desk on the '
    'RIGHT, smiling softly at her. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: Leonie\'s face is at about 56 percent from the left edge, Valerie\'s face at about 80 '
    'percent, both in the upper half. '
    + LEER_OBEN.format(x='the white lime-plaster wall with soft daylight', y='the oak floor and the small suitcase')
    + ENDE))
add('cover', 3, '4:5', '2k', ['fig_ronja', 'fig_valerie', 'r6'], (
    'Photorealistic editorial cover photo, 4:5, eye-level camera. The lobby and reception of the medical retreat '
    'from reference image 3 (keep its light oak, white lime-plaster walls, travertine and eucalyptus), wide wooden '
    'doors fully open (no glass) to the turquoise lake and autumn hills in soft daylight. In the foreground, slightly '
    f'right of centre, {RONJA}, looking at the camera with a calm, soft, genuine smile, lips closed, wearing a navy '
    'fine-knit sweater, a long camel wool coat worn open and tailored cream trousers, holding a leather weekend bag. '
    'Framed from the top of her head to mid-thigh, her face in the upper third. In the soft-focus background on the '
    f'left, {VALERIE} stands behind the reception desk, smiling softly. Modest, elegant, calm premium mood, no '
    'exaggerated emotion. ' + ENDE))
add('abschluss', 3, '9:16', '2k', ['fig_leonie', 'fig_valerie', 'r6'], (
    'Photorealistic portrait photo, 9:16, eye-level camera. The reception of the medical retreat from reference '
    'image 3 (keep the oak desk with travertine top, the eucalyptus and the soft daylight). '
    f'{LEONIE}, in a long light-grey wool coat with a cream scarf, stands in front of the desk, and {VALERIE} stands '
    'right beside her, slightly behind, holding a tablet with its back facing the camera. Both look at the camera '
    'with calm, soft, genuine smiles, lips closed. ' + RUHIG + ' '
    'COMPOSITION IS ESSENTIAL: both women are close together in the CENTRAL 60 percent of the frame width, faces in '
    'the upper 40 percent, framed from head to knees. ' + ENDE))

if __name__ == '__main__':
    import sys; out = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '.', 'prompts.json')
    json.dump(P, open(out, 'w'), ensure_ascii=False, indent=1)
    kosten = {('1k',): 1.25, ('2k',): 2.0}
    summe = sum(kosten[(p['res'],)] for p in P)
    for p in P:
        print(f"{p['phase']} {p['name']:11s} {p['aspect']:5s} {p['res']}  refs={p['refs']}  {len(p['prompt'])} Zeichen")
    print(len(P), 'Bilder, geschätzt', summe, 'Credits')
