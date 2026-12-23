"""Nubo-Broschüren v11.0 für drei Nischen, gebaut aus der Friseur-Druck-PDF v10.5 (14.12.2026).

Auftrag des Gründers: „Übernimm das Design der Broschüre (1:1), wir erstellen noch 2 weitere mit grundsätzlich
gleichem Inhalt … wo in dieser Broschüre über Beauty gesprochen wird, in den anderen anpassen. Bilder im
Hintergrund anpassen … Sport und Recovery … Hotels / Retreats.“

  Beauty               = v10.5 unverändert (nur neuer Dateiname).
  Sport und Recovery   = v10.5, Hintergrundbilder Seite 4, 6, 8 neu (Pilates, Kältekammer, Rotlichtliege),
                         Texte nur dort angepasst, wo Beauty im Vordergrund stand.
  Hotels und Retreats  = v10.5, Hintergrundbilder Seite 4, 6, 8 neu (Hotel-Spa, Bali, Alpen im Winter),
                         „Studio“ wird „Hotel“, „Haus“ oder „Partner“, „Besuch“ beim Hotel wird „Aufenthalt“,
                         Angebote: Late Checkout oder Massage, Upgrade bei freiem Zimmer.

Methode (wie v10.1 Seite 9):
  1. In der v10.5 wird jede zu ändernde Zeile über ihren Text gefunden. Ihre Schrift, Größe, Farbe, Deckung
     (auch die Deckung der Gruppe, in der sie liegt) und Sperrung werden aus der PDF gemessen.
  2. Aus der alten Zeile werden nur die Operatoren entfernt, die Schrift zeichnen (Tj/TJ). Farbe, Schrift und
     Lage im Grafikzustand bleiben, damit nachfolgende Zeilen unverändert bleiben.
  3. Die neuen Zeilen setzt Chromium mit denselben Schriftdateien (Cormorant Garamond, Jost), derselben Größe,
     Farbe, Deckung und Sperrung, an dieselbe Kante und auf dieselbe Grundlinie (zwei Durchläufe: messen und
     korrigieren). Die Überlagerung kommt als Formular auf die Seite, ohne Soft-Masken.
  4. Die drei Hintergrundbilder (X28, X60, X82) bekommen neue JPEG-Daten gleicher Größe (filterbilder_v110.py).
  Lackform: nur Seite 1, die ist in allen Nischen gleich → Kopie der v10.5-Lackform.

Aufruf (aus lunora/broschueren):  python3 design/bearbeite_nischen_v110.py
"""
import io
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile

import fitz
import pikepdf
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import filterbilder_v110 as bilder  # noqa: E402

EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.5_Druck.pdf')
LACK = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.5_Lackform.pdf')
FONTS = os.path.join(HIER, 'fonts')
MM = 72 / 25.4

SCHRIFTEN = {  # BaseFont ohne Präfix → (Familie, Gewicht, Stil, Datei)
    'CormorantGaramondLight-LightItalic': ('Cormorant Garamond', 300, 'italic', 'cormorant-garamond-latin-300-italic.woff2'),
    'CormorantGaramondLight-Italic': ('Cormorant Garamond', 400, 'italic', 'cormorant-garamond-latin-400-italic.woff2'),
    'CormorantGaramondLight-Light': ('Cormorant Garamond', 300, 'normal', 'cormorant-garamond-latin-300-normal.woff2'),
    'CormorantGaramondLight-Regular': ('Cormorant Garamond', 400, 'normal', 'cormorant-garamond-latin-400-normal.woff2'),
    'Jost-Regular': ('Jost', 400, 'normal', 'jost-latin-400-normal.woff2'),
    'Jost-Medium': ('Jost', 500, 'normal', 'jost-latin-500-normal.woff2'),
}
BILDSEITEN = {4: '/X28', 6: '/X60', 8: '/X82'}

