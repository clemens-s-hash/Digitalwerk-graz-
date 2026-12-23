"""Friseur-Broschüre v10.3 (Gründer, 14.12.2026).

Eingang: Nubo_Broschuere_01_Friseur_v10.2_Druck.pdf (unverändert). Ausgang: v10.3 Druck, Lackform,
Vorschau. Aufruf aus lunora/broschueren:  python3 design/bearbeite_friseur_v103.py

Auftrag:
  - Seite 2: Die vier Stempelkarten im Look einer Instagram-Vorlage (Stempelkarte mit Titel oben links,
    Zähler „Stempel x / 10“ oben rechts, zwei Reihen mit je fünf runden Stempeln, offene Stempel
    blass). Farben nicht übernommen, sondern Nubo: Karte beige, Stempel weiß, Schrift Pflaume und
    Grau. Bereiche bleiben (Studio für Bewegung, Kosmetik, Massage, Spa); jedes Stempelsymbol passt
    zum Bereich. Lage, Größe, Drehung und Schatten der Karten bleiben, ebenso der Stand der Stempel
    (3, 5, 2, 1). Kein Geld auf der Karte: „Belohnung beim 10. Besuch“, ohne „gratis“.
  - Seite 11: Nur die Domain nubobalance.com ist verlinkt (echter Link in der PDF). E-Mail und
    Instagram-Kanal verlieren ihre punktierte Link-Unterstreichung; der Text bleibt.
"""
import os
import shutil
import subprocess
import tempfile

import pikepdf

HIER = os.path.dirname(os.path.abspath(__file__))
EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.2_Druck.pdf')
LACK_EIN = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.2_Lackform.pdf')
BASIS = os.path.join(HIER, 'Nubo_Broschuere_01_Friseur_v10.3')
MM = 72 / 25.4
H = 612.0

# Reihenfolge wie im Inhaltsstrom von Seite 2 (oben links, oben rechts, unten links, unten rechts)
KARTEN = [('Studio für Bewegung', 'bewegung', 3),
          ('Kosmetik', 'kosmetik', 5),
          ('Massage', 'massage', 2),
          ('Spa', 'spa', 1)]
UNTERZEILE = 'Belohnung beim 10. Besuch'

# Stempelsymbole, eigene Zeichnung, 24 × 24, Strich
SYMBOLE = {
    # Figur im Ausfallschritt (Arme geöffnet), Variante B von 5 (Kettlebell wirkte wie ein Schloss)
    'bewegung': '<circle cx="14.2" cy="4.2" r="1.8"/><path d="M13.4 7.4 11.6 13.6"/><path d="M13.2 8.4 8.6 4.6"/>'
                '<path d="m13.2 8.4 4.4 3"/><path d="m11.6 13.6-4.8 2.8-1 4.2"/><path d="m11.6 13.6 5.2 2.4 1.6 4.6"/>',
    # Serum-Flasche mit Pipette
    'kosmetik': '<rect x="7.8" y="11.2" width="8.4" height="10" rx="2"/><path d="M10 11.2V8.6h4v2.6"/>'
                '<path d="M10.7 8.6V5.4a1.3 1.3 0 0 1 2.6 0v3.2"/><path d="M10.4 15.6h3.2"/>',
    # geöffnete Hand
    'massage': '<path d="M8.6 12.4V6.3a1.25 1.25 0 0 1 2.5 0v5.2"/><path d="M11.1 11.3V4.9a1.25 1.25 0 0 1 2.5 0v6.4"/>'
               '<path d="M13.6 11.3V5.9a1.25 1.25 0 0 1 2.5 0v5.9"/>'
               '<path d="M16.1 12V8.5a1.25 1.25 0 0 1 2.5 0v5.4c0 4-2.7 7-6.5 7-2.6 0-4.2-1.2-5.5-3.2l-2.2-3.5'
               'a1.3 1.3 0 0 1 2.1-1.5l2.1 2.6"/>',
    # Lotusblüte über Wasser
    'spa': '<path d="M12 5.6c2.5 2.9 2.5 7 0 10.9-2.5-3.9-2.5-8 0-10.9z"/>'
           '<path d="M12 16.5c-4.1 0-7-2.4-7.6-6.3 3.1.4 5.6 2.4 7.6 6.3z"/>'
           '<path d="M12 16.5c4.1 0 7-2.4 7.6-6.3-3.1.4-5.6 2.4-7.6 6.3z"/><path d="M5.5 20h13"/>',
}

