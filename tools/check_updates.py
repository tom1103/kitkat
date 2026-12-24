# -*- coding: utf-8 -*-
"""Controle les liens de data/catalog.yaml aupres de Danfoss.

    python tools/check_updates.py            # rapport seul
    python tools/check_updates.py --apply    # remplace les anciens liens dans le catalogue
    python tools/check_updates.py --json f   # ecrit aussi le detail en JSON

Les liens assets.danfoss.com/(documents|software)/latest/<id>/... redirigent vers la
derniere revision : si l'identifiant d'arrivee differe du notre, le lien est perime.

Limites : une revision publiee sous un nouvel identifiant n'est pas toujours redirigee, et
les fichiers MyDrive (datacore) n'ont pas de lien « latest ». Completer par la recherche
danfoss.com (onglets Documents et Downloads, segment Drives) et la page MyDrive Suite.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import unquote

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, "data", "catalog.yaml")
ASSET = re.compile(r"assets\.danfoss\.com/(documents|software)/latest/(\d+)/([^?#]+)")


def entries():
    with open(CATALOG, encoding="utf-8") as f:
        cat = yaml.safe_load(f)
    for c in cat["categories"]:
        for g in c.get("groups", []):
            for d in g.get("docs", []):
                for v in d.get("versions") or [{"lang": "", "url": d.get("url")}]:
                    if v.get("url"):
                        yield {"cat": c["name"], "group": g.get("name", ""), "name": d["name"],
                               "type": d.get("type", ""), "lang": v["lang"], "url": v["url"]}


def check(url):
    r = {"url": url, "status": None, "final": url, "size": None, "modified": None, "file": None}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                h = resp.headers
                r.update(status=resp.status, final=resp.url, size=h.get("Content-Length"),
                         modified=h.get("Last-Modified"), type=h.get("Content-Type"))
                break
        except urllib.error.HTTPError as e:
            r["status"] = e.code
        except Exception as e:  # noqa: BLE001
            r["status"] = type(e).__name__
    a, b = ASSET.search(url), ASSET.search(r["final"])
    if b:
        r["file"] = unquote(b.group(3))
    if a and b and a.group(2) != b.group(2):
        name = "document.pdf" if b.group(1) == "documents" else b.group(3)
        r["new_url"] = "https://assets.danfoss.com/%s/latest/%s/%s" % (b.group(1), b.group(2), name)
    elif a and b and a.group(1) == "software" and a.group(3) != b.group(3):
        r["new_url"] = r["final"]
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--json")
    args = ap.parse_args()
    items = list(entries())
    urls = sorted({i["url"] for i in items})
    with ThreadPoolExecutor(8) as ex:
        res = {r["url"]: r for r in ex.map(check, urls)}
    for i in items:
        i.update({k: v for k, v in res[i["url"]].items() if k != "url"})
    stale = [i for i in items if i.get("new_url")]
    # www.danfoss.com refuse les scripts (403) : ces pages se verifient dans un navigateur
    manual = [i for i in items if i["status"] == 403 and "//www.danfoss.com/" in i["url"]]
    bad = [i for i in items if i["status"] != 200 and i not in manual]
    print("%d liens distincts, %d perimes, %d en erreur, %d pages a ouvrir dans un navigateur" % (
        len(urls), len({i["url"] for i in stale}), len({i["url"] for i in bad}),
        len({i["url"] for i in manual})))
    for i in stale:
        print("MAJ    %-18s %-45s %-2s %s -> %s  (%s)" % (
            i["cat"], i["name"], i["lang"], ASSET.search(i["url"]).group(2), i["file"], i["modified"]))
    for i in bad:
        print("ERREUR %-18s %-45s %-2s %s %s" % (i["cat"], i["name"], i["lang"], i["status"], i["url"]))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=1)
    if args.apply and stale:
        with open(CATALOG, encoding="utf-8", newline="") as f:
            text = f.read()
        for u in {i["url"] for i in stale}:
            text = text.replace('"%s"' % u, '"%s"' % res[u]["new_url"])
        with open(CATALOG, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        print("Catalogue mis a jour.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
