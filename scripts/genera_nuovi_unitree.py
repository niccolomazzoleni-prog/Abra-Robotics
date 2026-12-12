#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Schede dei prodotti Unitree nuovi di dicembre 2026: braccio R1-7a, braccio D2, mano Dex5-S.

Specifiche: SOLO pagine ufficiali Unitree (unitree.com/R1-7a, /D2, /Dex5-S), lette l'11/12/2026.
Versioni e contenuto delle versioni: portale partner Eagle Robotics (filiera Unitree), 11/12/2026.
Prezzi: listino barrato = MAP (prezzo minimo pubblicizzabile); prezzo Abra = MAP - 6%.

Cosa fa (idempotente):
- voci in listini/pubblico/end-user.json e listini/pubblico/catalogo-manifest.json;
- scheda prodotti/<slug> con il generatore del catalogo (genera_catalogo_completo.generate_page);
- tabella "Versioni e prezzi" nella scheda, prima delle specifiche;
- scheda nel catalogo (catalogo-unitree.html), accanto alle altre mani e bracci.
Uso: python3 scripts/genera_nuovi_unitree.py
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import genera_catalogo_completo as gc  # noqa: E402

SCONTO = 0.94
NOTE = "IVA esclusa, spedizione e dazio inclusi"


def eur(x: float) -> str:
    return f"{x:,.0f}".replace(",", ".") + " €"


