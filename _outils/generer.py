#!/usr/bin/env python3
"""Génère le site en 7 langues à partir des textes de _outils/textes/.

Usage : python3 _outils/generer.py   (depuis n'importe quel dossier)

- Pages créées : <langue>/index.html, aide.html, confidentialite.html, cgu.html
- Page racine index.html : l'accueil en français (langue principale), sans redirection automatique.
  /fr/ en est une copie dont l'adresse canonique est la racine. Les autres langues : sélecteur en haut de page.
- sitemap.xml (avec lastmod réel, voir _outils/dates.json), robots.txt, fichier clé IndexNow
- rejoindre.html : seuls les textes (variable TEXTES) sont remplacés, la logique ne change pas.
Le dossier _outils n'est pas publié par GitHub Pages (les dossiers commençant par « _ » sont ignorés).
"""
import base64
import hashlib
import html
import json
import re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TEXTES = RACINE / "_outils" / "textes"
BASE = "https://maconstruction.app/"  # domaine propre depuis le 27/11/2026
LANGUES = ["fr", "en", "es", "pt", "de", "it", "nl"]
LANG_HTML = {"fr": "fr", "en": "en", "es": "es-ES", "pt": "pt-PT", "de": "de", "it": "it", "nl": "nl"}
OG_LOCALE = {"fr": "fr_FR", "en": "en_GB", "es": "es_ES", "pt": "pt_PT", "de": "de_DE", "it": "it_IT", "nl": "nl_NL"}
LANGUE_PAR_DEFAUT = "en"  # langue de la redirection si le navigateur n'a aucune des 7 langues
PAGES = ["index.html", "aide.html", "confidentialite.html", "cgu.html"]
EMAIL = "discount421@outlook.fr"
INDEXNOW_CLE = "cddb2522b34f5882e8b6786088e657b1"  # clé IndexNow publique (fichier <clé>.txt à la racine), sans compte
DATES = RACINE / "_outils" / "dates.json"  # date de dernière modification réelle de chaque page (lastmod du plan du site)
DATE_INITIALE = "2026-11-27"  # mise en ligne sur maconstruction.app
# Prix vérifiés sur la fiche App Store française (28/11/2026). À mettre à jour si Yamin change les prix.
PRIX_FR = {"annuel": "19.99", "vie": "39.99"}
ORGANISATION = {"@type": "Organization", "@id": "https://maconstruction.app/#organisation",
                "name": "MaConstruction", "url": "https://maconstruction.app/",
                "logo": "https://maconstruction.app/images/logo.png"}
CSP = ("default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'none'; "
       "connect-src 'none'; form-action 'none'; base-uri 'none'")

T = {l: json.loads((TEXTES / f"{l}.json").read_text(encoding="utf-8")) for l in LANGUES}


def nom(l):
    return T[l]["meta"]["nom"]


def h(l, texte):
    """Texte HTML de confiance (fichiers de traduction) : remplace {nom} par le nom échappé."""
    return texte.replace("{nom}", html.escape(nom(l)))


def brut(l, texte):
    """Texte simple (title, meta) : remplace {nom}, puis échappe pour un attribut."""
    return html.escape(texte.replace("{nom}", nom(l)), quote=True)


def url_page(l, page):
    if l == "fr" and page == "index.html":
        return BASE  # l'accueil français est la racine du domaine (décision du 28/11/2026)
    return BASE + l + "/" + ("" if page == "index.html" else page)


def url_x_default(page):
    """Accueil : la page de choix de langue. Autres pages : la version de repli (même langue que la redirection)."""
    return BASE if page == "index.html" else url_page(LANGUE_PAR_DEFAUT, page)


