# -*- coding: utf-8 -*-
"""Etape 3 : assemble le site Sphinx (docs/) a partir des conversions.

    python tools/pdf2docs/build_docs.py [--all-langs]

Arborescence produite (tout est regenere a chaque lancement) :

    docs/index.md                                 accueil, une entree par famille
    docs/<famille>/index.md                       gammes de la famille
    docs/<famille>/<gamme>/index.md               documentations de la gamme
    docs/<famille>/<gamme>/<doc>/index.md         page d'accueil du document (couverture, sommaire)
    docs/<famille>/<gamme>/<doc>/NN-chapitre.md   un fichier par chapitre (sous-dossier si le
                                                  chapitre est long : un fichier par section)
    docs/<famille>/<gamme>/<doc>/_img/*.png       images et schemas du document

Le decoupage suit les signets (sommaire) du PDF. Chaque page du PDF d'origine reste
reperable : ancre #page-N dans le texte et lien vers le PDF officiel en tete de document.
"""
import argparse
import collections
import json
import os
import re
import shutil
import sys
import unicodedata
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog  # noqa: E402
import pagefix  # noqa: E402
import tablefix  # noqa: E402
import tablegrid  # noqa: E402

CONV_DIR = os.path.join(catalog.ROOT, ".pdfcache", "conv")
OPT_DIR = os.path.join(catalog.ROOT, ".pdfcache", "opt")
DOCS = os.path.join(catalog.ROOT, "docs")
MAX_PAGES = 30          # au-dela, un chapitre est decoupe en sections
TYPE_LABELS = {
    "brochure": "Brochure", "guide": "Guide / manuel", "manual": "Manuel",
    "datasheet": "Fiche technique", "list": "Liste de guides d'application",
    "drawings": "Encombrements", "software": "Logiciel",
}
SKIP_TOC = re.compile(r"^\s*(table des mati[eè]res|sommaire|contents?|table of contents|"
                      r"inhalt|inhaltsverzeichnis|index|indice)\s*$", re.I)
CAPTION = re.compile(r"^\s*(Illustration|Tableau|Figure|Fig\.|Table|Abbildung|Graphique|Exemple)"
                     r"\s*[0-9A-Z][^\n]{0,200}$")
SAFETY = re.compile(r"^(WARNING|CAUTION|NOTICE|NOTE|DANGER|AVERTISSEMENT|ATTENTION|AVIS|"
                    r"REMARQUE|ADVERTENCIA|WARNUNG|VORSICHT|HINWEIS)\s*!?$", re.I)
BLANK = re.compile(r"^\s*(blank page|page (?:blanche|vierge)|leerseite)\s*$", re.I)
# Rubriques d'une gamme, dans l'ordre d'affichage : (dossier, titre, types, motif du nom).
# La premiere qui correspond l'emporte.
RUBRICS = [
    ("notes-de-version", "Notes de version", None, r"notes? de version"),
    ("listes-applications", "Listes de guides d'application", ("list",), None),
    ("presentation", "Brochures", ("brochure",), None),
    ("installation", "Installation", None, r"installation"),
    ("conception", "Choix et dimensionnement", None,
     r"dimensionnement|configuration|s[ée]lection|conception"),
    ("fiches-techniques", "Fiches techniques", ("datasheet",), None),
    ("utilisation", "Utilisation et programmation", None, None),
]
RUBRIC_ORDER = ["presentation", "fiches-techniques", "conception", "installation",
                "utilisation", "listes-applications", "notes-de-version"]
MIN_RUBRICS = 4         # en dessous, une gamme garde une liste simple
STATS = collections.Counter()
TOC_LOG = []  # pages de sommaire imprime ecartees sans signet
PAGE_MARK = "\x00PAGE %d\x00"
CURRENT = {"img": None}
IMG_WIDTH = {}  # largeur en pixels des images du document en cours
PAGE_RE = re.compile("\x00PAGE (\\d+)\x00")


# --------------------------------------------------------------------------- nettoyage

def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]+", "", s)


def norm_edge(line):
    """Forme normalisee d'une ligne d'en-tete/pied de page (sans chiffres ni mise en forme)."""
    return re.sub(r"[\d\s*_>|.]+", " ", line).strip().lower()


def edge_lines(lines):
    idx = [i for i, l in enumerate(lines) if l.strip()]
    return idx[:2] + idx[-2:]


def is_edge_candidate(line):
    s = line.strip()
    return s and not s.startswith(("|", "#", "!", "<", "-", "[")) and len(s) < 400


