#!/usr/bin/env python3
"""Baut aus inhalt.py + comic.py je Nische eine 4-seitige HTML-Broschüre (Skript-Entwurf)
und eine Markdown-Datei mit allen Texten. PDF-Erzeugung: node src/render.js (siehe unten)."""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from inhalt import (NISCHEN, GRUNDLAGE, SO_GEHTS, SO_GEHTS_ARZT, KOND_STUDIO, KOND_HOTEL, KOND_ARZT,
                    KOND_RETREAT, GARANTIEN, GARANTIEN_ARZT, GRUENDUNG)
from comic import COMIC, STIL

ROOT = os.path.dirname(HERE)
OUT_HTML = os.path.join(ROOT, 'html')
os.makedirs(OUT_HTML, exist_ok=True)
STAND = '8. Dezember 2026'
KOND = {'studio': KOND_STUDIO, 'hotel': KOND_HOTEL, 'arzt': KOND_ARZT, 'retreat': KOND_RETREAT}


def t(s):
    """Text escapen, Platzhalter [..] markieren, geschützte Leerzeichen setzen."""
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]*)\]', r'<span class="ph">[\1]</span>', s)
    s = re.sub(r'(\d) (€|%|Min\.|Nächte|Punkte|Flaschen|Stunden|Zimmer)', '\\1\u00a0\\2', s)
    s = s.replace('z. B.', 'z.\u00a0B.')
    return s


