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

Corrections automatiques des tableaux :

- **Grille d'origine** (`tablegrid.py`) : les traits du PDF sont relus et chaque caractère est
  rangé dans sa cellule, avec les cellules fusionnées (en lignes et en colonnes). Sans traits
  verticaux, les colonnes viennent de l'alignement du texte. Un tableau n'est remplacé que si
  la grille contient au moins 98,5 % de son texte ; sinon la version Markdown est gardée,
  sans ses colonnes vides.
- **Tableaux fusionnés** (`tablefix.py`) : quand le modèle de mise en page prend deux tableaux
  et le texte qui les sépare pour un seul tableau, la zone est redécoupée.

Nettoyage des pages (`pagefix.py`), d'après la position des éléments dans le PDF :

- **En-têtes et pieds de page** : textes répétés dans les marges, et logos Danfoss isolés
  (modèles dans `logos/`). Un titre de chapitre identique à l'en-tête est gardé.
- **Figures coupées** : la zone d'une image est élargie tant qu'elle coupe un tracé, une photo
  ou une légende, les morceaux d'une même figure sont réunis et le rendu est refait. Si
  l'élargissement mord sur du texte courant ou un tableau, l'image d'origine est gardée.
- **Fausses images** : les zones vides extraites comme images sont retirées.

Sont aussi écartés les signets « Blank Page » et les sommaires en double. Quand les signets
d'un PDF sont inutilisables, le sommaire est reconstitué depuis les titres numérotés.

## Rubriques

Dès quatre documents, `build_docs.py` range une gamme en rubriques (brochures, fiches
techniques, choix et dimensionnement, installation, utilisation et programmation, listes de
guides d'application, notes de version) d'après le type et le nom donnés dans le catalogue :
voir `RUBRICS`. Les options gardent les groupes du catalogue. L'adresse des documents ne
dépend pas de leur rubrique.

## Consultation hors ligne

La page `hors-ligne.md` enregistre les gammes choisies dans le navigateur
(`_static/offline.js`) et `_extra/sw.js` les sert sans réseau. Les listes de fichiers sont
écrites à chaque construction par l'extension Sphinx `offline_index.py`.

Sont retirés car remplacés par le site : les en-têtes et pieds de page répétés, le
sommaire imprimé, avec ou sans signet (remplacé par le menu) et l'index alphabétique final (remplacé par la
recherche).

## Régénérer le site

Prérequis : Python 3.10+ et `pip install -r tools/pdf2docs/requirements.txt`.

```bash
python tools/pdf2docs/fetch.py        # 1. télécharge les PDF du catalogue (~600 Mo) dans .pdfcache/pdf
python tools/pdf2docs/convert.py      # 2. conversion page par page (≈ 45 min la 1re fois, puis seulement les PDF modifiés)
python tools/pdf2docs/tablegrid.py    # 3. relit la grille des tableaux (≈ 5 min)
python tools/pdf2docs/pagefix.py      # 4. marges, logos et figures coupées (≈ 3 min, 10 min la 1re fois)
python tools/pdf2docs/build_docs.py   # 5. assemble docs/ : gammes, rubriques, documents, chapitres, images
python -m sphinx -b html -j auto docs docs/_build/html   # 6. (optionnel) aperçu local
```

Puis commiter `docs/` : Read the Docs reconstruit le site à chaque push
(configuration : `.readthedocs.yaml`).

Options :

- `--all-langs` (sur les trois scripts) : publie toutes les langues disponibles (FR **et** EN)
  au lieu d'une seule version par document (FR si elle existe, sinon EN).
- `convert.py --only <texte>` : ne convertit que les documents dont le chemin contient ce texte.
- `convert.py --jobs N` : nombre de processus (par défaut : nombre de cœurs − 2).

Ajouter un document = l'ajouter dans `data/catalog.yaml` (comme pour le portail), puis
relancer les étapes 1 à 4. Le cache `.pdfcache/` (hors dépôt) évite de tout refaire.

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
  <famille>/<gamme>/<rubrique>/    liste des documents d'une rubrique
  <famille>/<gamme>/<document>/    un dossier par PDF : index.md (fiche, couverture, sommaire),
                                   NN-chapitre.md, _img/ (images et schémas)
  hors-ligne.md, _extra/sw.js      consultation hors ligne
  conf.py, _static/                configuration et habillage (ne sont pas régénérés,
                                   sauf _static/doc-titles.js)
```

Un même PDF cité dans plusieurs gammes (ex. manuel STO iC7, guide bus de terrain) n'est
converti qu'une fois et apparaît dans le menu de chaque gamme concernée.

## Limites connues

La conversion est automatique (PyMuPDF + modèle de mise en page de `pymupdf4llm`) :

- les mises en page en colonnes très chargées (brochures commerciales) peuvent mélanger
  l'ordre de certains paragraphes ;
- les quelques tableaux dont la grille n'a pas pu être relue restent en Markdown : leurs cellules
  fusionnées peuvent y être coupées ou décalées ;
- le texte écrit *dans* un schéma fait partie de l'image (il n'est pas recherchable).

Pour toute valeur critique, le lien vers le PDF officiel est en tête de chaque document.
