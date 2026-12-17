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
import shutil
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TEXTES = RACINE / "_outils" / "textes"
BASE = "https://maconstruction.app/"  # domaine propre depuis le 27/11/2026
LANGUES = ["fr", "en", "es", "pt", "de", "it", "nl"]
LANG_HTML = {"fr": "fr", "en": "en", "es": "es-ES", "pt": "pt-PT", "de": "de", "it": "it", "nl": "nl"}
OG_LOCALE = {"fr": "fr_FR", "en": "en_GB", "es": "es_ES", "pt": "pt_PT", "de": "de_DE", "it": "it_IT", "nl": "nl_NL"}
LANGUE_PAR_DEFAUT = "en"  # langue de la redirection si le navigateur n'a aucune des 7 langues
PAGES = ["index.html", "aide.html", "confidentialite.html", "cgu.html"]
PAGE_CCMI = "appels-de-fonds-ccmi.html"  # page française seulement (règle propre à la France)
PAGE_BUDGET = "tableau-suivi-budget-travaux.html"  # outil gratuit, page française
DATE_BUDGET = "2026-12-03"  # première publication du tableau de suivi du budget
EMAIL = "discount421@outlook.fr"
INDEXNOW_CLE = "cddb2522b34f5882e8b6786088e657b1"  # clé IndexNow publique (fichier <clé>.txt à la racine), sans compte
DATES = RACINE / "_outils" / "dates.json"  # date de dernière modification réelle de chaque page (lastmod du plan du site)
DATE_INITIALE = "2026-11-27"  # mise en ligne sur maconstruction.app
DATE_CCMI = "2026-12-17"  # dernière mise à jour de la page appels de fonds CCMI (publiée le 28/11/2026)
PAGE_DEPENSES = "suivre-depenses-chantier.html"  # guide pratique, page française
DATE_DEPENSES = "2026-12-09"
PAGE_RECEPTION = "reception-travaux-reserves.html"  # guide : réception des travaux et réserves, page française
DATE_RECEPTION = "2026-12-10"
PAGE_AUTO = "autoconstruction-organiser-chantier.html"  # guide : organiser un chantier en autoconstruction, page française
DATE_AUTO = "2026-12-15"
PAGES_FR = [(PAGE_CCMI, DATE_CCMI), (PAGE_BUDGET, DATE_BUDGET), (PAGE_DEPENSES, DATE_DEPENSES),
            (PAGE_RECEPTION, DATE_RECEPTION), (PAGE_AUTO, DATE_AUTO)]
# Prix vérifiés sur la fiche App Store française (28/11/2026). À mettre à jour si Yamin change les prix.
PRIX_FR = {"mensuel": "3.99", "annuel": "19.99", "vie": "39.99"}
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

def tete(l, page, titre, description, extra="", monolingue=False, csp=CSP):
    m = T[l]["meta"]
    alternatifs = "\n".join(
        f'<link rel="alternate" hreflang="{x}" href="{url_page(x, page)}">' for x in LANGUES)
    alternatifs += f'\n<link rel="alternate" hreflang="x-default" href="{url_x_default(page)}">'
    if monolingue:  # page propre à la France : pas de versions dans les autres langues
        alternatifs = ""
    return f"""<!doctype html>
<html lang="{LANG_HTML[l]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
<meta http-equiv="Content-Security-Policy" content="{csp}">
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


def entete(l, page, monolingue=False):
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
      {"" if monolingue else selecteur(l, page)}
      <a class="bouton principal" href="{ancre}#telecharger">{h(l, c["telecharger"])}</a>
    </nav>
  </div>
</header>
"""