def json_ld(d):
    texte = json.dumps(d, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{texte}\n</script>\n'


def texte_simple(texte):
    """Texte visible sans balises (pour les données structurées, qui doivent reprendre le texte affiché)."""
    return html.unescape(re.sub(r"<[^>]+>", "", texte)).strip()


# ---------------------------------------------------------------- morceaux communs

def tete(l, page, titre, description, extra=""):
    m = T[l]["meta"]
    alternatifs = "\n".join(
        f'<link rel="alternate" hreflang="{x}" href="{url_page(x, page)}">' for x in LANGUES)
    alternatifs += f'\n<link rel="alternate" hreflang="x-default" href="{url_x_default(page)}">'
    return f"""<!doctype html>
<html lang="{LANG_HTML[l]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#07142A">
<link rel="canonical" href="{url_page(l, page)}">
{alternatifs}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{html.escape(nom(l), quote=True)}">
<meta property="og:locale" content="{OG_LOCALE[l]}">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url_page(l, page)}">
<meta property="og:image" content="{BASE}images/apercu-reseaux.png">
<meta name="apple-itunes-app" content="app-id=6825257791">
<link rel="icon" href="../favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="../images/logo.png">
<link rel="apple-touch-icon" href="../images/logo.png">
<link rel="stylesheet" href="../style.css">
{extra}</head>
<body>
<a class="evitement" href="#contenu">{h(l, T[l]["commun"]["aller_au_contenu"])}</a>
"""


def selecteur(l, page):
    c = T[l]["commun"]
    liens = "".join(
        f'<li><a href="../{x}/{"" if page == "index.html" else page}" hreflang="{x}" lang="{LANG_HTML[x]}"'
        + (' aria-current="true"' if x == l else "")
        + f'><span>{x.upper()}</span>{html.escape(T[x]["meta"]["nom_langue"])}</a></li>'
        for x in LANGUES)
    return (f'<details class="langue"><summary aria-label="{brut(l, c["choisir_langue"])}">'
            f'<span class="globe" aria-hidden="true"></span>{l.upper()}</summary><ul>{liens}</ul></details>')


def entete(l, page):
    c = T[l]["commun"]
    ancre = "" if page == "index.html" else "./"
    return f"""<header class="entete">
  <div class="conteneur">
    <a class="marque" href="./"><img src="../images/logo.png" alt="" width="34" height="34">{html.escape(nom(l))}</a>
    <nav class="navigation">
      <a href="{ancre}#autoconstruction">{h(l, c["nav_autoconstruction"])}</a>
      <a href="{ancre}#fonctions">{h(l, c["nav_fonctions"])}</a>
      <a href="{ancre}#tarifs">{h(l, c["nav_tarifs"])}</a>
      <a href="aide.html">{h(l, c["nav_aide"])}</a>
      {selecteur(l, page)}
      <a class="bouton principal" href="{ancre}#telecharger">{h(l, c["telecharger"])}</a>
    </nav>
  </div>
</header>
"""


def pied(l, page):
    c = T[l]["commun"]
    langues = " ".join(
        f'<a href="../{x}/{"" if page == "index.html" else page}" hreflang="{x}" lang="{LANG_HTML[x]}">'
        f'{html.escape(T[x]["meta"]["nom_langue"])}</a>' for x in LANGUES)
    return f"""<footer class="pied">
  <div class="conteneur">
    <span>© 2026 {html.escape(nom(l))}</span>
    <nav><a href="aide.html">{h(l, c["pied_aide"])}</a><a href="confidentialite.html">{h(l, c["pied_confidentialite"])}</a><a href="cgu.html">{h(l, c["pied_cgu"])}</a><a href="mailto:{EMAIL}">{EMAIL}</a></nav>
    <nav class="langues-pied" aria-label="{brut(l, c["choisir_langue"])}">{langues}</nav>
  </div>
</footer>
</body>
</html>
"""


def boutons_magasins(l):
    c, m = T[l]["commun"], T[l]["meta"]
    return f"""<div class="boutons">
        <a class="bouton principal" href="{html.escape(m["app_store"])}"><span class="logo-magasin apple" aria-hidden="true"></span><span><small>{h(l, c["app_store_petit"])}</small>{h(l, c["app_store"])}</span></a>
        <a class="bouton secondaire" href="{html.escape(m["google_play"])}"><span class="logo-magasin play" aria-hidden="true"></span><span><small>{h(l, c["google_play_petit"])}</small>{h(l, c["google_play"])}</span></a>
      </div>"""


def donnees_structurees(l):
    """MobileApplication (accueil de chaque langue). Aucune note ni aucun avis : il n'y en a pas assez de réels,
    et Google interdit de reprendre ceux des magasins. Les prix payants ne sont indiqués qu'en français,
    seule page qui les affiche (prix de la fiche App Store française)."""
    m, a = T[l]["meta"], T[l]["accueil"]
    offres = [{"@type": "Offer", "price": "0", "priceCurrency": "EUR",
               "name": texte_simple(h(l, a["gratuit_titre"])), "description": texte_simple(h(l, a["gratuit_note"]))}]
    if l == "fr":
        offres += [
            {"@type": "Offer", "price": PRIX_FR["annuel"], "priceCurrency": "EUR", "eligibleRegion": "FR",
             "name": f"{m['nom']} Plus — abonnement annuel", "description": "Achat intégré, abonnement d’un an résiliable à tout moment."},
            {"@type": "Offer", "price": PRIX_FR["vie"], "priceCurrency": "EUR", "eligibleRegion": "FR",
             "name": f"{m['nom']} Plus — achat à vie", "description": "Achat intégré unique, sans abonnement."},
        ]
    d = {
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "@id": url_page(l, "index.html") + "#application",
        "name": m["nom"],
        "alternateName": [T[x]["meta"]["nom"] for x in LANGUES if x != l and "{{" not in T[x]["meta"]["nom"]],
        "description": m["description_courte_app"].replace("{nom}", m["nom"]),
        "applicationCategory": "FinanceApplication",
        "operatingSystem": "iOS, iPadOS, Android",
        "inLanguage": [LANG_HTML[x] for x in LANGUES],
        "url": url_page(l, "index.html"),
        "image": BASE + "images/logo.png",
        "screenshot": BASE + "images/accueil-duo.webp",
        "installUrl": [m["app_store"], m["google_play"]],
        "softwareHelp": {"@type": "WebPage", "url": url_page(l, "aide.html")},
        "featureList": [texte_simple(h(l, a[f"gratuit_{i}"])) for i in range(1, 9)]
                       + [texte_simple(h(l, a[f"plus_{i}"])) for i in range(1, 11)],
        "isAccessibleForFree": True,
        "offers": offres,
        "publisher": ORGANISATION,
    }
    return json_ld(d)


def donnees_faq(l, questions):
    """FAQPage de la page d'aide : questions et réponses reprises mot pour mot du texte affiché.
    (Google n'affiche plus de résultat enrichi FAQ pour ce type de site, mais le balisage reste valide
    et aide les moteurs à comprendre la page.)"""
    a = T[l]["aide"]
    d = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": LANG_HTML[l],
        "url": url_page(l, "aide.html"),
        "mainEntity": [{"@type": "Question", "name": texte_simple(h(l, a["q_" + c])),
                        "acceptedAnswer": {"@type": "Answer", "text": texte_simple(h(l, a["r_" + c]))}}
                       for c in questions],
    }
    return json_ld(d)