PFLAUME = '#4C2C33'
GRAU = '#6F6D6B'


def karten_html():
    fonts = os.path.join(HIER, 'fonts')
    seiten = []
    for titel, sym, n in KARTEN:
        stempel = []
        for k in range(10):
            voll = k < n
            farbe = PFLAUME if voll else '#CDBFBA'
            stempel.append(f'<div class="s{"" if voll else " leer"}"><svg viewBox="0 0 24 24" fill="none" '
                           f'stroke="{farbe}" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round">'
                           f'{SYMBOLE[sym]}</svg></div>')
        seiten.append(f'''<div class="karte">
  <div class="titel">{titel}</div>
  <div class="unter">{UNTERZEILE}</div>
  <div class="zaehl"><div class="k">STEMPEL</div><div class="z">{n} / 10</div></div>
  <div class="raster">{"".join(stempel)}</div>
</div>''')
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>
@font-face{{font-family:Jost;font-weight:400;src:url("file://{fonts}/jost-latin-400-normal.woff2")}}
@font-face{{font-family:Jost;font-weight:500;src:url("file://{fonts}/jost-latin-500-normal.woff2")}}
@page{{size:200px 112px;margin:0}}
html,body{{margin:0;padding:0;background:transparent}}
.karte{{position:relative;width:200px;height:112px;overflow:hidden;border-radius:4px;break-after:page;
  background:linear-gradient(135deg,#F9F6F2 0%,#F0EAE3 48%,#E7DED4 100%);font-family:Jost}}
.titel{{position:absolute;left:14px;top:12.5px;font-weight:500;font-size:8.4px;line-height:1;
  letter-spacing:.11em;text-transform:uppercase;color:{PFLAUME}}}
.unter{{position:absolute;left:14px;top:24.5px;font-weight:400;font-size:6.4px;line-height:1;color:{GRAU}}}
.zaehl{{position:absolute;right:14px;top:11.5px;text-align:right;line-height:1}}
.zaehl .k{{font-weight:500;font-size:5px;letter-spacing:.2em;margin-right:-.2em;color:{GRAU}}}
.zaehl .z{{font-weight:500;font-size:12px;margin-top:2.5px;color:{PFLAUME}}}
.raster{{position:absolute;left:0;right:0;top:45px;display:grid;grid-template-columns:repeat(5,23px);
  gap:7px 9px;justify-content:center}}
.s{{width:23px;height:23px;border-radius:50%;box-sizing:border-box;display:flex;align-items:center;
  justify-content:center;background:#FFFFFF;border:.6px solid #E4DBD1}}
.s.leer{{background:#F3EFEA;border-color:#EAE3DB}}
.s svg{{width:13.5px;height:13.5px;display:block}}
</style></head><body>{"".join(seiten)}</body></html>'''


def render_karten(ordner):
    html = os.path.join(ordner, 'stempelkarten_v103.html')
    pdf = os.path.join(ordner, 'stempelkarten_v103.pdf')
    with open(html, 'w', encoding='utf-8') as f:
        f.write(karten_html())
    subprocess.run(['node', os.path.join(HIER, 'render_overlay.js'), html, pdf], check=True)
    return pdf


def eigene_resources(pdf, seite):
    res = pikepdf.Dictionary({k: v for k, v in seite.obj.Resources.items()})
    for k in ('/ExtGState', '/XObject'):
        if k in res:
            res[k] = pikepdf.Dictionary({a: b for a, b in res[k].items()})
    seite.obj.Resources = pdf.make_indirect(res)
    return seite.obj.Resources


def op(name, *werte):
    return ([float(w) if isinstance(w, (int, float)) else w for w in werte], pikepdf.Operator(name))


# ---------- Seite 2: Stempelkarten ----------
def seite2(pdf, karten_pdf):
    s = pdf.pages[1]
    res = eigene_resources(pdf, s)
    if '/XObject' not in res:
        res.XObject = pikepdf.Dictionary()
    ov = pikepdf.open(karten_pdf)
    assert len(ov.pages) == 4, len(ov.pages)
    ops = list(pikepdf.parse_content_stream(s))
    # Kartengruppen: gedrehtes cm (≈ 3,12 Skalierung), danach die Karte 200 × 112 px
    cms = [i for i, (o, o_p) in enumerate(ops) if str(o_p) == 'cm' and abs(float(o[1])) > 0.01]
    assert len(cms) == 4, cms
    neu, pos = [], 0
    for k, c in enumerate(cms):
        tiefe, j = 1, c
        while tiefe:
            j += 1
            t = str(ops[j][1])
            tiefe += (t == 'q') - (t == 'Q')
        name = pikepdf.Name(f'/StempelKarte{k + 1}')
        res.XObject[name] = pdf.copy_foreign(ov.pages[k].as_form_xobject())
        # Form in pt (y nach oben, 150 × 84) → Kartenraum in CSS-px (y nach unten, 200 × 112)
        neu += ops[pos:c + 1] + [op('cm', 4 / 3, 0, 0, -4 / 3, 0, 112), ([name], pikepdf.Operator('Do'))]
        pos = j                                    # alte Karte (Fläche, Zeile, Punkte) fällt weg
    neu += ops[pos:]
    s.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(neu))
    return len(cms)


# ---------- Seite 11: nur die Domain verlinkt ----------
def _mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def seite11(pdf):
    s = pdf.pages[10]
    ops = list(pikepdf.parse_content_stream(s))
    ctm, stapel, pfad, weg = [1, 0, 0, 1, 0, 0], [], [], 0
    bereich = (215.5, 183.8, 229.5, 190.0)        # mm, unter „E-MAIL“ und „@KANAL“
    for i, (o, o_p) in enumerate(ops):
        t = str(o_p)
        if t == 'q':
            stapel.append(ctm)
        elif t == 'Q':
            ctm = stapel.pop()
        elif t == 'cm':
            ctm = _mul([float(x) for x in o], ctm)
        elif t in ('m', 'l', 'c', 'v', 'y', 're'):
            w = [float(x) for x in o]
            if t == 're':
                w = [w[0], w[1], w[0] + w[2], w[1] + w[3]]
            for x, y in zip(w[0::2], w[1::2]):
                X = ctm[0] * x + ctm[2] * y + ctm[4]
                Y = ctm[1] * x + ctm[3] * y + ctm[5]
                pfad.append((X / MM, (H - Y) / MM))
        elif t in ('f', 'f*'):
            if pfad and all(bereich[0] <= x <= bereich[2] and bereich[1] <= y <= bereich[3] for x, y in pfad):
                ops[i] = ([], pikepdf.Operator('n'))
                weg += 1
            pfad = []
        elif t in ('n', 'S', 's', 'B', 'B*', 'b', 'b*', 'W', 'W*'):
            if t not in ('W', 'W*'):
                pfad = []
    s.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(ops))
    # echter Link auf der Domain (Lage aus v10.2 gemessen: x 190,4–228,7 mm, y 169,7–176,5 mm von oben)
    rect = [190.0 * MM, H - 177.0 * MM, 229.2 * MM, H - 169.2 * MM]
    link = pdf.make_indirect(pikepdf.Dictionary(
        Type=pikepdf.Name.Annot, Subtype=pikepdf.Name.Link, Rect=rect, Border=[0, 0, 0],
        A=pikepdf.Dictionary(S=pikepdf.Name.URI, URI=pikepdf.String('https://nubobalance.com'))))
    s.obj.Annots = pdf.make_indirect(pikepdf.Array([link]))
    return weg


def main():
    ordner = tempfile.mkdtemp(prefix='nubo_v103_')
    karten_pdf = render_karten(ordner)
    pdf = pikepdf.open(EIN)
    n = seite2(pdf, karten_pdf)
    weg = seite11(pdf)
    pdf.remove_unreferenced_resources()
    pdf.save(BASIS + '_Druck.pdf')
    shutil.copyfile(LACK_EIN, BASIS + '_Lackform.pdf')    # Lack nur Seite 1, unverändert
    if os.environ.get('NUBO_BEHALTEN'):
        print('Zwischendateien:', ordner)
    else:
        shutil.rmtree(ordner)
    print(f'Seite 2: {n} Stempelkarten neu')
    print(f'Seite 11: {weg} Unterstreichungen entfernt, Link auf https://nubobalance.com')


if __name__ == '__main__':
    main()
