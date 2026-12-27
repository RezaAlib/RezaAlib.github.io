/* Idea 16: draws the square edges above and below each shaded band, redrawn when the window resizes. */
(function () {
  var S = 14, rows = [0.86, 0.6, 0.34, 0.12];
  function strip(seed, cls) {
    function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    var cols = Math.ceil(window.innerWidth / S) + 1, g = "";
    rows.forEach(function (p, r) {
      for (var c = 0; c < cols; c++) {
        if (rnd() < p) g += '<rect class="' + (rnd() < 0.07 ? "c" : "") + '" x="' + c * S + '" y="' + r * S + '" width="' + S + '" height="' + S + '"/>';
      }
    });
    return '<svg class="px ' + cls + '" viewBox="0 0 ' + cols * S + ' 56" preserveAspectRatio="xMinYMin slice" aria-hidden="true">' + g + "</svg>";
  }
  function draw() {
    document.querySelectorAll(".px").forEach(function (e) { e.remove(); });
    ["home", "research", "teaching", "service"].forEach(function (v, vi) {
      window.IDEA.sections(v).forEach(function (s, i) {
        if (!s.classList.contains("band")) return;
        var seed = 11 + vi * 101 + i * 37;
        s.insertAdjacentHTML("beforeend", strip(seed, "b"));
        if (i > 0) s.insertAdjacentHTML("beforeend", strip(seed + 7, "t"));
      });
    });
  }
  var t;
  window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(draw, 150); });
  draw();
})();
