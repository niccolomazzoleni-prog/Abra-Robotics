#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Riquadro «guarda anche l'AS2» sotto la hero delle pagine Unitree Go2 (IT, EN e 10 lingue).

Il Go2 serve soprattutto a proporre l'AS2 (piu' recente, piu' robusto): chi arriva sulla pagina Go2
vede subito l'alternativa professionale. Fatti dalla pagina as2.html e dalle specifiche ufficiali Unitree
(circa 20 kg vs circa 15 kg, prestazioni dinamiche circa doppie secondo Unitree, IP54 e circa 4 ore
nelle versioni Pro/X/EDU). Niente prezzi scritti a mano.
Idempotente (classe art-hub). Lanciato alla fine di genera_hub_modelli.py e genera_lingue.py;
a mano: python3 scripts/hub_as2_box.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from blog_box_hub import AS2, as2  # noqa: E402  (stessi testi dei riquadri nel blog)

PAGES = {"it": "go2.html", "en": "en/go2-en.html"}
PAGES.update({l: f"{l}/unitree-go2.html" for l in "de fr nl da sv no fi es pl cs".split()})
STYLE = "border-radius:16px;border:1px solid rgba(43,196,168,.28);background:#eef8f5;padding:16px 20px;margin:0"


def main() -> None:
    for lang, rel in PAGES.items():
        p = ROOT / rel
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8")
        if "art-hub" in s:
            continue
        h1 = s.find("<h1")
        end = s.find("</section>", h1)
        if h1 < 0 or end < 0:
            print("  struttura non riconosciuta:", rel)
            continue
        box = (f'\n<section class="section" style="padding:20px 0 0"><div class="container">'
               f'<div class="art-hub" style="{STYLE}">{AS2[lang].format(u=as2(lang))}</div></div></section>')
        s = s[:end + len("</section>")] + box + s[end + len("</section>"):]
        p.write_text(s, encoding="utf-8")
        print("  riquadro AS2:", rel)


if __name__ == "__main__":
    main()