# ---------------------------------------------------------------------------------------------------------
# Texte je Nische. Jede Änderung: Seite, alte Zeilen (exakt wie in der v10.5, eine Schrift), neue Zeilen.
# Ist „neu“ ein String, wird er auf die Breite der alten Zeilen umbrochen; „breite“ gibt eine andere Breite vor.
# ---------------------------------------------------------------------------------------------------------
SPORT = [
    dict(seite=2, alt=['gönnen sich bewusst Skin Care, Ästhetik, Wellness und', 'Bewegung, oft an mehreren Orten.'],
         neu=['gönnen sich bewusst Bewegung, Recovery, Wellness', 'und Skin Care, oft an mehreren Orten.']),
    dict(seite=3, alt=['Anna sammelt beim Pilates, bei dir und im Spa in einem Konto. Mit'],
         neu=['Anna sammelt bei dir, beim Friseur und im Spa in einem Konto. Mit']),
    dict(seite=4, alt=['Mitglieder sammeln Punkte für Skin Care, Ästhetik,', 'Wellness und Bewegung und finden Orte, an die sie'],
         neu=['Mitglieder sammeln Punkte für Bewegung, Recovery,', 'Wellness und Skin Care und finden Orte, an die sie']),
    dict(seite=5, alt=['nubobalance verbindet Skin Care und Ästhetik für Gesicht, Haare und',
                       'Körper mit Wellness, Bewegung und Longevity. Mitglieder sammeln',
                       'bei jedem Besuch Punkte, steigen in Stufen auf und entdecken dabei',
                       'ausgewählte Studios.'],
         neu='nubobalance verbindet Bewegung und Recovery mit Skin Care und Ästhetik, Wellness und Longevity. '
             'Mitglieder sammeln bei jedem Besuch Punkte, steigen in Stufen auf und entdecken dabei ausgewählte '
             'Studios.'),
    dict(seite=9, alt=['Punkte ein. Zum Beispiel ein', 'Hair Treatment während der', 'Einwirkzeit.'],
         neu=['Punkte ein. Zum Beispiel eine', 'private Schnupperstunde zum', '10er-Block.']),
    dict(seite=9, alt=['beliebten Terminen.'], neu=['beliebten Kursen.']),
]

