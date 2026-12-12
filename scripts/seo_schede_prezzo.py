#!/usr/bin/env python3
"""SEO schede prodotto Unitree per le ricerche "unitree <modello> prezzo / price".

Per ogni scheda Unitree italiana (prodotti/unitree-*.html) e inglese
(en/prodotti/unitree-*-en.html), redirect esclusi:
- title con la categoria del prodotto (dai dati prodotto, scripts/schede_regole.py) e, per le
  schede del listino pubblico, il prezzo: "Unitree Go2 Pro robot quadrupede, prezzo: 3.981 € + IVA";
  senza prezzo "Unitree Go2 Pro: robot quadrupede, prezzo | Abra Robotics" /
  "Unitree Go2 Pro quadruped robot: price | Abra Robotics"; entro 60 caratteri se possibile
  (poi 65): prima si toglie la parte tra parentesi del nome, poi "Abra Robotics" diventa "Abra".
  Mai duplicati: chi collide passa alla forma successiva, altrimenti resta il title attuale;
- meta description (e og, twitter) con il prezzo mostrato in pagina: "prezzo X € IVA esclusa" /
  "price: €X excl. VAT", 120-158 caratteri. Mai "da X €" / "from €X" (regola di Nico): nelle schede
  con piu' versioni (VERSIONE_PREZZO) si nomina la versione a cui si riferisce il prezzo e il title resta senza cifra;
- breadcrumb visibile e BreadcrumbList: Home > categoria > Unitree <famiglia> > prodotto;
- Product JSON-LD: mpn = sku e politica resi (solo i fatti di politica-resi.html).
Cobot e AMR: solo title "prezzo/price". Idempotente.
Uso: python3 scripts/seo_schede_prezzo.py  (lanciato anche da regenerate_from_public.py)"""
from __future__ import annotations

import html as H
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from seo_title_desc import seo_desc  # noqa: E402
from schede_regole import NOINDEX_IT, VERSIONE_PREZZO, categoria_title  # noqa: E402

SITE = "https://abrarobotics.com/"
MAX_TITLE = 60
MAX_TITLE_FALLBACK = 65  # oltre, Google taglia: si accorcia il nome (solo nomi lunghi, senza prezzo)

# famiglia -> (etichetta, hub IT, hub EN, categoria del robot: "umanoidi"/"quadrupedi"/None)
FAMILIES = {
    "g1": ("Unitree G1", "g1.html", "en/g1-en.html", "umanoidi"),
    "g1-d": ("Unitree G1-D", "g1-d.html", "en/g1-d-en.html", "umanoidi"),
    "r1": ("Unitree R1", "r1.html", "en/r1-en.html", "umanoidi"),
    "r1-d": ("Unitree R1-D", "r1-d.html", "en/r1-d-en.html", "umanoidi"),
    "h2": ("Unitree H2", "h2.html", "en/h2-en.html", "umanoidi"),
    "go2": ("Unitree Go2", "go2.html", "en/go2-en.html", "quadrupedi"),
    "as2": ("Unitree AS2", "as2.html", "en/as2-en.html", "quadrupedi"),
    "a2": ("Unitree A2", "a2.html", "en/a2-en.html", "quadrupedi"),
    "b2": ("Unitree B2", "b2.html", "en/b2-en.html", "quadrupedi"),
    "z1": ("Unitree Z1 e D1", "z1.html", "en/z1-en.html", None),
}
FAMILY_LABEL_EN = {"z1": "Unitree Z1 & D1"}

# Politica resi (politica-resi.html): reso entro 14 giorni dal ricevimento, per posta,
# spese di spedizione del reso a carico del cliente, nessuna commissione.
RETURN_POLICY = {
    "@type": "MerchantReturnPolicy",
    "applicableCountry": "IT",
    "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
    "merchantReturnDays": 14,
    "returnMethod": "https://schema.org/ReturnByMail",
    "returnFees": "https://schema.org/ReturnFeesCustomerResponsibility",
}

