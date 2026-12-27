/* Shared by every idea preview.
   1. Shows one page at a time (#home, #research, #teaching, #service), so the four pages live in one file.
   2. Tags sections for the idea stylesheets: .sec on each section, .band on the shaded ones
      (same rule as the site: home bands the odd sections, inner pages band the header and even sections),
      data-title with the heading text, and data-i with the position on the page. */
(function () {
  var names = ["home", "research", "teaching", "service"];
  var views = {};
  names.forEach(function (n) { views[n] = document.getElementById("v-" + n); });

  Object.keys(views).forEach(function (n) {
    var v = views[n];
    var list = [];
    var head = v.querySelector(".page-head");
    if (head) list.push(head);
    v.querySelectorAll("main > section").forEach(function (s) { list.push(s); });
    list.forEach(function (s, i) {
      s.classList.add("sec");
      s.dataset.i = i;
      var h = s.querySelector("h1, h2");
      s.dataset.title = h ? h.textContent.trim() : "";
      if (i % 2 === 0) s.classList.add("band");
    });
  });

  function show() {
    var want = (location.hash || "#home").slice(1);
    if (names.indexOf(want) < 0) return;
    names.forEach(function (n) { views[n].hidden = n !== want; });
    window.scrollTo(0, 0);
    window.dispatchEvent(new Event("resize"));
    document.dispatchEvent(new CustomEvent("idea:view", { detail: want }));
  }
  window.addEventListener("hashchange", show);
  show();
  window.IDEA = { views: views, sections: function (v) { return Array.prototype.slice.call(views[v].querySelectorAll(".sec")); } };
})();
