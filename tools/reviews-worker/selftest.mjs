// Local check of the reviews worker with an in-memory KV. Run: node tools/reviews-worker/selftest.mjs (exits 1 on failure).
import worker from "./worker.js";
const kv = new Map();
const REVIEWS = { get: async (k) => kv.get(k) ?? null, put: async (k, v) => { kv.set(k, v); },
  list: async ({ prefix }) => ({ keys: [...kv.keys()].filter((k) => k.startsWith(prefix)).map((name) => ({ name })), list_complete: true }) };
const TOKEN = "t".repeat(40);
const env = { REVIEWS, ADMIN_TOKEN: TOKEN, ALLOWED_ORIGIN: "https://koolhippo.com" };
const call = (path, opt = {}) => worker.fetch(new Request("https://r.example" + path, { ...opt,
  headers: { "content-type": "application/json", origin: "https://koolhippo.com", "cf-connecting-ip": opt.ip || "1.1.1.1", ...(opt.headers || {}) } }), env);
const post = (b, ip) => call("/reviews", { method: "POST", body: JSON.stringify(b), ip });
const admin = (path, b) => call(path, { method: b ? "POST" : "GET", body: b && JSON.stringify(b), headers: { authorization: "Bearer " + TOKEN } });
let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log("FAIL", m); } else console.log("ok  ", m); };

const good = { name: "Sam <b>", role: "DevOps engineer", size: "11-50", rating: 2, liked: "Evidence links", better: "Setup was slow", used: true, publish: true, relation: "tester", incentive: "free_license", email: "sam@acme.example" };
ok((await post({ ...good, used: false })).status === 400, "refuses without the 'I used it' tick");
ok((await post({ ...good, publish: false })).status === 400, "refuses without the 'show publicly' tick");
ok((await post({ ...good, rating: 6 })).status === 400, "refuses a 6-star rating");
ok((await post(good)).status === 202, "accepts a real review (pending)");
ok((await (await call("/reviews")).json()).reviews.length === 0, "pending review is not public");
ok((await call("/admin/reviews", { headers: { authorization: "Bearer nope" } })).status === 401, "admin needs the token");
const all = (await (await admin("/admin/reviews")).json()).reviews;
ok(all.length === 1 && all[0].status === "pending" && all[0].name === "Sam b", "admin sees it pending, angle brackets removed");
const id = all[0].id;
ok((await admin("/admin/reviews/" + id, { action: "hide", reason: "negative" })).status === 400, "can't hide a review for being negative");
ok((await admin("/admin/reviews/" + id, { action: "approve" })).status === 200, "owner approves");
const pub = (await (await call("/reviews")).json()).reviews;
ok(pub.length === 1 && pub[0].rating === 2 && !("email" in pub[0]) && pub[0].relation === "tester" && pub[0].incentive === "free_license", "approved low rating is public, labels kept, email private");
ok((await post({ ...good, anonymous: true, rating: 5 })).status === 202, "anonymous review accepted");
const anon = (await (await admin("/admin/reviews")).json()).reviews.find((r) => r.rating === 5);
ok(anon.name === "", "anonymous review stores no name");
ok((await admin("/admin/reviews/" + anon.id, { action: "hide", reason: "spam" })).status === 200, "owner can hide spam");
let limited = 0; for (let i = 0; i < 7; i++) if ((await post(good, "9.9.9.9")).status === 429) limited++;
ok(limited === 2, "5 reviews an hour per network");
process.exit(fails ? 1 : 0);
