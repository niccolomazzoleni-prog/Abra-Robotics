"""Pagina Humanoid Studio (software Abra per programmare gli umanoidi Unitree) nelle lingue di software_testi.HS.

- IT: tecnologia/humanoid-studio.html   (stesso indirizzo di prima: e' linkato nelle offerte; nav e footer v13 da cell-simulator.html)
- EN: en/humanoid-studio-en.html
- altre lingue: <codice>/humanoid-studio.html, quando hanno i testi in software_testi.HS

Testi: scripts/software_testi.py (HS, UI, SDK). Schermate dello Studio in images/software/hs/ (anonime, robot simulati).
Struttura, CSS e funzioni di pagina da genera_fleet.py; caratteri del sito come in home (Geist, Geist Mono per il codice),
etichette in tondo, colore d'accento blu (niente maiuscoletto oro: quello resta a Fleet Control).
Schede e copia del codice: prodotti-software.js; demo: demo-modal.js. Prezzi: non pubblici, non vanno in pagina.

Uso: python3 scripts/genera_hs.py
"""
from __future__ import annotations

import re

import genera_fleet as gf
from genera_fleet import esc
from software_testi import HS, SDK, UI

NAME = "Humanoid Studio"
LANGS = [c for c in gf.LANGS if c in HS]

# Pulsanti, «Lingue» e «Domande frequenti» delle altre lingue: gli stessi testi di Fleet Control e delle schede robot
for _c in LANGS:
    if _c not in ("it", "en"):
        _u = gf.lang_d(_c)["ui"]
        for _k, _v in (("btn1", _u["btn_call"]), ("btn2", _u["btn_assess"]), ("langs_label", _u["languages"]), ("faq_h2", _u["faq"])):
            HS[_c].setdefault(_k, _v)
OG = "images/software/hs/hs-og.jpg"

HS_EXTRA = """/* Humanoid Studio: hero con la schermata dello Studio */
.fc .hs-hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center}
.fc .hs-hero .fc-kicker{margin-top:64px}
.fc .hs-hero .fc-h1{font-size:clamp(32px,3.2vw,46px);line-height:1.1}
.fc .hs-shot{margin:64px 0 0;border:1px solid var(--hair);background:#0b0d11;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.fc .hs-shot img{display:block;width:100%;height:auto}
/* mani */
.fc .hs-hands{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:20px 48px;margin:48px 0 0;padding:32px 0 0;border-top:1px solid var(--line)}
.fc .hs-hands .fc-h3{margin:0}
.fc .hs-hands p{font-size:16.5px;color:#3a4350;max-width:640px}
.fc .hs-chips{display:flex;flex-wrap:wrap;gap:10px;list-style:none;margin:0 0 18px;padding:0}
.fc .hs-chips li{margin:0;border:1px solid var(--line);background:#fff;padding:8px 14px;font-size:15px;line-height:1.4}
.fc .hs-chips b{font-weight:600}.fc .hs-chips span{color:var(--muted)}
/* colonne su fondo scuro e link nelle colonne */
.fc .fc-dark .fc-col{border-top-color:#3a4150}
.fc .fc-dark .fc-col h3{color:#fff}.fc .fc-dark .fc-col p{color:var(--soft)}
.fc .fc-col .ps-more{margin-top:16px}
.fc .fc-cols-6{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:48px}
/* codice */
.fc .hs-code{max-width:900px}
.fc .hs-code .ps-note{margin-top:14px}
@media (max-width:1100px){
.fc .hs-hero{grid-template-columns:1fr;gap:0}
.fc .hs-shot{margin:44px 0 0;max-width:760px}
.fc .hs-hands{grid-template-columns:1fr}
}
@media (max-width:640px){
.fc .hs-hero .fc-kicker{margin-top:40px}
.fc .ps-code pre{font-size:13px;padding:22px 18px}
}
"""


