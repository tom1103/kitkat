# -*- coding: utf-8 -*-
"""Etape 2 ter : nettoyage des pages d'apres la geometrie du PDF.

    python tools/pdf2docs/pagefix.py [--jobs N] [--only MOT]

L'extraction Markdown perd la position des elements. Cette etape relit les PDF pour :

- reperer les en-tetes et pieds de page (textes et logos repetes dans les marges) ;
- reperer les logos Danfoss isoles (couverture, dos) ;
- retrouver la zone exacte de chaque image extraite, l'elargir tant qu'elle coupe un trace,
  une photo ou une legende, reunir les morceaux d'une meme figure et refaire le rendu.

Resultat en cache : .pdfcache/pages/<cle>.json et .pdfcache/fig/<cle>/*.png, utilises par
build_docs.py. Le cache de conversion (.pdfcache/conv) n'est pas modifie.
"""
import argparse
import collections
import functools
import json
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog  # noqa: E402

CACHE = os.path.join(catalog.ROOT, ".pdfcache")
OUT_DIR = os.path.join(CACHE, "pages")
FIG_DIR = os.path.join(CACHE, "fig")
VERSION = 5
SLICE = 20
DPI = 150
TOP, BOTTOM = 0.12, 0.90      # marges haute et basse, en fraction de la hauteur
MAX_TEXT = 160                # caracteres de texte courant qu'un elargissement peut absorber


def norm(s):
    return re.sub(r"[\W\d_]+", "", s.lower())


# ------------------------------------------------------------------ zone des images

def locate(gray, tpl, tolerance=14):
    """Position (pixels) d'une image dans le rendu de sa page, ou None."""
    import cv2
    h, w = tpl.shape
    if h > gray.shape[0] + 2 or w > gray.shape[1] + 2:
        return None
    tpl = tpl[:gray.shape[0], :gray.shape[1]]
    h, w = tpl.shape
    x0 = y0 = 0
    zone = gray
    if min(h, w) > 60:   # recherche grossiere au quart, puis fine
        s = 4
        small = [cv2.resize(a, None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA) for a in (gray, tpl)]
        if small[0].shape[0] >= small[1].shape[0] and small[0].shape[1] >= small[1].shape[1]:
            _, _, (x, y), _ = cv2.minMaxLoc(cv2.matchTemplate(small[0], small[1], cv2.TM_SQDIFF))
            x0, y0 = max(0, min(x * s - 8, gray.shape[1] - w)), max(0, min(y * s - 8, gray.shape[0] - h))
            zone = gray[y0:y0 + h + 16, x0:x0 + w + 16]
    err, _, (x, y), _ = cv2.minMaxLoc(cv2.matchTemplate(zone, tpl, cv2.TM_SQDIFF))
    if (max(err, 0) / tpl.size) ** 0.5 > tolerance:
        return None
    return x + x0, y + y0, x + x0 + w, y + y0 + h


# ------------------------------------------------------------------------- figures

def _drawings(page):
    """Rectangles des traces de la page : (x0, y0, x1, y1, fond uni), lus une seule fois."""
    if getattr(page, "_kk", None) is None:
        page._kk = []
        for d in page.get_cdrawings():
            x0, y0, x1, y1 = d["rect"]
            plain = d.get("color") is None and all(i[0] == "re" for i in d["items"])
            page._kk.append((x0, y0, x1, y1, plain))
    return page._kk


def _objects(page):
    """Traces et photos de la page (rectangles), sans les fonds ni les filets."""
    import numpy as np
    W, H = page.rect.width, page.rect.height
    out = []
    for x0, y0, x1, y1, plain in _drawings(page):
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
        w, h = x1 - x0, y1 - y0
        if w < 0 or h < 0 or w * h > 0.35 * W * H or (min(w, h) < 2 and max(w, h) > 0.4 * W):
            continue
        # fond uni sans contour (encadre, bande de couleur) : ce n'est pas un trace
        if plain and w > 0.5 * W:
            continue
        out.append((x0, y0, x1, y1))
    for i in page.get_image_info():
        x0, y0, x1, y1 = i["bbox"]
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
        if x1 > x0 and y1 > y0 and (x1 - x0) * (y1 - y0) < 0.6 * W * H:
            out.append((x0, y0, x1, y1))
    return np.array(sorted(set(out)), dtype=float).reshape(-1, 4)


def _blocks(page):
    """Blocs de texte, sans charger les images (dix fois plus rapide)."""
    import pymupdf
    return page.get_text("dict", flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES)["blocks"]


def _text_lines(page):
    out = []
    for b in _blocks(page):
        for line in b.get("lines", []):
            t = "".join(s["text"] for s in line["spans"]).strip()
            if t:
                out.append((*line["bbox"], t))
    return out


