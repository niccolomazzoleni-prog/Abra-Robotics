#!/usr/bin/env python3
"""Blocco «Unitree <modello> in breve» negli hub italiani dei modelli (g1.html, go2.html, ...).

Risposte secche subito sotto la hero (cos'è, prezzo, versioni, specifiche, consegna, chi lo vende),
pensate per i riquadri di Google e per gli LLM. Dati da genera_hub_modelli.py (FAMILIES) e dal
listino pubblico. Idempotente: sostituisce il blocco tra i marcatori. Richiamato da genera_hub_modelli.py.

Uso: python3 scripts/hub_in_breve.py
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from genera_hub_modelli import CONSEGNA_IT, FAMILIES, ROOT, eur, load, split  # noqa: E402

START, END = "<!-- in-breve:start -->", "<!-- in-breve:end -->"
CSS = ("<style>.hm-breve dl{display:grid;margin:0;border-top:1px solid var(--gray-200)}"
       ".hm-breve dl>div{display:grid;grid-template-columns:200px 1fr;gap:16px;padding:12px 0;border-bottom:1px solid var(--gray-200)}"
       ".hm-breve dt{font-weight:700}.hm-breve dd{margin:0;color:var(--gray-600)}"
       "@media(max-width:640px){.hm-breve dl>div{grid-template-columns:1fr;gap:4px}}</style>")
VENDE = ("Abra Robotics (Portogruaro, VE), parte della filiera di distribuzione Unitree Italia: fattura italiana, "
         "garanzia, assistenza tecnica e formazione in Italia.")


def blocco(f: dict, rows: list[dict]) -> str:
    name = f["name"]
    prezzi = [r["price"] for r in rows if r["price"]]
    spec = "; ".join(f"{s[0]}: {split(s[2], False)}" for s in f["specs"][:4] if s[0])
    # versioni di questa famiglia (le voci «come scegliere» che rimandano a un'altra famiglia restano fuori)
    altre = {g["name"] for k, g in FAMILIES.items() if g is not f}
    versioni = [a for a, _ in f["choose_it"] if a not in altre]
    voci = [("Cos'è", f"{f.get('type_it', 'Robot')} di Unitree Robotics. {f['what_it']}")]
    if prezzi:
        voci.append(("Prezzo in Italia", f"da {eur(min(prezzi), False)} € a {eur(max(prezzi), False)} € IVA esclusa, "
                                         "spedizione e dazio inclusi."))
    voci.append(("Versioni", f"{len(prezzi)} a listino: " + ", ".join(versioni) + "."))
    if spec:
        voci.append(("Specifiche chiave", spec + "."))
    voci += [("Consegna", CONSEGNA_IT), ("Chi lo vende in Italia", VENDE)]
    return (f'{START}\n<section class="section hm-breve" style="padding-top:24px"><div class="container">'
            f'<h2>Unitree {html.escape(name)} in breve</h2><dl>'
            + "".join(f"<div><dt>{html.escape(a)}</dt><dd>{html.escape(b)}</dd></div>" for a, b in voci)
            + f"</dl></div></section>\n{CSS}\n{END}\n")


def main() -> None:
    data = load()
    for key, f in FAMILIES.items():
        p = ROOT / f["it_page"]
        if not p.is_file() or not f.get("what_it"):
            continue
        rows = data[key]["robots"] or data[key]["acc"]
        s = p.read_text(encoding="utf-8")
        b = blocco(f, rows)
        if START in s:
            s = s[:s.index(START)] + b + s[s.index(END) + len(END):].lstrip("\n")
        else:
            i = s.index('class="collection-hero"')
            j = s.index("</section>", i) + len("</section>")
            s = s[:j] + "\n" + b + s[j:].lstrip("\n")
        p.write_text(s, encoding="utf-8")
        print(f"{f['it_page']}: in breve")


if __name__ == "__main__":
    main()
