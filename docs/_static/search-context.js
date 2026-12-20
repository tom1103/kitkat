/* Resultats de recherche : affiche la gamme et le document de chaque resultat
   (les titres de chapitres seuls, ex. « 8 Specifications », sont ambigus entre documents). */
(function () {
  function label(href) {
    var root = (document.documentElement.dataset.content_root || DOCUMENTATION_OPTIONS.URL_ROOT || "./");
    var a = document.createElement("a"); a.href = root; var base = a.href;
    var u = new URL(href, location.href).href;
    if (u.indexOf(base) !== 0) return null;
    var parts = u.slice(base.length).split("#")[0].split("/");
    parts.pop();
    if (parts.length < 3) return null;
    var titles = window.__docTitles || {};
    var out = [];
    for (var i = 1; i <= Math.min(parts.length, 3); i++) {
      var key = parts.slice(0, i).join("/");
      out.push(titles[key] || parts[i - 1]);
    }
    return out.slice(1).join(" › ");
  }
  function decorate(root) {
    root.querySelectorAll("li > a:first-child").forEach(function (a) {
      if (a.dataset.ctx) return;
      a.dataset.ctx = "1";
      var l = label(a.getAttribute("href"));
      if (!l) return;
      var s = document.createElement("div");
      s.className = "search-context";
      s.textContent = l;
      a.parentNode.insertBefore(s, a);
    });
  }
  document.addEventListener("DOMContentLoaded", function () {
    var box = document.getElementById("search-results");
    if (!box) return;
    new MutationObserver(function () { decorate(box); }).observe(box, { childList: true, subtree: true });
  });
})();