def _area(b):
    return max(0, b[2] - b[0]) * max(0, b[3] - b[1])


def _inter(a, b):
    return _area((max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])))


def _touch(a, b, pad=0.0):
    return a[0] - pad < b[2] and b[0] < a[2] + pad and a[1] - pad < b[3] and b[1] < a[3] + pad


def _inside(a, b, pad=1.5):
    return a[0] >= b[0] - pad and a[1] >= b[1] - pad and a[2] <= b[2] + pad and a[3] <= b[3] + pad


def _union(a, b):
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))


def _grow(box, objects, lines, get_tables, page_area):
    """Zone elargie jusqu'a ne plus couper aucun objet ; la zone d'origine si l'elargissement
    deborde sur le texte courant ou sur un tableau."""
    cur = box
    for _ in range(40):
        new = cur
        o = objects[(objects[:, 0] < cur[2]) & (objects[:, 2] > cur[0]) &
                    (objects[:, 1] < cur[3]) & (objects[:, 3] > cur[1])]
        o = o[(o[:, 0] < cur[0] - 1.5) | (o[:, 1] < cur[1] - 1.5) |
              (o[:, 2] > cur[2] + 1.5) | (o[:, 3] > cur[3] + 1.5)]
        if len(o):
            new = _union(new, (*o[:, :2].min(axis=0).tolist(), *o[:, 2:].max(axis=0).tolist()))
        for x0, y0, x1, y1, t in lines:
            o = (x0, y0, x1, y1)
            if len(t) <= 60 and _touch(cur, o) and not _inside(o, cur, 0.5) and \
                    _inter(cur, o) > 0.1 * max(_area(o), 0.1):
                new = _union(new, o)
        if new == cur:
            break
        cur = new
    # depassement minime (contour, ombre) : l'image d'origine est deja complete
    if max(abs(a - b) for a, b in zip(cur, box)) < 6:
        return box
    added = [ln for ln in lines if _inter(cur, ln) > 0.5 * _area(ln) and _inter(box, ln) <= 0.5 * _area(ln)]
    prose = sum(len(ln[4]) for ln in added if len(ln[4]) > 27)
    if prose > MAX_TEXT or _area(cur) > 0.7 * page_area:
        return box
    if any(_inter(cur, t) > 0.15 * _area(t) > _inter(box, t) for t in get_tables()):
        return box
    return cur


def figures(page, boxes, get_tables):
    """boxes = {fichier: zone}. Renvoie [(zone, [fichiers reunis])] pour les zones modifiees."""
    objects, lines = _objects(page), _text_lines(page)
    page_area = page.rect.width * page.rect.height
    groups = [[_grow(b, objects, lines, get_tables, page_area), [f]] for f, b in boxes.items()]
    changed = {f for (g, (f,)) in groups if g != boxes[f]}
    again = True
    while again:
        again = False
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                a, b = groups[i], groups[j]
                if not (set(a[1]) | set(b[1])) & changed:
                    continue  # images voisines et completes : rien a reunir
                if _inter(a[0], b[0]) > 0.08 * min(_area(a[0]), _area(b[0])):
                    a[0], a[1] = _union(a[0], b[0]), a[1] + b[1]
                    changed.update(a[1])
                    del groups[j]
                    again = True
                    break
            if again:
                break
    return [(b, fs) for b, fs in groups if set(fs) & changed]


# ------------------------------------------------------------------- logos et marges

