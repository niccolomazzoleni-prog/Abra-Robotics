#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sezione «Guide e articoli» prima delle FAQ nelle pagine Unitree G1, AS2 e Go2 (IT, EN e 10 lingue).

Collega la pagina del modello agli articoli del blog della stessa lingua che parlano di quel modello
(le guide G1 sono le pagine con piu' traffico del sito): cluster pagina modello <-> guide.
Titoli presi dall'<h1> degli articoli; salta gli articoli noindex. Rilanciabile: la sezione
(id="guide") viene riscritta, cosi' i nuovi articoli entrano da soli.
Lanciato alla fine di genera_hub_modelli.py e genera_lingue.py; a mano: python3 scripts/hub_guide.py
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = "it en de fr nl da sv no fi es pl cs".split()
MODELS = {  # modello: regex sul nome dell'articolo
    "g1": r"(^|-)g1(-|\.)",
    "as2": r"as2",
    "go2": r"go2",
}
TITLE = {
    "it": "Guide e approfondimenti su Unitree {m}", "en": "Unitree {m} guides and articles",
    "de": "Ratgeber und Artikel zum Unitree {m}", "fr": "Guides et articles sur l'Unitree {m}",
    "nl": "Handleidingen en artikelen over de Unitree {m}", "da": "Guider og artikler om Unitree {m}",
    "sv": "Guider och artiklar om Unitree {m}", "no": "Guider og artikler om Unitree {m}",
    "fi": "Unitree {m}: oppaat ja artikkelit", "es": "Guías y artículos sobre el Unitree {m}",
    "pl": "Poradniki i artykuły o Unitree {m}", "cs": "Návody a články o Unitree {m}",
}
NAME = {"g1": "G1", "as2": "AS2", "go2": "Go2"}


def hub(lang: str, m: str) -> Path:
    if lang == "it":
        return ROOT / f"{m}.html"
    if lang == "en":
        return ROOT / "en" / f"{m}-en.html"
    return ROOT / lang / f"unitree-{m}.html"


def posts(lang: str, m: str) -> list[tuple[str, str]]:
    d = ROOT / "blog" if lang == "it" else ROOT / lang / "blog"
    out = []
    for f in sorted(d.glob("*.html")):
        if not re.search(MODELS[m], f.name):
            continue
        s = f.read_text(encoding="utf-8", errors="ignore")
        if re.search(r'<meta[^>]+noindex', s[:6000]) or 'http-equiv="refresh"' in s[:3000].lower():
            continue
        h1 = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", s)
        if not h1:
            continue
        t = html.unescape(re.sub(r"<[^>]+>", "", h1.group(1))).strip()
        url = ("/blog/" if lang == "it" else f"/{lang}/blog/") + f.name
        out.append((t, url))
    return out


def main() -> None:
    for m in MODELS:
        for lang in LANGS:
            p = hub(lang, m)
            if not p.exists():
                continue
            items = posts(lang, m)
            if not items:
                continue
            s = p.read_text(encoding="utf-8")
            s = re.sub(r'<section class="section" id="guide">[\s\S]*?</section>\n?', "", s)
            faq = s.find('<section class="section hm-faq" id="faq"')
            if faq < 0:  # pagine fatte a mano (as2.html): prima delle fonti
                faq = s.find('<section class="section hm-src"')
            if faq < 0:
                print("  senza FAQ:", p.relative_to(ROOT)); continue
            lis = "".join(f'<li><a href="{u}">{html.escape(t)}</a></li>' for t, u in items)
            sec = (f'<section class="section" id="guide"><div class="container"><h2>{html.escape(TITLE[lang].format(m=NAME[m]))}</h2>'
                   f'<ul style="columns:2 320px;column-gap:32px;line-height:1.6">{lis}</ul></div></section>\n')
            s = s[:faq] + sec + s[faq:]
            p.write_text(s, encoding="utf-8")
            print(f"  guide {m} {lang}: {len(items)}")


if __name__ == "__main__":
    main()
