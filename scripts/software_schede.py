#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Scheda «software per questo robot» (immagine + testo + pulsante) nelle pagine dei robot, 12 lingue.

- umanoidi supportati da Humanoid Studio (G1, G1-D, H2, R1) -> pagina HS della lingua
- quadrupedi di Abra Fleet Control (Go2, AS2, A2, B2 e versioni con ruote) -> pagina Fleet della lingua
Pagine: hub modello IT/EN (g1.html, en/g1-en.html, ...) e schede prodotto dei robot (non accessori) in prodotti/.
Il testo e' la meta description della pagina software nella stessa lingua (gia' pubblicata).
Rilanciabile: il blocco <section id="software-robot"> ... <!--/software-robot--> viene riscritto.
Uso: python3 scripts/software_schede.py [--dry]
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ["it", "en", "de", "fr", "es", "nl", "pl", "cs", "sv", "da", "no", "fi"]
SID = "software-robot"


def sw_url(kind: str, l: str) -> str:
    if kind == "hs":
        return {"it": "/tecnologia/humanoid-studio.html", "en": "/en/humanoid-studio-en.html"}.get(l, f"/{l}/humanoid-studio.html")
    return {"it": "/tecnologia/fleet-control.html", "en": "/en/fleet-control-en.html"}.get(l, f"/{l}/fleet-control.html")


# titolo ({n} = "Unitree G1"), pulsante
T = {
    "hs": {
        "it": ("Software: programmare l'{n} con Humanoid Studio", "Scopri Humanoid Studio"),
        "en": ("Software: program the {n} with Humanoid Studio", "Discover Humanoid Studio"),
        "de": ("Software: den {n} mit Humanoid Studio programmieren", "Humanoid Studio entdecken"),
        "fr": ("Logiciel : programmer l'{n} avec Humanoid Studio", "Découvrir Humanoid Studio"),
        "es": ("Software: programar el {n} con Humanoid Studio", "Descubrir Humanoid Studio"),
        "nl": ("Software: de {n} programmeren met Humanoid Studio", "Ontdek Humanoid Studio"),
        "pl": ("Oprogramowanie: programowanie {n} w Humanoid Studio", "Poznaj Humanoid Studio"),
        "cs": ("Software: programování {n} v Humanoid Studiu", "Poznejte Humanoid Studio"),
        "sv": ("Mjukvara: programmera {n} med Humanoid Studio", "Upptäck Humanoid Studio"),
        "da": ("Software: programmér {n} med Humanoid Studio", "Opdag Humanoid Studio"),
        "no": ("Programvare: programmer {n} med Humanoid Studio", "Oppdag Humanoid Studio"),
        "fi": ("Ohjelmisto: {n} ohjelmoidaan Humanoid Studiolla", "Tutustu Humanoid Studioon"),
    },
    "fc": {
        "it": ("Software: gestire l'{n} con Abra Fleet Control", "Scopri Abra Fleet Control"),
        "en": ("Software: run the {n} with Abra Fleet Control", "Discover Abra Fleet Control"),
        "de": ("Software: den {n} mit Abra Fleet Control steuern", "Abra Fleet Control entdecken"),
        "fr": ("Logiciel : piloter l'{n} avec Abra Fleet Control", "Découvrir Abra Fleet Control"),
        "es": ("Software: gestionar el {n} con Abra Fleet Control", "Descubrir Abra Fleet Control"),
        "nl": ("Software: de {n} aansturen met Abra Fleet Control", "Ontdek Abra Fleet Control"),
        "pl": ("Oprogramowanie: zarządzanie {n} w Abra Fleet Control", "Poznaj Abra Fleet Control"),
        "cs": ("Software: řízení {n} v Abra Fleet Control", "Poznejte Abra Fleet Control"),
        "sv": ("Mjukvara: styr {n} med Abra Fleet Control", "Upptäck Abra Fleet Control"),
        "da": ("Software: styr {n} med Abra Fleet Control", "Opdag Abra Fleet Control"),
        "no": ("Programvare: styr {n} med Abra Fleet Control", "Oppdag Abra Fleet Control"),
        "fi": ("Ohjelmisto: {n} hallintaan Abra Fleet Controlilla", "Tutustu Abra Fleet Controliin"),
    },
}

# famiglia -> (software, nome, immagine)
FAM = {
    "g1-d": ("hs", "Unitree G1-D", "/images/software/hs/hs-configura-g1-d.webp"),
    "g1": ("hs", "Unitree G1", "/images/software/hs/hs-configura-g1.webp"),
    "h2": ("hs", "Unitree H2", "/images/software/hs/hs-configura-h2.webp"),
    "r1": ("hs", "Unitree R1", "/images/software/hs/hs-configura-r1.webp"),
    "go2w": ("fc", "Unitree Go2-W", "/images/software/fleet/fleet-modulo-go2-braccio.webp"),
    "go2": ("fc", "Unitree Go2", "/images/software/fleet/fleet-modulo-go2-braccio.webp"),
    "as2": ("fc", "Unitree AS2", "/images/software/fleet/fleet-modulo-as2-lidar.webp"),
    "a2": ("fc", "Unitree A2", "/images/software/fleet/fleet-modulo-a2-trasporto.webp"),
    "b2w": ("fc", "Unitree B2-W", "/images/software/fleet/fleet-modulo-b2w-braccio.webp"),
    "b2": ("fc", "Unitree B2", "/images/software/fleet/fleet-modulo-b2-termocamera.webp"),
}
ACCESSORI = re.compile(r"battery|charg|dock|controller|remote|cover|cam|board|chassis|lidar|hand|dex|gripper|arm|kit|case|"
                       r"pack|module|modulo|sensor|agx|batt|plate|waist|wrist|revo|mount|cable|leg|foot|-nx|orin|spare|part|parti|tool|stand|bag|box|"
                       r"pad|shell|joint|motor|head|cart|ricambi|accessor|station|stazione|comp|harness|wheel|tyre|tire", re.I)
