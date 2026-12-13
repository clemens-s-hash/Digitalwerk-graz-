"""Friseur v7.0: Bildseiten 2, 4, 6 nach erneutem Feedback des Gründers (13.12.2026: „noch mehr Farbfilter
über den Hintergrundbildern Seite 2, 4, 6“):
  - Filter in der Seitenfarbe noch dichter: a0 = 0,82 auf Seite 2 und 4 (v6.9: 0,70), 0,86 auf Seite 6
    (v6.9: 0,74). Vom Foto bleibt an der linken Kante etwa 40 % weniger sichtbar als in v6.9.
  - Verlauf, Weichzeichnung, Ausschnitt und Farben unverändert aus v6.9 bzw. v6.4.
Aufruf aus lunora/broschueren:  python3 design/filterbilder_v70.py
Ergebnis: design/img_raum/filter_v70/{s2,s4,s6}_{druck,web}.jpg

Beschreibung aus v6.9:
Friseur v6.9: Bildseiten 2, 4, 6 nach Feedback des Gründers (13.12.2026: „ich hätte gerne noch mehr
Farbfilter über den Hintergrundbildern auf Seite 2, 4 und 6“):
  - Filter in der Seitenfarbe deutlich dichter: a0 = 0,70 auf Seite 2 und 4 (v6.4: 0,52), 0,74 auf Seite 6
    (v6.4: 0,58). Der Salon ist nur noch zu ahnen.
  - Verlauf, Weichzeichnung, Ausschnitt und Farben unverändert aus v6.4.
Aufruf aus lunora/broschueren:  python3 design/filterbilder_v69.py
Ergebnis: design/img_raum/filter_v69/{s2,s4,s6}_{druck,web}.jpg

Beschreibung aus v6.4:
Friseur v6.4: Bildseiten 2, 4, 6 nach Feedback des Gründers (12.12.2026):
  - Über dem ganzen Foto liegt ein spürbarer Filter in der Seitenfarbe (a0 = 0,52 auf Seite 2 und 4,
    0,58 auf Seite 6, vorher 0,30/0,34): Die Seite wirkt durchgehend in ihrer Farbe, der Salon ist nur
    noch leicht im Hintergrund zu sehen.
  - Der Verlauf ist länger und geschmeidiger: flacher Anfang (m0 = 0,45), ganz deckend erst am Beginn
    des rechten Drittels (x1 = 198 mm statt 186 mm), ohne Kante. Die Weichzeichnung setzt früher und
    sanfter ein (ab 30 % statt 45 % des Verlaufs). Kein abrupter Farbwechsel in der Seitenmitte.
  - Seite 2: näher herangezoomt (links 24,5 % des Fotos weg): Die Pflanze und das Fenster links sind
    nicht mehr im Bild.
  - Seite 4 und 6: Ausschnitt wie v6.3; das große Fenster auf Seite 4 liegt unter dem dichten Filter.
Farben wie v6.3 (filterbilder_v63.py). Aufruf aus lunora/broschueren:  python3 design/filterbilder_v64.py
Ergebnis: design/img_raum/filter_v64/{s2,s4,s6}_{druck,web}.jpg

Beschreibung aus v6.3:
Friseur v6.3: wie filterbilder_v58.py (gleiche Bilder, gleicher Verlauf, gleicher Ausschnitt), nur in den
neuen Seitenfarben der Pflaume-Linie:
  Seite 2  #EAE1D8  (Sand, minimal Richtung Taupe)
  Seite 4  #EBE2D9  (Leinen, minimal Richtung Taupe)
  Seite 6  #3D2329  (dunkles Pflaume statt Mokka)

Aufruf aus lunora/broschueren:  python3 design/filterbilder_v63.py
Ergebnis: design/img_raum/filter_v63/{s2,s4,s6}_druck.jpg (303 × 216 mm, 300 ppi)
          design/img_raum/filter_v63/{s2,s4,s6}_web.jpg   (297 × 210 mm, 200 ppi)

Beschreibung aus v5.8:
Friseur v5.8: wie filterbilder_v57.py, aber Seite 4 und 6 mit neuen Bildern im Look der beiden Fotos,
die der Kunde ausgesucht hat (r4_salon_v58.jpg, r6_salon_v58.jpg); Seite 2 bleibt r2_salon_v57.jpg.
Neu: optionaler Ausschnitt (ausschnitt = links, oben, rechts, unten als Anteil des Quellbildes) vor dem
Einpassen – auf Seite 6 wird links die leere Wand abgeschnitten, damit Sessel und Spiegel nach vorne rücken.
Filter, Verlauf und Farben unverändert.

Beschreibung aus v5.3: Bildfilter fest ins Bild eingerechnet, Verlauf über die ganze linke Seitenhälfte.

Wie v5.2 (filterbilder_v52.py) – pro Bildseite ein deckendes Hintergrundbild in Seitengröße inkl. Beschnitt,
keine Transparenz im PDF – aber mit dem Verlauf, wie ihn die Vorlage „From the Grill“ zeigt:

  - Der Filter in Seitenfarbe liegt schon an der linken Kante spürbar über dem Foto (a0).
  - Der Verlauf beginnt ganz links und wird stetig dichter (Hermite-Kurve: startet sofort mit Steigung m0,
    endet ohne Kante), bis vom Foto knapp hinter der Seitenmitte nichts mehr zu sehen ist (ganz deckend ab x1).
  - Rechts davon, also im ganzen rechten Drittel, ist die Fläche reine Seitenfarbe, auf der der Text steht.
  - In der zweiten Hälfte des Verlaufs wird das Foto zusätzlich leicht weich, damit Bildkanten nicht als
    Linie in die Fläche laufen.

Aufruf aus lunora/broschueren:  python3 design/filterbilder_v58.py
Ergebnis: design/img_raum/filter_v58/{s2,s4,s6}_druck.jpg (303 × 216 mm, 300 ppi)
          design/img_raum/filter_v58/{s2,s4,s6}_web.jpg   (297 × 210 mm, 200 ppi)
"""
import os

