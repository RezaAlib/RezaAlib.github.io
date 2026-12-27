/* Idea 1: adds a ringed icon to every section heading and page title, and the highlights row in the hero. */
(function () {
  var P = {
    search: '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>',
    page: '<path d="M6 3h9l3 3v15H6z"/><path d="M9 10h6M9 14h6M9 18h4"/>',
    pen: '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
    star: '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/>',
    cap: '<path d="M2.5 9L12 5l9.5 4-9.5 4z"/><path d="M6.5 11v4.5c1.5 1.5 3.4 2 5.5 2s4-.5 5.5-2V11"/><path d="M21.5 9v5"/>',
    mail: '<rect x="3.5" y="6" width="17" height="12" rx="1"/><path d="M4 7l8 6 8-6"/>',
    clock: '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>',
    people: '<circle cx="9" cy="9" r="3"/><circle cx="16.5" cy="10" r="2.5"/><path d="M3.5 19c.5-3 2.7-5 5.5-5s5 2 5.5 5"/><path d="M14.5 14.6c.6-.3 1.3-.4 2-.4 2.3 0 4 1.6 4.4 4.3"/>',
    talk: '<path d="M4 5h16v11H9l-5 4z"/>',
    check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
  };
  var MAP = [["progress", "clock"], ["research", "search"], ["proceedings", "page"], ["articles", "page"],
    ["coauthor", "people"], ["talk", "talk"], ["writing", "pen"], ["award", "star"], ["recognition", "star"],
    ["background", "cap"], ["course", "cap"], ["teaching", "cap"], ["contact", "mail"], ["editor", "pen"],
    ["review", "check"], ["committee", "people"], ["chair", "talk"], ["service", "people"]];
  function icon(t) {
    t = t.toLowerCase();
    for (var i = 0; i < MAP.length; i++) if (t.indexOf(MAP[i][0]) >= 0) return P[MAP[i][1]];
    return P.page;
  }
  function ring(t) {
    return '<span class="hl" aria-hidden="true"><span class="hl-in"><svg viewBox="0 0 24 24">' + icon(t) + '</svg></span></span>';
  }
  document.querySelectorAll(".section > h2, .page-head h1").forEach(function (h) {
    h.insertAdjacentHTML("afterbegin", ring(h.textContent));
  });
  var home = document.getElementById("v-home");
  var links = home.querySelector(".hero-links");
  var items = "";
  home.querySelectorAll(".section > h2").forEach(function (h) {
    var t = h.textContent.trim();
    var short = { "Journal Articles": "Articles", "Writing for Practitioners": "Writing" }[t] || t;
    items += '<li><a href="#' + h.id + '">' + ring(t) + "<span>" + short + "</span></a></li>";
  });
  links.insertAdjacentHTML("afterend", '<ul class="hl-row" aria-label="Sections">' + items + "</ul>");
})();