# ---------------------------------------------------------------- accueil

def accueil(l):
    a, m = T[l]["accueil"], T[l]["meta"]
    x = lambda k: h(l, a[k])

    def carte_auto(i, plus):
        etiquette = (f'<span class="etiquette plus">{x("etiquette_plus")}</span>' if plus
                     else f'<span class="etiquette">{x("etiquette_gratuit")}</span>')
        return (f'<div class="carte auto"><span class="pastille p{i}" aria-hidden="true"></span>{etiquette}'
                f'<h3>{x(f"auto_{i}_titre")}</h3><p>{x(f"auto_{i}_texte")}</p></div>')

    chiffre = ""
    if a.get("auto_chiffre"):
        chiffre = (f'<p class="chiffre">{x("auto_chiffre")} <span class="source">'
                   f'(<a href="{html.escape(a["auto_chiffre_lien"])}" rel="noopener">{x("auto_chiffre_source")}</a>)</span></p>')

    def liste(prefixe, n):
        return "".join(f"<li>{x(f'{prefixe}_{i}')}</li>" for i in range(1, n + 1))

    corps = f"""
<main id="contenu">
<section class="heros">
  <div class="conteneur">
    <div>
      <p class="rubrique">{x("heros_rubrique")}</p>
      <h1>{x("heros_titre")}</h1>
      <p class="chapo">{x("heros_chapo")}</p>
      <div id="telecharger">{boutons_magasins(l)}</div>
      <ul class="avantages">
        <li>{x("avantage_1")}</li>
        <li>{x("avantage_2")}</li>
        <li>{x("avantage_3")}</li>
        <li>{x("avantage_4")}</li>
      </ul>
    </div>
    <div class="visuel"><img src="../images/accueil-duo.webp" width="900" height="1289" alt="{brut(l, a["heros_image_alt"])}" fetchpriority="high"></div>
  </div>
</section>

<section id="autoconstruction" class="section-auto">
  <div class="conteneur">
    <div class="centre">
      <p class="rubrique" style="color:var(--bleu)">{x("auto_rubrique")}</p>
      <h2 class="titre">{x("auto_titre")}</h2>
      <p class="chapo">{x("auto_chapo")}</p>
    </div>
    <div class="grille-auto">
      {carte_auto(1, False)}
      {carte_auto(2, False)}
      {carte_auto(3, False)}
      {carte_auto(4, True)}
      {carte_auto(5, True)}
      {carte_auto(6, True)}
    </div>
    <div class="centre bas-auto">
      {chiffre}
      <p class="tableur">{x("auto_tableur")}</p>
    </div>
  </div>
</section>

<section id="fonctions">
  <div class="conteneur">
    <div class="centre">
      <p class="rubrique" style="color:var(--bleu)">{x("fonctions_rubrique")}</p>
      <h2 class="titre">{x("fonctions_titre")}</h2>
      <p class="chapo">{x("fonctions_chapo")}</p>
    </div>

    <div class="fonction">
      <div class="image"><img src="../images/scan.webp" width="520" height="1032" loading="lazy" alt="{brut(l, a["scan_image_alt"])}"><img class="papier" src="../images/facture.webp" width="420" height="550" loading="lazy" alt=""></div>
      <div>
        <span class="etiquette">{x("scan_etiquette")}</span>
        <h3>{x("scan_titre")}</h3>
        <p>{x("scan_texte")}</p>
        <ul><li>{x("scan_point_1")}</li><li>{x("scan_point_2")}</li><li>{x("scan_point_3")}</li></ul>
      </div>
    </div>

    <div class="fonction">
      <div class="image"><img src="../images/previsions.webp" width="520" height="1032" loading="lazy" alt="{brut(l, a["prevision_image_alt"])}"></div>
      <div>
        <span class="etiquette plus">{x("etiquette_plus")}</span>
        <h3>{x("prevision_titre")}</h3>
        <p>{x("prevision_texte")}</p>
      </div>
    </div>

    <div class="fonction">
      <div class="image"><img src="../images/devis.webp" width="520" height="1032" loading="lazy" alt="{brut(l, a["devis_image_alt"])}"></div>
      <div>
        <span class="etiquette plus">{x("etiquette_plus")}</span>
        <h3>{x("devis_titre")}</h3>
        <p>{x("devis_texte")}</p>
      </div>
    </div>

    <div class="fonction">
      <div class="image"><img src="../images/echeances.webp" width="520" height="1032" loading="lazy" alt="{brut(l, a["echeances_image_alt"])}"></div>
      <div>
        <span class="etiquette">{x("echeances_etiquette")}</span>
        <h3>{x("echeances_titre")}</h3>
        <p>{x("echeances_texte")}</p>
        <ul><li>{x("echeances_point_1")}</li><li>{x("echeances_point_2")}</li></ul>
      </div>
    </div>

    <div class="fonction">
      <div class="image"><img src="../images/lots.webp" width="520" height="1032" loading="lazy" alt="{brut(l, a["lots_image_alt"])}"></div>
      <div>
        <span class="etiquette">{x("lots_etiquette")}</span>
        <h3>{x("lots_titre")}</h3>
        <p>{x("lots_texte")}</p>
      </div>
    </div>

    <div class="fonction">
      <div class="image"><img src="../images/documents.webp" width="520" height="1032" loading="lazy" alt="{brut(l, a["documents_image_alt"])}"></div>
      <div>
        <span class="etiquette">{x("documents_etiquette")}</span>
        <h3>{x("documents_titre")}</h3>
        <p>{x("documents_texte")}</p>
      </div>
    </div>
  </div>
</section>

<section class="sombre" id="a-deux">
  <div class="conteneur fonction" style="padding:0">
    <div class="image"><img src="../images/partage-duo.webp" width="820" height="1174" loading="lazy" alt="{brut(l, a["deux_image_alt"])}" style="max-width:460px"></div>
    <div>
      <p class="rubrique">{x("deux_rubrique")}</p>
      <h2 class="titre">{x("deux_titre")}</h2>
      <p class="chapo">{x("deux_chapo")}</p>
      <ul>
        <li>{x("deux_point_1")}</li>
        <li>{x("deux_point_2")}</li>
        <li>{x("deux_point_3")}</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <div class="centre">
      <p class="rubrique" style="color:var(--bleu)">{x("donnees_rubrique")}</p>
      <h2 class="titre">{x("donnees_titre")}</h2>
    </div>
    <div class="grille">
      <div class="carte"><h3>{x("donnees_1_titre")}</h3><p>{x("donnees_1_texte")}</p></div>
      <div class="carte"><h3>{x("donnees_2_titre")}</h3><p>{x("donnees_2_texte")}</p></div>
      <div class="carte"><h3>{x("donnees_3_titre")}</h3><p>{x("donnees_3_texte")}</p></div>
      <div class="carte"><h3>{x("donnees_4_titre")}</h3><p>{x("donnees_4_texte")}</p></div>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="conteneur fonction" style="padding:0">
    <div>
      <span class="etiquette">{x("ipad_etiquette")}</span>
      <h3>{x("ipad_titre")}</h3>
      <p>{x("ipad_texte")}</p>
    </div>
    <div class="image"><img src="../images/ipad.webp" width="900" height="1167" loading="lazy" alt="{brut(l, a["ipad_image_alt"])}" style="max-width:520px"></div>
  </div>
</section>

<section id="tarifs" class="fond-carte">
  <div class="conteneur">
    <div class="centre">
      <p class="rubrique" style="color:var(--bleu)">{x("tarifs_rubrique")}</p>
      <h2 class="titre">{x("tarifs_titre")}</h2>
      <p class="chapo">{x("tarifs_chapo")}</p>
    </div>
    <div class="tarifs">
      <div class="tarif">
        <h3>{x("gratuit_titre")}</h3>
        <p class="prix">{x("gratuit_prix")}</p>
        <p class="note">{x("gratuit_note")}</p>
        <ul>{liste("gratuit", 8)}</ul>
      </div>
      <div class="tarif vedette">
        <h3>{x("plus_titre")}</h3>
        <p class="prix">{x("plus_prix")}</p>
        <p class="note">{x("plus_note")}</p>
        <ul>{liste("plus", 10)}</ul>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <h2 class="titre centre">{x("faq_titre")}</h2>
    <div class="questions">
      {"".join(f'<details><summary>{x(f"faq_{i}_q")}</summary><p>{x(f"faq_{i}_r")}</p></details>' for i in range(1, 6))}
      <p class="centre"><a class="lien-fort" href="aide.html">{x("faq_plus")} ›</a></p>
    </div>
  </div>
</section>

<section class="sombre appel">
  <div class="conteneur">
    <h2 class="titre">{x("appel_titre")}</h2>
    <p class="chapo" style="margin:0 auto">{x("appel_chapo")}</p>
    {boutons_magasins(l)}
  </div>
</section>
</main>
"""
    return (tete(l, "index.html", brut(l, m["titre_accueil"]), brut(l, m["description_accueil"]),
                 donnees_structurees(l))
            + entete(l, "index.html") + corps + pied(l, "index.html"))


