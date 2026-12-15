#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sezione «Software» prima delle FAQ nelle pagine delle 10 lingue (de fr es nl pl cs sv da no fi).

Collega le pagine modello e la pagina paese alle pagine software della stessa lingua:
- umanoidi G1, G1-D, H2, R1  -> <codice>/humanoid-studio.html  (scripts/genera_hs.py)
- quadrupedi Go2, AS2, A2, B2 -> <codice>/fleet-control.html    (scripts/genera_fleet.py)
- pagina paese (index.html)   -> entrambe
Testi: solo cio' che dicono le due pagine (programmare, simulazione, robot reale; karte, missioni, navigazione).
Rilanciabile: la sezione (id="software") viene riscritta. Lanciato alla fine di genera_lingue.py;
a mano: python3 scripts/hub_software.py
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HS = {"g1": "G1", "g1-d": "G1-D", "h2": "H2", "r1": "R1"}
FC = {"go2": "Go2", "as2": "AS2", "a2": "A2", "b2": "B2"}

# titolo, umanoide, quadrupede, umanoidi (pagina paese), quadrupedi (pagina paese); {hs}/{fc} = link, {n} = modello
T = {
    "de": ("Software",
           "Mit {hs} programmieren Sie den Unitree {n}: Aufgabe beschreiben, in der Simulation testen und messen, dann dasselbe Programm auf den echten Roboter übertragen.",
           "Mit {fc} steuern Sie den Unitree {n} und die ganze Flotte: Karte, Missionen und Navigation an Ihrem Standort.",
           "Mit {hs} programmieren Sie die humanoiden Roboter Unitree G1, G1-D, H2 und R1 und testen jede Aufgabe in der Simulation.",
           "Mit {fc} steuern Sie Flotten von Unitree-Vierbeinern: Karte, Missionen und Navigation."),
    "fr": ("Logiciels",
           "Avec {hs}, vous programmez le Unitree {n} : vous décrivez la tâche, vous l'essayez et la mesurez en simulation, puis le même programme passe au robot réel.",
           "Avec {fc}, vous pilotez le Unitree {n} et toute la flotte : carte, missions et navigation sur votre site.",
           "Avec {hs}, vous programmez les robots humanoïdes Unitree G1, G1-D, H2 et R1 et essayez chaque tâche en simulation.",
           "Avec {fc}, vous gérez des flottes de quadrupèdes Unitree : carte, missions et navigation."),
    "es": ("Software",
           "Con {hs} se programa el Unitree {n}: se describe la tarea, se prueba y se mide en simulación y después el mismo programa pasa al robot real.",
           "Con {fc} se gestiona el Unitree {n} y toda la flota: mapa, misiones y navegación en su planta.",
           "Con {hs} se programan los robots humanoides Unitree G1, G1-D, H2 y R1 y cada tarea se prueba en simulación.",
           "Con {fc} se gestionan flotas de cuadrúpedos Unitree: mapa, misiones y navegación."),
    "nl": ("Software",
           "Met {hs} programmeert u de Unitree {n}: beschrijf de taak, test en meet haar in simulatie en zet daarna hetzelfde programma op de echte robot.",
           "Met {fc} stuurt u de Unitree {n} en de hele vloot aan: kaart, missies en navigatie op uw locatie.",
           "Met {hs} programmeert u de humanoïde robots Unitree G1, G1-D, H2 en R1 en test u elke taak in simulatie.",
           "Met {fc} beheert u vloten van Unitree-viervoeters: kaart, missies en navigatie."),
    "pl": ("Oprogramowanie",
           "W {hs} programuje się Unitree {n}: opisuje zadanie, testuje i mierzy je w symulacji, a potem ten sam program trafia do prawdziwego robota.",
           "{fc} steruje robotem Unitree {n} i całą flotą: mapa, misje i nawigacja w Państwa zakładzie.",
           "W {hs} programuje się roboty humanoidalne Unitree G1, G1-D, H2 i R1 i testuje każde zadanie w symulacji.",
           "{fc} zarządza flotami czworonogów Unitree: mapa, misje i nawigacja."),
    "cs": ("Software",
           "V {hs} naprogramujete Unitree {n}: popíšete úlohu, otestujete a změříte ji v simulaci a stejný program pak přejde na skutečného robota.",
           "{fc} řídí Unitree {n} i celou flotilu: mapa, mise a navigace ve vašem závodě.",
           "V {hs} naprogramujete humanoidní roboty Unitree G1, G1-D, H2 a R1 a každou úlohu otestujete v simulaci.",
           "{fc} řídí flotily čtyřnohých robotů Unitree: mapa, mise a navigace."),
    "sv": ("Programvara",
           "Med {hs} programmerar ni Unitree {n}: beskriv uppgiften, testa och mät den i simulering och kör sedan samma program på den riktiga roboten.",
           "Med {fc} styr ni Unitree {n} och hela flottan: karta, uppdrag och navigering i er anläggning.",
           "Med {hs} programmerar ni Unitrees humanoida robotar G1, G1-D, H2 och R1 och testar varje uppgift i simulering.",
           "Med {fc} hanterar ni flottor av fyrbenta Unitree-robotar: karta, uppdrag och navigering."),
    "da": ("Software",
           "Med {hs} programmerer I Unitree {n}: beskriv opgaven, test og mål den i simulering, og kør derefter det samme program på den rigtige robot.",
           "Med {fc} styrer I Unitree {n} og hele flåden: kort, missioner og navigation på jeres anlæg.",
           "Med {hs} programmerer I Unitrees humanoide robotter G1, G1-D, H2 og R1 og tester hver opgave i simulering.",
           "Med {fc} styrer I flåder af firbenede Unitree-robotter: kort, missioner og navigation."),
    "no": ("Programvare",
           "Med {hs} programmerer dere Unitree {n}: beskriv oppgaven, test og mål den i simulering, og kjør deretter det samme programmet på den ekte roboten.",
           "Med {fc} styrer dere Unitree {n} og hele flåten: kart, oppdrag og navigasjon på anlegget deres.",
           "Med {hs} programmerer dere Unitrees humanoide roboter G1, G1-D, H2 og R1 og tester hver oppgave i simulering.",
           "Med {fc} styrer dere flåter av firbente Unitree-roboter: kart, oppdrag og navigasjon."),
    "fi": ("Ohjelmisto",
           "{hs}-ohjelmistolla ohjelmoitte Unitree {n} -robotin: kuvaatte tehtävän, testaatte ja mittaatte sen simulaatiossa, ja sama ohjelma siirtyy sitten oikealle robotille.",
           "{fc}-ohjelmistolla ohjaatte Unitree {n} -robottia ja koko laivastoa: kartta, tehtävät ja navigointi toimipaikallanne.",
           "{hs}-ohjelmistolla ohjelmoitte Unitree-humanoidirobotit G1, G1-D, H2 ja R1 ja testaatte jokaisen tehtävän simulaatiossa.",
           "{fc}-ohjelmistolla hallitsette Unitree-nelijalkaisrobottien laivastoja: kartta, tehtävät ja navigointi."),
}
LINK_HS = '<a href="humanoid-studio.html">Humanoid Studio</a>'
LINK_FC = '<a href="fleet-control.html">Abra Fleet Control</a>'