def clean_mark(text):
    # glyphes isoles marques par l'extraction : "sim <mark>p</mark> lifiee" -> "simplifiee"
    text = re.sub(r"\*\*\s*\*\*\s*(?=<mark>)", "", text)
    text = re.sub(r"\s?<mark>(.*?)</mark>\s?", r"\1", text)
    return text


def picture_block(match, page_text):
    """Bloc 'picture text' : on garde la legende (Illustration n : ...) si elle n'est pas
    deja dans la page ; le reste du texte est dans l'image elle-meme."""
    parts = [p.strip() for p in re.split(r"<br\s*/?>|\n", match.group(1)) if p.strip()]
    out = []
    for p in parts:
        if CAPTION.match(p) and norm(p) not in norm(page_text.replace(match.group(0), "")):
            out.append("*%s*" % p.replace("*", ""))
    return ("\n\n" + "\n\n".join(out) + "\n\n") if out else "\n"


def image_ref(path, img_map):
    """Lien image Markdown, a la taille qu'avait l'image dans le PDF (rendu 150 dpi ->
    largeur CSS = pixels x 96/150 ; la feuille de style limite a la largeur de la page)."""
    name = img_map.get(os.path.basename(path.replace("\\", "/")), os.path.basename(path))
    if not name:  # logo, ou morceau reuni dans une figure complete
        return ""
    w = IMG_WIDTH.get(name)
    return "![](\x01IMG/%s)%s" % (name, "{width=%dpx}" % round(w * 96 / 150) if w else "")


LEADER = re.compile(r"(?:\.{4,}|(?:\. ){4,}|…+)[\s.*|]*(?:<br>)?[\s*]*\d{1,3}(?:[-.]\d+)?(?:, ?\d{1,3})*[\s*|]*$")


def toc_page(text, ratio=0.6):
    """Page de sommaire imprime ou d'index : presque toutes les lignes sont du type
    « Titre ........ 12 »."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    lines = [l for l in text.split("\n") if re.search(r"[A-Za-zÀ-ÿ]{3}", l)]
    hits = sum(1 for l in lines if LEADER.search(l))
    return hits >= 6 and hits >= ratio * len(lines) and not has_prose(text)


def has_prose(text):
    """Vrai texte redige sur la page (elle ne peut alors pas etre ecartee en entier)."""
    return sum(len(l) for l in text.split("\n")
               if len(l) > 90 and not l.startswith("|") and not LEADER.search(l)) > 250


def drop_toc_tables(text):
    """Retire d'une page mixte les blocs de tableau qui sont un sommaire imprime."""
    def block(m):
        rows = [l for l in m.group(0).split("\n") if re.search(r"[A-Za-zÀ-ÿ]{3}", l)]
        hits = sum(1 for l in rows if LEADER.search(l))
        if hits >= 6 and hits >= 0.5 * len(rows):
            STATS["sommaires de page"] += 1
            return "\n"
        return m.group(0)
    return re.sub(r"(?:^\|.*(?:\n|$))+", block, text, flags=re.M)


def printed_toc(pages, n):
    """Sommaires imprimes et index sans signet : pages a points de conduite, et pages
    intitulees « Sommaire / Contents » en debut de document avec leurs suites."""
    out = {p for p in pages if toc_page(pages[p])}
    p = 1
    while p <= min(n, 15):
        titled = any(SKIP_TOC.match(re.sub(r"<[^>]+>|[*#|_]", "", l)) for l in pages[p].split("\n") if l.strip())
        if titled and n > 6:
            while p <= n and looks_like_toc(pages[p], 0.6) and not has_prose(pages[p]):
                out.add(p)
                p += 1
        p += 1
    return out


NUMBERED = re.compile(r"^#{1,6}\s+\**\d{1,2}(?:\.\d+)*\.?\s+\S")  # vrai titre de chapitre, jamais un en-tete


def drop_running(text, fix):
    """Retire les en-tetes et pieds de page reperes dans le PDF (pagefix). Un texte present
    aussi dans le corps de la page (titre de chapitre) y est conserve."""
    drop, body = fix.get("drop") or {}, fix.get("body") or {}
    if not drop:
        return text
    lines = text.split("\n")
    where = collections.defaultdict(list)
    keys = sorted(drop, key=len, reverse=True)
    for i, l in enumerate(lines):
        if l.lstrip().startswith(("|", "!", "<!--")) or not l.strip() or NUMBERED.match(l):
            continue
        rest, used = pagefix.norm(re.sub(r"<[^>]+>", "", l)), []
        while rest:
            k = next((k for k in keys if rest.startswith(k)), None)
            if not k:
                break
            used.append(k)
            rest = rest[len(k):]
        if used and not rest:
            where[tuple(used)].append(i)
    gone = set()
    for used, idx in where.items():
        extra = len(idx) - (body.get(used[0], 0) if len(used) == 1 else 0)
        if extra > 0:
            gone.update(idx[:extra] if drop[used[0]] else idx[-extra:])
    STATS["entetes"] += len(gone)
    return "\n".join(l for i, l in enumerate(lines) if i not in gone)