HOTELS = [
    dict(seite=2, alt=['gönnen sich bewusst Skin Care, Ästhetik, Wellness und', 'Bewegung, oft an mehreren Orten.'],
         neu=['gönnen sich bewusst Auszeiten, Wellness, Skin Care', 'und Bewegung, oft an mehreren Orten.']),
    dict(seite=2, alt=['eigenes Treueprogramm lohnt sich für ein einzelnes Studio kaum.'],
         neu=['eigenes Treueprogramm lohnt sich für ein einzelnes Haus kaum.']),
    dict(seite=3, alt=['nubobalance verbindet ausgewählte Studios zu einem Programm für',
                       'Body Care. Deine Gäste sammeln bei dir Punkte, steigen in Stufen auf',
                       'und werden dafür belohnt, dass sie sich etwas Gutes tun. Wer über',
                       'dich eingeladen wird, startet mit 200 Punkten geschenkt und erreicht',
                       'die nächste Stufe schneller.'],
         neu='nubobalance verbindet ausgewählte Hotels und Studios zu einem Programm für Body Care. Deine Gäste '
             'sammeln bei dir Punkte, steigen in Stufen auf und werden dafür belohnt, dass sie sich etwas Gutes '
             'tun. Wer über dich eingeladen wird, startet mit 200 Punkten geschenkt und erreicht die nächste '
             'Stufe schneller.'),
    dict(seite=3, alt=['Jeder Besuch bringt Punkte und'], neu=['Jeder Aufenthalt bringt Punkte und']),
    dict(seite=3, alt=['finden dein Studio in der App.'], neu=['finden dein Hotel in der App.']),
    dict(seite=3, alt=['Anna sammelt beim Pilates, bei dir und im Spa in einem Konto. Mit',
                       'jeder Stufe öffnen sich neue Angebote, auch deine.'],
         neu=['Anna sammelt beim Pilates, beim Friseur und bei dir in einem Konto.',
              'Mit jeder Stufe öffnen sich neue Angebote, auch deine.']),
    dict(seite=4, alt=['FÜR STUDIOS'], neu=['FÜR HOTELS']),
    dict(seite=4, alt=['Mitglieder sammeln Punkte für Skin Care, Ästhetik,', 'Wellness und Bewegung und finden Orte, an die sie'],
         neu=['Mitglieder sammeln Punkte für Auszeiten, Wellness,', 'Skin Care und Bewegung und finden Orte, an die sie']),
    dict(seite=4, alt=['ausgewählte Studios ein.'], neu=['ausgewählte Hotels ein.']),
    dict(seite=5, alt=['nubobalance verbindet Skin Care und Ästhetik für Gesicht, Haare und',
                       'Körper mit Wellness, Bewegung und Longevity. Mitglieder sammeln',
                       'bei jedem Besuch Punkte, steigen in Stufen auf und entdecken dabei',
                       'ausgewählte Studios.'],
         neu='nubobalance verbindet Hotels und Retreats mit Skin Care und Ästhetik, Wellness, Bewegung und '
             'Longevity. Mitglieder sammeln bei jedem Besuch Punkte, steigen in Stufen auf und entdecken dabei '
             'ausgewählte Hotels und Studios.'),
    dict(seite=5, alt=['FÜR DEIN STUDIO HEISST DAS'], neu=['FÜR DEIN HOTEL HEISST DAS']),
    dict(seite=6, alt=['Was dein Studio'], neu=['Was dein Hotel']),
    dict(seite=6, alt=['Deine Gäste sammeln bei jedem', 'Besuch Punkte und sehen, wie nah',
                       'die nächste Stufe ist. Ein guter', 'Grund wiederzukommen.'],
         neu='Deine Gäste sammeln bei jedem Aufenthalt Punkte und sehen, wie nah die nächste Stufe ist. '
             'Ein guter Grund wiederzukommen.'),
    dict(seite=6, alt=['entdecken dein Studio in der App,'], neu=['entdecken dein Hotel in der App,']),
    dict(seite=6, alt=['Dabei sind nur Studios, die'], neu=['Dabei sind nur Häuser, die']),
    dict(seite=7, alt=['Im Studio ändert sich wenig. Deine Gäste bezahlen wie bisher bei dir.'],
         neu=['Im Hotel ändert sich wenig. Deine Gäste bezahlen wie bisher bei dir.']),
    dict(seite=7, alt=['Nach dem Besuch bestätigst du ihn mit einem Tipp am Handy. Dein Gast bekommt',
                       'seine Punkte sofort.'],
         neu='Nach dem Aufenthalt bestätigst du ihn mit einem Tipp am Handy. Dein Gast bekommt seine Punkte '
             'sofort.',
         breite='Du lädst deine Gäste ein, der Aufsteller hilft dabei. Mit deiner Einladung starten sie'),
    dict(seite=7, alt=['Besuch.'], neu=['Aufenthalt.']),
    dict(seite=8, alt=['Vor deiner Zusage bekommst du sie schriftlich, passend zu deinem Studio.'],
         neu=['Vor deiner Zusage bekommst du sie schriftlich, passend zu deinem Hotel.']),
    dict(seite=9, alt=['Mitglieder lösen ihre Punkte für Angebote ein. Jedes Studio bringt dafür'],
         neu=['Mitglieder lösen ihre Punkte für Angebote ein. Jedes Hotel bringt dafür']),
    dict(seite=9, alt=['Hair Treatment während der', 'Einwirkzeit.'], neu=['Late Checkout oder eine', 'Massage.']),
    dict(seite=9, alt=['Beispiel Vorrang bei', 'beliebten Terminen.'], neu=['Beispiel ein Upgrade, wenn', 'ein Zimmer frei ist.']),
    dict(seite=9, alt=['Im Hintergrund ist jeder Punkt dem Studio zugeordnet, in dem er',
                       'gesammelt wurde. Lösen Gäste ihre Punkte in einem anderen Studio ein,',
                       'bündeln wir den Anteil aus diesen Buchungen und schreiben einen Teil',
                       'davon als Bonus den Studios gut, in denen gesammelt wurde. Wie viel an',
                       'dich geht, richtet sich nach deinem Anteil an allen Punkten des Gastes.'],
         neu='Im Hintergrund ist jeder Punkt dem Partner zugeordnet, bei dem er gesammelt wurde. Lösen Gäste '
             'ihre Punkte woanders ein, bündeln wir den Anteil aus diesen Buchungen und schreiben '
             'einen Teil davon als Bonus den Partnern gut, bei denen gesammelt wurde. Wie viel an dich geht, '
             'richtet sich nach deinem Anteil an allen Punkten des Gastes.'),
    dict(seite=10, alt=['Die ersten Studios in jedem Gebiet starten als Gründungspartner. Diesen'],
         neu=['Die ersten Hotels in jedem Gebiet starten als Gründungspartner. Diesen']),
    dict(seite=11, alt=['nubobalance in deinem Studio'], neu=['nubobalance in deinem Hotel']),
    dict(seite=11, alt=['ein paar Bilder und die Eckdaten deines Studios'],
         neu=['ein paar Bilder und die Eckdaten deines Hotels']),
]

