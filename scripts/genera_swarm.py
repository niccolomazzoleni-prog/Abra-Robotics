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
SW_CSS = """/* Abra Swarm: droni supportati */
.fc .sw-drones{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr));gap:32px;align-items:start}
.fc .sw-drones figure{margin:0}.fc .sw-drones img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:12px;display:block}
.fc .sw-drones article{padding:14px 0;border-top:1px solid rgba(127,127,127,.28)}.fc .sw-drones article:first-child{border-top:0;padding-top:0}
.fc .sw-drones h3{margin:0 0 4px;font-size:18px}.fc .sw-drones h3 small{font-weight:400;opacity:.65;font-size:14px;margin-left:6px}
.fc .sw-drones p{margin:4px 0 0}.fc .sw-drones .sw-badge{display:inline-block;font-size:13px;font-weight:500;color:var(--gold)}
"""
SCREENS = ["swarm-decollo", "swarm-evitamento", "swarm-stazione", "swarm-ricarica"]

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
            f'<figure class="hs-shot">{img(code, "swarm-x500", h["shot_alt"], lazy=False)}</figure></div>\n</div></div>\n')


def lines_links(code: str) -> list:
    hs_u = {"it": "humanoid-studio.html", "en": "humanoid-studio-en.html"}.get(code, "humanoid-studio.html")
    fc_u = {"it": "fleet-control.html", "en": "fleet-control-en.html"}.get(code, "fleet-control.html")
    m = SW[code]["more"]
    return [(hs_u, f"{m} Humanoid Studio"), (fc_u, f"{m} Abra Fleet Control"), None]


def sections(code: str, btns: str) -> str:
    h, sh, band = SW[code], gf.sec_head, gf.band
    it = code == "it"
    items = [dict(tab=tab, h3=h3, p=p, media=img(code, im, f"{NAME}: {h3}")) for im, (tab, h3, p) in zip(SCREENS, h["screens"])]
    drones = ('<div class="sw-drones"><figure>' + img(code, "swarm-x500-lato", f"{NAME}: {h['drones'][0][0]}") + "</figure><div>"
              + "".join(f'<article><h3>{esc(n)} <small>{esc(sub)}</small></h3><p class="sw-badge">{esc(b)}</p><p>{esc(p)}</p></article>'
                        for n, sub, b, p in h["drones"]) + "</div></div>")
    faq = '<div class="fc-faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in h["faq"]) + "</div>"
    cta = (f'<section class="fc-cta"><div class="fc-wrap fc-cta-in"><div><p class="fc-label">{NAME}</p><h2 class="fc-h2">{esc(h["cta_h2"])}</h2></div>'
           f'<div><p>{esc(h["cta_p"])}</p>{btns}</div></div></section>\n')
    return (band(sh(1, h["screens_h2"], h["screens_intro"]) + gf.tabs_html("missione", h["screens_h2"], items, "top", "16/9"), "", "missione" if it else "mission")
            + band(sh(2, h["steps_h2"], h["steps_lead"]) + gf.steps_html(h["steps"]), "grey", "fasi" if it else "phases")
            + band(sh(3, h["what_h2"]) + gf.grid_html(h["what"]), "", "funzioni" if it else "features")
            + band(sh(4, h["drones_h2"], h["drones_intro"]) + drones, "grey", "droni" if it else "drones")
            + band(sh(5, h["safe_h2"], h["safe_intro"]) + hs.cols(h["safe"], six=True), "dark", "sicurezza" if it else "safety")
            + band(sh(6, h["real_h2"], h["real_intro"]) + gf.steps_html(h["real"]), "", "dal-simulatore-al-volo" if it else "sim-to-flight")
            + band(sh(7, h["lines_h2"]) + hs.cols(h["lines"], lines_links(code)), "grey", "software")
            + band(sh(8, h["faq_h2"]) + faq, "", "faq")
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


# ---------- collegamenti dalle pagine scritte a mano (idempotente) ----------
TEC_CARD = ('<a class="ab-card reveal" href="tecnologia/abra-swarm.html"><h3>Abra Swarm</h3><p>Coordinare sciami di droni: copertura '
            "dell'area, riconoscimento prudente e ricarica automatica, sviluppati in simulazione con il modello di volo PX4.</p>"
            '<span class="card-cta">Approfondisci <svg><use href="#i-arrow"/></svg></span></a>')
SW_SEC = ('<!-- ABRA SWARM (droni): scripts/genera_swarm.py -->\n<section class="sw-section" id="abra-swarm"><div class="container">'
          '<div class="sw-section-head"><h2>Abra Swarm: sciami di droni coordinati.</h2></div>'
          '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:2rem;align-items:center">'
          '<a href="tecnologia/abra-swarm.html"><img src="images/software/swarm/swarm-x500.webp" alt="Abra Swarm: drone Holybro X500 V2, render dalla simulazione" '
          'width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:12px;display:block"></a>'
          "<div><p>Il software Abra per i droni PX4: più droni si dividono l'area, evitano ostacoli e altri droni, riconoscono gli oggetti "
          "di interesse e rientrano da soli alla ricarica. Ogni missione si sviluppa prima in simulazione, con il modello di volo PX4.</p>"
          "<ul class=\"suite-more\"><li>Copertura dell'area e assegnazione dei compiti</li><li>Droni Holybro X500 V2, S500 V2 e X650</li>"
          '<li>Rientro e ricarica automatici</li></ul><p><a href="tecnologia/abra-swarm.html">Missione, sicurezze e percorso verso il volo &rarr;</a></p>'
          '</div></div></div></section><!--/abra-swarm-->\n')


def collega() -> None:
    p = gf.ROOT / "tecnologia.html"
    s = p.read_text(encoding="utf-8")
    if "tecnologia/abra-swarm.html" not in s:
        k = s.find('<a class="ab-card reveal" href="tecnologia/fleet-control.html">')
        e = s.find("</a>", k) + 4 if k >= 0 else -1
        if e > 3:
            p.write_text(s[:e] + TEC_CARD + s[e:], encoding="utf-8")
            print("tecnologia.html: scheda Abra Swarm")
    p = gf.ROOT / "software.html"
    s = p.read_text(encoding="utf-8")
    import re
    s2 = re.sub(r"<!-- ABRA SWARM \(droni\)[\s\S]*?<!--/abra-swarm-->\n", lambda _: SW_SEC, s)
    if s2 == s and 'id="abra-swarm"' not in s:
        k = s.find("<!-- FLEET CONTROL IN UN COWORKING")
        s2 = s[:k] + SW_SEC + "\n" + s[k:] if k >= 0 else s
    if s2 != s:
        p.write_text(s2, encoding="utf-8")
        print("software.html: sezione Abra Swarm")


def main() -> None:
    css = hs.hs_css().replace('<style id="hs-css">', '<style id="swarm-css">').replace("</style>", SW_CSS + "</style>")
    for code in LANGS:
        out = gf.ROOT / page_path(code)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(it_page(css) if code == "it" else lang_page(code, css), encoding="utf-8")
        print("scritta", page_path(code))
    collega()


if __name__ == "__main__":
    main()