def hs_css() -> str:
    c = gf.CSS_BASE.replace("</style>", gf.PS_CSS + HS_EXTRA + "</style>")
    reps = [
        ('<style id="fleet-css">', '<style id="hs-css">'),
        (".fc .fc-label{font-family:'Geist',sans-serif;font-size:12px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;line-height:1.7}",
         ".fc .fc-label{font-family:inherit;font-size:14px;font-weight:500;letter-spacing:0;text-transform:none;line-height:1.5}"),
        (".fc .fc-label:not(#_),.fc .fc-btn:not(#_),.fc .fc-table th:not(#_){text-transform:uppercase!important}\n", ""),
        ("font-size:14px;letter-spacing:.09em;text-transform:uppercase;", "font-size:15px;letter-spacing:0;text-transform:none;"),
        ("--gold:#f2c200", "--gold:#2f6fe4"),
        (".fc .fc-btn-gold{background:var(--gold);color:#090a0d}.fc .fc-btn-gold:hover{background:#ffd52e;color:#090a0d}",
         ".fc .fc-btn-gold{background:var(--gold);color:#fff}.fc .fc-btn-gold:hover{background:#2559c4;color:#fff}"),
        (".fc .fc-kicker{color:var(--gold);", ".fc .fc-kicker{color:var(--soft);"),
        (".fc .fc-kicker{margin:48px 0 16px;font-size:11px}", ".fc .fc-kicker{margin:48px 0 16px}"),
        (".fc .fc-cta .fc-label{font-size:12px;color:var(--gold);", ".fc .fc-cta .fc-label{color:var(--soft);"),
        ("url(../HERO_IMG) no-repeat calc(50% + 430px) 50%/auto 100%", "none"),
        ("background:var(--gold);color:#090a0d;display:flex", "background:var(--gold);color:#fff;display:flex"),
    ]
    for a, b in reps:
        assert a in c, f"CSS di genera_fleet cambiato: {a[:60]}"
        c = c.replace(a, b)
    assert "HERO_IMG" not in c and "Noto" not in c
    return c


def page_path(code: str) -> str:
    return {"it": "tecnologia/humanoid-studio.html", "en": "en/humanoid-studio-en.html"}.get(code, f"{code}/humanoid-studio.html")


def pre(code: str) -> str:
    """Prefisso relativo verso la radice del sito."""
    return gf.rel(page_path(code), "x")[:-1]


def own(code: str) -> str:
    return f"{gf.SITE}/{page_path(code)}"


# ---------- blocchi ----------

def hero(code: str, crumbs: str, langs_label: str, btns: str) -> str:
    h = HS[code]
    shot = gf.img_tag(f"{pre(code)}images/software/hs/hs-configura-g1.webp", h["shot_alt"], 1600, 1000, lazy=False)
    return (f'<div class="fc fc-hero-in"><div class="fc-wrap">\n'
            f'<div class="fc-top"><nav class="fc-crumbs" aria-label="Breadcrumb">{crumbs}</nav>{gf.lang_bar(code, langs_label, page_path, LANGS)}</div>\n'
            f'<div class="hs-hero"><div><p class="fc-label fc-kicker">{esc(h["label"])}</p>\n<h1 class="fc-h1">{esc(h["h1"])}</h1>\n'
            f'<p class="fc-lead">{esc(h["lead"])}</p>\n<p class="fc-chip">{esc(h["chip"])}</p>\n{btns}</div>\n'
            f'<figure class="hs-shot">{shot}</figure></div>\n</div></div>\n')


SCREENS = ["hs-programma-codice", "hs-sensori", "hs-muovi", "hs-policy"]
ROBOTS = [("g1", "hs-configura-g1", 1000), ("g1-d", "hs-configura-g1-d", 1000), ("h2", "hs-configura-h2", 1000),
          ("r1", "hs-configura-r1", 1000), ("h2-x", "hs-configura-h2-x", 940)]


def screens_html(code: str) -> str:
    h = HS[code]
    items = [dict(tab=tab, h3=h3, p=p, media=gf.img_tag(f"{pre(code)}images/software/hs/{im}.webp", f"{NAME}: {h3}", 1600, 1000))
             for im, (tab, h3, p) in zip(SCREENS, h["screens"])]
    return gf.tabs_html("schermate", h["screens_h2"], items, "top", "1600/1000")


