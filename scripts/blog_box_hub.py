"""Box di collegamento in testa agli articoli (dopo il primo paragrafo):
- articoli G1 / umanoidi  -> pagina Unitree G1 della stessa lingua
- articoli Go2 / cane robot -> pagina Unitree AS2 (il Go2 serve a proporre l'AS2)
- articoli su Unitree (chi e', ROS 2) -> catalogo / home Unitree della lingua
Idempotente (classe art-hub). Salta se un link alla stessa pagina e' gia' nel primo 30% dell'articolo.
Uso: python3 scripts/blog_box_hub.py (dalla root del repo). Rilanciarlo dopo blog_lingue.py build per i nuovi articoli."""
import re
from pathlib import Path

LANGS = "it en de fr nl da sv no fi es pl cs".split()


def g1(l): return "/g1.html" if l == "it" else "/en/g1-en.html" if l == "en" else f"/{l}/unitree-g1.html"
def as2(l): return "/as2.html" if l == "it" else "/en/as2-en.html" if l == "en" else f"/{l}/unitree-as2.html"
def cat(l): return "/catalogo-unitree.html" if l == "it" else "/en/catalogo-unitree-en.html" if l == "en" else f"/{l}/"


G1 = {
    "it": "<strong>Unitree G1:</strong> versioni, prezzi e specifiche ufficiali sono nella pagina <a href=\"{u}\">Unitree G1</a>.",
    "en": "<strong>Unitree G1:</strong> versions, prices and official specifications are on the <a href=\"{u}\">Unitree G1</a> page.",
    "de": "<strong>Unitree G1:</strong> Versionen, Preise und technische Daten finden Sie auf der Seite <a href=\"{u}\">Unitree G1</a>.",
    "fr": "<strong>Unitree G1 :</strong> versions, prix et caractéristiques officielles sur la page <a href=\"{u}\">Unitree G1</a>.",
    "nl": "<strong>Unitree G1:</strong> versies, prijzen en officiële specificaties staan op de pagina <a href=\"{u}\">Unitree G1</a>.",
    "da": "<strong>Unitree G1:</strong> versioner, priser og officielle specifikationer finder du på siden <a href=\"{u}\">Unitree G1</a>.",
    "sv": "<strong>Unitree G1:</strong> versioner, priser och officiella specifikationer finns på sidan <a href=\"{u}\">Unitree G1</a>.",
    "no": "<strong>Unitree G1:</strong> versjoner, priser og offisielle spesifikasjoner finner du på siden <a href=\"{u}\">Unitree G1</a>.",
    "fi": "<strong>Unitree G1:</strong> versiot, hinnat ja viralliset tekniset tiedot löydät sivulta <a href=\"{u}\">Unitree G1</a>.",
    "es": "<strong>Unitree G1:</strong> versiones, precios y especificaciones oficiales en la página <a href=\"{u}\">Unitree G1</a>.",
    "pl": "<strong>Unitree G1:</strong> wersje, ceny i oficjalne dane techniczne znajdziesz na stronie <a href=\"{u}\">Unitree G1</a>.",
    "cs": "<strong>Unitree G1:</strong> verze, ceny a oficiální technické údaje najdete na stránce <a href=\"{u}\">Unitree G1</a>.",
}
AS2 = {
    "it": "<strong>Per un uso professionale guarda anche l'Unitree AS2.</strong> È il quadrupede Unitree più recente della fascia intermedia: circa 20 kg contro i circa 15 del Go2, prestazioni dinamiche circa doppie secondo Unitree e più carico utile. Le versioni Pro, X ed EDU hanno protezione IP54 e circa 4 ore di autonomia. Versioni e prezzi nella pagina <a href=\"{u}\">Unitree AS2</a>.",
    "en": "<strong>For professional use, look at the Unitree AS2 too.</strong> It is Unitree's newer mid-range quadruped: about 20 kg against about 15 kg for the Go2, roughly twice the dynamic performance according to Unitree, and more payload. The Pro, X and EDU versions have IP54 protection and about 4 hours of battery life. Versions and prices on the <a href=\"{u}\">Unitree AS2</a> page.",
    "de": "<strong>Für den professionellen Einsatz lohnt sich ein Blick auf den Unitree AS2.</strong> Er ist der neuere Vierbeiner der Mittelklasse von Unitree: rund 20 kg statt rund 15 kg beim Go2, laut Unitree etwa doppelte Dynamik und mehr Nutzlast. Die Versionen Pro, X und EDU haben Schutzart IP54 und rund 4 Stunden Laufzeit. Versionen und Preise auf der Seite <a href=\"{u}\">Unitree AS2</a>.",
    "fr": "<strong>Pour un usage professionnel, regardez aussi l'Unitree AS2.</strong> C'est le quadrupède de milieu de gamme le plus récent d'Unitree : environ 20 kg contre environ 15 kg pour le Go2, des performances dynamiques environ doublées selon Unitree et une charge utile plus élevée. Les versions Pro, X et EDU ont une protection IP54 et environ 4 heures d'autonomie. Versions et prix sur la page <a href=\"{u}\">Unitree AS2</a>.",
    "nl": "<strong>Voor professioneel gebruik: bekijk ook de Unitree AS2.</strong> Het is de nieuwere viervoeter uit het middensegment van Unitree: ongeveer 20 kg tegen ongeveer 15 kg voor de Go2, volgens Unitree ongeveer dubbele dynamische prestaties en meer laadvermogen. De versies Pro, X en EDU hebben IP54-bescherming en ongeveer 4 uur accuduur. Versies en prijzen op de pagina <a href=\"{u}\">Unitree AS2</a>.",
    "da": "<strong>Til professionel brug: se også Unitree AS2.</strong> Det er Unitrees nyere firbenede robot i mellemklassen: ca. 20 kg mod ca. 15 kg for Go2, ifølge Unitree omtrent dobbelt så dynamisk og med mere nyttelast. Versionerne Pro, X og EDU har IP54-beskyttelse og ca. 4 timers batteritid. Versioner og priser på siden <a href=\"{u}\">Unitree AS2</a>.",
    "sv": "<strong>För professionell användning: titta även på Unitree AS2.</strong> Det är Unitrees nyare fyrbenta robot i mellanklassen: cirka 20 kg mot cirka 15 kg för Go2, enligt Unitree ungefär dubbelt så dynamisk och med mer nyttolast. Versionerna Pro, X och EDU har IP54-skydd och cirka 4 timmars batteritid. Versioner och priser på sidan <a href=\"{u}\">Unitree AS2</a>.",
    "no": "<strong>Til profesjonell bruk: se også Unitree AS2.</strong> Det er Unitrees nyere firbente robot i mellomklassen: rundt 20 kg mot rundt 15 kg for Go2, ifølge Unitree omtrent dobbelt så dynamisk og med mer nyttelast. Versjonene Pro, X og EDU har IP54-beskyttelse og rundt 4 timers batteritid. Versjoner og priser på siden <a href=\"{u}\">Unitree AS2</a>.",
    "fi": "<strong>Ammattikäyttöön kannattaa katsoa myös Unitree AS2.</strong> Se on Unitreen uudempi keskiluokan nelijalkainen robotti: noin 20 kg, kun Go2 painaa noin 15 kg, Unitreen mukaan noin kaksinkertainen dynaaminen suorituskyky ja suurempi hyötykuorma. Pro-, X- ja EDU-versioissa on IP54-suojaus ja noin 4 tunnin akunkesto. Versiot ja hinnat sivulla <a href=\"{u}\">Unitree AS2</a>.",
    "es": "<strong>Para uso profesional, mira también el Unitree AS2.</strong> Es el cuadrúpedo de gama media más reciente de Unitree: unos 20 kg frente a unos 15 kg del Go2, prestaciones dinámicas aproximadamente dobles según Unitree y más carga útil. Las versiones Pro, X y EDU tienen protección IP54 y unas 4 horas de autonomía. Versiones y precios en la página <a href=\"{u}\">Unitree AS2</a>.",
    "pl": "<strong>Do zastosowań profesjonalnych warto zobaczyć też Unitree AS2.</strong> To nowszy czworonożny robot Unitree ze średniej półki: około 20 kg wobec około 15 kg w Go2, według Unitree mniej więcej dwukrotnie większa dynamika i większy udźwig. Wersje Pro, X i EDU mają ochronę IP54 i około 4 godzin pracy na baterii. Wersje i ceny na stronie <a href=\"{u}\">Unitree AS2</a>.",
    "cs": "<strong>Pro profesionální použití se podívejte také na Unitree AS2.</strong> Je to novější čtyřnohý robot Unitree střední třídy: asi 20 kg proti asi 15 kg u Go2, podle Unitree zhruba dvojnásobný dynamický výkon a větší užitečné zatížení. Verze Pro, X a EDU mají krytí IP54 a asi 4 hodiny výdrže baterie. Verze a ceny na stránce <a href=\"{u}\">Unitree AS2</a>.",
}
CAT = {
    "it": "<strong>Unitree in Italia:</strong> tutti i robot Unitree con prezzi, consegna e assistenza sono nel <a href=\"{u}\">catalogo Unitree</a> di Abra Robotics.",
    "en": "<strong>Unitree robots from Abra Robotics:</strong> every Unitree robot with prices, delivery and support is in the <a href=\"{u}\">Unitree catalogue</a>.",
    "de": "<strong>Unitree kaufen:</strong> alle Unitree Roboter mit Preisen, Lieferung und Service für Deutschland, Österreich und die Schweiz auf der Seite <a href=\"{u}\">Unitree kaufen</a>.",
    "fr": "<strong>Acheter Unitree :</strong> tous les robots Unitree avec prix, livraison et assistance pour la France, la Belgique et la Suisse sur la page <a href=\"{u}\">acheter un robot Unitree</a>.",
    "nl": "<strong>Unitree kopen:</strong> alle Unitree robots met prijzen, levering en ondersteuning in Nederland en België op de pagina <a href=\"{u}\">Unitree robot kopen</a>.",
    "da": "<strong>Unitree i Danmark:</strong> alle Unitree-robotter med priser, levering og support på siden <a href=\"{u}\">Unitree robotter i Danmark</a>.",
    "sv": "<strong>Köpa Unitree i Sverige:</strong> alla Unitree-robotar med priser, leverans och support på sidan <a href=\"{u}\">köpa Unitree i Sverige</a>.",
    "no": "<strong>Unitree i Norge:</strong> alle Unitree-roboter med priser, levering og støtte på siden <a href=\"{u}\">Unitree pris i Norge</a>.",
    "fi": "<strong>Osta Unitree:</strong> kaikki Unitree-robotit hintoineen, toimituksineen ja tukineen sivulla <a href=\"{u}\">osta Unitree-robotti</a>.",
    "es": "<strong>Comprar Unitree en España:</strong> todos los robots Unitree con precios, entrega y asistencia en la página <a href=\"{u}\">comprar robots Unitree en España</a>.",
    "pl": "<strong>Roboty Unitree w Polsce:</strong> wszystkie roboty Unitree z cenami, dostawą i wsparciem na stronie <a href=\"{u}\">roboty Unitree w Polsce</a>.",
    "cs": "<strong>Koupit Unitree:</strong> všechny roboty Unitree s cenami, dodáním a podporou pro Česko a Slovensko na stránce <a href=\"{u}\">koupit roboty Unitree</a>.",
}
RULES = [  # (regex sul nome file, testi, funzione url, nome)
    (r"(^|-)g1(-|\.)|robot-umanoide-(prezzo|per-casa|cinese)|poc-robot-umanoide", G1, g1, "G1"),
    (r"go2|cane-robot|quadrupede-ispezioni|robot-quadrupede-ispezione", AS2, as2, "AS2"),
    (r"unitree-robotics-chi-e|ros2-unitree-guida-rapida|unitree-italia-guida-completa", CAT, cat, "UNITREE"),
]


