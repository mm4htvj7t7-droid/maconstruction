#!/usr/bin/env python3
"""Vérifie le site : balises HTML bien fermées, liens et images internes existants, ancres présentes,
aucune ressource extérieure chargée, aucun nom de personne, emplacements juridiques présents."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

RACINE = Path(__file__).resolve().parent.parent
VIDES = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
erreurs = []


class Analyse(HTMLParser):
    def __init__(self, fichier):
        super().__init__(convert_charrefs=True)
        self.fichier, self.pile, self.liens, self.ids, self.ressources = fichier, [], [], set(), []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                erreurs.append(f"{self.fichier}: id en double « {a['id']} »")
            self.ids.add(a["id"])
        if tag == "a" and a.get("href"):
            self.liens.append(a["href"])
        if tag in ("img", "script", "link", "source", "iframe") and (a.get("src") or a.get("href")):
            if not (tag == "link" and a.get("rel") in ("canonical", "alternate")):
                self.ressources.append(a.get("src") or a.get("href"))
        if tag not in VIDES:
            self.pile.append((tag, self.getpos()))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VIDES:
            self.pile.pop()

    def handle_endtag(self, tag):
        if tag in VIDES:
            return
        if not self.pile:
            erreurs.append(f"{self.fichier}: </{tag}> sans ouverture, ligne {self.getpos()[0]}")
            return
        ouvert, pos = self.pile.pop()
        if ouvert != tag:
            erreurs.append(f"{self.fichier}: <{ouvert}> (ligne {pos[0]}) fermé par </{tag}> ligne {self.getpos()[0]}")


pages = sorted(p for p in RACINE.rglob("*.html") if "_outils" not in p.parts)
analyses = {}
for p in pages:
    texte = p.read_text(encoding="utf-8")
    a = Analyse(p.relative_to(RACINE))
    a.feed(texte)
    a.close()
    if a.pile:
        erreurs.append(f"{a.fichier}: balises non fermées {[t for t, _ in a.pile]}")
    if not texte.lower().startswith("<!doctype html>"):
        erreurs.append(f"{a.fichier}: doctype manquant")
    # Identité de l'éditeur (décision du 18/11/2026) : seulement là où la loi l'exige, c'est-à-dire au point 1 des CGU
    # et de la politique de confidentialité (identification de l'éditeur, responsable du traitement), une fois par
    # page. Partout ailleurs (accueil, aide, invitation), le nom commercial de l'app seulement.
    # « Prénom Nom » compte pour une seule mention ; le prénom ou le nom seul compte aussi.
    mentions = len(re.findall(r"yamin\s+alouache|alouache|yamin", texte, re.I))
    page_legale = p.name in ("cgu.html", "confidentialite.html")
    if mentions and not page_legale:
        erreurs.append(f"{a.fichier}: nom de personne hors des pages légales")
    elif mentions > 1:
        erreurs.append(f"{a.fichier}: nom de personne répété ({mentions} fois) : une seule mention, au point 1")
    analyses[p] = a

nb_liens = 0
for p, a in analyses.items():
    for r in a.ressources:
        if re.match(r"^(https?:)?//", r):
            erreurs.append(f"{a.fichier}: ressource extérieure chargée {r}")
    for lien in a.liens + a.ressources:
        if re.match(r"^(https?:|mailto:|intent:|maconstruction:|data:)", lien) or lien == "#":
            continue
        nb_liens += 1
        morceaux = urlsplit(lien)
        cible = (p.parent / unquote(morceaux.path)).resolve() if morceaux.path else p
        if cible.is_dir():
            cible = cible / "index.html"
        if not cible.exists():
            erreurs.append(f"{a.fichier}: lien cassé {lien}")
            continue
        if morceaux.fragment and cible.suffix == ".html":
            if cible not in analyses:
                continue
            if morceaux.fragment not in analyses[cible].ids:
                erreurs.append(f"{a.fichier}: ancre absente {lien}")

# Emplacements juridiques : mêmes [ … ] dans chaque langue que dans la version française
for doc in ("cgu", "confidentialite"):
    fr = set(re.findall(r"\[[^\]]+\]", (RACINE / "fr" / f"{doc}.html").read_text(encoding="utf-8")))
    fr.discard("[votre nom]")
    for l in ("en", "es", "pt", "de", "it", "nl"):
        autre = (RACINE / l / f"{doc}.html").read_text(encoding="utf-8")
        manque = [e for e in fr if e not in autre]
        if manque:
            erreurs.append(f"{l}/{doc}.html: emplacements absents {manque}")

# Pages à compléter ou non validées : TOUT passage entre crochets du texte affiché (y compris « [2 ans] » et
# « [3 mois] », qui commencent par un chiffre et échappent au motif de site/publier-site.sh), et la mention de
# brouillon dans chacune des 7 langues (le script de publication ne reconnaît que le français et l'anglais).
BROUILLON = re.compile(r"Brouillon à faire relire|Draft to be reviewed|Borrador que debe revisar|Rascunho a rever|"
                       r"Entwurf, vor jeder Veröffentlichung|Bozza da far rileggere|Concept dat vóór publicatie")
a_completer = []
for p in pages:
    texte = re.sub(r"<(script|style)\b.*?</\1>", "", p.read_text(encoding="utf-8"), flags=re.S)
    texte = re.sub(r"<[^>]+>", " ", texte)
    crochets = re.findall(r"\[[^\]\n]{1,160}\]", texte)
    brouillon = BROUILLON.findall(texte)
    if crochets or brouillon:
        a_completer.append(f"{p.relative_to(RACINE)} : {len(crochets)} passage(s) entre crochets"
                           + (", mention de brouillon" if brouillon else ""))
if a_completer:
    erreurs.append("Publication impossible : passages à compléter ou brouillon non validé par un juriste :\n    "
                   + "\n    ".join(a_completer))

print(f"{len(pages)} pages, {nb_liens} liens internes vérifiés.")
if erreurs:
    print("\n".join(erreurs))
    sys.exit(1)
print("Aucune erreur.")