def pied(l, page, monolingue=False):
    c = T[l]["commun"]
    langues = " ".join(
        f'<a href="../{x}/{"" if page == "index.html" else page}" hreflang="{x}" lang="{LANG_HTML[x]}">'
        f'{html.escape(T[x]["meta"]["nom_langue"])}</a>' for x in LANGUES)
    guides = f'<a href="{PAGE_CCMI}">Appels de fonds CCMI</a><a href="{PAGE_BUDGET}">Suivi du budget travaux</a><a href="{PAGE_DEPENSES}">Suivre les dépenses du chantier</a><a href="{PAGE_RECEPTION}">Réception des travaux et réserves</a><a href="{PAGE_AUTO}">Autoconstruction : organiser son chantier</a>' if l == "fr" else ""
    langues_pied = "" if monolingue else f'<nav class="langues-pied" aria-label="{brut(l, c["choisir_langue"])}">{langues}</nav>'
    return f"""<footer class="pied">
  <div class="conteneur">
    <span>© 2026 {html.escape(nom(l))}</span>
    <nav><a href="aide.html">{h(l, c["pied_aide"])}</a><a href="confidentialite.html">{h(l, c["pied_confidentialite"])}</a><a href="cgu.html">{h(l, c["pied_cgu"])}</a>{guides}<a href="mailto:{EMAIL}">{EMAIL}</a></nav>
    {langues_pied}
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
            {"@type": "Offer", "price": PRIX_FR["mensuel"], "priceCurrency": "EUR", "eligibleRegion": "FR",
             "name": f"{m['nom']} Plus — abonnement mensuel", "description": "Achat intégré, abonnement d’un mois résiliable à tout moment."},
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


# ---------------------------------------------------------------- page française : appels de fonds CCMI

def ccmi_faq():
    return [
        ("Puis-je refuser un appel de fonds supérieur au plafond ?",
         "Un appel de fonds ne peut pas dépasser le plafond cumulé prévu pour l’étape atteinte. S’il le dépasse, "
         "demandez par écrit au constructeur de justifier l’étape et le montant avant de payer, et conservez ses réponses. "
         "En cas de blocage, l’ADIL de votre département donne un conseil juridique gratuit."),
        ("Les 95 % sont-ils dus avant la réception ?",
         "Le plafond de 95 % correspond à l’achèvement des travaux d’équipement, de plomberie, de menuiserie, de chauffage et de revêtements extérieurs. "
         "Non : les 5 % restants (le solde) se paient après la réception. Si un professionnel vous assiste à la réception, "
         "le solde est dû à l’issue de la réception sans réserve, ou à la levée des réserves. Sans professionnel, il est dû "
         "dans les huit jours suivant la remise des clés si vous n’avez fait aucune réserve, ou à la levée des réserves."),
        ("Que se passe-t-il si je fais des réserves à la réception ?",
         "Une somme au plus égale à 5 % du prix est consignée jusqu’à la levée des réserves, auprès d’un consignataire "
         "accepté par vous et le constructeur (ou, à défaut, désigné par le président du tribunal judiciaire)."),
        ("Ces pourcentages valent-ils pour une VEFA ou un contrat de rénovation ?",
         "Non. Ce sont les plafonds du contrat de construction de maison individuelle (CCMI) avec fourniture du plan. "
         "La vente en l’état futur d’achèvement (VEFA) a ses propres plafonds (35 %, 70 %, 95 %), et un contrat de travaux "
         "en rénovation suit ce que prévoit le devis signé."),
        ("Cet outil remplace-t-il un conseil juridique ?",
         "Non. Il applique un barème fixe de la loi. Seul votre contrat, relu par vous ou un professionnel du droit, fait foi "
         "sur le calendrier précis de vos paiements."),
    ]


def page_ccmi():
    l = "fr"
    m = T[l]["meta"]
    titre = "Appels de fonds CCMI : échéancier légal et vérificateur gratuit — MaConstruction"
    description = ("Échéancier légal d’un contrat de construction de maison individuelle (CCMI) : 15, 25, 40, 60, 75, 95 % puis le solde. "
                   "Exemple chiffré et vérificateur gratuit d’un appel de fonds (article R231-7).")
    store = m["app_store"] + "?ct=ccmi-appels-de-fonds"
    faq = ccmi_faq()
    legifrance = "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000039344324"
    lignes = [("Ouverture du chantier (dépôt de garantie éventuel compris)", "15 %"), ("Achèvement des fondations", "25 %"), ("Achèvement des murs", "40 %"),
              ("Mise hors d’eau", "60 %"), ("Achèvement des cloisons et mise hors d’air", "75 %"),
              ("Achèvement des travaux d’équipement, de plomberie, de menuiserie, de chauffage et de revêtements extérieurs", "95 %"),
              ("Réception sans réserve, ou levée des réserves", "100 % (solde)")]
    tableau = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in lignes)
    prix_exemple, avant, noms = 200000, 0, ["Ouverture du chantier", "Fondations", "Murs", "Mise hors d’eau", "Cloisons et mise hors d’air",
                                            "Équipements, plomberie, menuiserie, chauffage, revêtements extérieurs", "Solde (réception sans réserve ou levée des réserves)"]
    exemple = ""
    for nom, pct in zip(noms, (15, 25, 40, 60, 75, 95, 100)):
        total = prix_exemple * pct // 100
        fr = lambda v: f"{v:,}".replace(",", " ") + " €"
        exemple += f"<tr><td>{nom}</td><td>{fr(total)} ({pct} %)</td><td>{fr(total - avant)}</td></tr>"
        avant = total
    questions = "\n".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in faq)
    donnees = json_ld({
        "@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "fr", "url": url_page(l, PAGE_CCMI),
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]})
    donnees += json_ld({
        "@context": "https://schema.org", "@type": "Article", "headline": "Appels de fonds CCMI : échéancier légal et vérificateur",
        "inLanguage": "fr", "dateModified": DATE_CCMI, "mainEntityOfPage": url_page(l, PAGE_CCMI),
        "author": {"@id": ORGANISATION["@id"]}, "publisher": ORGANISATION})
    csp = CSP.replace("script-src 'none'", "script-src 'self'")
    corps = f"""<div class="bandeau-titre"><div class="conteneur" style="max-width:820px">
  <h1>Appels de fonds CCMI : l’échéancier légal et un vérificateur gratuit</h1>
  <p>Mis à jour le 17 décembre 2026 · par l’équipe MaConstruction</p>
</div></div>
<main class="page" id="contenu">
<div class="encadre"><p><strong>Réponse courte :</strong> dans un contrat de construction de maison individuelle (CCMI) avec fourniture du plan,
le constructeur ne peut pas appeler plus de 15 % du prix à l’ouverture du chantier, puis au plus 25 %, 40 %, 60 %, 75 % et 95 % au total
aux étapes suivantes. Le solde se paie après la réception sans réserve (dans les huit jours suivant la remise des clés si aucun professionnel ne vous assiste), ou à la levée des réserves. Source : article R231-7 du code de la construction et de l’habitation.</p></div>

<h2>Vérifier un appel de fonds</h2>
<form id="ccmi-form" class="outil">
  <label for="ccmi-prix">Prix du contrat (€ TTC)</label>
  <input id="ccmi-prix" type="text" inputmode="decimal" value="200000" autocomplete="off">
  <label for="ccmi-etape">Étape atteinte par le chantier</label>
  <select id="ccmi-etape"></select>
  <label for="ccmi-verse">Somme déjà versée au constructeur (€)</label>
  <input id="ccmi-verse" type="text" inputmode="decimal" value="0" autocomplete="off">
  <button class="bouton plein" type="submit">Calculer</button>
