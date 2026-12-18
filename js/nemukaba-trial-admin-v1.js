// Owner-only list of Nemukaba trial keys given (koolhippo.com/nemukaba/trial/admin). KoolHippo LLC.
// The signing service checks the admin token; this page only shows what it returns. The token is kept in memory only.
(function () {
  "use strict";
  var form = document.getElementById("admin-form");
  if (!form) return;
  var api = form.getAttribute("data-api");
  var msg = document.getElementById("admin-msg");
  var rows = document.getElementById("admin-rows");
  var csvBtn = document.getElementById("admin-csv");
  var COLS = [["at", "Date"], ["company", "Company"], ["email", "Email"], ["code", "Trial code"], ["expires", "Ends"], ["id", "Key id"]];
  var last = [];

  function say(text) { msg.textContent = text; msg.className = "trial-msg is-error"; msg.hidden = !text; }
  function val(t, k) {
    var v = t[k];
    if (k === "at" && v) return String(v).replace("T", " ").slice(0, 16) + " UTC";
    if (k === "code" && !v && t.clouds) return "(not stored: " + t.clouds + " cloud" + (t.clouds > 1 ? "s" : "") + ")";
    return v == null ? "" : String(v);
  }
  function draw(list) {
    rows.textContent = "";
    list.forEach(function (t) {
      var tr = document.createElement("tr");
      COLS.forEach(function (c) {
        var td = document.createElement("td");
        td.setAttribute("data-label", c[1]);
        td.textContent = val(t, c[0]);
        if (c[0] === "code" || c[0] === "id") td.className = "mono";
        tr.appendChild(td);
      });
      rows.appendChild(tr);
    });
    var n = document.getElementById("admin-count");
    n.textContent = list.length + (list.length === 1 ? " trial given." : " trials given.");
    n.hidden = false;
    document.getElementById("admin-wrap").hidden = list.length === 0;
    csvBtn.hidden = list.length === 0;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var token = form.elements.token.value.trim();
    if (token.length < 32) { say("The admin token is at least 32 characters."); return; }
    say("");
    fetch(api + "/admin/trials", {
      headers: { authorization: "Bearer " + token },
      credentials: "omit", cache: "no-store", referrerPolicy: "no-referrer"
    }).then(function (r) {
      if (r.status === 401) throw { known: "That token was not accepted." };
      if (!r.ok) throw { known: "The trial service answered with an error (" + r.status + ")." };
      return r.json();
    }).then(function (b) {
      last = Array.isArray(b && b.trials) ? b.trials : [];
      draw(last);
    }).catch(function (err) {
      say(err && err.known ? err.known : "Couldn't reach the trial service.");
    });
  });

  csvBtn.addEventListener("click", function () {
    function cell(s) {
      s = String(s);
      if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; // keep spreadsheet apps from running a formula
      return '"' + s.replace(/"/g, '""') + '"';
    }
    var lines = [COLS.map(function (c) { return cell(c[1]); }).join(",")];
    last.forEach(function (t) { lines.push(COLS.map(function (c) { return cell(val(t, c[0])); }).join(",")); });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([lines.join("\r\n") + "\r\n"], { type: "text/csv" }));
    a.download = "nemukaba-trials-" + new Date().toISOString().slice(0, 10) + ".csv";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  });
})();