# ---------------------------------------------------------------- aide

def aide(l):
    a, m = T[l]["aide"], T[l]["meta"]
    x = lambda k: h(l, a[k])

    def q(cle):
        return f'<details><summary>{x("q_" + cle)}</summary><p>{x("r_" + cle)}</p></details>'

    sections = [
        ("s_donnees", ["donnees_1", "donnees_2", "donnees_3"]),
        ("s_auto", ["auto_1", "auto_2", "auto_3", "auto_4"]),
        ("s_couple", ["couple_1", "couple_2", "couple_3", "couple_4"]),
        ("s_paiements", ["paiements_1", "paiements_2", "paiements_3", "paiements_4"]),
        ("s_confidentialite", ["conf_1"]),
    ]
    contenu = "\n".join(f"<h2>{x(s)}</h2>\n" + "\n".join(q(c) for c in cles) for s, cles in sections)
    corps = f"""<div class="bandeau-titre"><div class="conteneur" style="max-width:820px">
  <h1>{x("titre")}</h1>
  <p>{x("chapo")}</p>
</div></div>
<main class="page" id="contenu">
{contenu}
<h2>{x("s_contact")}</h2>
<div class="encadre"><p style="margin:0"><a href="mailto:{EMAIL}">{EMAIL}</a> {x("contact_texte")}</p></div>
<p><a href="confidentialite.html">{h(l, T[l]["commun"]["pied_confidentialite"])}</a> · <a href="cgu.html">{h(l, T[l]["commun"]["pied_cgu"])}</a></p>
</main>
"""
    faq = donnees_faq(l, [c for _, cles in sections for c in cles])
    return (tete(l, "aide.html", brut(l, m["titre_aide"]), brut(l, m["description_aide"]), faq)
            + entete(l, "aide.html") + corps + pied(l, "aide.html"))