</form>
<div class="encadre" aria-live="polite"><p id="ccmi-resultat">Le calcul s’affiche ici (il demande l’activation de JavaScript). Aucune donnée n’est envoyée : tout reste sur votre appareil.</p></div>

<h2>Le calendrier légal, étape par étape</h2>
<p>Ce sont des plafonds cumulés, calculés sur le prix convenu. Votre contrat peut prévoir des appels plus faibles, jamais plus forts.</p>
<div class="tableau" tabindex="0"><table><thead><tr><th scope="col">Étape</th><th scope="col">Total maximum appelé</th></tr></thead><tbody>{tableau}</tbody></table></div>

<h2>Exemple d’échéancier pour un contrat de 200 000 €</h2>
<p>Le prix de 200 000 € est choisi pour l’exemple, ce n’est pas une estimation de coût. Pour votre contrat, remplacez-le dans le vérificateur ci-dessus. Le montant du paiement de l’étape est la différence entre deux plafonds cumulés.</p>
<div class="tableau" tabindex="0"><table><thead><tr><th scope="col">Étape</th><th scope="col">Total maximum appelé</th><th scope="col">Paiement maximum de l’étape</th></tr></thead><tbody>{exemple}</tbody></table></div>

<h2>Ce qu’il faut savoir</h2>
<ul>
<li>Chaque appel de fonds doit correspondre à une étape réellement atteinte, pas à une date.</li>
<li>À la réception : sans réserve, le solde est dû (dans les huit jours suivant la remise des clés si aucun professionnel ne vous assiste). Avec des réserves, une somme au plus égale à 5 % du prix est consignée jusqu’à leur levée.</li>
<li>Notez la date de chaque versement et gardez les factures d’appel : elles servent en cas de désaccord.</li>
</ul>

<h2>Questions fréquentes</h2>
{questions}

<h2>Sources officielles</h2>
<ul>
<li><a href="{legifrance}" rel="noopener">Légifrance — article R231-7 du code de la construction et de l’habitation</a> (texte lu le 28 novembre 2026)</li>
<li><a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F34554" rel="noopener">Service-public.gouv.fr — fiche « Quel contrat passer avec un professionnel pour construire sa maison ? »</a> (fiche vérifiée le 10 juillet 2026, lue le 17 décembre 2026 : mêmes plafonds de 15, 25, 40, 60, 75 et 95 %)</li>
<li><a href="https://www.anil.org/" rel="noopener">ANIL — réseau des ADIL, conseil juridique gratuit sur le logement</a></li>
</ul>
<p>Cette page informe, elle ne remplace pas un conseil juridique. Elle ne calcule aucun coût de construction.</p>

<div class="encadre"><p><strong>Suivez vos appels de fonds dans MaConstruction.</strong> L’appli garde les échéances de votre chantier,
vos factures et vos paiements au même endroit, sans inscription. <a href="{store}">Télécharger sur l’App Store</a> ·
<a href="{m["google_play"]}">Google Play</a></p></div>
<p>À lire aussi : <a href="tableau-suivi-budget-travaux.html">tableau gratuit de suivi du budget travaux par lot</a> · <a href="suivre-depenses-chantier.html">suivre les dépenses de son chantier</a> · <a href="aide.html">Aide et contact</a></p>
</main>
<script src="ccmi.js"></script>
"""
    return (tete(l, PAGE_CCMI, html.escape(titre, quote=True), html.escape(description, quote=True), donnees,
                 monolingue=True, csp=csp)
            + entete(l, PAGE_CCMI, monolingue=True) + corps + pied(l, PAGE_CCMI, monolingue=True))


# ---------------------------------------------------------------- page française : tableau de suivi du budget travaux

def budget_faq():
    return [
        ("Comment suivre le budget d’un chantier lot par lot ?",
         "Découpez le chantier en lots (gros œuvre, plomberie, électricité…). Pour chaque lot, notez trois montants : "
         "le budget que vous aviez prévu, le devis signé, et ce que vous avez déjà payé. Le reste à payer est le devis moins le payé, "
         "l’écart est le devis moins le budget prévu."),
        ("Que veut dire un écart positif ?",
         "Le devis signé du lot dépasse le budget que vous aviez prévu. Cela se voit dès la signature, avant tout paiement : "
         "c’est le bon moment pour ajuster un autre lot ou garder une réserve."),
        ("Pourquoi prévoir un lot « Imprévus » ?",
         "Un chantier réserve presque toujours des surprises (terrain, demande de modification, matériau indisponible). "
         "Une ligne d’imprévus que vous remplissez vous-même évite de dépasser l’enveloppe sans le voir. "
         "Le montant est à votre choix : cet outil n’en propose aucun."),
        ("Mes données sont-elles envoyées quelque part ?",
         "Non. Le tableau fonctionne dans votre navigateur et rien n’est envoyé ni enregistré par le site. "
         "Téléchargez le fichier CSV pour garder vos chiffres : il s’ouvre dans Excel, LibreOffice ou Numbers."),
        ("Cet outil estime-t-il le coût de ma construction ?",
         "Non. Il n’affiche aucun prix : il additionne uniquement les montants que vous saisissez, "
         "tirés de vos devis et de vos factures."),
    ]


def page_budget():
    l = "fr"
    m = T[l]["meta"]
    titre = "Tableau de suivi du budget travaux par lot (gratuit, CSV) — MaConstruction"
    description = ("Tableau gratuit pour suivre le budget de vos travaux lot par lot : budget prévu, devis signé, déjà payé, "
                   "reste à payer et écart. Export CSV, sans inscription.")
    store = m["app_store"] + "?ct=tableau-budget-travaux"
    faq = budget_faq()
    questions = "\n".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in faq)
    donnees = json_ld({
        "@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "fr", "url": url_page(l, PAGE_BUDGET),
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]})
    donnees += json_ld({
        "@context": "https://schema.org", "@type": "Article", "headline": "Tableau de suivi du budget travaux par lot",
        "inLanguage": "fr", "dateModified": DATE_BUDGET, "mainEntityOfPage": url_page(l, PAGE_BUDGET),
        "author": {"@id": ORGANISATION["@id"]}, "publisher": ORGANISATION})
    csp = CSP.replace("script-src 'none'", "script-src 'self'")
    corps = f"""<div class="bandeau-titre"><div class="conteneur" style="max-width:820px">
  <h1>Tableau gratuit de suivi du budget travaux par lot</h1>
  <p>Mis à jour le 3 décembre 2026 · par l’équipe MaConstruction</p>