def para(t: str, n: str = "") -> str:
    return "<p>" + html.escape(t).replace("{hs}", LINK_HS).replace("{fc}", LINK_FC).replace("{n}", n) + "</p>"


def section(lang: str, key: str | None) -> str:
    title, hs, fc, hs_all, fc_all = T[lang]
    if key is None:
        body = para(hs_all) + para(fc_all)
    elif key in HS:
        body = para(hs, HS[key])
    else:
        body = para(fc, FC[key])
    return f'<section class="section" id="software"><div class="container"><h2>{html.escape(title)}</h2>{body}</div></section>\n'


def apply(p: Path, lang: str, key: str | None) -> bool:
    s = p.read_text(encoding="utf-8")
    s0 = s
    s = re.sub(r'<section class="section" id="software">[\s\S]*?</section>\n?', "", s)
    faq = s.find('<section class="section hm-faq" id="faq"')
    if faq < 0:
        print("  senza FAQ:", p.relative_to(ROOT))
        return False
    s = s[:faq] + section(lang, key) + s[faq:]
    if s != s0:
        p.write_text(s, encoding="utf-8")
    return s != s0


def main() -> None:
    for lang in T:
        if not (ROOT / lang / "humanoid-studio.html").exists() or not (ROOT / lang / "fleet-control.html").exists():
            print("  software: manca la pagina", lang)
            continue
        n = 0
        for key in [None, *HS, *FC]:
            p = ROOT / lang / ("index.html" if key is None else f"unitree-{key}.html")
            if p.exists():
                n += apply(p, lang, key)
        print(f"  software {lang}: {n} pagine aggiornate")


if __name__ == "__main__":
    main()