TAIL_IT = "Configurazione, consegna e supporto in Italia con Abra Robotics."
TAIL_EN = "Configuration, delivery and support from Abra Robotics, Italy."
TAIL_IT_SHORT = "Supporto in Italia con Abra Robotics."
TAIL_EN_SHORT = "Support from Abra Robotics, Italy."


def family_of(slug: str) -> str | None:
    s = slug.replace("-en.html", ".html")
    if re.match(r"unitree-g1-?d-", s) or s.startswith("unitree-g1d"):
        return "g1-d"
    if re.match(r"unitree-r1-a[57]-d-", s) or s in ("unitree-r1-d.html",) or s.startswith("unitree-r1a-d"):
        return "r1-d"
    for prefix, fam in (("unitree-g1", "g1"), ("unitree-r1", "r1"), ("unitree-h2", "h2"), ("unitree-go2", "go2"),
                        ("unitree-as2", "as2"), ("unitree-a2", "a2"), ("unitree-b2", "b2"), ("unitree-arm-z1", "z1"),
                        ("unitree-z1", "z1"), ("unitree-d1", "z1")):
        if s.startswith(prefix):
            return fam
    return None


def fmt_it(p: float) -> str:
    s = f"{p:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s[:-3] if s.endswith(",00") else s


def fmt_en(p: float) -> str:
    s = f"{p:,.2f}"
    return s[:-3] if s.endswith(".00") else s


def price_title(name: str, en: bool) -> str:
    """Title delle schede cobot e AMR: "<Nome> prezzo | Abra Robotics" / "<Name> price | Abra Robotics"."""
    word = "price" if en else "prezzo"
    short = re.sub(r"\s*\([^)]*\)", "", name).strip()
    for cand in (f"{name} {word} | Abra Robotics", f"{name} {word} | Abra", f"{short} {word}"):
        if len(cand) <= MAX_TITLE:
            return cand
    if len(f"{name} {word}") <= MAX_TITLE_FALLBACK:
        return f"{name} {word}"
    return _cut(short, lambda n: f"{n} {word}")


def _cut(short: str, fmt) -> str:
    """Nome ancora troppo lungo: tolgo la variante dopo "/" e la parola NVIDIA, poi parole dalla fine (mai a meta')."""
    for cut in (r"\s*/\s*\S+", r"\bNVIDIA\s+"):
        short = re.sub(cut, " " if "/" in cut else "", short, count=1).strip()
        short = re.sub(r"\s+", " ", short)
        if len(fmt(short)) <= MAX_TITLE:
            return fmt(short)
    words = short.split()
    while len(words) > 2 and len(fmt(" ".join(words))) > MAX_TITLE:
        words.pop()
    while words and words[-1].lower() in {"/", "-", "con", "e", "di", "per", "with", "and", "for"}:
        words.pop()
    return fmt(" ".join(words) or short)


GENERIC_CAT_WORDS = {"robot", "robotic", "robotico", "robotica", "sensore", "sensor"}
LISTINO_SLUGS = {v.get("slug", "").split("/")[-1] for v in json.loads((ROOT / "listini/pubblico/end-user.json").read_text(encoding="utf-8")).values() if isinstance(v, dict)}
# schede "prezzo su richiesta" (es. G1-PLUS, scripts/genera_g1_plus.py): title e meta restano quelli del loro generatore
SU_RICHIESTA_SLUGS = {v.get("slug", "").split("/")[-1] for v in json.loads((ROOT / "listini/pubblico/end-user.json").read_text(encoding="utf-8")).values() if isinstance(v, dict) and v.get("prezzo_su_richiesta")}


