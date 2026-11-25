#!/usr/bin/env python3
"""
memescan - Memecoin-Screener auf Basis der oeffentlichen DexScreener-API.

Was das Tool NICHT ist: ein Orakel. Es kann nicht wissen, welcher Coin steigt.
Was es ist: ein harter Filter, der den grossen Teil des Schrotts aussortiert,
und ein Ranking der Ueberlebenden nach messbaren Flow-Merkmalen.

Keine externen Abhaengigkeiten - nur Python-Standardbibliothek.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Any

API = "https://api.dexscreener.com"
UA = "memescan/1.0 (+screener)"
HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------
# Konfiguration
# --------------------------------------------------------------------------

DEFAULT_CONFIG: dict[str, Any] = {
    "chain": "solana",

    # --- Harte Kill-Kriterien. Faellt ein Pair durch, fliegt es raus. ---
    "filters": {
        "min_liquidity_usd": 15000,     # darunter bewegt dein eigener Exit den Preis
        "max_liquidity_usd": 0,         # 0 = aus
        "min_age_minutes": 15,          # frischer = reiner Sniper-/Bundle-Bereich
        "max_age_minutes": 2880,        # 48h
        "min_volume_h1_usd": 20000,
        "min_txns_h1": 50,
        "max_mcap_liq_ratio": 60,       # duenner Float = du bist Exit-Liquiditaet
        "max_vol_liq_ratio": 60,        # absurd hoch = Wash-Trading-Verdacht
        "min_buy_ratio_h1": 0.42,       # Verkaeufer-Uebergewicht ueber 1h
        "max_price_change_h24": 2000,   # in % - schon vertikal gelaufen
        "require_socials": False,
        "quote_whitelist": ["SOL", "WSOL", "USDC", "USDT", "ETH", "WETH", "BNB"],
    },

    # --- Gewichte des Scores. Summe egal, wird normalisiert. ---
    "weights": {
        "flow": 25,        # Kauf-/Verkaufsdruck
        "accel": 20,       # beschleunigt das Volumen gerade?
        "liquidity": 15,   # Tiefe
        "age": 15,         # Zeitfenster
        "float": 15,       # Liquiditaet im Verhaeltnis zur Marktkapitalisierung
        "momentum": 10,    # Preisbewegung, bestraft bereits Senkrechtes
    },

    # Zeitfenster, in dem das Alter voll punktet (Minuten)
    "age_peak_min_minutes": 45,
    "age_peak_max_minutes": 720,

    # Liquiditaet, ab der voll gepunktet wird
    "liquidity_target_usd": 250000,

    "discovery": {
        "use_boosts_top": True,
        "use_boosts_latest": True,
        "use_profiles_latest": True,
        "search_terms": [],          # z. B. ["pump", "cat", "dog"]
        "max_tokens": 120,
    },

    "output": {
        "limit": 20,
        "min_score": 0,
    },
}


def deep_merge(base: dict, over: dict) -> dict:
    out = dict(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config(path: str | None) -> dict:
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    candidate = path or os.path.join(HERE, "config.json")
    if os.path.exists(candidate):
        try:
            with open(candidate, "r", encoding="utf-8") as fh:
                cfg = deep_merge(cfg, json.load(fh))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[warn] config {candidate} nicht lesbar: {exc}", file=sys.stderr)
    return cfg


# --------------------------------------------------------------------------
# HTTP
# --------------------------------------------------------------------------

class Http:
    """Minimaler Client mit Drosselung und Retry."""

    def __init__(self, min_interval: float = 0.22, retries: int = 3) -> None:
        self.min_interval = min_interval
        self.retries = retries
        self._last = 0.0

    def get_json(self, url: str) -> Any:
        delay = self.min_interval
        for attempt in range(self.retries):
            gap = time.monotonic() - self._last
            if gap < self.min_interval:
                time.sleep(self.min_interval - gap)
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=25) as resp:
                    self._last = time.monotonic()
                    return json.loads(resp.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                self._last = time.monotonic()
                if exc.code == 429 and attempt < self.retries - 1:
                    time.sleep(delay)
                    delay *= 2
                    continue
                print(f"[warn] HTTP {exc.code} bei {url}", file=sys.stderr)
                return None
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                self._last = time.monotonic()
                if attempt < self.retries - 1:
                    time.sleep(delay)
                    delay *= 2
                    continue
                print(f"[warn] {type(exc).__name__} bei {url}", file=sys.stderr)
                return None
        return None


# --------------------------------------------------------------------------
# Hilfsfunktionen auf Pair-Daten
# --------------------------------------------------------------------------

def num(value: Any, default: float = 0.0) -> float:
    try:
        if value is None:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def age_minutes(pair: dict) -> float:
    created = num(pair.get("pairCreatedAt"))
    if created <= 0:
        return -1.0
    return (time.time() * 1000 - created) / 60000.0


def txn_window(pair: dict, window: str) -> tuple[int, int]:
    data = (pair.get("txns") or {}).get(window) or {}
    return int(num(data.get("buys"))), int(num(data.get("sells")))


def buy_ratio(pair: dict, window: str, min_total: int = 1) -> float | None:
    buys, sells = txn_window(pair, window)
    total = buys + sells
    if total < min_total:
        return None
    return buys / total


def liquidity_usd(pair: dict) -> float:
    return num((pair.get("liquidity") or {}).get("usd"))


def market_cap(pair: dict) -> float:
    return num(pair.get("marketCap")) or num(pair.get("fdv"))


def socials_count(pair: dict) -> int:
    info = pair.get("info") or {}
    return len(info.get("socials") or []) + len(info.get("websites") or [])


# --------------------------------------------------------------------------
# Harte Filter
# --------------------------------------------------------------------------

def hard_filter(pair: dict, f: dict) -> str | None:
    """Gibt den Ablehnungsgrund zurueck, oder None wenn das Pair durchkommt."""
    liq = liquidity_usd(pair)
    if liq < f["min_liquidity_usd"]:
        return f"Liquiditaet {liq:,.0f} < {f['min_liquidity_usd']:,}"
    if f["max_liquidity_usd"] and liq > f["max_liquidity_usd"]:
        return f"Liquiditaet {liq:,.0f} > {f['max_liquidity_usd']:,}"

    age = age_minutes(pair)
    if age < 0:
        return "kein Erstellungszeitpunkt"
    if age < f["min_age_minutes"]:
        return f"zu frisch ({age:.0f} min)"
    if age > f["max_age_minutes"]:
        return f"zu alt ({age/60:.1f} h)"

    vol_h1 = num((pair.get("volume") or {}).get("h1"))
    if vol_h1 < f["min_volume_h1_usd"]:
        return f"Volumen 1h {vol_h1:,.0f} < {f['min_volume_h1_usd']:,}"

    buys_h1, sells_h1 = txn_window(pair, "h1")
    if buys_h1 + sells_h1 < f["min_txns_h1"]:
        return f"nur {buys_h1 + sells_h1} Trades in 1h"

    mcap = market_cap(pair)
    if liq > 0 and mcap > 0 and mcap / liq > f["max_mcap_liq_ratio"]:
        return f"MCap/Liq {mcap/liq:.0f}x zu duenn"

    if liq > 0 and vol_h1 / liq > f["max_vol_liq_ratio"]:
        return f"Vol/Liq {vol_h1/liq:.0f}x - Wash-Verdacht"

    br = buy_ratio(pair, "h1", min_total=f["min_txns_h1"])
    if br is not None and br < f["min_buy_ratio_h1"]:
        return f"Verkaeufer-Uebergewicht ({br*100:.0f}% Buys)"

    pc24 = num((pair.get("priceChange") or {}).get("h24"))
    if pc24 > f["max_price_change_h24"]:
        return f"24h bereits +{pc24:.0f}%"

    if f["require_socials"] and socials_count(pair) == 0:
        return "keine Socials"

    whitelist = [s.upper() for s in f.get("quote_whitelist") or []]
    quote = ((pair.get("quoteToken") or {}).get("symbol") or "").upper()
    if whitelist and quote not in whitelist:
        return f"Quote {quote} nicht gelistet"

    return None


# --------------------------------------------------------------------------
# Scoring
# --------------------------------------------------------------------------

def score_flow(pair: dict) -> float:
    """Kaufdruck. 50% Buys = 0 Punkte, 75%+ = 100 Punkte."""
    for window, need in (("m5", 8), ("h1", 20)):
        ratio = buy_ratio(pair, window, min_total=need)
        if ratio is not None:
            return clamp((ratio - 0.5) / 0.25) * 100
    return 0.0


def score_accel(pair: dict) -> float:
    """Laeuft das Volumen gerade heiss? m5 hochgerechnet gegen die letzte Stunde."""
    vol = pair.get("volume") or {}
    m5, h1 = num(vol.get("m5")), num(vol.get("h1"))
    if h1 <= 0:
        return 0.0
    rate = (m5 * 12) / h1          # 1.0 = konstant, >1 = beschleunigt
    return clamp(rate / 2.0) * 100


def score_liquidity(pair: dict, target: float) -> float:
    liq = liquidity_usd(pair)
    if liq <= 0 or target <= 1:
        return 0.0
    return clamp(math.log10(liq + 1) / math.log10(target + 1)) * 100


def score_age(pair: dict, cfg: dict) -> float:
    age = age_minutes(pair)
    if age < 0:
        return 0.0
    lo = cfg["age_peak_min_minutes"]
    hi = cfg["age_peak_max_minutes"]
    if age < lo:
        return clamp(age / lo) * 100
    if age <= hi:
        return 100.0
    span = max(cfg["filters"]["max_age_minutes"] - hi, 1)
    return clamp(1 - (age - hi) / span) * 100


def score_float(pair: dict) -> float:
    """Liquiditaet im Verhaeltnis zur Marktkapitalisierung. 15%+ = gesund."""
    liq, mcap = liquidity_usd(pair), market_cap(pair)
    if liq <= 0 or mcap <= 0:
        return 0.0
    return clamp((liq / mcap) / 0.15) * 100


def score_momentum(pair: dict) -> float:
    """Belohnt Aufwaerts, bestraft Senkrechtes und den laufenden Dump.

    Die 5-Minuten-Bewegung dominiert bewusst die Stundenbewegung: ein Coin mit
    +400% in 1h, der gerade -60% in 5min macht, ist kein Einstieg, sondern ein
    Ausstieg, den andere schon genommen haben.
    """
    pc = pair.get("priceChange") or {}
    h1, m5 = num(pc.get("h1")), num(pc.get("m5"))

    # Laufender Abverkauf schlaegt alles andere.
    if m5 <= -30:
        return 0.0
    if m5 <= -10:
        return clamp((m5 + 30) / 20) * 15

    if h1 < 0:
        value = clamp((h1 + 30) / 30) * 30
    else:
        value = clamp(h1 / 50.0) * 100

    if m5 > 25:          # bereits vertikal - spaeter Entry
        value *= 0.5
    elif m5 < 0:         # leicht rot, aber kein Dump
        value *= 0.7
    return value


def compute_score(pair: dict, cfg: dict) -> tuple[float, dict[str, float]]:
    parts = {
        "flow": score_flow(pair),
        "accel": score_accel(pair),
        "liquidity": score_liquidity(pair, cfg["liquidity_target_usd"]),
        "age": score_age(pair, cfg),
        "float": score_float(pair),
        "momentum": score_momentum(pair),
    }
    weights = cfg["weights"]
    total_w = sum(weights.get(k, 0) for k in parts) or 1
    score = sum(parts[k] * weights.get(k, 0) for k in parts) / total_w
    return score, parts


# --------------------------------------------------------------------------
# Warnhinweise
# --------------------------------------------------------------------------

def red_flags(pair: dict) -> list[str]:
    flags: list[str] = []
    liq, mcap = liquidity_usd(pair), market_cap(pair)
    vol = pair.get("volume") or {}
    pc = pair.get("priceChange") or {}

    if liq > 0 and mcap > 0 and mcap / liq > 30:
        flags.append(f"duenn({mcap/liq:.0f}x)")
    if socials_count(pair) == 0:
        flags.append("keine-socials")

    m5_ratio = buy_ratio(pair, "m5", min_total=8)
    if m5_ratio is not None and m5_ratio < 0.4:
        flags.append("sell-druck")

    h1, m5 = num(vol.get("h1")), num(vol.get("m5"))
    if h1 > 0 and (m5 * 12) / h1 < 0.3:
        flags.append("vol-faellt")
    if liq > 0 and h1 / liq > 25:
        flags.append("wash?")
    if num(pc.get("h24")) > 500 or num(pc.get("h1")) > 300:
        flags.append("spaet")
    if num(pc.get("m5")) > 30:
        flags.append("vertikal")
    if num(pc.get("m5")) < -15:
        flags.append("DUMPT-GERADE")
    if (pair.get("boosts") or {}).get("active"):
        flags.append("bezahlt-geboostet")
    return flags


# --------------------------------------------------------------------------
# Discovery
# --------------------------------------------------------------------------

def discover_tokens(http: Http, cfg: dict) -> list[str]:
    chain = cfg["chain"]
    disc = cfg["discovery"]
    seen: list[str] = []
    found: set[str] = set()

    def absorb(rows: Any) -> None:
        if not isinstance(rows, list):
            return
        for row in rows:
            if not isinstance(row, dict):
                continue
            if (row.get("chainId") or "").lower() != chain.lower():
                continue
            addr = row.get("tokenAddress")
            if addr and addr not in found:
                found.add(addr)
                seen.append(addr)

    endpoints = []
    if disc["use_boosts_top"]:
        endpoints.append(f"{API}/token-boosts/top/v1")
    if disc["use_boosts_latest"]:
        endpoints.append(f"{API}/token-boosts/latest/v1")
    if disc["use_profiles_latest"]:
        endpoints.append(f"{API}/token-profiles/latest/v1")

    for url in endpoints:
        absorb(http.get_json(url))

    for term in disc.get("search_terms") or []:
        url = f"{API}/latest/dex/search?q={urllib.parse.quote(term)}"
        data = http.get_json(url)
        pairs = (data or {}).get("pairs") or []
        for pair in pairs:
            if (pair.get("chainId") or "").lower() != chain.lower():
                continue
            addr = ((pair.get("baseToken") or {}).get("address"))
            if addr and addr not in found:
                found.add(addr)
                seen.append(addr)

    return seen[: disc["max_tokens"]]


def best_pair_for_token(http: Http, chain: str, address: str) -> dict | None:
    data = http.get_json(f"{API}/token-pairs/v1/{chain}/{address}")
    if not isinstance(data, list) or not data:
        return None
    return max(data, key=liquidity_usd)


# --------------------------------------------------------------------------
# Ausgabe
# --------------------------------------------------------------------------

@dataclass
class Row:
    pair: dict
    score: float
    parts: dict[str, float] = field(default_factory=dict)
    flags: list[str] = field(default_factory=list)


def human(value: float) -> str:
    if value >= 1_000_000_000:
        return f"{value/1_000_000_000:.1f}B"
    if value >= 1_000_000:
        return f"{value/1_000_000:.1f}M"
    if value >= 1_000:
        return f"{value/1_000:.0f}K"
    return f"{value:.0f}"


def human_age(minutes: float) -> str:
    if minutes < 0:
        return "?"
    if minutes < 60:
        return f"{minutes:.0f}m"
    if minutes < 1440:
        return f"{minutes/60:.1f}h"
    return f"{minutes/1440:.1f}d"


def render(rows: list[Row], rejected: int, scanned: int) -> str:
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    out: list[str] = []
    out.append("")
    out.append(f"  memescan  |  {stamp}  |  {scanned} geprueft, {rejected} aussortiert, {len(rows)} uebrig")
    out.append("  " + "-" * 116)
    head = (f"  {'#':<3}{'SYMBOL':<13}{'SCORE':>6}  {'LIQ':>7}{'MCAP':>8}{'VOL1H':>8}"
            f"{'B/S5m':>9}{'5m%':>8}{'1h%':>8}{'ALTER':>7}  WARNUNGEN")
    out.append(head)
    out.append("  " + "-" * 116)

    if not rows:
        out.append("  nichts durchgekommen - Filter lockern oder spaeter erneut scannen")
        out.append("")
        return "\n".join(out)

    for i, row in enumerate(rows, 1):
        pair = row.pair
        sym = ((pair.get("baseToken") or {}).get("symbol") or "?")[:12]
        buys, sells = txn_window(pair, "m5")
        pc = pair.get("priceChange") or {}
        out.append(
            f"  {i:<3}{sym:<13}{row.score:>6.1f}  "
            f"{human(liquidity_usd(pair)):>7}{human(market_cap(pair)):>8}"
            f"{human(num((pair.get('volume') or {}).get('h1'))):>8}"
            f"{f'{buys}/{sells}':>9}"
            f"{num(pc.get('m5')):>7.1f}%{num(pc.get('h1')):>7.1f}%"
            f"{human_age(age_minutes(pair)):>7}  {','.join(row.flags)}"
        )

    out.append("  " + "-" * 116)
    out.append("")
    for i, row in enumerate(rows, 1):
        sym = ((row.pair.get("baseToken") or {}).get("symbol") or "?")
        breakdown = " ".join(f"{k}:{v:.0f}" for k, v in row.parts.items())
        out.append(f"  {i:<3}{sym:<13}{row.pair.get('url','')}")
        out.append(f"      {breakdown}")
    out.append("")
    out.append("  Score ist ein Ranking relativ zueinander, keine Gewinnwahrscheinlichkeit.")
    out.append("  Pruefe Holder-Verteilung und Dev-Wallet immer selbst, bevor du kaufst.")
    out.append("")
    return "\n".join(out)


# --------------------------------------------------------------------------
# Scan
# --------------------------------------------------------------------------

def scan(cfg: dict, verbose: bool = False) -> tuple[list[Row], int, int]:
    http = Http()
    chain = cfg["chain"]
    addresses = discover_tokens(http, cfg)
    if verbose:
        print(f"[info] {len(addresses)} Token gefunden, lade Pair-Daten ...", file=sys.stderr)

    rows: list[Row] = []
    rejected = 0
    scanned = 0

    for addr in addresses:
        pair = best_pair_for_token(http, chain, addr)
        if not pair:
            continue
        scanned += 1
        reason = hard_filter(pair, cfg["filters"])
        if reason:
            rejected += 1
            if verbose:
                sym = (pair.get("baseToken") or {}).get("symbol") or addr[:8]
                print(f"[skip] {sym:<12} {reason}", file=sys.stderr)
            continue
        score, parts = compute_score(pair, cfg)
        if score < cfg["output"]["min_score"]:
            rejected += 1
            continue
        rows.append(Row(pair=pair, score=score, parts=parts, flags=red_flags(pair)))

    rows.sort(key=lambda r: r.score, reverse=True)
    return rows[: cfg["output"]["limit"]], rejected, scanned


def to_json(rows: list[Row]) -> str:
    payload = []
    for row in rows:
        pair = row.pair
        payload.append({
            "symbol": (pair.get("baseToken") or {}).get("symbol"),
            "name": (pair.get("baseToken") or {}).get("name"),
            "address": (pair.get("baseToken") or {}).get("address"),
            "pairAddress": pair.get("pairAddress"),
            "dex": pair.get("dexId"),
            "url": pair.get("url"),
            "score": round(row.score, 2),
            "parts": {k: round(v, 1) for k, v in row.parts.items()},
            "flags": row.flags,
            "priceUsd": pair.get("priceUsd"),
            "liquidityUsd": liquidity_usd(pair),
            "marketCap": market_cap(pair),
            "volumeH1": num((pair.get("volume") or {}).get("h1")),
            "ageMinutes": round(age_minutes(pair), 1),
            "txnsM5": dict(zip(("buys", "sells"), txn_window(pair, "m5"))),
            "priceChange": pair.get("priceChange"),
        })
    return json.dumps(payload, indent=2, ensure_ascii=False)


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="memescan",
        description="Memecoin-Screener (DexScreener). Filtert hart, rankt den Rest.",
    )
    p.add_argument("--config", help="Pfad zu config.json")
    p.add_argument("--chain", help="z. B. solana, base, ethereum")
    p.add_argument("--min-liq", type=float, help="minimale Liquiditaet in USD")
    p.add_argument("--max-age", type=float, help="maximales Alter in Minuten")
    p.add_argument("--min-age", type=float, help="minimales Alter in Minuten")
    p.add_argument("--min-vol", type=float, help="minimales 1h-Volumen in USD")
    p.add_argument("--min-score", type=float, help="Mindest-Score fuer die Ausgabe")
    p.add_argument("--limit", type=int, help="Anzahl Zeilen")
    p.add_argument("--search", action="append", default=None,
                   help="zusaetzlicher Suchbegriff fuer die Discovery (mehrfach moeglich)")
    p.add_argument("--json", action="store_true", help="JSON statt Tabelle")
    p.add_argument("--watch", type=int, metavar="SEC",
                   help="alle SEC Sekunden erneut scannen")
    p.add_argument("--verbose", "-v", action="store_true",
                   help="zeigt, warum Pairs aussortiert wurden")
    return p


def apply_cli(cfg: dict, args: argparse.Namespace) -> dict:
    if args.chain:
        cfg["chain"] = args.chain
    if args.min_liq is not None:
        cfg["filters"]["min_liquidity_usd"] = args.min_liq
    if args.max_age is not None:
        cfg["filters"]["max_age_minutes"] = args.max_age
    if args.min_age is not None:
        cfg["filters"]["min_age_minutes"] = args.min_age
    if args.min_vol is not None:
        cfg["filters"]["min_volume_h1_usd"] = args.min_vol
    if args.min_score is not None:
        cfg["output"]["min_score"] = args.min_score
    if args.limit is not None:
        cfg["output"]["limit"] = args.limit
    if args.search:
        cfg["discovery"]["search_terms"] = list(cfg["discovery"]["search_terms"]) + args.search
    return cfg


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    cfg = apply_cli(load_config(args.config), args)

    while True:
        rows, rejected, scanned = scan(cfg, verbose=args.verbose)
        if args.json:
            print(to_json(rows))
        else:
            print(render(rows, rejected, scanned))
        if not args.watch:
            return 0
        try:
            time.sleep(max(args.watch, 5))
        except KeyboardInterrupt:
            return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