CSS = """
@page { size: A4; margin: 0; }
:root { --ink:#24211d; --muted:#6f675d; --soft:#9a9187; --line:#e7dfd2; --trav:#f6f1e8; --trav2:#ece3d4;
        --sand:#b08a58; --sandd:#80633b; --onyx:#1f1c19; --sage:#eef3ec; --saged:#45603f; --ph:#f3e6cf; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: Inter, "DejaVu Sans", sans-serif; font-size: 8.8pt; line-height: 1.4; color: var(--ink); }
p { margin: 0; } b { font-weight: 600; }
h1, h2, h3 { font-family: "Bitstream Charter", Georgia, serif; color: var(--onyx); margin: 0; font-weight: 700; }
.page { position: relative; width: 210mm; height: 296.8mm; overflow: hidden; break-after: page; }
.page:last-child { break-after: auto; }
.inner { position: absolute; top: 12mm; left: 15mm; right: 15mm; bottom: 14mm; overflow: hidden; }
.foot { position: absolute; left: 15mm; right: 15mm; bottom: 7mm; display: flex; justify-content: space-between;
        font-size: 7.2pt; color: var(--soft); border-top: 1px solid var(--line); padding-top: 1.6mm; }
.ph { background: var(--ph); border-radius: 3px; padding: 0 .7mm; }
.top { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4mm; }
.kicker { font: 600 7.6pt Inter, sans-serif; letter-spacing: .2em; text-transform: uppercase; color: var(--sandd); }
.tagline { font: italic 9pt "Bitstream Charter", Georgia, serif; color: var(--soft); }
h1 { font-size: 23pt; line-height: 1.1; margin-bottom: 2.4mm; }
.lead { font-size: 10pt; color: #4f483f; margin-bottom: 1.6mm; }
.club { font-size: 8.6pt; color: var(--muted); margin-bottom: 4mm; }
.hero { background: var(--onyx); border-radius: 10px; padding: 3.4mm 5mm 4mm; margin-bottom: 4.2mm; }
.hero .cap { font: 600 6.9pt Inter, sans-serif; letter-spacing: .18em; text-transform: uppercase; color: var(--sand); margin-bottom: 1.4mm; }
.hero h3 { color: #fff; font-size: 13pt; margin-bottom: 1.6mm; }
.hero p { color: #e9e3d9; font-size: 9pt; line-height: 1.45; }
h2 { font-size: 13pt; margin: 0 0 2.4mm; }
.cards { display: grid; grid-template-columns: 1fr 1fr; gap: 2mm 3mm; margin-bottom: 4mm; }
.card { display: grid; grid-template-columns: 6mm 1fr; gap: 1.6mm; background: var(--trav); border-radius: 8px; padding: 2mm 3mm; }
.card .no { font: 700 12pt "Bitstream Charter", Georgia, serif; color: var(--sand); line-height: 1.1; }
.card b { display: block; font-size: 8.8pt; color: var(--onyx); margin-bottom: .5mm; }
.card p { font-size: 8.3pt; color: #3d3730; line-height: 1.36; }
.img { border: 1.2px dashed #c9bba5; border-radius: 8px; padding: 2mm 3mm; font-size: 7.7pt; color: var(--muted); background: #fcfaf6; }
.img b { font: 600 6.6pt Inter, sans-serif; letter-spacing: .14em; text-transform: uppercase; color: var(--sandd); margin-right: 1.5mm; }
.steps { display: grid; grid-template-columns: repeat(4, 1fr); gap: 2.4mm; margin-bottom: 4mm; }
.step { background: var(--trav); border-radius: 8px; padding: 2.2mm 2.6mm; }
.step .n { font: 700 15pt "Bitstream Charter", Georgia, serif; color: var(--sand); line-height: 1; }
.step b { display: block; margin: 1mm 0 .6mm; font-size: 9pt; }
.step p { font-size: 8pt; color: #3d3730; line-height: 1.35; }
table.k { width: 100%; border-collapse: collapse; margin-bottom: 4mm; font-size: 8.4pt; }
table.k td { padding: 1.35mm 2mm; border-bottom: 1px solid var(--line); vertical-align: top; }
table.k td:first-child { width: 37%; font-weight: 600; color: var(--onyx); }
table.k tr:first-child td { border-top: 1px solid var(--line); }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 2mm 3mm; margin-bottom: 4mm; }
.g { border-left: 2.5px solid var(--sand); padding: .6mm 0 .6mm 2.6mm; }
.g b { display: block; font-size: 8.6pt; } .g p { font-size: 8.1pt; color: #3d3730; line-height: 1.35; }
.vs { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; margin-bottom: 4mm; }
.vs > div { border-radius: 8px; padding: 2.4mm 3mm; }
.vs .r { background: #f4f2ef; } .vs .b { background: var(--sage); }
.vs .l { font: 600 6.8pt Inter, sans-serif; letter-spacing: .14em; text-transform: uppercase; margin-bottom: 1mm; }
.vs .r .l { color: var(--soft); } .vs .b .l { color: var(--saged); }
.vs b { display: block; font-size: 9pt; margin-bottom: .6mm; } .vs p { font-size: 8.1pt; color: #3d3730; }
.vsnote { font-size: 8.1pt; color: var(--muted); margin: -2.6mm 0 4mm; }
.gr { background: var(--trav2); border-radius: 8px; padding: 2.6mm 3.4mm; font-size: 8.4pt; margin-bottom: 4mm; }
.gr b { color: var(--sandd); }
.close { font: 11.5pt/1.4 "Bitstream Charter", Georgia, serif; color: var(--onyx); border-top: 1px solid var(--line);
         border-bottom: 1px solid var(--line); padding: 2.6mm 0; margin-bottom: 4mm; }
.who { font-size: 8.6pt; color: var(--muted); margin-bottom: 1.6mm; }
.who b { color: var(--onyx); }
.aus { font-size: 8.6pt; background: #f4f2ef; border-radius: 8px; padding: 2mm 3mm; margin-bottom: 3mm; }
.comic { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; }
.panel { border: 1.4px solid var(--onyx); border-radius: 6px; padding: 2.2mm 2.6mm 2.4mm; display: flex; flex-direction: column; gap: 1.5mm; }
.panel .h { display: flex; gap: 2mm; align-items: baseline; }
.panel .pn { font: 700 11pt "Bitstream Charter", Georgia, serif; color: var(--sand); }
.panel .ze { font: 600 7pt Inter, sans-serif; letter-spacing: .12em; text-transform: uppercase; color: var(--sandd); }
.panel .img { min-height: 36mm; }
.panel .tx { font-size: 8.4pt; line-height: 1.38; }
.bub { position: relative; align-self: flex-start; background: #fff; border: 1.2px solid var(--onyx); border-radius: 12px;
       padding: 1.2mm 2.8mm; font: italic 8.6pt "Bitstream Charter", Georgia, serif; margin-left: 3mm; }
.bub::before { content: ""; position: absolute; left: -2.2mm; top: 1.6mm; border: 1.1mm solid transparent; border-right-color: var(--onyx); }
.res { margin-bottom: 4mm; } .res .eb { margin-top: 2.6mm; }
table.e { width: 100%; border-collapse: collapse; font-size: 8.5pt; }
table.e td { padding: 1.5mm 2mm; border-bottom: 1px solid var(--line); }
table.e td:first-child { width: 52%; } table.e td:last-child { text-align: right; font-weight: 600; }
table.e tr:last-child td { border-bottom: 2px solid var(--onyx); }
.eb { font: 11pt/1.42 "Bitstream Charter", Georgia, serif; color: var(--onyx); }
.small { font-size: 7.4pt; color: var(--soft); margin-top: 1.4mm; }
.hint { font-size: 7.8pt; color: #6b4b1f; background: #fbf1df; border-radius: 6px; padding: 1.8mm 2.6mm; margin-bottom: 4mm; }
.cta { background: var(--onyx); color: #fff; border-radius: 10px; padding: 3.4mm 5mm; }
.cta .cap { font: 600 6.9pt Inter, sans-serif; letter-spacing: .18em; text-transform: uppercase; color: var(--sand); margin-bottom: 1.2mm; }
.cta p { font-size: 9pt; color: #e9e3d9; } .cta h3 { color: #fff; font-size: 12.5pt; margin-bottom: 1.2mm; }
.cta .ph { color: var(--onyx); }
.mb { margin-bottom: 4mm; }
"""


