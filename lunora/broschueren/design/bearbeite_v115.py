"""Nubo-Broschüren v11.5 (14.12.2026): neuer QR-Code in allen drei Nischen, echte Fotos in Beauty.

Aufträge des Gründers:
  1. Beauty: „Verwende auf Seite 4 Bild 3, auf Seite 6 das zweite Bild, Fokus auf das Lasergerät, und auf Seite 8
     das Bild 1. Diese Bilder sind frei verwendbar, ohne Lizenz. Füge sie unverändert ein.“
     → filterbilder_v115.py, getauscht wird nur das gebackene Hintergrundbild (3579 × 2551 px) der Seiten 4, 6, 8.
  2. Alle drei: „Ändere den QR-Code, er soll an diese Domain weiterleiten: nubocare.com/partner.“
     „Mach den QR-Code außerdem noch ein bisschen cooler. Logo größer, wenn möglich.“
     „QR-Code im gleichen Pflaumefarbton wie die Karte auf weißem Hintergrund. Schwarze Felder des QR-Codes
     im gleichen Pflaumeton.“

QR-Code (Seite 7, Aufsteller):
  - Inhalt https://nubocare.com/partner, Fehlerkorrektur H, Version 4 (33 × 33 Module), Byte-Modus,
    in Kleinbuchstaben, damit jede Kamera-App ihn als Link erkennt.
  - Gleiche Fläche wie bisher (17,2 mm), das helle Feld wird weiß, Größe und Ecken bleiben.
  - Farbe: der Kartenton an der Stelle des Feldes (Verlauf #331C21 → #4C2C33), siehe PFLAUME_QR.
  - Form: Ecken-Augen als abgerundete Quadrate, Datenmodule als Punkte, Ausrichtungsmuster als kleiner Ring.
  - Logo „nubo“ (Inter Tight SemiBold, Glyphen aus der eingebetteten Schrift als Flächen) deutlich größer,
    die Module unter dem Logo bleiben frei (Anteil siehe Ausgabe, Stufe H stellt bis 30 % wieder her).
  - Der alte QR-Pfad, das alte Logofeld und der alte Logotext werden neutralisiert (kein Zeichnen mehr),
    alles andere auf der Seite bleibt Byte für Byte.

Grundlage: die v11.3 (220 × 180 mm). Lackform: nur Seite 1, unverändert → Kopie. Die Blindprägung (v11.4) gilt weiter.
Danach: druck_cmyk_v115.py für die 4c-Druckdaten.

Aufruf aus lunora/broschueren/design:  python3 bearbeite_v115.py
"""
import io
import os
import shutil

import pikepdf
import segno
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

import ebenen_v113 as eb
import filterbilder_v115 as bilder
import format_v113 as f113

HIER = os.path.dirname(os.path.abspath(__file__))
NISCHEN = ['Beauty', 'Sport_Recovery', 'Hotels_Retreats']
EIN = 'Nubo_Broschuere_{}_v11.3_220x180'
AUS = 'Nubo_Broschuere_{}_v11.5_220x180'
BILDER_JE_NISCHE = {'Beauty': {4: 'b4', 6: 'b6', 8: 'b8'}}

ZIEL_URL = 'https://nubocare.com/partner'
PFLAUME_QR = (0x39, 0x20, 0x25)   # Kartenfarbe in der Mitte des QR-Feldes
QR_SEITE = 7
ALT_RASTER = 29                   # der alte QR lag im Raster 0…29 (viewBox der SVG)
PUNKT = 0.90                      # Durchmesser der Datenpunkte in Modulen
LOGO_HOEHE = 5.0                  # Höhe von „nubo“ (Oberlänge b bis Grundlinie) in Modulen
LOGO_RAND = 0.9                   # freier Rand um das Logo in Modulen
AUSRICHTUNG = {2: 18, 3: 22, 4: 26, 5: 30, 6: 34}
K = 0.5523
MM = 72 / 25.4


# ------------------------------------------------------------------------------------------- Formen (Modul-Raster)
def _f(v):
    return f'{v:.4f}'.rstrip('0').rstrip('.')


