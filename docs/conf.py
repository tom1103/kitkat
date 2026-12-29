# -*- coding: utf-8 -*-
"""Configuration Sphinx du site Read the Docs « Documentation Danfoss ».

Le contenu (docs/<famille>/...) est genere par tools/pdf2docs (voir tools/pdf2docs/README.md).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

project = "Documentation Danfoss"
author = "MEDIA MESURES"
copyright = "Danfoss A/S pour le contenu des documentations ; MEDIA MESURES pour la mise en ligne"
language = "fr"

extensions = ["myst_parser", "offline_index"]
source_suffix = {".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "requirements.txt", "_extra"]

myst_enable_extensions = ["colon_fence", "attrs_inline"]
# le texte converti contient des balises HTML simples (<br>, <u>, <span id="page-N">),
# rendues telles quelles dans le HTML

# Le texte des PDF a deja sa typographie (guillemets, apostrophes) : la transformation
# « smartquotes » de docutils est inutile et represente ~30 % du temps de build.
smartquotes = False

# Les PDF ne respectent pas toujours une hierarchie de titres stricte et certains
# chapitres sont repris dans plusieurs gammes : ces avertissements ne sont pas des erreurs.
suppress_warnings = [
    "myst.header",
    "myst.xref_missing",
    "toc.not_included",
    "toc.no_title",
    "misc.highlighting_failure",
]

html_theme = "sphinx_rtd_theme"
html_title = "Documentation Danfoss"
html_logo = "_static/logo-danfoss.png"
html_favicon = "_static/favicon.png"
html_static_path = ["_static"]
html_extra_path = ["_extra"]  # sw.js, a la racine du site
html_css_files = ["custom.css"]
html_js_files = ["doc-titles.js", "search-context.js", "offline.js"]
html_theme_options = {
    # menu de gauche : seule la branche ouverte est developpee (sinon chaque page
    # embarquerait l'arborescence complete des ~90 documents)
    "collapse_navigation": True,
    "navigation_depth": 6,
    "titles_only": True,
    "prev_next_buttons_location": "both",
    "style_external_links": True,
}
html_show_sourcelink = False
html_copy_source = False
html_last_updated_fmt = "%d/%m/%Y"

# Recherche : index Sphinx en francais (Read the Docs le remplace par sa recherche
# plein texte serveur, qui couvre toutes les documentations du projet).
html_search_language = "fr"

if os.environ.get("READTHEDOCS"):
    html_context = {"display_github": False}
