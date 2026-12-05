#!/usr/bin/env python3
"""Pagina Abra Fleet Control (software di gestione flotta per quadrupedi Unitree) in tutte le lingue del sito.

- IT: tecnologia/fleet-control.html   (nav e footer v13 da tecnologia/humanoid-studio.html)
- EN: en/fleet-control-en.html        (nav e footer inglesi di genera_lingue.py)
- DE FR ES NL PL CS SV DA NO FI: <codice>/fleet-control.html (nav e footer di genera_lingue.py)
Testi e prezzi: scripts/fleet_testi.py (prezzi: EXTRA-FLEET-12M del listino Brain, scale personalizzate da 2.400 €).
Video: videos/software/abra-fleet-control.mp4 (in inglese, per tutte le lingue), poster in images/software/.
Grafica (dic 2026): stessa pagina in tutte le lingue, hero scura con l'A2, bande scure e chiare, griglie a filo.
Font solo Barlow (testo, SemiBold per i titoli) e Michroma (solo etichette brevi in maiuscolo).
Idempotente. Uso: python3 scripts/genera_fleet.py
"""
from __future__ import annotations

import html
import json
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fleet_testi import LANGS, NORM, PRICES, PT, STAIRS, T  # noqa: E402
from genera_hub_modelli import CAL, SITE  # noqa: E402
from genera_lingue import chrome, head as lang_head, money  # noqa: E402

VIDEO = "videos/software/abra-fleet-control.mp4"
POSTER = "images/software/abra-fleet-control-poster.jpg"
HERO_IMG = "images/official/unitree-a2-buio.webp"
UPLOAD = "2026-12-02T12:00:00+01:00"
DURATION = "PT2M27S"
HREFLANG = {"no": "nb"}
NAME = "Abra Fleet Control"

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&amp;family=Michroma&amp;display=swap" '
         'rel="stylesheet"/>')
PRECONNECT = '<link rel="preconnect" href="https://fonts.googleapis.com"/>\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>'