def page(inner, n, nische):
    return (f'<section class="page"><div class="inner">{inner}</div>'
            f'<div class="foot"><span>Lunora · Broschüre {t(nische["name"])} · Skript-Entwurf v1 · Stand {STAND}</span>'
            f'<span>Seite {n} von 4</span></div></section>')


def img(txt, label='Bild-Platzhalter'):
    return f'<div class="img"><b>{label}</b>{t(txt)}</div>'


def seite1(n):
    cards = ''.join(f'<div class="card"><div class="no">{i}</div><div><b>{t(a)}</b><p>{t(b)}</p></div></div>'
                    for i, (a, b) in enumerate(n['args'], 1))
    return (f'<div class="top"><div class="kicker">Lunora · {t(n["fuer"])}</div><div class="tagline">Curated with Intention</div></div>'
            f'<h1>{t(n["titel"])}</h1><p class="lead">{t(n["unter"])}</p><p class="club">{t(GRUNDLAGE["club"])}</p>'
            f'<div class="hero"><div class="cap">Ihr größter Vorteil</div><h3>{t(n["top"][0])}</h3><p>{t(n["top"][1])}</p></div>'
            f'<h2>Was Lunora Ihnen bringt</h2><div class="cards">{cards}</div>' + img(n['bild1']).replace('class="img"', 'class="img" style="min-height:48mm"'))


def seite2(n):
    arzt = n['kond'] == 'arzt'
    steps = ''.join(f'<div class="step"><div class="n">{i}</div><b>{t(a)}</b><p>{t(b)}</p></div>'
                    for i, (a, b) in enumerate(SO_GEHTS_ARZT if arzt else SO_GEHTS, 1))
    kond = ''.join(f'<tr><td>{t(a)}</td><td>{t(b)}</td></tr>' for a, b in KOND[n['kond']])
    gar = ''.join(f'<div class="g"><b>{t(a)}</b><p>{t(b)}</p></div>' for a, b in (GARANTIEN_ARZT if arzt else GARANTIEN))
    if n['bonus_rabatt']:
        (r1, r2), (b1, b2) = n['bonus_rabatt']
        vs = (f'<h2>Rabatt oder Bonus – Sie entscheiden</h2><div class="vs">'
              f'<div class="r"><div class="l">Rabatt</div><b>{t(r1)}</b><p>{t(r2)}</p></div>'
              f'<div class="b"><div class="l">Bonus – unsere Empfehlung</div><b>{t(b1)}</b><p>{t(b2)}</p></div></div>'
              f'<p class="vsnote">Was es als Bonus gibt und wie viele Punkte dafür nötig sind, legen Sie selbst fest. '
              f'Rabatt geht auch – wir empfehlen den Bonus, weil Ihr Preis dann im Kopf bleibt.</p>')
        gr = GRUENDUNG
        close = GRUNDLAGE['abschluss']
    else:
        vs = ('<h2>Keine Rabatte, keine Werbung</h2><div class="vs"><div class="b"><div class="l">So bleibt es seriös</div>'
              '<b>Ihre Honorare bleiben unberührt</b><p>Lunora bewirbt bei Ärzt:innen keine Preise, keine Nachlässe und keine '
              'verschreibungspflichtigen Mittel. Sichtbar ist ein sachliches Profil – nur für die Stufen, die Sie wählen.</p></div>'
              '<div class="r"><div class="l">Was Sie bestimmen</div><b>Welche Termine, für wen, wann</b><p>Sie geben nur frei, was Sie '
              'freigeben wollen: z. B. kurzfristig abgesagte Erstberatungen, sichtbar ab Onyx.</p></div></div>')
        gr = ('Höchstens [2] Praxen pro Fachrichtung und Stadt. Die ersten Praxen behalten ihre Monatsgebühr für immer '
              'und bestimmen mit, wie der Ärzte-Bereich aussieht. Hinweis: Der Stufen-Filter für Ärzt:innen ist in Arbeit – '
              'Start [Monat Jahr].')
        close = ('Im besten Fall füllen Sie abgesagte Termine mit Patientinnen, die Sie sich wünschen. '
                 'Im schlechtesten Fall kündigen Sie nach einem Monat.')
    return (f'<h2>So funktioniert es</h2><div class="steps">{steps}</div>'
            f'<h2>Ihre Konditionen</h2><table class="k">{kond}</table>'
            f'<h2>Unsere Garantien</h2><div class="two">{gar}</div>{vs}'
            f'<div class="gr"><b>Gründungsplätze. </b>{t(gr)}</div><p class="close">{t(close)}</p>' + img(n['bild2']))