# ---------------------------------------------------------------- pages juridiques (Markdown -> HTML)

def en_ligne(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    # Adresses e-mail : lien « mailto: » cliquable (seulement des adresses simples, sans caractère spécial).
    return re.sub(r"\b([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})\b", r'<a href="mailto:\1">\1</a>', s)


def liste_html(elements):
    """elements : liste de (niveau, texte). Produit des <ul> imbriqués."""
    sortie, pile = [], []
    for niveau, texte in elements:
        while pile and pile[-1] > niveau:
            sortie.append("</li></ul>")
            pile.pop()
        if pile and pile[-1] == niveau:
            sortie.append("</li><li>" + en_ligne(texte))
        else:
            sortie.append("<ul><li>" + en_ligne(texte))
            pile.append(niveau)
    while pile:
        sortie.append("</li></ul>")
        pile.pop()
    return "".join(sortie)


def markdown(md):
    lignes = md.split("\n")
    titre, sous_titre, blocs = "", "", []
    i, n = 0, len(lignes)
    while i < n:
        ligne = lignes[i]
        if not ligne.strip():
            i += 1
            continue
        if ligne.startswith("# "):
            titre = en_ligne(ligne[2:].strip())
            i += 1
            continue
        if ligne.startswith("### "):
            blocs.append(f"<h3>{en_ligne(ligne[4:].strip())}</h3>")
            i += 1
            continue
        if ligne.startswith("## "):
            blocs.append(f"<h2>{en_ligne(ligne[3:].strip())}</h2>")
            i += 1
            continue
        if ligne.startswith(">"):
            texte = []
            while i < n and lignes[i].startswith(">"):
                texte.append(lignes[i].lstrip(">").strip())
                i += 1
            blocs.append(f'<div class="encadre avertissement"><p>{en_ligne(" ".join(texte))}</p></div>')
            continue
        if ligne.startswith("|"):
            rangees = []
            while i < n and lignes[i].startswith("|"):
                cellules = [c.strip() for c in lignes[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cellules):
                    rangees.append(cellules)
                i += 1
            entete_t = "".join(f'<th scope="col">{en_ligne(c)}</th>' for c in rangees[0])
            corps_t = "".join("<tr>" + "".join(f"<td>{en_ligne(c)}</td>" for c in r) + "</tr>" for r in rangees[1:])
            blocs.append(f'<div class="tableau" tabindex="0"><table><thead><tr>{entete_t}</tr></thead><tbody>{corps_t}</tbody></table></div>')
            continue
        if re.match(r"^ *- ", ligne):
            elements = []
            while i < n and re.match(r"^ *- ", lignes[i]):
                retrait = len(lignes[i]) - len(lignes[i].lstrip(" "))
                elements.append((retrait // 2, lignes[i].strip()[2:]))
                i += 1
            blocs.append(liste_html(elements))
            continue
        paragraphe = []
        while i < n and lignes[i].strip() and not re.match(r"^(#|>|\||\s*- )", lignes[i]):
            paragraphe.append(lignes[i].strip())
            i += 1
        texte = en_ligne(" ".join(paragraphe))
        if not sous_titre and not blocs:
            sous_titre = texte
        else:
            blocs.append(f"<p>{texte}</p>")
    return titre, sous_titre, "\n".join(blocs)


def juridique(l, page, fichier, cle):
    m, c = T[l]["meta"], T[l]["commun"]
    titre, sous_titre, contenu = markdown((TEXTES / f"{fichier}-{l}.md").read_text(encoding="utf-8"))
    traduit = ""
    if l != "fr":
        traduit = (f'<div class="encadre traduit" lang="{LANG_HTML[l]}"><p>{h(l, c["version_traduite"])} '
                   f'<a href="../fr/{page}" hreflang="fr">{h(l, c["voir_version_francaise"])}</a></p></div>\n')
    corps = f"""<div class="bandeau-titre"><div class="conteneur" style="max-width:820px">
  <h1>{titre}</h1>
  <p>{sous_titre}</p>
</div></div>
<main class="page juridique" id="contenu">
{traduit}{contenu}
</main>
"""
    return (tete(l, page, brut(l, m[f"titre_{cle}"]), brut(l, m[f"description_{cle}"]))
            + entete(l, page) + corps + pied(l, page))


# ---------------------------------------------------------------- racine, sitemap, robots, rejoindre

def racine():
    """Accueil français servi à la racine (aucune redirection : Google et les visiteurs voient la même page)."""
    page = accueil("fr")
    page = page.replace('"../fr/"', '"./"').replace('"../', '"')
    for p in ("aide.html", "confidentialite.html", "cgu.html"):
        page = page.replace(f'href="{p}"', f'href="fr/{p}"')
    return page.replace("</head>", donnees_racine() + "</head>", 1)


def donnees_racine():
    """Organization et WebSite, uniquement à la racine du domaine (règle Google pour le nom du site)."""
    site = {"@type": "WebSite", "@id": BASE + "#site", "name": "MaConstruction", "url": BASE,
            "alternateName": [T[x]["meta"]["nom"] for x in LANGUES if x != "fr"],
            "inLanguage": [LANG_HTML[x] for x in LANGUES], "publisher": {"@id": ORGANISATION["@id"]}}
    return json_ld({"@context": "https://schema.org", "@graph": [ORGANISATION, site]})


def racine_page(page, cle):
    """Ancienne adresse à la racine (aide.html, confidentialite.html), ouverte par l'app 1.x déjà installée : simple
    choix de langue vers la page à jour, sans contenu propre (ni champ à compléter, ni texte périmé)."""
    choix = "\n".join(
        f'<li><a href="{x}/{page}" hreflang="{x}" lang="{LANG_HTML[x]}"><span class="code">{x.upper()}</span>'
        f'<span class="nom-langue">{html.escape(T[x]["meta"]["nom_langue"])}</span>'
        f'<span class="nom-app">{html.escape(T[x]["commun"][cle])}</span></a></li>' for x in LANGUES)
    alternatifs = "\n".join(f'<link rel="alternate" hreflang="{x}" href="{url_page(x, page)}">' for x in LANGUES)
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MaConstruction</title>
<meta name="description" content="Choisissez votre langue · Choose your language">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#07142A">
<link rel="canonical" href="{url_page("fr", page)}">
{alternatifs}
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="images/logo.png">
<link rel="stylesheet" href="style.css">
</head>
<body class="heros page-langues">
<main class="choix-langue">
  <img src="images/logo.png" alt="" width="84" height="84">
  <h1>Choisissez votre langue<br><span lang="en">Choose your language</span></h1>
  <ul>
{choix}
  </ul>
</main>
</body>
</html>
"""


def contenu_principal(fichier):
    """Partie <main> d'une page générée : sa modification fait avancer lastmod (pas l'en-tête ni le pied)."""
    texte = fichier.read_text(encoding="utf-8")
    debut, fin = texte.find("<main"), texte.rfind("</main>")
    return texte[debut:fin] if debut >= 0 and fin > debut else texte


def dates_modification():
    """Met à jour _outils/dates.json : la date ne change que si le contenu principal de la page a changé."""
    import datetime
    dates = json.loads(DATES.read_text(encoding="utf-8")) if DATES.exists() else {}
    aujourd_hui = datetime.date.today().isoformat()
    for page in PAGES:
        for l in LANGUES:
            url = url_page(l, page)
            empreinte = hashlib.sha256(contenu_principal(RACINE / l / page).encode()).hexdigest()
            ancien = dates.get(url)
            if ancien is None:
                dates[url] = {"empreinte": empreinte, "date": DATE_INITIALE}
            elif ancien["empreinte"] != empreinte:
                dates[url] = {"empreinte": empreinte, "date": aujourd_hui}
    DATES.write_text(json.dumps(dates, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return {u: v["date"] for u, v in dates.items()}


def sitemap():
    dates = dates_modification()
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES:
        for l in LANGUES:
            lignes.append("  <url>")
            lignes.append(f"    <loc>{url_page(l, page)}</loc>")
            lignes.append(f"    <lastmod>{dates[url_page(l, page)]}</lastmod>")
            for x in LANGUES:
                lignes.append(f'    <xhtml:link rel="alternate" hreflang="{x}" href="{url_page(x, page)}"/>')
            lignes.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url_x_default(page)}"/>')
            lignes.append("  </url>")
    lignes.append("</urlset>")
    return "\n".join(lignes) + "\n"


def robots():
    """Tout est ouvert. Les robots des moteurs et des assistants IA sont nommés pour que ce soit explicite :
    Google (et ses réponses IA), Bing (et Copilot, ChatGPT), OpenAI, Perplexity, Anthropic, Apple."""
    robots_nommes = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot",
                     "Perplexity-User", "Claude-SearchBot", "Claude-User", "Applebot"]
    return ("# Tous les robots peuvent explorer le site, y compris ceux des moteurs de réponse IA.\n"
            "User-agent: *\nAllow: /\n\n"
            + "".join(f"User-agent: {r}\n" for r in robots_nommes) + "Allow: /\n\n"
            f"Sitemap: {BASE}sitemap.xml\n")


def rejoindre():
    fichier = RACINE / "rejoindre.html"
    source = fichier.read_text(encoding="utf-8")
    textes = {}
    for l in LANGUES:
        r = T[l]["rejoindre"]
        d = {k: h(l, v) for k, v in r.items()}
        d["nom"] = html.escape(nom(l))
        d["titre_page"] = r["titre_page"].replace("{nom}", nom(l))  # document.title : texte brut
        textes[l] = d
    js = json.dumps(textes, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    nouveau, nb = re.subn(r"var TEXTES = .*?; // fin des textes",
                          lambda _: "var TEXTES = " + js + "; // fin des textes", source, flags=re.S)
    if nb != 1:
        raise SystemExit("rejoindre.html : repère « var TEXTES = … ; // fin des textes » introuvable")
    fichier.write_text(nouveau, encoding="utf-8")


def favicon():
    """favicon.ico (16, 32, 48 px) à partir du logo : Google affiche l'icône à côté du site dans ses résultats."""
    try:
        from PIL import Image
    except ImportError:
        return
    Image.open(RACINE / "images" / "logo.png").save(RACINE / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


def main():
    for l in LANGUES:
        dossier = RACINE / l
        dossier.mkdir(exist_ok=True)
        (dossier / "index.html").write_text(accueil(l), encoding="utf-8")
        (dossier / "aide.html").write_text(aide(l), encoding="utf-8")
        (dossier / "confidentialite.html").write_text(juridique(l, "confidentialite.html", "confidentialite", "confidentialite"), encoding="utf-8")
        (dossier / "cgu.html").write_text(juridique(l, "cgu.html", "cgu", "cgu"), encoding="utf-8")
    (RACINE / "index.html").write_text(racine(), encoding="utf-8")
    (RACINE / "aide.html").write_text(racine_page("aide.html", "pied_aide"), encoding="utf-8")
    (RACINE / "confidentialite.html").write_text(racine_page("confidentialite.html", "pied_confidentialite"), encoding="utf-8")
    (RACINE / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (RACINE / "robots.txt").write_text(robots(), encoding="utf-8")
    (RACINE / f"{INDEXNOW_CLE}.txt").write_text(INDEXNOW_CLE, encoding="utf-8")
    favicon()
    rejoindre()
    print("Site généré :", ", ".join(LANGUES))


if __name__ == "__main__":
    main()