FLEET_CSS = """<style id="fleet-css">
html:root{--font:'Barlow',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;--sans:var(--font);--mono:var(--font)}
body{font-family:var(--font)}
.fc{--ink:#141a22;--muted:#5a6472;--line:#d9dee5;--navy:#0f1b2d;--dark:#090a0d;--gold:#f2c200;--grey:#f3f5f7;--soft:#b9c0ca;--hair:#262a31;
font-family:'Barlow',-apple-system,BlinkMacSystemFont,sans-serif;font-size:17px;line-height:1.6;color:var(--ink);-webkit-font-smoothing:antialiased}
.fc *,.fc *::before,.fc *::after{box-sizing:border-box}
.fc .fc-wrap{max-width:1180px;margin:0 auto;padding:0 40px}
.fc .fc-label{font-family:'Michroma',sans-serif;font-size:11px;font-weight:400;letter-spacing:.2em;text-transform:uppercase;line-height:1.7}
.fc p{margin:0 0 14px}
.fc :is(p,li,td){font-weight:400}
/* style.css forza text-transform:none !important dentro main/section: :not(#_) da' la specificita' per vincere */
.fc .fc-label:not(#_),.fc .fc-btn:not(#_),.fc .fc-table th:not(#_){text-transform:uppercase!important}
/* hero */
.fc-hero{position:relative;background:#090a0d url(../HERO_IMG) no-repeat calc(50% + 430px) 50%/auto 100%;color:#fff}
.fc-hero::before{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;
background:linear-gradient(0deg,#090a0d 0,rgba(9,10,13,0) 160px),linear-gradient(90deg,#090a0d calc(50% + 40px),rgba(9,10,13,.55) calc(50% + 230px),rgba(9,10,13,0) calc(50% + 420px))}
header.fc-hero.fc-ithero{height:auto;min-height:0;max-height:none;display:block;margin:0;border-radius:0;padding:92px 0 0;overflow:hidden}
:root[data-theme="light"] header.fc-hero.fc-ithero{height:auto;margin:0;border-radius:0}
header.fc-hero.fc-ithero::after{display:none}
section.fc-hero.fc-langhero{padding-top:113px}
.fc.fc-hero-in{position:relative;z-index:2;width:100%;color:#fff;padding:28px 0 96px}
.fc .fc-top{display:flex;justify-content:space-between;align-items:center;gap:12px 32px;flex-wrap:wrap;padding:0 0 18px;border-bottom:1px solid var(--hair);font-size:13.5px;color:#8a929e}
.fc .fc-crumbs{display:flex;align-items:center;gap:10px;white-space:nowrap}
.fc .fc-crumbs a{color:#8a929e;text-decoration:none}.fc .fc-crumbs a:hover{color:#fff}
.fc .fc-crumbs span{opacity:.45}.fc .fc-crumbs b{color:#d5dae1;font-weight:500}
.fc .fc-langs{display:flex;flex-wrap:wrap;gap:4px 16px;min-width:0}
.fc .fc-langs a{color:#8a929e;text-decoration:none;padding:2px 0;border-bottom:1px solid transparent;white-space:nowrap}
.fc .fc-langs a:hover{color:#fff}.fc .fc-langs a[aria-current]{color:#fff;border-bottom-color:var(--gold)}
.fc .fc-kicker{color:var(--gold);margin:84px 0 22px}
.fc-hero .fc .fc-h1,.fc .fc-h1{font-family:'Barlow',sans-serif;font-weight:600;font-size:clamp(38px,4.4vw,60px);line-height:1.04;letter-spacing:-.012em;margin:0 0 24px;max-width:700px;color:#fff;text-wrap:balance}
.fc-hero .fc .fc-lead,.fc .fc-lead{font-size:19px;line-height:1.55;color:var(--soft);max-width:600px;margin:0 0 30px}
.fc-hero .fc .fc-chip,.fc .fc-chip{display:inline-block;margin:0 0 34px;padding:11px 18px 11px 16px;border-left:3px solid var(--gold);background:rgba(255,255,255,.05);font-size:16px;font-weight:500;line-height:1.4;color:#fff;max-width:600px}
.fc .fc-btns{display:flex;flex-wrap:wrap;gap:12px}
.fc .fc-btn{display:inline-flex;align-items:center;gap:12px;font-family:'Barlow',sans-serif;font-weight:600;font-size:14px;letter-spacing:.09em;text-transform:uppercase;line-height:1.2;text-decoration:none;padding:15px 24px;border:1px solid transparent;border-radius:2px;transition:background .15s,border-color .15s,color .15s}
.fc .fc-btn::after{content:"\\2192";letter-spacing:0;font-weight:500}
.fc .fc-btn-gold{background:var(--gold);color:#090a0d}.fc .fc-btn-gold:hover{background:#ffd52e;color:#090a0d}
.fc .fc-btn-line{border-color:#4a5160;color:#fff;background:transparent}.fc .fc-btn-line:hover{border-color:#fff;color:#fff}
/* bande */
.fc .fc-band{padding:104px 0;background:#fff;color:var(--ink)}
.fc .fc-grey{background:var(--grey)}
.fc .fc-dark{background:var(--dark);color:#fff}
.fc .fc-band.fc-first{padding-top:8px}
.fc .fc-num{display:flex;align-items:center;gap:18px;color:var(--muted);margin:0 0 22px}
.fc .fc-num::after{content:"";flex:1;height:1px;background:var(--line)}
.fc .fc-dark .fc-num{color:#8a929e}.fc .fc-dark .fc-num::after{background:var(--hair)}
.fc .fc-head{max-width:820px;margin:0 0 48px}
.fc .fc-h2{font-family:'Barlow',sans-serif;font-weight:600;font-size:clamp(30px,3.2vw,44px);line-height:1.08;letter-spacing:-.008em;margin:0;color:inherit;text-wrap:balance}
.fc .fc-dark .fc-h2{color:#fff}
.fc .fc-intro{font-size:19px;line-height:1.55;color:#3a4350;margin:20px 0 0}
.fc .fc-dark .fc-intro{color:var(--soft)}
.fc .fc-text{font-size:17.5px;color:#3a4350;max-width:640px}
.fc .fc-small{font-size:14px;line-height:1.55;color:var(--muted);margin:14px 0 0}
.fc .fc-dark .fc-small{color:#8a929e}
/* video */
.fc .fc-video{border:1px solid var(--hair);background:#000;margin:0 0 22px}
.fc .fc-video video{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#000}
.fc .fc-vcap{max-width:860px}.fc .fc-vcap p{font-size:16px;color:var(--soft);margin:0}
.fc .fc-vcap .fc-small{font-size:14px;color:#8a929e;margin-top:10px}
/* digital twin: passi e scale */
.fc .fc-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 32px}
.fc .fc-steps li{position:relative;border-top:1px solid var(--line);padding:24px 0 0;margin:0}
.fc .fc-steps li::before{content:"";position:absolute;top:-2px;left:0;width:56px;height:3px;background:var(--gold)}
.fc .fc-steps .fc-label{display:block;color:var(--muted);margin:0 0 16px}
.fc .fc-steps strong{display:block;font-size:20px;font-weight:600;line-height:1.25;margin:0 0 10px}
.fc .fc-steps p{font-size:15.5px;line-height:1.6;color:#3a4350;margin:0}
.fc .fc-split{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:64px;margin:88px 0 0;padding:44px 0 0;border-top:2px solid var(--navy)}
.fc .fc-h3{font-family:'Barlow',sans-serif;font-weight:600;font-size:27px;line-height:1.15;margin:0 0 16px;color:inherit}
.fc .fc-split p{font-size:16.5px;color:#3a4350}
.fc .fc-split .fc-small{font-size:14px;color:var(--muted)}
.fc .fc-tablewrap{overflow-x:auto}
.fc .fc-table{width:100%;border-collapse:collapse;font-size:15.5px;margin:0}
.fc .fc-table th{font-family:'Michroma',sans-serif;font-weight:400;font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);text-align:left;padding:0 14px 14px 0;border-bottom:2px solid var(--navy);white-space:nowrap;background:none}
.fc .fc-table td{padding:14px 14px 14px 0;border-bottom:1px solid var(--line);vertical-align:middle;color:var(--ink);background:none}
.fc .fc-table td:first-child{font-weight:600;white-space:nowrap}
.fc .fc-table td:nth-child(3){font-variant-numeric:tabular-nums;white-space:nowrap}
.fc .fc-table td:last-child{font-weight:500}
.fc .fc-table td:last-child::before{content:"";display:inline-block;width:8px;height:8px;background:var(--gold);margin:0 10px 0 0;vertical-align:1px}
/* funzioni: griglia a filo */
.fc .fc-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line)}
.fc .fc-cell{background:#fff;padding:34px 32px 38px;margin:0}
.fc .fc-cell::before{content:"";display:block;width:10px;height:10px;background:var(--gold);margin:0 0 26px}
.fc .fc-cell h3{font-family:'Barlow',sans-serif;font-size:21px;font-weight:600;line-height:1.25;margin:0 0 12px;color:var(--ink)}
.fc .fc-cell p{font-size:15.5px;line-height:1.6;color:#3a4350;margin:0}
/* prezzi */
.fc .fc-prices{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-top:1px solid var(--hair);border-bottom:1px solid var(--hair)}
.fc .fc-price{padding:40px 48px 44px 0}
.fc .fc-price+.fc-price{padding-left:48px;border-left:1px solid var(--hair)}
.fc .fc-price .fc-label{display:block;color:var(--gold);margin:0 0 20px}
.fc .fc-price strong{display:block;font-size:clamp(28px,2.9vw,40px);font-weight:600;line-height:1.12;color:#fff;margin:0 0 16px}
.fc .fc-price strong span{color:var(--gold)}
.fc .fc-price p{font-size:16.5px;color:var(--soft);margin:0;max-width:460px}
/* dove lavora */
.fc .fc-cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}
.fc .fc-col{border-top:2px solid var(--navy);padding:24px 0 0}
.fc .fc-col h3{font-family:'Barlow',sans-serif;font-size:21px;font-weight:600;line-height:1.25;margin:0 0 12px;color:var(--ink)}
.fc .fc-col p{font-size:16px;color:#3a4350;margin:0}
/* robot compatibili + come si parte */
.fc .fc-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:72px}
.fc .fc-two .fc-head{margin-bottom:24px}
.fc .fc-links{display:grid;margin:28px 0 0;border-top:1px solid var(--line);max-width:640px}
.fc .fc-links a{display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-bottom:1px solid var(--line);color:var(--ink);font-weight:600;text-decoration:none}
.fc .fc-links a::after{content:"\\2192";color:var(--muted);font-weight:500}
.fc .fc-links a:hover{color:var(--navy)}.fc .fc-links a:hover::after{color:var(--ink)}
/* normativa */
.fc .fc-box{border-left:3px solid var(--navy);background:var(--grey);padding:32px 36px;max-width:920px}
.fc .fc-box p{font-size:16.5px;line-height:1.65;color:#2b333e}
.fc .fc-box p:last-child{margin:0}
/* domande */
.fc .fc-faq{border-top:2px solid var(--navy);max-width:960px}
.fc .fc-faq details{border-bottom:1px solid var(--line);margin:0;padding:0;background:none}
.fc .fc-faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:flex-start;gap:28px;padding:24px 0;font-size:19px;font-weight:600;line-height:1.35;color:var(--ink)}
.fc .fc-faq summary::-webkit-details-marker{display:none}
.fc .fc-faq summary::after{content:"+";flex:none;font-weight:400;font-size:28px;line-height:.9;color:var(--muted);transition:transform .2s}
.fc .fc-faq details[open] summary::after{transform:rotate(45deg)}
.fc .fc-faq details p{margin:0 0 26px;max-width:800px;font-size:16.5px;line-height:1.65;color:#3a4350}
/* invito finale */
.fc .fc-cta{background:var(--dark);color:#fff;padding:104px 0;border-top:1px solid var(--hair)}
.fc .fc-cta-in{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:64px;align-items:end}
.fc .fc-cta .fc-label{font-size:11px;color:var(--gold);margin:0 0 20px}
.fc .fc-cta .fc-h2{font-size:clamp(32px,3.8vw,52px);line-height:1.05}
.fc .fc-cta p{font-size:18px;color:var(--soft);margin:0 0 28px}
@media (max-width:1100px){
.fc .fc-steps{grid-template-columns:repeat(2,minmax(0,1fr));gap:44px 32px}
.fc .fc-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.fc .fc-split{grid-template-columns:1fr;gap:40px}
.fc-hero{background-position:calc(50% + 360px) 50%}
}
@media (max-width:860px){
.fc-hero{background-image:none}
.fc .fc-cols,.fc .fc-two,.fc .fc-cta-in{grid-template-columns:1fr;gap:44px}
.fc .fc-prices{grid-template-columns:1fr}
.fc .fc-price,.fc .fc-price+.fc-price{padding:32px 0;border-left:0}
.fc .fc-price+.fc-price{border-top:1px solid var(--hair)}
}
@media (max-width:640px){
.fc{font-size:16px}
.fc .fc-wrap{padding:0 20px}
.fc .fc-band,.fc .fc-cta{padding:68px 0}
.fc .fc-band.fc-first{padding-top:4px}
header.fc-hero.fc-ithero{padding-top:76px}
section.fc-hero.fc-langhero{padding-top:101px}
.fc.fc-hero-in{padding:16px 0 64px}
.fc .fc-top{flex-direction:column;align-items:flex-start;font-size:13px}
.fc .fc-langs{flex-wrap:nowrap;overflow-x:auto;max-width:100%;scrollbar-width:none;padding-bottom:2px}
.fc .fc-langs::-webkit-scrollbar{display:none}
.fc .fc-kicker{margin:48px 0 16px;font-size:10px}
.fc .fc-lead,.fc-hero .fc .fc-lead{font-size:17.5px}
.fc .fc-head{margin-bottom:36px}
.fc .fc-intro{font-size:17.5px}
.fc .fc-steps,.fc .fc-grid{grid-template-columns:1fr}
.fc .fc-steps{gap:36px}
.fc .fc-cell{padding:28px 24px 30px}
.fc .fc-split{margin-top:64px;padding-top:36px}
.fc .fc-table{font-size:14px}
.fc .fc-table td:last-child::before{display:none}
.fc .fc-box{padding:24px 22px}
.fc .fc-faq summary{font-size:17.5px;padding:20px 0}
.fc .fc-btns{flex-direction:column;align-items:stretch}
.fc .fc-btn{justify-content:center}
}
</style>""".replace("HERO_IMG", HERO_IMG)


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