import numpy as np
from PIL import Image, ImageFilter

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(HIER, 'img_raum')
ZIEL = os.path.join(HIER, 'img_raum', 'filter_v70')
MM = 25.4

# Maße in mm ab der linken Schnittkante (Seitenmitte 148,5 mm, rechtes Drittel ab 198 mm).
# Sichtbar läuft das Foto bis knapp hinter die Seitenmitte aus; ganz deckend ist der Filter bei x1 = 186 mm,
# also vor dem rechten Drittel. An der Textspalte (Seite 2 ab 172, Seite 4 ab 168, Seite 6 ab 158 mm) liegt die
# Deckung bereits bei 96–99 %.
SEITEN = {
    's2': dict(bild='r2_salon_v57.jpg', farbe=(0xEA, 0xE1, 0xD8), pos=(0.5, 0.5), ausschnitt=(0.245, 0.08, 1, 0.96),
               a0=0.82, m0=0.45, x1=198, foto_bis=204, weich=5, weich_ab=0.30),
    's4': dict(bild='r4_salon_v58.jpg', farbe=(0xEB, 0xE2, 0xD9), pos=(0.30, 0.80),
               a0=0.82, m0=0.45, x1=198, foto_bis=204, weich=5, weich_ab=0.30),
    's6': dict(bild='r6_salon_v58.jpg', farbe=(0x3D, 0x23, 0x29), pos=(0.30, 0.70), ausschnitt=(0.12, 0, 1, 1),
               a0=0.86, m0=0.45, x1=198, foto_bis=204, weich=5, weich_ab=0.30),
}

def kurve(t, m0):
    """0 → 1 ohne Endkante: Anfangssteigung m0 (der Verlauf beginnt sofort), Endsteigung 0."""
    return m0 * (t ** 3 - 2 * t ** 2 + t) + (3 * t ** 2 - 2 * t ** 3)


def backen(seite, beschnitt, ppi, **anders):
    """Gibt das fertige Hintergrundbild (PIL, RGB) für eine Seite zurück."""
    p = dict(SEITEN[seite], **anders)
    farbe = np.array(p['farbe'], dtype=np.float64)
    breite = round((297 + 2 * beschnitt) / MM * ppi)
    hoehe = round((210 + 2 * beschnitt) / MM * ppi)

    # Foto wie object-fit:cover in den Bereich [−Beschnitt, foto_bis] legen
    fw = round((beschnitt + p['foto_bis']) / MM * ppi)
    foto = Image.open(os.path.join(QUELLE, p['bild'])).convert('RGB')
    if 'ausschnitt' in p:
        l, o, r, u = p['ausschnitt']
        foto = foto.crop((round(l * foto.width), round(o * foto.height), round(r * foto.width), round(u * foto.height)))
    massstab = max(fw / foto.width, hoehe / foto.height)
    gw, gh = round(foto.width * massstab + .5), round(foto.height * massstab + .5)
    foto = foto.resize((gw, gh), Image.LANCZOS)
    ox, oy = round((gw - fw) * p['pos'][0]), round((gh - hoehe) * p['pos'][1])
    foto = foto.crop((ox, oy, ox + fw, oy + hoehe))
    weich = np.asarray(foto.filter(ImageFilter.GaussianBlur(p['weich'] / MM * ppi)), dtype=np.float64)
    foto = np.asarray(foto, dtype=np.float64)

    bild = np.empty((hoehe, breite, 3), dtype=np.float64)
    bild[:] = farbe

    # Verlauf ab der linken Schnittkante (im Beschnitt links gilt a0)
    x_mm = (np.arange(breite) + .5) / ppi * MM - beschnitt
    t = np.clip(x_mm / p['x1'], 0, 1)

    # Unschärfe nur in der zweiten Hälfte des Verlaufs
    w = np.clip((t - p.get('weich_ab', .45)) / (1 - p.get('weich_ab', .45)), 0, 1)[None, :fw, None]
    w = w * w * (3 - 2 * w)
    bild[:, :fw] = foto * (1 - w) + weich * w

    alpha = p['a0'] + (1 - p['a0']) * kurve(t, p['m0'])
    alpha[x_mm >= p['x1']] = 1.0
    alpha = alpha[None, :, None]
    bild = bild * (1 - alpha) + farbe * alpha

    # feines Rauschen gegen Stufen im Verlauf; die deckende Fläche bleibt exakt Seitenfarbe
    rauschen = np.random.default_rng(7).uniform(-.5, .5, bild.shape) * (alpha < 1)
    bild = np.clip(np.round(bild + rauschen), 0, 255).astype(np.uint8)
    return Image.fromarray(bild, 'RGB')


def alle():
    os.makedirs(ZIEL, exist_ok=True)
    for seite in SEITEN:
        for art, b, ppi, q in (('druck', 3, 300, 92), ('web', 0, 200, 86)):
            pfad = os.path.join(ZIEL, f'{seite}_{art}.jpg')
            backen(seite, b, ppi).save(pfad, quality=q, subsampling=0, dpi=(ppi, ppi), optimize=True)
            print('geschrieben:', os.path.relpath(pfad, HIER))


if __name__ == '__main__':
    alle()
