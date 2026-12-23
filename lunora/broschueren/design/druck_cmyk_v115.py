"""Nubo-Broschüren v11.5: 4c-Druckdaten für die Medienfabrik Graz, wie v11.4 (druck_cmyk_v114.py).

Eingang ist die v11.5 (neuer QR-Code auf Seite 7 in allen drei Nischen, echte Fotos auf Seite 4, 6, 8 in Beauty).
Umwandlung, Profil (PSO Uncoated v3, FOGRA52), Seitenrahmen und OutputIntent sind unverändert die der v11.4.
Die Blindprägung (nur Titelseite) ändert sich nicht: Nubo_Broschueren_v11.4_220x180_Titel_Blindpraegung.pdf gilt weiter.

Aufruf: python3 druck_cmyk_v115.py <Pfad zum ICC-Profil PSOuncoated_v3_FOGRA52.icc> (nicht im Repo)
"""
import sys

import druck_cmyk_v114 as v114

v114.EIN = 'Nubo_Broschuere_{}_v11.5_220x180_Druck.pdf'
v114.AUS = 'Nubo_Broschuere_{}_v11.5_220x180_Druck_4c_FOGRA52.pdf'

if __name__ == '__main__':
    v114.druck(sys.argv[1])