PT_KEYS = ["price_h2", "fleet_t", "fleet_p", "fleet_d", "stairs_t", "stairs_p", "stairs_d", "note", "hero", "price_q"]


def pt(code: str) -> dict[str, str]:
    P = price_vals(code)
    return {k: fill(v, P) for k, v in zip(PT_KEYS, PT[code])}


def pt_html(code: str) -> dict[str, str]:
    """Come pt(), gia' in HTML, con le cifre in <span> (evidenziate in oro)."""
    P = {k: f"<span>{esc(v)}</span>" for k, v in price_vals(code).items()}
    return {k: fill(esc(v), P) for k, v in zip(PT_KEYS, PT[code])}


def faq_items(code: str) -> list[tuple[str, str]]:
    p = pt(code)
    a = f"{p['fleet_t']} {p['fleet_p']} ({p['fleet_d'].rstrip('.')}). {p['stairs_t']}: {p['stairs_p']}. {p['note']}"
    return T[code]["faq"] + [(p["price_q"], a), (NORM[code][4], NORM[code][5])]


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
    items = "".join(f'<a href="{rel(own, page_path(c))}" hreflang="{HREFLANG.get(c, c)}"{" aria-current=\"page\"" if c == code else ""}>{esc(n[c])}</a>'
                    for c in LANGS)
    return f'<nav class="fc-langs" aria-label="{esc(label)}">{items}</nav>'