def robots_html(code: str) -> str:
    h, u, op = HS[code], UI[code], page_path(code)
    items = []
    for (key, im, ih), (name, sub, p) in zip(ROBOTS, h["robots"]):
        soon = key == "h2-x"
        h3 = f"Unitree {name}" if soon else f"Unitree {name} · {sub}"
        url = gf.robot_url(code, key)
        items.append(dict(tab=name, sub=sub, h3=h3, p=p, soon=u["soon"] if soon else "",
                          media=gf.img_tag(f"{pre(code)}images/software/hs/{im}.webp", f"{NAME}: {h3}", 1600, ih),
                          more=(gf.rel(op, url), u["robot_link"]) if url else None))
    hands = [("Dex3-1", u["hands"][0]), ("Dex1-1", u["hands"][1]), ("Inspire", u["hands"][2]), ("BrainCo", u["hands"][2])]
    chips = "".join(f"<li><b>{n}</b> <span>· {esc(d)}</span></li>" for n, d in hands)
    acc = gf.rel(op, gf.robot_url(code, "acc"))
    return (gf.tabs_html("robot", h["robots_h2"], items, "stack", "1600/1000")
            + f'<div class="hs-hands"><h3 class="fc-h3">{esc(h["hands_h3"])}</h3><div><ul class="hs-chips">{chips}</ul>'
            f'<p>{esc(h["hands_p"])}</p><a class="ps-more" href="{acc}">{esc(u["hands_link"])}</a></div></div>')


def cols(items: list[tuple[str, str]], links: list | None = None, six: bool = False) -> str:
    links = links or [None] * len(items)
    out = []
    for (a, b), l in zip(items, links):
        more = f'<a class="ps-more" href="{l[0]}">{esc(l[1])}</a>' if l else ""
        out.append(f'<article class="fc-col"><h3>{esc(a)}</h3><p>{esc(b)}</p>{more}</article>')
    return f'<div class="fc-cols{" fc-cols-6" if six else ""}">' + "".join(out) + "</div>"


def highlight(src: str) -> str:
    """Colori minimi per Python: parole chiave, stringhe, commenti."""
    out = []
    for line in src.split("\n"):
        pos, buf = 0, []
        for m in re.finditer(r'(#.*$)|("[^"]*")|\b(from|import|print)\b', line):
            buf.append(esc(line[pos:m.start()]))
            cls = "c" if m.group(1) else "s" if m.group(2) else "k"
            buf.append(f'<span class="{cls}">{esc(m.group(0))}</span>')
            pos = m.end()
        buf.append(esc(line[pos:]))
        out.append("".join(buf))
    return "\n".join(out)


def code_html(code: str) -> str:
    h, u = HS[code], UI[code]
    return (f'<div class="hs-code"><figure class="ps-code"><button type="button" class="ps-copy" data-ps-copy="hs-sdk" data-ok="{esc(u["copied"])}">'
            f'{esc(u["copy"])}</button><pre><code id="hs-sdk">{highlight(SDK)}</code></pre></figure>'
            f'<p class="ps-note">{esc(h["code_cap"])}</p></div>')


def faq_html(code: str) -> str:
    return '<div class="fc-faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in HS[code]["faq"]) + "</div>"


def cta_html(code: str, btns: str, anchor: str = "") -> str:
    h = HS[code]
    a = f' id="{anchor}"' if anchor else ""
    return (f'<section class="fc-cta"{a}><div class="fc-wrap fc-cta-in"><div><p class="fc-label">{NAME}</p><h2 class="fc-h2">{esc(h["cta_h2"])}</h2></div>'
            f'<div><p>{esc(h["cta_p"])}</p>{btns}</div></div></section>\n')


