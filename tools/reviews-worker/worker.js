// NEMUKABA reviews service for koolhippo.com/nemukaba/reviews (KoolHippo LLC). NOT LIVE: deploy only with the owner's OK.
//
// Rules (owner, 2026-12-18; US FTC rule on consumer reviews, 16 CFR Part 465):
// - Real reviews only. Every review waits for the owner's approval before it is shown.
// - The owner may hide spam, abuse, private data, fake reviews or undisclosed staff/family reviews, but NEVER a review
//   because it is negative. Hiding needs one of HIDE_REASONS; there is no "negative" reason, and every decision is kept.
// - Early tester / pilot reviews are labelled, and so is a free license or payment.
//
// Cloudflare Worker bindings:
//   REVIEWS          KV namespace: "r:<id>" -> review record, "rl:<ip>:<hour>" -> tries
//   ADMIN_TOKEN      secret, 32+ chars: owner only, for /admin/*
//   ALLOWED_ORIGIN   https://koolhippo.com
//
// POST /reviews                 form -> 202 {ok:true} (pending) | 400 {error} | 429
// GET  /reviews                 -> {reviews:[approved, newest first, no emails]}
// GET  /admin/reviews           (Bearer) -> {reviews:[all, newest first]}
// POST /admin/reviews/<id>      (Bearer) {action:"approve"} | {action:"hide", reason} -> {review}

export const ROLES_MAX = 80;
export const SIZES = ["1-10", "11-50", "51-200", "201-1000", "1001-5000", "5000+"];
export const RELATIONS = ["customer", "trial", "tester", "pilot"];   // tester + pilot show the "Early tester" label
export const INCENTIVES = ["none", "free_license", "paid"];
export const HIDE_REASONS = ["spam", "abuse", "private_data", "not_a_real_user", "undisclosed_staff_or_family", "duplicate"];
const enc = new TextEncoder();

const clean = (s, n) => String(s ?? "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f<>]/g, " ").replace(/[ \t]+/g, " ")
  .replace(/\n{3,}/g, "\n\n").trim().slice(0, n);
const okEmail = (e) => /^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,24}$/i.test(e);

function json(body, status, origin, extra = {}) {
  const h = { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "x-content-type-options": "nosniff", ...extra };
  if (origin) { h["access-control-allow-origin"] = origin; h["vary"] = "Origin"; }
  return new Response(JSON.stringify(body), { status, headers: h });
}

async function safeEqual(a, b) {
  const [x, y] = await Promise.all([crypto.subtle.digest("SHA-256", enc.encode(a)), crypto.subtle.digest("SHA-256", enc.encode(b))]);
  const p = new Uint8Array(x), q = new Uint8Array(y);
  let d = 0; for (let i = 0; i < p.length; i++) d |= p[i] ^ q[i];
  return d === 0;
}

// What the public sees: never the private email, never the owner's notes.
export function publicView(r) {
  return { id: r.id, at: r.at, name: r.name || "Anonymous", role: r.role, size: r.size, rating: r.rating, liked: r.liked,
    better: r.better, relation: r.relation, incentive: r.incentive, staff: r.staff };
}

export function readForm(body) {
  if (body.used !== true) throw new Error("Please confirm that you have used Nemukaba.");
  if (body.publish !== true) throw new Error("Please agree that your review can be shown publicly.");
  const rating = Number(body.rating);
  if (!Number.isInteger(rating) || rating < 1 || rating > 5) throw new Error("Please choose 1 to 5 stars.");
  const role = clean(body.role, ROLES_MAX);
  if (!role) throw new Error("Please tell us your role, for example DevOps engineer.");
  const size = SIZES.includes(body.size) ? body.size : "";
  if (!size) throw new Error("Please choose your company size.");
  const liked = clean(body.liked, 1500), better = clean(body.better, 1500);
  if (!liked && !better) throw new Error("Please tell us what you liked or what could be better.");
  const email = clean(body.email, 254);
  if (email && !okEmail(email)) throw new Error("That email address doesn't look right. You can also leave it empty.");
  return {
    name: body.anonymous === true ? "" : clean(body.name, 60),
    role, size, rating, liked, better, email,
    relation: RELATIONS.includes(body.relation) ? body.relation : "customer",
    incentive: INCENTIVES.includes(body.incentive) ? body.incentive : "none",
    staff: body.staff === true,
  };
}