</div></div>
<main class="page" id="contenu">
<div class="encadre"><p><strong>Réponse courte :</strong> pour suivre un budget de chantier, notez pour chaque lot le budget prévu, le devis signé
et la somme déjà payée. Le reste à payer est le devis moins le payé ; l’écart est le devis moins le budget. Le tableau ci-dessous
fait ces calculs pour vous, sans inscription, et se télécharge en CSV.</p></div>

<h2>Votre tableau de suivi</h2>
<p>Saisissez vos propres montants en euros (devis, factures). L’outil ne propose aucun prix et n’estime aucun coût.</p>
<form id="budget-form" class="outil budget">
  <div class="tableau" tabindex="0"><table>
    <thead><tr><th scope="col">Lot</th><th scope="col">Budget prévu (€)</th><th scope="col">Devis signé (€)</th><th scope="col">Déjà payé (€)</th><th scope="col">Reste à payer</th><th scope="col">Écart devis – budget</th></tr></thead>
    <tbody id="budget-lignes"></tbody>
    <tfoot><tr><th scope="row">Total</th><td id="t-budget"></td><td id="t-devis"></td><td id="t-paye"></td><td id="t-reste"></td><td id="t-ecart"></td></tr></tfoot>
  </table></div>
  <div class="actions-budget"><button class="bouton" type="button" id="budget-ajout">Ajouter un lot</button>
  <button class="bouton plein" type="button" id="budget-csv">Télécharger en CSV</button></div>
</form>
<div class="encadre" aria-live="polite"><p id="budget-message">Le calcul s’affiche ici (il demande l’activation de JavaScript). Aucune donnée n’est envoyée : tout reste sur votre appareil.</p></div>

<h2>Comment l’utiliser</h2>
<ol>
<li><strong>Avant de signer :</strong> remplissez la colonne « Budget prévu » avec ce que vous voulez dépenser par lot.</li>
<li><strong>À chaque devis signé :</strong> renseignez « Devis signé ». Si l’écart passe en positif, la ligne est surlignée.</li>
<li><strong>À chaque paiement :</strong> additionnez dans « Déjà payé » ce que vous avez réglé, factures à l’appui. Un lot payé au-delà de son devis est signalé.</li>
<li><strong>Régulièrement :</strong> téléchargez le CSV pour garder une trace datée de vos chiffres.</li>
</ol>

<h2>Questions fréquentes</h2>
{questions}

<p>Cette page informe, elle ne remplace pas un conseil de professionnel. Si vous construisez avec un constructeur en contrat CCMI,
vérifiez aussi <a href="appels-de-fonds-ccmi.html">le calendrier légal des appels de fonds</a>.</p>

