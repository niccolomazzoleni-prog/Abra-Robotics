#!/usr/bin/env python3
"""Pagina Abra Fleet Control (software di gestione flotta per quadrupedi Unitree) in tutte le lingue del sito.

- IT: tecnologia/fleet-control.html   (layout v13, chrome da tecnologia/humanoid-studio.html)
- EN: en/fleet-control-en.html        (chrome inglese di genera_lingue.py)
- DE FR ES NL PL CS SV DA NO FI: <codice>/fleet-control.html (chrome di genera_lingue.py)
Testi e prezzi: scripts/fleet_testi.py (prezzi: EXTRA-FLEET-12M del listino Brain, scale personalizzate da 2.400 €).
Video: videos/software/abra-fleet-control.mp4 (voce e didascalie in italiano), poster in images/software/.
Idempotente. Uso: python3 scripts/genera_fleet.py
"""
from __future__ import annotations

import html
import json
import posixpath
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fleet_testi import LANGS, NORM, PRICES, PT, STAIRS, T  # noqa: E402
from genera_hub_modelli import CAL, SITE  # noqa: E402
from genera_lingue import chrome, head as lang_head, money, section  # noqa: E402

VIDEO = "videos/software/abra-fleet-control.mp4"
POSTER = "images/software/abra-fleet-control-poster.jpg"
HERO_IMG = "images/official/unitree-a2-buio.webp"
UPLOAD = "2026-12-02T12:00:00+01:00"
DURATION = "PT2M27S"
HREFLANG = {"no": "nb"}
NAME = "Abra Fleet Control"

FLEET_CSS = """<style id="fleet-css">
.fc-langs{font-size:.85rem;margin:0 0 14px;opacity:.85}.fc-langs a{color:inherit}.fc-langs a[aria-current]{font-weight:700;text-decoration:none}
.fc-chip{display:inline-block;margin:14px 0 4px;padding:8px 16px;border:1px solid #f2c200;border-radius:999px;font-size:.95rem;font-weight:600}
.fc-video{max-width:960px;margin:18px 0}.fc-video video{width:100%;height:auto;border-radius:14px;background:#000;display:block}
.fc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin-top:18px}
.fc-card,.fc-steps li,.fc-price{border:1px solid rgba(128,128,128,.35);border-radius:14px;padding:18px 20px}
.fc-card h3{margin:0 0 8px;font-size:1.05rem}.fc-card p{margin:0;line-height:1.55}
.fc-steps{counter-reset:fc;list-style:none;padding:0;margin:18px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.fc-steps li{counter-increment:fc;line-height:1.55}
.fc-steps li::before{content:counter(fc);display:flex;width:28px;height:28px;border-radius:50%;background:#f2c200;color:#111;font-weight:700;align-items:center;justify-content:center;margin-bottom:10px}
.fc-steps strong{display:block;margin-bottom:6px}
.fc-wrap{overflow-x:auto}.fc-table{width:100%;border-collapse:collapse;margin-top:8px}
.fc-table th,.fc-table td{text-align:left;padding:10px 12px;border-bottom:1px solid rgba(128,128,128,.3)}.fc-table td:last-child{font-weight:600}
.fc-prices{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin-top:18px}
.fc-price-t{display:block;font-size:.9rem;opacity:.75}.fc-price strong{display:block;font-size:1.5rem;margin:6px 0 8px}.fc-price p{margin:0;line-height:1.5}
.fc-note{font-size:.85rem;opacity:.75;margin-top:10px}
.fc-sec h3{margin-top:26px}
</style>"""


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def page_path(code: str) -> str:
    if code == "it":
        return "tecnologia/fleet-control.html"
    if code == "en":
        return "en/fleet-control-en.html"
    return f"{code}/fleet-control.html"


def rel(src: str, target: str) -> str:
    return posixpath.relpath(target, posixpath.dirname(src))


def lang_data(code: str) -> dict:
    d = json.loads((ROOT / "data" / "lingue" / f"{code}.json").read_text(encoding="utf-8"))
    d["code"] = code
    return d


def fmt(code: str, x: float) -> str:
    if code == "it":
        return f"{x:,.0f}".replace(",", ".") + " €"
    if code == "en":
        return f"€{x:,.0f}"
    return money(x, lang_data(code))


def price_vals(code: str) -> dict[str, str]:
    return {"m": fmt(code, PRICES["fleet_m"]), "y": fmt(code, PRICES["fleet_y"]), "s": fmt(code, PRICES["stairs"])}


