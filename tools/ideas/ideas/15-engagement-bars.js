/* Idea 15: draws a bar strip at the top of each section after the first, from a seeded random walk
   (illustrative, not data). */
(function () {
  ["home", "research", "teaching", "service"].forEach(function (v, vi) {
    window.IDEA.sections(v).forEach(function (s, i) {
      if (i === 0 || s.classList.contains("page-head")) return;
      var seed = 97 + vi * 31 + i * 13;
      function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
      var n = 96, y = 0.35 + rnd() * 0.2, vals = [];
      for (var k = 0; k < n; k++) {
        y += (rnd() - 0.47) * 0.16;
        if (rnd() < 0.05) y += 0.35 * rnd();
        y = Math.max(0.08, Math.min(0.92, y * 0.97 + 0.015));
        vals.push(y);
      }
      var peak = vals.indexOf(Math.max.apply(null, vals));
      var w = 1000 / n, g = "";
      vals.forEach(function (h, k) {
        var cls = k === peak ? "pk" : (k > n - 14 ? "r" : "");
        g += '<rect class="' + cls + '" x="' + (k * w + w * 0.18).toFixed(2) + '" y="' + (64 - h * 64).toFixed(2) + '" width="' + (w * 0.64).toFixed(2) + '" height="' + (h * 64).toFixed(2) + '"/>';
      });
      s.insertAdjacentHTML("afterbegin", '<svg class="eb" viewBox="0 0 1000 64" preserveAspectRatio="none" aria-hidden="true">' + g + "</svg>");
    });
  });
})();
