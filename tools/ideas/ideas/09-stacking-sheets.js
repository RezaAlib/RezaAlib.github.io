/* Idea 9: a sheet taller than the screen first scrolls to its end, then sticks; so each sheet's top is
   min(0, screen height - sheet height). Later sheets sit above earlier ones. */
(function () {
  function fit() {
    document.querySelectorAll(".view:not([hidden]) .sec").forEach(function (s, i) {
      s.style.top = Math.min(0, window.innerHeight - s.offsetHeight) + "px";
      s.style.zIndex = i + 1;
    });
  }
  window.addEventListener("resize", fit);
  document.addEventListener("idea:view", fit);
  window.addEventListener("load", fit);
  fit();
})();
