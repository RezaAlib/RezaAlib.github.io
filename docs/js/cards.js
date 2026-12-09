// Writing for Practitioners: show the arrow buttons only when the cards
// do not all fit, and grey out an arrow at either end of the row.
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  document.querySelectorAll(".cards-wrap").forEach(function (wrap) {
    var list = wrap.querySelector(".cards");
    var nav = wrap.querySelector(".cards-nav");
    var prev = wrap.querySelector(".cards-prev");
    var next = wrap.querySelector(".cards-next");
    if (!list || !nav) return;

    function update() {
      var overflow = list.scrollWidth - list.clientWidth > 2;
      nav.hidden = !overflow;
      if (!overflow) return;
      prev.disabled = list.scrollLeft <= 2;
      next.disabled = list.scrollLeft + list.clientWidth >= list.scrollWidth - 2;
    }

    function step(dir) {
      var card = list.querySelector("li");
      var gap = parseFloat(getComputedStyle(list).columnGap) || 0;
      var by = card ? card.getBoundingClientRect().width + gap : list.clientWidth * 0.8;
      list.scrollBy({ left: dir * by, behavior: reduce ? "auto" : "smooth" });
    }

    prev.addEventListener("click", function () { step(-1); });
    next.addEventListener("click", function () { step(1); });
    list.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    update();
  });
})();