def early_link(art: str, url: str, limit: float = 0.30) -> bool:
    tail = url.rstrip("/").split("/")[-1] or url
    for m in re.finditer(r'<a [^>]*href="([^"]+)"', art):
        h = m.group(1).split("#")[0]
        if (url.endswith("/") and (h == url or h == url + "index.html")) or (not url.endswith("/") and (h == url or h.endswith("/" + tail) or h == tail or h == "../" + tail)):
            if m.start() / max(len(art), 1) <= limit:
                return True
    return False


def main() -> None:
  changed = []
  for l in LANGS:
      d = Path("blog") if l == "it" else Path(l) / "blog"
      for f in sorted(d.glob("*.html")):
          for rx, texts, urlf, name in RULES:
              if not re.search(rx, f.name):
                  continue
              s = f.read_text(encoding="utf-8")
              if "art-hub" in s:
                  break
              a = s.find('<div class="article-content">')
              if a < 0:
                  print("  senza article-content:", f); break
              e = s.find("</article>", a)
              url = urlf(l)
              if early_link(s[a:e], url):
                  break
              p = s.find("</p>", a)
              if p < 0 or p > e:
                  print("  senza paragrafo:", f); break
              box = f'\n<div class="article-tldr art-hub" style="margin:20px 0">{texts[l].format(u=url)}</div>'
              s = s[:p + 4] + box + s[p + 4:]
              f.write_text(s, encoding="utf-8")
              changed.append((name, f.as_posix()))
              break
  for n in ("G1", "AS2", "UNITREE"):
      fs = [c[1] for c in changed if c[0] == n]
      print(n, len(fs)); print("   " + " ".join(fs))


if __name__ == "__main__":
    import os
    os.chdir(Path(__file__).resolve().parent.parent)
    main()