def clean_page(text, edges_to_drop, img_map, words=None, grids=None, fix=None):
    text = drop_running(clean_mark(text), fix or {})
    if words:
        text = tablegrid.replace_tables(text, grids or [], STATS)
        text = tablefix.merge_split_cells(text, words)
    text = re.sub(r"<!-- Start of picture text -->(.*?)<!-- End of picture text -->",
                  lambda m: picture_block(m, text), text, flags=re.S)
    lines = text.split("\n")
    edge_idx = set(edge_lines(lines))
    out = []
    for i, l in enumerate(lines):
        s = l.strip()
        if i in edge_idx and is_edge_candidate(l):
            if norm_edge(l) in edges_to_drop or re.search(r"\S {12,}\S", l) or \
                    re.search(r"Danfoss A/S ©", l):
                continue
        # puces Wingdings ("l", "n", "q") rendues comme une lettre
        l = re.sub(r"^(\s*[-*]) [lnqu§] (?=\S)", r"\1 ", l)
        # images : chemin relatif au document + texte alternatif
        l = re.sub(r"!\[[^\]]*\]\(([^)]+)\)", lambda m: image_ref(m.group(1), img_map), l)
        # intitules de figures/tableaux detectes comme titres -> legende en gras
        m = re.match(r"^#{4,6}\s+(.*)$", l)
        if m and CAPTION.match(m.group(1).replace("*", "")):
            l = "**%s**" % m.group(1).replace("*", "").strip()
        # mentions de securite (AVERTISSEMENT, ATTENTION...) detectees comme titres
        m = re.match(r"^#{1,6}\s+(.*)$", l)
        if m and SAFETY.match(re.sub(r"<[^>]+>|\*", "", m.group(1)).strip()):
            l = "**%s**" % re.sub(r"<[^>]+>|\*", "", m.group(1)).strip()
        # titres : sans gras parasite ni puce Wingdings
        m = re.match(r"^(#{1,6})\s+(.*)$", l)
        if m:
            t = re.sub(r"\*\*|__", "", m.group(2)).strip()
            t = re.sub(r"^(?:[■●•▪◆]|[nlq§](?=\s+[A-ZÀ-Ý0-9]))\s+", "", t)
            l = "%s %s" % (m.group(1), t)
        out.append(l.rstrip())
    text = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def doc_edges(pages):
    """Lignes d'en-tete/pied de page repetees sur au moins 3 pages."""
    cnt = collections.Counter()
    for t in pages.values():
        lines = clean_mark(t).split("\n")
        for i in set(edge_lines(lines)):
            if is_edge_candidate(lines[i]):
                cnt[norm_edge(lines[i])] += 1
    return {k for k, v in cnt.items() if v >= 3 and k}


# --------------------------------------------------------------------------- decoupage

class Node:
    def __init__(self, title, level, page):
        # puce Wingdings en tete de signet ("n Avertissements")
        title = re.sub(r"^\s*(?:[■●•▪◆]|[nlq§](?=\s+[A-ZÀ-Ý0-9]))\s+", "", title)
        self.title, self.level, self.page = title.strip(), level, page
        self.start = self.end = 0
        self.children = []


def find_heading(full, title, page_starts, page, after):
    """Position du titre `title` attendu sur la page `page` (ou juste apres)."""
    nt = norm(re.sub(r"^\s*[\d.]+\s*", "", title))
    lo = max(after, page_starts.get(page, after))
    hi = page_starts.get(page + 2, len(full))
    region = full[lo:hi]
    best = None
    for m in re.finditer(r"^#{1,6} (.*)$", region, flags=re.M):
        nh = norm(re.sub(r"^\s*[\d.]+\s*", "", m.group(1)))
        if nh and nt and (nh == nt or (len(nt) > 6 and (nh.startswith(nt) or nt.startswith(nh)))):
            best = lo + m.start()
            break
    if best is None:
        for m in re.finditer(r"^(.*)$", region, flags=re.M):
            if nt and norm(re.sub(r"^\s*[\d.]+\s*", "", m.group(1).replace("*", ""))) == nt:
                best = lo + m.start()
                break
    if best is None:
        best = max(after, page_starts.get(page, after))
    return best