<div class="encadre"><p><strong>Gardez ce suivi toujours avec vous.</strong> MaConstruction garde vos lots, vos devis,
vos factures et vos paiements au même endroit sur votre téléphone, sans inscription. <a href="{store}">Télécharger sur l’App Store</a> ·
<a href="{m["google_play"]}">Google Play</a></p></div>
<p>À lire aussi : <a href="suivre-depenses-chantier.html">suivre les dépenses de son chantier, pas à pas</a> · <a href="aide.html">Aide et contact</a></p>
</main>
<script src="budget.js"></script>
"""
    return (tete(l, PAGE_BUDGET, html.escape(titre, quote=True), html.escape(description, quote=True), donnees,
                 monolingue=True, csp=csp)
            + entete(l, PAGE_BUDGET, monolingue=True) + corps + pied(l, PAGE_BUDGET, monolingue=True))


# ---------------------------------------------------------------- page française : suivre les dépenses de son chantier

def depenses_faq():
    return [
        ("Comment suivre les dépenses de son chantier quand on construit ou rénove soi-même ?",
         "Gardez un seul endroit pour tout : une ligne par dépense avec la date, le fournisseur, le montant, le lot concerné "
         "(gros œuvre, électricité, peinture…) et la photo de la facture ou du ticket. Comparez chaque semaine le total dépensé "
         "au budget prévu de chaque lot."),
        ("Faut-il suivre les devis en plus des factures ?",
         "Oui. Le devis signé est le montant que vous vous êtes engagé à payer ; la facture dit ce qui a été réellement payé. "
         "Suivre les deux montre le reste à payer, et révèle tout de suite un dépassement avant le paiement."),
        ("Comment enregistrer un retour de matériaux ou un remboursement ?",
         "Notez-le comme une dépense négative (un avoir) sur le même lot, avec la date et un lien vers l’achat d’origine. "
         "Sinon le total dépensé est faussé et vous croyez avoir dépensé plus que la réalité."),
        ("Un tableur suffit-il ?",
         "Pour démarrer, oui : notre tableau gratuit par lot calcule le reste à payer et l’écart. Il montre ses limites quand les factures "
         "s’accumulent (photos, fournisseurs, partage avec son conjoint), d’où l’intérêt d’une application sur le téléphone."),
        ("Cette page estime-t-elle le coût de ma construction ?",
         "Non. Elle n’indique aucun prix : les montants viennent de vos devis et de vos factures. Les prix varient trop selon la région, "
         "le moment et les artisans pour être annoncés honnêtement."),
    ]


def page_depenses():
    l = "fr"
    m = T[l]["meta"]
    titre = "Suivre les dépenses de son chantier : méthode simple, lot par lot — MaConstruction"
    description = ("Comment suivre les dépenses d’un chantier de construction ou de rénovation quand on est particulier : "
                   "une ligne par dépense, un lot, une facture photographiée, devis et payé comparés. Méthode et outil gratuit.")
    store = m["app_store"] + "?ct=suivre-depenses-chantier"
    faq = depenses_faq()
    questions = "\n".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in faq)
    donnees = json_ld({
        "@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "fr", "url": url_page(l, PAGE_DEPENSES),
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]})
    donnees += json_ld({
        "@context": "https://schema.org", "@type": "Article", "headline": "Suivre les dépenses de son chantier : méthode simple, lot par lot",
        "inLanguage": "fr", "dateModified": DATE_DEPENSES, "mainEntityOfPage": url_page(l, PAGE_DEPENSES),
        "author": {"@id": ORGANISATION["@id"]}, "publisher": ORGANISATION})
    corps = f"""<div class="bandeau-titre"><div class="conteneur" style="max-width:820px">
  <h1>Suivre les dépenses de son chantier : une méthode simple</h1>
  <p>Mis à jour le 9 décembre 2026 · par l’équipe MaConstruction</p>
</div></div>
<main class="page" id="contenu">
<div class="encadre"><p><strong>Réponse courte :</strong> découpez le chantier en lots, fixez un budget par lot, puis enregistrez chaque dépense
le jour même (date, fournisseur, montant, lot, photo de la facture). Chaque semaine, comparez pour chaque lot le budget prévu, le devis signé et ce que vous avez déjà payé.
Un lot qui dépasse se voit alors tout de suite, avant que l’enveloppe entière ne soit touchée.</p></div>

<h2>Les 5 gestes qui évitent les mauvaises surprises</h2>
<ol>
<li><strong>Découper en lots.</strong> Terrassement, gros œuvre, charpente et couverture, menuiseries, plomberie, électricité, isolation, finitions… Les lots dépendent de votre projet : gardez ceux qui correspondent à vos devis.</li>
<li><strong>Fixer un budget par lot avant de signer.</strong> C’est votre décision, pas un prix donné par un site : l’écart se mesure ensuite contre ce chiffre.</li>
<li><strong>Enregistrer chaque dépense tout de suite.</strong> Date, fournisseur, montant, lot, et la photo de la facture ou du ticket. Une dépense notée trois semaines plus tard est une dépense oubliée.</li>
<li><strong>Suivre le devis signé et le payé séparément.</strong> Le reste à payer est le devis moins le payé ; l’écart est le devis moins le budget prévu.</li>
<li><strong>Prévoir une ligne « Imprévus ».</strong> Vous choisissez le montant ; cette ligne absorbe les surprises sans faire exploser un autre lot.</li>
</ol>

<h2>Ce qu’il faut noter pour chaque dépense</h2>
<div class="tableau" tabindex="0"><table><thead><tr><th scope="col">Information</th><th scope="col">Pourquoi</th></tr></thead><tbody>
<tr><td>Date</td><td>Retrouver un paiement, ordonner les échéances.</td></tr>
<tr><td>Fournisseur ou artisan</td><td>Voir combien chaque entreprise a déjà reçu.</td></tr>
<tr><td>Montant TTC</td><td>C’est ce qui sort de votre compte.</td></tr>
<tr><td>Lot</td><td>Comparer au budget prévu du lot.</td></tr>
<tr><td>Photo de la facture</td><td>Preuve en cas de désaccord, utile aussi pour vos démarches.</td></tr>
<tr><td>Avoir ou remboursement</td><td>Un retour de matériaux se déduit du lot, sinon le total est faux.</td></tr>
</tbody></table></div>

<h2>Autoconstruction : ce qui change</h2>
<p>Notre guide <a href="{PAGE_AUTO}">autoconstruction : organiser son chantier</a> détaille la méthode. Quand vous réalisez une partie des travaux vous-même, vous achetez les matériaux au lieu de signer un devis. Les retours en magasin, les achats répartis entre plusieurs fournisseurs et les frais de livraison deviennent la règle. Suivez alors chaque achat dans son lot, y compris la livraison, et gardez les avoirs : c’est la seule façon de savoir ce que le lot coûte réellement.</p>

<h2>Un outil gratuit pour commencer</h2>
<p>Notre <a href="tableau-suivi-budget-travaux.html">tableau gratuit de suivi du budget travaux par lot</a> calcule le reste à payer et l’écart, et s’exporte en CSV. Si vous construisez avec un constructeur en contrat CCMI, vérifiez aussi <a href="appels-de-fonds-ccmi.html">le calendrier légal des appels de fonds</a>.</p>

