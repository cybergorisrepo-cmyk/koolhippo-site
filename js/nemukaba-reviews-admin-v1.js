// Owner-only review approval list (koolhippo.com/nemukaba/reviews/admin). KoolHippo LLC.
// The reviews service checks the token and refuses to hide a review without an allowed reason (never "negative").
(function () {
  "use strict";
  var form = document.getElementById("radmin-form");
  if (!form) return;
  var api = form.getAttribute("data-api");
  var token = "";
  var STATUS = { pending: "Waiting", approved: "Shown", hidden: "Hidden" };
  function $(id) { return document.getElementById(id); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function say(t) { var m = $("radmin-msg"); m.textContent = t; m.className = "trial-msg is-error"; m.hidden = !t; }
  function call(path, body) {
    return fetch(api + path, {
      method: body ? "POST" : "GET", body: body ? JSON.stringify(body) : undefined,
      headers: body ? { authorization: "Bearer " + token, "content-type": "application/json" } : { authorization: "Bearer " + token },
      credentials: "omit", cache: "no-store", referrerPolicy: "no-referrer"
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (b) {
        if (r.status === 401) throw { known: "That token was not accepted." };
        if (!r.ok) throw { known: (b && b.error) || "The reviews service answered with an error (" + r.status + ")." };
        return b;
      });
    });
  }
  function row(r) {
    var li = el("li", "rev-item card status-" + r.status);
    var head = el("div", "rev-head");
    head.appendChild(el("span", "rev-stars", "\u2605".repeat(r.rating) + "\u2606".repeat(5 - r.rating)));
    head.appendChild(el("span", "pill", STATUS[r.status] || r.status));
    head.appendChild(el("time", "rev-date", String(r.at).replace("T", " ").slice(0, 16) + " UTC"));
    li.appendChild(head);
    li.appendChild(el("p", "rev-who", (r.name || "Anonymous") + " \u00b7 " + r.role + " \u00b7 " + r.size +
      " \u00b7 " + r.relation + " \u00b7 gift: " + r.incentive + (r.staff ? " \u00b7 STAFF/FAMILY" : "") + (r.email ? " \u00b7 " + r.email : "")));
    if (r.liked) { li.appendChild(el("h3", "rev-h", "Liked")); li.appendChild(el("p", "rev-text", r.liked)); }
    if (r.better) { li.appendChild(el("h3", "rev-h", "Could be better")); li.appendChild(el("p", "rev-text", r.better)); }
    if (r.status === "hidden") li.appendChild(el("p", "help", "Hidden because: " + r.hideReason));
    var act = el("p", "cta left rev-actions");
    if (r.status !== "approved") {
      var ok = el("button", "btn", "Approve and show"); ok.type = "button";
      ok.addEventListener("click", function () { decide(r.id, { action: "approve" }); });
      act.appendChild(ok);
    }
    if (r.status !== "hidden") {
      var sel = el("select", "reason"); sel.setAttribute("aria-label", "Reason to hide");
      sel.appendChild(el("option", "", "Hide because\u2026")).value = "";
      sel.appendChild($("reason-options").content.cloneNode(true));
      var hide = el("button", "btn ghost", "Hide"); hide.type = "button";
      hide.addEventListener("click", function () {
        if (!sel.value) { say("Pick why this review breaks the rules. A negative review is not a reason."); sel.focus(); return; }
        decide(r.id, { action: "hide", reason: sel.value });
      });
      act.appendChild(sel); act.appendChild(hide);
    }
    li.appendChild(act);
    return li;
  }
  function load() {
    return call("/admin/reviews").then(function (b) {
      var list = Array.isArray(b.reviews) ? b.reviews : [];
      list.sort(function (a, c) { return (a.status === "pending" ? 0 : 1) - (c.status === "pending" ? 0 : 1) || String(c.at).localeCompare(String(a.at)); });
      var ol = $("radmin-items"); ol.textContent = "";
      list.forEach(function (r) { ol.appendChild(row(r)); });
      var waiting = list.filter(function (r) { return r.status === "pending"; }).length;
      $("radmin-count").textContent = list.length + " reviews, " + waiting + " waiting for you.";
      $("radmin-count").hidden = false;
    });
  }
  function decide(id, body) {
    say("");
    call("/admin/reviews/" + encodeURIComponent(id), body).then(load).catch(function (e) { say(e && e.known ? e.known : "Couldn't reach the reviews service."); });
  }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    token = form.elements.token.value.trim();
    if (token.length < 32) { say("The admin token is at least 32 characters."); return; }
    say("");
    load().catch(function (err) { say(err && err.known ? err.known : "Couldn't reach the reviews service."); });
  });
})();