PRODOTTI = {
    "R1-7A": {
        "slug": "unitree-r1-7a.html", "img": "images/prodotti/2026/unitree-r1-7a.webp",
        "nome": "R1-7a braccio robotico a 7 assi",
        "titolo": "Unitree R1-7a braccio robotico a 7 assi",
        "sottotitolo": "Braccio a 7 assi, carico 3–5 kg, sbraccio 650 mm con mano",
        "descrizione": ("Unitree R1-7a è il braccio robotico a 7 assi di Unitree: carico da 3 a 5 kg, sbraccio di 650 mm con la mano, "
                        "alimentazione 24–60 V, controllo in posizione e in forza con rilevamento delle collisioni. "
                        "Si usa da solo o su As2, con pinze o mani dell'ecosistema Unitree."),
        "specs": [["Gradi di libertà", "7 assi"], ["Carico", "3–5 kg"], ["Sbraccio massimo", "650 mm (con mano)"],
                  ["Alimentazione", "24–60 V"], ["Interfacce", "XT30 + CAN485"], ["Sistema operativo", "Ubuntu"],
                  ["Controllo", "posizione / forza"], ["Retroazione di forza e rilevamento collisioni", "sì"],
                  ["Velocità massima dei giunti", "oltre 180°/s"],
                  ["Nota", "Dati Unitree da verificare con prove sull'applicazione: la rigidezza in posizione dipende dagli algoritmi di controllo"]],
        "punti": ["7 assi, carico 3–5 kg", "Sbraccio 650 mm con la mano", "Controllo in posizione e in forza", "Versione per As2"],
        "intro": ("Undici versioni: il braccio R1-7a da solo o con una pinza o una mano dell'ecosistema Unitree (una per braccio). "
                  "Il braccio è disponibile sinistro o destro. Ogni versione esiste anche per As2, con base adattatore As2: {as2} in più."),
        "versioni": [
            ("R1-7a Standard", "braccio a 7 assi, senza pinza né telecamera", 2575.68),
            ("R1-7a Professional A", "con pinza Dex1-1 Standard", 3043.98),
            ("R1-7a Professional B", "con pinza Dex1-1 Plus e telecamera RGB", 3278.14),
            ("R1-7a Professional I", "con mano Dex2/5", 3808.88),
            ("R1-7a Professional G", "con mano Linker Hand O6 e telecamera RGB", 4370.85),
            ("R1-7a Professional H", "con mano Linker Hand O6 tattile e telecamera RGB", 4605.00),
            ("R1-7a Professional E", "con mano BrainCo Revo 2 Basic e telecamera RGB", 8273.39),
            ("R1-7a Professional C", "con mano Dex3-1 a controllo di forza e telecamera RGB", 10380.77),
            ("R1-7a Professional F", "con mano BrainCo Revo 2 Tactile e telecamera RGB", 11395.43),
            ("R1-7a Professional D", "con mano Dex3-1 tattile a controllo di forza e telecamera RGB", 11941.79),
        ],
        "extra_as2": 117.08,
        "fonte": "https://www.unitree.com/R1-7a",
    },
    "D2": {
        "slug": "unitree-d2.html", "img": "images/prodotti/2026/unitree-d2.webp",
        "nome": "D2 braccio robotico a 7 assi",
        "titolo": "Unitree D2 braccio robotico a 7 assi",
        "sottotitolo": "Braccio interamente in alluminio, 7 assi + pinza, carico 3 kg, per A2 e As2",
        "descrizione": ("Unitree D2 è il braccio a 7 assi con corpo interamente in lega di alluminio: 5,9 kg, carico 3 kg, "
                        "raggio di lavoro di 760 mm con la pinza, controllo a 500 Hz via SDK, host o insegnamento manuale. "
                        "Si monta in verticale, di lato, sospeso o su piattaforma mobile, anche in coppia sull'A2."),
        "specs": [["Gradi di libertà", "7 + 1 pinza"], ["Peso netto", "5,9 kg"], ["Carico", "3 kg"], ["Lunghezza del braccio", "612 mm"],
                  ["Raggio di lavoro con pinza", "760 mm"], ["Materiale", "lega di alluminio"],
                  ["Montaggio", "verticale, laterale, sospeso, su piattaforma mobile"],
                  ["Alimentazione", "36–58 V (batteria)"], ["Potenza", "picco 870 W, tipica ≤60 W"],
                  ["Controllore", "Arm Cortex-M33 a 32 bit integrato"], ["Comunicazione", "UDP / seriale, frequenza di controllo 500 Hz"],
                  ["Interfacce", "XT30, USB-C, Ethernet, RS485"], ["Coppia di picco", "60 N·m (J1–J3), 30 N·m (J4–J5), 10 N·m (J6–J7)"],
                  ["Nota", "Su As2 un solo braccio. Su A2 con due bracci niente movimenti ad alta velocità (indicazione Unitree)"]],
        "punti": ["7 assi + pinza, carico 3 kg", "Corpo in alluminio, 5,9 kg", "Kit per As2 e A2", "Kit doppio braccio per raccolta dati"],
        "intro": "Sette versioni: il braccio D2, il D2 Plus con pinza, i kit di montaggio per As2 e A2 e il kit a doppio braccio per la raccolta dati.",
        "versioni": [
            ("Set accessori D2 doppio braccio per raccolta dati", "supporto verticale da tavolo per due bracci e telecamera di profondità stereo, bracci esclusi", 1170.76),
            ("D2 Standard", "braccio a 7 assi, effettore finale escluso", 6400.17),
            ("D2 Plus", "D2 con pinza Dex1-1 Plus e telecamera da polso", 7570.94),
            ("D2 Plus kit As2", "D2 Plus con base adattatore As2", 7688.01),
            ("D2 Plus kit A2 braccio singolo", "D2 Plus con base adattatore A2 e minuteria", 7688.01),
            ("Kit D2 doppio braccio per raccolta dati", "due bracci D2 Standard, supporto verticale da tavolo e telecamera di profondità stereo; effettori finali esclusi", 13971.11),
            ("D2 Plus kit A2 doppio braccio", "due D2 Plus con base adattatore A2 per doppio braccio", 15376.03),
        ],
        "fonte": "https://www.unitree.com/D2",
    },
    "DEX5-S": {
        "slug": "unitree-dex5-s.html", "img": "images/prodotti/2026/unitree-dex5-s.webp",
        "nome": "Dex5-S mano robotica a 22 gradi di libertà",
        "titolo": "Unitree Dex5-S mano robotica a 22 gradi di libertà",
        "sottotitolo": "22 DoF, 620 g, carico 1 kg continuo e 2 kg di picco, Ethernet T1s a 1000 Hz",
        "descrizione": ("Unitree Dex5-S è la mano a cinque dita con 22 gradi di libertà, tutti protetti dagli urti: 620 g, scocca in "
                        "alluminio, 1 kg di carico continuo e 2 kg di picco, doppio encoder e controllo a 1000 Hz su Ethernet T1s o USB."),
        "specs": [["Gradi di libertà", "22 (pollice 5, indice-medio-anulare 4, mignolo 5)"], ["Protezione dagli urti", "su tutti i 22 giunti"],
                  ["Carico per mano", "1 kg continuo, 2 kg di picco"], ["Dimensioni", "102 × 187 × 26 mm"], ["Peso", "620 g"],
                  ["Materiale della scocca", "lega di alluminio"], ["Encoder", "doppio"], ["Alimentazione", "15–65 V, connettore XT30"],
                  ["Potenza di picco", "200 W"], ["Comunicazione", "2× Ethernet T1s (Gigabit), RS-485 ad alta velocità, USB"],
                  ["Frequenza di controllo", "1000 Hz su Ethernet T1s / USB, 50 Hz su RS-485"],
                  ["Comandi", "posizione, velocità, coppia, rigidezza, smorzamento"],
                  ["Nota", "Prezzo per una mano. La versione Dex5-S Pro con sensori tattili è su richiesta"]],
        "punti": ["22 gradi di libertà", "620 g, carico fino a 2 kg", "Controllo a 1000 Hz", "Protezione dagli urti su tutti i giunti"],
        "intro": "Prezzo per una mano Dex5-S. La versione Dex5-S Pro, con sensori tattili, è su richiesta.",
        "versioni": [("Dex5-S", "una mano a 22 gradi di libertà, senza sensori tattili", 9912.46)],
        "fonte": "https://www.unitree.com/Dex5-S",
    },
}

