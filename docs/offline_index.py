# -*- coding: utf-8 -*-
"""Extension Sphinx : liste, pour chaque gamme, les fichiers a enregistrer hors ligne.

Ecrit offline/index.json (gammes, tailles, versions) et offline/<gamme>.json (fichiers).
La version depend du contenu source : une reconstruction a l'identique ne demande donc pas
aux utilisateurs de tout enregistrer a nouveau.
"""
import collections
import hashlib
import json
import os


def _tree(env, name, seen):
    if name not in seen:
        seen.add(name)
        for child in env.toctree_includes.get(name, []):
            _tree(env, child, seen)
    return seen


def write_lists(app, exc):
    if exc or app.builder.name != "html":
        return
    env, out = app.env, str(app.outdir)
    dest = os.path.join(out, "offline")
    os.makedirs(dest, exist_ok=True)
    images = collections.defaultdict(list)
    for src, (users, name) in env.images.items():
        for doc in users:
            images[doc].append((src, "_images/" + name))
    title = {n: t.astext() for n, t in env.titles.items()}

    def emit(ident, names, extra=(), **info):
        h, files = hashlib.sha1(), {n + ".html" for n in names} | set(extra)
        for n in sorted(names):
            with open(env.doc2path(n), "rb") as f:
                h.update(n.encode() + f.read())
            for src, target in sorted(images.get(n, [])):
                h.update(b"%d" % os.path.getsize(os.path.join(app.srcdir, src)))
                files.add(target)
        for x in sorted(extra):
            if x.startswith("_static/"):
                with open(os.path.join(out, x), "rb") as f:
                    h.update(f.read())
        files = sorted(f for f in files if os.path.exists(os.path.join(out, f)))
        with open(os.path.join(dest, ident + ".json"), "w", encoding="utf-8") as f:
            json.dump(files, f)
        return dict(info, id=ident, version=h.hexdigest()[:12],
                    size=sum(os.path.getsize(os.path.join(out, f)) for f in files))

    shared, ranges, everything = [app.config.root_doc], [], hashlib.sha1()
    for fam in env.toctree_includes.get(app.config.root_doc, []):
        shared.append(fam)
        for rng in env.toctree_includes.get(fam, []):
            names = _tree(env, rng, set())
            ranges.append(emit(rng.rsplit("/", 1)[0].replace("/", "-"), names,
                               label=title[rng], family=title[fam], home=rng + ".html"))
            everything.update(ranges[-1]["version"].encode())
    static = []
    for base, _, files in os.walk(os.path.join(out, "_static")):
        for f in files:
            if not f.endswith((".eot", ".ttf", ".svg", ".map")) or f.endswith("minus.svg"):
                static.append(os.path.relpath(os.path.join(base, f), out).replace(os.sep, "/"))
    with open(os.path.join(dest, "index.json"), "w", encoding="utf-8") as f:
        f.write("{}")  # doit exister pour figurer dans la liste commune
    common = emit("commun", shared, static + ["search.html", "searchindex.js", "offline/index.json"])
    # l'index de recherche couvre toutes les gammes : il change avec chacune
    everything.update(common["version"].encode())
    common["version"] = everything.hexdigest()[:12]
    with open(os.path.join(dest, "index.json"), "w", encoding="utf-8") as f:
        json.dump({"common": common, "ranges": ranges}, f, ensure_ascii=False)


def setup(app):
    app.connect("build-finished", write_lists)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
