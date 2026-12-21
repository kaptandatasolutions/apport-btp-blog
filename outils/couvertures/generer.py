#!/usr/bin/env python3
"""Génère l'image de couverture (1200x630) de chaque article à partir de son titre.

Usage : python3 outils/couvertures/generer.py [slug ...]
Sans argument, régénère toutes les couvertures manquantes. Nécessite Google Chrome.
Sortie : assets/img/articles/<slug>.png (le chemin attendu par thumbnail-img).
"""
import html, pathlib, re, subprocess, sys, tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
RUBRIQUES = {"marches-publics": "Marchés publics", "apport-affaires": "Apport d'affaires", "ia-btp": "IA et BTP"}

GABARIT = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face {{ font-family: Archivo; src: url('{polices}/archivo-latin-wdth-normal.woff2'); font-weight: 100 900; font-stretch: 62% 125%; }}
@font-face {{ font-family: Inter; src: url('{polices}/inter-latin-wght-normal.woff2'); font-weight: 100 900; }}
* {{ margin: 0; box-sizing: border-box; }}
html, body {{ width: 1200px; height: 630px; overflow: hidden; }}
body {{ background: #f3f0ea; font-family: Inter, sans-serif; color: #1d2024; position: relative;
  background-image: linear-gradient(#e6e2da 1px, transparent 1px), linear-gradient(90deg, #e6e2da 1px, transparent 1px);
  background-size: 64px 64px; }}
.hex {{ position: absolute; right: -70px; top: 40px; width: 520px; opacity: .5; }}
.hex2 {{ position: absolute; right: 170px; top: 330px; width: 230px; opacity: .35; }}
.contenu {{ position: absolute; left: 80px; top: 78px; width: 860px; }}
.kicker {{ display: flex; align-items: center; gap: 18px; font-weight: 700; font-size: 22px; letter-spacing: .16em; text-transform: uppercase; color: #8f5500; }}
.kicker::before {{ content: ""; width: 56px; height: 6px; border-radius: 6px; background: #f8b040; }}
h1 {{ margin-top: 30px; font-family: Archivo; font-weight: 800; font-variation-settings: "wdth" 108; font-size: {taille}px; line-height: 1.08; letter-spacing: -0.01em; }}
h1 mark {{ background: linear-gradient(transparent 62%, #f8b040 62%, #f8b040 92%, transparent 92%); color: inherit; }}
.pied {{ position: absolute; left: 80px; bottom: 56px; right: 80px; display: flex; align-items: center; justify-content: space-between; }}
.pied img {{ height: 54px; }}
.pied span {{ font-weight: 700; font-size: 22px; color: #4b5058; }}
.bande {{ position: absolute; left: 0; top: 0; bottom: 0; width: 14px; background: #f8b040; }}
</style></head><body>
<div class="bande"></div>
<svg class="hex" viewBox="0 0 100 100"><polygon points="50,3 93,27 93,73 50,97 7,73 7,27" fill="none" stroke="#f8b040" stroke-width="1.4"/></svg>
<svg class="hex2" viewBox="0 0 100 100"><polygon points="50,3 93,27 93,73 50,97 7,73 7,27" fill="none" stroke="#f8b040" stroke-width="2.4"/></svg>
<div class="contenu"><p class="kicker">{rubrique}</p><h1>{titre}</h1></div>
<div class="pied"><img src="{logo}" alt=""><span>Le blog Apport BTP</span></div>
</body></html>"""


def front_matter(texte):
    m = re.match(r"---\n(.*?)\n---", texte, re.S)
    fm = {}
    for ligne in (m.group(1) if m else "").splitlines():
        if re.match(r"^[\w-]+:", ligne):
            cle, _, val = ligne.partition(":")
            fm[cle.strip()] = val.strip().strip('"')
    return fm


def titre_html(titre):
    # Surligne la partie avant les deux-points (signature de la marque : 1 à 3 mots-clés surlignés)
    avant, sep, apres = titre.partition(" : ")
    if sep and len(avant.split()) <= 5:
        return f"<mark>{html.escape(avant)}</mark>&nbsp;: {html.escape(apres)}"
    return html.escape(titre)


def main(slugs):
    sortie = RACINE / "assets/img/articles"
    sortie.mkdir(parents=True, exist_ok=True)
    for article in sorted((RACINE / "_posts").glob("*.md")):
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", article.stem)
        cible = sortie / f"{slug}.png"
        if slugs and slug not in slugs:
            continue
        if not slugs and cible.exists():
            continue
        fm = front_matter(article.read_text(encoding="utf-8"))
        titre = fm.get("title", slug)
        taille = 70 if len(titre) <= 60 else 62 if len(titre) <= 80 else 56
        page = GABARIT.format(
            polices=(RACINE / "assets/fonts").as_uri(),
            logo=(RACINE / "assets/img/apport-btp-logo-horizontal-clair.svg").as_uri(),
            rubrique=html.escape(RUBRIQUES.get(fm.get("rubrique", ""), "Le blog Apport BTP")),
            titre=titre_html(titre), taille=taille)
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(page)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--window-size=1200,630",
                        f"--screenshot={cible}", pathlib.Path(f.name).as_uri()],
                       check=True, capture_output=True)
        print("couverture :", cible.relative_to(RACINE))


if __name__ == "__main__":
    main(set(sys.argv[1:]))
