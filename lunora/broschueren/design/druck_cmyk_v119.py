"""Nubo-Broschüren v11.9: 4c-Druckdaten wie v11.8, aber am Bildschirm überall exakt wie das Original.

Neu (15.12.): Doppelseite 8/9 „genau 1:1“ wie die Vorlage, „keine Kanten, keine starken Farbwechsel“ und
„exakt dieser Farbton“ (#3D2329). In der v11.8 rechnete jeder Viewer die CMYK-Zahlen selbst um (Browser und
App mit einer festen Formel ohne Profil: #321C29, Chrome perzeptiv #332024, Bilder teils anders als Flächen).
Darum sah Seite 8 (Bild + Fläche) eine Kante und das Pflaume war zu dunkel.

Lösung, ohne die Druckwerte anzufassen:
  - Jede CMYK-Farbe (Flächen, Schrift, Linien, Verläufe, Bilder) steht im Farbraum
    DeviceN [/Cyan /Magenta /Yellow /Black]. Für die Druckerei sind das die vier Prozessfarben mit denselben
    Prozentwerten wie in der v11.8; es entstehen nur die Platten C, M, Y, K.
  - Alternativfarbraum ist sRGB mit einer Umrechnungstabelle (17 Stützstellen je Kanal) aus PSO Coated v3,
    relativ farbmetrisch mit Tiefenkompensierung. Jeder Viewer zeigt damit dieselbe Farbe wie Acrobat mit
    Profil (höchstens 1 Stufe Abweichung), und Bild und Fläche werden gleich gerechnet.
  - Das Pflaume der Doppelseite liegt genau auf einer Stützstelle mit dem Wert #3D2329. Die Vektorflächen
    bekommen dieselben CMYK-Werte wie die deckende Bildfläche auf Seite 8 (z. B. C52 M73 Y42 K71); damit sind
    Seite 8 und 9 auch im Druck Zahl für Zahl gleich.

Aufruf: python3 druck_cmyk_v119.py <Pfad zu PSOcoated_v3.icc> (von eci.org, nicht im Repo)
"""
import io
import os
import sys
from collections import Counter

import numpy as np
import pikepdf
from PIL import Image, ImageCms
from pikepdf import Array, Dictionary, Name, Operator

HIER = os.path.dirname(os.path.abspath(__file__))
NISCHEN = ('Beauty', 'Sport_Recovery', 'Hotels_Retreats')
EIN = 'Nubo_Broschuere_{}_v11.8_220x180_Druck_4c_FOGRA51_gestrichen.pdf'
AUS = 'Nubo_Broschuere_{}_v11.9_220x180_Druck_4c_FOGRA51_gestrichen.pdf'
SRGB = os.path.join(os.path.dirname(pikepdf.__file__), 'pdfa', 'data', 'sRGB.icc')
PFLAUME = (0x3D, 0x23, 0x29)
PFLAUME_VEKTOR = (0.5216, 0.7255, 0.4275, 0.7059)   # Vektorwert der v11.8 (auf 4 Stellen)
N = 17                                              # Stützstellen je Kanal
SEITE_BILD, SEITE_FLAECHE = 8, 9


def umrechnung(profil):
    return ImageCms.buildTransform(ImageCms.getOpenProfile(profil), ImageCms.getOpenProfile(SRGB), 'CMYK', 'RGB',
                                   renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
                                   flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)


def skalen(anker):
    """Encode je Kanal [0 k]: anker/255 liegt auf Stützstelle m, knapp darüber (+1e-4), damit Rundung in float
    (PDFium) nicht auf die Stützstelle davor fällt."""
    ks = []
    for v in anker:
        v /= 255
        ks.append(float(N - 1) if v == 0 else (np.floor(v * (N - 1) + 1e-9) + 1e-4) / v)
    return ks


def tabelle(t, ks, anker):
    xs = [np.round(np.clip(np.arange(N) / k, 0, 1) * 255).astype(np.uint8) for k in ks]
    K, Y, M, C = np.meshgrid(xs[3], xs[2], xs[1], xs[0], indexing='ij')   # Cyan läuft am schnellsten
    cmyk = np.stack([C, M, Y, K], -1).reshape(1, -1, 4)
    rgb = np.asarray(ImageCms.applyTransform(Image.fromarray(cmyk, 'CMYK'), t)).reshape(N, N, N, N, 3).copy()
    idx = [int(round(a / 255 * k)) for a, k in zip(anker, ks)]
    rgb[idx[3], idx[2], idx[1], idx[0]] = PFLAUME
    return rgb