def is_logo(gray):
    """Logo Danfoss : petite image dont l'encre ressemble au modele (sens clair ou inverse)."""
    import cv2
    import numpy as np
    h, w = gray.shape
    if not (18 <= h <= 200 and 1.2 <= w / h <= 4.2 and w <= 480):
        return False
    global _LOGO
    if _LOGO is None:
        _LOGO = [_ink(cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logos", f), 0))
                 for f in sorted(os.listdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logos")))]
    got = _ink(gray)
    if got is None:
        return False
    return max(float(np.corrcoef(got.ravel(), m.ravel())[0, 1]) for m in _LOGO) > 0.72


_LOGO = None


def _ink(gray):
    """Encre recadree et mise a une taille commune (l'encre est la teinte minoritaire)."""
    import cv2
    import numpy as np
    lo, hi = int(gray.min()), int(gray.max())
    if hi - lo < 60:
        return None
    mask = (gray < (lo + hi) / 2).astype(np.uint8)
    if mask.mean() > 0.5:
        mask = 1 - mask
    ys, xs = np.nonzero(mask)
    if len(xs) < 40:
        return None
    mask = mask[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return cv2.GaussianBlur(cv2.resize(mask.astype(np.float32), (96, 36), interpolation=cv2.INTER_AREA), (5, 5), 0)


def is_empty(gray):
    """Fausse image : une zone vide de la page, avec au plus un filet et un bout de ligne au bord."""
    import numpy as np
    h, w = gray.shape
    if h < 40 or w < 40:
        return False
    core = gray[14:-14, 4:-4]
    ink = np.abs(core.astype(np.int16) - int(np.bincount(core.ravel()).argmax())) > 24
    full = ink.mean(axis=1) >= 0.6
    if full.sum() > 12:  # plus que des filets : une photo pleine n'est pas vide
        return False
    ink = ink[~full]
    return ink.size == 0 or ink.mean() < 0.0004


def trim_margins(page, box):
    """Exclut d'une figure l'en-tete et le pied de page, delimites par un filet pleine largeur."""
    W, H = page.rect.width, page.rect.height
    x0, y0, x1, y1 = box
    for a0, b0, a1, b1, _ in _drawings(page):
        if a1 - a0 > 0.7 * W and b1 - b0 < 3 and y1 - y0 > 0.2 * H:
            if y0 < b1 < 0.1 * H:
                y0 = b1 + 3
            elif 0.93 * H < b0 < y1:
                y1 = b0 - 3
    return x0, y0, x1, y1


def margin_lines(page):
    """Lignes de texte des marges : (texte normalise, y, taille, en haut, occurrences dans le corps)."""
    H, out, body = page.rect.height, [], collections.Counter()
    for b in _blocks(page):
        for line in b.get("lines", []):
            t = "".join(s["text"] for s in line["spans"])
            y0, y1 = line["bbox"][1], line["bbox"][3]
            if y1 < TOP * H or y0 > BOTTOM * H:
                out.append([norm(t), round(y0), round(line["spans"][0]["size"], 1), y1 < TOP * H])
            else:
                body[norm(t)] += 1
    return [o + [body[o[0]]] for o in out if o[0]]


# ------------------------------------------------------------------------ commande

def table_zones(page, md):
    """Zones des tableaux quadrilles (calcul couteux : fait seulement si une image s'elargit)."""
    import tablegrid
    if not tablegrid.SEP.search(md):
        return []
    hs, vs, _ = tablegrid._segments(page)
    if not hs or not vs:
        return []
    return [(min(s[1] for s in h), min(s[0] for s in h), max(s[2] for s in h), max(s[0] for s in h))
            for h, v in tablegrid._components(tablegrid._merge(hs), tablegrid._merge(vs))
            if len(h) >= 3 and len(v) >= 2]


def slice_job(key, first, last, known=None):
    import cv2
    import numpy as np
    import pymupdf
    cv2.setNumThreads(1)
    doc = pymupdf.open(os.path.join(CACHE, "pdf", key + ".pdf"))
    conv = os.path.join(CACHE, "conv", key)
    out = {}
    for p in range(first, last):
        page = doc[p - 1]
        f = os.path.join(conv, "pages", "%d.md" % p)
        md = open(f, encoding="utf-8").read() if os.path.exists(f) else ""
        cited = [os.path.basename(x) for x in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md)]
        info = {"margin": margin_lines(page), "img": {}, "place": {}}
        out[str(p)] = info
        if not cited:
            continue
        zoom, gray = DPI / 72, None
        placed = (known or {}).get(str(p), {}).get("place", {})  # positions d'une version anterieure
        boxes, loose = {}, {}
        for name in dict.fromkeys(cited):
            src = os.path.join(conv, "img", name)
            tpl = cv2.imread(src, 0) if os.path.exists(src) else None
            if tpl is None:
                continue
            if is_logo(tpl) or is_empty(tpl):
                info["img"][name] = ""
                continue
            if name in placed:
                boxes[name] = tuple(placed[name])
                info["place"][name] = placed[name]
                continue
            if gray is None:
                px = page.get_pixmap(dpi=DPI, alpha=False)
                gray = cv2.cvtColor(np.frombuffer(px.samples, np.uint8).reshape(px.h, px.w, px.n),
                                    cv2.COLOR_RGB2GRAY)
            at = locate(gray, tpl)
            if at:
                boxes[name] = tuple(v / zoom for v in at)
                info["place"][name] = [round(v, 1) for v in boxes[name]]
            else:  # rendu un peu different : position seulement probable
                at = locate(gray, tpl, 40)
                if at:
                    loose[name] = tuple(v / zoom for v in at)
        if not boxes:
            continue
        found = figures(page, boxes, functools.cache(functools.partial(table_zones, page, md)))
        done = {f for _, fs in found for f in fs}
        found += [(b, [f]) for f, b in boxes.items() if f not in done]
        for box, names in found:
            cut = trim_margins(page, box)
            if cut == box and names[0] not in done:
                continue  # image d'origine complete : inchangee
            box = cut
            names.sort(key=cited.index)
            clip = pymupdf.Rect(box) + (-2, -2, 2, 2)
            pix = page.get_pixmap(dpi=DPI, clip=clip & page.rect, alpha=False)
            os.makedirs(os.path.join(FIG_DIR, key), exist_ok=True)
            new = names[0]
            pix.save(os.path.join(FIG_DIR, key, new))
            info["img"][new] = new
            info.setdefault("new", []).append([round(v) for v in box])
            info["img"].update({n: "" for n in names[1:]})
            # morceau deja visible dans la figure refaite
            info["img"].update({n: "" for n, b in loose.items() if _inside(b, box, 3)})
    return out


def running(pages):
    """En-tetes et pieds de page : {page: {texte: vrai si en haut de page}}, et occurrences a
    garder : {page: {texte: n}} (corps de page, et titre de chapitre identique a l'en-tete mais
    place ailleurs). Une phrase plus frequente dans le corps que dans les marges est gardee."""
    n = len(pages)
    seen, bands = collections.defaultdict(set), collections.defaultdict(list)
    body, margin = collections.Counter(), collections.Counter()
    for p, info in pages.items():
        for t, b in {(m[0], m[4]) for m in info["margin"]}:
            margin[t] += 1
            body[t] += b
        for t, y, size, _, _ in info["margin"]:
            for d in (-1, 0, 1):
                seen[t, y + d].add(p)
            bands[y, size].append(t)
    band = {k for k, v in bands.items() if n >= 10 and len(v) >= 0.3 * n and len(set(v)) <= 0.4 * len(v)}
    drop, keep = {}, {}
    for p, info in pages.items():
        drop[p], keep[p] = {}, collections.Counter({m[0]: m[4] for m in info["margin"]})
        for t, y, size, top, _ in info["margin"]:
            if len(t) >= 3 and body[t] <= margin[t] and (len(seen[t, y]) >= max(3, 0.05 * n) or (y, size) in band):
                drop[p][t] = top
            else:
                keep[p][t] += 1
    return drop, keep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 4))
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    os.makedirs(OUT_DIR, exist_ok=True)
    todo = {}
    for key in {d["key"] for d in catalog.load() if args.only in d["path"]}:
        done = os.path.join(CACHE, "conv", key, "done.json")
        if not os.path.exists(done):
            continue
        info = json.load(open(done, encoding="utf-8"))
        stamp = "%s-p%d" % (info["fingerprint"], VERSION)
        f = os.path.join(OUT_DIR, key + ".json")
        if not os.path.exists(f) or json.load(open(f, encoding="utf-8"))["stamp"] != stamp:
            todo[key] = (stamp, info["pages"])
            old = os.path.join(FIG_DIR, key)
            for x in (os.listdir(old) if os.path.isdir(old) else []):
                os.remove(os.path.join(old, x))
    t0, acc = time.time(), {k: {} for k in todo}
    known = {k: load(k) for k in todo}
    with ProcessPoolExecutor(args.jobs) as ex:
        futs = {ex.submit(slice_job, k, a, min(n + 1, a + SLICE),
                          {str(p): known[k].get(str(p), {}) for p in range(a, a + SLICE)}): k
                for k, (_, n) in todo.items() for a in range(1, n + 1, SLICE)}
        left = collections.Counter(futs.values())
        for i, fut in enumerate(as_completed(futs)):
            k = futs[fut]
            acc[k].update(fut.result())
            left[k] -= 1
            if not left[k]:
                pages = acc.pop(k)
                drop, keep = running(pages)
                res = {p: {"drop": drop[p], "body": {t: b for t, b in keep[p].items() if b}, "img": v["img"], "place": v["place"],
                           "new": v.get("new", [])}
                       for p, v in pages.items()}
                with open(os.path.join(OUT_DIR, k + ".json"), "w", encoding="utf-8") as f:
                    json.dump({"stamp": todo[k][0], "pages": res}, f, ensure_ascii=False)
            if i % 25 == 0:
                print("%d/%d tranches  %.0f s" % (i + 1, len(futs), time.time() - t0), flush=True)
    print("Pages : %d documents en %.0f s" % (len(todo), time.time() - t0))


def load(key):
    f = os.path.join(OUT_DIR, key + ".json")
    return json.load(open(f, encoding="utf-8"))["pages"] if os.path.exists(f) else {}


if __name__ == "__main__":
    main()
