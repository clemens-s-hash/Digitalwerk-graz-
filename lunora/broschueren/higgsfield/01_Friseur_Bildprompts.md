# Lunora – Test-Broschüre Friseur: Bilder mit Higgsfield

Stand 9. Dezember 2026 · gehört zu `design/Lunora_Broschuere_01_Friseur.pdf`

Modell: **Nano Banana Pro** (Higgsfield), Szenen in 4K, Figuren-Referenzen in 2K. Texturen mit dem Standardmodell.
Verbrauch für die ganze Test-Broschüre: rund 180 Credits (inklusive verworfener Varianten).

## Stil

Stilisierte 3D-Figuren wie aus einem Animationsfilm – keine echten Menschen, keine Fotos.
Kleidung „Quiet Luxury“ mit Glamour: Kaschmir, Seide, Trenchcoat, Goldschmuck – **ohne Logos und ohne
Designer-Taschen, die echten Modellen ähneln**. Räume: Travertin, helle Eiche, Limewash, warmes Tageslicht.

**Figuren** (Referenzbilder zuerst erzeugen, dann bei jeder Szene als `image_references` mitgeben):

- **Julia, 34** – lange, wellige kastanienbraune Haare, Creme-Cardigan aus Kaschmir, Seiden-Top in Champagner,
  weite Hose in Camel, goldene Creolen, feine Goldketten
- **Mira, 41** – platinblonder Bob, schwarzer Rollkragen, sandfarbener Trenchcoat mit Gürtel, goldene Armreifen,
  Sonnenbrille im Haar
- **Daniel** – Friseur (steht für „Ihr Salon“), schwarzes Hemd mit hochgekrempelten Ärmeln, nach hinten frisierte schwarze Haare

## Regeln gegen KI-Fehler (an jeden Prompt anhängen)

> Physically plausible: correct perspective, anatomically correct hands with exactly five fingers, objects held correctly.
> No mirrors and no reflective glass anywhere in the frame. No text, no letters, no numbers, no logos, no watermark.

- **Keine Spiegel.** Spiegelbilder stimmen fast nie (falsche Seite, Spiegel im Spiegel, Handspiegel mit falschem Bild).
- **Handy und Tablet:** Der Bildschirm zeigt zur Person, die draufschaut – im Bild sieht man nur die Rückseite.
  Was auf dem Bildschirm steht, zeigt die Broschüre als eigene Karte neben dem Gerät.
- **Kein Text im Bild** (auch kein Kalender). Denkblasen und Handy-Inhalte setzt das Layout.
- **Einfache Handlungen:** Kopfmassage im Stuhl statt am Waschbecken (Kopf, Becken und Wasser gehen oft schief).
- **Freie Fläche einplanen** („calm empty wall in the upper left“), damit die Denkblase kein Gesicht verdeckt.
- Je Szene 3 Varianten erzeugen und jede in voller Größe prüfen: Hände, Blickrichtung, Bildschirm, Gegenstände.

## Die Bilder

Der Comic folgt einem festen Ablauf: **Situation → sieht das Angebot auf Lunora → geht hin → ist begeistert → bucht gleich wieder.**

| Datei | Seite · Schritt | Szene | Format |
|---|---|---|---|
| `cover.jpg` | 1 · Titel | Julia nach dem Farbtermin, hebt eine glänzende Strähne; Daniel hinter dem Empfang | 4:5 |
| `j1.jpg` | 2 · Die Einladung | Julia zu Hause, hält die Hochzeits-Einladung (Schleife, Trockenblumen) | 16:9 |
| `j2.jpg` | 2 · Sie sieht Ihr Angebot | Julia auf dem Sofa mit dem Handy, Einladung auf dem Couchtisch | 4:3 |
| `j3.jpg` | 2 · Sie findet ein zweites Angebot | Julia am Abend am Esstisch mit Tee und Handy, Einladung an der Vase | 16:9 |
| `j4.jpg` | 2 · Sie kommt zu Ihnen | Julia im Salonstuhl, zeigt ihr glänzendes Haar; Daniel hinter dem Stuhl | 16:9 |
| `j5.jpg` | 2 · Sie geht zum Brow-Lifting | Julia im Kosmetikstudio, die Augenbrauen werden geformt | 4:3 |
| `j6.jpg` | 2 · Sie bucht gleich wieder | Julia am Empfang des Kosmetikstudios, bekommt eine leere Terminkarte | 16:9 |
| `m1.jpg` | 3 · Sie sieht Ihr Angebot | Mira auf der Liege im Kosmetikstudio, schaut aufs Handy | 4:5 |
| `m2.jpg` | 3 · Sie kommt zu Ihnen | Mira im Stuhl, Daniel gibt eine Kopfmassage | 4:5 |
| `m3.jpg` | 3 · Sie bucht wieder | Mira am Empfang, hat gerade gebucht, lächelt Daniel an | 4:5 |
| `fig_*.jpg` | 2, 3 · Figuren | Figuren-Kacheln Julia, Mira, Daniel | 3:4 |
| `tex_*.jpg` | 1, 4 · Stufen | Materialien der Stufen: Sand, Travertin, Marmor, Onyx | 3:2 |

Referenzen für neue Szenen: Figuren-Blatt Julia/Mira, Figuren-Blatt Daniel, dazu das Bild des Raums
(`j2` für die Wohnung, `cover` für den Salon, `j5` für das Kosmetikstudio), damit Räume und Kosmetikerin gleich bleiben.

Verworfen wurden die erste Serie mit Spiegeln (Handspiegel, Spiegel im Spiegel), ein Handy mit dem Bildschirm
zur falschen Seite, Folien wie Haarschleifen auf fertigem Haar, ein Kalender mit englischen Wochentagen und
eine Waschbecken-Szene, in der der Kopf neben dem Becken lag.
