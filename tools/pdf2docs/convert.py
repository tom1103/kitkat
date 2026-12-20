# -*- coding: utf-8 -*-
"""Etape lourde : conversion page par page des PDF en Markdown + images.

    python tools/pdf2docs/convert.py [--all-langs] [--jobs N] [--only MOT]

Pour chaque PDF du cache (.pdfcache/pdf/<cle>.pdf) on produit :
    .pdfcache/conv/<cle>/pages/<n>.md   texte Markdown brut de la page n (1 = premiere page)
    .pdfcache/conv/<cle>/img/*.png      illustrations, photos et schemas vectoriels rendus
    .pdfcache/conv/<cle>/done.json      sommaire (signets) + empreinte du PDF

Le travail est decoupe en tranches de pages reparties sur plusieurs processus.
Une conversion terminee n'est pas refaite tant que le PDF ne change pas.
La mise en forme du site (chapitres, nettoyage) est faite ensuite par build_docs.py.
"""
import argparse
import glob
import hashlib
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog  # noqa: E402
import tablefix  # noqa: E402

PDF_DIR = os.path.join(catalog.ROOT, ".pdfcache", "pdf")
CONV_DIR = os.path.join(catalog.ROOT, ".pdfcache", "conv")
SLICE = 25          # pages par tache
DPI = 150           # resolution de rendu des images et schemas
VERSION = 2         # a incrementer si les reglages de conversion changent (2 : tablefix)


def fingerprint(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return "%s-v%d" % (h.hexdigest()[:16], VERSION)


def worker_init():
    """Un seul thread par processus : sans cela, chaque processus ouvre autant de threads
    ONNX/OpenMP que de coeurs et la machine s'ecroule sous la concurrence."""
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[var] = "1"
    try:
        import onnxruntime as ort

        base = ort.SessionOptions

        class OneThread(base):
            def __init__(self, *a, **k):
                super().__init__(*a, **k)
                self.intra_op_num_threads = 1
                self.inter_op_num_threads = 1

        ort.SessionOptions = OneThread
    except ImportError:
        pass


def convert_slice(key, first, last):
    """Convertit les pages [first, last) (index 0) d'un PDF ; renvoie le nombre de pages."""
    import pymupdf
    import pymupdf4llm

    out = os.path.join(CONV_DIR, key)
    img_dir = os.path.join(out, "img")
    os.makedirs(img_dir, exist_ok=True)
    os.makedirs(os.path.join(out, "pages"), exist_ok=True)
    doc = pymupdf.open(os.path.join(PDF_DIR, key + ".pdf"))
    chunks = pymupdf4llm.to_markdown(
        doc,
        pages=list(range(first, last)),
        page_chunks=True,
        write_images=True,
        image_path=img_dir,
        image_format="png",
        dpi=DPI,
        header=False,
        footer=False,
        use_ocr=False,
        show_progress=False,
    )
    fixed = 0
    for c in chunks:
        n = c["metadata"]["page_number"]  # 1 = premiere page
        text, k = tablefix.fix_page(doc[n - 1], c)
        fixed += k
        with open(os.path.join(out, "pages", "%d.md" % n), "w", encoding="utf-8") as f:
            f.write(text)
    return last - first, fixed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all-langs", action="store_true")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 2))
    ap.add_argument("--only", help="ne convertir que les documents dont le chemin contient ce texte")
    args = ap.parse_args()

    import pymupdf

    docs = catalog.load(all_langs=args.all_langs)
    if args.only:
        docs = [d for d in docs if args.only in d["path"]]
    todo, total_pages = [], 0
    for key in sorted({d["key"] for d in docs}):
        pdf = os.path.join(PDF_DIR, key + ".pdf")
        if not os.path.exists(pdf):
            print("absent du cache (lancer fetch.py) :", key)
            continue
        fp = fingerprint(pdf)
        done = os.path.join(CONV_DIR, key, "done.json")
        if os.path.exists(done) and json.load(open(done, encoding="utf-8")).get("fingerprint") == fp:
            continue
        # conversion a (re)faire : on repart d'un dossier propre
        for f in glob.glob(os.path.join(CONV_DIR, key, "*", "*")):
            os.remove(f)
        d = pymupdf.open(pdf)
        todo.append((key, d.page_count, fp, d.get_toc(simple=True), d.metadata))
        total_pages += d.page_count

    print("%d PDF a convertir, %d pages, %d processus" % (len(todo), total_pages, args.jobs), flush=True)
    t0, done_pages, fixed_tables = time.time(), 0, 0
    remaining = {key: n for key, n, *_ in todo}
    info = {key: (fp, toc, meta, n) for key, n, fp, toc, meta in todo}
    with ProcessPoolExecutor(args.jobs, initializer=worker_init) as ex:
        futs = {}
        for key, n, *_ in todo:
            for first in range(0, n, SLICE):
                futs[ex.submit(convert_slice, key, first, min(n, first + SLICE))] = key
        for fut in as_completed(futs):
            key = futs[fut]
            try:
                k, nfix = fut.result()
            except Exception as e:  # noqa: BLE001
                print("ERREUR", key, e, flush=True)
                continue
            done_pages += k
            fixed_tables += nfix
            remaining[key] -= k
            if remaining[key] == 0:
                fp, toc, meta, n = info[key]
                json.dump({"fingerprint": fp, "pages": n, "toc": toc, "metadata": meta},
                          open(os.path.join(CONV_DIR, key, "done.json"), "w", encoding="utf-8"),
                          ensure_ascii=False, indent=1)
            el = time.time() - t0
            print("%5d/%d pages  %4.0f s  reste ~%4.0f s" % (
                done_pages, total_pages, el, el / done_pages * (total_pages - done_pages)), flush=True)
    print("Conversion terminee en %.0f s, %d tableaux fusionnes corriges" % (time.time() - t0, fixed_tables))


if __name__ == "__main__":
    main()