def sections(code: str, btns: str) -> str:
    h, u, sh, band = HS[code], UI[code], gf.sec_head, gf.band
    related = '<div class="fc-links">' + "".join(f'<a href="{href}">{esc(n)}</a>' for href, n in h["related"]) + "</div>"
    two = (f'<section class="fc-band fc-grey"><div class="fc-wrap fc-two">'
           f'<div>{sh(11, h["start_h2"])}<p class="fc-text">{esc(h["start"])}</p></div>'
           f'<div>{sh(12, h["combo_h2"])}<p class="fc-text">{esc(h["combo_p"])}</p>{related}</div></div></section>\n')
    demo = gf.demo_html(5, h["demo_h2"], h["demo_p"], h["demo_btn"], h["demo_title"], f"{pre(code)}demo/umanoide/?vista=semplice",
                        f"{pre(code)}demo/umanoide/copertina.jpg", 1920, 1080, u["demo_note"])
    return (band(sh(1, h["screens_h2"], h["screens_intro"]) + screens_html(code), "", "schermate" if code == "it" else "screens")
            + band(sh(2, h["steps_h2"], h["steps_lead"]) + gf.steps_html(h["steps"]), "grey", "passi" if code == "it" else "steps")
            + band(sh(3, h["what_h2"]) + gf.grid_html(h["what"]), "", "vantaggi" if code == "it" else "benefits")
            + band(sh(4, h["funcs_h2"], h["funcs_intro"]) + cols(h["funcs"], six=True), "grey", "funzioni" if code == "it" else "functions")
            + band(demo, "dark", "demo")
            + band(sh(6, h["robots_h2"], h["robots_intro"]) + robots_html(code), "", "robot")
            + band(sh(7, h["real_h2"], h["real_intro"]) + cols(h["real"]), "dark", "robot-reale" if code == "it" else "real-robot")
            + band(sh(8, h["code_h2"], h["code_intro"]) + code_html(code), "grey", "sviluppatori" if code == "it" else "developers")
            + band(sh(9, h["where_h2"]) + cols(h["where"], h["where_links"]), "", "applicazioni" if code == "it" else "applications")
            + two
            + band(sh(13, h["faq_h2"]) + faq_html(code), "", "domande" if code == "it" else "faq")
            + cta_html(code, btns, "contatti" if code == "it" else "contact"))


def json_ld(code: str, crumbs: list[tuple[str, str]]) -> list[dict]:
    h, o = HS[code], own(code)
    shots = [f"{gf.SITE}/images/software/hs/{x}.webp" for x in ["hs-configura-g1"] + SCREENS]
    soft = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": NAME,
            "applicationCategory": "DeveloperApplication", "applicationSubCategory": "Humanoid robot programming",
            "operatingSystem": "Linux", "description": h["desc"], "url": o, "inLanguage": code,
            "image": f"{gf.SITE}/{OG}", "screenshot": shots,
            "featureList": [a for a, _ in h["what"]] + [a for a, _ in h["funcs"]],
            "publisher": {"@type": "Organization", "name": "Abra Robotics", "url": f"{gf.SITE}/"}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(crumbs + [(NAME, o)], 1)]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in h["faq"]]}
    return [soft, bc, faq]


def alts() -> str:
    return gf.alternates(page_path, LANGS)


def it_page(css: str) -> str:
    code, h = "it", HS["it"]
    crumbs = [("Home", f"{gf.SITE}/"), ("Tecnologia", f"{gf.SITE}/tecnologia.html")]
    head, nav, footer = gf.it_chrome(h["title"], h["desc"], own(code), OG, json_ld(code, crumbs), css, alts=alts())
    btns = gf.buttons([(h["btn1"], gf.CAL, True), (h["btn2"], "../index.html?percorso=poc#contatti", False)])
    crumb_html = (f'<a href="../index.html">Home</a><span>/</span><a href="../tecnologia.html">{esc(h["crumb"])}</a>'
                  f'<span>/</span><b>{NAME}</b>')
    body = (hero(code, crumb_html, h["langs_label"], btns) + '</header>\n<main class="fc">\n' + sections(code, btns) + "</main>\n")
    return head + nav + body + footer


def lang_page(code: str, css: str) -> str:
    h, u = HS[code], gf.lang_d(code)["ui"]
    crumbs = [("Home", f"{gf.SITE}/en/index-en.html")] if code == "en" else [(u["home"], f"{gf.SITE}/{code}/")]
    head, body, footer = gf.lang_chrome(code, h["title"], h["desc"], own(code), OG, json_ld(code, crumbs), css, alts(), gen="genera_hs.py")
    assess = "assessment-en.html" if code == "en" else "../en/assessment-en.html"
    home = "index-en.html" if code == "en" else "./"
    btns = gf.buttons([(h["btn1"], gf.CAL, True), (h["btn2"], assess, False)])
    crumb_html = f'<a href="{home}">{esc(u["home"])}</a><span>/</span><b>{NAME}</b>'
    main = ('<main class="fc">\n<section class="fc-hero fc-langhero">\n' + hero(code, crumb_html, h["langs_label"], btns) + "</section>\n"
            + sections(code, btns) + "</main>\n")
    return head + body + main + footer


def main() -> None:
    css = hs_css()
    for code in LANGS:
        out = gf.ROOT / page_path(code)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(it_page(css) if code == "it" else lang_page(code, css), encoding="utf-8")
        print("scritta", page_path(code))


if __name__ == "__main__":
    main()
