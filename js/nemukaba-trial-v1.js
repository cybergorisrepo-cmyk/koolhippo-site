// Nemukaba free trial key form (koolhippo.com/nemukaba/trial). KoolHippo LLC.
// Sends the form to the trial signing service and shows the key. No cookies, no trackers, nothing saved in the browser.
(function () {
  "use strict";
  var form = document.getElementById("trial-form");
  if (!form) return;
  var api = form.getAttribute("data-api");
  var msg = document.getElementById("trial-msg");
  var btn = document.getElementById("trial-submit");
  var done = document.getElementById("trial-done");
  var used = document.getElementById("trial-used");
  var CODE = /^NKT1\.[A-Za-z0-9_-]{22,}$/;

  function show(text) {
    msg.textContent = text;
    msg.className = "trial-msg is-error";
    msg.hidden = !text;
  }
  function bad(el, text) {
    el.setAttribute("aria-invalid", "true");
    show(text);
    el.focus();
    return false;
  }
  function check() {
    var f = form.elements;
    ["email", "company", "code"].forEach(function (n) { f[n].removeAttribute("aria-invalid"); });
    var email = f.email.value.trim(), company = f.company.value.trim(), code = f.code.value.replace(/\s+/g, "");
    if (!/^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,24}$/i.test(email)) return bad(f.email, "Please enter your work email address.");
    if (!company) return bad(f.company, "Please enter your company name.");
    if (!code) return bad(f.code, "Please paste the trial code from Nemukaba (Settings > Plan).");
    if (!CODE.test(code)) return bad(f.code, "That doesn't look like a Nemukaba trial code. Copy it again from Settings > Plan. It starts with NKT1.");
    if (!f.agree.checked) { f.agree.focus(); show("Please tick the box to agree to the trial terms."); return false; }
    return { email: email, company: company, code: code, agree: true };
  }
  function busy(on) {
    btn.disabled = on;
    btn.textContent = on ? "Making your key\u2026" : "Get my free trial key";
    form.setAttribute("aria-busy", on ? "true" : "false");
  }
  function niceDate(iso) {
    var d = new Date(iso + "T12:00:00Z");
    if (isNaN(d)) return iso;
    return d.toLocaleDateString("en-US", { month: "long", day: "numeric", year: "numeric", timeZone: "UTC" });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var data = check();
    if (!data) return;
    show("");
    busy(true);
    fetch(api + "/trial", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(data),
      credentials: "omit",
      cache: "no-store",
      referrerPolicy: "no-referrer"
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (b) { return { status: r.status, body: b }; });
    }).then(function (res) {
      busy(false);
      var b = res.body || {};
      if (res.status === 200 && typeof b.key === "string") {
        document.getElementById("trial-key").value = b.key;
        document.getElementById("trial-expires").textContent = niceDate(String(b.expires || ""));
        document.getElementById("trial-email").textContent = data.email;
        // Only promise an email when the service says it sent one.
        document.getElementById("trial-mailed").hidden = b.emailed === false;
        form.hidden = true;
        done.hidden = false;
        done.focus();
      } else if (res.status === 409) {
        form.hidden = true;
        used.hidden = false;
        used.focus();
      } else if (res.status === 429) {
        show("Too many tries from this network. Please wait an hour and try again, or email support@koolhippo.com.");
      } else if (res.status === 400 && typeof b.error === "string") {
        show(b.error.slice(0, 200));
      } else {
        show("Something went wrong on our side. Please try again in a few minutes, or email support@koolhippo.com.");
      }
    }).catch(function () {
      busy(false);
      show("We couldn't reach the trial service. Check your connection and try again, or email support@koolhippo.com with your trial code.");
    });
  });

  document.getElementById("trial-copy").addEventListener("click", function () {
    var box = document.getElementById("trial-key"), b = this;
    function ok() { b.textContent = "Copied"; setTimeout(function () { b.textContent = "Copy key"; }, 2000); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(box.value).then(ok, function () { box.select(); });
    } else {
      box.select();
      try { if (document.execCommand("copy")) ok(); } catch (err) { /* the key stays selected to copy by hand */ }
    }
  });
})();
