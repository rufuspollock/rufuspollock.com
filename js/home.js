/* Home page: the streams chart. Pointing at (or focusing) a project lights up its line of descent.
   Loaded by index.md through frontmatter `scripts:`. Safe to run on every visit: it marks the chart once. */
(function () {
  var chart = document.querySelector(".home-streams");
  if (!chart || chart.dataset.ready) return;
  chart.dataset.ready = "1";
  var items = chart.querySelectorAll(".hs-e"), lines = chart.querySelectorAll(".hs-lin");
  function set(g, on) {
    var kin = (g.getAttribute("data-kin") || "").split(" ");
    chart.classList.toggle("is-hot", on);
    items.forEach(function (o) { o.classList.toggle("is-on", on && kin.indexOf(o.getAttribute("data-id")) > -1); });
    lines.forEach(function (l) { l.classList.toggle("is-on", on && kin.indexOf(l.getAttribute("data-a")) > -1 && kin.indexOf(l.getAttribute("data-b")) > -1); });
  }
  items.forEach(function (g) {
    g.addEventListener("mouseenter", function () { set(g, true); });
    g.addEventListener("mouseleave", function () { set(g, false); });
    g.addEventListener("focusin", function () { set(g, true); });
    g.addEventListener("focusout", function () { set(g, false); });
  });
})();
