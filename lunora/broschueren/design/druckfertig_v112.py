"""Nubo-Broschüren v11.2 (14.12.2026): Druck-Check vor dem Druck, alle drei Nischen.

Auftrag des Gründers: „Ich lasse die Broschüren bald drucken, überprüfe nochmal alles. Die Linien sollen nur auf
der Titelseite glänzen, die feinen Linien auf den danach folgenden Seiten sollen nicht glänzen … Überprüfe außerdem,
ob die Linien nun auch wirklich auf der Titelseite in Hintergrundfarbe weiter verlaufen und ebenfalls glänzen.“

Ergebnis der Prüfung (v11.0/v11.1): Lack nur auf Seite 1, jede Höhenlinie dort hat Lack bis zum Rand, auch die
Teile in Hintergrundfarbe (#EDE7E2). Keine Sonderfarbe und kein Überdrucken im Druck-PDF, also glänzt sonst nichts.
Entscheidungen des Gründers nach der Prüfung: Lack hinter der Schrift aussparen, Kontakt-Platzhalter entfernen,
kein KI-Hinweis in der Broschüre (er kennzeichnet selbst).

Änderungen v11.2 (Eingang: Beauty v11.0, Sport_Recovery v11.1, Hotels_Retreats v11.1):
  Druck     Seite 11: die Platzhalterzeilen „E-MAIL“ und „Instagram @KANAL“ entfernt (nubobalance.com bleibt).
            TrimBox = Endformat 297 × 210 mm mittig, BleedBox = ganze Seite (vorher TrimBox = ganze Seite, damit
            hätte die Druckerei 303 × 216 mm als Endformat gelesen).
  Lackform  Lack in 100 % Schwarz (CMYK 0/0/0/100) statt RGB-Schwarz. Weißflächen entfernt. Auf dem Titel ist der
            Lack 0,5 mm um das Logo „nubo“ und um „Deine persönliche Einladung“ ausgespart (Umrisse aus den
            eingebetteten Schriften). Lücken unter 3 mm zwischen den Buchstaben bleiben ganz ohne Lack, damit
            keine Glanzkrümel entstehen; große Innenräume wie das „o“ im Logo behalten die Glanzlinie.
            Gleiche TrimBox und BleedBox wie im Druck.
Alles andere bleibt 1:1.

Aufruf aus lunora/broschueren:  python3 design/druckfertig_v112.py
"""
import io
import os

import fitz
import numpy as np
import pikepdf
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from PIL import Image
from shapely.geometry import Polygon
from shapely.ops import unary_union

import bearbeite_nischen_v110 as v110

HIER = os.path.dirname(os.path.abspath(__file__))
MM = 72 / 25.4
ABSTAND = 0.5 * MM          # Lack hört 0,5 mm vor der Schrift auf
SCHLIESSEN = 1.5 * MM       # Lücken unter 3 mm (zwischen Buchstaben, kleine Innenräume) ganz ohne Lack,
                            # sonst blieben dort Glanzkrümel von wenigen Zehntelmillimetern
ENDFORMAT = (297 * MM, 210 * MM)
PLATZHALTER = ['E-MAIL', 'Instagram @KANAL']   # Seite 11

NISCHEN = [   # (Eingang, Ausgang)
    ('Nubo_Broschuere_Beauty_v11.0', 'Nubo_Broschuere_Beauty_v11.2'),
    ('Nubo_Broschuere_Sport_Recovery_v11.1', 'Nubo_Broschuere_Sport_Recovery_v11.2'),
    ('Nubo_Broschuere_Hotels_Retreats_v11.1', 'Nubo_Broschuere_Hotels_Retreats_v11.2'),
]


# ---------- Seitenrahmen ----------
def rahmen(pdf):
    for pg in pdf.pages:
        x0, y0, x1, y1 = [float(v) for v in pg.mediabox]
        w, h = x1 - x0, y1 - y0
        bx, by = (w - ENDFORMAT[0]) / 2, (h - ENDFORMAT[1]) / 2
        pg.obj.TrimBox = pikepdf.Array([x0 + bx, y0 + by, x1 - bx, y1 - by])
        pg.obj.BleedBox = pikepdf.Array([x0, y0, x1, y1])