def kreis(cx, cy, r):
    k = K * r
    return (f'{_f(cx + r)} {_f(cy)} m '
            f'{_f(cx + r)} {_f(cy + k)} {_f(cx + k)} {_f(cy + r)} {_f(cx)} {_f(cy + r)} c '
            f'{_f(cx - k)} {_f(cy + r)} {_f(cx - r)} {_f(cy + k)} {_f(cx - r)} {_f(cy)} c '
            f'{_f(cx - r)} {_f(cy - k)} {_f(cx - k)} {_f(cy - r)} {_f(cx)} {_f(cy - r)} c '
            f'{_f(cx + k)} {_f(cy - r)} {_f(cx + r)} {_f(cy - k)} {_f(cx + r)} {_f(cy)} c h\n')


def rund_rechteck(x, y, w, h, r):
    k = K * r
    x1, y1 = x + w, y + h
    return (f'{_f(x + r)} {_f(y)} m {_f(x1 - r)} {_f(y)} l '
            f'{_f(x1 - r + k)} {_f(y)} {_f(x1)} {_f(y + r - k)} {_f(x1)} {_f(y + r)} c '
            f'{_f(x1)} {_f(y1 - r)} l '
            f'{_f(x1)} {_f(y1 - r + k)} {_f(x1 - r + k)} {_f(y1)} {_f(x1 - r)} {_f(y1)} c '
            f'{_f(x + r)} {_f(y1)} l '
            f'{_f(x + r - k)} {_f(y1)} {_f(x)} {_f(y1 - r + k)} {_f(x)} {_f(y1 - r)} c '
            f'{_f(x)} {_f(y + r)} l '
            f'{_f(x)} {_f(y + r - k)} {_f(x + r - k)} {_f(y)} {_f(x + r)} {_f(y)} c h\n')


class PdfStift(BasePen):
    """Glyphenumriss → PDF-Pfad im Modul-Raster (y nach unten)."""

    def __init__(self, glyphset, abb):
        super().__init__(glyphset)
        self.abb, self.teile = abb, []

    def _p(self, *pts):
        return ' '.join(f'{_f(x)} {_f(y)}' for x, y in (self.abb(*p) for p in pts))

    def _moveTo(self, p):
        self.teile.append(f'{self._p(p)} m')

    def _lineTo(self, p):
        self.teile.append(f'{self._p(p)} l')

    def _curveToOne(self, p1, p2, p3):
        self.teile.append(f'{self._p(p1, p2, p3)} c')

    def _closePath(self):
        self.teile.append('h')


# ------------------------------------------------------------------------------------------- QR
def qr_matrix():
    q = segno.make(ZIEL_URL, error='h', boost_error=False)
    assert q.error == 'H' and q.mode == 'byte', (q.error, q.mode)
    return q.version, [list(map(bool, r)) for r in q.matrix]


def logo_glyphen(pdf, form, text_einheit):
    """GIDs, Lage (in em) und Schrift des alten Logotexts „nubo“."""
    ops = list(pikepdf.parse_content_stream(form))
    gids, xs, x, groesse, schrift = [], [], 0.0, None, None
    for o, op in ops[text_einheit['i']:text_einheit['ende']]:
        s = str(op)
        if s == 'Tf':
            schrift, groesse = str(o[0]), float(o[1])
        elif s == 'Td':
            x += float(o[0])
        elif s == 'Tj':
            b = bytes(o[0])
            for k in range(0, len(b), 2):
                gids.append(b[k] * 256 + b[k + 1])
                xs.append(x)
    font = form.Resources.Font[schrift]
    fd = font.DescendantFonts[0].FontDescriptor
    assert str(font.DescendantFonts[0].get('/CIDToGIDMap')) == '/Identity'
    tt = TTFont(io.BytesIO(bytes(fd.FontFile2.read_bytes())))
    return tt, gids, [v / groesse for v in xs], str(fd.FontName)


def logo_pfad(tt, gids, xs_em, mitte, hoehe):
    """„nubo“ als Flächen, mittig auf `mitte`, Oberlänge bis Grundlinie = `hoehe` Module. Gibt Pfad und Box."""
    upm = tt['head'].unitsPerEm
    ordnung, glyf = tt.getGlyphOrder(), tt['glyf']
    gs = tt.getGlyphSet()
    x0 = y0 = 1e9
    x1 = y1 = -1e9
    for gid, xe in zip(gids, xs_em):
        g = glyf[ordnung[gid]]
        if g.numberOfContours:
            x0, x1 = min(x0, xe * upm + g.xMin), max(x1, xe * upm + g.xMax)
            y0, y1 = min(y0, g.yMin), max(y1, g.yMax)
    s = hoehe / (y1 - y0)
    breite = (x1 - x0) * s
    cx, cy = mitte

    def abb(x, y, dx):
        return cx - breite / 2 + (x + dx - x0) * s, cy + hoehe / 2 - (y - y0) * s

    teile = []
    for gid, xe in zip(gids, xs_em):
        stift = PdfStift(gs, lambda x, y, dx=xe * upm: abb(x, y, dx))
        gs[ordnung[gid]].draw(stift)
        teile += stift.teile
    box = (cx - breite / 2, cy - hoehe / 2, cx + breite / 2, cy + hoehe / 2)
    return ' '.join(teile) + '\n', box