<h2>Questions fréquentes</h2>
{questions}

<p>Cette page informe, elle ne remplace pas un conseil de professionnel. Elle n’estime aucun coût de construction.</p>

<div class="encadre"><p><strong>Tout au même endroit, sur votre téléphone.</strong> MaConstruction garde vos lots, vos dépenses, vos factures,
vos devis et vos échéances, seul ou à deux, sans inscription. Version gratuite. <a href="{store}">Télécharger sur l’App Store</a> ·
<a href="{m["google_play"]}">Google Play</a></p></div>
<p><a href="{PAGE_AUTO}">autoconstruction : organiser son chantier</a> · <a href="{PAGE_RECEPTION}">réception des travaux et réserves</a> · <a href="aide.html">Aide et contact</a></p>
</main>
"""
    return (tete(l, PAGE_DEPENSES, html.escape(titre, quote=True), html.escape(description, quote=True), donnees,
                 monolingue=True)
            + entete(l, PAGE_DEPENSES, monolingue=True) + corps + pied(l, PAGE_DEPENSES, monolingue=True))


def reception_faq():
    return [
        ("Peut-on refuser de signer le procès-verbal de réception ?",
         "La fiche officielle indique que la réception peut se faire avec ou sans réserves. Vous n’êtes pas obligé de passer sous silence un défaut : "
         "notez-le dans le procès-verbal. Un désordre non signalé est considéré comme accepté."),
        ("Que se passe-t-il si je découvre un défaut après la réception ?",
         "Un défaut qui n’était pas visible lors de la réception peut être couvert par une garantie, selon sa nature. "
         "Dans l’année suivant la réception, la garantie de parfait achèvement couvre tous les désordres qui apparaissent. "
         "Écrivez au constructeur en recommandé avec avis de réception."),
        ("Quelle garantie pour un équipement qui tombe en panne ?",
         "La garantie de bon fonctionnement dure 2 ans et ne concerne que les éléments d’équipement dissociables (par exemple un ballon d’eau chaude). "
         "Son délai peut être allongé par le contrat."),
        ("Quand la garantie décennale s’applique-t-elle ?",
         "Pendant 10 ans, pour le gros œuvre et les dommages non décelables à la réception qui compromettent la solidité du bâtiment "
         "ou le rendent inhabitable ou impropre à son usage."),
        ("Cette page donne-t-elle un modèle de lettre ou un avis juridique ?",
         "Non. Elle rappelle ce que dit la fiche officielle et propose une liste pour ne rien oublier. Pour un litige, voyez un professionnel du droit "
         "ou une association de consommateurs."),
    ]


def page_reception():
    l = "fr"
    m = T[l]["meta"]
    titre = "Réception des travaux : liste des réserves à vérifier, garanties et délais — MaConstruction"
    description = ("Réception des travaux d’une maison : avec ou sans réserves, procès-verbal, garantie de parfait achèvement (1 an), "
                   "bon fonctionnement (2 ans), décennale (10 ans). Liste de contrôle gratuite, source service-public.gouv.fr.")
    store = m["app_store"] + "?ct=reception-travaux-reserves"
    faq = reception_faq()
    questions = "\n".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in faq)
    donnees = json_ld({
        "@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "fr", "url": url_page(l, PAGE_RECEPTION),
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]})
    donnees += json_ld({
        "@context": "https://schema.org", "@type": "Article", "headline": "Réception des travaux : liste des réserves, garanties et délais",
        "inLanguage": "fr", "dateModified": DATE_RECEPTION, "mainEntityOfPage": url_page(l, PAGE_RECEPTION),
        "author": {"@id": ORGANISATION["@id"]}, "publisher": ORGANISATION})
    corps = f"""<div class="bandeau-titre"><div class="conteneur" style="max-width:820px">
  <h1>Réception des travaux : la liste des réserves à vérifier</h1>
  <p>Mis à jour le 10 décembre 2026 · par l’équipe MaConstruction</p>
</div></div>
<main class="page" id="contenu">
<div class="encadre"><p><strong>Réponse courte :</strong> la réception peut se faire avec ou sans réserves, et les réserves s’écrivent dans le procès-verbal.
Un désordre signalé dans le procès-verbal est couvert par la garantie de parfait achèvement ; un désordre non signalé est considéré comme accepté.
Visitez donc le chantier en détail avant de signer, et notez tout défaut visible.</p></div>

<h2>Les trois garanties après la réception</h2>
<div class="tableau" tabindex="0"><table><thead><tr><th scope="col">Garantie</th><th scope="col">Durée</th><th scope="col">Ce qu’elle couvre</th></tr></thead><tbody>
<tr><td>Parfait achèvement</td><td>1 an</td><td>Les désordres mentionnés dans le procès-verbal et ceux qui apparaissent dans l’année suivant la réception.</td></tr>
<tr><td>Bon fonctionnement</td><td>2 ans</td><td>Les éléments d’équipement dissociables (par exemple un ballon d’eau chaude). Durée allongeable par le contrat.</td></tr>
<tr><td>Décennale</td><td>10 ans</td><td>Le gros œuvre et les dommages non décelables à la réception qui compromettent la solidité ou rendent le bâtiment inhabitable ou impropre à son usage.</td></tr>
</tbody></table></div>
<p>Dans les trois cas, la démarche passe par une lettre en recommandé avec avis de réception adressée au constructeur, qui fixe le délai de réparation.
Pour la décennale, il faut aussi signaler les désordres à l’assureur dommages-ouvrage, avec une mise en demeure en recommandé.
À défaut de réparation, une médiation ou le tribunal judiciaire restent possibles.
<br><small>Source : <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F2958" rel="noopener">service-public.gouv.fr, fiche « Réception des travaux » (F2958), vérifiée le 25 septembre 2026, lue le 10 décembre 2026</a>.</small></p>

