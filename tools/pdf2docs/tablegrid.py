# -*- coding: utf-8 -*-
"""Etape 2 bis : reconstruction fidele des tableaux quadrilles, avec cellules fusionnees.

    python tools/pdf2docs/tablegrid.py [--jobs N] [--only MOT]

L'extraction Markdown ne connait pas les cellules fusionnees : un en-tete « N90K » pose
au-dessus de deux colonnes y devient « N9 | 0K ». Ici la grille est relue dans les traits
du PDF, puis chaque caractere est range dans sa cellule d'apres sa position. Le tableau est
rendu en HTML (colspan / rowspan).

Resultat en cache : .pdfcache/grid/<cle>.json = {page: [[texte brut, html], ...]}.
build_docs.py ne remplace un tableau Markdown que si la grille contient le meme texte
(voir `replace_tables`) ; sinon le tableau Markdown est conserve : aucun contenu perdu.
"""
import argparse
import collections
import html
import json
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog  # noqa: E402

CACHE = os.path.join(catalog.ROOT, ".pdfcache")
GRID_DIR = os.path.join(CACHE, "grid")
VERSION = 3
SLICE = 40
TOL = 2.0            # pt : tolerance d'alignement des traits
MAX_SEGMENTS = 6000  # au-dela : page de schemas, pas un tableau
SEP = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+\s*$", re.M)
BLOCK = re.compile(r"(?:^\|.*(?:\n|\Z))+", re.M)


# ------------------------------------------------------------------------- traits

def _segments(page):
    hs, vs, fills = [], [], []  # (y, x0, x1), (x, y0, y1) et bandes de couleur (idem hs)

    def add(x0, y0, x1, y1):
        w, h = abs(x1 - x0), abs(y1 - y0)
        if h <= TOL and w > 4:
            hs.append(((y0 + y1) / 2, min(x0, x1), max(x0, x1)))
        elif w <= TOL and h > 3:
            vs.append(((x0 + x1) / 2, min(y0, y1), max(y0, y1)))

    for d in page.get_drawings():
        for it in d["items"]:
            if it[0] == "l":
                add(it[1].x, it[1].y, it[2].x, it[2].y)
            elif it[0] == "re":
                r = it[1]
                if r.width <= TOL or r.height <= TOL:
                    add(r.x0, r.y0, r.x1, r.y1)
                elif d.get("color") is None:
                    if r.width > 60 and r.height > 6:
                        fills.append((r.y0, r.x0, r.x1))
                        fills.append((r.y1, r.x0, r.x1))
                else:
                    add(r.x0, r.y0, r.x1, r.y0)
                    add(r.x0, r.y1, r.x1, r.y1)
                    add(r.x0, r.y0, r.x0, r.y1)
                    add(r.x1, r.y0, r.x1, r.y1)
        if len(hs) + len(vs) > MAX_SEGMENTS:
            return [], [], []
    return hs, vs, fills


def _merge(segs):
    """Reunit les traits alignes qui se touchent."""
    out = []
    for pos, a, b in sorted(segs, key=lambda s: (round(s[0]), s[1])):
        for o in reversed(out[-40:]):
            if abs(o[0] - pos) <= 1.0 and a <= o[2] + TOL and b >= o[1] - TOL:
                o[1], o[2] = min(o[1], a), max(o[2], b)
                break
        else:
            out.append([pos, a, b])
    return out