# ---------- blocchi comuni (uguali in tutte le lingue) ----------

def buttons(items: list[tuple[str, str, bool]]) -> str:
    """[(testo, href, esterno)]: il primo pieno (oro), gli altri a filo."""
    out = []
    for i, (label, href, ext) in enumerate(items):
        x = ' target="_blank" rel="noopener noreferrer"' if ext else ""
        out.append(f'<a class="fc-btn {"fc-btn-gold" if i == 0 else "fc-btn-line"}" href="{href}"{x}>{esc(label)}</a>')
    return '<div class="fc-btns">' + "".join(out) + "</div>"


def hero_in(code: str, crumbs: str, langs_label: str, btns: str) -> str:
    t, p = T[code], pt(code)
    return (f'<div class="fc fc-hero-in"><div class="fc-wrap">\n'
            f'<div class="fc-top"><nav class="fc-crumbs" aria-label="Breadcrumb">{crumbs}</nav>{lang_bar(code, langs_label)}</div>\n'
            f'<p class="fc-label fc-kicker">{esc(t["label"])}</p>\n'
            f'<h1 class="fc-h1">{esc(t["h1"])}</h1>\n'
            f'<p class="fc-lead">{esc(t["lead"])}</p>\n'
            f'<p class="fc-chip">{esc(p["hero"])}</p>\n{btns}\n</div></div>\n')