<h2>Liste de contrôle avant de signer</h2>
<p>Cette liste est un aide-mémoire, pas une obligation légale. Cochez ce qui s’applique à votre chantier.</p>
<ul>
<li>Murs, plafonds, sols : fissures, traces, planéité, joints, plinthes.</li>
<li>Portes et fenêtres : ouverture, fermeture, serrures, joints, vitrages rayés.</li>
<li>Électricité : chaque prise et chaque interrupteur testés, tableau électrique, éclairages.</li>
<li>Plomberie : eau chaude et froide à chaque point, évacuations, fuites sous les éviers, robinetterie.</li>
<li>Chauffage et ventilation : démarrage, thermostats, bouches de ventilation.</li>
<li>Extérieur : toiture visible, gouttières, enduits, terrasse, évacuation des eaux.</li>
<li>Propreté : gravats retirés, protections ôtées.</li>
<li>Documents : plans, notices des équipements, attestations d’assurance des entreprises.</li>
</ul>

<h2>Comment noter une réserve</h2>
<ol>
<li>Une réserve par défaut : lieu précis, description, photo datée.</li>
<li>Faites écrire chaque réserve dans le procès-verbal avant de signer.</li>
<li>Gardez un exemplaire signé et les photos au même endroit.</li>
<li>Si un défaut apparaît plus tard, écrivez en recommandé avec avis de réception en décrivant les désordres.</li>
</ol>
<p>À lire aussi : <a href="suivre-depenses-chantier.html">suivre les dépenses de son chantier</a> · <a href="appels-de-fonds-ccmi.html">appels de fonds CCMI</a></p>

<h2>Questions fréquentes</h2>
{questions}

<p>Cette page informe, elle ne remplace pas un conseil de professionnel. Elle n’estime aucun coût de construction.</p>

<div class="encadre"><p><strong>Vos photos et vos documents au même endroit.</strong> MaConstruction garde vos lots, vos dépenses, vos factures et vos documents de chantier,
seul ou à deux, sans inscription. Version gratuite. <a href="{store}">Télécharger sur l’App Store</a> ·
<a href="{m["google_play"]}">Google Play</a></p></div>
<p><a href="aide.html">Aide et contact</a></p>
</main>
"""
    return (tete(l, PAGE_RECEPTION, html.escape(titre, quote=True), html.escape(description, quote=True), donnees,
                 monolingue=True)
            + entete(l, PAGE_RECEPTION, monolingue=True) + corps + pied(l, PAGE_RECEPTION, monolingue=True))


# ---------------------------------------------------------------- racine, sitemap, robots, rejoindre

def auto_faq():
    return [
        ("Par où commencer quand on construit ou rénove soi-même ?",
         "Par la liste des lots : tout ce que vous ferez vous-même et tout ce que vous confierez à un professionnel. Ensuite, "
         "un budget par lot que vous fixez vous-même, puis l’ordre des étapes. Rien ne se commande avant que cette liste existe."),
        ("Comment suivre les achats de matériaux ?",
         "Une ligne par achat : date, magasin, montant TTC, lot et photo du ticket. Les livraisons et les retours en magasin "
         "s’enregistrent dans le même lot : un retour est un avoir, noté en négatif."),
        ("Quelles règles légales s’appliquent à mon projet ?",
         "Cela dépend du projet et de la commune (déclaration ou permis, assurances, garanties). Cette page n’en donne aucune : "
         "renseignez-vous auprès du service urbanisme de votre mairie et de l’ADIL de votre département, qui conseille gratuitement."),
        ("Cette page donne-t-elle le coût de construction ?",
         "Non. Elle n’indique aucun prix : les prix varient trop selon la région, la période et les fournisseurs. Les montants "
         "viennent de vos devis et de vos tickets."),
        ("Faut-il une application ou un tableur ?",
         "Un tableur suffit pour démarrer. L’application devient utile quand les tickets et les factures s’accumulent, "
         "ou quand vous suivez le chantier à deux : elle garde tout sur le téléphone, photos comprises."),
    ]


def page_auto():
    l = "fr"
    m = T[l]["meta"]
    titre = "Autoconstruction : organiser son chantier, lot par lot — MaConstruction"
    description = ("Construire ou rénover soi-même : lister les lots, fixer un budget par lot, suivre les achats de matériaux, "
                   "garder les tickets et les avoirs. Méthode pas à pas et tableau de suivi gratuit.")
    store = m["app_store"] + "?ct=autoconstruction"
    faq = auto_faq()
    questions = "\n".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in faq)
    donnees = json_ld({
        "@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "fr", "url": url_page(l, PAGE_AUTO),
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]})
    donnees += json_ld({
        "@context": "https://schema.org", "@type": "Article", "headline": "Autoconstruction : organiser son chantier, lot par lot",
        "inLanguage": "fr", "dateModified": DATE_AUTO, "mainEntityOfPage": url_page(l, PAGE_AUTO),
        "author": {"@id": ORGANISATION["@id"]}, "publisher": ORGANISATION})
    corps = f"""<div class="bandeau-titre"><div class="conteneur" style="max-width:820px">
  <h1>Autoconstruction : organiser son chantier, lot par lot</h1>
  <p>Mis à jour le 15 décembre 2026 · par l’équipe MaConstruction</p>