def unitree_titles(name: str, slug: str, en: bool, price: float | None = None) -> list[str]:
    """Forme del title di una scheda Unitree, dalla migliore: nome, categoria, prezzo/price, marchio.
    Con prezzo (solo schede del listino pubblico, prezzo verificato in pagina):
    IT "Unitree Go2 Pro robot quadrupede, prezzo: 3.981 € + IVA",
    EN "Unitree Go2 Pro quadruped robot price: €3,981 excl. VAT": chi cerca "<modello> prezzo"
    vede gia' il prezzo nel risultato. Senza prezzo:
    IT "Unitree Go2 Pro: robot quadrupede, prezzo | Abra Robotics",
    EN "Unitree Go2 Pro quadruped robot: price | Abra Robotics"."""
    cat = categoria_title(slug.replace("-en.html", ".html"), en)
    if cat and any(w.lower() in name.lower() for w in cat.split() if w.lower() not in GENERIC_CAT_WORDS):
        cat = None  # categoria gia' nel nome (es. "D1 Robotic Arm", "Pinza Dex1-1", "Helios 5515 Lidar")
    short = re.sub(r"\s*\([^)]*\)", "", name).strip()
    names = [name] + ([short] if short != name else [])
    priced: list[str] = []
    if price:
        n_it, n_en = f"{price:,.0f}".replace(",", "."), f"{price:,.0f}"

        def core_p(n: str, c: str | None, vat: bool) -> str:
            if en:
                return f"{n}{' ' + c if c else ''} price: €{n_en}{' excl. VAT' if vat else ''}"
            return f"{n}{' ' + c.rstrip(' ,') + ',' if c else ''} prezzo: {n_it} €{' + IVA' if vat else ''}"

        # prima sparisce la parte tra parentesi, poi si accettano 65 caratteri, poi sparisce la
        # categoria, infine "+ IVA"; il prezzo resta sempre visibile
        for vat in (True, False):
            for c in ([cat, None] if cat else [None]):
                for limit in (MAX_TITLE, MAX_TITLE_FALLBACK):
                    for n in names:
                        t = core_p(n, c, vat)
                        if len(t) <= limit and t not in priced:
                            priced.append(t)

    def core(n: str, c: str | None = cat) -> str:
        if en:
            return f"{n} {c}: price" if c else f"{n}: price"
        return f"{n}: {c}, prezzo" if c else f"{n}: prezzo"

    # nome lungo: sparisce prima la parte tra parentesi, poi "Abra Robotics" diventa "Abra", poi il marchio,
    # infine la categoria (le varianti con nomi lunghi restano distinte invece di collidere)
    steps = []
    for c in ([cat, None] if cat else [None]):
        steps += [(n, c, "Abra Robotics", MAX_TITLE) for n in names] + [(n, c, "Abra Robotics", MAX_TITLE_FALLBACK) for n in names]
        steps += [(n, c, "Abra", MAX_TITLE_FALLBACK) for n in names] + [(n, c, "", MAX_TITLE_FALLBACK) for n in names]
    cands: list[str] = list(priced)
    for n, c, brand, limit in steps:
        t = f"{core(n, c)} | {brand}" if brand else core(n, c)
        if len(t) <= limit and t not in cands:
            cands.append(t)
    for t in (_cut(short, core), _cut(short, lambda n: core(n, None))):
        if t not in cands:
            cands.append(t)
    return cands


def ld_blocks(s: str):
    for m in re.finditer(r'(<script type="application/ld\+json">)([\s\S]*?)(</script>)', s):
        try:
            yield m, json.loads(m.group(2))
        except ValueError:
            yield m, None


def product_of(s: str):
    for m, j in ld_blocks(s):
        for x in (j if isinstance(j, list) else [j]) if j else []:
            if isinstance(x, dict) and x.get("@type") == "Product":
                return x
    return None


def visible_name(s: str) -> str | None:
    nav = re.search(r'<nav[^>]*class="breadcrumb"[^>]*>([\s\S]*?)</nav>', s) or re.search(r'<nav[^>]*breadcrumb[^>]*>([\s\S]*?)</nav>', s)
    if not nav:
        return None
    spans = re.findall(r"<span>([^<]+)</span>", nav.group(1))
    return H.unescape(spans[-1]).strip() if spans else None