def fill(s: str, P: dict[str, str]) -> str:
    for k, v in P.items():
        s = s.replace("{" + k + "}", v)
    return s


def pt(code: str) -> dict[str, str]:
    keys = ["price_h2", "fleet_t", "fleet_p", "fleet_d", "stairs_t", "stairs_p", "stairs_d", "note", "hero", "price_q"]
    P = price_vals(code)
    return {k: fill(v, P) for k, v in zip(keys, PT[code])}


def faq_items(code: str) -> list[tuple[str, str]]:
    p = pt(code)
    a = f"{p['fleet_t']} {p['fleet_p']} ({p['fleet_d'].rstrip('.')}). {p['stairs_t']}: {p['stairs_p']}. {p['note']}"
    return T[code]["faq"] + [(p["price_q"], a), (NORM[code][4], NORM[code][5])]


def norm_html(code: str, cls: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return "".join(f"<p{c}>{esc(x)}</p>" for x in NORM[code][1:4])


def names() -> dict[str, str]:
    out = {"it": "Italiano", "en": "English"}
    for c in LANGS:
        if c not in out:
            out[c] = lang_data(c)["name"]
    return out


def alternates() -> str:
    rows = [(HREFLANG.get(c, c), f"{SITE}/{page_path(c)}") for c in LANGS] + [("x-default", f"{SITE}/{page_path('it')}")]
    return "\n".join(f'<link rel="alternate" hreflang="{h}" href="{u}"/>' for h, u in rows)


def lang_bar(code: str, label: str) -> str:
    n, own = names(), page_path(code)
    items = [f'<a href="{rel(own, page_path(c))}" hreflang="{HREFLANG.get(c, c)}"{" aria-current=\"page\"" if c == code else ""}>{esc(n[c])}</a>'
             for c in LANGS]
    return f'<nav class="fc-langs" aria-label="{esc(label)}">{" · ".join(items)}</nav>'


# ---------- blocchi comuni ----------

def video_html(code: str) -> str:
    t = T[code]
    note = f'<p class="fc-note">{esc(t["vid_note"])}</p>' if t["vid_note"] else ""
    return (f'<div class="fc-video"><video controls playsinline preload="none" width="960" height="540" poster="../{POSTER}" '
            f'aria-label="{esc(t["video_name"])}"><source src="../{VIDEO}" type="video/mp4"></video></div>'
            f'<p>{esc(t["video_p"])}</p>{note}')


def cards(items: list[tuple[str, str]]) -> str:
    return '<div class="fc-grid">' + "".join(f'<article class="fc-card"><h3>{esc(h)}</h3><p>{esc(p)}</p></article>' for h, p in items) + "</div>"


def stairs_html(code: str) -> str:
    t = T[code]
    steps = '<ol class="fc-steps">' + "".join(f"<li><strong>{esc(a)}</strong>{esc(b)}</li>" for a, b in t["steps"]) + "</ol>"
    head = "".join(f"<th>{esc(c)}</th>" for c in t["cols"])
    rows = "".join(f"<tr><td>{esc(n)}</td><td>{esc(t[k])}</td><td>{cm} cm</td><td>{esc(t['res'])}</td></tr>" for n, k, cm in STAIRS)
    return (f'<p>{esc(t["stairs_lead"])}</p>{steps}<h3>{esc(t["table_h3"])}</h3><p>{esc(t["stairs_opt"])}</p>'
            f'<div class="fc-wrap"><table class="fc-table"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p>{esc(t["wheels"])}</p><p class="fc-note">{esc(t["sim_note"])}</p>')


def prices_html(code: str) -> str:
    p = pt(code)
    box = lambda a, b, c: f'<div class="fc-price"><span class="fc-price-t">{esc(a)}</span><strong>{esc(b)}</strong><p>{esc(c)}</p></div>'  # noqa: E731
    return (f'<div class="fc-prices">{box(p["fleet_t"], p["fleet_p"], p["fleet_d"])}{box(p["stairs_t"], p["stairs_p"], p["stairs_d"])}</div>'
            f'<p class="fc-note">{esc(p["note"])}</p>')


def json_ld(code: str, crumbs: list[tuple[str, str]]) -> list[dict]:
    t, own = T[code], f"{SITE}/{page_path(code)}"
    p = pt(code)
    soft = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": NAME, "applicationCategory": "BusinessApplication",
            "applicationSubCategory": "Robot fleet management", "operatingSystem": "Linux", "description": t["desc"], "url": own,
            "inLanguage": code, "image": f"{SITE}/{POSTER}",
            "publisher": {"@type": "Organization", "name": "Abra Robotics", "url": f"{SITE}/"},
            "offers": {"@type": "Offer", "url": own, "price": f"{PRICES['fleet_y']:.2f}", "priceCurrency": "EUR", "description": p["fleet_d"],
                       "priceSpecification": {"@type": "UnitPriceSpecification", "price": f"{PRICES['fleet_y']:.2f}", "priceCurrency": "EUR",
                                              "unitCode": "ANN", "valueAddedTaxIncluded": False}}}
    video = {"@context": "https://schema.org", "@type": "VideoObject", "name": t["video_name"], "description": t["video_p"],
             "thumbnailUrl": [f"{SITE}/{POSTER}"], "uploadDate": UPLOAD, "duration": DURATION, "contentUrl": f"{SITE}/{VIDEO}", "inLanguage": "en"}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(crumbs + [(NAME, own)], 1)]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items(code)]}
    return [soft, video, bc, faq]