def clean_toc(toc):
    """Signets utilisables : sans pages blanches, sans prefixe technique (« 0BIntroduction »)
    ni doublons (certains PDF contiennent deux fois le meme sommaire)."""
    out, seen = [], set()
    for lvl, title, page in toc:
        if BLANK.match(title):
            continue
        title = re.sub(r"^((?:[\d.]+\s+)?)\d{1,3}B(?=[A-ZÀ-Ý])", r"\1", title)
        num = re.match(r"^\s*([\d.]*)", title).group(1)
        key = (num, norm(title), page)
        if key in seen and norm(title):
            continue
        seen.add(key)
        out.append([lvl, title, page])
    return out


def poor_toc(toc, n):
    """Signets inexploitables : ils s'arretent au tout debut d'un long document."""
    pages = [p for _, t, p in toc if not SKIP_TOC.match(t)]
    return n > 12 and (not pages or max(pages) < 0.25 * n)


def synth_toc(pages):
    """Sommaire reconstitue a partir des titres numerotes (1, 1.1, 1.1.1...) quand le PDF
    n'a pas de signets. Les pages 'Sommaire/Contents' sont reperees pour etre ecartees."""
    toc, chapter, last = [], 0, None
    for p in sorted(pages):
        for m in re.finditer(r"^#{1,6} (.+)$", pages[p], flags=re.M):
            title = re.sub(r"<[^>]+>|\*", "", m.group(1)).strip()
            if SKIP_TOC.match(title):
                toc.append([1, title, p])
                continue
            mm = re.match(r"^(\d{1,2}(?:\.\d{1,2}){0,3})\.?\s+(\S.*)$", title)
            if not mm:
                continue
            nums = [int(x) for x in mm.group(1).split(".")]
            if len(nums) == 1:
                if nums[0] != chapter + 1:
                    continue
                chapter = nums[0]
            elif nums[0] != chapter:
                continue
            key = tuple(nums)
            if last and key <= last:
                continue
            last = key
            toc.append([len(nums), title, p])
    # au moins deux chapitres pour que le decoupage ait un sens
    return toc if sum(1 for t in toc if t[0] == 1 and not SKIP_TOC.match(t[1])) >= 2 else \
        [t for t in toc if SKIP_TOC.match(t[1])]


def looks_like_toc(text, ratio=0.4):
    """Page de sommaire : la plupart des lignes finissent par un numero de page."""
    lines = [l for l in re.split(r"\n|<br>", text) if re.search(r"[A-Za-zÀ-ÿ]{3}", l)]
    if not lines:
        return False
    hits = sum(1 for l in lines if re.search(r"(\.{3,}|…)\s*\d+|[\s|]\d{1,3}\s*\|?\s*$", l))
    return hits >= 3 and hits >= ratio * len(lines)


def skipped_pages(toc, n, pages=None):
    """Pages du sommaire imprime et de l'index alphabetique (signets SKIP_TOC).
    `pages` (texte par page) est donne pour un sommaire reconstitue : on n'ecarte alors
    que les pages qui ont l'allure d'un sommaire."""
    if pages is not None:
        out = set()
        for _, t, p in toc:
            if not SKIP_TOC.match(t):
                continue
            q = p
            while q <= n and q < p + 15 and looks_like_toc(pages.get(q, "")):
                out.add(q)
                q += 1
        return out
    entries = [(lvl, t, p) for lvl, t, p in toc if p >= 1 and t.strip()]
    out = set()
    for i, (lvl, t, p) in enumerate(entries):
        if not SKIP_TOC.match(t):
            continue
        # jusqu'au signet suivant, quel que soit son niveau ; sans signet suivant :
        # l'index va jusqu'a la fin, le sommaire n'occupe que sa page. Dans tous les cas
        # au plus quelques pages, pour ne jamais ecarter le contenu du document.
        is_index = re.match(r"^\s*(?:index|indice)\s*$", t, re.I)
        nxt = next((q for _, _, q in entries[i + 1:] if q > p), n + 1 if is_index else p + 1)
        out.update(range(p, min(nxt, n + 1, p + (30 if is_index else 15))))
    return out