def _components(hs, vs):
    """Groupes de traits relies entre eux : un groupe = un tableau possible."""
    parent = list(range(len(hs) + len(vs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    n = len(hs)
    for i, (y, x0, x1) in enumerate(hs):
        for j, (x, y0, y1) in enumerate(vs):
            if x0 - TOL <= x <= x1 + TOL and y0 - TOL <= y <= y1 + TOL:
                parent[find(i)] = find(n + j)
    comps = collections.defaultdict(lambda: ([], []))
    for i, h in enumerate(hs):
        comps[find(i)][0].append(h)
    for j, v in enumerate(vs):
        comps[find(n + j)][1].append(v)
    return [c for c in comps.values() if len(c[0]) >= 2 and c[1]]


def _cluster(values):
    out = []
    for v in sorted(values):
        if out and v - out[-1][-1] <= TOL + 0.5:
            out[-1].append(v)
        else:
            out.append([v])
    return [sum(c) / len(c) for c in out]


# -------------------------------------------------------------------------- texte

def _chars(page):
    """Caracteres de la page : (x0, y0, x1, y1, car., style, taille, n° de ligne,
    texte pivote)."""
    out, k = [], 0
    for b in page.get_text("rawdict")["blocks"]:
        for line in b.get("lines", []):
            k += 1
            turned = abs(line["dir"][0]) < 0.5
            for s in line["spans"]:
                f = s["flags"]
                style = ("b" if f & 16 else "") + ("s" if f & 1 else "")
                ding = "dings" in s["font"].lower()
                for c in s["chars"]:
                    t = c["c"]
                    if ding and t.strip() or 0xE000 <= ord(t[0]) <= 0xF8FF:
                        t = "•"
                    out.append((*c["bbox"], t, style, s["size"], k, turned))
    return out


def _markup(run):
    """Texte d'une ligne (caracteres tries) -> HTML avec gras et exposants."""
    parts, prev = [], None
    for c in run:
        gap = prev is not None and c[0] - prev[2] > 0.18 * c[6]
        t = " " if not c[4].strip() else c[4]
        if gap and t != " " and parts and not parts[-1][1].endswith(" "):
            t = " " + t
        if parts and (parts[-1][0] == c[5] or t == " "):
            parts[-1][1] += t
        else:
            parts.append([c[5], t])
        prev = c
    out = ""
    for style, t in parts:
        lead, tail = t[:len(t) - len(t.lstrip())], t[len(t.rstrip()):]
        core = html.escape(re.sub(r"\s+", " ", t.strip()), quote=False)
        if not core:
            out += " "
            continue
        if "s" in style:
            core = "<sup>%s</sup>" % core
        if "b" in style:
            core = "<strong>%s</strong>" % core
        out += (" " if lead else "") + core + (" " if tail else "")
    return re.sub(r"\s+", " ", out).replace("</strong> <strong>", " ").replace(
        "</strong><strong>", "").strip()


def _lines(chars):
    """Lignes visuelles d'une cellule, de haut en bas."""
    by = collections.OrderedDict()
    for c in chars:
        by.setdefault(c[7], []).append(c)
    rows = []
    for run in by.values():
        if not any(c[4].strip() for c in run):
            continue
        big = max(c[6] for c in run)
        body = [c for c in run if c[6] >= 0.8 * big and c[4].strip()] or run
        y0, y1 = min(c[1] for c in body), max(c[3] for c in body)
        for r in rows:
            if min(r[1], y1) - max(r[0], y0) > 0.6 * min(r[1] - r[0], y1 - y0):
                r[2].extend(run)
                r[0], r[1] = min(r[0], y0), max(r[1], y1)
                break
        else:
            rows.append([y0, y1, list(run)])
    rows.sort(key=lambda r: r[0])
    return [r[2] for r in rows]


def _cell_html(chars, x1):
    vertical = sum(1 for c in chars if c[8]) > len(chars) / 2
    if vertical:  # texte pivote : ordre du PDF
        return html.escape(re.sub(r"\s+", " ", "".join(c[4] for c in chars)).strip(), quote=False)
    out, prev = "", None
    for run in _lines(chars):
        if not any("\u0590" <= c[4] <= "\u08ff" for c in run):  # sauf arabe / hebreu
            run = sorted(run, key=lambda c: c[0])
        txt = _markup(run)
        if not txt:
            continue
        ink = [c for c in run if c[4].strip()]
        if out:
            word = 0.0  # largeur du premier mot : tenait-il sur la ligne precedente ?
            for c in run:
                if not c[4].strip() and word:
                    break
                word += c[2] - c[0]
            first = ink[0][4]
            wrapped = prev + word + 8 > x1 and first not in "•–■●"
            plain = re.sub(r"<[^>]+>", "", out)
            out += ("" if plain.endswith(("-", "/")) else " ") if wrapped else "<br>"
        out += txt
        prev = max(c[2] for c in ink)
    return out.replace("</strong> <strong>", " ").replace("</strong><strong>", "")


# --------------------------------------------------------------------------- grille

def _cover(segs, pos, a, b):
    return sum(max(0.0, min(e, b) - max(s, a)) for p, s, e in segs
               if abs(p - pos) <= TOL + 0.5) >= 0.6 * (b - a)


def _label_border(vs, left, right, top, bottom, chars):
    """Bord entre les libelles et la 1re colonne de valeurs, quand aucun trait ne les separe :
    bande vide sur toute la hauteur, avec surtout des valeurs courtes a sa droite."""
    full = [v[0] for v in vs if v[2] - v[1] > 0.6 * (bottom - top) and left + 10 < v[0] < right - 3]
    if len(full) < 2:
        return None
    zone = [c for c in chars if left - 1 <= (c[0] + c[2]) / 2 < min(full)
            and top <= (c[1] + c[3]) / 2 <= bottom and c[4].strip() and not c[8]]
    spans = []
    for c in sorted(zone, key=lambda c: c[0]):
        if spans and c[0] - spans[-1][1] <= 4:
            spans[-1][1] = max(spans[-1][1], c[2])
        else:
            spans.append([c[0], c[2]])
    if len(spans) < 2:
        return None
    x = (spans[-2][1] + spans[-1][0]) / 2
    side = ["".join(c[4] for c in q if c[4].strip()) for q in _lines([c for c in zone if c[0] > x])]
    if len(side) < 4 or sum(1 for t in side if len(t) <= 14 and re.search(r"[\d–—*-]", t)) < 0.7 * len(side):
        return None
    return x


def _spread(fills, y, x0, x1):
    """Vrai si des bords de bandes de couleur, a la hauteur y, couvrent toute la largeur."""
    at = x0
    for _, a, b in sorted((f for f in fills if abs(f[0] - y) <= TOL), key=lambda f: f[1]):
        if a > at + 5:
            return False
        at = max(at, b)
    return at >= x1 - 5


def _broken_rows(raw, hs, vs, xs, ys, fills):
    """Rangees reperees par les coupures des traits verticaux, dessines cellule par cellule,
    la ou aucun filet horizontal n'est trace. Meme resultat que `_unruled_rows`."""
    ends = {}
    for k in range(1, len(xs) - 1):
        mine = [v for v in raw if abs(v[0] - xs[k]) <= TOL + 0.5]
        ends[k] = [y1 for _, _, y1 in mine
                   if ys[0] + 3 < y1 < ys[-1] - 3 and any(abs(o[1] - y1) <= 1 for o in mine)]
    out = {}
    for y in _cluster([y for e in ends.values() for y in e]):
        if any(abs(h[0] - y) <= TOL + 0.5 for h in hs) or any(abs(y - z) < 4 for z in ys):
            continue
        through = [k for k in ends if any(abs(v[0] - xs[k]) <= TOL + 0.5 and v[1] < y - 2 and v[2] > y + 2
                                          for v in vs)]
        cut = {k for k in through if any(abs(e - y) <= TOL + 0.5 for e in ends[k])}
        if len(cut) >= 2 and len(cut) >= 0.6 * len(through):
            whole = set(through) - cut
            out[y] = {c for c in range(len(xs) - 1) if not {c, c + 1} & whole}
    # bandeau de titre : la plupart des traits verticaux commencent sous lui
    tops = sorted(min(v[1] for v in raw if abs(v[0] - xs[k]) <= TOL + 0.5 and ys[0] - 2 <= v[1] <= ys[-1])
                  for k in range(1, len(xs) - 1)
                  if any(abs(v[0] - xs[k]) <= TOL + 0.5 and ys[0] - 2 <= v[1] <= ys[-1] for v in raw))
    if len(tops) >= 3:
        y = tops[len(tops) // 2]
        if y > ys[0] + 6 and y < ys[0] + 40 and sum(1 for t in tops if abs(t - y) <= 1) >= 0.5 * len(tops) \
                and not any(abs(y - z) < 4 for z in list(out) + ys) \
                and not any(abs(h[0] - y) <= TOL + 0.5 for h in hs):
            out[y] = set(range(len(xs) - 1))
    # bandes de couleur sur toute la largeur du tableau
    for y in _cluster([f[0] for f in fills]):
        if ys[0] + 4 < y < ys[-1] - 4 and _spread(fills, y, xs[0], xs[-1]) \
                and not any(abs(y - z) < 4 for z in list(out) + ys) \
                and not any(abs(h[0] - y) <= TOL + 0.5 for h in hs):
            out[y] = set(range(len(xs) - 1))
    return out


def _unruled_rows(hs, vs, xs, ys, chars):
    """Rangees separees par un simple fond colore (tableaux de valeurs des brochures).

    Entre deux filets, si les cellules sont des colonnes de valeurs courtes alignees sur les
    memes lignes que la premiere colonne, chaque ligne est une rangee. Renvoie
    {hauteur: colonnes ou la separation s'applique}."""
    out, nc = {}, len(xs) - 1
    for top, bottom in zip(ys, ys[1:]):
        band = [c for c in chars if top <= (c[1] + c[3]) / 2 < bottom and c[4].strip()]
        if not band or any(c[8] for c in band):
            continue
        cuts = [0] + [c for c in range(1, nc) if _cover(vs, xs[c], top, bottom)] + [nc]
        cells = []
        for a, b in zip(cuts, cuts[1:]):
            closed = all((y in (ys[0], ys[-1])) or _cover(hs, y, xs[a], xs[b]) for y in (top, bottom))
            text = [c for c in band if xs[a] <= (c[0] + c[2]) / 2 < xs[b]]
            if closed and text:
                rows = [((min(c[1] for c in q) + max(c[3] for c in q)) / 2,
                         "".join(c[4] for c in q if c[4].strip())) for q in _lines(text)]
                cells.append((a, b, rows))
        if len(cells) < 3 or cells[0][0] != 0:
            continue
        label, values = cells[0], cells[1:]
        short = [t for v in values for _, t in v[2]]
        if sum(1 for t in short if len(t) <= 14 and re.search(r"[\d–—*-]", t)) < 0.8 * len(short):
            continue
        # lignes de valeurs communes a la plupart des colonnes ; le libelle peut etre replie
        starts = [y for y in _cluster([z for v in values for z, _ in v[2]])
                  if sum(1 for v in values if any(abs(y - z) <= 3 for z, _ in v[2])) >= 0.6 * len(values)]
        aligned = sum(1 for v in values for z, _ in v[2] if any(abs(z - y) <= 3 for y in starts))
        if len(starts) < 2 or aligned < 0.9 * len(short):
            continue
        # « 9,0 » puis « (19,8) » : une seule valeur en deux unites, pas deux rangees
        second = [t for v in values for z, t in v[2] if abs(z - starts[1]) <= 3]
        if sum(1 for t in second if t.startswith("(")) > 0.5 * len(second):
            continue
        cols = {c for a, b, _ in cells for c in range(a, b)}
        ends = [y for y, _ in label[2]] + [z for v in values for z, _ in v[2]]
        owner = lambda z: min(range(len(starts)), key=lambda i: abs(starts[i] - z))  # noqa: E731
        if {owner(y) for y, _ in label[2]} != set(range(len(starts))):
            continue
        for i in range(1, len(starts)):
            out[(max(z for z in ends if owner(z) < i) + min(z for z in ends if owner(z) >= i)) / 2] = cols
    return out


def _grid(hs, vs, chars, raw, fills):
    """Tableau HTML d'un groupe de traits, ou None si la grille n'est pas exploitable."""
    left, right = min(h[1] for h in hs), max(h[2] for h in hs)
    top = min([h[0] for h in hs] + [v[1] for v in vs])
    bottom = max([h[0] for h in hs] + [v[2] for v in vs])
    x = _label_border(vs, left, right, top, bottom, chars)
    drawn = vs
    if x:
        vs = [v for v in vs if abs(v[0] - x) > 6] + [(x, top, bottom)]
    xs = _cluster([v[0] for v in vs] + [left, right])
    ys = _cluster([h[0] for h in hs] + [top, bottom])
    nr, nc = len(ys) - 1, len(xs) - 1
    if nr < 1 or nc < 2 or nr * nc > 6000:
        return None
    inside = [c for c in chars if xs[0] - 1 <= (c[0] + c[2]) / 2 <= xs[-1] + 1
              and ys[0] - 1 <= (c[1] + c[3]) / 2 <= ys[-1] + 1]
    if not any(c[4].strip() for c in inside):
        return None

    extra = _broken_rows(raw, hs, drawn, xs, ys, fills)
    more = _unruled_rows(hs + [(y, xs[0], xs[-1]) for y in extra], vs, xs, sorted(ys + list(extra)), inside)
    extra.update(more)
    ys = sorted(ys + list(extra))
    nr = len(ys) - 1

    def cover(segs, pos, a, b):
        need, got = b - a, 0.0
        for p, s, e in segs:
            if abs(p - pos) <= TOL + 0.5:
                got += max(0.0, min(e, b) - max(s, a))
        return got >= 0.6 * need

    vwall = [[cover(vs, xs[c], ys[r], ys[r + 1]) for c in range(1, nc)] for r in range(nr)]
    hwall = [[c in extra[ys[r]] if ys[r] in extra else cover(hs, ys[r], xs[c], xs[c + 1])
              for c in range(nc)] for r in range(1, nr)]

    def index(edges, v):
        for i in range(len(edges) - 1):
            if v < edges[i + 1]:
                return i
        return len(edges) - 2

    rowchars = collections.defaultdict(list)
    where = []
    for c in inside:
        r, k = index(ys, (c[1] + c[3]) / 2), index(xs, (c[0] + c[2]) / 2)
        where.append((r, k))
        if c[4].strip():
            rowchars[r].append(c)
    # un trait qui coupe un mot n'est pas une bordure (fond colore, cadre voisin)
    lines, cut_words = collections.defaultdict(list), set()
    for ch, (r, _) in zip(inside, where):
        if ch[4].strip():
            lines[r, ch[7]].append(ch)
    for (r, _), run in lines.items():
        for a, b in zip(run, run[1:]):
            if 0 <= b[0] - a[0] and b[0] - a[2] < 1.2:
                for c in range(1, nc):
                    if (a[0] + a[2]) / 2 < xs[c] < (b[0] + b[2]) / 2:
                        vwall[r][c - 1] = False
                        cut_words.add((r, c))
    # rangee sans traits verticaux mais dont les textes sont espaces comme les colonnes
    for r in range(nr):
        walls = [xs[0]] + [xs[c] for c in range(1, nc) if vwall[r][c - 1]] + [xs[-1]]
        for c in range(1, nc):
            if vwall[r][c - 1] or (r, c) in cut_words:
                continue
            x = xs[c]
            # seuls comptent les textes de la meme cellule, entre deux vrais traits
            lo, hi = max(w for w in walls if w < x), min(w for w in walls if w > x)
            zone = [ch for ch in rowchars[r] if lo <= (ch[0] + ch[2]) / 2 <= hi]
            if any(ch[0] < x - 0.7 and ch[2] > x + 0.7 for ch in zone):
                continue
            by = collections.defaultdict(list)
            for ch in zone:
                by[round((ch[1] + ch[3]) / 6)].append(ch)
            for run in by.values():
                a = [ch[2] for ch in run if ch[2] <= x + 0.7]
                b = [ch[0] for ch in run if ch[0] >= x - 0.7]
                if a and b and min(b) - max(a) > 10:
                    vwall[r][c - 1] = True
                    break

    parent = {(r, c): (r, c) for r in range(nr) for c in range(nc)}

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for r in range(nr):
        for c in range(nc):
            if c + 1 < nc and not vwall[r][c]:
                parent[find((r, c + 1))] = find((r, c))
            if r + 1 < nr and not hwall[r][c]:
                parent[find((r + 1, c))] = find((r, c))
    zones = collections.defaultdict(list)
    for i in parent:
        zones[find(i)].append(i)
    cells = {}
    for members in zones.values():
        r0, r1 = min(m[0] for m in members), max(m[0] for m in members)
        c0, c1 = min(m[1] for m in members), max(m[1] for m in members)
        if (r1 - r0 + 1) * (c1 - c0 + 1) != len(members):
            return None
        for m in members:
            cells[m] = (r0, r1, c0, c1)
    if len(set(z[2:] for z in cells.values())) < 2:
        return None
    text = collections.defaultdict(list)
    for ch, m in zip(inside, where):
        text[cells[m][0], cells[m][2]].append(ch)

    # rangees et colonnes utiles : les filets doubles laissent des bandes vides tres fines
    starts_r = sorted({z[0] for z in cells.values()})
    starts_c = sorted({z[2] for z in cells.values()})
    starts_r = [r for r in starts_r if any(z[0] <= r <= z[1] and text.get((z[0], z[2]))
                                           for z in cells.values()) or ys[r + 1] - ys[r] > 5]
    starts_c = [c for c in starts_c if any(z[2] <= c <= z[3] and text.get((z[0], z[2]))
                                           for z in cells.values()) or xs[c + 1] - xs[c] > 5]
    if len(starts_c) < 2 or not starts_r:
        return None
    body, done = [], set()
    for n, r in enumerate(starts_r):
        tds, bold = [], []
        for c in starts_c:
            z = cells[r, c]
            if z in done:
                continue
            done.add(z)
            rs = sum(1 for q in starts_r if z[0] <= q <= z[1])
            cs = sum(1 for q in starts_c if z[2] <= q <= z[3])
            t = _cell_html(text[z[0], z[2]], xs[z[3] + 1]) if text.get((z[0], z[2])) else ""
            if t:
                bold.append(t.startswith("<strong>"))
            tds.append((rs, cs, t))
        head = n == 0 and bold and all(bold)
        tag = "th" if head else "td"
        body.append("<tr>%s</tr>" % "".join("<%s%s%s>%s</%s>" % (
            tag, ' rowspan="%d"' % rs if rs > 1 else "", ' colspan="%d"' % cs if cs > 1 else "",
            t, tag) for rs, cs, t in tds))
    raw = "".join(ch[4] for ch in inside)
    return top, left, raw, "<table class=\"docutils pdf-grid\">\n%s\n</table>" % "\n".join(body)


def _ruled(rules, chars):
    """Un ou plusieurs tableaux entre des filets : deux filets sans texte entre eux
    separent deux tableaux, chacun avec ses propres colonnes."""
    x0, x1 = rules[0][1] - 2, rules[0][2] + 2
    mids = [(c[1] + c[3]) / 2 for c in chars if c[4].strip() and x0 <= (c[0] + c[2]) / 2 <= x1]
    parts, cur = [], [rules[0]]
    for a, b in zip(rules, rules[1:]):
        if any(a[0] < m < b[0] for m in mids):
            cur.append(b)
        else:
            parts.append(cur)
            cur = [b]
    parts = [p for p in parts + [cur] if len(p) > 1]
    done = [_ruled_one(p, chars) for p in parts]
    if not done or not all(done):
        return None
    return (done[0][0], done[0][1], "".join(d[2] for d in done),
            '\n</div>\n\n<div class="pdf-table">\n'.join(d[3] for d in done),
            max(d[4] for d in done))


def _ruled_one(rules, chars):
    """Tableau sans traits verticaux : filets horizontaux + colonnes d'apres le texte."""
    x0, x1 = rules[0][1] - 2, rules[0][2] + 2
    ys = [r[0] for r in rules]
    inside = [c for c in chars if x0 <= (c[0] + c[2]) / 2 <= x1
              and ys[0] < (c[1] + c[3]) / 2 < ys[-1]]
    ink = [c for c in inside if c[4].strip()]
    if len(ink) < 6:
        return None
    # colonnes : bandes verticales qu'aucun texte ne traverse
    size = sorted(c[6] for c in ink)[len(ink) // 2]
    spans = []
    for c in sorted(ink, key=lambda c: c[0]):
        if spans and c[0] - spans[-1][1] <= 0.75 * size:
            spans[-1][1] = max(spans[-1][1], c[2])
        else:
            spans.append([c[0], c[2]])
    if len(spans) < 2 or len(spans) > 14:
        return None
    limits = [(a[1] + b[0]) / 2 for a, b in zip(spans, spans[1:])]

    def col(c):
        x = (c[0] + c[2]) / 2
        return sum(1 for v in limits if x > v)

    rows, last = [], None
    for run in _lines(inside):
        body = [c for c in run if c[4].strip()]
        mid = sum((c[1] + c[3]) / 2 for c in body) / len(body)
        k = sum(1 for y in ys if y < mid)
        new = last is None or k != last[1] or (
            mid - last[0] > 1.65 * size and any(col(c) == 0 for c in body))
        if new:
            rows.append(collections.defaultdict(list))
        for c in run:
            rows[-1][col(c)].append(c)
        last = (mid, k)
    n, body = len(spans), []
    ends = [b[0] for b in spans[1:]] + [x1]
    for i, row in enumerate(rows):
        cells = [_cell_html(row[c], ends[c] - 4) if row.get(c) else "" for c in range(n)]
        full = [t for t in cells if t]
        tag = "th" if i == 0 and full and all(
            t.startswith("<strong>") and t.endswith("</strong>") for t in full) else "td"
        body.append("<tr>%s</tr>" % "".join("<%s>%s</%s>" % (tag, t, tag) for t in cells))
    return ys[0], x0, "".join(c[4] for c in inside), \
        "<table class=\"docutils pdf-grid\">\n%s\n</table>" % "\n".join(body), n


def _ruled_tables(hs, chars, wanted):
    groups = []
    for h in sorted(hs):
        for g in groups:
            if abs(g[0][1] - h[1]) <= 3 and abs(g[0][2] - h[2]) <= 3:
                if h[0] - g[-1][0] > TOL:
                    g.append(h)
                break
        else:
            groups.append([h])
    out = []
    for g in groups:
        if g[0][2] - g[0][1] < 100 or not 2 <= len(g) <= 60:
            continue
        # le bon intervalle de filets est choisi ensuite, par comparaison des textes
        for a in range(len(g) - 1):
            for b in range(a + 1, min(len(g), a + 26)):
                y0, y1, x0, x1 = g[a][0], g[b][0], g[a][1] - 2, g[a][2] + 2
                bag = _bag("".join(c[4] for c in chars if x0 <= (c[0] + c[2]) / 2 <= x1
                                   and y0 < (c[1] + c[3]) / 2 < y1))
                if not any(_close(bag, w) for w in wanted):
                    continue
                t = _ruled(g[a:b + 1], chars)
                if t:
                    out.append(t)
                if len(out) > 150:
                    return out
    return out


def _close(bag, want):
    size, total = sum(bag.values()), sum(want.values())
    return size <= 1.03 * total + 1 and total <= 1.02 * size + 1 and \
        sum((bag & want).values()) >= 0.98 * total


def page_tables(page, md):
    """Grilles de la page ; `md` est son texte Markdown (tableaux a retrouver)."""
    wanted = [_bag(_plain(m.group(0))) for m in BLOCK.finditer(md) if SEP.search(m.group(0))]
    hs, vs, fills = _segments(page)
    if not hs:
        return []
    raw = vs
    hs, vs = _merge(hs), _merge(vs)
    comps = _components(hs, vs)
    chars = _chars(page)
    out = [g for g in (_grid(h, v, chars, raw, fills) for h, v in comps[:80]) if g]
    out.sort(key=lambda g: (g[0], g[1]))
    seen, ruled = set(), []
    for g in _ruled_tables(hs, chars, wanted):
        if g[3] not in seen:
            seen.add(g[3])
            ruled.append(g)
    # 3e valeur : nombre de colonnes d'un tableau sans traits verticaux, 0 si quadrille
    return [[g[2], g[3], 0] for g in out] + [[g[2], g[3], g[4]] for g in ruled]


# ------------------------------------------------------------------- remplacement

def _bag(s):
    return collections.Counter(ch for ch in s.lower() if ch.isalnum())


def _plain(md):
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)|</?[a-zA-Z][^<>]*>", " ", SEP.sub("", md))
    return html.unescape(md)


def drop_empty_columns(block):
    """Colonnes entierement vides, artefacts de l'extraction Markdown."""
    lines = block.rstrip("\n").split("\n")
    rows = [re.split(r"(?<!\\)\|", l.strip()[1:-1]) for l in lines]
    if len(rows) < 2 or len({len(r) for r in rows}) != 1:
        return block
    keep = [i for i in range(len(rows[0]))
            if any(r[i].strip() for k, r in enumerate(rows) if k != 1)]
    if len(keep) < 2 or len(keep) == len(rows[0]):
        return block
    return "\n".join("|" + "|".join(r[i] for i in keep) + "|" for r in rows) + "\n"


def _filled_columns(block):
    rows = [re.split(r"(?<!\\)\|", l.strip()[1:-1]) for l in block.strip().split("\n")
            if not SEP.match(l)]
    return sum(1 for i in range(max(map(len, rows)))
               if any(i < len(r) and r[i].strip() for r in rows))


def _labelled_rows(block):
    return sum(1 for l in block.split("\n") if re.match(r"^\|\s*[^\s|]", l) and not SEP.match(l))


def _match(block, grids, bags, free):
    """Grille(s) contenant le texte du tableau Markdown (et guere plus), ou None."""
    want = _bag(_plain(block))
    total = sum(want.values())
    if not total or "![" in block:
        return None
    best = None
    # une grille qui a perdu ses rangees contient le bon texte mais reste illisible
    least = 0.5 * _labelled_rows(block) if _labelled_rows(block) >= 4 else 0

    def height(items):
        return sum(grids[i][1].count("<tr>") for i in items)
    ruled = [i for i, g in enumerate(grids) if g[2]]
    boxed = sorted(i for i in free if not grids[i][2])
    for a in boxed:
        acc = collections.Counter()
        for b in range(a, a + 6):   # un tableau Markdown peut couvrir plusieurs grilles
            if b not in free or b >= len(grids) or grids[b][2]:
                break
            acc = acc + bags[b]
            size, common = sum(acc.values()), sum((acc & want).values())
            if common >= 0.985 * total and size <= 1.12 * total + 2 and height(range(a, b + 1)) >= least:
                score = common - (size - common)
                if best is None or score > best[0]:
                    best = (score, range(a, b + 1))
            if size > 1.12 * total + 2:
                break
    if best:
        return best[1]
    need = _filled_columns(block)
    for i in ruled:
        size, common = sum(bags[i].values()), sum((bags[i] & want).values())
        # le Markdown coupe parfois une cellule en deux (« Range, 1 | - 9000 V ») : une
        # colonne de moins est admise si le texte est identique
        same = common == size == total and grids[i][2] >= 3
        if grids[i][2] < need - same:
            continue
        if common >= 0.985 * total and size <= 1.03 * total + 1 and height([i]) >= least:
            score = common - (size - common)
            if best is None or score > best[0]:
                best = (score, [i])
    return best and best[1]


def replace_tables(text, grids, stats=None):
    """Remplace les tableaux Markdown de la page par leur grille quand le texte concorde."""
    bags = [_bag(g[0]) for g in grids]
    free = set(range(len(grids)))

    def sub(m):
        block = m.group(0)
        if not SEP.search(block):
            return block
        found = _match(block, grids, bags, free)
        if stats is not None:
            stats["grille" if found else "markdown"] += 1
        if not found:
            return drop_empty_columns(block)
        free.difference_update(i for i in found if not grids[i][2])
        return "\n" + "\n\n".join(
            '<div class="pdf-table">\n%s\n</div>' % grids[i][1] for i in found) + "\n\n"
    return BLOCK.sub(sub, text)


# ----------------------------------------------------------------------- commande

def grid_slice(key, pages):
    import pymupdf
    doc = pymupdf.open(os.path.join(CACHE, "pdf", key + ".pdf"))
    out = {}
    for p in pages:
        f = os.path.join(CACHE, "conv", key, "pages", "%d.md" % p)
        md = open(f, encoding="utf-8").read() if os.path.exists(f) else ""
        if SEP.search(md):
            t = page_tables(doc[p - 1], md)
            if t:
                out[str(p)] = t
    return out


def load(key):
    f = os.path.join(GRID_DIR, key + ".json")
    return json.load(open(f, encoding="utf-8"))["pages"] if os.path.exists(f) else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 3))
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    os.makedirs(GRID_DIR, exist_ok=True)
    todo = {}
    for key in {d["key"] for d in catalog.load() if args.only in d["path"]}:
        done = os.path.join(CACHE, "conv", key, "done.json")
        if not os.path.exists(done):
            continue
        info = json.load(open(done, encoding="utf-8"))
        stamp = "%s-g%d" % (info["fingerprint"], VERSION)
        f = os.path.join(GRID_DIR, key + ".json")
        if not os.path.exists(f) or json.load(open(f, encoding="utf-8"))["stamp"] != stamp:
            todo[key] = (stamp, info["pages"])
    t0, acc = time.time(), {k: {} for k in todo}
    with ProcessPoolExecutor(args.jobs) as ex:
        futs = {ex.submit(grid_slice, k, range(a, min(n, a + SLICE - 1) + 1)): k
                for k, (_, n) in todo.items() for a in range(1, n + 1, SLICE)}
        left = collections.Counter(futs.values())
        for i, fut in enumerate(as_completed(futs)):
            k = futs[fut]
            acc[k].update(fut.result())
            left[k] -= 1
            if not left[k]:
                with open(os.path.join(GRID_DIR, k + ".json"), "w", encoding="utf-8") as f:
                    json.dump({"stamp": todo[k][0], "pages": acc.pop(k)}, f, ensure_ascii=False)
            if i % 20 == 0:
                print("%d/%d tranches  %.0f s" % (i + 1, len(futs), time.time() - t0), flush=True)
    print("Grilles : %d documents en %.0f s" % (len(todo), time.time() - t0))


if __name__ == "__main__":
    main()