# ---------- Druck: Platzhalter auf Seite 11 entfernen ----------
def platzhalter_weg(pdf, doc, pn=10):
    bl = v110.bloecke(pdf, pn)
    zl = v110.zeilen(doc, pn)
    weg = {}
    for ziel in PLATZHALTER:
        treffer = [z for z in zl if v110.norm(z[0]) == v110.norm(ziel)]
        assert len(treffer) == 1, (ziel, treffer)
        _, ox, oy, zeichen = treffer[0]
        xs = [x for _, x, _ in zeichen]
        # eine Zeile kann aus mehreren Textblöcken bestehen (z. B. „Instagram “ und „@KANAL“)
        gefunden = [b for b in bl if abs(b['y'] - oy) < 1.5 and min(xs) - 1.5 <= b['x'] <= max(xs) + 1.5]
        assert gefunden and any(abs(b['x'] - ox) < 1.5 for b in gefunden), (ziel, ox, oy)
        for b in gefunden:
            weg.setdefault(b['beh'].objgen, (b['beh'], set()))[1].update(range(b['start'], b['ende'] + 1))
    for beh, idx in weg.values():
        ops = list(pikepdf.parse_content_stream(beh))
        rest = [(o, op) for k, (o, op) in enumerate(ops) if not (k in idx and str(op) in v110.TEXT_OPS)]
        neu = pikepdf.unparse_content_stream(rest)
        if beh.get('/Type') == '/Page':
            pikepdf.Page(beh).obj.Contents = pdf.make_stream(neu)
        else:
            beh.write(neu)


# ---------- Lackform: Aussparung um die Schrift ----------
class _Flach(BasePen):
    """Glyphenumriss in Polygone (Liste von Punktlisten) zerlegen."""

    def __init__(self, glyphset, schritte=24):
        super().__init__(glyphset)
        self.konturen, self.akt, self.n = [], None, schritte

    def _moveTo(self, p):
        self.akt = [p]

    def _lineTo(self, p):
        self.akt.append(p)

    def _curveToOne(self, p1, p2, p3):
        p0 = self.akt[-1]
        for i in range(1, self.n + 1):
            t = i / self.n
            a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3
            self.akt.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                             a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))

    def _qCurveToOne(self, p1, p2):
        p0 = self.akt[-1]
        for i in range(1, self.n + 1):
            t = i / self.n
            a, b, c = (1 - t) ** 2, 2 * (1 - t) * t, t ** 2
            self.akt.append((a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1]))

    def _closePath(self):
        if self.akt and len(self.akt) >= 3:
            self.konturen.append(self.akt)
        self.akt = None

    _endPath = _closePath


def schriftflaeche(doc, pn=0):
    """Fläche aller Glyphen der Seite (PDF-Koordinaten, y nach oben), nach Nonzero-Regel."""
    pg = doc[pn]
    h = pg.rect.height
    fonts = {f[3].split('+')[-1]: f[0] for f in pg.get_fonts(full=True)}
    cache, flaechen = {}, []
    for sp in pg.get_texttrace():
        assert sp['dir'] == (1.0, 0.0) and sp['wmode'] == 0, sp['dir']
        name = sp['font']
        xref = next(x for n, x in fonts.items() if n.startswith(name.split('-')[0]) or name in n)
        if xref not in cache:
            buf = doc.extract_font(xref)[3]
            f = TTFont(io.BytesIO(buf))
            cache[xref] = (f, f.getGlyphSet(), f.getGlyphOrder(), f['head'].unitsPerEm)
        f, gs, order, upm = cache[xref]
        s = sp['size'] / upm
        for c in sp['chars']:
            gid, (ox, oy) = c[1], c[2]
            pen = _Flach(gs)
            gs[order[gid]].draw(pen)
            ringe = [Polygon([(ox + x * s, h - (oy - y * s)) for x, y in k]) for k in pen.konturen]
            ringe = [r if r.is_valid else r.buffer(0) for r in ringe if r.area > 1e-6]
            if not ringe:
                continue
            gross = max(ringe, key=lambda r: r.area)
            aussen = gross.exterior.is_ccw
            plus = [r for r in ringe if r.exterior.is_ccw == aussen]
            minus = [r for r in ringe if r.exterior.is_ccw != aussen]
            g = unary_union(plus)
            if minus:
                g = g.difference(unary_union(minus))
            flaechen.append(g)
    return unary_union(flaechen)