def sec_head(n: int, h2: str, intro: str = "") -> str:
    i = f'<p class="fc-intro">{esc(intro)}</p>' if intro else ""
    return f'<div class="fc-num fc-label" aria-hidden="true">{n:02d}</div><div class="fc-head"><h2 class="fc-h2">{esc(h2)}</h2>{i}</div>'


def band(inner: str, tone: str = "", anchor: str = "", extra: str = "") -> str:
    a = f' id="{anchor}"' if anchor else ""
    cls = " ".join(x for x in ("fc-band", f"fc-{tone}" if tone else "", extra) if x)
    return f'<section class="{cls}"{a}><div class="fc-wrap">{inner}</div></section>\n'


def video_html(code: str) -> str:
    t = T[code]
    note = f'<p class="fc-small">{esc(t["vid_note"])}</p>' if t["vid_note"] else ""
    return (f'<div class="fc-video"><video controls playsinline preload="none" width="960" height="540" poster="../{POSTER}" '
            f'aria-label="{esc(t["video_name"])}"><source src="../{VIDEO}" type="video/mp4"></video></div>'
            f'<div class="fc-vcap"><p>{esc(t["video_p"])}</p>{note}</div>')


def twin_html(code: str) -> str:
    t = T[code]
    k = len(t["steps"])
    steps = "".join(f'<li><span class="fc-label">{i:02d} / {k:02d}</span><strong>{esc(a)}</strong><p>{esc(b)}</p></li>'
                    for i, (a, b) in enumerate(t["steps"], 1))
    head = "".join(f"<th>{esc(c)}</th>" for c in t["cols"])
    rows = "".join(f"<tr><td>{esc(n)}</td><td>{esc(t[s])}</td><td>{cm} cm</td><td>{esc(t['res'])}</td></tr>" for n, s, cm in STAIRS)
    return (f'<ol class="fc-steps">{steps}</ol>'
            f'<div class="fc-split"><div><h3 class="fc-h3">{esc(t["table_h3"])}</h3><p>{esc(t["stairs_opt"])}</p><p>{esc(t["wheels"])}</p></div>'
            f'<div><div class="fc-tablewrap"><table class="fc-table"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="fc-small">{esc(t["sim_note"])}</p></div></div>')