CSS = """<style id="versioni-css">
.ver-table td.p{white-space:nowrap;font-weight:600}.ver-table td.p s{display:block;font-weight:400;color:var(--gray-600);font-size:.85rem}
.ver-note{font-size:.88rem;color:var(--gray-600);margin-top:10px}
</style>"""


def versioni_html(sku: str, d: dict) -> str:
    rows = "".join(f'<tr><td><strong>{html.escape(n)}</strong></td><td>{html.escape(c)}</td>'
                   f'<td class="p"><s title="Prezzo di listino">{eur(m)}</s>{eur(round(m * SCONTO, 2))}</td></tr>'
                   for n, c, m in d["versioni"])
    intro = d["intro"].format(as2=eur(d.get("extra_as2", 0) * SCONTO))
    return (f'<section id="versioni" class="section"><div class="container"><h2>Versioni e prezzi</h2><p>{html.escape(intro)}</p>'
            f'<div class="hm-wrap"><table class="hm-table ver-table"><thead><tr><th>Versione</th><th>Cosa comprende</th><th>Prezzo (IVA esclusa)</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><p class="ver-note">Prezzi IVA esclusa, scontati dal prezzo di listino barrato e soggetti a variazioni. '
            f'Versione, spedizione e consegna si confermano nel preventivo scritto: 60 giorni dalla conferma d\'ordine, prima se il prodotto è disponibile a magazzino. '
            f'Specifiche: <a href="{d["fonte"]}" target="_blank" rel="noopener">pagina ufficiale Unitree</a>.</p></div></section>\n')


def main() -> None:
    lp = ROOT / "listini/pubblico/end-user.json"
    mp = ROOT / "listini/pubblico/catalogo-manifest.json"
    listino = json.loads(lp.read_text(encoding="utf-8"))
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    for sku, d in PRODOTTI.items():
        low = min(m for n, _c, m in d["versioni"] if not n.startswith("Set accessori"))
        listino[sku] = {"nome": d["nome"], "prezzo_eur": round(low * SCONTO, 2), "note": NOTE, "immagine": d["img"],
                        "slug": d["slug"], "categoria": "MANI_BRACCI", "prezzo_listino_eur": low}
        manifest[sku] = {"titolo": d["titolo"], "sottotitolo": d["sottotitolo"], "descrizione": d["descrizione"],
                         "specs": d["specs"], "punti_chiave": d["punti"], "immagine": d["img"], "categoria": "MANI_BRACCI", "slug": d["slug"]}
    lp.write_text(json.dumps(listino, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    mp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # piu' versioni: il prezzo mostrato e' quello della versione base, che si nomina (mai "a partire da")
    for k, d in PRODOTTI.items():
        if len(d["versioni"]) > 1:
            gc.PRICE_FROM_SKUS.add(k)
            gc.PRICE_BASE_NAME[k] = min((v for v in d["versioni"] if not v[0].startswith("Set accessori")), key=lambda v: v[2])[0]
    for sku, d in PRODOTTI.items():
        gc.FILENAME_MAP[sku] = d["slug"]
        e = listino[sku]
        row = {"sku": sku, "categoria": "MANI_BRACCI", "pubblicabile": "true", "nome_prodotto": d["nome"],
               "prezzo_enduser_eur": f'{e["prezzo_eur"]:.2f}'.replace(".", ","), "prezzo_listino_eur": f'{e["prezzo_listino_eur"]:.2f}'.replace(".", ",")}
        fn = gc.generate_page(row, manifest)
        p = ROOT / "prodotti" / fn
        s = p.read_text(encoding="utf-8")
        s = re.sub(r'<section id="versioni" class="section">[\s\S]*?</section>\n', "", s)
        s = s.replace('<section id="specs"', versioni_html(sku, d) + '<section id="specs"', 1)
        if 'id="versioni-css"' not in s:
            s = s.replace("</head>", CSS + "\n</head>", 1)
        p.write_text(s, encoding="utf-8")
        print("scheda", fn, eur(e["prezzo_eur"]))


if __name__ == "__main__":
    main()