def _pfad(ring):
    pts = list(ring.coords)
    out = [f'{pts[0][0]:.3f} {pts[0][1]:.3f} m']
    out += [f'{x:.3f} {y:.3f} l' for x, y in pts[1:]]
    out.append('h')
    return '\n'.join(out)


def lackform(ein, aus, aussparung):
    pdf = pikepdf.open(ein)
    pg = pdf.pages[0]
    alt = pg.obj.Contents.read_bytes()
    weiss = b'q\n1 1 1 rg\n0 0 858.96 612 re\nf\nQ\n'
    assert alt.startswith(weiss), alt[:60]
    kopf = b'0 0 0 rg\n0 0 0 RG\n'
    rest = alt[len(weiss):]
    assert rest.startswith(kopf) and alt.count(b' rg') == 2 and alt.count(b' RG') == 1
    rest = rest[len(kopf):]
    w, h = float(pg.mediabox[2]), float(pg.mediabox[3])
    ringe = [f'0 0 {w} {h} re']
    geos = getattr(aussparung, 'geoms', [aussparung])
    for g in geos:
        ringe.append(_pfad(g.exterior))
        ringe += [_pfad(i) for i in g.interiors]
    clip = '\n'.join(ringe) + '\nW* n\n'
    neu = b'q\n' + clip.encode() + b'0 0 0 1 k\n0 0 0 1 K\nq\n' + rest + b'\nQ\nQ\n'
    pg.obj.Contents = pdf.make_stream(neu)
    for p in pdf.pages[1:]:
        p.obj.Contents = pdf.make_stream(b'')
    rahmen(pdf)
    pdf.save(aus)


# ---------- Prüfbild: wo glänzt es auf dem Titel ----------
def lackpruefung(druck, lack, aus, dpi=200):
    def r(f):
        pix = fitz.open(f)[0].get_pixmap(dpi=dpi)
        return np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, 3).astype(float)
    a, m = r(druck), r(lack).mean(2) < 128
    a[m] = a[m] * 0.3 + np.array([200, 40, 40]) * 0.7
    Image.fromarray(a.astype(np.uint8)).save(aus)


def main():
    for ein, aus in NISCHEN:
        e, a = os.path.join(HIER, ein), os.path.join(HIER, aus)
        pdf = pikepdf.open(e + '_Druck.pdf')
        doc = fitz.open(e + '_Druck.pdf')
        platzhalter_weg(pdf, doc)
        rahmen(pdf)
        pdf.save(a + '_Druck.pdf')
        flaeche = (schriftflaeche(doc).buffer(SCHLIESSEN, join_style='round', quad_segs=8)
                   .buffer(-(SCHLIESSEN - ABSTAND), join_style='round', quad_segs=8))
        lackform(e + '_Lackform.pdf', a + '_Lackform.pdf', flaeche)
        v110.vorschau(a + '_Druck.pdf', a + '_Vorschau.png')
        print(aus, ': Druck, Lackform, Vorschau')
    lackpruefung(os.path.join(HIER, NISCHEN[0][1] + '_Druck.pdf'), os.path.join(HIER, NISCHEN[0][1] + '_Lackform.pdf'),
                 os.path.join(HIER, 'Nubo_Broschueren_v11.2_Titel_Lackpruefung.png'))


if __name__ == '__main__':
    main()