def qr_inhalt(version, m, logo):
    """PDF-Operatoren im Modul-Raster 0…n (y nach unten), skaliert auf das alte Raster 0…29."""
    n = len(m)
    tt, gids, xs_em, _ = logo
    lpfad, (lx0, ly0, lx1, ly1) = logo_pfad(tt, gids, xs_em, (n / 2, n / 2), LOGO_HOEHE)
    frei = (lx0 - LOGO_RAND, ly0 - LOGO_RAND, lx1 + LOGO_RAND, ly1 + LOGO_RAND)

    augen = [(0, 0), (n - 7, 0), (0, n - 7)]
    a = AUSRICHTUNG[version] - 2

    def in_auge(r, c):
        return any(ar <= r < ar + 7 and ac <= c < ac + 7 for ac, ar in augen)

    def in_ausrichtung(r, c):
        return a <= r < a + 5 and a <= c < a + 5

    def unter_logo(r, c):
        return frei[0] < c + 0.5 < frei[2] and frei[1] < r + 0.5 < frei[3]

    # Ringe (gerade-ungerade gefüllt)
    ringe = ''
    for ax, ay in augen:
        ringe += rund_rechteck(ax, ay, 7, 7, 2.2) + rund_rechteck(ax + 1, ay + 1, 5, 5, 1.4)
    ringe += rund_rechteck(a, a, 5, 5, 1.5) + rund_rechteck(a + 1, a + 1, 3, 3, 0.85)
    # volle Flächen
    voll = ''.join(rund_rechteck(ax + 2, ay + 2, 3, 3, 1.0) for ax, ay in augen)
    voll += kreis(a + 2.5, a + 2.5, 0.5)
    punkte, frei_n = 0, 0
    for r in range(n):
        for c in range(n):
            if in_auge(r, c) or in_ausrichtung(r, c):
                continue
            if unter_logo(r, c):
                frei_n += 1
                continue
            if m[r][c]:
                voll += kreis(c + 0.5, r + 0.5, PUNKT / 2)
                punkte += 1
    s = ALT_RASTER / n             # gleiche Fläche wie der alte QR (Chromium schneidet auf 0…29 zu)
    inhalt = f'{_f(s)} 0 0 {_f(s)} 0 0 cm\n' + ringe + 'f*\n' + voll + 'f\n' + lpfad + 'f\n'
    info = dict(version=version, n=n, punkte=punkte, frei=frei_n, anteil_frei=frei_n / (n * n),
                logo_module=(lx1 - lx0, ly1 - ly0))
    return inhalt, info


def _pfadanfang(ops, k):
    while str(ops[k - 1][1]) in ('m', 'l', 'c', 'v', 'y', 'h', 're'):
        k -= 1
    return k


def _op(pdf, text):
    return list(pikepdf.parse_content_stream(pikepdf.Stream(pdf, text.encode())))


def _farbe_setzen(pdf, ops, von, bis, rgb):
    """Setzt rg und RG zwischen `von` und `bis` auf rgb; beide müssen dort stehen."""
    gefunden = set()
    for j in range(von, bis):
        s = str(ops[j][1])
        if s in ('rg', 'RG'):
            ops[j] = _op(pdf, ' '.join(_f(v) for v in rgb) + ' ' + s)[0]
            gefunden.add(s)
    assert gefunden == {'rg', 'RG'}, (von, bis, gefunden)


