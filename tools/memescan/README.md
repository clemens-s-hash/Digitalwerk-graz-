# memescan

Memecoin-Screener auf Basis der oeffentlichen DexScreener-API.
Eine Datei, keine Abhaengigkeiten, Python 3.9+.

## Was es tut

1. **Discovery** – zieht Token-Kandidaten aus den DexScreener-Endpunkten
   (Boosts, Profile, optional eigene Suchbegriffe).
2. **Harte Filter** – wirft alles raus, was an messbaren Kriterien scheitert:
   zu wenig Liquiditaet, zu jung, zu alt, zu duenner Float, Verkaeufer-Uebergewicht,
   Wash-Trading-Verdacht, bereits vertikal gelaufen.
3. **Ranking** – bewertet die Ueberlebenden mit einem gewichteten Score aus
   Kaufdruck, Volumenbeschleunigung, Liquiditaetstiefe, Alter, Float und Momentum.
4. **Warnungen** – markiert pro Zeile, was gegen den Coin spricht.

## Was es nicht tut

Es sagt keine Kurse voraus. Der Score ist ein Ranking *relativ zueinander*,
keine Gewinnwahrscheinlichkeit. Holder-Verteilung, Dev-Wallet, Bundle-Quote
und LP-Lock stehen nicht in der DexScreener-API – die pruefst du vor jedem
Kauf selbst in Axiom, GMGN, Photon oder RugCheck.

## Nutzung

```bash
python3 memescan.py
```

Nuetzliche Flags:

```bash
python3 memescan.py --limit 10 --min-liq 25000 --max-age 360
```

```bash
python3 memescan.py --verbose
```

zeigt fuer jedes aussortierte Pair den Ablehnungsgrund – so stellst du die
Filter auf deinen Stil ein.

```bash
python3 memescan.py --watch 30
```

scannt alle 30 Sekunden neu.

```bash
python3 memescan.py --json > out.json
```

maschinenlesbar, z. B. fuer eigene Alerts.

```bash
python3 memescan.py --chain base --search dog --search cat
```

andere Chain, zusaetzliche Suchbegriffe in der Discovery.

## Filter einstellen

Alles in `config.json`. Die wichtigsten Stellschrauben:

| Schluessel | Bedeutung |
|---|---|
| `min_liquidity_usd` | Untergrenze. Darunter bewegt dein eigener Exit den Preis gegen dich. |
| `min_age_minutes` / `max_age_minutes` | Zeitfenster. Unter 15 min ist reines Sniper-/Bundle-Gebiet. |
| `max_mcap_liq_ratio` | Wie duenn der Float sein darf. Hoch = du bist Exit-Liquiditaet. |
| `max_vol_liq_ratio` | Obergrenze gegen Wash-Trading. |
| `min_buy_ratio_h1` | Mindest-Kaufanteil ueber eine Stunde. |
| `weights` | Gewichtung der Score-Bestandteile. |

## Warnungs-Codes

| Code | Bedeutung |
|---|---|
| `DUMPT-GERADE` | faellt aktuell stark in den letzten 5 Minuten |
| `duenn(Nx)` | Marktkapitalisierung ist das N-fache der Liquiditaet |
| `sell-druck` | Verkaeufer-Uebergewicht auf 5 Minuten |
| `vol-faellt` | Volumen bricht gegenueber der letzten Stunde ein |
| `wash?` | Volumen im Verhaeltnis zur Liquiditaet unplausibel hoch |
| `spaet` | bereits stark gelaufen |
| `vertikal` | senkrechte Bewegung in den letzten 5 Minuten |
| `keine-socials` | keine Website und keine Social-Links hinterlegt |
| `bezahlt-geboostet` | bezahlte DexScreener-Sichtbarkeit |

## Grenzen

- DexScreener-Daten haben wenige Sekunden Verzoegerung. Fuer 1–15-Sekunden-Entries
  ist das Tool eine **Vorauswahl**, kein Ausfuehrungssignal.
- Rugpull-Risiko (Mint Authority, Freeze Authority, LP-Lock) kann dieses Tool
  nicht sehen.
- Die Discovery deckt nicht den gesamten Markt ab, sondern die Listen, die
  DexScreener oeffentlich ausliefert.