def strip_price_sentences(desc: str, name: str) -> str:
    """Toglie le frasi di prezzo (anche quella generata qui) e la coda standard: resta la descrizione."""
    for tail in (TAIL_IT, TAIL_EN, TAIL_IT_SHORT, TAIL_EN_SHORT):
        desc = desc.replace(tail, " ")
    # niente spezzature dopo "excl." / "IVA" abbreviati: "excl. VAT." resta una frase sola
    parts = re.split(r"(?<=[.!?])(?<!excl\.)(?<!incl\.)\s+", desc.strip())
    keep = [p for p in parts if p and "€" not in p]
    out = " ".join(keep).strip()
    if out.lower().startswith(name.lower()):
        out = out[len(name):].lstrip(" :.—–-")
        out = out[:1].upper() + out[1:]
    return out


# Description IT scritte per il CTR (docs/seo-piano-italia.md, IT-4): sostituiscono il testo dopo il prezzo.
# La scheda G1 Air compare per "unitree g1 prezzo": rimanda a tutte le versioni dell'hub, senza cifre da aggiornare.
DESC_IT = {"unitree-g1.html": "Tutte le versioni G1 con prezzo e consegna nel listino pubblico; assistenza in Italia."}


# Schede con piu' versioni (schede_regole.VERSIONE_PREZZO): la description dice di quale versione e' il
# prezzo, il title non porta cifre (il prezzo della versione base non e' "il prezzo" del modello).


def new_desc(desc: str, name: str, price: float, en: bool, versione: str | None = None) -> str:
    if versione:
        head = (f"{name} price: {versione} at €{fmt_en(price)} excl. VAT." if en
                else f"{name}: {versione} a {fmt_it(price)} € IVA esclusa.")
    else:
        head = f"{name} price: €{fmt_en(price)} excl. VAT." if en else f"{name}: prezzo {fmt_it(price)} € IVA esclusa."
    rest = strip_price_sentences(desc, name)
    text = seo_desc((head + " " + rest).strip())
    if len(text) < 120 and "Abra Robotics" not in text:
        for tail in ((TAIL_EN, TAIL_EN_SHORT) if en else (TAIL_IT, TAIL_IT_SHORT)):
            if len(text) + 1 + len(tail) <= 158:
                return text + " " + tail
    return text


def set_meta(s: str, name: str, value: str) -> str:
    v = H.escape(value, quote=True)
    for rx in (rf'(<meta[^>]*name="{name}"[^>]*content=")[^"]*(")', rf'(<meta[^>]*content=")[^"]*("[^>]*name="{name}")',
               rf'(<meta[^>]*property="{name}"[^>]*content=")[^"]*(")', rf'(<meta[^>]*content=")[^"]*("[^>]*property="{name}")'):
        if re.search(rx, s):
            return re.sub(rx, lambda m: m.group(1) + v + m.group(2), s, count=1)
    return s