def qr_tauschen(pdf, qr):
    pn = QR_SEITE - 1
    einh = eb.einheiten(pdf, pn)
    qrs = [e for e in einh if e['art'] == 'pfad' and e.get('op') == 'S' and len(e['teilboxen']) > 150]
    assert len(qrs) == 1, len(qrs)
    q = qrs[0]
    bx = q['box']

    def innen(b, rand=0.5):
        return bx[0] - rand <= b[0] and b[2] <= bx[2] + rand and bx[1] - rand <= b[1] and b[3] <= bx[3] + rand

    gleich = [e for e in einh if e['weg'] == q['weg']]
    feld = [e for e in gleich if e['art'] == 'pfad' and e['op'] == 'f' and e['i'] < q['i']
            and e['box'][0] < bx[0] and e['box'][2] > bx[2] and e['box'][1] < bx[1] and e['box'][3] > bx[3]
            and e['box'][2] - e['box'][0] < (bx[2] - bx[0]) * 1.4]
    mitte = [e for e in gleich if e['art'] == 'pfad' and e['op'] == 'f' and e['i'] > q['i'] and innen(e['box'])]
    text = [e for e in gleich if e['art'] == 'text' and innen(e['box'])]
    assert len(feld) == 1 and len(mitte) == 1 and len(text) == 1, (len(feld), len(mitte), len(text))
    feld, mitte, text = feld[0], mitte[0], text[0]

    form = pdf.pages[pn].Resources.XObject[q['weg'][-1]]
    logo = logo_glyphen(pdf, form, text)
    inhalt, info = qr_inhalt(*qr, logo)
    neu = _op(pdf, inhalt)

    ops = list(pikepdf.parse_content_stream(form))
    plum = [round(v / 255, 4) for v in PFLAUME_QR]
    # von hinten nach vorn, damit die Indizes stimmen; entfernte Operatoren erst am Ende herausfiltern
    for j in range(text['i'], text['ende']):                       # alter Logotext: keine Glyphen mehr
        if str(ops[j][1]) in ('Tj', 'TJ', "'", '"'):
            ops[j] = None
    assert str(ops[mitte['i']][1]) == 'f'
    ops[mitte['i']] = _op(pdf, 'n')[0]                              # altes Logofeld: nicht mehr füllen
    a = _pfadanfang(ops, q['i'])
    qa = max(j for j in range(a) if str(ops[j][1]) == 'q')
    _farbe_setzen(pdf, ops, qa, a, plum)                            # QR-Farbe → Pflaume
    ops[a:q['i'] + 1] = neu                                         # alter QR-Pfad → neuer QR
    fa = _pfadanfang(ops, feld['i'])
    fq = max(j for j in range(fa) if str(ops[j][1]) == 'q')
    _farbe_setzen(pdf, ops, fq, fa, [1, 1, 1])                      # Feld → weiß
    ops = [o for o in ops if o is not None]
    form.write(pikepdf.unparse_content_stream(ops))
    info.update(schrift=logo[3], feld_mm=[round(v / MM, 2) for v in feld['box']],
                qr_mm=[round(v / MM, 2) for v in bx])
    return info


def bilder_tauschen(pdf, je_seite):
    def finde(res):
        for _, x in res.XObject.items():
            if x.Subtype == '/Image' and int(x.Width) == 3579:
                return x
            if x.Subtype == '/Form' and '/Resources' in x and '/XObject' in x.Resources:
                r = finde(x.Resources)
                if r is not None:
                    return r

    for seite, key in je_seite.items():
        x = finde(pdf.pages[seite - 1].Resources)
        im = bilder.backen(key)
        assert im.size == (int(x.Width), int(x.Height)), (im.size, x.Width, x.Height)
        buf = io.BytesIO()
        im.save(buf, 'JPEG', quality=92, subsampling=0, dpi=(300, 300), optimize=True)
        x.write(buf.getvalue(), filter=pikepdf.Name.DCTDecode)
        print(f'  Seite {seite} ← {bilder.BILDER[key]["bild"]}')


def main():
    qr = qr_matrix()
    for n in NISCHEN:
        ein, aus = os.path.join(HIER, EIN.format(n)), os.path.join(HIER, AUS.format(n))
        pdf = pikepdf.open(ein + '_Druck.pdf')
        print(AUS.format(n))
        bilder_tauschen(pdf, BILDER_JE_NISCHE.get(n, {}))
        info = qr_tauschen(pdf, qr)
        print('  QR:', info)
        pdf.save(aus + '_Druck.pdf')
        shutil.copyfile(ein + '_Lackform.pdf', aus + '_Lackform.pdf')
        f113.vorschau(aus + '_Druck.pdf', aus + '_Vorschau.png')


if __name__ == '__main__':
    main()
