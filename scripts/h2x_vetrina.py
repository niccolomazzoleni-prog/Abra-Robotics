#!/usr/bin/env python3
"""Vetrina Unitree H2-X: foto grandi, schede «cosa sa fare», schema e Humanoid Studio.
- Articolo blog IT ed EN (unitree-h2-x-prezzo-specifiche): copertina in azione, galleria, schede, schema prima delle
  specifiche, sezione Humanoid Studio prima di «Per chi ha senso».
- 12 pagine prodotto H2-X: sezione Humanoid Studio prima delle FAQ, con i testi presi dalla pagina Humanoid Studio
  della stessa lingua (descrizione e frase sull'H2-X), così le affermazioni restano quelle già pubblicate.
Idempotente: le sezioni hanno un id e vengono riscritte a ogni giro. Lanciato anche da genera_h2x.py.
Uso: python3 scripts/h2x_vetrina.py"""
from __future__ import annotations
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = "/images/prodotti/2026/"
HS_IMG = "/images/software/hs/hs-configura-h2-x.webp"
LANGS = ["it", "en", "de", "fr", "es", "pl", "nl", "cs", "sv", "da", "no", "fi"]
CARD = "border-radius:14px;border:1px solid rgba(43,196,168,.28);background:#eef8f5;padding:14px 16px"
BTN = "display:inline-block;margin-top:6px;padding:10px 18px;border-radius:999px;background:#111;color:#fff;text-decoration:none;font-weight:500"


def hs_page(l):
    return {"it": "/tecnologia/humanoid-studio.html", "en": "/en/humanoid-studio-en.html"}.get(l, f"/{l}/humanoid-studio.html")


def product_page(l):
    return {"it": "prodotti/unitree-h2-x.html", "en": "en/prodotti/unitree-h2-x-en.html"}.get(l, f"{l}/unitree-h2-x.html")


HS_T = {  # titolo, pulsante
    "it": ("Programmare l'H2-X con Humanoid Studio", "Scopri Humanoid Studio"),
    "en": ("Program the H2-X with Humanoid Studio", "Discover Humanoid Studio"),
    "de": ("Den H2-X mit Humanoid Studio programmieren", "Humanoid Studio entdecken"),
    "fr": ("Programmer le H2-X avec Humanoid Studio", "Découvrir Humanoid Studio"),
    "es": ("Programar el H2-X con Humanoid Studio", "Descubrir Humanoid Studio"),
    "pl": ("Programowanie H2-X w Humanoid Studio", "Poznaj Humanoid Studio"),
    "nl": ("De H2-X programmeren met Humanoid Studio", "Ontdek Humanoid Studio"),
    "cs": ("Programování H2-X v Humanoid Studiu", "Poznejte Humanoid Studio"),
    "sv": ("Programmera H2-X med Humanoid Studio", "Upptäck Humanoid Studio"),
    "da": ("Programmér H2-X med Humanoid Studio", "Opdag Humanoid Studio"),
    "no": ("Programmer H2-X med Humanoid Studio", "Oppdag Humanoid Studio"),
    "fi": ("H2-X:n ohjelmointi Humanoid Studiolla", "Tutustu Humanoid Studioon"),
}


def hs_texts(l):
    s = (ROOT / hs_page(l).lstrip("/")).read_text(encoding="utf-8")
    desc = html.unescape(re.search(r'<meta(?=[^>]*name="description")[^>]*content="([^"]+)"', s).group(1))
    body = html.unescape(re.sub(r"<[^>]+>", "\n", s.split("<main", 1)[-1]))
    chunk = next(x.strip() for x in body.split("\n") if "H2-X" in x and len(x.strip()) > 40)
    h2x = next(f for f in re.split(r"(?<=[.!?])\s+", chunk) if "H2-X" in f)
    return desc, h2x.rstrip(".") + "."


def hs_block(l, sid="humanoid-studio", wrap=True):
    title, btn = HS_T[l]
    desc, h2x = hs_texts(l)
    e = html.escape
    inner = (f'<h2>{e(title)}</h2><p>{e(desc)}</p><p>{e(h2x)}</p>'
             f'<figure style="margin:18px 0"><img src="{HS_IMG}" alt="Humanoid Studio: Unitree H2-X" width="1600" height="940" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px;border:1px solid #e5e5e5"/></figure>'
             f'<p><a href="{hs_page(l)}" style="{BTN}">{e(btn)}</a></p>')
    if wrap:
        return f'<section class="section" id="{sid}" style="padding-top:0"><div class="container">{inner}</div></section>\n'
    return f'<div id="{sid}">{inner}</div>\n'


def put(s, sid, block, before):
    """Sostituisce il blocco con id=sid se c'è, altrimenti lo inserisce prima di `before`."""
    if f"<!--/{sid}-->" in s:
        # i blocchi contengono div annidati: toglie da id fino al marcatore di fine
        start = s.index(f'id="{sid}"'); start = s.rfind("<", 0, start)
        end = s.index(f"<!--/{sid}-->", start) + len(f"<!--/{sid}-->") + 1
        s = s[:start] + s[end:]
    i = s.index(before)
    return s[:i] + block.rstrip("\n") + f"<!--/{sid}-->\n" + s[i:]


