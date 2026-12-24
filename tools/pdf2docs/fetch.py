# -*- coding: utf-8 -*-
"""Telecharge les PDF du catalogue dans le cache local (.pdfcache/pdf/<cle>.pdf).

    python tools/pdf2docs/fetch.py [--all-langs] [--force]

Un fichier deja present n'est pas retelecharge (sauf --force).
"""
import argparse
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog  # noqa: E402

CACHE = os.path.join(catalog.ROOT, ".pdfcache", "pdf")


def pdf_file(doc):
    return os.path.join(CACHE, doc["key"] + ".pdf")


def fetch(doc, force=False):
    dest = pdf_file(doc)
    if not force and os.path.exists(dest) and os.path.getsize(dest) > 10000:
        return doc, "cache", os.path.getsize(dest)
    tmp = dest + ".part"
    req = urllib.request.Request(doc["url"], headers={"User-Agent": "Mozilla/5.0 (pdf2docs)"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r, open(tmp, "wb") as f:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                f.write(chunk)
        with open(tmp, "rb") as f:
            if f.read(5) != b"%PDF-":
                os.remove(tmp)
                return doc, "pas un PDF", 0
        os.replace(tmp, dest)
        return doc, "ok", os.path.getsize(dest)
    except Exception as e:  # noqa: BLE001
        if os.path.exists(tmp):
            os.remove(tmp)
        return doc, "ERREUR %s" % e, 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all-langs", action="store_true", help="toutes les langues (FR et EN)")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    os.makedirs(CACHE, exist_ok=True)
    docs = catalog.load(all_langs=args.all_langs)
    # une meme URL peut apparaitre dans plusieurs gammes : un seul telechargement
    uniq = {d["key"]: d for d in docs}
    errors = 0
    with ThreadPoolExecutor(6) as ex:
        for i, (doc, status, size) in enumerate(ex.map(lambda d: fetch(d, args.force), uniq.values()), 1):
            if status not in ("ok", "cache"):
                errors += 1
            print("%3d/%d %-10s %9d  %s" % (i, len(uniq), status[:40], size, doc["path"]), flush=True)
    print("Termine : %d fichiers, %d erreurs" % (len(uniq), errors))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