NISCHEN = [
    # (Dateiname, Änderungen, Bildschlüssel je Seite)
    ('Nubo_Broschuere_Beauty_v11.0', None, None),
    ('Nubo_Broschuere_Sport_Recovery_v11.0', SPORT, {4: 'sr4', 6: 'sr6', 8: 'sr8'}),
    ('Nubo_Broschuere_Hotels_Retreats_v11.0', HOTELS, {4: 'h4', 6: 'h6', 8: 'h8'}),
]


# ---------- PDF lesen: jede Textzeile mit Behälter, Operatoren, Schrift, Farbe, Deckung ----------
def _mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2],
            a[2] * b[1] + a[3] * b[3], a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def _lauf(beh, res, ctm, gruppe, h, out, pfad):
    ops = list(pikepdf.parse_content_stream(beh))
    stapel, farbe, ca, schrift = [], (0, 0, 0), 1.0, (None, 0.0)
    i = 0
    while i < len(ops):
        o, op = ops[i]
        s = str(op)
        if s == 'q':
            stapel.append((ctm[:], farbe, ca))
        elif s == 'Q':
            ctm, farbe, ca = stapel.pop()
        elif s == 'cm':
            ctm = _mul([float(v) for v in o], ctm)
        elif s == 'gs':
            g = res.ExtGState[str(o[0])]
            if '/ca' in g:
                ca = float(g.ca)
        elif s == 'rg' or (s in ('sc', 'scn') and len(o) == 3):
            farbe = tuple(float(v) for v in o)
        elif s == 'g':
            farbe = (float(o[0]),) * 3
        elif s == 'Tf':
            schrift = (str(o[0]), float(o[1]))
        elif s == 'BT':
            j, tm = i, None
            while str(ops[j][1]) != 'ET':
                oo, pp = ops[j]
                p = str(pp)
                if p == 'Tm' and tm is None:
                    tm = [float(v) for v in oo]
                elif p == 'Tf':
                    schrift = (str(oo[0]), float(oo[1]))
                elif p == 'rg' or (p in ('sc', 'scn') and len(oo) == 3):
                    farbe = tuple(float(v) for v in oo)
                elif p == 'g':
                    farbe = (float(oo[0]),) * 3
                elif p == 'gs':
                    g = res.ExtGState[str(oo[0])]
                    if '/ca' in g:
                        ca = float(g.ca)
                j += 1
            m = _mul(tm or [1, 0, 0, 1, 0, 0], ctm)
            basis = str(res.Font[schrift[0]].BaseFont).split('+')[-1].lstrip('/')
            out.append(dict(beh=beh, pfad=pfad, start=i, ende=j, x=m[4], y=h - m[5], basis=basis,
                            groesse=schrift[1] * abs(m[3]), farbe=farbe, alpha=gruppe * ca))
            i = j
        elif s == 'Do':
            x = res.XObject[str(o[0])]
            if x.Subtype == '/Form':
                fm = [float(v) for v in x.get('/Matrix', [1, 0, 0, 1, 0, 0])]
                _lauf(x, x.get('/Resources', res), _mul(fm, ctm), gruppe * ca, h, out, pfad + [str(o[0])])
        i += 1


