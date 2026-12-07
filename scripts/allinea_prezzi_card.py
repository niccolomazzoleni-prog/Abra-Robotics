#!/usr/bin/env python3
"""Allinea i prezzi scritti a mano nelle card delle pagine alla scheda prodotto collegata.

Una card che mostra «12.345,67 €» e poi un link a prodotti/<slug>.html prende il prezzo
dal JSON-LD della scheda (che è generata dal listino pubblico). Così le pagine hub restano
allineate al listino senza ricopiare i numeri.

Uso: python3 scripts/allinea_prezzi_card.py [--controlla] [pagina.html ...]
     (senza pagine: tutte le .html della radice; --controlla stampa le differenze ed esce con 1)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARD = re.compile(
    r'(?P<prezzo>(?:da )?\d{1,3}(?:\.\d{3})*(?:,\d\d)?) €(?P<mezzo></span>\s*<a [^>]*href="(?:\.\./)?prodotti/(?P<slug>[a-z0-9-]+)\.html")'
)
_cache: dict[str, float | None] = {}


def prezzo_scheda(slug: str) -> float | None:
    if slug in _cache:
        return _cache[slug]
    f = ROOT / "prodotti" / f"{slug}.html"
    val = None
    if f.exists():
        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', f.read_text(encoding="utf-8"), re.S):
            try:
                data = json.loads(blob)
            except json.JSONDecodeError:
                continue
            for d in data if isinstance(data, list) else [data]:
                if isinstance(d, dict) and d.get("@type") == "Product":
                    offers = d.get("offers") or {}
                    offers = offers[0] if isinstance(offers, list) else offers
                    p = offers.get("price") or offers.get("lowPrice")
                    if p not in (None, ""):
                        val = float(p)
    _cache[slug] = val
    return val


def formato(v: float, decimali: bool) -> str:
    s = f"{v:,.2f}" if decimali else f"{round(v):,}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    controlla = "--controlla" in sys.argv
    pagine = [ROOT / a for a in args] or sorted(ROOT.glob("*.html"))
    diff = 0
    for f in pagine:
        s = f.read_text(encoding="utf-8")

        def sost(m: re.Match) -> str:
            nonlocal diff
            vecchio = m.group("prezzo")
            v = prezzo_scheda(m.group("slug"))
            if v is None:
                return m.group(0)
            pref = "da " if vecchio.startswith("da ") else ""
            nuovo = pref + formato(v, "," in vecchio)
            if nuovo != vecchio:
                diff += 1
                print(f"{f.name}: {m.group('slug')} {vecchio} -> {nuovo}")
            return f"{nuovo} €{m.group('mezzo')}"

        nuovo = CARD.sub(sost, s)
        if nuovo != s and not controlla:
            f.write_text(nuovo, encoding="utf-8")
    print(f"{diff} prezzi diversi dalla scheda" + ("" if controlla else ", corretti"))
    return 1 if (controlla and diff) else 0


if __name__ == "__main__":
    sys.exit(main())
