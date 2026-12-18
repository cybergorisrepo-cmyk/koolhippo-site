// Nemukaba reviews (koolhippo.com/nemukaba/reviews). KoolHippo LLC.
// Shows owner-approved reviews (low ratings too) and sends new reviews for approval. No cookies, no trackers.
(function () {
  "use strict";
  var box = document.getElementById("reviews");
  if (!box) return;
  var api = box.getAttribute("data-api");
  var all = [], filter = "all";
  var SIZES = { "1-10": "1-10 people", "11-50": "11-50 people", "51-200": "51-200 people", "201-1000": "201-1,000 people",
    "1001-5000": "1,001-5,000 people", "5000+": "5,000+ people" };
  function $(id) { return document.getElementById(id); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function starText(n) { var s = ""; for (var i = 1; i <= 5; i++) s += i <= n ? "\u2605" : "\u2606"; return s; }
  function niceDate(iso) {
    var d = new Date(iso); return isNaN(d) ? "" : d.toLocaleDateString("en-US", { month: "long", day: "numeric", year: "numeric" });
  }

  function labels(r) {
    var out = [];
    if (r.relation === "tester" || r.relation === "pilot") out.push(["Early tester", "tag-tester"]);
    else if (r.relation === "trial") out.push(["Used the free trial", ""]);
    if (r.incentive === "free_license") out.push(["Got a free license", "tag-disclose"]);
    if (r.incentive === "paid") out.push(["Was paid by KoolHippo", "tag-disclose"]);
    if (r.staff) out.push(["KoolHippo staff or family", "tag-disclose"]);
    return out;
  }

  function card(r) {
    var li = el("li", "rev-item card");
    var head = el("div", "rev-head");
    var st = el("span", "rev-stars", starText(r.rating));
    st.setAttribute("role", "img"); st.setAttribute("aria-label", r.rating + " out of 5 stars");
    head.appendChild(st);
    head.appendChild(el("time", "rev-date", niceDate(r.at)));
    li.appendChild(head);
    var who = el("p", "rev-who");
    who.appendChild(el("strong", "", r.name || "Anonymous"));
    who.appendChild(document.createTextNode(" \u00b7 " + (r.role || "") + (SIZES[r.size] ? " \u00b7 " + SIZES[r.size] : "")));
    li.appendChild(who);
    var tags = labels(r);
    if (tags.length) {
      var tl = el("p", "rev-tags");
      tags.forEach(function (t) { tl.appendChild(el("span", "pill " + t[1], t[0])); });
      li.appendChild(tl);
    }
    [["liked", "What they liked"], ["better", "What could be better"]].forEach(function (f) {
      if (!r[f[0]]) return;
      li.appendChild(el("h3", "rev-h", f[1]));
      li.appendChild(el("p", "rev-text", r[f[0]]));
    });
    return li;
  }

  function draw() {
    var list = $("rev-items"); list.textContent = "";
    var shown = all.filter(function (r) { return filter === "all" || String(r.rating) === filter; });
    shown.forEach(function (r) { list.appendChild(card(r)); });
    var s = $("rev-showing");
    s.textContent = filter === "all" ? "Showing all " + all.length + " reviews, newest first."
      : "Showing " + shown.length + " of " + all.length + " reviews with " + filter + " star" + (filter === "1" ? "" : "s") + ".";
    s.hidden = false;
  }

  function summary() {
    var empty = all.length === 0;
    $("rev-empty").hidden = !empty;
    $("rev-summary").hidden = empty; $("rev-filters").hidden = empty;
    if (empty) { $("rev-showing").hidden = true; return; }
    var sum = 0, counts = [0, 0, 0, 0, 0, 0];
    all.forEach(function (r) { sum += r.rating; counts[r.rating]++; });
    var avg = sum / all.length;
    $("rev-avg").textContent = avg.toFixed(1);
    $("rev-avg-stars").textContent = starText(Math.round(avg));
    $("rev-count").textContent = "Average of " + all.length + (all.length === 1 ? " review" : " reviews");
    var bars = $("rev-bars"); bars.textContent = "";
    for (var n = 5; n >= 1; n--) {
      var li = el("li");
      li.appendChild(el("span", "bar-label", n + "\u2605"));
      var track = el("span", "bar-track"); var fill = el("span", "bar-fill");
      fill.style.width = Math.round(counts[n] / all.length * 100) + "%";
      track.appendChild(fill); li.appendChild(track);
      li.appendChild(el("span", "bar-count", String(counts[n])));
      li.setAttribute("aria-label", n + " stars: " + counts[n]);
      bars.appendChild(li);
    }
    draw();
  }

  document.querySelectorAll("#rev-filters .chip").forEach(function (b) {
    b.addEventListener("click", function () {
      filter = b.getAttribute("data-filter");
      document.querySelectorAll("#rev-filters .chip").forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      draw();
    });
  });

  fetch(api + "/reviews", { credentials: "omit", referrerPolicy: "no-referrer" }).then(function (r) {
    if (!r.ok) throw 0; return r.json();
  }).then(function (b) {
    all = (Array.isArray(b && b.reviews) ? b.reviews : []).filter(function (r) { return r && r.rating >= 1 && r.rating <= 5; })
      .sort(function (a, c) { return String(c.at).localeCompare(String(a.at)); });
    summary();
  }).catch(function () { summary(); });

  // ---- write a review ----
  var form = $("review-form");
  var msg = $("review-msg"), btn = $("review-submit");
  function say(t) { msg.textContent = t; msg.className = "trial-msg is-error"; msg.hidden = !t; }
  function pick(name) { var c = form.querySelector('input[name="' + name + '"]:checked'); return c ? c.value : ""; }
  $("r-anon").addEventListener("change", function () { $("r-name").disabled = this.checked; });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = form.elements;
    var data = {
      rating: parseInt(pick("rating"), 10), name: f.name.value.trim(), anonymous: f.anonymous.checked || !f.name.value.trim(),
      role: f.role.value.trim(), size: f.size.value, liked: f.liked.value.trim(), better: f.better.value.trim(),
      relation: pick("relation"), incentive: pick("incentive"), staff: f.staff.checked, email: f.email.value.trim(),
      used: f.used.checked, publish: f.used.checked
    };
    if (!data.rating) { say("Please choose 1 to 5 stars."); form.querySelector('input[name="rating"]').focus(); return; }
    if (!data.role) { say("Please tell us your role, for example DevOps engineer."); f.role.focus(); return; }
    if (!data.size) { say("Please choose your company size."); f.size.focus(); return; }
    if (!data.liked && !data.better) { say("Please tell us what you liked or what could be better."); f.liked.focus(); return; }
    if (!data.used) { say("Please tick the box to confirm you have used Nemukaba and agree to show your review."); f.used.focus(); return; }
    say(""); btn.disabled = true; btn.textContent = "Sending\u2026";
    fetch(form.getAttribute("data-api") + "/reviews", {
      method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(data),
      credentials: "omit", cache: "no-store", referrerPolicy: "no-referrer"
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (b) { return { status: r.status, body: b }; });
    }).then(function (res) {
      btn.disabled = false; btn.textContent = "Send my review";
      if (res.status === 202) { form.hidden = true; $("review-done").hidden = false; $("review-done").focus(); }
      else if (res.status === 400 && res.body && typeof res.body.error === "string") say(res.body.error.slice(0, 200));
      else if (res.status === 429) say("Too many reviews from this network. Please wait an hour.");
      else say("Something went wrong on our side. Please try again later, or email support@koolhippo.com.");
    }).catch(function () {
      btn.disabled = false; btn.textContent = "Send my review";
      say("We couldn't reach the reviews service. Please try again later, or email support@koolhippo.com.");
    });
  });
})();
