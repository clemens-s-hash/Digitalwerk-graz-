# Lunora – Test-Broschüre Friseur: Bild-Prompts für Higgsfield

Stand 9. Dezember 2026 · gehört zu `Lunora_Skript_01_Friseur.pdf` (Entwurf v3)

Ziel: **eine** Test-Broschüre (Friseur) mit 7 Bildern – 1 Titelbild (Seite 1) und 6 Comic-Panels (Seite 3–4).
Budget: **1.200 Credits**. Zuerst ein einzelnes Testbild erzeugen, den Credit-Verbrauch prüfen, dann den Rest.

## Regeln für alle Bilder

- **Kein Text im Bild.** Sprechblasen, Handy-Inhalte und Überschriften setzt Jonas später im Design.
  KI-Modelle schreiben deutschen Text oft fehlerhaft.
- **Handy- und Tablet-Screens leer lassen** (heller, leerer Screen), damit die Lunora-Oberfläche später eingesetzt werden kann.
- **Gleicher Stil in allen 7 Bildern**: feine Linienzeichnung wie die Lunora-Skizze „Curated with Intention“, viel Weißraum, eine Akzentfarbe.
- **Gleiche Figuren**: Julia und Mira in jedem Panel gleich beschreiben (siehe unten). Wenn Higgsfield ein Referenzbild
  oder eine Figuren-Funktion anbietet: das erste gelungene Bild von Julia bzw. Mira als Referenz verwenden.
- Prompts auf Englisch (die meisten Bildmodelle verstehen Englisch am besten).

**Stil-Block** (an jeden Prompt anhängen):

> elegant fine-line ink illustration, minimal editorial sketch style, thin black hand-drawn lines on warm off-white paper,
> generous white space, single muted sand-gold accent colour (#B08A58) used sparingly, calm luxurious atmosphere,
> no text, no letters, no logos, no watermark

**Figuren:**

- **Julia** – woman, 34, shoulder-length wavy brunette hair, warm smile, elegant casual clothes
- **Mira** – woman, 41, short platinum-blonde bob, slim, calm expression, minimalist style

## Die 7 Bilder

| # | Wo | Format | Prompt (plus Stil-Block) |
|---|---|---|---|
| 1 | Seite 1 – Titelbild | 4:5 hoch | A client in a premium hair salon in Graz looks at her freshly coloured glossy hair in a large mirror, the stylist smiles behind her; on the counter beside her a smartphone with a blank bright screen; soft daylight, plants, refined interior |
| 2 | Panel 1 – Farbtermin | 1:1 | Julia (woman, 34, shoulder-length wavy brunette hair) sits in a salon chair with foils in her hair, happily surprised, looking at a tablet with a blank screen that the stylist holds out to her |
| 3 | Panel 2 – Vor der Hochzeit | 1:1 | Julia (woman, 34, shoulder-length wavy brunette hair) at home in front of a mirror, looking at her eyebrows thoughtfully but hopeful; a wedding invitation card pinned on the fridge behind her; smartphone with blank screen in her hand |
| 4 | Panel 3 – Seitdem | 1:1 | Julia (woman, 34, shoulder-length wavy brunette hair) relaxed on a treatment chair in a calm beauty studio, a cosmetician shaping her brows; a small wall calendar with circled dates in the background |
| 5 | Panel 4 – Und umgekehrt | 1:1 | Mira (woman, 41, short platinum-blonde bob) lies on a treatment bed in a beauty studio with a face mask, holding up a smartphone with a blank screen, curious and slightly excited expression |
| 6 | Panel 5 – Samstag, 9:00 | 1:1 | Mira (woman, 41, short platinum-blonde bob) leans back at a salon wash basin, eyes closed, deeply relaxed, while a hairdresser gives her a head massage; morning light |
| 7 | Panel 6 – An der Kassa | 1:1 | Mira (woman, 41, short platinum-blonde bob) at the salon reception, smiling, her hair shiny, booking her next appointment on a tablet with a blank screen; the stylist smiles back |

## Ablauf (Vorschlag)

1. Bild 1 (Titelbild) erzeugen → Credit-Verbrauch notieren → Stil mit dem Nutzer abstimmen.
2. Panel 1 und Panel 4 erzeugen → das sind die Referenzen für Julia und Mira.
3. Panels 2, 3, 5, 6 mit denselben Figuren erzeugen.
4. Bilder im Ordner `lunora/broschueren/higgsfield/01_Friseur/` speichern (`01_titel.png`, `02_panel1.png` …).
5. Danach: Test-Broschüre Friseur als PDF mit Bildern, Texten aus `src/inhalt.py` und `src/comic.py`
   (Sprechblasen = Gedanken der Kundin, als Denkblasen über die Bilder gelegt).