async function list(env) {
  const out = [];
  let cursor;
  do {
    const page = await env.REVIEWS.list({ prefix: "r:", cursor, limit: 1000 });
    for (const k of page.keys) { const v = await env.REVIEWS.get(k.name); if (v) out.push(JSON.parse(v)); }
    cursor = page.list_complete === false ? page.cursor : undefined;
  } while (cursor);
  return out.sort((a, b) => String(b.at).localeCompare(String(a.at)));
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const origin = request.headers.get("origin") === env.ALLOWED_ORIGIN ? env.ALLOWED_ORIGIN : "";
    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: origin ? { "access-control-allow-origin": origin,
        "access-control-allow-methods": "GET, POST", "access-control-allow-headers": "content-type, authorization",
        "access-control-max-age": "600", "vary": "Origin" } : {} });
    }

    if (url.pathname.startsWith("/admin/")) {
      const auth = (request.headers.get("authorization") || "").replace(/^Bearer /, "");
      if (!env.ADMIN_TOKEN || env.ADMIN_TOKEN.length < 32 || !(await safeEqual(auth, env.ADMIN_TOKEN))) return json({ error: "Not allowed." }, 401, origin);
      if (url.pathname === "/admin/reviews" && request.method === "GET") return json({ reviews: await list(env) }, 200, origin);
      const m = url.pathname.match(/^\/admin\/reviews\/(RV-[0-9A-F]{10})$/);
      if (m && request.method === "POST") {
        const raw = await env.REVIEWS.get("r:" + m[1]);
        if (!raw) return json({ error: "No such review." }, 404, origin);
        let body; try { body = JSON.parse(await request.text()); } catch { return json({ error: "Bad request." }, 400, origin); }
        const r = JSON.parse(raw);
        if (body.action === "approve") { r.status = "approved"; r.hideReason = ""; }
        else if (body.action === "hide") {
          // There is deliberately no "negative" or "low rating" reason: a review can't be hidden for being critical.
          if (!HIDE_REASONS.includes(body.reason)) return json({ error: "Pick a reason: " + HIDE_REASONS.join(", ") + "." }, 400, origin);
          r.status = "hidden"; r.hideReason = body.reason;
        } else return json({ error: "Unknown action." }, 400, origin);
        r.decidedAt = new Date().toISOString();
        (r.history ||= []).push({ at: r.decidedAt, status: r.status, reason: r.hideReason || "" });
        await env.REVIEWS.put("r:" + r.id, JSON.stringify(r));
        return json({ review: r }, 200, origin);
      }
      return json({ error: "Not found." }, 404, origin);
    }

    if (url.pathname === "/reviews" && request.method === "GET") {
      const shown = (await list(env)).filter((r) => r.status === "approved").map(publicView);
      return json({ reviews: shown }, 200, origin, { "cache-control": "public, max-age=60" });
    }

    if (url.pathname === "/reviews" && request.method === "POST") {
      const ip = request.headers.get("cf-connecting-ip") || "unknown";
      const rk = "rl:" + ip + ":" + new Date().toISOString().slice(0, 13);
      const tries = parseInt((await env.REVIEWS.get(rk)) || "0", 10);
      if (tries >= 5) return json({ error: "Too many reviews from this network. Please wait an hour." }, 429, origin);
      await env.REVIEWS.put(rk, String(tries + 1), { expirationTtl: 3700 });
      const text = await request.text();
      if (text.length > 8192) return json({ error: "That review is too long." }, 413, origin);
      let form; try { form = readForm(JSON.parse(text)); } catch (e) { return json({ error: e instanceof SyntaxError ? "Please fill in the form again." : e.message }, 400, origin); }
      const id = "RV-" + [...crypto.getRandomValues(new Uint8Array(5))].map((b) => b.toString(16).padStart(2, "0")).join("").toUpperCase();
      const at = new Date().toISOString();
      await env.REVIEWS.put("r:" + id, JSON.stringify({ id, at, status: "pending", ...form, history: [{ at, status: "pending" }] }));
      return json({ ok: true }, 202, origin);
    }
    return json({ error: "Not found." }, 404, origin);
  },
};