def build_tree(toc, full, page_starts):
    entries = [(lvl, t, p) for lvl, t, p in toc if p >= 1 and t.strip()]
    # on ecarte le sommaire imprime et l'index alphabetique (remplaces par la navigation
    # du site et la recherche), ainsi que leurs sous-entrees
    kept, skip_level = [], None
    for lvl, t, p in entries:
        # certains PDF rangent leurs vrais chapitres (numerotes) sous le signet du sommaire
        if skip_level is not None and lvl > skip_level and not re.match(r"^\d", t):
            continue
        skip_level = None
        if SKIP_TOC.match(t):
            skip_level = lvl
            continue
        kept.append(Node(t, lvl, p))
    pos = 0
    for n in kept:
        n.start = pos = find_heading(full, n.title, page_starts, n.page, pos)
    root = Node("", 0, 1)
    root.end = len(full)
    stack = [root]
    for n in kept:
        while stack[-1].level >= n.level:
            stack.pop()
        stack[-1].children.append(n)
        stack.append(n)

    def close(node, end):
        node.end = end
        for i, c in enumerate(node.children):
            close(c, node.children[i + 1].start if i + 1 < len(node.children) else end)
    close(root, len(full))
    # sommaire reduit a un seul titre de document : on descend d'un niveau
    while len(root.children) == 1 and root.children[0].children:
        only = root.children[0]
        root.children = only.children
    return root


def pages_of(full, start, end):
    first = PAGE_RE.findall(full[:start])
    inside = PAGE_RE.findall(full[start:end])
    a = int(first[-1]) if first else 1
    b = int(inside[-1]) if inside else a
    return a, b


def fix_headings(text, title):
    """Le fichier commence par un titre de niveau 1 ; les autres titres sont decales."""
    lines = text.split("\n")
    first = next((i for i, l in enumerate(lines) if l.strip()), None)
    if first is None or not re.match(r"^#{1,6} ", lines[first]):
        lines.insert(0, "# " + title)
        lines.insert(1, "")
        first = 0
    shift = len(re.match(r"^(#+)", lines[first]).group(1)) - 1
    lines[first] = "# " + re.sub(r"^#+\s*", "", lines[first])
    num = re.compile(r"^(\d{1,2}(?:\.\d{1,3}){0,4})\.?\s+\S")
    top = num.match(lines[first][2:])
    top_depth = len(top.group(1).split(".")) if top else None
    for i in range(first + 1, len(lines)):
        m = re.match(r"^(#{1,6}) (.*)$", lines[i])
        if m:
            n = num.match(m.group(2))
            if n and top_depth:
                # titre numerote : le niveau suit la numerotation (8.2 -> 8.2.1 -> 8.2.1.1)
                lvl = len(n.group(1).split(".")) - top_depth + 1
            else:
                lvl = len(m.group(1)) - shift
            lines[i] = "#" * min(6, max(2, lvl)) + " " + m.group(2)
    return "\n".join(lines)


