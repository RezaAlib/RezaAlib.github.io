/* Idea 8: puts a scrolling ribbon before every section after the first, with words that suit each page. */
(function () {
  var words = {
    home: ["User-generated content", "Emotion dynamics", "Multimodal sentiment", "Platform strategy", "Creator monetization", "Generative AI and creative work", "Causal inference", "Engagement"],
    research: ["MIS Quarterly", "Information Systems Research", "Journal of Management Information Systems", "Journal of the Association for Information Systems", "ICIS", "Academy of Management"],
    teaching: ["Seminars in Information Systems", "Digital Transformation", "Business-Driven Information Technology", "User-Generated Content in Social Media Platforms", "Programming in Python"],
    service: ["ICIS", "ECIS", "AMCIS", "PACIS", "AOM", "MIS Quarterly", "Information Systems Research", "JMIS", "JAIS", "EJIS"]
  };
  ["home", "research", "teaching", "service"].forEach(function (v) {
    var list = words[v];
    var set = list.map(function (w) { return '<span class="mq-item">' + w + '</span><span class="mq-dot"></span>'; }).join("");
    window.IDEA.sections(v).forEach(function (s, i) {
      if (i === 0) return;
      var rot = list.slice(i % list.length).concat(list.slice(0, i % list.length));
      var set2 = rot.map(function (w) { return '<span class="mq-item">' + w + '</span><span class="mq-dot"></span>'; }).join("");
      var html = '<div class="mq' + (i % 2 ? "" : " rev") + '" aria-hidden="true"><div class="mq-track"><div class="mq-set">' + set2 + set2 + '</div><div class="mq-set">' + set2 + set2 + "</div></div></div>";
      s.insertAdjacentHTML("beforebegin", html);
    });
  });
})();
