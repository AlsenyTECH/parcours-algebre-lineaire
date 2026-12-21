"""Recopie les étapes d'une page du site dans plateforme/<slug>/contenu/etapes/, au format de la plateforme :
vidéos en adresse absolue (crossorigin), boutons en <span role="button" data-composant="bouton">.

python3 outils/plateforme/etapes.py limites.html prepa-limites-suites [clé ...]   (sans clé : toutes)
python3 outils/plateforme/etapes.py limites.html prepa-limites-suites --controle  (compare sans écrire)
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, "..", ".."))
SITE = "https://alsenytech.github.io/parcours-algebre-lineaire/"
SECTION = re.compile(r'<section class="lesson" id="([^"]+)"[^>]*data-part="([^"]*)" data-title="([^"]*)"[^>]*>'
                     r'(.*?)</section>', re.S)


def etapes(page):
    s = open(os.path.join(RACINE, page), encoding="utf-8").read()
    for m in SECTION.finditer(s):
        dedans = m.group(4)
        meta = re.search(r'<span class="meta">([^<]*)</span>', dedans.split('<div class="lbody">')[0])
        corps = dedans.split('<div class="lbody">', 1)[1]
        assert corps.endswith("</div>"), m.group(1)
        yield m.group(1), m.group(2), m.group(3), meta.group(1) if meta else "", corps[:-6].strip()


def convertir(corps):
    corps = re.sub(r'src="videos/', 'src="%svideos/' % SITE, corps)
    corps = corps.replace("<video controls", '<video crossorigin="anonymous" controls')
    corps = re.sub(r'<button type="button" class="', '<span role="button" data-composant="bouton" class="', corps)
    return corps.replace("</button>", "</span>")


if __name__ == "__main__":
    page, slug = sys.argv[1], sys.argv[2]
    cles = [c for c in sys.argv[3:] if not c.startswith("--")]
    dossier = os.path.join(RACINE, "plateforme", slug, "contenu", "etapes")
    os.makedirs(dossier, exist_ok=True)
    for cle, _partie, _titre, _meta, corps in etapes(page):
        if cles and cle not in cles:
            continue
        f = os.path.join(dossier, cle + ".html")
        nouveau = convertir(corps)
        if "--controle" in sys.argv:
            ancien = open(f, encoding="utf-8").read().strip() if os.path.exists(f) else None
            print(cle, "absent" if ancien is None else ("identique" if ancien == nouveau else "différent"))
        else:
            open(f, "w", encoding="utf-8").write(nouveau + "\n")
            print(cle, "écrit")