</div></div>
<main class="page" id="contenu">
<div class="encadre"><p><strong>Réponse courte :</strong> pour construire ou rénover soi-même, listez d’abord les lots (ce que vous faites, ce que vous confiez),
fixez un budget par lot, mettez les lots dans l’ordre des étapes, puis notez chaque achat le jour même avec la photo du ticket.
Comparez chaque semaine le budget et le payé de chaque lot : un dépassement se voit avant qu’il ne pèse sur tout le chantier.</p></div>

<h2>Les 6 étapes d’un chantier bien tenu</h2>
<ol>
<li><strong>Lister les lots.</strong> Pour chacun : « je le fais » ou « je le confie à un professionnel ». Les lots dépendent de votre projet.</li>
<li><strong>Fixer un budget par lot.</strong> C’est votre chiffre, tiré de vos devis et de vos recherches : ce site n’en donne aucun.</li>
<li><strong>Ordonner les lots.</strong> Notez ce qui doit être fini avant que le suivant commence, et les délais de livraison des matériaux.</li>
<li><strong>Enregistrer chaque achat.</strong> Date, magasin, montant TTC, lot, photo du ticket. Livraison comprise.</li>
<li><strong>Garder les avoirs.</strong> Un retour de matériaux se note en négatif sur le même lot.</li>
<li><strong>Faire le point chaque semaine.</strong> Budget, devis, payé, reste à payer pour chaque lot, et une ligne « Imprévus » de votre choix.</li>
</ol>

<h2>Ce qui change quand on fait soi-même</h2>
<ul>
<li>Vous achetez des matériaux au lieu de signer un devis : les achats sont nombreux, petits et répartis entre plusieurs magasins.</li>
<li>Les retours et les remboursements sont fréquents : sans avoir, le lot paraît plus cher qu’il ne l’est.</li>
<li>Pour les lots confiés à des artisans, vous gardez le devis signé et vous suivez ce qui est payé.</li>
<li>Le planning compte autant que le budget : une commande en retard décale tous les lots suivants.</li>
</ul>

<h2>Un outil gratuit pour commencer</h2>
<p>Le <a href="tableau-suivi-budget-travaux.html">tableau gratuit de suivi du budget travaux par lot</a> calcule le reste à payer et l’écart, et s’exporte en CSV. Pour la méthode détaillée : <a href="suivre-depenses-chantier.html">suivre les dépenses de son chantier</a>. En fin de chantier : <a href="reception-travaux-reserves.html">réception des travaux et réserves</a>.</p>

<h2>Questions fréquentes</h2>
{questions}

<p>Cette page informe, elle ne remplace pas un conseil de professionnel. Elle n’estime aucun coût de construction et ne cite aucune règle légale : renseignez-vous auprès de votre mairie et de l’<a href="https://www.anil.org/" rel="noopener">ADIL de votre département</a>.</p>

<div class="encadre"><p><strong>Vos lots, vos tickets et vos devis sur votre téléphone.</strong> MaConstruction garde tout au même endroit,
seul ou à deux, sans inscription. Version gratuite. <a href="{store}">Télécharger sur l’App Store</a> ·
<a href="{m["google_play"]}">Google Play</a></p></div>
<p><a href="{PAGE_CCMI}">appels de fonds CCMI</a> · <a href="aide.html">Aide et contact</a></p>
</main>
"""
    return (tete(l, PAGE_AUTO, html.escape(titre, quote=True), html.escape(description, quote=True), donnees,
                 monolingue=True)
            + entete(l, PAGE_AUTO, monolingue=True) + corps + pied(l, PAGE_AUTO, monolingue=True))


def racine():
    """Accueil français servi à la racine (aucune redirection : Google et les visiteurs voient la même page)."""
    page = accueil("fr")
    page = page.replace('"../fr/"', '"./"').replace('"../', '"')
    for p in ("aide.html", "confidentialite.html", "cgu.html", PAGE_CCMI, PAGE_BUDGET, PAGE_DEPENSES, PAGE_RECEPTION, PAGE_AUTO):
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
    for page, l in [(p, x) for p in PAGES for x in LANGUES] + [(p, "fr") for p, _ in PAGES_FR]:
        if True:
            url = url_page(l, page)
            empreinte = hashlib.sha256(contenu_principal(RACINE / l / page).encode()).hexdigest()
            ancien = dates.get(url)
            if ancien is None:
                dates[url] = {"empreinte": empreinte, "date": dict(PAGES_FR).get(page, DATE_INITIALE)}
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
    for p, _ in PAGES_FR:
        lignes += ["  <url>", f"    <loc>{url_page('fr', p)}</loc>",
                   f"    <lastmod>{dates[url_page('fr', p)]}</lastmod>", "  </url>"]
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
    (RACINE / "fr" / PAGE_CCMI).write_text(page_ccmi(), encoding="utf-8")
    shutil.copyfile(TEXTES.parent / "ccmi.js", RACINE / "fr" / "ccmi.js")
    (RACINE / "fr" / PAGE_BUDGET).write_text(page_budget(), encoding="utf-8")
    shutil.copyfile(TEXTES.parent / "budget.js", RACINE / "fr" / "budget.js")
    (RACINE / "fr" / PAGE_DEPENSES).write_text(page_depenses(), encoding="utf-8")
    (RACINE / "fr" / PAGE_RECEPTION).write_text(page_reception(), encoding="utf-8")
    (RACINE / "fr" / PAGE_AUTO).write_text(page_auto(), encoding="utf-8")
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
