"""Nubo-Broschüren v11.8: 4c-Druckdaten wie v11.7 (PSO Coated v3, FOGRA51, mit Tiefenkompensierung, alle
CMYK-Farben ICCBased), aus der v11.8 (Seite 8 und 9 mit exakt gleichem Pflaume #3D2329).

Aufruf: python3 druck_cmyk_v118.py <Pfad zu PSOcoated_v3.icc> (von eci.org, nicht im Repo)
"""
import sys

import druck_cmyk_v117 as v117

v117.EIN = 'Nubo_Broschuere_{}_v11.8_220x180_Druck.pdf'
v117.AUS = 'Nubo_Broschuere_{}_v11.8_220x180_Druck_4c_FOGRA51_gestrichen.pdf'

if __name__ == '__main__':
    v117.druck(sys.argv[1])
