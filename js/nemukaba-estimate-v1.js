// Nemukaba illustrative time estimate (koolhippo.com/nemukaba). Runs only in the browser; sends nothing anywhere.
(function () {
  "use strict";
  var form = document.getElementById("roi");
  if (!form) return;
  var keys = ["incidents", "people", "hrs", "share", "rate"];
  function val(k) {
    var el = document.getElementById("roi-" + k);
    var n = parseFloat(el.value);
    var max = parseFloat(el.max);
    if (!isFinite(n) || n < 0) n = 0;
    if (isFinite(max) && n > max) n = max;
    return n;
  }
  function num(x) { return x.toLocaleString("en-US", { maximumFractionDigits: 1 }); }
  function money(x) { return "$" + Math.round(x).toLocaleString("en-US"); }
  function out(id, text) { document.getElementById(id).textContent = text; }
  function update() {
    var v = {};
    keys.forEach(function (k) { v[k] = val(k); });
    var hours = v.incidents * v.people * v.hrs;
    var saved = hours * v.share / 100;
    out("roi-hours", num(hours) + " h/month");
    out("roi-saved", num(saved) + " h/month");
    out("roi-value", money(saved * v.rate) + "/month");
    out("roi-year", "About " + money(saved * v.rate * 12) + " a year of engineer time");
  }
  form.addEventListener("input", update);
  form.addEventListener("submit", function (e) { e.preventDefault(); });
  update();
})();
