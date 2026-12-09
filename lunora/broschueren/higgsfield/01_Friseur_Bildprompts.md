# Lunora – Test-Broschüre Friseur: Bilder mit Higgsfield

Stand 9. Dezember 2026 · gehört zu `design/Lunora_Broschuere_01_Friseur.pdf`

Modell: **Nano Banana Pro** (Higgsfield), Szenen in 4K, Figuren-Referenzen in 2K. Texturen mit dem Standardmodell.
Verbrauch für die ganze Test-Broschüre: rund 130 Credits (inklusive verworfener Varianten).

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

| Datei | Szene | Format |
|---|---|---|
| `cover.jpg` | Julia nach dem Farbtermin, hebt eine glänzende Strähne; Daniel hinter dem Empfang | 4:5 |
| `p1.jpg` | Julia im Stuhl hält das Tablet, Daniel schaut über ihre Schulter | 16:9 |
| `p2.jpg` | Julia zu Hause auf dem Sofa mit dem Handy, Hochzeits-Einladung auf dem Tisch | 4:3 |
| `p3.jpg` | Julia im Kosmetikstudio, die Augenbrauen werden geformt | 4:3 |
| `p4.jpg` | Mira nach der Behandlung auf der Liege, schaut aufs Handy | 4:5 |
| `p5.jpg` | Mira im Stuhl, Daniel gibt eine Kopfmassage | 4:5 |
| `p6.jpg` | Mira am Empfang, hat gerade gebucht, lächelt Daniel an | 4:5 |
| `fig_*.jpg` | Figuren-Kacheln Julia, Mira, Daniel | 3:4 |
| `tex_*.jpg` | Materialien der Stufen: Sand, Travertin, Marmor, Onyx | 3:2 |

Verworfen wurden die erste Serie mit Spiegeln (Handspiegel, Spiegel im Spiegel), ein Handy mit dem Bildschirm
zur falschen Seite, Folien wie Haarschleifen auf fertigem Haar, ein Kalender mit englischen Wochentagen und
eine Waschbecken-Szene, in der der Kopf neben dem Becken lag.