def seite3(n):
    f = n['fall']
    pan = ''.join(f'<div class="panel"><div class="h"><span class="pn">{i}</span><span class="ze">{t(z)}</span></div>'
                  f'{img(b, "Bild")}<p class="tx">{t(x)}</p><div class="bub">{t(s)}</div></div>'
                  for i, (z, b, x, s) in enumerate(COMIC[n['nr']], 1))
    return (f'<div class="top"><div class="kicker">Fallbeispiel – als Comic</div><div class="tagline">So sieht das in der Praxis aus</div></div>'
            f'<h1 style="font-size:19pt">{t(f["titel"])}</h1><p class="who">{t(f["personen"])}</p>'
            f'<div class="aus"><b>Ausgangslage: </b>{t(f["ausgang"])}</div><div class="comic">{pan}</div>'
            f'<p class="small">Comic-Stil: {t(STIL)}</p>')


def seite4(n):
    f = n['fall']
    erg = ''.join(f'<tr><td>{t(a)}</td><td>{t(b)}</td></tr>' for a, b in f['ergebnis'])
    warum = ''.join(f'<div class="card"><div class="no">{i}</div><div><b>{t(a)}</b><p>{t(b)}</p></div></div>'
                    for i, (a, b) in enumerate(f['warum'], 1))
    ang = ''.join(f'<div class="g"><b>{t(a)}</b><p>{t(b)}</p></div>' for a, b in f['angebot'])
    hint = f'<div class="hint"><b>Hinweis: </b>{t(f["hinweis"])}</div>' if f.get('hinweis') else ''
    return (f'<div class="kicker" style="margin-bottom:4mm">Fallbeispiel – was das für Sie bedeutet</div>'
            f'<h2>Das Ergebnis für Sie</h2><div class="res"><div><table class="e">{erg}</table>'
            f'<p class="small">Beispielwerte. Ihre Zahlen hängen von Ihren Preisen und Ihrem Bonus ab.</p></div>'
            f'<p class="eb">{t(f["ergebnis_text"])}</p></div>'
            f'<h2>Warum es wirkt</h2><div class="cards">{warum}</div>'
            f'<h2>Ihr Angebot – Sie entscheiden</h2><div class="two" style="grid-template-columns:1fr 1fr 1fr">{ang}</div>{hint}'
            f'<div class="cta"><div class="cap">Nächster Schritt</div><h3>15 Minuten – und Sie sind dabei.</h3>'
            f'<p>Wir kommen vorbei, richten alles ein und legen mit Ihnen Ihr erstes Angebot an. '
            f'{t("[Name] · [Telefon] · [E-Mail] · [Website]")}</p></div>')


def build_html(n):
    pages = [seite1(n), seite2(n), seite3(n), seite4(n)]
    body = ''.join(page(p, i, n) for i, p in enumerate(pages, 1))
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Lunora – Broschüre {t(n["name"])} '
            f'(Skript-Entwurf v1)</title><style>{CSS}</style></head><body>{body}</body></html>')