def bloecke(pdf, pn):
    pg = pdf.pages[pn]
    out = []
    _lauf(pg.obj, pg.Resources, [1, 0, 0, 1, 0, 0], 1.0, float(pg.mediabox[3]), out, [])
    return out


def zeilen(doc, pn):
    """fitz-Zeilen: (text, x, y, zeichen[(c, x, synthetisch)])"""
    out = []
    for b in doc[pn].get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            z = [(c['c'], c['origin'][0], c.get('synthetic', False)) for s in l['spans'] for c in s['chars']]
            t = ''.join(c for c, _, _ in z)
            o = l['spans'][0]['chars'][0]['origin'] if l['spans'][0]['chars'] else l['spans'][0]['origin']
            out.append((t, o[0], o[1], z))
    return out


def norm(t):
    return re.sub(r'\s+', '', t)


# ---------- Schriftmaße und Sperrung ----------
_TT = {}


def tt(basis):
    if basis not in _TT:
        f = TTFont(os.path.join(FONTS, SCHRIFTEN[basis][3]))
        _TT[basis] = (f.getBestCmap(), f['hmtx'].metrics, f['head'].unitsPerEm)
    return _TT[basis]


def vorschub(basis, c, groesse):
    cmap, hm, upm = tt(basis)
    g = cmap.get(ord(c))
    return hm[g][0] / upm * groesse if g else 0.5 * groesse


def sperrung(basis, groesse, zeichen):
    """Sperrung (pt) zwischen Buchstaben und zusätzlicher Wortabstand (pt) wie in CSS, aus den Glyphenlagen.

    Abstand je Paar aufeinanderfolgender Buchstaben: d = Abstand der Ursprünge − Vorschub des ersten Zeichens.
    Buchstabenpaare liegen bei d ≈ t, Wortpaare (mit oder ohne Leerzeichen-Glyphe) bei d ≈ Leerzeichen + 2t + ws.
    Bei gesperrten Versalien fügt fitz zwischen alle Buchstaben „synthetische“ Leerzeichen ein, deshalb wird
    nur nach Abstand getrennt, nicht nach diesen Markierungen.
    """
    echt = [(c, x) for c, x, s in zeichen if not s]
    sp = vorschub(basis, ' ', groesse)
    paare = []
    for k in range(1, len(echt)):
        a, b = echt[k - 1], echt[k]
        if a[0] == ' ' or b[0] == ' ':
            continue
        paare.append(b[1] - a[1] - vorschub(basis, a[0], groesse))
    for k in range(1, len(echt) - 1):          # über eine echte Leerzeichen-Glyphe hinweg
        a, m, b = echt[k - 1], echt[k], echt[k + 1]
        if m[0] == ' ' and a[0] != ' ' and b[0] != ' ':
            paare.append(b[1] - a[1] - vorschub(basis, a[0], groesse))
    if not paare:
        return 0.0, 0.0
    grenze = min(paare) + 0.4 * sp
    t = statistics.median([d for d in paare if d <= grenze])
    worte = [d - sp - 2 * t for d in paare if d > grenze]
    ws = statistics.median(worte) if worte else 0.0
    return t, ws