def grid_html(items: list[tuple[str, str]]) -> str:
    return '<div class="fc-grid">' + "".join(f'<article class="fc-cell"><h3>{esc(h)}</h3><p>{esc(p)}</p></article>' for h, p in items) + "</div>"


def cols_html(items: list[tuple[str, str]]) -> str:
    return '<div class="fc-cols">' + "".join(f'<article class="fc-col"><h3>{esc(h)}</h3><p>{esc(p)}</p></article>' for h, p in items) + "</div>"


def prices_html(code: str) -> str:
    p, ph = pt(code), pt_html(code)
    box = lambda a, b, c: f'<div class="fc-price"><span class="fc-label">{esc(a)}</span><strong>{b}</strong><p>{esc(c)}</p></div>'  # noqa: E731
    return (f'<div class="fc-prices">{box(p["fleet_t"], ph["fleet_p"], p["fleet_d"])}{box(p["stairs_t"], ph["stairs_p"], p["stairs_d"])}</div>'
            f'<p class="fc-small">{esc(p["note"])}</p>')


def faq_html(code: str) -> str:
    return '<div class="fc-faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq_items(code)) + "</div>"


def cta_html(code: str, btns: str, anchor: str = "") -> str:
    t = T[code]
    a = f' id="{anchor}"' if anchor else ""
    return (f'<section class="fc-cta"{a}><div class="fc-wrap fc-cta-in"><div><p class="fc-label">{esc(NAME)}</p><h2 class="fc-h2">{esc(t["cta_h2"])}</h2></div>'
            f'<div><p>{esc(t["cta_p"])}</p>{btns}</div></div></section>\n')


def sections(code: str, btns: str, faq_h2: str, ids: dict[str, str], related: str = "", faq_last: bool = True) -> str:
    """Corpo della pagina, uguale in tutte le lingue; cambiano solo ancore, link correlati e posizione delle domande."""
    t, p = T[code], pt(code)
    two = (f'<section class="fc-band fc-grey"><div class="fc-wrap fc-two">'
           f'<div>{sec_head(6, t["models_h2"])}<p class="fc-text">{esc(t["models"])}</p></div>'
           f'<div>{sec_head(7, t["start_h2"])}<p class="fc-text">{esc(t["start"])}</p>{related}</div></div></section>\n')
    norm = '<div class="fc-box">' + "".join(f"<p>{esc(x)}</p>" for x in NORM[code][1:4]) + "</div>"
    out = (band(sec_head(1, t["video_h2"]) + video_html(code), "dark", "video", "fc-first")
           + band(sec_head(2, t["stairs_h2"], t["stairs_lead"]) + twin_html(code), "", "digital-twin")
           + band(sec_head(3, t["what_h2"]) + grid_html(t["what"]), "grey", ids["what"])
           + band(sec_head(4, p["price_h2"]) + prices_html(code), "dark", ids["price"])
           + band(sec_head(5, t["where_h2"]) + cols_html(t["where"]))
           + two
           + band(sec_head(8, NORM[code][0]) + norm, "", ids["norm"]))
    faq = band(sec_head(9, faq_h2) + faq_html(code), "" if faq_last else "grey", ids.get("faq", ""))
    cta = cta_html(code, btns, ids.get("cta", ""))
    return out + (cta + faq if faq_last else faq + cta)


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


# ---------- IT: nav e footer v13 ----------

