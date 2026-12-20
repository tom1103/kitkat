# -*- coding: utf-8 -*-
"""Correction des tableaux fusionnes par le modele de mise en page.

Cas typique (guides de programmation VLT) : deux tableaux de parametre sans traits
verticaux se suivent, separes seulement par une phrase et le titre du parametre suivant.
Le modele detecte alors UN seul tableau couvrant le tout : la phrase et le titre sont
coupes entre les colonnes (« hows the value rec | eived in PCD8 ») et le tableau suivant
disparait de sa section.

Le modele a pourtant reconnu ces paragraphes et titres comme des blocs distincts dont la
zone chevauche celle du tableau. On s'en sert pour corriger : la zone du tableau est
decoupee a hauteur de chacun de ces blocs, chaque morceau est reconstruit en tableau a
partir de la position des mots dans le PDF, et les blocs sont remis a leur place entre
les morceaux, dans l'ordre de la page.
"""
import re

TOL_ROW = 2.5   # pt : deux lignes de texte dont les hauteurs se recouvrent forment une rangee
TOL_COL = 8.0   # pt : ecart maximal entre debuts de cellules d'une meme colonne
GAP_SPLIT = 10.0  # pt : espace horizontal qui separe deux cellules sur une meme ligne PDF


def _inside(inner, outer, pad=2.0):
    cx, cy = (inner[0] + inner[2]) / 2, (inner[1] + inner[3]) / 2
    return outer[0] - pad <= cx <= outer[2] + pad and outer[1] - pad <= cy <= outer[3] + pad


def _pieces(page, bbox):
    """Morceaux de texte (x0, y0, x1, y1, texte markdown) dans la zone, un par cellule."""
    out = []
    d = page.get_text("dict", clip=bbox)
    for b in d["blocks"]:
        for line in b.get("lines", []):
            cur = None
            for s in line["spans"]:
                t = s["text"]
                if not t.strip():
                    continue
                bold = bool(s["flags"] & 16)
                txt = "**%s**" % t.strip() if bold else t.strip()
                x0, y0, x1, y1 = s["bbox"]
                if cur and x0 - cur[2] <= GAP_SPLIT:
                    sep = "" if cur[4].endswith(("-", "/")) else " "
                    cur = [cur[0], min(cur[1], y0), x1, max(cur[3], y1), cur[4] + sep + txt]
                else:
                    if cur:
                        out.append(cur)
                    cur = [x0, y0, x1, y1, txt]
            if cur:
                out.append(cur)
    for p in out:
        p[4] = re.sub(r"\*\*\s*\*\*", " ", p[4]).replace("|", "\\|")
    return out


def _rows(pieces):
    rows = []
    for p in sorted(pieces, key=lambda p: (p[1], p[0])):
        if rows and p[1] < rows[-1]["y1"] - TOL_ROW:
            rows[-1]["cells"].append(p)
            rows[-1]["y1"] = max(rows[-1]["y1"], p[3])
        else:
            rows.append({"y0": p[1], "y1": p[3], "cells": [p]})
    return rows


def _columns(rows):
    xs = sorted(p[0] for r in rows for p in r["cells"])
    cols = []
    for x in xs:
        if cols and x - cols[-1][-1] <= TOL_COL:
            cols[-1].append(x)
        else:
            cols.append([x])
    return [min(c) for c in cols]


def _table_md(rows, cols):
    grid = []
    for r in rows:
        cells = [""] * len(cols)
        for p in sorted(r["cells"], key=lambda p: p[0]):
            k = max(i for i, c in enumerate(cols) if c <= p[0] + TOL_COL)
            cells[k] = (cells[k] + "<br>" + p[4]) if cells[k] else p[4]
        # texte renvoye a la ligne dans une cellule : rangee sans 1re colonne = suite
        if grid and not cells[0] and any(cells):
            for i, c in enumerate(cells):
                if c:
                    grid[-1][i] = (grid[-1][i] + "<br>" + c) if grid[-1][i] else c
            continue
        grid.append(cells)
    if not grid:
        return ""
    lines = ["|" + "|".join(grid[0]) + "|", "|" + "---|" * len(cols)]
    lines += ["|" + "|".join(r) + "|" for r in grid[1:]]
    return "\n".join(lines) + "\n\n"


