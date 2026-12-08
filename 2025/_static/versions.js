// Versiekiezer: wisselen tussen de documentatie van verschillende jaren.
// De site staat op .../AdvancedVisionWithPythonOpdrachten/<versie>/...
// Nieuwe versie toevoegen? Zet het jaar bovenaan in VERSIONS.
(function () {
  var VERSIONS = ["2026", "2025"];

  function init() {
    var parts = window.location.pathname.split("/");
    var idx = -1;
    for (var i = 0; i < parts.length; i++) {
      if (VERSIONS.indexOf(parts[i]) !== -1) { idx = i; break; }
    }
    if (idx === -1) return; // lokaal gebouwd: geen versiemap, geen kiezer

    var current = parts[idx];
    var box = document.createElement("div");
    box.className = "versiekiezer";
    box.style.cssText = "margin-top:8px;color:#fff;font-size:90%;";

    var label = document.createElement("label");
    label.textContent = "Schooljaar: ";
    var select = document.createElement("select");
    select.style.cssText = "margin-left:4px;padding:2px 4px;border-radius:4px;";
    VERSIONS.forEach(function (v) {
      var opt = document.createElement("option");
      opt.value = v;
      opt.textContent = v;
      if (v === current) opt.selected = true;
      select.appendChild(opt);
    });
    select.addEventListener("change", function () {
      var target = parts.slice();
      target[idx] = select.value;
      var url = target.join("/");
      // Bestaat dezelfde pagina niet in de andere versie? Ga dan naar de startpagina.
      fetch(url, { method: "HEAD" }).then(function (r) {
        window.location.href = r.ok ? url : parts.slice(0, idx).concat([select.value, ""]).join("/");
      }).catch(function () {
        window.location.href = url;
      });
    });
    label.appendChild(select);
    box.appendChild(label);

    var target = document.querySelector(".wy-side-nav-search") || document.body;
    target.appendChild(box);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