def it_page() -> str:
    code, t = "it", T["it"]
    own = f"{SITE}/{page_path('it')}"
    tpl = (ROOT / "tecnologia/humanoid-studio.html").read_text(encoding="utf-8")
    prefix = tpl[: tpl.index("<title>")]
    links = tpl[tpl.index('<link href="../favicon.ico"'): tpl.index('<script type="application/ld+json">')]
    links, n_font = re.subn(r'<link href="https://fonts\.googleapis\.com/css2\?family=Geist[^>]*>', FONTS, links, count=1)
    assert n_font == 1, "link ai font Geist non trovato nel modello"
    org = tpl[tpl.index('<script type="application/ld+json">'): tpl.index("</script>", tpl.index('<script type="application/ld+json">')) + 9]
    assert '"Organization"' in org, "il primo JSON-LD del modello non e' Organization"
    nav = tpl[tpl.index("<body>"): tpl.index('<div class="hero-inner">')]
    nav, n_media = re.subn(r'\n?[ \t]*<div class="page-media"[^>]*></div>', "", nav, count=1)
    nav, n_hdr = re.subn(r'<header class="hero page-hero force-dark">', '<header class="hero page-hero force-dark fc-hero fc-ithero">', nav, count=1)
    assert n_media == 1 and n_hdr == 1, "header del modello cambiato: controllare it_page()"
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
    btns = buttons([(t["btn1"], CAL, True), (t["btn2"], "../index.html?percorso=poc#contatti", False)])
    crumb_html = (f'<a href="../index.html">Home</a><span>/</span><a href="../tecnologia.html">{esc(t["crumb"])}</a>'
                  f'<span>/</span><b>Fleet Control</b>')
    related = '<div class="fc-links">' + "".join(f'<a href="{h}">{esc(n)}</a>' for h, n in t["related"]) + "</div>"
    ids = {"what": "funzioni", "price": "prezzi", "norm": "normativa"}
    body = (hero_in(code, crumb_html, t["langs_label"], btns) + "</header>\n<main class=\"fc\">\n"
            + sections(code, btns, "Domande frequenti", ids, related, faq_last=False) + "</main>\n")
    return head + nav + body + footer


# ---------- EN e altre lingue: nav e footer di genera_lingue.py ----------

EN_D = {"code": "en", "html_lang": "en", "og_locale": "en_GB", "name": "English",
        "ui": {"languages": "Languages", "faq": "Frequently asked questions", "btn_assess": "Contact the team", "btn_call": "Book a call", "home": "Home"}}


def lang_page(code: str) -> str:
    d = EN_D if code == "en" else lang_data(code)
    u, t = d["ui"], T[code]
    own = f"{SITE}/{page_path(code)}"
    crumbs = [("Home", f"{SITE}/en/index-en.html")] if code == "en" else [(u["home"], f"{SITE}/{code}/")]
    head = lang_head(d, t["title"], t["desc"], own, alternates(), POSTER, json_ld(code, crumbs))
    head, n_pre = re.subn(r'<link rel="preload" href="/fonts/satoshi-\d+\.woff2"[^>]*>\n', "", head)
    assert n_pre == 2, "preload Satoshi cambiati in genera_lingue.head()"
    css_link = '<link href="../style.css" rel="stylesheet"/>'
    assert css_link in head, "link a style.css cambiato in genera_lingue.head()"
    head = head.replace(css_link, PRECONNECT + "\n" + FONTS + "\n" + css_link, 1).replace("</head>", FLEET_CSS + "\n</head>", 1)
    _, _, body, footer = chrome(d)
    assess = "assessment-en.html" if code == "en" else "../en/assessment-en.html"
    home = "index-en.html" if code == "en" else "./"
    btns = buttons([(u["btn_assess"], assess, False), (u["btn_call"], CAL, True)])
    crumb_html = f'<a href="{home}">{esc(u["home"])}</a><span>/</span><b>Fleet Control</b>'
    ids = {"what": "features", "price": "pricing", "norm": "safety", "faq": "faq", "cta": "quote"}
    main = ('<main class="fc">\n<section class="fc-hero fc-langhero">\n' + hero_in(code, crumb_html, u["languages"], btns) + "</section>\n"
            + sections(code, btns, u["faq"], ids) + "</main>\n")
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