def breite(stil, text):
    b = sum(vorschub(stil['basis'], c, stil['groesse']) for c in text)
    return b + stil['t'] * (len(text) - 1) + stil['ws'] * text.count(' ')


def umbrechen(stil, text, maxb):
    out, z = [], ''
    for w in text.split(' '):
        probe = (z + ' ' + w).strip()
        if z and breite(stil, probe) > maxb + 0.3:
            out.append(z)
            z = w
        else:
            z = probe
    out.append(z)
    return out


# ---------- Änderungen planen ----------
def planen(pdf, doc, aenderungen):
    plan = {}
    cache = {}
    for a in aenderungen:
        pn = a['seite'] - 1
        if pn not in cache:
            cache[pn] = (bloecke(pdf, pn), zeilen(doc, pn))
        bl, zl = cache[pn]
        alte = []
        for t in a['alt']:
            treffer = [z for z in zl if norm(z[0]) == norm(t)]
            assert len(treffer) == 1, (a['seite'], t, len(treffer))
            z = treffer[0]
            b = min(bl, key=lambda e: (e['x'] - z[1]) ** 2 + (e['y'] - z[2]) ** 2)
            assert abs(b['x'] - z[1]) < 1.5 and abs(b['y'] - z[2]) < 1.5, (t, b['x'], z[1], b['y'], z[2])
            alte.append((z, b))
        z0, b0 = alte[0]
        for z, b in alte[1:]:
            assert b['basis'] == b0['basis'] and abs(b['groesse'] - b0['groesse']) < 0.01, (a, b['basis'])
            assert abs(z[1] - z0[1]) < 0.3, ('Zeilen nicht bündig', a['alt'])
        t, ws = sperrung(b0['basis'], b0['groesse'], z0[3])
        stil = dict(basis=b0['basis'], groesse=b0['groesse'], farbe=b0['farbe'], alpha=b0['alpha'], t=t, ws=ws)
        neu = a['neu']
        if isinstance(neu, str):
            maxb = max(breite(stil, z[0].strip()) for z, _ in alte)
            if 'breite' in a:
                maxb = breite(stil, a['breite'])
            neu = umbrechen(stil, neu, maxb)
            assert len(neu) <= len(alte), ('mehr Zeilen als vorher', a['seite'], neu)
        ys = [z[2] for z, _ in alte]
        dy = (ys[-1] - ys[0]) / (len(ys) - 1) if len(ys) > 1 else 0
        zeilen_neu = []
        for k, text in enumerate(neu):
            y = ys[k] if k < len(ys) else ys[-1] + (k - len(ys) + 1) * dy
            zeilen_neu.append(dict(text=text, x=z0[1], y=y, stil=stil))
        plan.setdefault(pn, []).append(dict(alt=alte, neu=zeilen_neu, stil=stil, a=a))
    return plan