def md(n):
    f = n['fall']
    L = [f'# Lunora – Broschüre {n["name"]}', f'*{n["fuer"]} · Skript-Entwurf v1 · Stand {STAND}*', '',
         '## Seite 1 – Vorteile', '', f'**Kicker:** Lunora · {n["fuer"]}  ·  **Tagline:** Curated with Intention', '',
         f'### {n["titel"]}', '', n['unter'], '', GRUNDLAGE['club'], '',
         f'**Ihr größter Vorteil – {n["top"][0]}**', '', n['top'][1], '', '**Was Lunora Ihnen bringt**', '']
    L += [f'{i}. **{a}** – {b}' for i, (a, b) in enumerate(n['args'], 1)]
    L += ['', f'> Bild-Platzhalter: {n["bild1"]}', '', '## Seite 2 – So funktioniert es', '']
    arzt = n['kond'] == 'arzt'
    L += [f'{i}. **{a}** – {b}' for i, (a, b) in enumerate(SO_GEHTS_ARZT if arzt else SO_GEHTS, 1)]
    L += ['', '**Ihre Konditionen**', '', '| | |', '|---|---|'] + [f'| {a} | {b} |' for a, b in KOND[n['kond']]]
    L += ['', '**Unsere Garantien**', ''] + [f'- **{a}** – {b}' for a, b in (GARANTIEN_ARZT if arzt else GARANTIEN)]
    if n['bonus_rabatt']:
        (r1, r2), (b1, b2) = n['bonus_rabatt']
        L += ['', '**Rabatt oder Bonus – Sie entscheiden**', '', f'- Rabatt: {r1} – {r2}', f'- Bonus (Empfehlung): {b1} – {b2}',
              '- Was es als Bonus gibt und wie viele Punkte dafür nötig sind, legen Sie selbst fest.', '',
              f'**Gründungsplätze.** {GRUENDUNG}', '', f'*{GRUNDLAGE["abschluss"]}*']
    else:
        L += ['', '**Keine Rabatte, keine Werbung** – Honorare bleiben unberührt; sachliches Profil nur für gewählte Stufen; '
              'Sie geben nur frei, was Sie freigeben wollen.', '',
              '**Gründungsphase:** höchstens [2] Praxen pro Fachrichtung und Stadt; Monatsgebühr für immer; Stufen-Filter in Arbeit – Start [Monat Jahr].',
              '', '*Im besten Fall füllen Sie abgesagte Termine mit Patientinnen, die Sie sich wünschen. Im schlechtesten Fall kündigen Sie nach einem Monat.*']
    L += ['', f'> Bild-Platzhalter: {n["bild2"]}', '', f'## Seite 3 – Fallbeispiel als Comic: {f["titel"]}', '',
          f'*{f["personen"]}*', '', f'**Ausgangslage:** {f["ausgang"]}', '', f'*Comic-Stil: {STIL}*', '']
    for i, (z, b, x, s) in enumerate(COMIC[n['nr']], 1):
        L += [f'**Panel {i} – {z}**', f'- Bild: {b}', f'- Text: {x}', f'- Sprechblase: {s}', '']
    L += ['## Seite 4 – Was das für Sie bedeutet', '', '**Das Ergebnis für Sie** (Beispielwerte)', '', '| | |', '|---|---|']
    L += [f'| {a} | {b} |' for a, b in f['ergebnis']] + ['', f['ergebnis_text'], '', '**Warum es wirkt**', '']
    L += [f'{i}. **{a}** – {b}' for i, (a, b) in enumerate(f['warum'], 1)]
    L += ['', '**Ihr Angebot – Sie entscheiden**', ''] + [f'- **{a}** – {b}' for a, b in f['angebot']]
    if f.get('hinweis'):
        L += ['', f'> Hinweis: {f["hinweis"]}']
    L += ['', '**Nächster Schritt:** 15 Minuten – und Sie sind dabei. Wir kommen vorbei, richten alles ein und legen mit Ihnen '
          'Ihr erstes Angebot an. [Name] · [Telefon] · [E-Mail] · [Website]', '']
    return '\n'.join(L)


if __name__ == '__main__':
    alle = ['# Lunora – Broschüren-Skripte je Nische', '', f'Skript-Entwurf v1 · Stand {STAND} · 9 Nischen · je 4 Seiten', '',
            'Aufbau: Seite 1–2 Vorteile, Seite 3 Fallbeispiel als Comic (6 Panels), Seite 4 Ergebnis, Psychologie, Angebot.',
            '[Eckige Klammern] = Platzhalter. Alle Zahlen im Fallbeispiel sind Beispielwerte.', '']
    for n in NISCHEN:
        fn = f'{n["nr"]}_{n["slug"]}'
        open(os.path.join(OUT_HTML, fn + '.html'), 'w').write(build_html(n))
        alle += ['---', '', md(n)]
        print(fn)
    open(os.path.join(ROOT, 'Lunora_Broschueren_Skripte.md'), 'w').write('\n'.join(alle))
