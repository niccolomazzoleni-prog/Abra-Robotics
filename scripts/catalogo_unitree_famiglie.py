#!/usr/bin/env python3
"""Struttura di catalogo-unitree.html: schede raggruppate per famiglia (H2 con prezzi), indice e FAQ.

genera_catalogo_completo.py scrive una griglia unica di schede; questo script la divide per famiglia,
aggiunge l'indice delle famiglie, le domande frequenti (visibili + FAQPage) e lo script che nasconde
le famiglie vuote quando si filtra. È idempotente e viene richiamato dal generatore.

Uso: python3 scripts/catalogo_unitree_famiglie.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "catalogo-unitree.html"
START, END = "<!-- famiglie:start -->", "<!-- famiglie:end -->"
FSTART, FEND = "<!-- faq-unitree:start -->", "<!-- faq-unitree:end -->"
LDSTART, LDEND = "<!-- faq-unitree-ld:start -->", "<!-- faq-unitree-ld:end -->"

# famiglia -> (titolo H2, frase, pagina modello)
FAMIGLIE = {
    "G1": ("Unitree G1", "robot umanoide compatto, 1,32 m, per ricerca, didattica e sviluppo", "g1.html"),
    "H2": ("Unitree H2", "umanoide a grandezza naturale, 1,82 m, con le versioni H2-A, H2-D e H2 Plus", "h2.html"),
    "R1": ("Unitree R1", "umanoide leggero ed economico, per didattica e sviluppo software", "r1.html"),
    "G1-D": ("Unitree G1-D", "G1 a doppio braccio su base, per manipolazione e raccolta dati", "g1-d.html"),
    "R1-D": ("Unitree R1-D", "R1 a doppio braccio su base", "r1-d.html"),
    "Go2": ("Unitree Go2", "cane robot quadrupede per ricerca, didattica e ispezioni leggere", "go2.html"),
    "Go2W": ("Unitree Go2-W", "Go2 con ruote al posto dei piedi", "go2.html"),
    "AS2": ("Unitree AS2", "quadrupede per ispezione e sicurezza, dalla versione Air alla EDU", "as2.html"),
    "A2": ("Unitree A2", "quadrupede industriale per carichi e percorsi lunghi", "a2.html"),
    "A2W": ("Unitree A2-W", "A2 con ruote", "a2.html"),
    "B2": ("Unitree B2", "quadrupede industriale pesante, per ispezioni in ambienti difficili", "b2.html"),
    "B2W": ("Unitree B2-W", "B2 con ruote", "b2.html"),
    "Accessori": ("Accessori, bracci e mani Unitree", "batterie, caricatori, bracci robotici, mani e moduli di calcolo", ""),
}
ORDINE = list(FAMIGLIE)
CARD = re.compile(r'[ \t]*<article class="cat-card" data-cat="([^"]*)" data-family="([^"]+)"[\s\S]*?</article>')
ROBOT = "Umanoidi & robot"
PREZZO = re.compile(r'<p class="cat-price">(?:<s[^>]*>[^<]*</s>\s*)?(?:A partire da )?([\d.]+,\d\d) €')


def eur(v: float) -> str:
    return f"{round(v):,}".replace(",", ".")


def nome(card: str) -> str:
    """Nome della versione dalla scheda: 'Unitree G1 Basic (G1 Air)' -> 'G1 Basic'."""
    m = re.search(r"<h3><a[^>]*>([^<]+)</a></h3>", card)
    n = html.unescape(m.group(1)).split(" (")[0] if m else ""
    return re.sub(r"\bAIR\b", "Air", n.replace("Unitree ", "", 1))


def valore(card: str) -> float | None:
    m = PREZZO.search(card)
    return float(m.group(1).replace(".", "").replace(",", ".")) if m else None


def domande(minimi: dict[str, tuple[float, str]]) -> list[tuple[str, str]]:
    # prezzo della versione meno cara con il suo nome, mai "da X €" (regola di Nico, 12/12)
    def da(f):
        return f"{minimi[f][1]} {eur(minimi[f][0])} €" if f in minimi else None
    prezzi = ", ".join(x for x in (da("R1"), da("Go2"), da("AS2"), da("G1"), da("H2"), da("B2")) if x)
    return [
        ("Chi vende Unitree in Italia?",
         "Unitree vende in Italia attraverso rivenditori e integratori. Abra Robotics è un'azienda italiana di "
         "Portogruaro (VE) che fa parte della filiera di distribuzione Unitree Italia: vende tutta la gamma con listino "
         "pubblico in euro, fattura italiana, garanzia e assistenza tecnica in Italia e formazione in italiano."),
        ("Quanto costa un robot Unitree in Italia?",
         f"Dipende dal modello e dalla versione. Prezzi d'ingresso del listino pubblico: {prezzi}. "
         "Tutti i prezzi sono IVA esclusa, con spedizione e dazio inclusi."),
        ("Quanto tempo serve per la consegna?",
         "60 giorni dalla conferma d'ordine, prima se il robot è disponibile a magazzino."),
        ("Che garanzia hanno i robot Unitree comprati in Italia?",
         "Dipende dal modello: per esempio 8 mesi per il G1 e 18 mesi per il G1 EDU, 8 mesi per l'H2 e 12 mesi per "
         "l'H2 EDU. Per gli altri modelli la garanzia è indicata nell'offerta. Assistenza tecnica e ricambi originali "
         "sono gestiti in Italia."),
        ("Si possono usare incentivi per comprare un robot Unitree?",
         "Spesso sì: iperammortamento, Nuova Sabatini e bandi regionali. Abra verifica gratis l'ammissibilità prima "
         "del preventivo definitivo."),
    ]


def main() -> None:
    s = PAGE.read_text(encoding="utf-8")
    if START in s:
        a, b = s.index(START), s.index(END) + len(END)
        blocco = s[a:b]
    else:
        a = s.index('<div class="cat-grid" id="cat-grid">')
        b = s.index('<p id="cat-empty"')
        blocco = s[a:b]
    # le schede H2 (anche H2-D «dual-arm») stanno nella famiglia H2
    blocco = re.sub(r'data-family="[^"]+" data-sku="(H2[^"]*)"', r'data-family="H2" data-sku="\1"', blocco)
    carte: dict[str, list[str]] = {}
    robot: dict[str, list[str]] = {}
    for m in CARD.finditer(blocco):
        carte.setdefault(m.group(2), []).append(m.group(0))
        if m.group(1).replace("&amp;", "&") == ROBOT:
            robot.setdefault(m.group(2), []).append(m.group(0))
    for fam in carte:  # robot prima, poi ricambi e accessori della famiglia
        carte[fam].sort(key=lambda c: c not in robot.get(fam, []))
    assert sum(map(len, carte.values())) > 100, "schede non trovate"
    minimi = {}
    sezioni, indice = [], []
    for fam in sorted(carte, key=lambda f: ORDINE.index(f) if f in ORDINE else 99):
        titolo, frase, hub = FAMIGLIE.get(fam, (f"Unitree {fam}", "", ""))
        rob = robot.get(fam, [])
        prezzi = [v for v in map(valore, rob) if v]
        if prezzi:
            minimi[fam] = min((valore(c), nome(c)) for c in rob if valore(c))
        n, acc = len(rob), len(carte[fam]) - len(rob)
        if n:
            fascia = f'{n} {"versione" if n == 1 else "versioni"}, ' + ((f"da {eur(min(prezzi))} € a {eur(max(prezzi))} €" if max(prezzi) > min(prezzi) else f"{eur(min(prezzi))} €")
                                                                       if prezzi else "prezzo su richiesta")
            fascia += f", più {acc} tra ricambi e accessori" if acc else ""
        else:
            fascia = f"{acc} prodotti"
        ident = "fam-" + re.sub(r"[^a-z0-9]+", "-", fam.lower())
        link = f' <a class="cat-group-hub" href="{hub}">Confronta le versioni →</a>' if hub else ""
        sezioni.append(
            f'      <section class="cat-group" id="{ident}">\n'
            f'        <h2>{html.escape(titolo)}: prezzi e versioni</h2>\n'
            f'        <p class="cat-group-sub">{html.escape(frase[:1].upper() + frase[1:])}. {fascia}.{link}</p>\n'
            f'        <div class="cat-grid">\n' + "\n".join(carte[fam]) + "\n        </div>\n      </section>")
        indice.append(f'<a href="#{ident}">{"Accessori" if fam == "Accessori" else html.escape(titolo.replace("Unitree ", ""))}</a>')
    nuovo = (f'{START}\n    <nav class="cat-fam-nav" aria-label="Famiglie">{"".join(indice)}</nav>\n'
             f'    <div id="cat-grid">\n' + "\n".join(sezioni) + f"\n    </div>\n    {END}\n    ")
    s = s[:a] + nuovo + s[b:].lstrip()

    qa = domande(minimi)
    faq = (f'{FSTART}\n    <section class="cat-faq" id="faq">\n      <h2>Domande frequenti su Unitree in Italia</h2>\n'
           + "\n".join(f'      <details class="faq-item"><summary>{html.escape(q)}</summary><p>{html.escape(r)}</p></details>'
                       for q, r in qa)
           + f"\n    </section>\n    {FEND}")
    if FSTART in s:
        s = s[:s.index(FSTART)] + faq + s[s.index(FEND) + len(FEND):]
    else:
        i = s.index("</main>")
        s = s[:i] + faq + "\n  " + s[i:]

    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in qa]}
    stile = ("<style>.cat-fam-nav{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 36px}"
             ".cat-fam-nav a{padding:7px 14px;border:1px solid var(--gray-200);border-radius:999px;text-decoration:none;"
             "color:var(--black);font-size:.85rem;font-weight:600;background:var(--white)}"
             ".cat-fam-nav a:hover{border-color:var(--black)}.cat-group{scroll-margin-top:140px}"
             ".cat-group h2{margin-bottom:6px!important;padding-bottom:0!important;border-bottom:0!important}"
             ".cat-group-sub{color:var(--gray-600);margin:0 0 20px;padding-bottom:14px;border-bottom:1px solid var(--gray-200)}"
             ".cat-group-hub{font-weight:700;color:var(--black);margin-left:6px;white-space:nowrap}"
             ".cat-faq{max-width:820px;margin:24px 0 16px}.cat-faq h2{font-size:1.4rem;margin-bottom:16px}"
             ".cat-faq .faq-item{border-bottom:1px solid var(--gray-200);padding:14px 0}"
             ".cat-faq summary{cursor:pointer;font-weight:700}.cat-faq p{margin:10px 0 0;color:var(--gray-600)}</style>"
             "<script>document.addEventListener('DOMContentLoaded',function(){var u=function(){"
             "document.querySelectorAll('.cat-group').forEach(function(g){g.style.display="
             "g.querySelector('.cat-card:not(.hidden)')?'':'none'})};"
             "['cat-search','cat-filter','family-filter'].forEach(function(i){var e=document.getElementById(i);"
             "if(e){e.addEventListener('input',u);e.addEventListener('change',u)}})});</script>")
    blocco_ld = f'{LDSTART}\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n  {stile}\n  {LDEND}'
    if LDSTART in s:
        s = s[:s.index(LDSTART)] + blocco_ld + s[s.index(LDEND) + len(LDEND):]
    else:
        i = s.index("</head>")
        s = s[:i] + "  " + blocco_ld + "\n" + s[i:]
    PAGE.write_text(s, encoding="utf-8")
    print(f"catalogo-unitree: {len(sezioni)} famiglie, {sum(map(len, carte.values()))} schede, {len(qa)} FAQ")


if __name__ == "__main__":
    main()