def bild_pflaume(pdf):
    """CMYK-Wert der deckenden Fläche im Hintergrundbild von Seite 8 (häufigster Wert rechts)."""
    def suche(res):
        for _, x in (res.get('/XObject') or {}).items():
            if x.Subtype == Name.Image and int(x.Width) == 3579:
                return x
            if x.Subtype == Name.Form:
                r = suche(x.get('/Resources') or Dictionary())
                if r is not None:
                    return r
    x = suche(pdf.pages[SEITE_BILD - 1].resources)
    a = np.asarray(Image.open(io.BytesIO(x.read_raw_bytes())))   # PIL dreht Adobe-CMYK zurück
    assert a.shape[2] == 4 and list(x.Decode) == [1, 0] * 4
    wert, anzahl = Counter(map(tuple, a[200:2400, 2450:3500].reshape(-1, 4).tolist())).most_common(1)[0]
    assert anzahl == 2200 * 1050, 'deckende Fläche nicht einfarbig'
    return wert


def farbraum(pdf, t, anker):
    ks = skalen(anker)
    rgb = tabelle(t, ks, anker)
    fn = pdf.make_stream(rgb.astype(np.uint8).tobytes(), FunctionType=0, Domain=[0, 1] * 4, Range=[0, 1] * 3,
                         Size=[N] * 4, BitsPerSample=8, Encode=[v for k in ks for v in (0, round(float(k), 6))],
                         Decode=[0, 1] * 3)
    with open(SRGB, 'rb') as f:
        srgb = pdf.make_stream(f.read(), N=3, Alternate=Name.DeviceRGB)
    return Array([Name.DeviceN, Array([Name.Cyan, Name.Magenta, Name.Yellow, Name.Black]),
                  Array([Name.ICCBased, srgb]), fn])


def _ist_pflaume(werte):
    return len(werte) == 4 and tuple(round(float(v), 4) for v in werte) == PFLAUME_VEKTOR


def _inhalt(owner, ziel, z):
    neu = []
    for operands, op in pikepdf.parse_content_stream(owner):
        o = str(op)
        if o in ('sc', 'SC') and len(operands) == 4:
            if _ist_pflaume(operands):
                operands = list(ziel)
                z['pflaume'] += 1
            neu.append((operands, Operator('scn' if o == 'sc' else 'SCN')))
            z['farben'] += 1
        elif o in ('k', 'K', 'rg', 'RG', 'g', 'G', 'BI', 'INLINE IMAGE'):
            raise ValueError(f'unerwarteter Operator {o}')
        else:
            neu.append((operands, op))
    return pikepdf.unparse_content_stream(neu)


def _verlauf(sh, ziel, z):
    f = sh.Function
    for g in (f.Functions if '/Functions' in f else [f]):
        for key in ('/C0', '/C1'):
            if key in g and _ist_pflaume(g[key]):
                g[key] = Array(list(ziel))
                z['pflaume'] += 1


def umstellen(pdf, profil):
    icc = pdf.Root.OutputIntents[0].DestOutputProfile
    alt = [o for o in pdf.objects if isinstance(o, Array) and len(o) == 2 and o[0] == Name.ICCBased
           and o[1].objgen == icc.objgen]
    assert len(alt) == 1, 'ICCBased-Farbraum der v11.8 nicht eindeutig'
    cs = alt[0]
    anker = bild_pflaume(pdf)
    ziel = [round(v / 255, 6) for v in anker]
    neu = farbraum(pdf, umrechnung(profil), anker)
    while len(cs):
        del cs[0]
    for x in neu:
        cs.append(x)                       # dasselbe Objekt: Bilder, Verläufe und /CSF51 zeigen jetzt auf DeviceN
    z, gesehen = Counter(), set()

    def ressourcen(res):
        for _, x in (res.get('/XObject') or {}).items():
            if x.objgen in gesehen:
                continue
            gesehen.add(x.objgen)
            if x.Subtype == Name.Image:
                z['bilder'] += x.get('/ColorSpace') is not None and x.ColorSpace.objgen == cs.objgen
            else:
                x.write(_inhalt(x, ziel, z))
                ressourcen(x.get('/Resources') or Dictionary())
        for _, sh in (res.get('/Shading') or {}).items():
            _verlauf(sh, ziel, z)
            z['verlaeufe'] += 1
        for _, pat in (res.get('/Pattern') or {}).items():
            _verlauf(pat.Shading, ziel, z)
            z['verlaeufe'] += 1

    for page in pdf.pages:
        page.obj.Contents = pdf.make_stream(_inhalt(page.obj, ziel, z))
        ressourcen(page.resources)
    return anker, dict(z)


def druck(profil):
    for n in NISCHEN:
        ein, aus = os.path.join(HIER, EIN.format(n)), os.path.join(HIER, AUS.format(n))
        pdf = pikepdf.open(ein)
        anker, z = umstellen(pdf, profil)
        pdf.docinfo['/Title'] = f'Nubo Broschüre {n.replace("_", " & ")} 220 x 180 mm, 4c PSO Coated v3 (FOGRA51)'
        pdf.remove_unreferenced_resources()
        pdf.save(aus, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True)
        print('fertig', os.path.basename(aus), 'Pflaume CMYK', anker, z)


if __name__ == '__main__':
    druck(sys.argv[1])
