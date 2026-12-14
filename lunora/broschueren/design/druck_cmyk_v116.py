"""Nubo-Broschüren v11.6: 4c-Druckdaten, in denen das Pflaume die Farbe des Originals behält.

Auftrag des Gründers (14.12.): „die pflaume farbtöne wurden verändert und sind nicht mehr wie ursprünglich“ und
„ich will das es in der pdf die farbe hat die es ursprünglich hatte“.

Ursache: In v11.4/v11.5 ist alles auf PSO Uncoated v3 (FOGRA52, ungestrichenes Papier) umgerechnet. Dort ist
das tiefste Schwarz L* 29, das Pflaume (L* 14–22) wird grau-mauve. Auf premium gestrichenem Papier (gloss oder
matt, PSO Coated v3, FOGRA51) liegt es im Farbumfang. Darum hier:
  - Profil PSO Coated v3 (ECI, FOGRA51, max. 300 % Farbauftrag), relativ farbmetrisch OHNE Tiefenkompensierung:
    so bleiben die Pflaume-Töne farbmetrisch wie im Original (#4C2C33 → #4C2C33, #3D2329 → #3E252A).
  - Sonst genau wie v11.4: Flächen, Linien, Schrift, Verläufe, Fotos, Seitenrahmen, OutputIntent.
  - Eingang: die v11.6 (RGB; Beauty mit transparenterem Filter auf S. 4, 6, 8, sonst wie v11.5).
    Die Blindprägung der v11.4 gilt weiter.
Diese Dateien sind für gestrichenes Papier. Druckt die Druckerei auf ungestrichenem Papier, wird das Pflaume dort
wieder heller, egal mit welcher Datei.

Aufruf: python3 druck_cmyk_v116.py <Pfad zu PSOcoated_v3.icc> (von eci.org, nicht im Repo)
"""
import os
import sys

import pikepdf

import druck_cmyk_v114 as v114

EIN = 'Nubo_Broschuere_{}_v11.6_220x180_Druck.pdf'
AUS = 'Nubo_Broschuere_{}_v11.6_220x180_Druck_4c_FOGRA51_gestrichen.pdf'


def ausgabeabsicht(pdf, profil):
    with open(profil, 'rb') as f:
        icc = pdf.make_stream(f.read())
    icc.N = 4
    pdf.Root.OutputIntents = pikepdf.Array([pikepdf.Dictionary(
        Type=pikepdf.Name.OutputIntent, S=pikepdf.Name.GTS_PDFX,
        OutputConditionIdentifier=pikepdf.String('FOGRA51'),
        OutputCondition=pikepdf.String('PSO Coated v3 (FOGRA51), premium gestrichenes Papier'),
        RegistryName=pikepdf.String('http://www.color.org'),
        Info=pikepdf.String('PSO Coated v3 (FOGRA51)'),
        DestOutputProfile=icc)])


def druck(profil):
    v114.FLAGS = 0            # relativ farbmetrisch ohne Tiefenkompensierung
    w = v114.Wandler(profil)
    for n in v114.NISCHEN:
        ein, aus = os.path.join(v114.HIER, EIN.format(n)), os.path.join(v114.HIER, AUS.format(n))
        pdf = pikepdf.open(ein)
        v114.umwandeln(pdf, w)
        ausgabeabsicht(pdf, profil)
        pdf.docinfo['/Title'] = f'Nubo Broschüre {n.replace("_", " & ")} 220 x 180 mm, 4c PSO Coated v3 (FOGRA51)'
        pdf.remove_unreferenced_resources()
        pdf.save(aus, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True)
        print('fertig', os.path.basename(aus))


if __name__ == '__main__':
    druck(sys.argv[1])