def rebuild_breadcrumb(s: str, rel: str, fam: str | None, en: bool, name: str) -> str:
    nav = re.search(r'(<nav[^>]*class="breadcrumb"[^>]*>|<nav[^>]*aria-label="Breadcrumb"[^>]*>)([\s\S]*?)(</nav>)', s)
    if not nav:
        return s
    links = [(h, H.unescape(t).strip()) for h, t in re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', nav.group(2))]
    home = links[0] if links else ("../index-en.html" if en else "../index.html", "Home")
    fam_hubs = {v[2 if en else 1].split("/")[-1] for v in FAMILIES.values()}
    cats = [l for l in links[1:] if l[0].split("/")[-1] not in fam_hubs]
    cat = cats[0] if cats else None
    if fam and FAMILIES[fam][3] and (not cat or cat[0].split("/")[-1].replace("-en", "") in ("index.html", "catalogo-unitree.html", "catalogo.html",
                                                                         "umanoidi.html", "quadrupedi.html")):
        # la categoria segue sempre la famiglia: un Go2 sotto "Umanoidi" (copiato dal modello) era sbagliato
        c = FAMILIES[fam][3]
        cat = (f"../{c}-en.html" if en else f"../{c}.html", ("Humanoids" if c == "umanoidi" else "Quadrupeds") if en else c.capitalize())
    crumbs = [home] + ([cat] if cat else [])
    if fam:
        label = FAMILY_LABEL_EN.get(fam, FAMILIES[fam][0]) if en else FAMILIES[fam][0]
        hub = FAMILIES[fam][2] if en else FAMILIES[fam][1]
        crumbs.append(("../" + hub.split("/")[-1], label))
    sep = '<span class="breadcrumb-sep">›</span>'
    inner = "\n" + "\n".join(f'<a href="{h}">{H.escape(t, quote=False)}</a>\n{sep}' for h, t in crumbs) + f"\n<span>{H.escape(name, quote=False)}</span>\n"
    s = s[:nav.start(2)] + inner + s[nav.end(2):]
    # BreadcrumbList coerente con quello visibile (URL assoluti della stessa lingua)
    base = SITE + ("en/prodotti/" if en else "prodotti/")
    canon = (re.search(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"', s) or re.search(r'<link[^>]*href="([^"]+)"[^>]*rel="canonical"', s))
    canon = canon.group(1) if canon else SITE + rel

    def absu(h: str) -> str:
        if h.startswith("http"):
            return h
        u = base + h
        while "/../" in u:
            u = re.sub(r"[^/]+/\.\./", "", u, count=1)
        return u.replace(SITE + "index.html", SITE)

    items = [{"@type": "ListItem", "position": i + 1, "name": t, "item": absu(h)} for i, (h, t) in enumerate(crumbs)]
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": name, "item": canon})
    bl = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
    done = False
    for m, j in ld_blocks(s):
        if isinstance(j, dict) and j.get("@type") == "BreadcrumbList":
            s = s[:m.start(2)] + "\n" + json.dumps(bl, ensure_ascii=False, indent=2) + "\n" + s[m.end(2):]
            done = True
            break
    if not done:
        s = s.replace("</head>", '<script type="application/ld+json">\n' + json.dumps(bl, ensure_ascii=False, indent=2) + "\n</script>\n</head>", 1)
    return s


def fix_product_ld(s: str) -> str:
    for m, j in ld_blocks(s):
        if not isinstance(j, dict) or j.get("@type") != "Product":
            continue
        changed = False
        if j.get("sku") and not j.get("mpn"):
            j["mpn"] = j["sku"]; changed = True
        img = j.get("image")
        if isinstance(img, str) and not img.startswith("http"):
            j["image"] = SITE + img.lstrip("./"); changed = True
        off = j.get("offers")
        if isinstance(off, dict) and off.get("price") and off.get("hasMerchantReturnPolicy") != RETURN_POLICY:
            off["hasMerchantReturnPolicy"] = RETURN_POLICY; changed = True
        if changed:
            s = s[:m.start(2)] + "\n" + json.dumps(j, ensure_ascii=False, indent=2) + "\n" + s[m.end(2):]
        break
    return s


def page_price(s: str, prod: dict | None, en: bool) -> float | None:
    off = (prod or {}).get("offers")
    try:
        p = float(off.get("price")) if isinstance(off, dict) and off.get("price") else 0.0
    except (TypeError, ValueError):
        p = 0.0
    if p <= 0:
        return None
    body = s.split("</head>", 1)[-1]
    ints = f"{int(p):,}"
    return p if (ints.replace(",", ".") in body or ints in body) else None


def main() -> None:
    pages = []
    for f in sorted((ROOT / "prodotti").glob("*.html")) + sorted((ROOT / "en" / "prodotti").glob("*-en.html")):
        if f.name.startswith("_"):
            continue
        s = f.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in s:
            continue
        pages.append((f, s))
    plan = {}
    for f, s in pages:
        en = f.parent.name == "prodotti" and f.parent.parent.name == "en"
        name = visible_name(s)
        if not name or not (f.name.startswith("unitree-") or f.name.startswith("cobot-") or f.name.startswith("amr-")):
            continue
        if f.name.startswith("unitree-") and "unitree" not in name.lower():
            name = "Unitree " + name
        canon = re.search(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"', s) or re.search(r'<link[^>]*href="([^"]+)"[^>]*rel="canonical"', s)
        if canon and not canon.group(1).endswith("/" + f.name):
            continue  # duplicato con canonical verso un'altra scheda: resta com'e'
        if f.name.replace("-en.html", ".html") in SU_RICHIESTA_SLUGS:
            continue
        # prezzo nel title solo per le schede presenti nel listino pubblico (prezzo verificato)
        price = page_price(s, product_of(s), en) if f.name.startswith("unitree-") and f.name.replace("-en.html", ".html") in LISTINO_SLUGS else None
        if f.name.replace("-en.html", ".html") in VERSIONE_PREZZO:
            price = None
        cands = unitree_titles(name, f.name, en, price) if f.name.startswith("unitree-") else [price_title(name, en)]
        plan[f] = (en, name, cands)
    # mai title duplicati: si parte dai title delle schede che non si toccano; chi collide passa
    # alla forma successiva, e se le ha finite tutte mantiene il title attuale
    def cur_title(s: str) -> str:
        m = re.search(r"<title>([\s\S]*?)</title>", s)
        return H.unescape(m.group(1)).strip() if m else ""
    used = {cur_title(s) for f, s in pages if f not in plan}
    chosen = {}
    for f, (en, name, cands) in plan.items():
        t = next((c for c in cands if c not in used), None)
        chosen[f] = t
        used.add(t if t else cur_title(dict(pages)[f]))
    stats = {"title": 0, "desc": 0, "breadcrumb": 0, "ld": 0, "collisioni": 0}
    for f, s in pages:
        if f not in plan:
            continue
        o = s
        en, name, _cands = plan[f]
        t = chosen[f]
        rel = f.relative_to(ROOT).as_posix()
        if t:
            m = re.search(r"<title>([\s\S]*?)</title>", s)
            if m and H.unescape(m.group(1)).strip() != t:
                s = s.replace(m.group(0), f"<title>{H.escape(t, quote=False)}</title>", 1)
                s = set_meta(s, "og:title", t)
                stats["title"] += 1
        else:
            stats["collisioni"] += 1
        prod = product_of(s)
        p = page_price(s, prod, en)
        dm = re.search(r'<meta[^>]*name="description"[^>]*content="([^"]*)"', s) or re.search(r'<meta[^>]*content="([^"]*)"[^>]*name="description"', s)
        if p and dm:
            nd = new_desc(DESC_IT.get(f.name) if not en and f.name in DESC_IT else H.unescape(dm.group(1)), name, p, en,
                          VERSIONE_PREZZO.get(f.name.replace("-en.html", ".html")))
            tw = (re.search(r'<meta[^>]*name="twitter:description"[^>]*content="([^"]*)"', s)
                  or re.search(r'<meta[^>]*content="([^"]*)"[^>]*name="twitter:description"', s))
            if nd != H.unescape(dm.group(1)) or (tw and H.unescape(tw.group(1)) != nd):
                s = set_meta(set_meta(set_meta(s, "description", nd), "og:description", nd), "twitter:description", nd)
                stats["desc"] += 1
        if f.name.startswith("unitree-"):
            b = rebuild_breadcrumb(s, rel, family_of(f.name), en, name)
            if b != s:
                s = b; stats["breadcrumb"] += 1
            l = fix_product_ld(s)
            if l != s:
                s = l; stats["ld"] += 1
        if s != o:
            f.write_text(s, encoding="utf-8")
    # schede IT tolte dall'indice (schede_regole.NOINDEX_IT): noindex, follow
    for rel in sorted(NOINDEX_IT):
        f = ROOT / rel
        if f.is_file():
            s = f.read_text(encoding="utf-8")
            n = re.sub(r'<meta[^>]*name="robots"[^>]*>', '<meta name="robots" content="noindex, follow">', s, count=1)
            if n != s:
                f.write_text(n, encoding="utf-8")
                stats["noindex"] = stats.get("noindex", 0) + 1
    print("schede prezzo:", stats)


if __name__ == "__main__":
    main()
