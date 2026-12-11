# -*- coding: utf-8 -*-
"""Versioni e prezzi dell'Unitree G1+ (usati da genera_g1_plus.py, in tutte le lingue della scheda).

Fonte delle versioni: portale partner Eagle Robotics (filiera Unitree), 11/12/2026: 19 configurazioni
ufficiali Unitree (G1+ Basic, EDU Standard, EDU Plus, EDU Professional A-I senza C/D, EDU Ultimate A-I).
Prezzi:
- Listino (barrato) = prezzo minimo pubblicizzabile (MAP) della configurazione, 11/12/2026.
- Prezzo Abra = MAP - 6%, la regola di tutto il listino pubblico (decisione di Gio, 11/12/2026).
Mani e pinze: sempre in coppia, con telecamera da polso (dati del portale).
"""
from __future__ import annotations

SCONTO = 0.94

# (chiave, nome, base, mano: (nome, tipo "h" mano / "g" pinza, tattile, avanzata) o None, MAP)
_RAW = [
    ("basic", "G1+", "basic", None, 23415.27),
    ("std", "G1+ EDU Standard", "std", None, 42771.89),
    ("plus", "G1+ EDU Plus", "plus", None, 52138.00),
    ("pro_h", "G1+ EDU Professional H", "std", ("Dex1-1 Plus", "g", False, False), 44176.80),
    ("pro_g", "G1+ EDU Professional G", "std", ("Dex2/5", "h", False, False), 45238.30),
    ("pro_e", "G1+ EDU Professional E", "std", ("BrainCo Revo 2 Basic", "h", False, False), 54167.32),
    ("pro_a", "G1+ EDU Professional A", "std", ("Dex3-1", "h", False, False), 58382.07),
    ("pro_f", "G1+ EDU Professional F", "std", ("BrainCo Revo 2 Touch", "h", True, False), 60411.39),
    ("pro_b", "G1+ EDU Professional B", "std", ("Dex3-1", "h", True, False), 61504.10),
    ("pro_i", "G1+ EDU Professional I", "std", ("WuJi Hand 2", "h", False, False), 89602.42),
    ("ult_h", "G1+ EDU Ultimate H", "plus", ("Dex1-1", "g", False, True), 53542.91),
    ("ult_g", "G1+ EDU Ultimate G", "plus", ("Dex2/5", "h", False, False), 54604.40),
    ("ult_e", "G1+ EDU Ultimate E", "plus", ("BrainCo Revo 2 Basic", "h", False, False), 63533.43),
    ("ult_a", "G1+ EDU Ultimate A", "plus", ("Dex3-1", "h", False, False), 67748.17),
    ("ult_f", "G1+ EDU Ultimate F", "plus", ("BrainCo Revo 2 Touch", "h", True, False), 69777.50),
    ("ult_b", "G1+ EDU Ultimate B", "plus", ("Dex3-1", "h", True, False), 70870.21),
    ("ult_c", "G1+ EDU Ultimate C", "plus", ("Inspire DFQ", "h", False, False), 70870.21),
    ("ult_d", "G1+ EDU Ultimate D", "plus", ("Inspire E2", "h", True, False), 77114.28),
    ("ult_i", "G1+ EDU Ultimate I", "plus", ("WuJi Hand 2", "h", False, False), 98968.53),
]
# (chiave, nome, base, mano, prezzo Abra, listino)
CONFIGS = [(k, n, b, h, round(m * SCONTO, 2), m) for k, n, b, h, m in _RAW]
P_BASIC = CONFIGS[0][4]
P_STD = CONFIGS[1][4]
P_TOP = max(c[4] for c in CONFIGS)
P_LOW_HANDS = min(c[4] for c in CONFIGS if c[3])

