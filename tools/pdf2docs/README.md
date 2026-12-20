# pdf2docs — documentations Danfoss sur Read the Docs

Ces scripts recréent les documentations PDF Danfoss du catalogue (`data/catalog.yaml`)
sous forme de site Sphinx (`docs/`), publié sur Read the Docs : une seule adresse pour
parcourir **toutes** les documentations de **toutes** les gammes et y faire des
recherches, sans rien télécharger.

## Ce qui est repris de chaque PDF

| Élément du PDF | Dans le site |
|---|---|
| Chapitres et sections (signets du PDF) | une page par chapitre ; les chapitres de plus de 30 pages sont découpés en une page par section |
| Titres et sous-titres | titres de la page, même numérotation (« 8.2.2 … ») |
| Texte, listes, gras / italique, liens | repris tels quels |
| Tableaux | tableaux HTML (défilement horizontal si large) |
| Photos, illustrations | images PNG |
| Schémas, plans d'encombrement, graphiques (dessins vectoriels) | rendus en PNG à 150 dpi |
| Légendes (« Illustration 20 : Dimensions de FA06 », « Tableau 9 : … ») | conservées sous l'image ou le tableau |
| Numéros de page d'origine | ancre `#page-N` dans chaque page du site |
| PDF officiel | lien en tête de chaque document (il reste la référence) |

Deux corrections automatiques des tableaux (`tablefix.py`) :

- **Tableaux fusionnés** : quand deux tableaux sans traits verticaux se suivent, séparés
  par une phrase et un titre (fiches de paramètres des guides de programmation VLT), le
  modèle de mise en page les détecte comme un seul tableau. La zone est redécoupée à
  partir de la position des mots dans le PDF, et la phrase et le titre sont remis entre
  les deux tableaux (~500 tableaux concernés).
- **Cellules sur plusieurs colonnes** : un en-tête comme « Sortie nominale 400 V » placé
  au-dessus de deux colonnes est coupé à l'extraction (« Sortie no | minale 400 V »).
  Le Markdown ne permet pas de fusionner des cellules : le texte est recollé dans la
  première cellule, et les suivantes restent vides.

Sont retirés car remplacés par le site : les en-têtes et pieds de page répétés, le
sommaire imprimé (remplacé par le menu) et l'index alphabétique final (remplacé par la
recherche).

## Régénérer le site

Prérequis : Python 3.10+ et `pip install -r tools/pdf2docs/requirements.txt`.

```bash
python tools/pdf2docs/fetch.py        # 1. télécharge les PDF du catalogue (~600 Mo) dans .pdfcache/pdf
python tools/pdf2docs/convert.py      # 2. conversion page par page (≈ 45 min la 1re fois, puis seulement les PDF modifiés)
python tools/pdf2docs/build_docs.py   # 3. assemble docs/ : gammes, documents, chapitres, images
python -m sphinx -b html -j auto docs docs/_build/html   # 4. (optionnel) aperçu local
```

Puis commiter `docs/` : Read the Docs reconstruit le site à chaque push
(configuration : `.readthedocs.yaml`).

Options :

- `--all-langs` (sur les trois scripts) : publie toutes les langues disponibles (FR **et** EN)
  au lieu d'une seule version par document (FR si elle existe, sinon EN).
- `convert.py --only <texte>` : ne convertit que les documents dont le chemin contient ce texte.
- `convert.py --jobs N` : nombre de processus (par défaut : nombre de cœurs − 2).

Ajouter un document = l'ajouter dans `data/catalog.yaml` (comme pour le portail), puis
relancer les étapes 1 à 3. Le cache `.pdfcache/` (hors dépôt) évite de tout refaire.

## Publier sur Read the Docs

1. Sur <https://readthedocs.org> (ou Read the Docs for Business pour un site privé),
   *Import a Project* → choisir ce dépôt GitHub.
2. Dans *Settings* du projet : langue **Français**, branche par défaut = la branche qui
   contient `docs/` (ex. `main` une fois la branche fusionnée).
3. Le build utilise `.readthedocs.yaml` (Sphinx, build parallèle `-j auto`). Il dure
   quelques minutes (~1 400 pages, ~5 800 images). En cas de dépassement de la limite de
   temps, demander une augmentation au support Read the Docs.
4. La recherche de Read the Docs (plein texte, côté serveur) indexe automatiquement
   toutes les pages : une seule barre de recherche pour toutes les documentations.

> Les documentations restent la propriété de Danfoss : avant de rendre le site
> **public**, vérifier que la rediffusion intégrale est autorisée (accord distributeur),
> sinon utiliser un projet privé (Read the Docs for Business).

## Organisation du site

```
docs/
  index.md                         accueil : familles de produits
  <famille>/index.md               ex. ic7/ : gammes iC7 Automation, iC7 AQUA, iC7-HVACR
  <famille>/<gamme>/index.md       documentations de la gamme
  <famille>/<gamme>/<document>/    un dossier par PDF : index.md (fiche, couverture, sommaire),
                                   NN-chapitre.md, _img/ (images et schémas)
  conf.py, _static/                configuration et habillage (ne sont pas régénérés,
                                   sauf _static/doc-titles.js)
```

Un même PDF cité dans plusieurs gammes (ex. manuel STO iC7, guide bus de terrain) n'est
converti qu'une fois et apparaît dans le menu de chaque gamme concernée.

## Limites connues

La conversion est automatique (PyMuPDF + modèle de mise en page de `pymupdf4llm`) :

- les mises en page en colonnes très chargées (brochures commerciales) peuvent mélanger
  l'ordre de certains paragraphes ;
- une cellule qui couvre plusieurs **lignes** (ex. châssis « FK03 » commun à plusieurs
  références) n'apparaît que sur une ligne du tableau ; ses valeurs sur deux lignes
  (« 9,0 » / « (19,8) ») peuvent tomber sur deux rangées différentes ;
- le texte écrit *dans* un schéma fait partie de l'image (il n'est pas recherchable).

Pour toute valeur critique, le lien vers le PDF officiel est en tête de chaque document.