def fix_page(page, chunk):
    """Renvoie (texte markdown de la page, nombre de tableaux corriges)."""
    text = chunk["text"]
    boxes = chunk.get("page_boxes") or []
    edits = []  # (debut, fin, remplacement)
    for tb in boxes:
        if tb["class"] != "table":
            continue
        inner = [b for b in boxes if b is not tb and b["class"] not in ("table", "picture")
                 and b["pos"][1] > b["pos"][0] and _inside(b["bbox"], tb["bbox"])]
        if not inner:
            continue
        pieces = [p for p in _pieces(page, tb["bbox"])
                  if not any(_inside(p[:4], b["bbox"], pad=1.0) for b in inner)]
        rows = _rows(pieces)
        if not rows:
            continue
        cols = _columns(rows)
        if len(cols) < 2:
            continue
        # morceaux de tableau entre les blocs de texte, dans l'ordre vertical
        items = [(b["bbox"][1], text[b["pos"][0]:b["pos"][1]].strip() + "\n\n") for b in inner]
        cuts = sorted(b["bbox"][1] for b in inner)
        segs, cur, k = [], [], 0
        for r in rows:
            while k < len(cuts) and r["y0"] > cuts[k]:
                if cur:
                    segs.append(cur)
                cur, k = [], k + 1
            cur.append(r)
        if cur:
            segs.append(cur)
        items += [(s[0]["y0"], _table_md(s, cols)) for s in segs]
        items.sort(key=lambda it: it[0])
        edits.append((tb["pos"][0], tb["pos"][1], "\n".join(md for _, md in items) + "\n"))
        edits += [(b["pos"][0], b["pos"][1], "") for b in inner]
    fixed = sum(1 for e in edits if e[2])
    for a, b, rep in sorted(set(edits), key=lambda e: -e[0]):
        text = text[:a] + rep + text[b:]
    return text, fixed


# ------------------------------------------------------------------ cellules fusionnees

_WORD = re.compile(r"[A-Za-zÀ-ÿ]+")


def page_words(page):
    """Mots reels de la page PDF (en minuscules), pour reconnaitre les mots coupes."""
    return {w.strip(".,;:()[]/").lower() for w in page.get_text().split()}


def _plain(cell):
    return re.sub(r"\*\*", "", cell).strip()


def merge_split_cells(text, words):
    """Une cellule qui s'etend sur plusieurs colonnes dans le PDF (en-tete « Sortie
    nominale 400 V » au-dessus de deux colonnes) est decoupee par l'extraction en
    « Sortie no | minale 400 V ». Markdown ne sait pas fusionner des cellules : on
    recolle le texte dans la premiere cellule et on laisse les suivantes vides."""
    def fix_row(line):
        if not line.startswith("|") or re.match(r"^\|(\s*:?-+:?\s*\|)+\s*$", line):
            return line
        cells = line.strip()[1:-1].split("|")
        changed = True
        while changed:
            changed = False
            for i in range(len(cells) - 1):
                # cellule suivante non vide (les cellules vides intermediaires sont
                # les autres colonnes couvertes par la cellule fusionnee)
                j = next((k for k in range(i + 1, len(cells)) if _plain(cells[k])), None)
                if j is None:
                    continue
                a, b = _plain(cells[i]), _plain(cells[j])
                if not a:
                    continue
                ma = re.search(r"([A-Za-zÀ-ÿ]+)$", a.replace("<br>", " "))
                mb = re.match(r"^([A-Za-zÀ-ÿ]+)", b)
                if not (ma and mb):
                    continue
                joined = (ma.group(1) + mb.group(1)).lower()
                if joined in words and (ma.group(1).lower() not in words
                                        or mb.group(1).lower() not in words):
                    bold = cells[i].strip().startswith("**") and cells[j].strip().startswith("**")
                    merged = a + b
                    cells[i] = "**%s**" % merged if bold else merged
                    cells[j] = ""
                    changed = True
        return "|" + "|".join(cells) + "|"
    return "\n".join(fix_row(l) for l in text.split("\n"))
