"""Nubo-Broschüren v11.7: 4c-Druckdaten (PSO Coated v3, FOGRA51) aus der v11.7 (QR-Code auf
https://nubobalance.com/partner).

Neu (15.12.): „die pflaume farbtöne sehen auch nicht aus wie ursprünglich“.
Die v11.6 war relativ farbmetrisch OHNE Tiefenkompensierung gerechnet (gemessen am Papier wie das Original),
z. B. #3D2229 → C47 M97 Y36 K82. Am Bildschirm sieht das aber kein Programm so: reines DeviceCMYK zeigen Vorschau,
Handy und Browser mit eigenem Standardprofil (#350A25, violetter) oder einfacher Formel (#18011D); mit Profil
rechnen sie mit Tiefenkompensierung (MuPDF, Acrobat: #310111) oder perzeptiv (Chrome/PDFium, Poppler: #260812),
also zu dunkel und zu rot. Darum jetzt:
  - Umrechnung sRGB → PSO Coated v3 relativ farbmetrisch MIT Tiefenkompensierung (Standard wie in Photoshop
    und Acrobat): #3D2229 → C52 M73 Y42 K71; zurück mit Tiefenkompensierung genau #3D2229, perzeptiv #332025.
  - Jede CMYK-Farbe (Flächen, Linien, Schrift, Verläufe, Bilder) ist ICCBased mit genau dem Profil der
    Ausgabeabsicht gekennzeichnet; farbrichtige Programme zeigen so das Original, Programme ohne
    Farbmanagement nehmen DeviceCMYK (Alternate). Für die Druckerei sind es dieselben CMYK-Zahlen.
  - Auf Papier wirkt das tiefste Pflaume etwas heller als am hellen Bildschirm (Papierschwarz); das zeigt das
    Musterexemplar. Nur für gestrichenes Papier.

Aufruf: python3 druck_cmyk_v117.py <Pfad zu PSOcoated_v3.icc> (von eci.org, nicht im Repo)
"""
import os
import sys

import pikepdf
from PIL import ImageCms
from pikepdf import Array, Name

import druck_cmyk_v114 as v114
import druck_cmyk_v116 as v116

EIN = 'Nubo_Broschuere_{}_v11.7_220x180_Druck.pdf'
AUS = 'Nubo_Broschuere_{}_v11.7_220x180_Druck_4c_FOGRA51_gestrichen.pdf'
CS = Name('/CSF51')


def _resources_cs(res, cs):
    if '/ColorSpace' not in res:
        res.ColorSpace = pikepdf.Dictionary()
    d = res.ColorSpace
    d[CS] = cs
    for k in list(d.keys()):
        if d[k] == Name.DeviceCMYK:
            d[k] = cs


def _farbraum(obj, cs):
    if obj.get('/ColorSpace') == Name.DeviceCMYK:
        obj.ColorSpace = cs


def _inhalt(stream_owner, res, cs):
    """k/K → ICCBased cs/sc; cs/CS /DeviceCMYK → /CSF51. Liefert die neuen Operationen."""
    neu, n = [], 0
    for operands, op in pikepdf.parse_content_stream(stream_owner):
        o = str(op)
        if o in ('k', 'K'):
            neu.append(([CS], pikepdf.Operator('cs' if o == 'k' else 'CS')))
            neu.append((list(operands), pikepdf.Operator('sc' if o == 'k' else 'SC')))
            n += 1
        elif o in ('cs', 'CS') and operands and operands[0] == Name.DeviceCMYK:
            neu.append(([CS], op))
            n += 1
        elif o in ('BI', 'INLINE IMAGE'):
            raise ValueError('Inline-Bild gefunden, nicht vorgesehen')
        else:
            neu.append((operands, op))
    _resources_cs(res, cs)
    return neu, n


def _ressourcen(pdf, res, cs, gesehen, zaehler):
    for _, x in (res.get('/XObject') or {}).items():
        if x.objgen in gesehen:
            continue
        gesehen.add(x.objgen)
        if x.Subtype == Name.Image:
            if x.get('/ColorSpace') == Name.DeviceCMYK:
                x.ColorSpace = cs
                zaehler['bilder'] += 1
        elif x.Subtype == Name.Form:
            fres = x.get('/Resources')
            if fres is None:
                x.Resources = fres = pikepdf.Dictionary()
            neu, n = _inhalt(x, fres, cs)
            x.write(pikepdf.unparse_content_stream(neu))
            zaehler['farben'] += n
            _ressourcen(pdf, fres, cs, gesehen, zaehler)
            g = x.get('/Group')
            if g is not None and g.get('/CS') == Name.DeviceCMYK:
                g.CS = cs
    for _, sh in (res.get('/Shading') or {}).items():
        _farbraum(sh, cs)
        zaehler['verlaeufe'] += 1
    for _, pat in (res.get('/Pattern') or {}).items():
        if pat.get('/PatternType') == 2:
            _farbraum(pat.Shading, cs)
            zaehler['verlaeufe'] += 1
        elif pat.get('/PatternType') == 1:
            raise ValueError('Kachelmuster gefunden, nicht vorgesehen')


def kennzeichnen(pdf):
    icc = pdf.Root.OutputIntents[0].DestOutputProfile
    icc.N, icc.Alternate = 4, Name.DeviceCMYK
    cs = pdf.make_indirect(Array([Name.ICCBased, icc]))
    gesehen, zaehler = set(), {'farben': 0, 'bilder': 0, 'verlaeufe': 0}
    for page in pdf.pages:
        res = page.resources
        neu, n = _inhalt(page.obj, res, cs)
        page.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(neu))
        zaehler['farben'] += n
        _ressourcen(pdf, res, cs, gesehen, zaehler)
        g = page.obj.get('/Group')
        if g is not None and g.get('/CS') == Name.DeviceCMYK:
            g.CS = cs
        for a in page.obj.get('/Annots', []):
            if '/AP' in a:
                raise ValueError('Anmerkung mit Aussehen gefunden, nicht vorgesehen')
    return zaehler


def druck(profil):
    v114.FLAGS = ImageCms.Flags.BLACKPOINTCOMPENSATION   # relativ farbmetrisch mit Tiefenkompensierung
    w = v114.Wandler(profil)
    for n in v114.NISCHEN:
        ein, aus = os.path.join(v114.HIER, EIN.format(n)), os.path.join(v114.HIER, AUS.format(n))
        pdf = pikepdf.open(ein)
        v114.umwandeln(pdf, w)
        v116.ausgabeabsicht(pdf, profil)
        z = kennzeichnen(pdf)
        pdf.docinfo['/Title'] = f'Nubo Broschüre {n.replace("_", " & ")} 220 x 180 mm, 4c PSO Coated v3 (FOGRA51)'
        pdf.remove_unreferenced_resources()
        pdf.save(aus, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True)
        print('fertig', os.path.basename(aus), z)


if __name__ == '__main__':
    druck(sys.argv[1])
