"""Device + browser check for koolhippo.com. Run before every merge (CI runs it on every pull request).

    python3 -m http.server 8811 &          # in the repo root
    python3 tools/device_check.py http://127.0.0.1:8811 [chromium firefox webkit]

For every page and screen it scrolls through like a person and fails on: sideways scroll, an image that
did not load, an image shown much bigger than its pixels (blurry), content left see-through, or any image
in a format locked-down office/government PCs may not show (only PNG, JPEG, SVG, ICO are allowed).
Lessons behind each check: see README.md "Every device" section.
"""
import glob, os, sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:8811"
ENGINES = sys.argv[2:] or ["chromium"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "*.html")) if not os.path.basename(p).startswith("google"))

# (name, css width, css height, pixel ratio)
SCREENS = [
    ("Galaxy Fold", 280, 653, 3), ("small phone", 320, 568, 2), ("Android", 360, 800, 3), ("iPhone SE", 375, 667, 2),
    ("iPhone", 390, 844, 3), ("Pixel", 412, 915, 2.6), ("iPhone Pro Max", 430, 932, 3),
    ("iPad", 768, 1024, 2), ("iPad Air", 820, 1180, 2), ("iPad Pro", 1024, 1366, 2), ("iPad sideways", 1180, 820, 2),
    ("MacBook", 1280, 800, 2), ("office laptop", 1366, 768, 1), ("MacBook Air", 1440, 900, 2), ("Windows 125%", 1536, 864, 1.25),
    ("1080p monitor", 1920, 1080, 1), ("1920x1200", 1920, 1200, 1), ("1080p at 200% zoom", 960, 540, 2),
    ("1440p monitor", 2560, 1440, 1), ("1440p at 150%", 1707, 960, 1.5), ("ultrawide 2560", 2560, 1080, 1),
    ("ultrawide 3440", 3440, 1440, 1), ("super-ultrawide", 5120, 1440, 1), ("4K at 150%", 2560, 1440, 1.5),
    ("4K TV", 3840, 2160, 1), ("5K", 5120, 2880, 1),
]
# Firefox and Safari engines: a spread of sizes (keeps CI fast)
SHORT = {"Android", "iPhone", "iPad", "office laptop", "1080p monitor", "1080p at 200% zoom", "ultrawide 3440", "4K TV"}
OK_TYPES = {"image/png", "image/jpeg", "image/svg+xml", "image/x-icon", "image/vnd.microsoft.icon"}

JS = """async () => {
  // Live, Netlify "pretty URLs" rewrites /about.html to /about in every link. Do the same here so CSS that
  // depends on a link's address behaves like the real site (2026-12-18: the phone menu was cut off live only).
  for (const a of document.querySelectorAll('a[href$=".html"]')) { const h = a.getAttribute('href'); if (h.startsWith('/')) a.setAttribute('href', h.slice(0, -5)); }
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const bad = [], H = () => document.documentElement.scrollHeight;
  const menu = document.querySelector('.site-header nav');
  if (menu && menu.scrollWidth > menu.clientWidth + 1) bad.push('top menu cut off: ' + menu.scrollWidth + 'px of links in ' + menu.clientWidth + 'px');
  const bar = document.querySelector('.site-header .bar');
  if (bar && bar.scrollWidth > bar.clientWidth + 1) bad.push('header too wide: ' + bar.scrollWidth + 'px in ' + bar.clientWidth + 'px');
  const seeThrough = e => { let o = 1; for (let x = e; x; x = x.parentElement) o *= parseFloat(getComputedStyle(x).opacity); return o; };
  const look = () => {
    for (const i of document.images) {
      const r = i.getBoundingClientRect();
      if (!(r.width > 0 && r.top >= 0 && r.bottom <= innerHeight)) continue;
      if (!i.complete || !i.naturalWidth) bad.push('image did not load: ' + i.getAttribute('src'));
      else if (seeThrough(i) < 0.9) bad.push('image see-through: ' + i.getAttribute('src'));
      else if (r.width > i.naturalWidth * 1.6) bad.push('image blurry: ' + i.currentSrc.split('/').pop() + ' ' + Math.round(r.width) + 'px > ' + i.naturalWidth);
    }
    for (const e of document.querySelectorAll('main h1, main h2, main h3, main p, main li, main .btn')) {
      const r = e.getBoundingClientRect();
      if (r.width > 0 && r.top >= 0 && r.bottom <= innerHeight && seeThrough(e) < 0.9) bad.push('text see-through: ' + e.textContent.trim().slice(0, 30));
    }
  };
  for (let y = 0; y < H(); y += innerHeight * 0.8) {
    scrollTo(0, y); await new Promise(r => setTimeout(r, 150));
    for (const i of document.images) { const r = i.getBoundingClientRect(); if (!i.complete && r.bottom > 0 && r.top < innerHeight) await new Promise(r => { i.addEventListener('load', r, {once: true}); i.addEventListener('error', r, {once: true}); setTimeout(r, 3000); }); }
    look();
  }
  scrollTo(0, H()); await new Promise(r => setTimeout(r, 300)); look();
  if (document.documentElement.scrollWidth > innerWidth + 1) bad.push('sideways scroll: page is ' + document.documentElement.scrollWidth + 'px wide on a ' + innerWidth + 'px screen');
  return [...new Set(bad)];
}"""

failures = 0
with sync_playwright() as pw:
    for engine in ENGINES:
        exe = os.environ.get("CHROME") if engine == "chromium" else None  # optional: use an installed Chrome
        browser = getattr(pw, engine).launch(executable_path=exe) if exe else getattr(pw, engine).launch()
        for name, w, h, dpr in SCREENS:
            if engine != "chromium" and name not in SHORT:
                continue
            opts = dict(viewport={"width": w, "height": h}, device_scale_factor=dpr)
            if engine != "firefox":
                opts.update(is_mobile=w < 800, has_touch=w < 1100)
            ctx = browser.new_context(**opts)
            page = ctx.new_page()
            types = []
            page.on("response", lambda r: types.append((r.headers.get("content-type", "").split(";")[0], r.url)) if "/img/" in r.url else None)
            for p in PAGES:
                problems = None
                for attempt in (1, 2):  # one retry: a slow test server is not a site problem
                    try:
                        page.goto(f"{BASE}/{p}", wait_until="domcontentloaded", timeout=60000)
                        try:
                            page.wait_for_load_state("load", timeout=15000)
                        except Exception:
                            pass  # lazy images may still be loading; the scroll check below waits for them
                        problems = page.evaluate(JS)
                        break
                    except Exception as e:
                        err = str(e).splitlines()[0]
                if problems is None:
                    problems = ["page did not open: " + err]
                problems += [f"image format {t} not allowed: {u}" for t, u in types if t and t not in OK_TYPES]
                types.clear()
                if problems:
                    failures += 1
                    print(f"FAIL {engine} {name} {w}x{h}@{dpr} {p}: " + "; ".join(problems[:5]), flush=True)
            ctx.close()
            print(f"ok   {engine} {name} {w}x{h}@{dpr}", flush=True)
        browser.close()
print(f"\n{failures} page/screen combinations with problems")
sys.exit(1 if failures else 0)
