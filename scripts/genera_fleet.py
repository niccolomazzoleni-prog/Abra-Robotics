#!/usr/bin/env python3
"""Pagina Abra Fleet Control (software di gestione flotta per quadrupedi Unitree) in tutte le lingue del sito.

- IT: tecnologia/fleet-control.html   (nav e footer v13 da tecnologia/cell-simulator.html)
- EN: en/fleet-control-en.html        (nav e footer inglesi di genera_lingue.py)
- DE FR ES NL PL CS SV DA NO FI: <codice>/fleet-control.html (nav e footer di genera_lingue.py)
Testi e prezzi: scripts/fleet_testi.py (prezzi: EXTRA-FLEET-12M del listino Brain, scale personalizzate da 2.400 €).
Console, moduli, demo e calcolo del canone (dic 2026): scripts/software_testi.py (FX); immagini in images/software/fleet/,
registrazioni della console in videos/software/fleet-console-*.mp4. Schede, selettore e calcolo: prodotti-software.js;
la demo si apre con demo-modal.js. Le funzioni di pagina (it_chrome, lang_chrome, schede, demo) servono anche a genera_hs.py.
Video: videos/software/abra-fleet-control.mp4 (in inglese, per tutte le lingue), poster in images/software/.
Grafica (dic 2026): stessa pagina in tutte le lingue, hero scura con l'A2, bande scure e chiare, griglie a filo.
Caratteri del sito, come in home (Gio, 15/12/2026): Geist per testo e titoli, Geist Mono per il codice, da fonts/geist.css.
Etichette brevi in maiuscolo spaziato, in Geist.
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
from software_testi import FX, UI  # noqa: E402
from genera_hub_modelli import CAL, SITE  # noqa: E402
from genera_lingue import chrome, head as lang_head, money  # noqa: E402

VIDEO = "videos/software/abra-fleet-control.mp4"
POSTER = "images/software/abra-fleet-control-poster.jpg"
HERO_IMG = "images/official/unitree-a2-buio.webp"
UPLOAD = "2026-12-02T12:00:00+01:00"
DURATION = "PT2M27S"
HREFLANG = {"no": "nb"}
NAME = "Abra Fleet Control"
IT_TEMPLATE = "tecnologia/cell-simulator.html"   # nav e footer v13 delle pagine IT (humanoid-studio.html ora e' generata)

FONTS = ('<link href="../fonts/geist.css" rel="stylesheet"/>\n'
         '<link rel="preload" href="../fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin/>')

CSS_BASE = """<style id="fleet-css">
html:root{--font:'Geist',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;--sans:var(--font);--mono:'Geist Mono',ui-monospace,SFMono-Regular,Menlo,monospace}
body{font-family:var(--font)}
.consent-banner,.consent-banner *{font-family:var(--font)!important}   /* consent.js imposta Satoshi */
.fc{--ink:#141a22;--muted:#5a6472;--line:#d9dee5;--navy:#0f1b2d;--dark:#090a0d;--gold:#f2c200;--grey:#f3f5f7;--soft:#b9c0ca;--hair:#262a31;
font-family:'Geist',-apple-system,BlinkMacSystemFont,sans-serif;font-size:17px;line-height:1.6;color:var(--ink);-webkit-font-smoothing:antialiased}
.fc *,.fc *::before,.fc *::after{box-sizing:border-box}
.fc .fc-wrap{max-width:1180px;margin:0 auto;padding:0 40px}
.fc .fc-label{font-family:'Geist',sans-serif;font-size:12px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;line-height:1.7}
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
.fc-hero .fc .fc-h1,.fc .fc-h1{font-family:'Geist',sans-serif;font-weight:600;font-size:clamp(38px,4.4vw,60px);line-height:1.04;letter-spacing:-.012em;margin:0 0 24px;max-width:700px;color:#fff;text-wrap:balance}
.fc-hero .fc .fc-lead,.fc .fc-lead{font-size:19px;line-height:1.55;color:var(--soft);max-width:600px;margin:0 0 30px}
.fc-hero .fc .fc-chip,.fc .fc-chip{display:inline-block;margin:0 0 34px;padding:11px 18px 11px 16px;border-left:3px solid var(--gold);background:rgba(255,255,255,.05);font-size:16px;font-weight:500;line-height:1.4;color:#fff;max-width:600px}
.fc .fc-btns{display:flex;flex-wrap:wrap;gap:12px}
.fc .fc-btn{display:inline-flex;align-items:center;gap:12px;font-family:'Geist',sans-serif;font-weight:600;font-size:14px;letter-spacing:.09em;text-transform:uppercase;line-height:1.2;text-decoration:none;padding:15px 24px;border:1px solid transparent;border-radius:2px;transition:background .15s,border-color .15s,color .15s}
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
.fc .fc-h2{font-family:'Geist',sans-serif;font-weight:600;font-size:clamp(30px,3.2vw,44px);line-height:1.08;letter-spacing:-.008em;margin:0;color:inherit;text-wrap:balance}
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
.fc .fc-h3{font-family:'Geist',sans-serif;font-weight:600;font-size:27px;line-height:1.15;margin:0 0 16px;color:inherit}
.fc .fc-split p{font-size:16.5px;color:#3a4350}
.fc .fc-split .fc-small{font-size:14px;color:var(--muted)}
.fc .fc-tablewrap{overflow-x:auto}
.fc .fc-table{width:100%;border-collapse:collapse;font-size:15.5px;margin:0}
.fc .fc-table th{font-family:'Geist',sans-serif;font-weight:500;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);text-align:left;padding:0 14px 14px 0;border-bottom:2px solid var(--navy);white-space:nowrap;background:none}
.fc .fc-table td{padding:14px 14px 14px 0;border-bottom:1px solid var(--line);vertical-align:middle;color:var(--ink);background:none}
.fc .fc-table td:first-child{font-weight:600;white-space:nowrap}
.fc .fc-table td:nth-child(3){font-variant-numeric:tabular-nums;white-space:nowrap}
.fc .fc-table td:last-child{font-weight:500}
.fc .fc-table td:last-child::before{content:"";display:inline-block;width:8px;height:8px;background:var(--gold);margin:0 10px 0 0;vertical-align:1px}
/* funzioni: griglia a filo */
.fc .fc-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line)}
.fc .fc-cell{background:#fff;padding:34px 32px 38px;margin:0}
.fc .fc-cell::before{content:"";display:block;width:10px;height:10px;background:var(--gold);margin:0 0 26px}
.fc .fc-cell h3{font-family:'Geist',sans-serif;font-size:21px;font-weight:600;line-height:1.25;margin:0 0 12px;color:var(--ink)}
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
.fc .fc-col h3{font-family:'Geist',sans-serif;font-size:21px;font-weight:600;line-height:1.25;margin:0 0 12px;color:var(--ink)}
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
.fc .fc-cta .fc-label{font-size:12px;color:var(--gold);margin:0 0 20px}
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
.fc .fc-kicker{margin:48px 0 16px;font-size:11px}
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
</style>"""

# Componenti interattivi (schede, selettore dei robot, demo, calcolo del canone, codice): JS in prodotti-software.js
PS_CSS = """/* schede: console, schermate, selettore dei robot */
.fc .ps-tablist{display:flex;gap:0 4px;border-bottom:1px solid var(--line);margin:0 0 32px;overflow-x:auto;scrollbar-width:none}
.fc .ps-tablist::-webkit-scrollbar{display:none}
.fc .ps-tab{flex:none;appearance:none;-webkit-appearance:none;background:none;border:0;border-bottom:2px solid transparent;border-radius:0;margin:0 0 -1px;padding:12px 16px 14px;font-family:inherit;font-size:16px;font-weight:600;line-height:1.3;color:var(--muted);cursor:pointer;text-align:left;letter-spacing:0;text-transform:none}
.fc .ps-tab:hover{color:var(--ink)}
.fc .ps-tab[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--gold)}
.fc .ps-tab:focus-visible{outline:2px solid var(--gold);outline-offset:-2px}
.fc .ps-tab small{display:block;font-size:13.5px;font-weight:400;color:var(--muted);margin-top:2px}
.fc .ps-panel{display:grid;grid-template-columns:minmax(0,8fr) minmax(0,4fr);gap:44px;align-items:start}
.fc .ps-panel[hidden]{display:none}
.fc .ps-media{margin:0;border:1px solid var(--line);background:#0b0d11;overflow:hidden;aspect-ratio:var(--ps-ar,16/10)}
.fc .ps-media img,.fc .ps-media video{display:block;width:100%;height:100%;object-fit:contain}
.fc .ps-cap h3{font-family:inherit;font-size:22px;font-weight:600;line-height:1.25;margin:4px 0 12px;color:inherit}
.fc .ps-cap p{font-size:16px;line-height:1.6;color:#3a4350;margin:0 0 16px}
.fc .ps-more{display:inline-flex;align-items:center;gap:8px;font-weight:600;color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line);padding:0 0 2px}
.fc .ps-more::after{content:"\\2192"}
.fc .ps-more:hover{border-color:var(--ink)}
.fc .ps-soon{display:inline-block;font-size:12.5px;font-weight:600;line-height:1.4;color:var(--ink);background:var(--grey);border:1px solid var(--line);padding:2px 8px;margin:0 0 0 10px;vertical-align:3px}
.fc .fc-dark .ps-tablist{border-color:var(--hair)}
.fc .fc-dark .ps-tab{color:#8a929e}.fc .fc-dark .ps-tab:hover,.fc .fc-dark .ps-tab[aria-selected="true"]{color:#fff}
.fc .fc-dark .ps-media{border-color:var(--hair)}
.fc .fc-dark .ps-cap p{color:var(--soft)}
.fc .ps-side{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:48px;align-items:start}
.fc .ps-side .ps-tablist{flex-direction:column;border-bottom:0;border-left:1px solid var(--line);margin:0;overflow:visible;gap:0}
.fc .ps-side .ps-tab{border-bottom:0;border-left:2px solid transparent;margin:0 0 0 -1px;padding:14px 18px}
.fc .ps-side .ps-tab[aria-selected="true"]{border-left-color:var(--gold);background:var(--grey)}
.fc .ps-side .ps-panel{grid-template-columns:minmax(0,5fr) minmax(0,4fr);gap:40px}
.fc .ps-side .ps-media{background:#fff}
.fc .ps-stack .ps-panel{grid-template-columns:1fr;gap:24px}
.fc .ps-stack .ps-media{background:#eef0f3}
.fc .ps-note{font-size:14px;line-height:1.55;color:var(--muted);margin:22px 0 0}
.fc .fc-dark .ps-note{color:#8a929e}
/* demo nel browser */
.fc .ps-demo{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:56px;align-items:center}
.fc .ps-shot{position:relative;display:block;border:1px solid var(--hair);overflow:hidden;background:#000}
.fc .ps-shot img{display:block;width:100%;height:auto;transition:transform .4s ease,opacity .2s}
.fc .ps-shot:hover img{transform:scale(1.02);opacity:.88}
.fc .ps-play{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:var(--gold);color:#090a0d;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.4)}
.fc .ps-play svg{width:28px;height:28px;margin-left:4px}
.fc .ps-demo .fc-h2{margin:0 0 18px}
.fc .ps-demo .fc-intro{margin:0 0 28px}
/* calcolo del canone */
.fc .ps-calc{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:24px 48px;align-items:center;margin:40px 0 0;padding:32px 0 0;border-top:1px solid var(--hair)}
.fc .ps-calc h3{font-family:inherit;font-size:21px;font-weight:600;line-height:1.25;margin:0 0 14px;color:#fff}
.fc .ps-calc label{display:flex;justify-content:space-between;font-size:15px;color:var(--soft);margin:0 0 10px}
.fc .ps-calc label b{color:#fff;font-weight:600;font-size:18px}
.fc .ps-calc input[type=range]{width:100%;margin:0;accent-color:var(--gold);cursor:pointer}
.fc .ps-calc output{display:block;font-size:clamp(26px,2.6vw,36px);font-weight:600;line-height:1.15;color:#fff}
.fc .ps-calc output span{color:var(--gold)}
.fc .ps-calc .ps-y{font-size:16px;color:var(--soft);margin:8px 0 0}
/* codice */
.fc .ps-code{position:relative;border:1px solid var(--hair);background:#0b0d11;margin:0}
.fc .ps-code pre{margin:0;padding:28px 26px 26px;overflow-x:auto;font:14.5px/1.7 'Geist Mono',ui-monospace,Menlo,Consolas,monospace;color:#e6e9ee;white-space:pre;background:none;border:0}
.fc .ps-code .k{color:#8fb4ff}.fc .ps-code .s{color:#9fd8a8}.fc .ps-code .c{color:#7c8594}
.fc .ps-copy{position:absolute;top:12px;right:12px;font-family:inherit;font-size:13px;font-weight:600;line-height:1;color:#fff;background:rgba(255,255,255,.08);border:1px solid var(--hair);padding:8px 12px;cursor:pointer;border-radius:2px}
.fc .ps-copy:hover{border-color:#8a929e}
@media (max-width:1100px){
.fc .ps-panel,.fc .ps-side .ps-panel{grid-template-columns:1fr;gap:24px}
.fc .ps-side{grid-template-columns:minmax(0,1fr) minmax(0,3fr);gap:32px}
}
@media (max-width:860px){
.fc .ps-side{grid-template-columns:1fr;gap:20px}
.fc .ps-side .ps-tablist{flex-direction:row;border-left:0;border-bottom:1px solid var(--line);overflow-x:auto}
.fc .ps-side .ps-tab{border-left:0;border-bottom:2px solid transparent;margin:0 0 -1px}
.fc .ps-side .ps-tab[aria-selected="true"]{border-bottom-color:var(--gold);background:none}
.fc .ps-demo,.fc .ps-calc{grid-template-columns:1fr;gap:28px}
}
"""
FLEET_CSS = CSS_BASE.replace("</style>", PS_CSS + "</style>").replace("HERO_IMG", HERO_IMG)
SCRIPTS = '<script defer src="{p}prodotti-software.js"></script>\n<script defer src="{p}demo-modal.js"></script>\n'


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


def alternates(pp=page_path, langs=LANGS) -> str:
    rows = [(HREFLANG.get(c, c), f"{SITE}/{pp(c)}") for c in langs] + [("x-default", f"{SITE}/{pp('it')}")]
    return "\n".join(f'<link rel="alternate" hreflang="{h}" href="{u}"/>' for h, u in rows)


def lang_bar(code: str, label: str, pp=page_path, langs=LANGS) -> str:
    n, own = names(), pp(code)
    items = "".join(f'<a href="{rel(own, pp(c))}" hreflang="{HREFLANG.get(c, c)}"{" aria-current=\"page\"" if c == code else ""}>{esc(n[c])}</a>'
                    for c in langs)
    return f'<nav class="fc-langs" aria-label="{esc(label)}">{items}</nav>'


# ---------- componenti interattivi (anche per genera_hs.py) ----------

def robot_url(code: str, key: str) -> str | None:
    """Pagina del robot (dalla radice del sito) nella lingua della pagina; None se in quella lingua non c'e'."""
    if code == "it":
        return {"b2w": "prodotti/unitree-b2w.html", "h2-x": "prodotti/unitree-h2-x.html", "acc": "accessori.html"}.get(key, f"{key}.html")
    if code == "en":
        return {"b2w": "prodotti/unitree-b2w-en.html", "h2-x": None, "acc": "en/accessori-en.html"}.get(key, f"en/{key}-en.html")
    return {"b2w": f"{code}/unitree-b2.html", "acc": "en/accessori-en.html"}.get(key, f"{code}/unitree-{key}.html")


def img_tag(src: str, alt: str, w: int, h: int, lazy: bool = True) -> str:
    lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}"{lz} decoding="async"/>'


def vid_tag(src: str, poster: str, label: str, w: int = 1280, h: int = 720) -> str:
    """Video muto in loop: prodotti-software.js lo carica e lo avvia solo quando la scheda e' aperta e visibile."""
    return (f'<video muted loop playsinline preload="none" poster="{poster}" data-src="{src}" width="{w}" height="{h}" '
            f'aria-label="{esc(label)}"></video>')


def tabs_html(uid: str, label: str, items: list[dict], kind: str = "top", ar: str = "16/10") -> str:
    """Schede accessibili. items: dict(tab, sub, media, h3, p, more=(href, testo), soon).
    kind: top (schede sopra, immagine e testo affiancati), side (elenco a lato), stack (elenco a lato, immagine sopra il testo)."""
    tl, ps = [], []
    for i, it in enumerate(items):
        tid, pid, on = f"{uid}-t{i}", f"{uid}-p{i}", i == 0
        sub = f"<small>{esc(it['sub'])}</small>" if it.get("sub") else ""
        sel = 'aria-selected="true"' if on else 'aria-selected="false" tabindex="-1"'
        tl.append(f'<button type="button" class="ps-tab" role="tab" id="{tid}" aria-controls="{pid}" {sel}>{esc(it["tab"])}{sub}</button>')
        soon = f'<span class="ps-soon">{esc(it["soon"])}</span>' if it.get("soon") else ""
        more = f'<a class="ps-more" href="{it["more"][0]}">{esc(it["more"][1])}</a>' if it.get("more") else ""
        h3 = f"<h3>{esc(it['h3'])}{soon}</h3>" if it.get("h3") else ""
        ps.append(f'<div class="ps-panel" role="tabpanel" id="{pid}" aria-labelledby="{tid}"{"" if on else " hidden"}>'
                  f'<figure class="ps-media">{it["media"]}</figure><div class="ps-cap">{h3}<p>{esc(it["p"])}</p>{more}</div></div>')
    cls = {"top": "ps-tabs", "side": "ps-tabs ps-side", "stack": "ps-tabs ps-side ps-stack"}[kind]
    return (f'<div class="{cls}" data-ps-tabs style="--ps-ar:{ar}"><div class="ps-tablist" role="tablist" aria-label="{esc(label)}">{"".join(tl)}</div>'
            f'<div class="ps-panels">{"".join(ps)}</div></div>')


PLAY = '<span class="ps-play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg></span>'


def demo_html(n: int, h2: str, p: str, btn: str, title: str, href: str, poster: str, pw: int, ph: int, note: str = "") -> str:
    """Demo nel browser: il clic apre la dashboard in un riquadro (demo-modal.js); su schermi stretti apre la pagina della demo."""
    a = lambda inner, cls: f'<a class="{cls}" href="{href}" data-demo="{esc(title)}" target="_blank" rel="noopener">{inner}</a>'  # noqa: E731
    nt = f'<p class="ps-note">{esc(note)}</p>' if note else ""
    return (f'<div class="fc-num fc-label" aria-hidden="true">{n:02d}</div><div class="ps-demo">'
            + a(img_tag(poster, title, pw, ph) + PLAY, "ps-shot")
            + f'<div><h2 class="fc-h2">{esc(h2)}</h2><p class="fc-intro">{esc(p)}</p><div class="fc-btns">'
            + a(esc(btn), "fc-btn fc-btn-gold") + f"</div>{nt}</div></div>")


def steps_html(items: list[tuple[str, str]]) -> str:
    k = len(items)
    return '<ol class="fc-steps">' + "".join(f'<li><span class="fc-label">{i:02d} / {k:02d}</span><strong>{esc(a)}</strong><p>{esc(b)}</p></li>'
                                             for i, (a, b) in enumerate(items, 1)) + "</ol>"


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


CONSOLE_MEDIA = [("video", "slam"), ("video", "vista-3d"), ("video", "missione"), ("img", "sensori"), ("img", "comandi"), ("img", "diagnosi")]
MODULES = [("go2", "fleet-modulo-go2-braccio"), ("as2", "fleet-modulo-as2-lidar"), ("a2", "fleet-modulo-a2-trasporto"),
           ("b2", "fleet-modulo-b2-termocamera"), ("b2w", "fleet-modulo-b2w-braccio")]


def console_html(code: str) -> str:
    """La console reale: tre registrazioni (mappa, vista 3D, missioni) e tre schermate (sensori, comandi, diagnosi)."""
    x, pre = FX[code], rel(page_path(code), "x")[:-1]
    items = []
    for (kind, name), (tab, h3, p) in zip(CONSOLE_MEDIA, x["console"]):
        if kind == "video":
            media = vid_tag(f"{pre}videos/software/fleet-console-{name}.mp4", f"{pre}images/software/fleet/fleet-console-{name}.webp", f"{NAME}: {h3}")
        else:
            media = img_tag(f"{pre}images/software/fleet/fleet-{name}.webp", f"{NAME}: {h3}", 1600, 956)
        items.append(dict(tab=tab, h3=h3, p=p, media=media))
    return tabs_html("console", x["console_h2"], items, "top", "1600/956") + f'<p class="ps-note">{esc(x["console_note"])}</p>'


def modules_html(code: str) -> str:
    """Selettore robot e moduli: render del digital twin e link alla pagina del robot nella stessa lingua."""
    x, own, pre = FX[code], page_path(code), rel(page_path(code), "x")[:-1]
    items = []
    for (key, img), (name, sub, p) in zip(MODULES, x["modules"]):
        h3 = f"Unitree {name} {sub}"
        url = robot_url(code, key)
        items.append(dict(tab=name, sub=sub, h3=h3, p=p, media=img_tag(f"{pre}images/software/fleet/{img}.webp", h3, 900, 810),
                          more=(rel(own, url), UI[code]["robot_link"]) if url else None))
    return tabs_html("moduli", x["modules_h2"], items, "side", "900/810") + f'<p class="ps-note">{esc(x["modules_note"])}</p>'


def calc_html(code: str) -> str:
    """Calcolo del canone: N robot x prezzo al mese, con il formato dei prezzi della lingua (prefisso, separatore, suffisso)."""
    x, sample = FX[code], fmt(code, 1111)
    m = re.search(r"1(\D?)111", sample)
    pre, sep, post = sample[: m.start()], m.group(1), sample[m.end():]
    return (f'<div class="ps-calc" data-ps-calc="{PRICES["fleet_m"]}" data-pre="{esc(pre)}" data-sep="{esc(sep)}" data-post="{esc(post)}">'
            f'<div><h3>{esc(x["calc_h"])}</h3><label for="ps-n">{esc(x["calc_l"])} <b data-n>1</b></label>'
            f'<input id="ps-n" type="range" min="1" max="20" step="1" value="1"/></div>'
            f'<div><output for="ps-n"><span data-m>{esc(fmt(code, PRICES["fleet_m"]))}</span> {esc(x["calc_m"])}</output>'
            f'<p class="ps-y"><span data-y>{esc(fmt(code, PRICES["fleet_y"]))}</span> {esc(x["calc_y"])}</p></div></div>')


def sections(code: str, btns: str, faq_h2: str, ids: dict[str, str], related: str = "", faq_last: bool = True) -> str:
    """Corpo della pagina, uguale in tutte le lingue; cambiano solo ancore, link correlati e posizione delle domande."""
    t, p, x, u = T[code], pt(code), FX[code], UI[code]
    pre = rel(page_path(code), "x")[:-1]
    two = (f'<section class="fc-band fc-grey"><div class="fc-wrap fc-two">'
           f'<div>{sec_head(9, t["start_h2"])}<p class="fc-text">{esc(t["start"])}</p></div>'
           f'<div>{sec_head(10, x["combo_h2"])}<p class="fc-text">{esc(x["combo_p"])}</p>{related}</div></div></section>\n')
    norm = '<div class="fc-box">' + "".join(f"<p>{esc(x)}</p>" for x in NORM[code][1:4]) + "</div>"
    demo = demo_html(4, x["demo_h2"], x["demo_p"], x["demo_btn"], x["demo_title"], f"{pre}demo/cane/?vista=semplice",
                     f"{pre}demo/cane/copertina.jpg", 1600, 900, u["demo_note"])
    out = (band(sec_head(1, t["video_h2"]) + video_html(code), "dark", "video", "fc-first")
           + band(sec_head(2, x["console_h2"], x["console_intro"]) + console_html(code), "", "console")
           + band(sec_head(3, t["what_h2"]) + grid_html(t["what"]), "grey", ids["what"])
           + band(demo, "dark", "demo")
           + band(sec_head(5, x["modules_h2"], t["models"]) + modules_html(code), "", "robot")
           + band(sec_head(6, t["stairs_h2"], t["stairs_lead"]) + twin_html(code), "grey", "digital-twin")
           + band(sec_head(7, p["price_h2"]) + prices_html(code) + calc_html(code), "dark", ids["price"])
           + band(sec_head(8, t["where_h2"]) + cols_html(t["where"]))
           + two
           + band(sec_head(11, NORM[code][0]) + norm, "", ids["norm"]))
    faq = band(sec_head(12, faq_h2) + faq_html(code), "" if faq_last else "grey", ids.get("faq", ""))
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

def it_chrome(title: str, desc: str, own: str, image: str, lds: list[dict], css: str, fonts: str = FONTS,
              alts: str | None = None) -> tuple[str, str, str]:
    """Head, nav (fino all'apertura dell'header scuro) e footer v13 delle pagine IT, presi da IT_TEMPLATE."""
    tpl = (ROOT / IT_TEMPLATE).read_text(encoding="utf-8")
    prefix = tpl[: tpl.index("<title>")]
    links = tpl[tpl.index('<link href="../favicon.ico"'): tpl.index('<script type="application/ld+json">')]
    links, n_font = re.subn(r'<link href="https://fonts\.googleapis\.com/css2\?family=Geist[^>]*>', fonts, links, count=1)
    assert n_font == 1, "link ai font Geist non trovato nel modello"
    links = re.sub(r'<link rel="preconnect" href="https://fonts\.g(?:oogleapis|static)\.com"[^>]*>\n?', "", links)   # font ospitati sul sito
    org = tpl[tpl.index('<script type="application/ld+json">'): tpl.index("</script>", tpl.index('<script type="application/ld+json">')) + 9]
    assert '"Organization"' in org, "il primo JSON-LD del modello non e' Organization"
    nav = tpl[tpl.index("<body>"): tpl.index('<div class="hero-inner">')]
    nav, n_media = re.subn(r'\n?[ \t]*<div class="page-media"[^>]*></div>', "", nav, count=1)
    nav, n_hdr = re.subn(r'<header class="hero page-hero force-dark">', '<header class="hero page-hero force-dark fc-hero fc-ithero">', nav, count=1)
    assert n_media == 1 and n_hdr == 1, "header del modello cambiato: controllare it_chrome()"
    footer = tpl[tpl.index('<footer class="site-foot'):]
    assert footer.count("</body>") == 1, "footer del modello senza </body>"
    footer = footer.replace("</body>", SCRIPTS.format(p="../") + "</body>", 1)
    meta = f"""<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}"/>
<meta name="robots" content="index, follow, max-image-preview:large"/>
<link rel="canonical" href="{own}"/>
{alternates() if alts is None else alts}
<meta property="og:type" content="website"/>
<meta property="og:title" content="{esc(title)}"/>
<meta property="og:description" content="{esc(desc)}"/>
<meta property="og:url" content="{own}"/>
<meta property="og:image" content="{SITE}/{image}"/>
<meta property="og:locale" content="it_IT"/>
<meta property="og:site_name" content="Abra Robotics"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="{esc(title)}"/>
<meta name="twitter:description" content="{esc(desc)}"/>
<meta name="twitter:image" content="{SITE}/{image}"/>
"""
    head = prefix + meta + links + org + "\n" + ld_tags(lds) + "\n" + css + "\n</head>\n"
    return head, nav, footer


def it_page() -> str:
    code, t = "it", T["it"]
    own = f"{SITE}/{page_path('it')}"
    crumbs = [("Home", f"{SITE}/"), ("Tecnologia", f"{SITE}/tecnologia.html")]
    head, nav, footer = it_chrome(t["title"], t["desc"], own, POSTER, json_ld(code, crumbs), FLEET_CSS)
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


def lang_d(code: str) -> dict:
    return EN_D if code == "en" else lang_data(code)


def lang_chrome(code: str, title: str, desc: str, own: str, image: str, lds: list[dict], css: str, alts: str,
                fonts: str = FONTS, gen: str = "genera_fleet.py") -> tuple[str, str, str]:
    """Head, nav e footer (con gli script) delle pagine EN e delle altre lingue, da genera_lingue.py."""
    d = lang_d(code)
    head = lang_head(d, title, desc, own, alts, image, lds)
    head, n_pre = re.subn(r'<link rel="preload" href="/fonts/satoshi-\d+\.woff2"[^>]*>\n', "", head)
    assert n_pre == 2, "preload Satoshi cambiati in genera_lingue.head()"
    css_link = '<link href="../style.css" rel="stylesheet"/>'
    assert css_link in head, "link a style.css cambiato in genera_lingue.head()"
    head = head.replace(css_link, fonts + "\n" + css_link, 1).replace("</head>", css + "\n</head>", 1)
    _, _, body, footer = chrome(d)
    end = '\n<script defer src="../script.js"></script>\n' + SCRIPTS.format(p="../") + "</body>\n</html>\n"
    return f"<!-- generato da scripts/{gen} -->\n" + head, body, footer + end


def hs_path(code: str) -> str:
    """Pagina Humanoid Studio nella lingua (in inglese dove non c'e' ancora)."""
    from software_testi import HS
    c = code if code in HS else "en"
    return {"it": "tecnologia/humanoid-studio.html", "en": "en/humanoid-studio-en.html"}.get(c, f"{c}/humanoid-studio.html")


def lang_page(code: str) -> str:
    d = lang_d(code)
    u, t = d["ui"], T[code]
    own = f"{SITE}/{page_path(code)}"
    crumbs = [("Home", f"{SITE}/en/index-en.html")] if code == "en" else [(u["home"], f"{SITE}/{code}/")]
    head, body, footer = lang_chrome(code, t["title"], t["desc"], own, POSTER, json_ld(code, crumbs), FLEET_CSS, alternates())
    assess = "assessment-en.html" if code == "en" else "../en/assessment-en.html"
    home = "index-en.html" if code == "en" else "./"
    btns = buttons([(u["btn_assess"], assess, False), (u["btn_call"], CAL, True)])
    crumb_html = f'<a href="{home}">{esc(u["home"])}</a><span>/</span><b>Fleet Control</b>'
    ids = {"what": "features", "price": "pricing", "norm": "safety", "faq": "faq", "cta": "quote"}
    own_p = page_path(code)
    links = ([("en/software-en.html", "Software suite"), ("en/quadrupedi-en.html", "Quadruped robots")] if code == "en" else []) + [(hs_path(code), "Humanoid Studio")] + [({"en": "en/abra-swarm-en.html"}.get(code, f"{code}/abra-swarm.html"), "Abra Swarm")]
    related = '<div class="fc-links">' + "".join(f'<a href="{rel(own_p, h)}">{esc(n)}</a>' for h, n in links) + "</div>"
    main = ('<main class="fc">\n<section class="fc-hero fc-langhero">\n' + hero_in(code, crumb_html, u["languages"], btns) + "</section>\n"
            + sections(code, btns, u["faq"], ids, related) + "</main>\n")
    return head + body + main + footer


def main() -> None:
    for code in LANGS:
        out = ROOT / page_path(code)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(it_page() if code == "it" else lang_page(code), encoding="utf-8")
        print("scritta", page_path(code))


if __name__ == "__main__":
    main()
