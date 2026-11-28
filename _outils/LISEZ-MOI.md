# Outils du site maconstruction.app

Source unique du site (depuis le 28/11/2026) : on modifie les textes dans `textes/<langue>.json`
ou le gabarit dans `generer.py`, jamais les pages HTML à la main (elles seraient écrasées).

1. `python3 _outils/generer.py` : régénère les 7 langues, le plan du site, robots.txt et favicon.ico.
2. `python3 _outils/verifier.py` : vérifie les liens internes (doit afficher « Aucune erreur »).
3. Commit et push : GitHub Pages publie en une minute. Ce dossier n'est pas publié (il commence par « _ »).
4. Prévenir Bing des pages nouvelles ou modifiées (IndexNow, clé dans `generer.py`).

L'accueil français est la racine du site ; /fr/ en est une copie dont l'adresse canonique est la racine.
