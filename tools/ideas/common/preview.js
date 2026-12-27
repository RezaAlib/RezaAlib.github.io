/* Preview only: switches the style of dates, places and affiliations. */
(function () {
  var opts = ["d-serif", "d-sans", "d-chip", "d-before"];
  var btns = document.querySelectorAll(".switch button");
  btns.forEach(function (b) {
    b.addEventListener("click", function () {
      opts.forEach(function (o) { document.body.classList.remove(o); });
      document.body.classList.add(b.dataset.opt);
      btns.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
    });
  });
})();