# ---------- Überlagerung mit Chromium ----------
def html(zeilen_neu, korrektur, w, h):
    faces = ''.join(
        f'@font-face{{font-family:"{fam}";font-weight:{gew};font-style:{st};src:url("file://{FONTS}/{datei}")}}\n'
        for fam, gew, st, datei in SCHRIFTEN.values())
    teile = []
    for k, z in enumerate(zeilen_neu):
        s = z['stil']
        fam, gew, st, _ = SCHRIFTEN[s['basis']]
        r, g, b = (round(v * 255) for v in s['farbe'])
        dx, dy = korrektur.get(k, (0.0, 0.0))
        oben = z['y'] - 0.80 * s['groesse'] + dy
        teile.append(
            f'<div style="left:{z["x"] + dx:.3f}pt;top:{oben:.3f}pt;font-family:\'{fam}\';font-weight:{gew};'
            f'font-style:{st};font-size:{s["groesse"]:.4f}pt;letter-spacing:{s["t"]:.4f}pt;'
            f'word-spacing:{s["ws"]:.4f}pt;color:rgba({r},{g},{b},{s["alpha"]:.4f})">{z["text"]}</div>')
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>
{faces}@page{{size:{w}pt {h}pt;margin:0}}
html,body{{margin:0;background:transparent}}
body{{width:{w}pt;height:{h}pt;position:relative}}
div{{position:absolute;white-space:pre;line-height:1;font-kerning:normal}}
</style></head><body>{"".join(teile)}</body></html>'''


def render(text, ordner, name):
    hp, pp = os.path.join(ordner, name + '.html'), os.path.join(ordner, name + '.pdf')
    with open(hp, 'w', encoding='utf-8') as f:
        f.write(text)
    subprocess.run(['node', os.path.join(HIER, 'render_overlay.js'), hp, pp], check=True)
    return pp


def vermessen(pfad, zeilen_neu):
    d = fitz.open(pfad)
    zl = zeilen(d, 0)
    mess = {}
    for k, z in enumerate(zeilen_neu):
        kand = [m for m in zl if norm(m[0]) == norm(z['text']) and abs(m[2] - z['y']) < 12]
        assert len(kand) >= 1, ('nicht gefunden', z['text'])
        m = min(kand, key=lambda m: abs(m[1] - z['x']) + abs(m[2] - z['y']))
        echt = [c for c in m[3] if not c[2]]
        mess[k] = (m[1], m[2], echt[-1][1] + vorschub(z['stil']['basis'], echt[-1][0], z['stil']['groesse']) - m[1])
    return mess, (d[0].rect.width, d[0].rect.height)


def ueberlagerung(zeilen_neu, ordner, name, w, h):
    p = render(html(zeilen_neu, {}, w, h), ordner, name + '_1')
    mess, groesse = vermessen(p, zeilen_neu)
    korr = {k: (zeilen_neu[k]['x'] - mx, zeilen_neu[k]['y'] - my) for k, (mx, my, _) in mess.items()}
    p = render(html(zeilen_neu, korr, w, h), ordner, name + '_2')
    mess, groesse = vermessen(p, zeilen_neu)
    fehler = max(max(abs(zeilen_neu[k]['x'] - mx), abs(zeilen_neu[k]['y'] - my)) for k, (mx, my, _) in mess.items())
    return p, mess, fehler, groesse


# ---------- Bauen ----------
TEXT_OPS = ('Tj', 'TJ', "'", '"')


def bauen(name, aenderungen, bildschluessel, ordner):
    pdf = pikepdf.open(EIN)
    doc = fitz.open(EIN)
    plan = planen(pdf, doc, aenderungen)
    bericht = []
    # 1. alte Zeilen: nur die zeichnenden Operatoren entfernen
    weg = {}
    for pn, eintraege in plan.items():
        for e in eintraege:
            for z, b in e['alt']:
                weg.setdefault(b['beh'].objgen, (b['beh'], set()))[1].update(range(b['start'], b['ende'] + 1))
    for beh, idx in weg.values():
        ops = list(pikepdf.parse_content_stream(beh))
        rest = [(o, op) for k, (o, op) in enumerate(ops) if not (k in idx and str(op) in TEXT_OPS)]
        neu = pikepdf.unparse_content_stream(rest)
        if isinstance(beh, pikepdf.Page) or beh.get('/Type') == '/Page':
            pikepdf.Page(beh).obj.Contents = pdf.make_stream(neu)
        else:
            beh.write(neu)
    # 2. neue Zeilen als Überlagerung
    for pn, eintraege in sorted(plan.items()):
        pg = pdf.pages[pn]
        w, h = float(pg.mediabox[2]), float(pg.mediabox[3])
        zn = [z for e in eintraege for z in e['neu']]
        p, mess, fehler, groesse = ueberlagerung(zn, ordner, f'{name}_s{pn + 1}', w, h)
        assert abs(groesse[0] - w) < 0.05 and abs(groesse[1] - h) < 0.05, groesse
        ov = pikepdf.open(p)
        pg.add_overlay(pdf.copy_foreign(ov.pages[0].as_form_xobject()), pikepdf.Rectangle(0, 0, w, h))
        k = 0
        for e in eintraege:
            altb = max(breite(e['stil'], z[0].strip()) for z, _ in e['alt'])
            for z in e['neu']:
                bericht.append((pn + 1, z['text'], mess[k][2] / MM, altb / MM, e['stil']))
                k += 1
        bericht.append((pn + 1, f'Lagefehler nach Korrektur {fehler:.3f} pt', 0, 0, None))
    # 3. Hintergrundbilder
    if bildschluessel:
        for seite, key in bildschluessel.items():
            x = pdf.pages[seite - 1].Resources.XObject[BILDSEITEN[seite]]
            im = bilder.backen(key)
            assert im.size == (int(x.Width), int(x.Height)), (im.size, x.Width, x.Height)
            buf = io.BytesIO()
            im.save(buf, 'JPEG', quality=92, subsampling=0, dpi=(300, 300), optimize=True)
            x.write(buf.getvalue(), filter=pikepdf.Name.DCTDecode)
    pdf.remove_unreferenced_resources()
    pdf.save(os.path.join(HIER, name + '_Druck.pdf'))
    return plan, bericht


def vorschau(ein, aus):
    doc = fitz.open(ein)
    W, H, M, GAP = 686, 485, 40, 26

    def seite(i):
        p = doc[i]
        clip = fitz.Rect(3 * MM, 3 * MM, p.rect.width - 3 * MM, p.rect.height - 3 * MM)
        pix = p.get_pixmap(clip=clip, dpi=200)
        return Image.frombytes('RGB', (pix.w, pix.h), pix.samples).resize((W, H), Image.LANCZOS)

    reihen = [[None, 0]] + [[i, i + 1] for i in range(1, 11, 2)] + [[11, None]]
    C = Image.new('RGB', (2 * M + 2 * W, M * 2 + len(reihen) * H + (len(reihen) - 1) * GAP), (214, 209, 203))
    d = ImageDraw.Draw(C)
    try:
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
    except OSError:
        f = ImageFont.load_default()
    for r, (a, b) in enumerate(reihen):
        y = M + r * (H + GAP)
        for k, i in enumerate((a, b)):
            if i is not None:
                x = M + k * W
                C.paste(seite(i), (x, y))
                d.text((x + 8, y + H - 26), str(i + 1), fill=(110, 105, 100), font=f)
    C.save(aus)


def main():
    with tempfile.TemporaryDirectory() as ordner:
        for name, aenderungen, bs in NISCHEN:
            basis = os.path.join(HIER, name)
            if aenderungen is None:
                shutil.copyfile(EIN, basis + '_Druck.pdf')
                print(name, ': Kopie der v10.5')
            else:
                plan, bericht = bauen(name, aenderungen, bs, ordner)
                print(name)
                for s, t, b, altb, stil in bericht:
                    if stil is None:
                        print(f'   S{s:<2} {t}')
                    else:
                        warn = '  ⚠ breiter' if b > altb + 0.5 else ''
                        print(f'   S{s:<2} {b:6.1f} mm (alt max {altb:6.1f}) {stil["basis"]:<34} '
                              f'{stil["groesse"]:5.2f} pt t={stil["t"]:+.3f} ws={stil["ws"]:+.3f} | {t}{warn}')
            shutil.copyfile(LACK, basis + '_Lackform.pdf')
            vorschau(basis + '_Druck.pdf', basis + '_Vorschau.png')


if __name__ == '__main__':
    main()