def ld_tags(lds: list[dict]) -> str:
    return "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)


# ---------- IT: layout v13 ----------

def it_page() -> str:
    code, t = "it", T["it"]
    own_rel, own = page_path("it"), f"{SITE}/{page_path('it')}"
    tpl = (ROOT / "tecnologia/humanoid-studio.html").read_text(encoding="utf-8")
    prefix = tpl[: tpl.index("<title>")]
    links = tpl[tpl.index('<link href="../favicon.ico"'): tpl.index('<script type="application/ld+json">')]
    org = tpl[tpl.index('<script type="application/ld+json">'): tpl.index("</script>", tpl.index('<script type="application/ld+json">')) + 9]
    assert '"Organization"' in org, "il primo JSON-LD del modello non e' Organization"
    nav = tpl[tpl.index("<body>"): tpl.index('<div class="hero-inner">')]
    nav = nav.replace(nav[nav.index("background-image:url(") + 21: nav.index(")", nav.index("background-image:url("))], "../" + HERO_IMG, 1)
    footer = tpl[tpl.index('<footer class="site-foot'):]
    meta = f"""<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}"/>
<meta name="robots" content="index, follow, max-image-preview:large"/>
<link rel="canonical" href="{own}"/>
{alternates()}
<meta property="og:type" content="website"/>
<meta property="og:title" content="{esc(t['title'])}"/>
<meta property="og:description" content="{esc(t['desc'])}"/>
<meta property="og:url" content="{own}"/>
<meta property="og:image" content="{SITE}/{POSTER}"/>
<meta property="og:locale" content="it_IT"/>
<meta property="og:site_name" content="Abra Robotics"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="{esc(t['title'])}"/>
<meta name="twitter:description" content="{esc(t['desc'])}"/>
<meta name="twitter:image" content="{SITE}/{POSTER}"/>
"""
    crumbs = [("Home", f"{SITE}/"), ("Tecnologia", f"{SITE}/tecnologia.html")]
    head = prefix + meta + links + org + "\n" + ld_tags(json_ld(code, crumbs)) + "\n" + FLEET_CSS + "\n</head>\n"
    p = pt(code)
    arrow = '<svg><use href="#i-arrow"/></svg>'
    btns = (f'<div class="btn-group"><a class="btn btn-light" href="{CAL}" target="_blank" rel="noopener noreferrer">{esc(t["btn1"])} {arrow}</a>'
            f'<a class="btn btn-ghost" href="../index.html?percorso=poc#contatti">{esc(t["btn2"])} {arrow}</a></div>')

    def sec(h2: str, inner: str, light: bool = False, anchor: str = "") -> str:
        a = f' id="{anchor}"' if anchor else ""
        return f'<section class="page-sec fc-sec{" sec-light" if light else ""}"{a}><div class="wrap"><h2 class="h2 reveal">{esc(h2)}</h2>{inner}</div></section>\n'

    faq = "".join(f'<details class="faq-item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq_items(code))
    related = "".join(f'<a href="{h}">{esc(n)}</a>' for h, n in t["related"])
    body = f"""  <div class="hero-inner"><div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../tecnologia.html">{esc(t['crumb'])}</a><span>/</span><b>Fleet Control</b></nav>
    {lang_bar(code, t['langs_label'])}
    <h1>{esc(t['h1'])}</h1>
    <p class="sub">{esc(t['lead'])}</p>
    <p class="fc-chip">{esc(p['hero'])}</p>
    {btns}
  </div></div>
</header>
<main>
{sec(t['video_h2'], video_html(code), True, 'video')}{sec(t['stairs_h2'], stairs_html(code), False, 'digital-twin')}{sec(t['what_h2'], cards(t['what']), True, 'funzioni')}{sec(p['price_h2'], prices_html(code), False, 'prezzi')}{sec(t['where_h2'], cards(t['where']), True)}{sec(t['models_h2'], '<p class="lead">' + esc(t['models']) + '</p>')}{sec(t['start_h2'], '<p class="lead">' + esc(t['start']) + '</p><div class="related reveal">' + related + '</div>', True)}{sec(NORM[code][0], norm_html(code), False, 'normativa')}<section class="page-sec"><div class="wrap"><h2 class="h2 reveal">Domande frequenti</h2><div class="faq-list page-faq reveal">{faq}</div></div></section>
<section class="page-sec"><div class="wrap"><div class="cta-band reveal force-dark">
<div><h2>{esc(t['cta_h2'])}</h2><p>{esc(t['cta_p'])}</p></div>
{btns}
</div></div></section>
</main>
"""
    return head + nav + body + footer


# ---------- EN e altre lingue: chrome di genera_lingue.py ----------

EN_D = {"code": "en", "html_lang": "en", "og_locale": "en_GB", "name": "English",
        "ui": {"languages": "Languages", "faq": "Frequently asked questions", "btn_assess": "Contact the team", "btn_call": "Book a call", "home": "Home"}}


def lang_page(code: str) -> str:
    d = EN_D if code == "en" else lang_data(code)
    u, t, p = d["ui"], T[code], pt(code)
    own = f"{SITE}/{page_path(code)}"
    crumbs = [("Home", f"{SITE}/en/index-en.html")] if code == "en" else [(u["home"], f"{SITE}/{code}/")]
    head = lang_head(d, t["title"], t["desc"], own, alternates(), POSTER, json_ld(code, crumbs))
    head = head.replace("</head>", FLEET_CSS + "\n</head>", 1)
    _, _, body, footer = chrome(d)
    assess = "assessment-en.html" if code == "en" else "../en/assessment-en.html"
    home = "index-en.html" if code == "en" else "./"
    btns = (f'<p style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px"><a class="btn btn-primary" href="{assess}">{esc(u["btn_assess"])}</a>'
            f'<a class="btn btn-secondary" href="{CAL}" target="_blank" rel="noopener noreferrer">{esc(u["btn_call"])}</a></p>')
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq_items(code))
    main = f"""<!-- HERO -->
<section class="collection-hero">
<div class="container">
{lang_bar(code, u['languages'])}
<p class="label"><a href="{home}" style="color:inherit">{esc(u['home'])}</a> · {esc(t['label'])}</p>
<h1>{esc(t['h1'])}</h1>
<p class="lead">{esc(t['lead'])}</p>
<p class="fc-chip">{esc(p['hero'])}</p>
{btns}
</div>
</section>
{section(t['video_h2'], video_html(code), 'video')}{section(t['stairs_h2'], stairs_html(code), 'digital-twin')}{section(t['what_h2'], cards(t['what']), 'features')}{section(p['price_h2'], prices_html(code), 'pricing')}{section(t['where_h2'], cards(t['where']))}{section(t['models_h2'], '<p>' + esc(t['models']) + '</p>')}{section(t['start_h2'], '<p>' + esc(t['start']) + '</p>')}{section(NORM[code][0], norm_html(code), 'safety')}<section class="section section-cta" id="quote"><div class="container" style="text-align:center">
<h2>{esc(t['cta_h2'])}</h2>
<p>{esc(t['cta_p'])}</p>
{btns.replace('flex-wrap:wrap', 'flex-wrap:wrap;justify-content:center')}
</div></section>
<section class="section hm-faq" id="faq"><div class="container"><h2>{esc(u['faq'])}</h2>{faq}</div></section>
"""
    return ("<!-- generato da scripts/genera_fleet.py -->\n" + head + body + main + footer
            + '\n<script defer src="../script.js"></script>\n</body>\n</html>\n')


def main() -> None:
    for code in LANGS:
        out = ROOT / page_path(code)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(it_page() if code == "it" else lang_page(code), encoding="utf-8")
        print("scritta", page_path(code))


if __name__ == "__main__":
    main()