BLOG = {
    "it": {
        "file": "blog/unitree-h2-x-prezzo-specifiche.html",
        "cover_alt": "Unitree H2-X in corsa, dal video ufficiale Unitree",
        "photos": [("unitree-h2-x-scorta.webp", 1600, 892, "Come scorta di sicurezza, dal video ufficiale Unitree"),
                   ("unitree-h2-x-testa.webp", 1234, 822, "La testa con il display LED a matrice"),
                   ("unitree-h2-x-batterie.webp", 1234, 695, "Le due batterie da 20 Ah, sostituibili a caldo"),
                   ("unitree-h2-x.webp", 800, 800, "In piedi: circa 173 cm per oltre 65 kg")],
        "cards_h2": "Cosa sa fare l'H2-X",
        "cards": [("Autonomia", "circa 8 ore da fermo, circa 4 in camminata continua"),
                  ("Batterie", "due da 20 Ah, sostituibili a caldo, con ricarica magnetica"),
                  ("Forza", "fino a 300 N·m alle gambe e 150 N·m alle braccia"),
                  ("Carico", "circa 7 kg per braccio, circa 15 kg di picco"),
                  ("Movimento", "31 gradi di libertà: 6 per gamba, 7 per braccio, 3 in vita, 2 nella testa"),
                  ("Percezione", "telecamera di profondità nella testa, grandangolare nel petto, microfoni e display LED")],
        "schema": "Telecamere, display LED, batterie e gradi di libertà dell'H2-X (schema ufficiale Unitree)",
        "spec_h2": "<h2>Specifiche dell'Unitree H2-X</h2>",
        "who_h2": "<h2>Per chi ha senso l'H2-X</h2>",
    },
    "en": {
        "file": "en/blog/unitree-h2-x-prezzo-specifiche.html",
        "cover_alt": "Unitree H2-X running, from the official Unitree video",
        "photos": [("unitree-h2-x-scorta.webp", 1600, 892, "As a security escort, from the official Unitree video"),
                   ("unitree-h2-x-testa.webp", 1234, 822, "The head with its LED matrix display"),
                   ("unitree-h2-x-batterie.webp", 1234, 695, "The two 20 Ah hot-swappable batteries"),
                   ("unitree-h2-x.webp", 800, 800, "Standing: about 173 cm and over 65 kg")],
        "cards_h2": "What the H2-X can do",
        "cards": [("Runtime", "about 8 hours standing, about 4 hours of continuous walking"),
                  ("Batteries", "two 20 Ah packs, hot-swappable, with magnetic charging"),
                  ("Strength", "up to 300 N·m at the legs and 150 N·m at the arms"),
                  ("Payload", "about 7 kg per arm rated, about 15 kg peak"),
                  ("Motion", "31 degrees of freedom: 6 per leg, 7 per arm, 3 at the waist, 2 in the head"),
                  ("Perception", "depth camera in the head, wide-angle camera in the chest, microphones and LED display")],
        "schema": "Cameras, LED display, batteries and degrees of freedom of the H2-X (official Unitree diagram)",
        "spec_h2": "<h2>Unitree H2-X specifications</h2>",
        "who_h2": "<h2>Who the H2-X is for</h2>",
    },
}


def blog(l):
    c = BLOG[l]; p = ROOT / c["file"]; s = p.read_text(encoding="utf-8"); e = html.escape
    # copertina in azione
    s = re.sub(r'(<figure class="article-cover">\s*<img )[^>]*>',
               lambda m: m.group(1) + f'src="{IMG}unitree-h2-x-corsa.webp" alt="{e(c["cover_alt"])}" width="1600" height="900" loading="eager" fetchpriority="high"/>', s, count=1)
    figs = "".join(
        f'<figure style="margin:0"><img src="{IMG}{f}" alt="{e(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async" '
        f'style="width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:14px;background:#f4f4f4"/>'
        f'<figcaption style="font-size:14px;color:#666;margin-top:6px">{e(cap)}</figcaption></figure>' for f, w, h, cap in c["photos"])
    cards = "".join(f'<div style="{CARD}"><div style="font-size:13px;color:#0f6e56;font-weight:600;margin-bottom:4px">{e(t)}</div>'
                    f'<div style="font-size:15px;line-height:1.5">{e(v)}</div></div>' for t, v in c["cards"])
    vetrina = (f'<div id="h2x-vetrina"><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(max(340px,40%),1fr));gap:16px;margin:24px 0">{figs}</div>'
               f'<h2>{e(c["cards_h2"])}</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:16px 0 28px">{cards}</div></div>\n')
    s = put(s, "h2x-vetrina", vetrina, c["spec_h2"])
    schema = (f'<figure id="h2x-schema" style="margin:16px auto 24px;max-width:520px"><img src="{IMG}unitree-h2-x-schema.webp" alt="{e(c["schema"])}" '
              f'width="1000" height="1239" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"/>'
              f'<figcaption style="font-size:14px;color:#666;margin-top:6px;text-align:center">{e(c["schema"])}</figcaption></figure>\n')
    i = s.index(c["spec_h2"]); j = s.index("<table", i)
    if 'id="h2x-schema"' not in s:
        s = s[:j] + schema + s[j:]
    s = put(s, "humanoid-studio", hs_block(l, wrap=False), c["who_h2"])
    p.write_text(s, encoding="utf-8")


def main():
    for l in ("it", "en"):
        blog(l)
    for l in LANGS:
        p = ROOT / product_page(l); s = p.read_text(encoding="utf-8")
        s = put(s, "humanoid-studio", hs_block(l), '<section class="section hm-faq" id="faq">')
        p.write_text(s, encoding="utf-8")
    print("vetrina H2-X: 2 articoli, 12 schede")


if __name__ == "__main__":
    main()
