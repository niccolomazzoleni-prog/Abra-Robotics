#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pagina Abra Swarm (software Abra per sciami di droni) nelle lingue di swarm_testi.SW (+ swarm_testi_lingue.SW se c'e').

- IT: tecnologia/abra-swarm.html
- EN: en/abra-swarm-en.html
- altre lingue: <codice>/abra-swarm.html
Struttura, CSS (accento blu) e cornice da genera_hs.py / genera_fleet.py, come Humanoid Studio.
Immagini: images/software/swarm/ (render della simulazione SIL, nessuna persona). Prezzi: non pubblici.
Uso: python3 scripts/genera_swarm.py
"""
from __future__ import annotations

import genera_fleet as gf
import genera_hs as hs
from genera_fleet import esc
from software_testi import HS
from swarm_testi import SW

try:  # traduzioni delle altre lingue, stesse chiavi
    from swarm_testi_lingue import SW as SW_L
    SW.update({k: v for k, v in SW_L.items() if k not in SW})
except ImportError:
    pass

NAME = "Abra Swarm"
LANGS = [c for c in gf.LANGS if c in SW]
OG = "images/software/swarm/swarm-og.jpg"
SW_CSS = """/* Abra Swarm: galleria di render sotto le funzioni */
.fc .sw-gal{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:20px;margin-top:32px}
.fc .sw-gal figure{margin:0}.fc .sw-gal img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:10px;display:block}
.fc .sw-gal figcaption{margin-top:10px;font-size:15px;font-weight:500}
"""
SCREENS = ["swarm-decollo", "swarm-camera", "swarm-puntamento", "swarm-ricarica"]

for _c in LANGS:
    _u = gf.lang_d(_c)["ui"] if _c not in ("it", "en") else None
    SW[_c].setdefault("btn1", HS[_c]["btn1"] if _c in HS else _u["btn_call"])
    SW[_c].setdefault("btn2", HS[_c]["btn2"] if _c in HS else _u["btn_assess"])
    SW[_c].setdefault("langs_label", HS[_c]["langs_label"] if _c in HS else _u["languages"])


def page_path(code: str) -> str:
    return {"it": "tecnologia/abra-swarm.html", "en": "en/abra-swarm-en.html"}.get(code, f"{code}/abra-swarm.html")


def pre(code: str) -> str:
    return gf.rel(page_path(code), "x")[:-1]


def own(code: str) -> str:
    return f"{gf.SITE}/{page_path(code)}"


def img(code: str, name: str, alt: str, lazy: bool = True) -> str:
    return gf.img_tag(f"{pre(code)}images/software/swarm/{name}.webp", alt, 1600, 900, lazy=lazy)


def hero(code: str, crumbs: str, btns: str) -> str:
    h = SW[code]
    return (f'<div class="fc fc-hero-in"><div class="fc-wrap">\n'
            f'<div class="fc-top"><nav class="fc-crumbs" aria-label="Breadcrumb">{crumbs}</nav>{gf.lang_bar(code, h["langs_label"], page_path, LANGS)}</div>\n'
            f'<div class="hs-hero"><div><p class="fc-label fc-kicker">{esc(h["label"])}</p>\n<h1 class="fc-h1">{esc(h["h1"])}</h1>\n'
            f'<p class="fc-lead">{esc(h["lead"])}</p>\n<p class="fc-chip">{esc(h["chip"])}</p>\n{btns}</div>\n'
            f'<figure class="hs-shot">{img(code, "swarm-missione", h["shot_alt"], lazy=False)}</figure></div>\n</div></div>\n')


def lines_links(code: str) -> list:
    hs_u = {"it": "humanoid-studio.html", "en": "humanoid-studio-en.html"}.get(code, "humanoid-studio.html")
    fc_u = {"it": "fleet-control.html", "en": "fleet-control-en.html"}.get(code, "fleet-control.html")
    m = SW[code]["more"]
    return [(hs_u, f"{m} Humanoid Studio"), (fc_u, f"{m} Abra Fleet Control"), None]


def sections(code: str, btns: str) -> str:
    h, sh, band = SW[code], gf.sec_head, gf.band
    it = code == "it"
    items = [dict(tab=tab, h3=h3, p=p, media=img(code, im, f"{NAME}: {h3}")) for im, (tab, h3, p) in zip(SCREENS, h["screens"])]
    gallery = ('<div class="sw-gal">'
               + "".join(f'<figure>{img(code, n, f"{NAME}: {a}")}<figcaption>{esc(a)}</figcaption></figure>'
                         for n, (a, _) in zip(["swarm-evitamento", "swarm-stazione", "swarm-camera"], [h["what"][2], h["what"][5], h["what"][3]]))
               + "</div>")
    faq = '<div class="fc-faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in h["faq"]) + "</div>"
    cta = (f'<section class="fc-cta"><div class="fc-wrap fc-cta-in"><div><p class="fc-label">{NAME}</p><h2 class="fc-h2">{esc(h["cta_h2"])}</h2></div>'
           f'<div><p>{esc(h["cta_p"])}</p>{btns}</div></div></section>\n')
    return (band(sh(1, h["screens_h2"], h["screens_intro"]) + gf.tabs_html("missione", h["screens_h2"], items, "top", "16/9"), "", "missione" if it else "mission")
            + band(sh(2, h["steps_h2"], h["steps_lead"]) + gf.steps_html(h["steps"]), "grey", "fasi" if it else "phases")
            + band(sh(3, h["what_h2"]) + gf.grid_html(h["what"]) + gallery, "", "funzioni" if it else "features")
            + band(sh(4, h["safe_h2"], h["safe_intro"]) + hs.cols(h["safe"], six=True), "dark", "sicurezza" if it else "safety")
            + band(sh(5, h["real_h2"], h["real_intro"]) + gf.steps_html(h["real"]), "grey", "dal-simulatore-al-volo" if it else "sim-to-flight")
            + band(sh(6, h["lines_h2"]) + hs.cols(h["lines"], lines_links(code)), "", "software")
            + band(sh(7, h["faq_h2"]) + faq, "grey", "faq")
            + cta)


def json_ld(code: str, crumbs: list[tuple[str, str]]) -> list[dict]:
    h, o = SW[code], own(code)
    soft = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": NAME, "applicationCategory": "BusinessApplication",
            "operatingSystem": "Linux", "description": h["desc"], "url": o, "inLanguage": code, "image": f"{gf.SITE}/{OG}",
            "screenshot": [f"{gf.SITE}/images/software/swarm/{n}.webp" for n in SCREENS],
            "featureList": [a for a, _ in h["what"]],
            "publisher": {"@type": "Organization", "name": "Abra Robotics", "url": f"{gf.SITE}/"}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(crumbs + [(NAME, o)], 1)]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in h["faq"]]}
    return [soft, bc, faq]


def it_page(css: str) -> str:
    code, h = "it", SW["it"]
    crumbs = [("Home", f"{gf.SITE}/"), ("Tecnologia", f"{gf.SITE}/tecnologia.html")]
    head, nav, footer = gf.it_chrome(h["title"], h["desc"], own(code), OG, json_ld(code, crumbs), css, alts=gf.alternates(page_path, LANGS))
    btns = gf.buttons([(h["btn1"], gf.CAL, True), (h["btn2"], "../index.html?percorso=poc#contatti", False)])
    crumb_html = (f'<a href="../index.html">Home</a><span>/</span><a href="../tecnologia.html">{esc(h["crumb"])}</a>'
                  f'<span>/</span><b>{NAME}</b>')
    return head + nav + hero(code, crumb_html, btns) + '</header>\n<main class="fc">\n' + sections(code, btns) + "</main>\n" + footer


def lang_page(code: str, css: str) -> str:
    h, u = SW[code], gf.lang_d(code)["ui"]
    crumbs = [("Home", f"{gf.SITE}/en/index-en.html")] if code == "en" else [(u["home"], f"{gf.SITE}/{code}/")]
    head, body, footer = gf.lang_chrome(code, h["title"], h["desc"], own(code), OG, json_ld(code, crumbs), css,
                                        gf.alternates(page_path, LANGS), gen="genera_swarm.py")
    assess = "assessment-en.html" if code == "en" else "../en/assessment-en.html"
    home = "index-en.html" if code == "en" else "./"
    btns = gf.buttons([(h["btn1"], gf.CAL, True), (h["btn2"], assess, False)])
    crumb_html = f'<a href="{home}">{esc(u["home"])}</a><span>/</span><b>{NAME}</b>'
    main = ('<main class="fc">\n<section class="fc-hero fc-langhero">\n' + hero(code, crumb_html, btns) + "</section>\n"
            + sections(code, btns) + "</main>\n")
    return head + body + main + footer


def main() -> None:
    css = hs.hs_css().replace('<style id="hs-css">', '<style id="swarm-css">').replace("</style>", SW_CSS + "</style>")
    for code in LANGS:
        out = gf.ROOT / page_path(code)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(it_page(css) if code == "it" else lang_page(code, css), encoding="utf-8")
        print("scritta", page_path(code))


if __name__ == "__main__":
    main()
