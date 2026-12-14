"""Zerlegt eine Seite einer fertigen PDF in Mal-Einheiten (Pfad, Text, Bild) mit sichtbarer Fläche
und baut daraus Varianten, in denen nur ausgewählte Einheiten gemalt werden.

Grundlage für das neue Format 220 × 180 mm (v11.3): Hintergrund (Fotos, Flächen, Höhenlinien) und
Vordergrund (Text, Karten, Symbole) werden getrennt skaliert und verschoben.

Eine Einheit ist ein Malbefehl:
  - Pfad: f, f*, S, B, … (ersetzt durch n, wenn sie wegfällt; ein Clip davor bleibt gültig)
  - Text: ein BT…ET-Block (die Textbefehle Tj/TJ fallen weg, Farb- und Schriftzustand bleibt)
  - Bild: Do eines Bild-XObjects (fällt ganz weg)
Form-XObjects werden durchlaufen; für eine Variante entstehen veränderte Kopien.
"""
import pikepdf

MALEN = {'f', 'F', 'f*', 'S', 's', 'B', 'B*', 'b', 'b*'}
TEXT_OPS = {'Tj', 'TJ', "'", '"'}


def _mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2],
            a[2] * b[1] + a[3] * b[3], a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def _pt(m, x, y):
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def _box(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def _schnitt(a, b):
    if a is None:
        return b
    if b is None:
        return a
    r = (max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]))
    return r if r[0] < r[2] and r[1] < r[3] else (r[0], r[1], r[0], r[1])


def einheiten(pdf, pn):
    """Liste von Einheiten: dict(id, weg=(Formnamen…), i=Op-Index, ende, art, box=(x0,y0,x1,y1), text_x)."""
    pg = pdf.pages[pn]
    out = []
    _lauf(pg.obj, pg.Resources, [1, 0, 0, 1, 0, 0], None, (), out)
    for k, e in enumerate(out):
        e['id'] = k
    return out


def _lauf(beh, res, ctm, clip, weg, out):
    ops = list(pikepdf.parse_content_stream(beh))
    stapel, pfad, w_clip, starts = [], [], None, []
    i = 0
    while i < len(ops):
        o, op = ops[i]
        s = str(op)
        if s == 'q':
            stapel.append((ctm[:], clip))
        elif s == 'Q':
            ctm, clip = stapel.pop()
        elif s == 'cm':
            ctm = _mul([float(v) for v in o], ctm)
        elif s in ('m', 'l'):
            if s == 'm':
                starts.append(len(pfad))
            pfad.append(_pt(ctm, float(o[0]), float(o[1])))
        elif s == 'c':
            pfad += [_pt(ctm, float(o[k]), float(o[k + 1])) for k in (0, 2, 4)]
        elif s in ('v', 'y'):
            pfad += [_pt(ctm, float(o[k]), float(o[k + 1])) for k in (0, 2)]
        elif s == 're':
            x, y, w, h = (float(v) for v in o)
            starts.append(len(pfad))
            pfad += [_pt(ctm, x, y), _pt(ctm, x + w, y), _pt(ctm, x, y + h), _pt(ctm, x + w, y + h)]
        elif s in ('W', 'W*'):
            w_clip = _box(pfad) if pfad else None
        elif s in MALEN or s == 'n':
            if s in MALEN and pfad:
                grenzen = (starts or [0]) + [len(pfad)]
                teilboxen = [_schnitt(_box(pfad[a:b]), clip) for a, b in zip(grenzen, grenzen[1:]) if b > a]
                out.append(dict(weg=weg, i=i, ende=i, art='pfad', op=s, box=_schnitt(_box(pfad), clip),
                                enden=(pfad[0], pfad[-1]), teilboxen=teilboxen))
            if w_clip is not None:
                clip = _schnitt(clip, w_clip)
            pfad, w_clip, starts = [], None, []
        elif s == 'BT':
            j, xs, ys = i, [], []
            tm = [1, 0, 0, 1, 0, 0]
            lm = tm[:]
            while str(ops[j][1]) != 'ET':
                oo, pp = ops[j]
                p = str(pp)
                if p == 'Tm':
                    tm = [float(v) for v in oo]
                    lm = tm[:]
                elif p == 'Td':
                    lm = _mul([1, 0, 0, 1, float(oo[0]), float(oo[1])], lm)
                    tm = lm[:]
                elif p in TEXT_OPS:
                    x, y = _pt(_mul(tm, ctm), 0, 0)
                    xs.append(x)
                    ys.append(y)
                j += 1
            if xs:
                b = (min(xs), min(ys), max(xs), max(ys))
                out.append(dict(weg=weg, i=i, ende=j, art='text', box=b))
            i = j
        elif s == 'Do':
            x = res.XObject[str(o[0])]
            if x.Subtype == '/Form':
                fm = [float(v) for v in x.get('/Matrix', [1, 0, 0, 1, 0, 0])]
                m2 = _mul(fm, ctm)
                bb = [float(v) for v in x.BBox]
                fclip = _schnitt(clip, _box([_pt(m2, bb[0], bb[1]), _pt(m2, bb[2], bb[1]),
                                             _pt(m2, bb[0], bb[3]), _pt(m2, bb[2], bb[3])]))
                _lauf(x, x.get('/Resources', res), m2, fclip, weg + (str(o[0]),), out)
            else:
                b = _box([_pt(ctm, 0, 0), _pt(ctm, 1, 0), _pt(ctm, 0, 1), _pt(ctm, 1, 1)])
                out.append(dict(weg=weg, i=i, ende=i, art='bild', box=_schnitt(b, clip)))
        i += 1