NON_HS = re.compile(r"^unitree-(h2-d|h2-x|r1-a\d-d|r1a?-d|r1-d)", re.I)  # H2-D, H2-X, R1-D: non nella lista HS di oggi


def meta_desc(path: Path) -> str:
    s = path.read_text(encoding="utf-8")
    m = re.search(r'<meta(?=[^>]*name="description")[^>]*content="([^"]+)"', s)
    return html.unescape(m.group(1)) if m else ""


TITOLO_NO = re.compile(r"accessori|accessory|modulo|module|mano robotica|redirect|batteri|battery|frame|telaio|caricabatt|charger", re.I)


def titolo(p: Path) -> str:
    m = re.search(r"<title>([^<]*)", p.read_text(encoding="utf-8")) if p.exists() else None
    return m.group(1) if m else ""


def famiglia(base: str):
    """base = nome file senza lingua; ritorna la chiave FAM o None (accessori e versioni non supportate esclusi)."""
    if NON_HS.match(base) or ACCESSORI.search(base) or TITOLO_NO.search(titolo(ROOT / "prodotti" / f"{base}.html")):
        return None
    for k in FAM:  # ordine: chiavi piu' lunghe prima dove serve (g1-d prima di g1, go2w prima di go2, b2w prima di b2)
        if re.match(rf"^unitree-{re.escape(k)}(-|$)", base):
            return k
    return None


def blocco(kind: str, fam: str, l: str, desc: str) -> str:
    _, nome, img = FAM[fam]
    tit, btn = T[kind][l]
    url = sw_url(kind, l)
    e = html.escape
    w, h = (1600, 1000) if kind == "hs" else (900, 810)
    return (f'<section class="section" id="{SID}"><div class="container">'
            f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:2rem;align-items:center;'
            f'border:1px solid rgba(127,127,127,.25);border-radius:16px;padding:1.5rem;">'
            f'<a href="{url}"><img src="{img}" alt="{e(tit.format(n=nome))}" loading="lazy" decoding="async" width="{w}" height="{h}" '
            f'style="width:100%;height:auto;border-radius:10px;display:block;"></a>'
            f'<div><h2 style="margin-top:0;">{e(tit.format(n=nome))}</h2><p>{e(desc)}</p>'
            f'<a class="btn btn-primary" href="{url}">{e(btn)} →</a></div></div></div></section><!--/{SID}-->\n')


def inserisci(s: str, b: str) -> str | None:
    s = re.sub(rf'<section class="section" id="{SID}">[\s\S]*?<!--/{SID}-->\n?', "", s)
    m = re.search(r'<section(?=[^>]*id="faq")[^>]*>', s) or re.search(r'<section(?=[^>]*id="form")[^>]*>', s) \
        or re.search(r'<section class="correlati">', s)
    if not m:
        return None
    return s[:m.start()] + b + s[m.start():]


def lingua_prodotto(name: str) -> tuple[str, str]:
    m = re.match(r"^(.*)-(en|de|fr|es|nl|pl|cs|sv|da|no|fi)\.html$", name)
    return (m.group(1), m.group(2)) if m else (name[:-5], "it")


def main() -> None:
    dry = "--dry" in sys.argv
    desc = {}
    for l in LANGS:
        for k in ("hs", "fc"):
            p = ROOT / sw_url(k, l).lstrip("/")
            desc[(k, l)] = meta_desc(p) if p.exists() else ""
    pagine = []  # (path, fam, lang)
    for fam in ("g1", "g1-d", "h2", "r1", "go2", "as2", "a2", "b2"):
        for p, l in ((ROOT / f"{fam}.html", "it"), (ROOT / "en" / f"{fam}-en.html", "en")):
            if p.exists():
                pagine.append((p, fam, l))
    scelti = set()
    for p in sorted((ROOT / "prodotti").glob("unitree-*.html")):
        base, l = lingua_prodotto(p.name)
        fam = famiglia(base)
        if fam and not TITOLO_NO.search(titolo(p)):
            pagine.append((p, fam, l))
            scelti.add((base, fam))
    if dry:
        for b, f in sorted(scelti):
            print(f"{f:5} {b}")
    n = 0
    for p, fam, l in pagine:
        kind = FAM[fam][0]
        d = desc.get((kind, l))
        if not d:
            continue
        s = p.read_text(encoding="utf-8")
        s2 = inserisci(s, blocco(kind, fam, l, d))
        if s2 is None:
            print("  senza punto di inserimento:", p.relative_to(ROOT))
            continue
        if s2 != s:
            n += 1
            if not dry:
                p.write_text(s2, encoding="utf-8")
    print(f"software-robot: {len(pagine)} pagine candidate, {n} {'da aggiornare' if dry else 'aggiornate'}")


if __name__ == "__main__":
    main()