PR = {
"it": {
    "title": "Unitree G1+ (G1 Plus): specifiche e prezzo",
    "desc": "Unitree G1+ (G1 Plus) da {basic} IVA esclusa: testa a 2 DoF, coppia +110% a spalle e vita, doppia visione, 6 microfoni. Specifiche ufficiali e 19 versioni.",
    "price": "da {basic} IVA esclusa",
    "price_note": "Prezzi IVA esclusa, scontati dal prezzo di listino barrato e soggetti a variazioni. Versione, spedizione e consegna si confermano nel preventivo scritto: 60 giorni dalla conferma d'ordine, prima se il prodotto è disponibile a magazzino.",
    "cfg_h2": "Versioni e prezzi del G1+",
    "cfg_intro": "Diciannove versioni ufficiali Unitree: G1+, G1+ EDU Standard ed EDU Plus, poi le EDU Professional (EDU Standard con mani o pinze) e le EDU Ultimate (EDU Plus con mani o pinze). Mani e pinze sono sempre in coppia, con telecamera da polso.",
    "cols": ("Versione", "Cosa comprende", "Prezzo (IVA esclusa)"),
    "was": "Prezzo di listino",
    "faq": "Da {basic} IVA esclusa per il G1+. Il G1+ EDU Standard, con l'SDK e il modulo di calcolo da 100 TOPS, costa {std}; con mani o pinze si va da {low} a {top} (EDU Ultimate I con mani WuJi Hand 2). Il prezzo finale si conferma nel preventivo scritto.",
    "base": {"basic": "versione base, senza SDK", "std": "G1+ con modulo di calcolo da 100 TOPS e SDK", "plus": "EDU Standard con vita a 3 DoF e polsi articolati (31 DoF)"},
    "w": {"h": "mani", "g": "pinze", "tac": "tattili", "adv": "versione avanzata"},
    "sec": ("Versioni base", "EDU Professional", "EDU Ultimate"),
},
"en": {
    "title": "Unitree G1+ (G1 Plus): specs and price",
    "desc": "Unitree G1+ (G1 Plus) from {basic} excl. VAT: 2-DoF head, +110% shoulder and waist torque, dual vision, 6 microphones. Official specs and 19 versions.",
    "price": "from {basic} excl. VAT",
    "price_note": "Prices excl. VAT, discounted from the struck-through list price and subject to change. Version, shipping and delivery are confirmed in the written quote: 60 days from order confirmation, sooner if in stock.",
    "cfg_h2": "G1+ versions and prices",
    "cfg_intro": "Nineteen official Unitree versions: G1+, G1+ EDU Standard and EDU Plus, then EDU Professional (EDU Standard with hands or grippers) and EDU Ultimate (EDU Plus with hands or grippers). Hands and grippers always come as a pair, with a wrist camera.",
    "cols": ("Version", "What it includes", "Price (excl. VAT)"),
    "was": "List price",
    "faq": "From {basic} excl. VAT for the G1+. The G1+ EDU Standard, with the SDK and the 100 TOPS compute module, costs {std}; with hands or grippers prices range from {low} to {top} (EDU Ultimate I with WuJi Hand 2 hands). The final price is confirmed in the written quote.",
    "base": {"basic": "base version, no SDK", "std": "G1+ with 100 TOPS compute module and SDK", "plus": "EDU Standard with 3-DoF waist and articulated wrists (31 DoF)"},
    "w": {"h": "hands", "g": "grippers", "tac": "tactile", "adv": "advanced version"},
    "sec": ("Base versions", "EDU Professional", "EDU Ultimate"),
},
"de": {
    "title": "Unitree G1+ (G1 Plus): Technische Daten und Preis",
    "desc": "Unitree G1+ (G1 Plus) ab {basic} zzgl. MwSt.: Kopf mit 2 Freiheitsgraden, +110 % Drehmoment an Schulter und Hüfte, 6 Mikrofone. Herstellerdaten und 19 Versionen.",
    "price_note": "Preise zzgl. MwSt., rabattiert gegenüber dem durchgestrichenen Listenpreis, Änderungen vorbehalten. Version, Versand und Lieferung bestätigen wir im schriftlichen Angebot.",
    "cfg_h2": "Versionen und Preise des G1+",
    "cfg_intro": "Neunzehn offizielle Unitree-Versionen: G1+, G1+ EDU Standard und EDU Plus, dazu EDU Professional (EDU Standard mit Händen oder Greifern) und EDU Ultimate (EDU Plus mit Händen oder Greifern). Hände und Greifer immer als Paar, mit Handgelenkkamera.",
    "cols": ("Version", "Lieferumfang", "Preis (zzgl. MwSt.)"),
    "was": "Listenpreis",
    "faq": "Ab {basic} zzgl. MwSt. für den G1+. Der G1+ EDU Standard mit SDK und 100-TOPS-Rechenmodul kostet {std}; mit Händen oder Greifern reichen die Preise von {low} bis {top} (EDU Ultimate I mit WuJi Hand 2). Den Endpreis bestätigen wir im schriftlichen Angebot.",
    "base": {"basic": "Basisversion, ohne SDK", "std": "G1+ mit 100-TOPS-Rechenmodul und SDK", "plus": "EDU Standard mit 3-DoF-Hüfte und beweglichen Handgelenken (31 DoF)"},
    "w": {"h": "Hände", "g": "Greifer", "tac": "taktil", "adv": "erweiterte Version"},
    "sec": ("Basisversionen", "EDU Professional", "EDU Ultimate"),
},
"fr": {
    "title": "Unitree G1+ (G1 Plus) : caractéristiques et prix",
    "desc": "Unitree G1+ (G1 Plus) dès {basic} HT : tête à 2 degrés de liberté, couple épaules et taille +110 %, double vision, 6 micros. Fiche officielle et 19 versions.",
    "price_note": "Prix HT, remisés par rapport au prix catalogue barré, susceptibles d'évoluer. Version, transport et livraison sont confirmés dans le devis écrit.",
    "cfg_h2": "Versions et prix du G1+",
    "cfg_intro": "Dix-neuf versions officielles Unitree : G1+, G1+ EDU Standard et EDU Plus, puis EDU Professional (EDU Standard avec mains ou pinces) et EDU Ultimate (EDU Plus avec mains ou pinces). Mains et pinces toujours par paire, avec caméra au poignet.",
    "cols": ("Version", "Contenu", "Prix (HT)"),
    "was": "Prix catalogue",
    "faq": "Dès {basic} HT pour le G1+. Le G1+ EDU Standard, avec le SDK et le module de calcul de 100 TOPS, coûte {std} ; avec mains ou pinces, de {low} à {top} (EDU Ultimate I avec mains WuJi Hand 2). Le prix final est confirmé dans le devis écrit.",
    "base": {"basic": "version de base, sans SDK", "std": "G1+ avec module de calcul 100 TOPS et SDK", "plus": "EDU Standard avec taille à 3 DDL et poignets articulés (31 DDL)"},
    "w": {"h": "mains", "g": "pinces", "tac": "tactiles", "adv": "version avancée"},
    "sec": ("Versions de base", "EDU Professional", "EDU Ultimate"),
},
"nl": {
    "title": "Unitree G1+ (G1 Plus): specificaties en prijs",
    "desc": "Unitree G1+ (G1 Plus) vanaf {basic} excl. btw: hoofd met 2 vrijheidsgraden, +110% koppel in schouders en taille, 6 microfoons. Officiële specificaties en 19 versies.",
    "price_note": "Prijzen excl. btw, afgeprijsd ten opzichte van de doorgestreepte catalogusprijs en onder voorbehoud. Versie, verzending en levering bevestigen we in de schriftelijke offerte.",
    "cfg_h2": "Versies en prijzen van de G1+",
    "cfg_intro": "Negentien officiële Unitree-versies: G1+, G1+ EDU Standard en EDU Plus, daarna EDU Professional (EDU Standard met handen of grijpers) en EDU Ultimate (EDU Plus met handen of grijpers). Handen en grijpers altijd per paar, met polscamera.",
    "cols": ("Versie", "Inhoud", "Prijs (excl. btw)"),
    "was": "Catalogusprijs",
    "faq": "Vanaf {basic} excl. btw voor de G1+. De G1+ EDU Standard, met SDK en rekenmodule van 100 TOPS, kost {std}; met handen of grijpers van {low} tot {top} (EDU Ultimate I met WuJi Hand 2). De eindprijs bevestigen we in de schriftelijke offerte.",
    "base": {"basic": "basisversie, zonder SDK", "std": "G1+ met rekenmodule van 100 TOPS en SDK", "plus": "EDU Standard met taille van 3 DoF en beweegbare polsen (31 DoF)"},
    "w": {"h": "handen", "g": "grijpers", "tac": "tactiel", "adv": "geavanceerde versie"},
    "sec": ("Basisversies", "EDU Professional", "EDU Ultimate"),
},
"da": {
    "title": "Unitree G1+ (G1 Plus): specifikationer og pris",
    "desc": "Unitree G1+ (G1 Plus) fra {basic} ekskl. moms: hoved med 2 frihedsgrader, +110 % moment i skuldre og talje, 6 mikrofoner. Officielle data og 19 versioner.",
    "price_note": "Priser ekskl. moms, nedsat i forhold til den overstregede listepris og med forbehold for ændringer. Version, fragt og levering bekræftes i det skriftlige tilbud.",
    "cfg_h2": "G1+: versioner og priser",
    "cfg_intro": "Nitten officielle Unitree-versioner: G1+, G1+ EDU Standard og EDU Plus, derefter EDU Professional (EDU Standard med hænder eller gribere) og EDU Ultimate (EDU Plus med hænder eller gribere). Hænder og gribere altid parvis, med håndledskamera.",
    "cols": ("Version", "Indhold", "Pris (ekskl. moms)"),
    "was": "Listepris",
    "faq": "Fra {basic} ekskl. moms for G1+. G1+ EDU Standard med SDK og et regnemodul på 100 TOPS koster {std}; med hænder eller gribere fra {low} til {top} (EDU Ultimate I med WuJi Hand 2). Den endelige pris bekræftes i det skriftlige tilbud.",
    "base": {"basic": "basisversion, uden SDK", "std": "G1+ med regnemodul på 100 TOPS og SDK", "plus": "EDU Standard med talje på 3 DoF og bevægelige håndled (31 DoF)"},
    "w": {"h": "hænder", "g": "gribere", "tac": "taktile", "adv": "avanceret version"},
    "sec": ("Basisversioner", "EDU Professional", "EDU Ultimate"),
},
"sv": {
    "title": "Unitree G1+ (G1 Plus): specifikationer och pris",
    "desc": "Unitree G1+ (G1 Plus) från {basic} exkl. moms: huvud med 2 frihetsgrader, +110 % vridmoment i axlar och midja, 6 mikrofoner. Officiella data och 19 versioner.",
    "price_note": "Priser exkl. moms, rabatterade mot det överstrukna listpriset och med reservation för ändringar. Version, frakt och leverans bekräftas i den skriftliga offerten.",
    "cfg_h2": "G1+: versioner och priser",
    "cfg_intro": "Nitton officiella Unitree-versioner: G1+, G1+ EDU Standard och EDU Plus, sedan EDU Professional (EDU Standard med händer eller gripdon) och EDU Ultimate (EDU Plus med händer eller gripdon). Händer och gripdon alltid i par, med handledskamera.",
    "cols": ("Version", "Innehåll", "Pris (exkl. moms)"),
    "was": "Listpris",
    "faq": "Från {basic} exkl. moms för G1+. G1+ EDU Standard med SDK och en beräkningsmodul på 100 TOPS kostar {std}; med händer eller gripdon från {low} till {top} (EDU Ultimate I med WuJi Hand 2). Slutpriset bekräftas i den skriftliga offerten.",
    "base": {"basic": "basversion, utan SDK", "std": "G1+ med beräkningsmodul på 100 TOPS och SDK", "plus": "EDU Standard med midja på 3 DoF och rörliga handleder (31 DoF)"},
    "w": {"h": "händer", "g": "gripdon", "tac": "taktila", "adv": "avancerad version"},
    "sec": ("Basversioner", "EDU Professional", "EDU Ultimate"),
},
"no": {
    "title": "Unitree G1+ (G1 Plus): spesifikasjoner og pris",
    "desc": "Unitree G1+ (G1 Plus) fra {basic} eks. mva.: hode med 2 frihetsgrader, +110 % dreiemoment i skuldre og midje, 6 mikrofoner. Offisielle data og 19 versjoner.",
    "price_note": "Priser eks. mva., rabattert mot den overstrøkne listeprisen og med forbehold om endringer. Versjon, frakt og levering bekreftes i det skriftlige tilbudet.",
    "cfg_h2": "G1+: versjoner og priser",
    "cfg_intro": "Nitten offisielle Unitree-versjoner: G1+, G1+ EDU Standard og EDU Plus, deretter EDU Professional (EDU Standard med hender eller gripere) og EDU Ultimate (EDU Plus med hender eller gripere). Hender og gripere alltid i par, med håndleddskamera.",
    "cols": ("Versjon", "Innhold", "Pris (eks. mva.)"),
    "was": "Listepris",
    "faq": "Fra {basic} eks. mva. for G1+. G1+ EDU Standard med SDK og en beregningsmodul på 100 TOPS koster {std}; med hender eller gripere fra {low} til {top} (EDU Ultimate I med WuJi Hand 2). Endelig pris bekreftes i det skriftlige tilbudet.",
    "base": {"basic": "basisversjon, uten SDK", "std": "G1+ med beregningsmodul på 100 TOPS og SDK", "plus": "EDU Standard med midje på 3 DoF og bevegelige håndledd (31 DoF)"},
    "w": {"h": "hender", "g": "gripere", "tac": "taktile", "adv": "avansert versjon"},
    "sec": ("Basisversjoner", "EDU Professional", "EDU Ultimate"),
},
"fi": {
    "title": "Unitree G1+ (G1 Plus): tekniset tiedot ja hinta",
    "desc": "Unitree G1+ (G1 Plus) alkaen {basic} alv 0 %: pää 2 vapausasteella, +110 % vääntö olkapäissä ja vyötäröllä, 6 mikrofonia. Viralliset tiedot ja 19 versiota.",
    "price_note": "Hinnat alv 0 %, alennettu yliviivatusta listahinnasta, muutokset mahdollisia. Versio, rahti ja toimitus vahvistetaan kirjallisessa tarjouksessa.",
    "cfg_h2": "G1+:n versiot ja hinnat",
    "cfg_intro": "Yhdeksäntoista virallista Unitree-versiota: G1+, G1+ EDU Standard ja EDU Plus sekä EDU Professional (EDU Standard käsillä tai tarttujilla) ja EDU Ultimate (EDU Plus käsillä tai tarttujilla). Kädet ja tarttujat aina parina, rannekameran kanssa.",
    "cols": ("Versio", "Sisältö", "Hinta (alv 0 %)"),
    "was": "Listahinta",
    "faq": "G1+ alkaen {basic} alv 0 %. G1+ EDU Standard, jossa on SDK ja 100 TOPS:n laskentamoduuli, maksaa {std}; käsillä tai tarttujilla hinnat ovat {low}–{top} (EDU Ultimate I WuJi Hand 2 -käsillä). Lopullinen hinta vahvistetaan kirjallisessa tarjouksessa.",
    "base": {"basic": "perusversio, ei SDK:ta", "std": "G1+, 100 TOPS:n laskentamoduuli ja SDK", "plus": "EDU Standard, 3 DoF:n vyötärö ja nivelletyt ranteet (31 DoF)"},
    "w": {"h": "kädet", "g": "tarttujat", "tac": "tuntoanturein", "adv": "edistynyt versio"},
    "sec": ("Perusversiot", "EDU Professional", "EDU Ultimate"),
},
"es": {
    "title": "Unitree G1+ (G1 Plus): especificaciones y precio",
    "desc": "Unitree G1+ (G1 Plus) desde {basic} sin IVA: cabeza de 2 grados de libertad, +110 % de par en hombros y cintura, 6 micrófonos. Datos oficiales y 19 versiones.",
    "price_note": "Precios sin IVA, con descuento sobre el precio de catálogo tachado y sujetos a cambios. Versión, transporte y entrega se confirman en el presupuesto escrito.",
    "cfg_h2": "Versiones y precios del G1+",
    "cfg_intro": "Diecinueve versiones oficiales de Unitree: G1+, G1+ EDU Standard y EDU Plus, y después EDU Professional (EDU Standard con manos o pinzas) y EDU Ultimate (EDU Plus con manos o pinzas). Manos y pinzas siempre por pares, con cámara de muñeca.",
    "cols": ("Versión", "Qué incluye", "Precio (sin IVA)"),
    "was": "Precio de catálogo",
    "faq": "Desde {basic} sin IVA para el G1+. El G1+ EDU Standard, con el SDK y el módulo de cálculo de 100 TOPS, cuesta {std}; con manos o pinzas, de {low} a {top} (EDU Ultimate I con manos WuJi Hand 2). El precio final se confirma en el presupuesto escrito.",
    "base": {"basic": "versión base, sin SDK", "std": "G1+ con módulo de cálculo de 100 TOPS y SDK", "plus": "EDU Standard con cintura de 3 GDL y muñecas articuladas (31 GDL)"},
    "w": {"h": "manos", "g": "pinzas", "tac": "táctiles", "adv": "versión avanzada"},
    "sec": ("Versiones base", "EDU Professional", "EDU Ultimate"),
},
"pl": {
    "title": "Unitree G1+ (G1 Plus): specyfikacja i cena",
    "desc": "Unitree G1+ (G1 Plus) od {basic} netto: głowa o 2 stopniach swobody, +110% momentu w barkach i talii, 6 mikrofonów. Oficjalne dane i 19 wersji.",
    "price_note": "Ceny netto, obniżone względem przekreślonej ceny katalogowej, mogą ulec zmianie. Wersję, transport i dostawę potwierdzamy w pisemnej ofercie.",
    "cfg_h2": "Wersje i ceny G1+",
    "cfg_intro": "Dziewiętnaście oficjalnych wersji Unitree: G1+, G1+ EDU Standard i EDU Plus, a dalej EDU Professional (EDU Standard z dłońmi lub chwytakami) i EDU Ultimate (EDU Plus z dłońmi lub chwytakami). Dłonie i chwytaki zawsze w parze, z kamerą na nadgarstku.",
    "cols": ("Wersja", "Zawartość", "Cena (netto)"),
    "was": "Cena katalogowa",
    "faq": "Od {basic} netto za G1+. G1+ EDU Standard z SDK i modułem obliczeniowym 100 TOPS kosztuje {std}; z dłońmi lub chwytakami od {low} do {top} (EDU Ultimate I z dłońmi WuJi Hand 2). Cenę końcową potwierdzamy w pisemnej ofercie.",
    "base": {"basic": "wersja podstawowa, bez SDK", "std": "G1+ z modułem obliczeniowym 100 TOPS i SDK", "plus": "EDU Standard z talią 3 DoF i ruchomymi nadgarstkami (31 DoF)"},
    "w": {"h": "dłonie", "g": "chwytaki", "tac": "dotykowe", "adv": "wersja zaawansowana"},
    "sec": ("Wersje podstawowe", "EDU Professional", "EDU Ultimate"),
},
"cs": {
    "title": "Unitree G1+ (G1 Plus): specifikace a cena",
    "desc": "Unitree G1+ (G1 Plus) od {basic} bez DPH: hlava se 2 stupni volnosti, +110 % točivého momentu v ramenou a pasu, 6 mikrofonů. Oficiální data a 19 verzí.",
    "price_note": "Ceny bez DPH, se slevou z přeškrtnuté ceníkové ceny, změny vyhrazeny. Verzi, dopravu a dodání potvrdíme v písemné nabídce.",
    "cfg_h2": "Verze a ceny G1+",
    "cfg_intro": "Devatenáct oficiálních verzí Unitree: G1+, G1+ EDU Standard a EDU Plus, dále EDU Professional (EDU Standard s rukama nebo chapadly) a EDU Ultimate (EDU Plus s rukama nebo chapadly). Ruce a chapadla vždy v páru, s kamerou na zápěstí.",
    "cols": ("Verze", "Obsah", "Cena (bez DPH)"),
    "was": "Ceníková cena",
    "faq": "Od {basic} bez DPH za G1+. G1+ EDU Standard se SDK a výpočetním modulem 100 TOPS stojí {std}; s rukama nebo chapadly od {low} do {top} (EDU Ultimate I s rukama WuJi Hand 2). Konečnou cenu potvrdíme v písemné nabídce.",
    "base": {"basic": "základní verze, bez SDK", "std": "G1+ s výpočetním modulem 100 TOPS a SDK", "plus": "EDU Standard s pasem 3 DoF a pohyblivými zápěstími (31 DoF)"},
    "w": {"h": "ruce", "g": "chapadla", "tac": "taktilní", "adv": "pokročilá verze"},
    "sec": ("Základní verze", "EDU Professional", "EDU Ultimate"),
},
}


def contenuto(code: str, base: str, hand) -> str:
    """Cosa comprende una versione, nella lingua della pagina."""
    t = PR[code]
    if hand is None:
        return t["base"][base]
    name, kind, tac, adv = hand
    extra = [t["w"]["tac"]] if tac else []
    if adv:
        extra.append(t["w"]["adv"])
    on = "EDU Standard" if base == "std" else "EDU Plus"
    return f'{on} + {t["w"][kind]} {name} ×2' + (f' ({", ".join(extra)})' if extra else "")


def applica(T: dict, fmt_of) -> None:
    """Sostituisce titolo, description, prezzo, nota e risposta FAQ sul prezzo nei testi della scheda."""
    for code, t in T.items():
        f = fmt_of(code)
        v = {"basic": f(P_BASIC), "std": f(P_STD), "low": f(P_LOW_HANDS), "top": f(P_TOP)}
        pr = PR[code]
        t["title"] = pr["title"]
        t["desc"] = pr["desc"].format(**v)
        t["price_note"] = pr["price_note"]
        q = t["faq"][0][0]
        t["faq"][0] = (q, pr["faq"].format(**v))