NAH = 3.0   # pt: Strichstücke gelten als verbunden, wenn ihre Enden so nah liegen


def hintergrund(einh, trim, tol, zonen=()):
    """ids der Einheiten, die zum Hintergrund gehören: Flächen, Fotos und Linien, die den Seitenrand
    berühren. Linien aus vielen kurzen Strichstücken (S) gelten als eine Linie, wenn die Stücke im
    Inhalt aufeinander folgen und sich berühren. Strichstücke ganz in einer der `zonen`
    (x0, y0, x1, y1 in PDF-Punkten) gehören ebenfalls zum Hintergrund."""
    x0, y0, x1, y1 = trim

    def rand(b):
        return b[0] <= x0 + tol or b[2] >= x1 - tol or b[1] <= y0 + tol or b[3] >= y1 - tol

    def beruehrt(a, b, d=0.6):
        return a[0] <= b[2] + d and b[0] <= a[2] + d and a[1] <= b[3] + d and b[1] <= a[3] + d

    ketten, akt = [], []
    for e in einh:
        if e['art'] == 'pfad' and e.get('op') == 'S' and akt and akt[-1]['weg'] == e['weg'] \
                and akt[-1].get('op') == 'S' and beruehrt(akt[-1]['box'], e['box']):
            akt.append(e)
        else:
            if akt:
                ketten.append(akt)
            akt = [e]
    if akt:
        ketten.append(akt)
    hg = set()
    for k in ketten:
        if k[0]['art'] == 'text':
            continue
        if len(k) > 1 and any(rand(e['box']) for e in k):
            hg |= {e['id'] for e in k}
        else:
            hg |= {e['id'] for e in k if rand(e['box'])}
    # Strichstücke, deren Enden an eine Hintergrund-Linie anschließen, gehören auch dazu
    striche = [e for e in einh if e['art'] == 'pfad' and e.get('op') == 'S']
    for e in striche:
        b = e['box']
        if any(z[0] <= b[0] and b[2] <= z[2] and z[1] <= b[1] and b[3] <= z[3] for z in zonen):
            hg.add(e['id'])
    nah = lambda a, b: abs(a[0] - b[0]) < NAH and abs(a[1] - b[1]) < NAH
    neu = True
    while neu:
        neu = False
        enden = [p for e in striche if e['id'] in hg for p in e['enden']]
        for e in striche:
            if e['id'] not in hg and any(nah(p, q) for p in e['enden'] for q in enden):
                hg.add(e['id'])
                neu = True
    return hg


def _unparse(ops):
    return pikepdf.unparse_content_stream(ops)


def variante(pdf, pn, einh, behalten):
    """Inhalt (bytes) und Ressourcen der Seite, in der nur Einheiten mit id in `behalten` malen."""
    pg = pdf.pages[pn]
    nach_weg = {}
    for e in einh:
        nach_weg.setdefault(e['weg'], []).append(e)
    return _baue(pdf, pg.obj, pg.Resources, (), nach_weg, behalten)


def _baue(pdf, beh, res, weg, nach_weg, behalten):
    ops = list(pikepdf.parse_content_stream(beh))
    weg_ops = set()
    for e in nach_weg.get(weg, []):
        if e['id'] in behalten:
            continue
        if e['art'] == 'pfad':
            ops[e['i']] = pikepdf.ContentStreamInstruction([], pikepdf.Operator('n'))
        elif e['art'] == 'bild':
            weg_ops.add(e['i'])
        else:
            for k in range(e['i'], e['ende']):
                if str(ops[k][1]) in TEXT_OPS:
                    weg_ops.add(k)
    neue_res = pikepdf.Dictionary({k: v for k, v in res.items()})
    xo = res.get('/XObject')
    if xo is not None:
        nxo = pikepdf.Dictionary({k: v for k, v in xo.items()})
        for name, x in xo.items():
            if x.Subtype == '/Form':
                inhalt, r2 = _baue(pdf, x, x.get('/Resources', res), weg + (str(name),), nach_weg, behalten)
                kopie = pdf.make_stream(inhalt)
                for k, v in x.items():
                    if k not in ('/Length', '/Filter', '/DecodeParms', '/Resources'):
                        kopie[k] = v
                kopie.Resources = r2
                nxo[name] = kopie
        neue_res.XObject = nxo
    ops = [op for k, op in enumerate(ops) if k not in weg_ops]
    return _unparse(ops), neue_res
