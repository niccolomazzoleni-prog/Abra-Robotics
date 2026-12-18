#!/usr/bin/env python3
"""Mini schede prodotto (product-strip) negli articoli del blog che non le hanno, in tutte le lingue.
Le schede si prendono da quelle già pubblicate negli altri articoli della stessa lingua (testo tradotto, prezzo
con nome della versione, immagine e link alla scheda): niente testi o prezzi nuovi.
Prodotti: quelli citati con il link prezzo nell'articolo che hanno già una mini scheda; se sono meno di 2, i
modelli della famiglia dell'articolo. Va prima delle domande frequenti (o delle fonti, o della CTA finale).
Idempotente: salta gli articoli che hanno già una product-strip. Uso: python3 scripts/blog_minischede.py"""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ["", "en/", "de/", "fr/", "es/", "pl/", "nl/", "cs/", "sv/", "da/", "no/", "fi/"]
# famiglia dall'indirizzo dell'articolo -> modelli di ripiego e pagina della testata
FAMILY = [
    (r"go2|cane-robot", ["unitree-go2-air.html", "unitree-go2-pro.html", "unitree-as2-x.html"], "quadrupedi"),
    (r"as2", ["unitree-as2-air.html", "unitree-as2-x.html", "unitree-as2-edu.html"], "quadrupedi"),
    (r"h2", ["unitree-h2-air.html", "unitree-h2-plus.html", "unitree-h2-x.html"], "umanoidi"),
    (r"r1", ["unitree-r1-air.html", "unitree-r1-basic.html", "unitree-r1-edu.html"], "umanoidi"),
    (r"g1|umanoid", ["unitree-g1.html", "unitree-g1-edu-standard.html", "unitree-g1-edu-plus.html"], "umanoidi"),
]
CARD = re.compile(r'<article class="product-card">.*?</article>', re.S)
HEAD = re.compile(r'<div class="product-strip-head">.*?</div>', re.S)


def key(card: str) -> str:
    return re.search(r'href="([^"]+)"', card).group(1).split("/")[-1].replace("-en.html", ".html")


def main() -> None:
    done = 0
    for L in LANGS:
        posts = [p for p in sorted((ROOT / L / "blog").glob("*.html")) if 'http-equiv="refresh"' not in p.read_text(encoding="utf-8")[:5000]]
        lib: dict[str, str] = {}
        heads: list[str] = []
        for p in posts:
            s = p.read_text(encoding="utf-8")
            if "product-strip" not in s:
                continue
            for c in CARD.findall(s):
                price = re.search(r'product-card-price">\s*([^<]*)', c)
                if price and re.search(r"\d", price.group(1)):  # solo schede con un prezzo
                    lib.setdefault(key(c), c)
            heads += HEAD.findall(s)
        for p in posts:
            s = p.read_text(encoding="utf-8")
            if "product-strip" in s or "article-content" not in s:
                continue
            slug = p.stem
            fam = next((f for f in FAMILY if re.search(f[0], slug)), None)
            if not fam:
                continue  # articolo senza un prodotto in vendita (es. GD01)
            body = s.split("article-content", 1)[1]
            cited = [d + ".html" for d in dict.fromkeys(re.findall(r'data-prodotto="([^"]+)"', body))]
            picks = [k for k in cited if k in lib][:3]
            if len(picks) < 2:
                picks += [k for k in fam[1] if k in lib and k not in picks][: 3 - len(picks)]
            if not picks:
                continue
            head = next((h for h in heads if fam[2] in h), heads[0])
            strip = ('<div class="product-strip" aria-label="Prodotti">\n' + head + '\n<div class="product-strip-grid">\n'
                     + "\n".join(lib[k] for k in picks) + "\n</div></div>\n")
            for anchor in ('<section class="article-faq">', '<section class="article-references">', '<div class="article-cta">'):
                if anchor in s:
                    s = s.replace(anchor, strip + anchor, 1)
                    break
            else:
                continue
            p.write_text(s, encoding="utf-8")
            done += 1
            print(f"{L or 'it/'}{slug}: {', '.join(k[:-5] for k in picks)}")
    print("articoli con mini schede aggiunte:", done)


if __name__ == "__main__":
    main()