def render(text):
    """Remplace les marqueurs de page par des ancres HTML (#page-N)."""
    text = PAGE_RE.sub(lambda m: '\n\n<span id="page-%s"></span>\n\n' % m.group(1), text)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def write(path, text, img_dir=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if img_dir:
        rel = os.path.relpath(img_dir, os.path.dirname(path)).replace(os.sep, "/")
        text = text.replace("\x01IMG", rel)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def toctree(entries, maxdepth=1, caption=None, hidden=False):
    opts = [":maxdepth: %d" % maxdepth]
    if caption:
        opts.append(":caption: %s" % caption)
    if hidden:
        opts.append(":hidden:")
    return "```{toctree}\n%s\n\n%s\n```\n" % ("\n".join(opts), "\n".join(entries))


def emit_node(node, full, base_dir, idx, pdf_url):
    """Ecrit un chapitre ; renvoie son nom de document relatif a base_dir."""
    slug = "%02d-%s" % (idx, catalog.slugify(re.sub(r"^\s*[\d.]+\s+", "", node.title))[:60])
    a, b = pages_of(full, node.start, node.end)
    if node.children and (b - a + 1) > MAX_PAGES:
        intro = full[node.start:node.children[0].start]
        body = fix_headings(intro.strip(), node.title)
        names = [emit_node(c, full, os.path.join(base_dir, slug), i + 1, pdf_url)
                 for i, c in enumerate(node.children)]
        body += "\n\n" + toctree(names, maxdepth=1)
        write(os.path.join(base_dir, slug, "index.md"), render(body), CURRENT["img"])
        return slug + "/index"
    body = fix_headings(full[node.start:node.end].strip(), node.title)
    write(os.path.join(base_dir, slug + ".md"), render(body), CURRENT["img"])
    return slug


def meta_box(doc, info, extra=""):
    pages = info["pages"]
    lang = {"FR": "Français", "EN": "Anglais", "DE": "Allemand"}.get(doc["lang"], doc["lang"])
    return (
        "```{admonition} Document d'origine\n:class: note\n\n"
        "- **Gamme** : %s\n- **Type** : %s\n- **Langue** : %s\n- **Pages** : %d\n"
        "- **PDF officiel Danfoss** : <%s>\n%s```\n" % (
            doc["category"], TYPE_LABELS.get(doc["type"], doc["type"] or "Document"),
            lang, pages, doc["url"], extra))


def optimize_image(src, key, short, img_dir):
    """Copie une image dans le site en la compressant sans perte visible :
    palette exacte (schemas, plans : <= 256 couleurs), palette 256 couleurs (dessins
    anti-aliases), JPEG qualite 88 (photos). Resultat mis en cache dans .pdfcache/opt."""
    from PIL import Image

    cache_dir = os.path.join(OPT_DIR, key)
    os.makedirs(cache_dir, exist_ok=True)
    stamp = "%s-%d" % (short, os.path.getsize(src))
    for ext in ("png", "jpg"):
        cached = os.path.join(cache_dir, "%s.%s" % (stamp, ext))
        if os.path.exists(cached):
            break
    else:
        im = Image.open(src)
        im.load()
        rgb = im.convert("RGB")
        colors = rgb.getcolors(1 << 16)
        if colors is not None and len(colors) <= 256:
            ext, out = "png", rgb.quantize(colors=len(colors), method=Image.Quantize.FASTOCTREE)
        elif colors is None:
            ext, out = "jpg", rgb
        else:
            ext, out = "png", rgb.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        cached = os.path.join(cache_dir, "%s.%s" % (stamp, ext))
        if ext == "jpg":
            out.save(cached, "JPEG", quality=88, optimize=True)
        else:
            out.save(cached, "PNG", optimize=True)
        if os.path.getsize(cached) > os.path.getsize(src):  # rare : on garde l'original
            os.remove(cached)
            ext = "png"
            cached = os.path.join(cache_dir, "%s.%s" % (stamp, ext))
            shutil.copyfile(src, cached)
    name = "%s.%s" % (short, ext)
    shutil.copyfile(cached, os.path.join(img_dir, name))
    with Image.open(cached) as im:
        IMG_WIDTH[name] = im.width
    return name


def page_words(pdf, p):
    """Mots de la page p du PDF, seulement si elle contient un tableau (cout)."""
    return tablefix.page_words(pdf[p - 1])


def prune_images(out_dir, img_dir):
    """Supprime les images extraites qui ne sont citees dans aucune page du document."""
    used = set()
    for base, _, files in os.walk(out_dir):
        for f in files:
            if f.endswith(".md"):
                used.update(re.findall(r"_img/([^)\s]+)\)", open(os.path.join(base, f), encoding="utf-8").read()))
    for f in os.listdir(img_dir):
        if f not in used:
            os.remove(os.path.join(img_dir, f))


def build_document(doc):
    conv = os.path.join(CONV_DIR, doc["key"])
    info = json.load(open(os.path.join(conv, "done.json"), encoding="utf-8"))
    n = info["pages"]
    raw = {}
    for p in range(1, n + 1):
        f = os.path.join(conv, "pages", "%d.md" % p)
        raw[p] = open(f, encoding="utf-8").read() if os.path.exists(f) else ""

    # images : noms courts, copie dans le dossier du document
    out_dir = os.path.join(DOCS, *doc["path"].split("/"))
    img_dir = os.path.join(out_dir, "_img")
    CURRENT["img"] = img_dir
    os.makedirs(img_dir, exist_ok=True)
    img_map = {}
    IMG_WIDTH.clear()
    fixes = pagefix.load(doc["key"])
    redrawn = {f: new for v in fixes.values() for f, new in v["img"].items()}
    src_img = os.path.join(conv, "img")
    if os.path.isdir(src_img):
        cited = set(re.findall(r"([^/\\()]+\.png)\)", "\n".join(raw.values())))
        for f in os.listdir(src_img):
            if f not in cited:
                continue
            m = re.search(r"-(\d{4})-(\d+)\.(\w+)$", f)
            short = "p%s-%s" % (m.group(1), m.group(2)) if m else os.path.splitext(f)[0]
            src = os.path.join(src_img, f)
            if f in redrawn:
                if not redrawn[f]:
                    img_map[f] = ""
                    STATS["images retirees"] += 1
                    continue
                src = os.path.join(pagefix.FIG_DIR, doc["key"], redrawn[f])
                STATS["figures recomposees"] += 1
            img_map[f] = optimize_image(src, doc["key"], short, img_dir)

    edges = doc_edges(raw) if n >= 4 else set()
    import pymupdf
    pdf = pymupdf.open(os.path.join(catalog.ROOT, ".pdfcache", "pdf", doc["key"] + ".pdf"))
    grids = tablegrid.load(doc["key"])
    toc = clean_toc(info["toc"])
    skip = skipped_pages(toc, n)
    if not toc or poor_toc(toc, n):
        cleaned = {p: clean_page(raw[p], edges, img_map, fix=fixes.get(str(p))) for p in raw}
        found = synth_toc(cleaned)
        if found or not toc:
            toc, skip = found, skipped_pages(found, n, cleaned)
    bare = {p: drop_running(clean_mark(raw[p]), fixes.get(str(p)) or {}) for p in raw}
    more = printed_toc(bare, n) - skip
    if more:
        STATS["pages de sommaire"] += len(more)
        TOC_LOG.append("%s : %s" % (doc["path"], sorted(more)))
    skip = skip | more
    for p in range(1, min(n, 15) + 1):
        raw[p] = drop_toc_tables(raw[p])
    full, page_starts = "", {}
    for p in range(1, n + 1):
        page_starts[p] = len(full)
        body = "" if p in skip else clean_page(
            raw[p], edges, img_map, page_words(pdf, p), grids.get(str(p)), fixes.get(str(p)))
        full += PAGE_MARK % p + "\n\n" + body + "\n\n"
    page_starts[n + 1] = page_starts[n + 2] = len(full)

    root = build_tree(toc, full, page_starts)
    title = doc["name"]
    head = "# %s\n\n%s\n" % (title, meta_box(doc, info))
    if not root.children or n <= 6:
        # document court (fiche, brochure, liste) : une seule page
        body = fix_headings(full.strip(), title)
        body = re.sub(r"^# .*$", lambda m: "## " + m.group(0)[2:], body, count=1, flags=re.M)
        write(os.path.join(out_dir, "index.md"), render(head + "\n" + body), img_dir)
        prune_images(out_dir, img_dir)
        return 1
    front = full[:root.children[0].start].strip()
    names = [emit_node(c, full, out_dir, i + 1, doc["url"]) for i, c in enumerate(root.children)]
    front_txt = ""
    if PAGE_RE.sub("", front).strip():
        front_txt = "\n## Couverture et informations\n\n" + re.sub(
            r"^#{1,6} ", "### ", front, flags=re.M) + "\n"
    body = head + front_txt + "\n## Sommaire\n\n" + toctree(names, maxdepth=2)
    write(os.path.join(out_dir, "index.md"), render(body), img_dir)
    prune_images(out_dir, img_dir)
    return len(names)


# --------------------------------------------------------------------------- index

def rubric(doc):
    for slug, label, types, pattern in RUBRICS:
        if types and doc["type"] not in types:
            continue
        if pattern and not re.search(pattern, doc["name"], re.I):
            continue
        return slug, label
    raise AssertionError(doc["name"])


def size_key(doc):
    """Ordre dans une rubrique : guides generaux, puis variantes (ULH, ED...), et dans
    chaque serie par puissance ou courant croissant."""
    m = re.search(r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*(?:kW|A)\b", doc["name"])
    stem = doc["name"][:m.start()].strip() if m else doc["name"]
    return stem, float(m.group(1)) if m else 0, float(m.group(2)) if m else 0


def sorted_docs(docs):
    rank = {}
    for d in docs:  # les series restent dans l'ordre du catalogue
        rank.setdefault(size_key(d)[0], len(rank))

    def key(d):
        stem, low, high = size_key(d)
        variant = any(stem != s and stem.startswith(s) for s in rank)
        return variant, rank[stem], low, high
    return sorted(docs, key=key)


HOME = """# Documentation Danfoss

Toutes les documentations techniques Danfoss du **Centre de Ressources MEDIA MESURES**,
consultables et interrogeables en ligne, sans téléchargement : brochures, manuels de
configuration, guides de programmation et d'application, fiches techniques, guides
d'options et de bus de terrain.

- **Parcourir** : choisir une famille puis une gamme dans le menu de gauche ; chaque
  documentation reprend le PDF officiel chapitre par chapitre, avec ses schémas, tableaux,
  illustrations et légendes.
- **Rechercher** : la barre de recherche interroge en une fois *toutes* les
  documentations de toutes les gammes (paramètre, alarme, borne, référence...).
- **Hors ligne** : la page [Consultation hors ligne](hors-ligne.md) enregistre les gammes
  choisies sur l'appareil, pour les lire et y faire des recherches sans réseau.
- **Revenir au PDF** : chaque document indique le lien du PDF officiel Danfoss, qui reste
  la référence.

```{note}
Contenu converti automatiquement depuis les PDF officiels Danfoss (version {langs}).
En cas de doute sur une valeur, un schéma ou une procédure, se reporter au PDF d'origine.
```

{toc}
"""


def build_one(doc):
    """Un document (dans son propre processus) : nombre de chapitres, tableaux traites."""
    STATS.clear()
    TOC_LOG.clear()
    return build_document(doc), dict(STATS), list(TOC_LOG)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all-langs", action="store_true")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 4))
    args = ap.parse_args()
    docs = catalog.load(all_langs=args.all_langs)

    # nettoyage des parties generees
    fam_ids = sorted({d["family"] for d in docs})
    for fam in fam_ids:
        shutil.rmtree(os.path.join(DOCS, fam), ignore_errors=True)

    canonical, todo = {}, []
    for d in docs:
        if d["key"] in canonical:
            continue
        if not os.path.exists(os.path.join(CONV_DIR, d["key"], "done.json")):
            print("non converti, ignore :", d["path"])
            continue
        canonical[d["key"]] = d["path"]
        todo.append(d)
    with ProcessPoolExecutor(args.jobs) as ex:
        for d, (count, stats, log) in zip(todo, ex.map(build_one, todo)):
            STATS.update(stats)
            print("%4d chapitres  %s" % (count, d["path"]), flush=True)
            for line in log:
                print("       sommaire imprime ecarte :", line)

    # index par famille et par gamme (un meme PDF peut figurer dans plusieurs gammes)
    families = collections.OrderedDict()
    for d in sorted(docs, key=lambda d: d["family_rank"]):
        if d["key"] not in canonical:
            continue
        families.setdefault(d["family"], {"label": d["family_label"], "cats": collections.OrderedDict()})
        families[d["family"]]["cats"].setdefault(d["category"], []).append(d)

    fam_entries, titles = [], {}
    for fam, f in families.items():
        cat_entries = []
        for cname, cdocs in f["cats"].items():
            cslug = catalog.slugify(cname)
            cat_dir = os.path.join(DOCS, fam, cslug)
            head = "# %s\n\nDocumentations de la gamme **%s** (%s).\n\n" % (cname, cname, f["label"])

            def links(items):
                return toctree(["%s <%s>" % (d["name"].replace("<", "").replace(">", ""),
                                             "/" + canonical[d["key"]] + "/index") for d in items])

            # sous-categories : groupes du catalogue (options) ou rubriques (gammes)
            groups = collections.OrderedDict()
            if any(d["group"] for d in cdocs):
                for d in cdocs:
                    label = d["group"] or "Autres documents"
                    groups.setdefault(("rubrique-" + catalog.slugify(label), label), []).append(d)
            elif len(cdocs) >= MIN_RUBRICS:
                for d in cdocs:
                    groups.setdefault(rubric(d), []).append(d)
                groups = collections.OrderedDict(
                    sorted(groups.items(), key=lambda g: RUBRIC_ORDER.index(g[0][0])))
                groups = {g: sorted_docs(v) for g, v in groups.items()}
            if groups:
                for (slug, label), gdocs in groups.items():
                    titles["/".join([fam, cslug, slug])] = label
                    write(os.path.join(cat_dir, slug, "index.md"),
                          "# %s\n\n%s : %s.\n\n%s" % (label, cname, label.lower(), links(gdocs)))
                body = head + toctree([slug + "/index" for slug, _ in groups], maxdepth=2)
            else:
                body = head + links(cdocs)
            write(os.path.join(cat_dir, "index.md"), body)
            cat_entries.append("%s/index" % cslug)
        write(os.path.join(DOCS, fam, "index.md"),
              "# %s\n\n%s" % (f["label"], toctree(cat_entries, maxdepth=2)))
        fam_entries.append("%s/index" % fam)

    # titres lisibles des dossiers, pour le contexte des resultats de recherche
    for d in docs:
        if canonical.get(d["key"]) == d["path"]:
            parts = canonical[d["key"]].split("/")
            titles[parts[0]] = d["family_label"]
            titles["/".join(parts[:2])] = d["category"]
            titles[canonical[d["key"]]] = d["name"]
    write(os.path.join(DOCS, "_static", "doc-titles.js"),
          "window.__docTitles = %s;\n" % json.dumps(titles, ensure_ascii=False, indent=0))

    langs = "française si disponible, sinon anglaise" if not args.all_langs else "française et anglaise"
    write(os.path.join(DOCS, "index.md"),
          HOME.replace("{langs}", langs).replace("{toc}", toctree(fam_entries, maxdepth=2, caption="Gammes") +
                       "\n" + toctree(["hors-ligne"], caption="Consulter sans réseau")))
    print("Termine : %d documents ; tableaux : %d avec cellules d'origine, %d en Markdown" % (
        len(canonical), STATS["grille"], STATS["markdown"]))
    print("Nettoyage :", ", ".join("%d %s" % (STATS[k], k) for k in (
        "entetes", "images retirees", "figures recomposees", "pages de sommaire", "sommaires de page")))


if __name__ == "__main__":
    main()
