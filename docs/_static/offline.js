/* Page « Consultation hors ligne » : enregistrement des gammes dans le navigateur. */
(function () {
  "use strict";
  var ROOT = new URL(document.documentElement.dataset.content_root || "./", location.href).href;
  var PARALLEL = 6;
  var META = ROOT + "offline/meta";   // entree interne : enregistrement complet

  function mo(b) { return b < 1e6 ? "< 1 Mo" : Math.round(b / 1e6) + " Mo"; }
  function cacheName(r) { return "rtd-" + r.id + "@" + r.version; }
  function getJSON(path) {
    return fetch(ROOT + path, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error(path + " : " + r.status);
      return r.json();
    });
  }

  async function versions(id) {   // caches de cette gamme, complets ou non
    var out = [];
    for (var n of await caches.keys()) {
      if (n.indexOf("rtd-" + id + "@") === 0)
        out.push({ name: n, done: !!(await (await caches.open(n)).match(META)) });
    }
    return out;
  }

  async function state(r) {
    var v = await versions(r.id);
    if (v.some(function (c) { return c.done && c.name === cacheName(r); })) return "ok";
    if (v.some(function (c) { return c.done; })) return "old";
    return v.length ? "partial" : "none";
  }

  async function save(r, progress) {
    var list = await getJSON("offline/" + r.id + ".json");
    var cache = await caches.open(cacheName(r));
    var have = new Set((await cache.keys()).map(function (q) { return q.url; }));
    var todo = list.filter(function (p) { return !have.has(new URL(p, ROOT).href); });
    var total = list.length, done = total - todo.length, failed = null;
    async function worker() {
      while (todo.length && !failed) {
        var url = new URL(todo.pop(), ROOT).href;
        try {
          var res = null;
          for (var k = 0; k < 3; k++) {
            try { res = await fetch(url, { cache: "no-cache" }); if (res.ok) break; } catch (e) { res = null; }
            await new Promise(function (ok) { setTimeout(ok, 800 * (k + 1)); });
          }
          if (!res || !res.ok) throw new Error("Connexion interrompue. Cliquez de nouveau pour reprendre.");
          await cache.put(url, res);
          progress(++done / total);
        } catch (e) { failed = failed || e; }
      }
    }
    await Promise.all(Array.from({ length: PARALLEL }, worker));
    if (failed) throw failed.name === "QuotaExceededError" ?
      new Error("Espace insuffisant sur cet appareil.") : failed;
    await cache.put(META, new Response("ok"));
    for (var v of await versions(r.id)) if (v.name !== cacheName(r)) await caches.delete(v.name);
  }

  async function remove(id) {
    for (var v of await versions(id)) await caches.delete(v.name);
  }

  function el(tag, text, cls) {
    var e = document.createElement(tag);
    if (text) e.textContent = text;
    if (cls) e.className = cls;
    return e;
  }

  async function start() {
    var app = document.getElementById("offline-app");
    if (!app) return;
    if (!("serviceWorker" in navigator) || !window.caches) {
      app.textContent = "Ce navigateur ne permet pas l'enregistrement hors ligne (navigation privée ou version trop ancienne).";
      return;
    }
    var index;
    try { index = await getJSON("offline/index.json"); }
    catch (e) { app.textContent = "Liste des gammes indisponible. Reconnectez-vous puis rechargez la page."; return; }
    var common = index.common, ranges = index.ranges, rows = [], busy = false;

    var status = el("p", "", "offline-status");
    status.setAttribute("role", "status");
    var table = el("table", "", "docutils offline-table"), family = "";
    var head = table.insertRow();
    ["Gamme", "Taille", "Sur cet appareil", ""].forEach(function (t) { head.appendChild(el("th", t)); });

    async function refresh() {
      for (var row of rows) {
        var s = await state(row.r);
        row.s = s;
        row.info.textContent = { ok: "Enregistrée", old: "Mise à jour disponible", partial: "Incomplète", none: "—" }[s];
        row.add.textContent = { old: "Mettre à jour", partial: "Reprendre", none: "Enregistrer", ok: "" }[s];
        row.add.hidden = s === "ok";
        row.del.hidden = s === "none";
        row.add.disabled = row.del.disabled = busy;
      }
      all.disabled = busy || rows.every(function (r) { return r.s === "ok"; });
    }

    async function run(list) {
      busy = true;
      await refresh();
      try {
        await navigator.serviceWorker.register(ROOT + "sw.js");
        if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {});
        if (await state(common) !== "ok") {
          status.textContent = "Préparation (recherche et mise en page)…";
          await save(common, function () {});
        }
        for (var row of list) {
          await save(row.r, function (p) {
            row.info.textContent = Math.floor(p * 100) + " %";
            status.textContent = "Enregistrement de " + row.r.label + " : " + Math.floor(p * 100) + " %";
          });
          row.info.textContent = "Enregistrée";
        }
        status.textContent = "Terminé. Les gammes enregistrées sont consultables sans réseau.";
      } catch (e) { status.textContent = e.message; }
      busy = false;
      await refresh();
    }

    ranges.forEach(function (r) {
      if (r.family !== family) {
        family = r.family;
        var h = table.insertRow(), c = el("th", family);
        c.colSpan = 4; h.appendChild(c);
      }
      var tr = table.insertRow(), row = { r: r };
      var a = el("a", r.label); a.href = ROOT + r.home;
      tr.insertCell().appendChild(a);
      tr.insertCell().textContent = mo(r.size);
      row.info = tr.insertCell();
      var act = tr.insertCell();
      row.add = el("button", "", "btn btn-neutral");
      row.del = el("button", "Supprimer", "btn btn-neutral");
      row.add.onclick = function () { run([row]); };
      row.del.onclick = async function () { await remove(r.id); status.textContent = r.label + " supprimée de cet appareil."; refresh(); };
      act.append(row.add, " ", row.del);
      rows.push(row);
    });
    var total = ranges.reduce(function (s, r) { return s + r.size; }, common.size);
    var all = el("button", "Tout enregistrer (environ " + mo(total) + ")", "btn btn-neutral");
    all.onclick = function () { run(rows.filter(function (r) { return r.s !== "ok"; })); };
    app.replaceChildren(all, status, table);
    await refresh();
    // la recherche et la mise en page suivent la version en ligne
    if (rows.some(function (r) { return r.s !== "none"; }) && navigator.onLine && await state(common) === "old")
      save(common, function () {}).catch(function () {});
  }
  document.addEventListener("DOMContentLoaded", start);
})();
