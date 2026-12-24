# -*- coding: utf-8 -*-
"""Lecture de data/catalog.yaml : liste des documentations PDF a convertir.

Chaque entree renvoyee decrit UN document PDF (une langue) :
    family, family_label, category, group, name, type, lang, url, slug, path

`path` est le chemin du document dans le site Read the Docs :
    <famille>/<gamme>/<document>[-<langue>]
"""
import hashlib
import os
import re
import unicodedata

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CATALOG = os.path.join(ROOT, "data", "catalog.yaml")


def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text or "doc"


def _is_pdf(url):
    u = url.lower().split("?")[0].split("#")[0]
    return u.endswith(".pdf") or "/documents/latest/" in u


def load(langs=("FR", "EN"), all_langs=False):
    """Renvoie la liste des PDF du catalogue.

    langs      : ordre de preference des langues.
    all_langs  : True = toutes les langues disponibles ; False = une seule
                 version par document (la premiere trouvee dans `langs`).
    """
    with open(CATALOG, encoding="utf-8") as f:
        cat = yaml.safe_load(f)
    fam_labels = {f["id"]: f["label"] for f in cat["families"]}
    fam_order = [f["id"] for f in cat["families"]]

    out, seen_paths = [], set()
    for c in cat["categories"]:
        for g in c.get("groups", []):
            for d in g.get("docs", []):
                versions = d.get("versions")
                if not versions:
                    if d.get("url") and _is_pdf(d["url"]):
                        versions = [{"lang": "FR", "url": d["url"]}]
                    else:
                        continue  # logiciel, page web, archive : pas un PDF
                versions = [v for v in versions if _is_pdf(v["url"])]
                if not versions:
                    continue
                if not all_langs:
                    rank = {l: i for i, l in enumerate(langs)}
                    versions = sorted(versions, key=lambda v: rank.get(v["lang"], 99))[:1]
                for v in versions:
                    base = slugify(d["name"])
                    if g.get("name"):
                        base = slugify(g["name"]) + "-" + base
                    if all_langs:
                        base += "-" + v["lang"].lower()
                    path = "/".join([c["family"], slugify(c["name"]), base])
                    while path in seen_paths:
                        path += "-bis"
                    seen_paths.add(path)
                    out.append({
                        "family": c["family"],
                        "family_label": fam_labels.get(c["family"], c["family"]),
                        "family_rank": fam_order.index(c["family"]) if c["family"] in fam_order else 99,
                        "category": c["name"],
                        "group": g.get("name") or "",
                        "name": d["name"],
                        "type": d.get("type", ""),
                        "lang": v["lang"],
                        "url": v["url"],
                        "path": path,
                        "key": hashlib.sha1(v["url"].encode()).hexdigest()[:16],
                    })
    return out


if __name__ == "__main__":
    docs = load()
    for d in docs:
        print("%-3s %-60s %s" % (d["lang"], d["path"], d["url"]))
    print(len(docs), "PDF")
