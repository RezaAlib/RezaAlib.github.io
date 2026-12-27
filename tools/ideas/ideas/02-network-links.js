/* Idea 2: draws the node clusters on headings and the node ring around the portrait. */
(function () {
  var seed = 7;
  function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
  var NS = "http://www.w3.org/2000/svg";
  document.querySelectorAll(".section > h2").forEach(function (h, k) {
    var pts = [], g = "";
    var hub = [30, 22];
    var n = 2 + Math.floor(rnd() * 3);
    for (var i = 0; i < n; i++) {
      var a = -2.6 + rnd() * 1.9, r = 13 + rnd() * 9;
      pts.push([hub[0] + Math.cos(a) * r, hub[1] + Math.sin(a) * r]);
    }
    pts.forEach(function (p) { g += '<line x1="' + hub[0] + '" y1="' + hub[1] + '" x2="' + p[0].toFixed(1) + '" y2="' + p[1].toFixed(1) + '"/>'; });
    if (pts.length > 2) g += '<line x1="' + pts[0][0].toFixed(1) + '" y1="' + pts[0][1].toFixed(1) + '" x2="' + pts[1][0].toFixed(1) + '" y2="' + pts[1][1].toFixed(1) + '"/>';
    pts.forEach(function (p, i) { g += '<circle class="' + (i % 2 ? "s" : "") + '" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (2.2 + rnd() * 1.6).toFixed(1) + '"/>'; });
    g += '<circle class="hub" cx="' + hub[0] + '" cy="' + hub[1] + '" r="6"/>';
    h.insertAdjacentHTML("afterbegin", '<svg class="node" viewBox="0 0 60 44" aria-hidden="true">' + g + "</svg>");
  });
  var fig = document.querySelector("#v-home .portrait");
  var g = "", pts = [];
  var N = 26;
  for (var i = 0; i < N; i++) {
    var a = (i / N) * Math.PI * 2 + rnd() * 0.12;
    var r = 53.5 + rnd() * 4;
    pts.push([Math.cos(a) * r, Math.sin(a) * r]);
  }
  for (i = 0; i < N; i++) {
    var p = pts[i], q = pts[(i + 1) % N];
    g += '<line x1="' + p[0].toFixed(2) + '" y1="' + p[1].toFixed(2) + '" x2="' + q[0].toFixed(2) + '" y2="' + q[1].toFixed(2) + '"/>';
    if (rnd() < 0.45) {
      var a2 = Math.atan2(p[1], p[0]) + (rnd() - 0.5) * 0.25, r2 = 59 + rnd() * 3.5;
      var s = [Math.cos(a2) * r2, Math.sin(a2) * r2];
      g += '<line x1="' + p[0].toFixed(2) + '" y1="' + p[1].toFixed(2) + '" x2="' + s[0].toFixed(2) + '" y2="' + s[1].toFixed(2) + '"/>';
      g += '<circle class="s" cx="' + s[0].toFixed(2) + '" cy="' + s[1].toFixed(2) + '" r="' + (0.7 + rnd() * 0.7).toFixed(2) + '"/>';
    }
  }
  pts.forEach(function (p, i) { g += '<circle class="' + (i % 3 ? "" : "s") + '" cx="' + p[0].toFixed(2) + '" cy="' + p[1].toFixed(2) + '" r="' + (0.9 + rnd() * 1.1).toFixed(2) + '"/>'; });
  fig.insertAdjacentHTML("beforeend", '<svg class="net" viewBox="-62 -62 124 124" aria-hidden="true">' + g + "</svg>");
})();
