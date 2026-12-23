"""Nubo-Broschüren v11.4: Druckdaten nach den Vorgaben der Medienfabrik Graz (14.12.).

Vorgabe: „Daten als Einzelseiten, 4c (CMYK), Beschnittzugabe und mit 3 mm Überfüller. Die Datei für die
Blindprägung muss als Extradatei angelegt werden, in Vollton (magenta). Anbei das Farbprofil uncoated
für ungestrichenes Papier.“ (PSO Uncoated v3, FOGRA52)

- Eingang: die v11.3 (220 × 180 mm, 3 mm Beschnitt, Einzelseiten). Am Design ändert sich nichts.
- Druck: alle Farben (Flächen, Linien, Schrift, Verläufe) und die drei Fotos mit LittleCMS vom
  Ursprungsprofil (sRGB bzw. eingebettetes Bildprofil) ins Profil der Druckerei, relativ farbmetrisch
  mit Tiefenkompensierung (Acrobat-Standard). Ghostscript nimmt das Profil nicht an, darum eigene
  Umwandlung: rg/RG → k/K, Verläufe (Typ 2/3, Funktionen Typ 2/3) → DeviceCMYK, Fotos → CMYK-JPEG
  (Qualität 95, 4:4:4, Adobe-invertiert mit /Decode), sonst bleibt jedes Objekt, wie es ist.
  Seitenrahmen wie v11.3, Profil als OutputIntent eingebettet.
- Blindprägung: die Lackform der Titelseite (für alle drei Nischen identisch) als eigene, einseitige
  Datei in der Volltonfarbe „Blindpraegung“ (Ersatzfarbe 100 % Magenta), deckungsgleich mit Seite 1.

Aufruf: python3 druck_cmyk_v114.py <Pfad zum ICC-Profil PSOuncoated_v3_FOGRA52.icc> (nicht im Repo)
"""
import io
import os
import sys

import pikepdf
from PIL import Image, ImageCms

HIER = os.path.dirname(os.path.abspath(__file__))
NISCHEN = ['Beauty', 'Sport_Recovery', 'Hotels_Retreats']
EIN = 'Nubo_Broschuere_{}_v11.3_220x180_Druck.pdf'
AUS = 'Nubo_Broschuere_{}_v11.4_220x180_Druck_4c_FOGRA52.pdf'
LACK = 'Nubo_Broschuere_Beauty_v11.3_220x180_Lackform.pdf'
PRAEGUNG = 'Nubo_Broschueren_v11.4_220x180_Titel_Blindpraegung.pdf'
VOLLTON = 'Blindpraegung'
FLAGS = ImageCms.Flags.BLACKPOINTCOMPENSATION


class Wandler:
    def __init__(self, profil):
        self.ziel = ImageCms.getOpenProfile(profil)
        self.t = ImageCms.buildTransform(ImageCms.createProfile('sRGB'), self.ziel, 'RGB', 'CMYK',
                                         renderingIntent=1, flags=FLAGS)
        self.cache = {}

    def farbe(self, rgb):
        """sRGB (0–1) → CMYK (0–1), 4 Nachkommastellen."""
        key = tuple(max(0, min(255, int(round(float(v) * 255)))) for v in rgb)
        if key not in self.cache:
            px = ImageCms.applyTransform(Image.new('RGB', (1, 1), key), self.t).getpixel((0, 0))
            self.cache[key] = [round(v / 255, 4) for v in px]
        return self.cache[key]

    def bild(self, x):
        cs = x.ColorSpace
        assert isinstance(cs, pikepdf.Array) and str(cs[0]) == '/ICCBased' and int(cs[1].N) == 3, cs
        assert x.Filter == '/DCTDecode' and '/SMask' not in x
        quelle = ImageCms.ImageCmsProfile(io.BytesIO(cs[1].read_bytes()))
        im = Image.open(io.BytesIO(x.read_raw_bytes())).convert('RGB')
        t = ImageCms.buildTransform(quelle, self.ziel, 'RGB', 'CMYK', renderingIntent=1, flags=FLAGS)
        cmyk = ImageCms.applyTransform(im, t)
        buf = io.BytesIO()
        cmyk.save(buf, 'JPEG', quality=95, subsampling=0)   # Pillow speichert Adobe-invertiert
        x.write(buf.getvalue(), filter=pikepdf.Name.DCTDecode)
        x.ColorSpace = pikepdf.Name.DeviceCMYK
        x.BitsPerComponent = 8
        x.Decode = pikepdf.Array([1, 0, 1, 0, 1, 0, 1, 0])
        for k in ('/DecodeParms',):
            if k in x:
                del x[k]

    def funktion(self, f):
        typ = int(f.FunctionType)
        if typ == 3:
            for g in f.Functions:
                self.funktion(g)
        elif typ == 2:
            for k in ('/C0', '/C1'):
                c = f.get(k, pikepdf.Array([0, 0, 0] if k == '/C0' else [1, 1, 1]))
                assert len(c) == 3, c
                f[k] = pikepdf.Array(self.farbe(c))
        else:
            raise AssertionError(f'Funktionstyp {typ}')


