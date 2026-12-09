#!/usr/bin/env python3
"""Lunora – erzeugt je Nische ein Text-Skript (Copy-Deck) für die 4-seitige Broschüre:
S. 1–2 Broschüren-Texte, S. 3–4 Comic-Skript. Kein Design, keine Bilder – nur Texte und
Bild-Beschreibungen als Vorlage für die spätere Gestaltung (Higgsfield).
Ausgabe: html/*.html (→ PDF über src/render.js) und Lunora_Broschueren_Skripte.md"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import inhalt as I
from comic import FALL, STIL

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'html')
os.makedirs(OUT, exist_ok=True)
STAND = '9. Dezember 2026'


def fmt(s, n):
    w = n['w']
    return s.format(k=w['k'], k1=w['k1'], st=w['st'], neu=w['neu'], Neu=w['neu'][0].upper() + w['neu'][1:],
                    K=w['k'][0].upper() + w['k'][1:], frei=n['frei'], gebiet=n['gebiet'],
                    gebiet_name=n['gebiet_name'], bereich=n['bereich'],
                    max='[2]' if n['kond'] == 'arzt' else '3')


def t(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]*)\]', r'<span class="ph">[\1]</span>', s)
    s = re.sub(r'(\d) (€|%|Min\.|Nächte|Punkte|Flaschen|Stunden|Zimmer|Sekunden|Minuten)', '\\1\u00a0\\2', s)
    return s.replace('z. B.', 'z.\u00a0B.')


# ----------------------------------------------------------------------------- Inhalt je Nische
def teile(n):
    """Liefert die Broschüre als Liste von Seiten: (Seitentitel, [Elemente]).
    Element = (Label, Art, Inhalt); Art: txt | h1 | quote | list | cards | table | panel | note."""
    arzt = n['kond'] == 'arzt'
    F = FALL[n['nr']]
    w = n['w']
    kond = {'studio': I.KOND_STUDIO, 'hotel': I.KOND_HOTEL, 'arzt': I.KOND_ARZT, 'retreat': I.KOND_RETREAT}[n['kond']]

    s1 = [
        ('Kicker', 'txt', f'Lunora · Persönliche Einladung für {n["fuer"]}'),
        ('Persönliche Zeile', 'txt', I.PERSOENLICH.format(bsp=I.PERS_BSP[n['nr']])),
        ('Überschrift', 'h1', n['titel']),
        ('Unterzeile', 'txt', n['unter']),
        ('Unser Warum', 'quote', I.WARUM_ARZT if arzt else I.WARUM),
        ('Kennen Sie das?', 'list', n['schmerz']),
        ('Lunora macht zwei Dinge für Sie', 'cards', [n['motor1'], n['motor2']]),
        ('Warum Lunora funktioniert', 'cards', n['args']),
        ('Tagline', 'txt', 'Curated with Intention'),
        ('Bild (später)', 'note', n['bild1']),
    ]

    s2 = [
        ('Überschrift', 'h2', 'So einfach sind Sie dabei'),
        ('3 Schritte', 'cards', I.PLAN_ARZT if arzt else I.PLAN),
    ]
    if not arzt:
        s2.append(('Für Ihre ' + w['k'], 'txt', fmt(I.MITGLIED, n)))
    s2 += [
        ('Ihre Konditionen', 'table', [(fmt(a, n), fmt(b, n)) for a, b in kond]),
        ('Ihr Gründungspaket', 'table', (I.STACK_ARZT if arzt else I.STACK) + [I.STACK_SUMME_ARZT if arzt else I.STACK_SUMME]),
        ('Ihr Preis', 'txt', fmt(I.STACK_PREIS_ARZT if arzt else I.STACK_PREIS, n)),
        ('Das Risiko liegt bei uns', 'cards', [(a, fmt(b, n)) for a, b in (I.GARANTIEN_ARZT if arzt else I.GARANTIEN)]),
    ]
    if n['bonus_rabatt']:
        (r1, r2), (b1, b2) = n['bonus_rabatt']
        s2 += [('Rabatt oder Bonus – Sie entscheiden', 'cards', [('Rabatt: ' + r1, r2), ('Bonus (unsere Empfehlung): ' + b1, b2)]),
               ('Hinweis darunter', 'txt', I.BONUS_NOTIZ)]
    else:
        s2 += [('Keine Rabatte, keine Werbung', 'txt',
                'Lunora bewirbt ärztliche Leistungen nie mit Preisen, Nachlässen oder Punkten. Sichtbar ist ein sachliches Profil – '
                'nur für die Stufen, die Sie wählen.')]
    s2 += [('Ihr Angebot – Sie bestimmen', 'cards', F['angebot']),
           ('Ausgewählte Partner', 'txt', fmt(I.GRUENDUNG_ARZT if arzt else I.GRUENDUNG, n))]

    p = F['panels']
    s3 = [
        ('Comic-Titel', 'h2', F['titel']),
        ('Figuren', 'txt', F['personen']),
        ('Stil', 'note', STIL),
        ('Reihe 1', 'h3', F['reihe1']),
    ] + [(f'Panel {i}', 'panel', p[i - 1]) for i in (1, 2, 3)] + [
        ('Randnotiz: Darum wirkt es', 'txt', F['psych1']),
        ('Sie fragen sich vielleicht …', 'cards',
         I.EINWAENDE_ARZT if arzt else [(fmt(a, n), fmt(b, n)) for a, b in I.EINWAENDE] + n['einwaende']),
    ]

    C = I.CLOSE_ARZT if arzt else I.CLOSE
    s4 = [
        ('Reihe 2', 'h3', F['reihe2']),
    ] + [(f'Panel {i}', 'panel', p[i - 1]) for i in (4, 5, 6)] + [
        ('Randnotiz: Darum wirkt es', 'txt', F['psych2']),
        ('Das Ergebnis für Sie', 'table', F['ergebnis']),
        ('Unter der Tabelle', 'txt', 'Beispielwerte. Ihre Zahlen hängen von Ihren Preisen und Ihrem Bonus ab. ' + F['ergebnis_text']),
    ]
    if F.get('hinweis'):
        s4.append(('Rechtlicher Hinweis', 'note', F['hinweis']))
    s4 += [
        ('Abschluss: Frage', 'h2', C['frage']),
        ('Abschluss: Geschenk', 'txt', fmt(C['geschenk'], n)),
        ('Abschluss: bester/schlechtester Fall', 'quote', fmt(C['fall'], n)),
        ('Abschluss: Freiheit', 'txt', C['frei']),
        ('Kontakt', 'txt', '[Name] · [Telefon] · [E-Mail] · [Website]'),
        ('P.S.', 'txt', fmt(I.PS, n)),
    ]
    return [('Seite 1 – Vorteile', s1), ('Seite 2 – Ihr Angebot', s2),
            ('Seite 3 – Comic, Teil 1', s3), ('Seite 4 – Comic, Teil 2 und Abschluss', s4)]


# ----------------------------------------------------------------------------- HTML
CSS = """
@page { size: A4; margin: 11mm 14mm 14mm 14mm; }
:root { --ink:#24211d; --muted:#6f675d; --soft:#9a9187; --line:#e7dfd2; --trav:#f6f1e8; --sand:#b08a58; --sandd:#80633b; --onyx:#1f1c19; --ph:#f3e6cf; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: Inter, "DejaVu Sans", sans-serif; font-size: 8.5pt; line-height: 1.36; color: var(--ink); }
p { margin: 0; } b { font-weight: 600; }
.ph { background: var(--ph); border-radius: 3px; padding: 0 .6mm; }
.doc { border-bottom: 2px solid var(--onyx); padding-bottom: 2mm; margin-bottom: 2.5mm; }
.doc .k { font: 600 7.6pt Inter, sans-serif; letter-spacing: .2em; text-transform: uppercase; color: var(--sandd); }
.doc h1 { font: 700 16pt/1.15 "Bitstream Charter", Georgia, serif; margin: 1mm 0 1.5mm; }
.doc p { color: var(--muted); font-size: 8.6pt; }
.sec { break-before: page; }
.sec:first-of-type { break-before: auto; }
.band { background: var(--onyx); color: #fff; border-radius: 6px; padding: 1.3mm 3.5mm; font: 600 8pt Inter, sans-serif;
        letter-spacing: .14em; text-transform: uppercase; margin-bottom: 1.5mm; }
.row { display: grid; grid-template-columns: 29mm 1fr; gap: 3mm; padding: 1.15mm 0; border-bottom: 1px solid var(--line); break-inside: avoid; }
.lab { font: 600 6.8pt Inter, sans-serif; letter-spacing: .1em; text-transform: uppercase; color: var(--sandd); padding-top: .6mm; }
.h1 { font: 700 13.5pt/1.2 "Bitstream Charter", Georgia, serif; color: var(--onyx); }
.h2 { font: 700 11pt/1.25 "Bitstream Charter", Georgia, serif; color: var(--onyx); }
.h3 { font: 700 9.8pt/1.3 "Bitstream Charter", Georgia, serif; color: var(--sandd); }
.quote { font: italic 9.2pt/1.4 "Bitstream Charter", Georgia, serif; }
.note { color: var(--muted); font-size: 7.9pt; font-style: italic; }
ul, ol { margin: 0; padding-left: 4.5mm; } li { margin-bottom: .4mm; }
ol.c li b { color: var(--onyx); }
table { width: 100%; border-collapse: collapse; font-size: 8.2pt; }
td { padding: .55mm 1.5mm .55mm 0; border-bottom: 1px dotted var(--line); vertical-align: top; }
td:first-child { width: 52%; font-weight: 600; }
td:last-child { text-align: right; }
.pan { background: var(--trav); border-radius: 6px; padding: 1.4mm 2.5mm; }
.pan .z { font: 600 7pt Inter, sans-serif; letter-spacing: .12em; text-transform: uppercase; color: var(--sandd); margin-bottom: .6mm; }
.pan dl { display: grid; grid-template-columns: 27mm 1fr; gap: .5mm 2.5mm; margin: 0; }
.pan dt { font-size: 7.3pt; color: var(--muted); } .pan dd { margin: 0; }
.pan dd.b { font: italic 9pt "Bitstream Charter", Georgia, serif; }
"""


def render_el(art, c):
    if art in ('txt', 'h1', 'h2', 'h3', 'quote', 'note'):
        return f'<p class="{art}">{t(c)}</p>'
    if art == 'list':
        return '<ul>' + ''.join(f'<li>{t(x)}</li>' for x in c) + '</ul>'
    if art == 'cards':
        return '<ol class="c">' + ''.join(f'<li><b>{t(a)}</b> – {t(b)}</li>' for a, b in c) + '</ol>'
    if art == 'table':
        return '<table>' + ''.join(f'<tr><td>{t(a)}</td><td>{t(b)}</td></tr>' for a, b in c) + '</table>'
    if art == 'panel':
        z, b, x, s = c
        return (f'<div class="pan"><div class="z">{t(z)}</div><dl><dt>Bild</dt><dd>{t(b)}</dd>'
                f'<dt>Text</dt><dd>{t(x)}</dd><dt>Sprechblase (Gedanke)</dt><dd class="b">{t(s)}</dd></dl></div>')
    raise ValueError(art)


def build_html(n):
    body = (f'<div class="doc"><div class="k">Lunora · Broschüren-Skript · Entwurf v3 · Stand {STAND}</div>'
            f'<h1>{t(n["name"])}</h1><p>Text für 4 Broschüren-Seiten: Seite 1–2 Vorteile und Angebot, Seite 3–4 Comic. '
            f'Nur Texte – Design und Bilder folgen später mit Higgsfield. „Bild“ beschreibt, was gezeichnet werden soll. '
            f'<span class="ph">[Eckige Klammern]</span> = Platzhalter.</p></div>')
    for titel, els in teile(n):
        body += f'<section class="sec"><div class="band">{t(titel)}</div>'
        body += ''.join(f'<div class="row"><div class="lab">{t(lab)}</div><div>{render_el(art, c)}</div></div>'
                        for lab, art, c in els)
        body += '</section>'
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Lunora – Broschüren-Skript {t(n["name"])}</title>'
            f'<style>{CSS}</style></head><body>{body}</body></html>')


# ----------------------------------------------------------------------------- Markdown
def md_el(lab, art, c):
    if art in ('txt', 'quote', 'note'):
        return [f'**{lab}:** {c}', '']
    if art in ('h1', 'h2', 'h3'):
        return [f'**{lab}:** **{c}**', '']
    if art == 'list':
        return [f'**{lab}:**'] + [f'- {x}' for x in c] + ['']
    if art == 'cards':
        return [f'**{lab}:**'] + [f'{i}. **{a}** – {b}' for i, (a, b) in enumerate(c, 1)] + ['']
    if art == 'table':
        return [f'**{lab}:**', '', '| | |', '|---|---|'] + [f'| {a} | {b} |' for a, b in c] + ['']
    if art == 'panel':
        z, b, x, s = c
        return [f'**{lab} – {z}**', f'- Bild: {b}', f'- Text: {x}', f'- Sprechblase (Gedanke): {s}', '']


def md(n):
    L = [f'# Lunora – Broschüren-Skript {n["name"]}', '']
    for titel, els in teile(n):
        L += [f'## {titel}', '']
        for lab, art, c in els:
            L += md_el(lab, art, c)
    return L


# ----------------------------------------------------------------------------- Leitfaden
PRINZIPIEN = [
    ('Persönliche Einladung, Vorab-Einstimmung', 'Cialdini (Pre-Suasion, Sympathie)', 'S. 1: Kicker „Persönliche Einladung“ und ehrlicher, konkreter Grund, warum genau dieser Betrieb'),
    ('Zugehörigkeit (Unity)', 'Cialdini', '„Club der besten Adressen“, „Gründungspartner“, Plakette „Handverlesen“'),
    ('Mit dem Warum beginnen', 'Sinek (Golden Circle)', 'S. 1: „Wir glauben: Die besten Adressen sollten nicht mit Rabatten kämpfen müssen …“'),
    ('Kunde als Held, Problem als Gegner, klarer Plan', 'Miller (StoryBrand)', 'S. 1: „Kennen Sie das?“ · S. 2: „So einfach sind Sie dabei“ in 3 Schritten'),
    ('Beim bekannten Problem abholen', 'Schwartz (Bewusstseinsstufen)', 'Die Betriebe kennen ihr Problem (leere Termine, Rabattkunden) – darum Problem vor Lösung'),
    ('Wert-Gleichung', 'Hormozi ($100M Offers)', 'Überschrift = Traumergebnis · Studien und Garantien = Wahrscheinlichkeit · „15 Minuten, 30 Sekunden“ = wenig Aufwand und Zeit'),
    ('Wert-Stapel und Preisanker', 'Hormozi; Kahneman & Tversky (Anker)', 'S. 2: Gründungspaket mit Gesamtwert → „Ihr Preis: 0 €“ · Hotels: Portal-Vergleich 12–20 %'),
    ('Risikoumkehr durch Garantien', 'Hormozi', 'S. 2: „Das Risiko liegt bei uns“ · S. 4: „Im schlechtesten Fall … nichts bezahlt“'),
    ('Null-Preis-Effekt', 'Shampanier, Mazar & Ariely (2007)', '„0 € Fixkosten“ · Bonus „gratis“ statt Rabatt'),
    ('Verlustaversion', 'Kahneman & Tversky', '„Das Geld ist weg“ · Leerstands-Rechnung · P.S.: „danach nicht mehr“'),
    ('Auswahl und Exklusivität', 'Cialdini (Knappheit); Greene (Gesetz 16)', '„Nur ausgewählte Partner, die in unser Portfolio passen“ · P.S.: „Sie sind unsere erste Wahl“ · Gründungskonditionen nur für die ersten Partner'),
    ('Autorität durch Belege', 'Cialdini; Nunes & Drèze (2006); Kivetz u. a. (2006)', '„34 % statt 19 %“ (Vorsprung-Effekt) · „je näher die Belohnung, desto öfter kommen sie“ (Zielgradient)'),
    ('Einfachheit und richtiger Moment', 'Fogg (B = MAP)', '15 Minuten Einrichtung, 30 Sekunden Scan · im Comic: Anstoß genau beim „Pass voll“'),
    ('Etwas zum Herzeigen', 'Berger (STEPPS: Social Currency)', 'Plakette „Handverlesen von Lunora“ · „nur für Onyx sichtbar“'),
    ('Umdeuten', 'Sutherland (Alchemy)', 'Bonus statt Rabatt · Nebensaison als Privileg · Stufe als Signal, das man nicht fälschen kann'),
    ('Einwände vorwegnehmen', 'Voss (Accusation Audit)', 'S. 3: „Sie fragen sich vielleicht …“ – wir sprechen die Bedenken aus, bevor sie kommen'),
    ('Frage, bei der „Nein“ Zustimmung heißt', 'Voss (No-oriented Questions)', 'S. 4: „Spricht etwas dagegen, dass wir Ihnen in 15 Minuten zeigen …?“'),
    ('Erst geben, dann fragen', 'Cialdini (Reziprozität)', 'S. 4: Leerstands-Rechnung als Geschenk – auch ohne Zusage'),
    ('„Sie entscheiden“', 'But-you-are-free-Technik (Meta-Analyse 2020: mittlerer Effekt)', 'S. 4: „Ob Sie dabei sind, entscheiden natürlich Sie.“'),
    ('Selbst gestalten bindet', 'Norton, Mochon & Ariely (IKEA-Effekt); Cialdini (Commitment)', 'S. 2: „Ihr Angebot – Sie bestimmen“: Bonus, Punkte und Stufe legt der Betrieb selbst fest'),
    ('Mitfühlen statt Mitlesen', 'Green & Brock 2000 (Narrative Transportation)', 'S. 3–4: Denkblasen zeigen, was die Kundin fühlt. Wer in eine Geschichte eintaucht, prüft weniger kritisch und lässt sich eher überzeugen'),
    ('Souverän auftreten', 'Greene (Gesetz 34)', 'Selbstbewusster Ton, Auswahl statt Bitte: „Wir arbeiten nur mit ausgewählten Partnern“'),
]


def leitfaden():
    rows = ''.join(f'<tr><td>{t(a)}</td><td>{t(b)}</td><td>{t(c)}</td></tr>' for a, b, c in PRINZIPIEN)
    css = CSS + 'td:first-child{width:28%} td:nth-child(2){width:26%;font-weight:400;color:#6f675d} td:last-child{text-align:left} table{font-size:7.9pt} td{padding:.45mm 1.5mm .45mm 0}'
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Lunora – Leitfaden Überzeugungspsychologie</title>'
            f'<style>{css}</style></head><body><div class="doc"><div class="k">Lunora · Broschüren-Skripte · Entwurf v3 · Stand {STAND}</div>'
            f'<h1>Warum die Texte so geschrieben sind</h1><p>Interner Leitfaden – nicht drucken. Welche Prinzipien aus Marketing und '
            f'Psychologie in den Broschüren stecken und wo. Studien (Cialdini, Kahneman, Ariely, Nunes & Drèze, Kivetz) sind gut belegt; '
            f'Sinek und Greene sind Denkmodelle, keine Forschung.</p></div>'
            f'<table><tr><td><b>Prinzip</b></td><td><b>Quelle</b></td><td><b>Wo in der Broschüre</b></td></tr>{rows}</table>'
            f'<div class="row" style="margin-top:2mm"><div class="lab">Grenzen</div><div><ul>'
            f'<li>Partnernamen, Wert-Angaben und die Gründungskonditionen nur so verwenden, wie sie stimmen – sonst irreführend nach UWG und schlecht für das Vertrauen.</li>'
            f'<li>Die persönliche Zeile muss ehrlich und konkret sein. Ein erfundenes Kompliment wirkt gegenteilig.</li>'
            f'<li>Ärzte und Retreats: keine Provision, keine Punkte und keine Rabatte auf ärztliche Leistungen; vor dem Start rechtlich prüfen.</li>'
            f'<li>Ein „Nein“ lässt sich nie ausschließen. Ziel ist, dass Ja das Vernünftigste ist: hoher Wert, kein Risiko, wenig Aufwand.</li>'
            f'</ul></div></div></body></html>')


if __name__ == '__main__':
    alle = ['# Lunora – Broschüren-Skripte je Nische', '', f'Entwurf v3 · Stand {STAND} · 9 Nischen · je 4 Broschüren-Seiten',
            '', 'Nur Texte – Design und Bilder folgen später mit Higgsfield. „Bild“ beschreibt, was gezeichnet werden soll. '
            '[Eckige Klammern] = Platzhalter.', '']
    open(os.path.join(OUT, '00_Leitfaden_Psychologie.html'), 'w').write(leitfaden())
    alle += ['## Leitfaden: Warum die Texte so geschrieben sind', '', '| Prinzip | Quelle | Wo |', '|---|---|---|']
    alle += [f'| {a} | {b} | {c} |' for a, b, c in PRINZIPIEN] + ['']
    for n in I.NISCHEN:
        fn = f'{n["nr"]}_{n["slug"]}'
        open(os.path.join(OUT, fn + '.html'), 'w').write(build_html(n))
        alle += ['---', ''] + md(n)
        print(fn)
    open(os.path.join(ROOT, 'Lunora_Broschueren_Skripte.md'), 'w').write('\n'.join(alle))