def umwandeln(pdf, w):
    gesehen = set()

    def einmal(o):
        if o.is_indirect:
            if o.objgen in gesehen:
                return False
            gesehen.add(o.objgen)
        return True

    def inhalt(obj):
        neu, geaendert = [], False
        for o, op in pikepdf.parse_content_stream(obj):
            s = str(op)
            if s in ('rg', 'RG'):
                neu.append((w.farbe(o), pikepdf.Operator('k' if s == 'rg' else 'K')))
                geaendert = True
            elif s in ('g', 'G'):
                v = float(o[0])
                neu.append((w.farbe((v, v, v)), pikepdf.Operator('k' if s == 'g' else 'K')))
                geaendert = True
            else:
                assert s not in ('sc', 'SC', 'sh', 'BI', 'd0', 'd1'), s
                if s in ('cs', 'CS'):
                    assert str(o[0]) == '/Pattern', o
                neu.append((o, op))
        if geaendert:
            obj.write(pikepdf.unparse_content_stream(neu))

    def ressourcen(res):
        if res is None or not einmal(res):
            return
        for k, x in (res.get('/XObject') or {}).items():
            if not einmal(x):
                continue
            if x.Subtype == '/Image':
                w.bild(x)
            else:
                g = x.get('/Group')
                if g is not None and '/CS' in g:
                    assert str(g.CS) == '/DeviceRGB', g.CS
                    g.CS = pikepdf.Name.DeviceCMYK
                inhalt(x)
                ressourcen(x.get('/Resources'))
        for k, pt in (res.get('/Pattern') or {}).items():
            if not einmal(pt):
                continue
            assert int(pt.PatternType) == 2, pt.PatternType
            sh = pt.Shading
            if einmal(sh):
                assert str(sh.ColorSpace) == '/DeviceRGB' and int(sh.ShadingType) in (2, 3), sh.ColorSpace
                assert '/Background' not in sh
                if einmal(sh.Function):
                    w.funktion(sh.Function)
                sh.ColorSpace = pikepdf.Name.DeviceCMYK
        assert not res.get('/ColorSpace') and not res.get('/Shading'), 'unerwarteter Farbraum'

    for pg in pdf.pages:
        assert '/Group' not in pg.obj
        if isinstance(pg.obj.Contents, pikepdf.Array):
            pg.contents_coalesce()
        inhalt(pg.obj.Contents)
        ressourcen(pg.Resources)


def ausgabeabsicht(pdf, profil):
    with open(profil, 'rb') as f:
        icc = pdf.make_stream(f.read())
    icc.N = 4
    pdf.Root.OutputIntents = pikepdf.Array([pikepdf.Dictionary(
        Type=pikepdf.Name.OutputIntent, S=pikepdf.Name.GTS_PDFX,
        OutputConditionIdentifier=pikepdf.String('FOGRA52'),
        OutputCondition=pikepdf.String('PSO Uncoated v3 (FOGRA52), ungestrichenes Papier'),
        RegistryName=pikepdf.String('http://www.color.org'),
        Info=pikepdf.String('PSO Uncoated v3 (FOGRA52)'),
        DestOutputProfile=icc)])


def druck(profil):
    w = Wandler(profil)
    for n in NISCHEN:
        ein, aus = os.path.join(HIER, EIN.format(n)), os.path.join(HIER, AUS.format(n))
        pdf = pikepdf.open(ein)
        umwandeln(pdf, w)
        ausgabeabsicht(pdf, profil)
        pdf.docinfo['/Title'] = f'Nubo Broschüre {n.replace("_", " & ")} 220 x 180 mm, 4c FOGRA52'
        pdf.remove_unreferenced_resources()
        pdf.save(aus, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True)
        print('fertig', os.path.basename(aus))


def praegung():
    lack = pikepdf.open(os.path.join(HIER, LACK))
    pdf = pikepdf.new()
    pdf.pages.append(lack.pages[0])
    pg = pdf.pages[0]
    # Ersatzfarbe der Volltonfarbe: 100 % Magenta
    funktion = pikepdf.Dictionary(FunctionType=2, Domain=[0, 1], C0=[0, 0, 0, 0], C1=[0, 1, 0, 0], N=1)
    pg.Resources.ColorSpace = pikepdf.Dictionary(
        CS0=pikepdf.Array([pikepdf.Name.Separation, pikepdf.Name(f'/{VOLLTON}'), pikepdf.Name.DeviceCMYK, funktion]))
    neu, gesehen = [], set()
    for o, op in pikepdf.parse_content_stream(pg.obj):
        s = str(op)
        if s in ('k', 'K'):
            assert [float(v) for v in o] == [0, 0, 0, 1], o
            gesehen.add(s)
            neu.append(([pikepdf.Name.CS0], pikepdf.Operator('cs' if s == 'k' else 'CS')))
            neu.append(([1], pikepdf.Operator('scn' if s == 'k' else 'SCN')))
        else:
            assert s not in ('rg', 'RG', 'g', 'G', 'sc', 'SC', 'scn', 'SCN', 'cs', 'CS', 'Do', 'BT'), s
            neu.append((o, op))
    assert gesehen == {'k', 'K'}
    pg.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(neu))
    for k in ('/Tabs',):
        if k in pg.obj:
            del pg.obj[k]
    pdf.docinfo['/Title'] = 'Nubo Broschüren 220 x 180 mm, Titel (Seite 1): Blindprägung, Vollton Blindpraegung'
    pdf.save(os.path.join(HIER, PRAEGUNG))
    print('fertig', PRAEGUNG)


if __name__ == '__main__':
    profil = sys.argv[1]
    druck(profil)
    praegung()
