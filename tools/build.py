#!/usr/bin/env python3
"""Builds the static koolhippo.com site into the given output folder."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])
CONTACT = "koolhippollc@gmail.com"
UPDATED = "December 11, 2026"
TERMS_UPDATED = "December 12, 2026"
PRIVACY_UPDATED = "December 12, 2026"

LOGO = """<svg class="logo" viewBox="0 0 64 64" aria-hidden="true">
<circle cx="17" cy="17" r="5.5" fill="#7c6cf0"/><circle cx="47" cy="17" r="5.5" fill="#7c6cf0"/>
<circle cx="17" cy="17" r="2.5" fill="#f7a8c4"/><circle cx="47" cy="17" r="2.5" fill="#f7a8c4"/>
<ellipse cx="32" cy="34" rx="22" ry="20" fill="#9b8cff"/>
<ellipse cx="32" cy="45" rx="20" ry="12" fill="#c9c0ff"/>
<circle cx="25" cy="30" r="3" fill="#1e1a3a"/><circle cx="39" cy="30" r="3" fill="#1e1a3a"/>
<circle cx="26" cy="29" r="1" fill="#fff"/><circle cx="40" cy="29" r="1" fill="#fff"/>
<ellipse cx="27" cy="44" rx="2" ry="2.6" fill="#6a5ad8"/><ellipse cx="37" cy="44" rx="2" ry="2.6" fill="#6a5ad8"/>
<ellipse cx="17" cy="38" rx="3.5" ry="2" fill="#f7a8c4" opacity=".8"/><ellipse cx="47" cy="38" rx="3.5" ry="2" fill="#f7a8c4" opacity=".8"/>
</svg>"""





NAV = [("index.html", "Home"), ("about.html", "About"), ("apps.html", "Apps"),
       ("contact.html", "Contact"), ("privacy.html", "Privacy"), ("terms.html", "Terms")]

import hashlib as _h, pathlib as _p, json as _json
CSS_VER = _h.sha256((_p.Path(__file__).parent / "style.css").read_bytes()).hexdigest()[:10]
SITE = "https://koolhippo.com"
INDEXNOW_KEY = "7c1e9b4a2f6d48e3a05b91c7d2e4f8a6"
OG_IMAGE = SITE + "/img/og-koolhippo-v1.png"
# Netlify "pretty URLs" serves /about.html as /about, so search engines get the short address.
def clean_url(fname):
    return SITE + "/" + ("" if fname == "index.html" else fname[:-5])


def ld(data):
    """JSON-LD block (data only, never run by the browser, so the strict CSP is unaffected)."""
    text = _json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'\n<script type="application/ld+json">{text}</script>'


ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "KoolHippo LLC", "url": SITE + "/",
       "logo": SITE + "/apple-touch-icon.png", "email": CONTACT,
       "founder": {"@type": "Person", "name": "Wesly Goris"},
       "address": {"@type": "PostalAddress", "addressRegion": "AL", "addressCountry": "US"},
       "description": "Independent Alabama software company making cute, simple apps for artists, creators and players."}


def page(fname, title, desc, body, extra_ld=None, nav_current=None):
    nav_current = nav_current or fname
    links = "".join(
        f'<a href="/{"" if f == "index.html" else f}"{" aria-current=\"page\"" if f == nav_current else ""}>{n}</a>'
        for f, n in NAV)
    NOINDEX = '\n<meta name="robots" content="noindex">' if fname == "404.html" else ""
    full_title = "KoolHippo LLC | Cute, simple apps from Alabama" if fname == "index.html" else f"{title} | KoolHippo LLC"
    canon = "" if fname == "404.html" else f'\n<link rel="canonical" href="{clean_url(fname)}">'
    graph = [ORG]
    if fname == "index.html":
        graph.append({"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "KoolHippo",
                      "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-US"})
    graph += extra_ld or []
    jsonld = "" if fname == "404.html" else ld({"@context": "https://schema.org", "@graph": graph})
    foot_apps = "".join(f'<a href="/{a["id"]}.html">{a["name"]}</a>' for a in APPS)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self' data:; font-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{full_title}</title>
<meta name="description" content="{desc}">{canon}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#ffffff">{NOINDEX}
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={CSS_VER}">
<meta property="og:site_name" content="KoolHippo LLC">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{clean_url(fname)}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="KoolHippo LLC hippo logo with the app icons for Kurotone, Kiramote, Pochipad, Mochikaba, Otonikki and Kirikaba">
<meta name="twitter:card" content="summary_large_image">{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="/">{LOGO}<span>KoolHippo <small>LLC</small></span></a>
    <nav aria-label="Main">{links}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-cols">
      <div><h2 class="foot-h">Apps</h2><div class="foot-apps">{foot_apps}</div></div>
      <div><h2 class="foot-h">Company</h2><a href="/about.html">About KoolHippo</a><a href="/contact.html">Contact &amp; support</a><a href="/contact.html#accessibility">Accessibility</a></div>
      <div><h2 class="foot-h">Legal</h2><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Use</a></div>
    </div>
    <div class="foot-base">
      <span>&copy; 2026 KoolHippo LLC. All rights reserved.</span>
      <span>An Alabama limited liability company &middot; United States</span>
    </div>
    <p class="tm">Kurotone, Kiramote, Pochipad, Mochikaba, Otonikki, Kirikaba and KoolHippo are trademarks of KoolHippo LLC. Steam is a trademark of Valve Corporation. Android is a trademark of Google LLC. Windows is a trademark of the Microsoft group of companies. These platform names are used only to describe where our apps are planned to be available; KoolHippo LLC is not affiliated with or endorsed by these companies. App screenshots are of our own software in development and may change.</p>
  </div>
</footer>
</body>
</html>
"""
    (OUT / fname).write_text(html, encoding="utf-8")


# The public line-up. Internal tools (Hondana, Tax Desk, StockThumbs) are never listed here.
APPS = [
    dict(id="kurotone", name="Kurotone", jp="黒トーン", plats=["Steam (PC)", "Android"], status="Coming soon",
         line="Turn sketches and photos into manga-style art.",
         short="A manga-style art studio for clean ink lines, screentone and cel shading, with drawing practice built in.",
         cat="DesignApplication", os="Windows, Android",
         feats=["16 line-art styles, including clean anime lines, bold manga ink, screentone, cel shading and speed or focus lines.",
                "Practice mode with a side-by-side guide, timer and accuracy score.",
                "Gesture drawing sessions using your own reference folders.",
                "Pen pressure and eraser support, and export to PNG, PSD and SVG."]),
    dict(id="kiramote", name="Kiramote", jp="キラモテ", plats=["Steam (PC)"], status="Coming soon",
         line="Your art. Now it sparkles.",
         short="A sparkly emote maker for streamers and artists. Clean up, animate and export your own art.",
         cat="MultimediaApplication", os="Windows",
         feats=["Remove backgrounds, touch up edges and add a sticker outline or shadow.",
                "Animate with ready-made presets or your own keyframes.",
                "Export every size popular chat platforms ask for, checked against their file limits.",
                "Designed to work offline. Your art stays on your computer unless you export or share it."]),
    dict(id="pochipad", name="Pochipad", jp="ポチパッド", plats=["Steam (Windows)"], status="Coming soon",
         line="Your couch. Your PC. One controller.",
         short="Drive your Windows desktop with a gamepad, plus borderless and window tools for games.",
         cat="UtilitiesApplication", os="Windows",
         feats=["Move the mouse, click, scroll and type with a controller.",
                "Window tools for games: borderless windows, ultrawide centering and cursor lock.",
                "Designed to pause itself while full-screen games and anti-cheat software run.",
                "Designed to need no drivers and no admin rights."]),
    dict(id="mochikaba", name="Mochikaba", jp="モチカバ", plats=["Steam (Windows)"], status="Coming soon",
         line="A tiny hippo friend for your desktop.",
         short="A cozy desktop pet. Feed it watermelon, play mini-games and keep each other company while you work.",
         cat="GameApplication", os="Windows",
         feats=["A cute hippo that lives on your desktop, plus a cat and a dog to choose from at the start.",
                "More animal friends, outfits and achievements unlocked by playing, never by paying or by random draws.",
                "A gentle focus timer, a melon garden and the Melon Catch mini-game.",
                "Designed to stay light on your PC and to hide while you play full-screen games."]),
    dict(id="otonikki", name="Otonikki", jp="おとにっき", plats=["Steam (PC)"], status="Coming soon",
         line="Your music. Your year. Your diary.",
         short="A cute music player for the songs you own, with listening stats and a song diary.",
         cat="MultimediaApplication", os="Windows",
         feats=["Plays the music files already on your computer. No account and no streaming needed.",
                "Listening stats: top songs, artists and hours, plus a yearly recap card you can share.",
                "A song diary for the moments behind the music, with cute stickers and buddy characters.",
                "Your listening history stays on your device."]),
    dict(id="kirikaba", name="Kirikaba", jp="キリカバ", plats=["Steam (Windows)"], status="In development",
         line="Edit videos faster, with optional AI help.",
         short="A friendly video editor for creators, with captions and an optional AI assistant you can switch off.",
         cat="MultimediaApplication", os="Windows",
         feats=["A simple timeline for cutting clips, music and titles.",
                "Captions made on your own computer, plus audio and color touch-ups.",
                "An optional AI assistant that suggests cuts, hooks and titles. You approve every change, and the editor works fully with AI turned off.",
                "Export settings for popular video and social platforms."]),
]
APP = {a["id"]: a for a in APPS}


def icon(app_id, size, alt="", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/img/apps/{app_id}-v2-256.webp" srcset="/img/apps/{app_id}-v2-512.webp 2x" '
            f'width="{size}" height="{size}" alt="{alt}" loading="lazy" decoding="async">')


def tags(a):
    st = "dev" if a["status"] == "In development" else "soon"
    return (f'<p class="tags"><span class="pill {st}">{a["status"]}</span>'
            + "".join(f'<span class="pill">{p}</span>' for p in a["plats"]) + "</p>")


def app_grid():
    out = []
    for a in APPS:
        out.append(f"""<li><article class="app-card">
  {icon(a['id'], 72)}
  <h3><a class="stretch" href="/{a['id']}.html">{a['name']}</a> <span class="jp" lang="ja">{a['jp']}</span></h3>
  {tags(a)}
  <p>{a['short']}</p>
  <span class="more" aria-hidden="true">Learn more</span>
</article></li>""")
    return "\n".join(out)


def next_card(a, theme):
    feats = "".join(f"<li>{f}</li>" for f in a["feats"][:3])
    return f"""<article class="next {theme}">
  {icon(a['id'], 72)}
  <h3>{a['name']} <span class="jp" lang="ja">{a['jp']}</span></h3>
  <p class="line">{a['line']}</p>
  {tags(a)}
  <ul>{feats}</ul>
  <p><a href="/{a['id']}.html">Learn more<span class="sr"> about {a['name']}</span> &#8250;</a></p>
</article>"""


def software_ld():
    return [{"@type": "SoftwareApplication", "@id": f"{SITE}/{a['id']}#app", "name": a["name"],
             "alternateName": a["jp"], "description": a["short"], "applicationCategory": a["cat"],
             "operatingSystem": a["os"], "url": f"{SITE}/{a['id']}",
             "image": f"{SITE}/img/apps/{a['id']}-v2-512.webp",
             "publisher": {"@id": SITE + "/#org"}, "author": {"@id": SITE + "/#org"}} for a in APPS]


# ---------- one page per app (each app can rank for its own name and topic) ----------
LONG = {
    "kurotone": dict(
        title="Kurotone: manga art studio and drawing practice",
        desc="Kurotone by KoolHippo LLC turns sketches and photos into manga-style ink lines, screentone and cel shading, with gesture drawing and practice tools. Coming soon to Steam and Android.",
        about=["Kurotone is a manga and anime art studio for people who love black-and-white comic art. Open a sketch, a photo or your own reference, and Kurotone turns it into clean line art, screentone shading, cel shading or dramatic speed and focus lines in one click.",
               "It is also a place to get better at drawing. Kurotone is planned to include timed gesture drawing sessions with your own reference folders, side-by-side practice with a guide, and an accuracy score, so you can see your progress over time."],
        who="Manga and comic artists, anime fans, art students and anyone who wants to practice drawing.",
        shots=[("/img/kurotone-styles.webp", 956, 672, "Four Kurotone styles applied to the same still life: screentone, cel shading, focus lines and clean anime lines", "shot-styles"),
               ("/img/kurotone-gesture-v2.webp", 1280, 504, "Kurotone gesture drawing session with a timer, a reference picture and a drawing canvas", "")]),
    "kiramote": dict(
        title="Kiramote: emote maker for streamers and artists",
        desc="Kiramote by KoolHippo LLC is an emote maker for streamers and artists: remove backgrounds, add sticker outlines, animate emotes and export every chat size. Works offline. Coming soon to Steam.",
        about=["Kiramote helps streamers and artists turn their own art into chat emotes and badges that sparkle. Clean up the background, touch up edges, add a sticker outline or shadow, and preview the result on dark and light chat themes before you export.",
               "Animated emotes are made with ready-made presets or a simple keyframe editor. Kiramote is designed to export every size popular streaming and chat platforms ask for, checked against their file limits, and to work offline so your art stays on your computer."],
        who="Streamers, VTubers, community managers and artists who make emotes for others.",
        shots=[("/img/kiramote-editor.webp", 1280, 800, "Kiramote editor cleaning up a cute cat emote with live dark and light chat previews", "")]),
    "pochipad": dict(
        title="Pochipad: control your Windows PC with a gamepad",
        desc="Pochipad by KoolHippo LLC lets you use a game controller as a mouse and keyboard on Windows, plus borderless window, ultrawide centering and cursor lock tools for games. Coming soon to Steam.",
        about=["Pochipad turns a game controller into a comfortable way to use your Windows desktop from the couch. Move the pointer, click, scroll and type with a gamepad, without reaching for the mouse.",
               "For PC gamers it adds window tools: make games borderless, center them on ultrawide monitors and lock the cursor to the game window. It is designed to step aside while full-screen games and anti-cheat software run, and to need no drivers and no admin rights."],
        who="Couch and living-room PC users, ultrawide monitor owners and PC gamers.",
        shots=[]),
    "mochikaba": dict(
        title="Mochikaba: cute hippo desktop pet for Windows",
        desc="Mochikaba by KoolHippo LLC is a cozy desktop pet for Windows: a tiny hippo friend with mini-games, a focus timer and animal friends you unlock by playing, never by paying. Coming soon to Steam.",
        about=["Mochikaba is a tiny hippo who lives on your desktop and keeps you company while you work or play. Feed it watermelon, play the Melon Catch mini-game, grow a melon garden and dress it up in outfits.",
               "More animal friends join as you play. Nothing is sold in random draws and nothing is locked behind payments. A gentle focus timer helps you work in short sessions, and Mochikaba is designed to stay light on your PC and hide during full-screen games."],
        who="Anyone who wants a cute, calm companion on their desktop, and people who like focus timers.",
        shots=[]),
    "otonikki": dict(
        title="Otonikki: cute music player with listening stats",
        desc="Otonikki by KoolHippo LLC is a cute offline music player for the songs you own, with listening stats, a yearly recap card and a song diary with stickers. Coming soon to Steam.",
        about=["Otonikki plays the music files already on your computer, with no account and no streaming subscription. It keeps track of what you listen to, so you can see your top songs, artists and listening hours, and make a yearly recap card to share.",
               "The song diary lets you write down the moments behind the music, decorated with cute stickers and buddy characters. Your listening history stays on your device."],
        who="People with their own music collections who want stats and memories without streaming.",
        shots=[]),
    "kirikaba": dict(
        title="Kirikaba: easy video editor with optional AI help",
        desc="Kirikaba by KoolHippo LLC is a friendly video editor for creators with local captions, audio and color tools, and an optional AI assistant you can switch off. In development for Steam.",
        about=["Kirikaba is a video editor for creators who want to finish videos faster. Cut clips on a simple timeline, add music and titles, make captions on your own computer, and touch up audio and color.",
               "An optional AI assistant can suggest cuts, hooks and titles. You approve every change, and the editor works fully with AI turned off. Kirikaba is planned to include export settings for popular video and social platforms."],
        who="YouTubers, short-video creators, small businesses and anyone editing their own videos.",
        shots=[]),
}

APP_FAQ = [
    ("When will {name} be released?", "{name} is in development. We have not announced a release date yet. The store link will appear on this page when it launches."),
    ("How much will {name} cost?", "We have not announced a price yet. Pricing will be shown on the store page before you can buy."),
    ("Which platforms will {name} support?", "{name} is planned for {plats}. Platforms may change before release."),
    ("Who makes {name}?", "{name} is made and published by KoolHippo LLC, an independent software company in Alabama, United States."),
]

SITE_FAQ = [
    ("What is KoolHippo LLC?", "KoolHippo LLC is a small, independent software company in Alabama, United States, founded by Wesly Goris. We make cute, simple apps for artists, creators and players."),
    ("What apps does KoolHippo make?", "Kurotone (manga-style art and drawing practice), Kiramote (emote maker), Pochipad (gamepad desktop control), Mochikaba (hippo desktop pet), Otonikki (music player with listening stats) and Kirikaba (video editor with optional AI help)."),
    ("Can I buy KoolHippo apps yet?", "Not yet. All of our apps are in development. Store links will appear on each app's page when it launches, starting with Steam."),
    ("Do KoolHippo apps collect my data?", "Our apps are designed to keep your files on your device. They have no ads and we do not sell personal data. See our Privacy Policy for details."),
    ("Do KoolHippo apps use AI?", "Some apps may offer optional AI features, such as Kirikaba's editing assistant. They are off unless you turn them on, and we disclose AI use on each store page."),
    ("How do I contact KoolHippo?", "Email koolhippollc@gmail.com. We answer support, business and press questions ourselves."),
]


def faq_html(items, hid):
    rows = "".join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f'<section class="faq" aria-labelledby="{hid}"><h2 id="{hid}">Questions and answers</h2>{rows}</section>'


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def app_pages():
    for i, a in enumerate(APPS):
        L = LONG[a["id"]]
        plats = " and ".join(a["plats"])
        faqs = [(q.format(name=a["name"]), ans.format(name=a["name"], plats=plats)) for q, ans in APP_FAQ]
        feats = "".join(f"<li>{f}</li>" for f in a["feats"])
        about = "".join(f"<p>{t}</p>" for t in L["about"])
        shots = "".join(f'  <figure class="shot {c}"><img src="{src}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}"></figure>'
                        + "\n" for src, w, h, alt, c in L["shots"])
        others = "".join(f'<li><a href="/{o["id"]}.html">{icon(o["id"], 40)}<span>{o["name"]}</span></a></li>' for o in APPS if o is not a)
        ld_app = software_ld()[i]
        ld_app["description"] = L["desc"]
        crumbs = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Apps", "item": SITE + "/apps"},
            {"@type": "ListItem", "position": 3, "name": a["name"], "item": f"{SITE}/{a['id']}"}]}
        page(f"{a['id']}.html", L["title"], L["desc"], f"""<section class="wrap app-page">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/apps.html">Apps</a> <span aria-hidden="true">/</span> <span aria-current="page">{a['name']}</span></nav>
  <header class="app-hero">
    {icon(a['id'], 128).replace(' loading="lazy"', ' fetchpriority="high"')}
    <div>
      <h1>{a['name']} <span class="jp" lang="ja">{a['jp']}</span></h1>
      <p class="tagline">{a['line']}</p>
      {tags(a)}
    </div>
  </header>
  <div class="app-body">
    {about}
    <p><strong>Made for:</strong> {L['who']}</p>
    <h2>Planned features</h2>
    <ul class="ticks">{feats}</ul>
  </div>
{shots}  {faq_html(faqs, 'faq-h')}
  <h2 class="more-h">More from KoolHippo</h2>
  <ul class="more-apps">{others}</ul>
  <p class="note">{a['name']} is in development and not on sale yet. Names, features and platforms may change before release. {a['name']} is a trademark of KoolHippo LLC.</p>
</section>""", extra_ld=[ld_app, crumbs, faq_ld(faqs)], nav_current="apps.html")



def build():
    OUT.mkdir(parents=True, exist_ok=True)
    icon_row = "".join(f'<li><a href="/{a["id"]}.html">{icon(a["id"], 72, a["name"])}</a></li>' for a in APPS)
    k = APP

    page("index.html", "Home",
         "KoolHippo LLC is an independent Alabama software studio making cute, simple apps for artists, creators and players: Kurotone, Kiramote, Pochipad, Mochikaba, Otonikki and Kirikaba.",
         f"""<section class="hero">
  <div class="wrap center">
    <div class="hero-art" aria-hidden="true">{LOGO}</div>
    <h1>Small apps.<br><span class="grad">Big smiles.</span></h1>
    <p class="lead">KoolHippo LLC makes cute, simple software for artists, creators and players.</p>
    <p class="cta"><a class="btn" href="#lineup">Meet the apps</a><a class="btn ghost" href="/about.html">About us</a></p>
    <nav aria-label="Our apps"><ul class="icon-row">{icon_row}</ul></nav>
    <p class="icon-row-note">Six apps on the way. All in development.</p>
  </div>
</section>

<section class="lineup" id="lineup" aria-labelledby="lineup-h">
  <div class="wrap wide">
    <div class="section-head">
      <p class="eyebrow">The line-up</p>
      <h2 id="lineup-h">Made for making things.</h2>
      <p>Drawing, streaming, listening, editing and a little bit of play. Every app is in development and not on sale yet.</p>
    </div>
    <ul class="app-grid">
{app_grid()}
    </ul>
  </div>
</section>

<section class="tile dark reveal" id="kurotone">
  <div class="wrap split">
    <div class="split-text">
      {icon('kurotone', 88, '', 'tile-icon')}
      <p class="eyebrow">Planned for Steam and Android</p>
      <h2 class="tile-title">Kurotone</h2>
      <p class="tile-sub">{k['kurotone']['line']}</p>
      <p class="links"><a href="/kurotone.html">Learn more<span class="sr"> about Kurotone</span></a><span class="soon-tag">Coming soon</span></p>
      <p class="caption">16 one-click styles planned, from clean anime lines to screentone and speed lines.</p>
    </div>
    <figure class="shot shot-styles"><img src="/img/kurotone-styles.webp" width="956" height="672" loading="lazy" decoding="async"
      alt="Four Kurotone styles applied to the same still life: screentone, cel shading, focus lines and clean anime lines"></figure>
  </div>
</section>

<section class="tile light reveal">
  <div class="wrap center">
    <h2 class="tile-title small">Practice that sticks.</h2>
    <p class="tile-sub">Timed gesture drawing, side-by-side practice and an accuracy score, planned for Kurotone.</p>
    <figure class="shot"><img src="/img/kurotone-gesture-v2.webp" width="1280" height="504" loading="lazy" decoding="async"
      alt="Kurotone gesture drawing session with a timer, a reference picture and a drawing canvas"></figure>
  </div>
</section>

<section class="tile sparkle reveal" id="kiramote">
  <div class="wrap split flip">
    <div class="split-text">
      {icon('kiramote', 88, '', 'tile-icon')}
      <p class="eyebrow">Planned for Steam</p>
      <h2 class="tile-title">Kiramote</h2>
      <p class="tile-sub">{k['kiramote']['line']}</p>
      <p class="links"><a href="/kiramote.html">Learn more<span class="sr"> about Kiramote</span></a><span class="soon-tag">Coming soon</span></p>
      <p class="caption">Clean up, animate and export emotes from your own artwork. Designed to work offline, without uploading your art.</p>
    </div>
    <figure class="shot"><picture><source media="(max-width:900px)" srcset="/img/kiramote-editor-phone.webp" width="880" height="686">
      <img src="/img/kiramote-editor.webp" width="1280" height="800" loading="lazy" decoding="async"
      alt="Kiramote editor cleaning up a cute cat emote with live dark and light chat previews"></picture></figure>
  </div>
</section>

<section class="tile white reveal" id="pochipad">
  <div class="wrap split">
    <div class="split-text">
      {icon('pochipad', 88, '', 'tile-icon')}
      <p class="eyebrow">Planned for Steam</p>
      <h2 class="tile-title">Pochipad</h2>
      <p class="tile-sub">{k['pochipad']['line']}</p>
      <p class="links"><a href="/pochipad.html">Learn more<span class="sr"> about Pochipad</span></a><span class="soon-tag">Coming soon</span></p>
      <p class="caption">Drive your Windows desktop with a gamepad, plus borderless and window tools for games.</p>
    </div>
    <div class="pad-wrap"><svg class="pad" viewBox="0 0 400 240" role="img" aria-label="Illustration of a game controller">
  <defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9b8cff"/><stop offset="1" stop-color="#f48fb8"/></linearGradient></defs>
  <path d="M110 40h180c45 0 70 30 82 80l14 60c8 35-25 55-50 35l-40-35H104l-40 35c-25 20-58 0-50-35l14-60c12-50 37-80 82-80z" fill="url(#pg)"/>
  <rect x="88" y="90" width="20" height="60" rx="5" fill="#fff"/><rect x="68" y="110" width="60" height="20" rx="5" fill="#fff"/>
  <circle cx="300" cy="96" r="12" fill="#fff"/><circle cx="326" cy="120" r="12" fill="#fff" opacity=".85"/>
  <circle cx="274" cy="120" r="12" fill="#fff" opacity=".85"/><circle cx="300" cy="144" r="12" fill="#fff"/>
  <circle cx="160" cy="160" r="18" fill="#1d1b2e" opacity=".25"/><circle cx="240" cy="160" r="18" fill="#1d1b2e" opacity=".25"/>
  <circle cx="200" cy="84" r="7" fill="#fff" opacity=".7"/>
</svg></div>
  </div>
</section>

<section class="tile light reveal" aria-labelledby="next-h">
  <div class="wrap wide center">
    <p class="eyebrow">Also on the way</p>
    <h2 class="tile-title small" id="next-h">Cozy, musical and quick.</h2>
    <p class="tile-sub">Three more apps in the works for your desktop.</p>
    <div class="next-grid">
{next_card(k['mochikaba'], 'mint')}
{next_card(k['otonikki'], 'peach')}
{next_card(k['kirikaba'], 'night')}
    </div>
  </div>
</section>

<section class="band reveal" aria-labelledby="values-h">
  <h2 id="values-h" class="sr">What we stand for</h2>
  <div class="wrap grid3 values">
    <div><h3>Private.</h3><p>Designed to keep your files on your device. No ads. We don't sell personal data.</p></div>
    <div><h3>Yours.</h3><p>What you make with our tools belongs to you.</p></div>
    <div><h3>Honest.</h3><p>Clear, upfront pricing. Real support from the people who build it.</p></div>
  </div>
</section>

<div class="wrap narrow home-faq">
{faq_html(SITE_FAQ, 'home-faq-h')}
</div>

<section class="wrap center closing reveal">
  <h2>Made in Alabama.<br>Made with care.</h2>
  <p><a class="btn" href="/contact.html">Say hello</a></p>
</section>""", extra_ld=[faq_ld(SITE_FAQ)])

    page("about.html", "About",
         "About KoolHippo LLC, an Alabama software company.",
         """<section class="wrap narrow">
  <h1>About KoolHippo LLC</h1>
  <p class="lead">KoolHippo LLC is a small, independent software company organized in the State of Alabama and founded by Wesly Goris.</p>
  <p>We make focused tools for creative people: apps for drawing, animating and playing that feel good to use and
  don't get in the way. Our designs borrow from the cute, playful style of Japanese apps and games, which is why our
  products have names like Kurotone and Kiramote.</p>
  <h2>How we work</h2>
  <ul class="ticks">
    <li>We build and test our own software, and we keep our apps small and fast.</li>
    <li>We plan to publish our apps under the KoolHippo LLC name on official stores such as Steam.</li>
    <li>We follow each store's rules, including clear disclosure when any content was made with the help of AI tools.</li>
    <li>We answer support requests ourselves.</li>
  </ul>
  <h2>Company details</h2>
  <dl class="facts">
    <dt>Legal name</dt><dd>KoolHippo LLC</dd>
    <dt>Type</dt><dd>Limited liability company</dd>
    <dt>State</dt><dd>Alabama, United States</dd>
    <dt>Founder &amp; owner</dt><dd>Wesly Goris</dd>
    <dt>Website</dt><dd>koolhippo.com</dd>
  </dl>
</section>""")

    details = []
    for a in APPS:
        feats = "".join(f"<li>{f}</li>" for f in a["feats"])
        details.append(f"""  <article class="app-detail" id="{a['id']}">
    {icon(a['id'], 112)}
    <div>
      <div class="app-head"><h2>{a['name']}</h2><span class="jp" lang="ja">{a['jp']}</span></div>
      <p class="tagline">{a['line']}</p>
      {tags(a)}
      <p>{a['short']}</p>
      <ul class="ticks">{feats}</ul>
      <p><a class="more-link" href="/{a['id']}.html">More about {a['name']}<span aria-hidden="true"> &#8250;</span></a></p>
    </div>
  </article>""")
    jump = "".join(f'<li><a href="#{a["id"]}">{icon(a["id"], 32)}{a["name"]}</a></li>' for a in APPS)
    nl = "\n"
    page("apps.html", "Apps",
         "Apps in development at KoolHippo LLC: Kurotone, Kiramote, Pochipad, Mochikaba, Otonikki and Kirikaba. Planned for Steam, with Kurotone also planned for Android.",
         f"""<section class="wrap apps-page">
  <h1>Our apps</h1>
  <p class="lead">All of our apps are in development and not on sale yet. Store links will appear here when each one launches.</p>
  <nav aria-label="Jump to an app"><ul class="jump">{jump}</ul></nav>
{nl.join(details)}
  <p class="note">Names, features and platforms may change before release. We have not announced prices or release dates. Where an app uses AI, such as Kirikaba's optional assistant or AI-assisted translations, we will say so on its store page, as Steam requires. Other product names belong to their owners.</p>
</section>""", extra_ld=software_ld())
    app_pages()

    page("contact.html", "Contact",
         "Contact KoolHippo LLC for app support, business or press.",
         f"""<section class="wrap narrow">
  <h1>Contact &amp; support</h1>
  <p class="lead">Questions about an app, a bug to report, or a business inquiry? We'd love to hear from you.</p>
  <div class="card contact">
    <h2>Email</h2>
    <p><a class="big" href="mailto:{CONTACT}">{CONTACT}</a></p>
    <p>We aim to reply within two business days.</p>
  </div>
  <h2>Getting help faster</h2>
  <ul class="ticks">
    <li>Tell us which app and version you are using, and your operating system.</li>
    <li>Describe what you expected and what happened instead.</li>
    <li>Screenshots help a lot. Please don't send passwords or payment details by email.</li>
  </ul>
  <p>For privacy requests, such as asking what data we hold about you, write to the same address with "Privacy" in the subject line.</p>
  <h2 id="accessibility">Accessibility</h2>
  <p>We want everyone to be able to use this website, including people who use screen readers, keyboard navigation,
  zoom or reduced motion. We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA. If anything on
  the site is hard to use, email <a href="mailto:{CONTACT}">{CONTACT}</a> with "Accessibility" in the subject line and
  we will help and fix it.</p>
</section>""")

    page("privacy.html", "Privacy Policy",
         "Privacy Policy for KoolHippo LLC's website and apps.",
         f"""<section class="wrap narrow legal">
  <h1>Privacy Policy</h1>
  <p class="meta">Effective date: {UPDATED} &middot; Last updated: {PRIVACY_UPDATED}</p>
  <p>This policy explains how KoolHippo LLC ("KoolHippo", "we", "us") handles information through this website
  (koolhippo.com) and the software we publish ("our apps"). An app may have its own privacy notice with more detail;
  where it does, that notice applies to that app together with this policy.</p>

  <h2>1. Information we collect</h2>
  <p><strong>This website.</strong> The site is a simple static website. It does not use advertising cookies,
  analytics trackers or sign-in accounts. Like any web server, our hosting provider, Netlify, may record standard technical
  logs (such as IP address, browser type and the pages requested) to keep the site running and secure.</p>
  <p><strong>Our apps.</strong> Our apps are designed to work on your device. Files you open or create stay on your
  device unless you choose to share or export them. Our apps do not include advertising and do not sell personal data.</p>
  <p><strong>When you contact us.</strong> If you email us, we receive your email address and whatever you include in
  your message. We use it only to answer you.</p>
  <p><strong>Store platforms.</strong> If you get one of our apps from a store such as Steam, that store handles your purchase and account information under its own privacy policy. We receive
  only the limited information the store shares with publishers, such as aggregated sales data.</p>

  <h2>2. How we use information</h2>
  <ul><li>To provide, support and improve our website and apps.</li>
  <li>To answer your questions and support requests.</li>
  <li>To keep our services secure and to comply with the law.</li></ul>

  <h2>3. Sharing</h2>
  <p>We do not sell or rent personal information. We share information only with service providers that help us run
  our business (such as web hosting and email), when the law requires it, or to protect the rights and safety of
  our users or the company.</p>

  <h2>4. Children</h2>
  <p>Our website and apps are not directed to children under 13, and we do not knowingly collect personal
  information from them. If you believe a child has sent us personal information, contact us and we will delete it.</p>

  <h2>5. Retention and security</h2>
  <p>We keep emails and support records only as long as needed to help you and meet legal obligations, typically no more than two years. We use
  reasonable measures to protect information, but no method of transmission or storage is completely secure. If a security
  breach ever affects your personal information, we will notify you and the authorities as required by law, including the
  Alabama Data Breach Notification Act of 2018.</p>

  <h2>6. Your choices and rights</h2>
  <p>You can ask us to access, correct or delete personal information we hold about you by emailing
  <a href="mailto:{CONTACT}">{CONTACT}</a>. Depending on where you live, you may have additional rights under laws
  such as the GDPR or state privacy laws in the United States, and we will honor requests as those laws require. To protect
  your information, we may ask you to confirm your identity, for example by replying from the email address you used with us.</p>

  <h2>7. California and other U.S. state privacy rights</h2>
  <p>We do not sell or share personal information, and we do not use it for targeted advertising, as those terms are
  defined under the California Consumer Privacy Act and similar state laws. Residents of California and other states
  with privacy laws may ask what personal information we hold, and ask us to correct or delete it. We will not treat
  you differently for making a request.</p>
  <p><strong>Do Not Track.</strong> This website does not track visitors across sites over time, so it responds the same
  way whether or not your browser sends a Do Not Track or Global Privacy Control signal.</p>

  <h2>8. International users</h2>
  <p>KoolHippo LLC is based in the United States. If you contact us from another country, your information will be
  processed in the United States.</p>

  <h2>9. AI features</h2>
  <p>Some of our apps may offer optional AI features, such as Kirikaba's editing assistant. These features are off unless you
  turn them on. When you use one, the content you choose to send goes to the AI provider you set up, under that provider's terms
  and privacy policy. The app shows clearly when AI is turned on. Everything else in the app works with AI turned off.</p>

  <h2>10. Changes</h2>
  <p>We may update this policy. We'll change the date at the top when we do, and significant changes will be noted on this page.</p>

  <h2>11. Contact</h2>
  <p>KoolHippo LLC, Alabama, United States. Email: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
</section>""")

    page("terms.html", "Terms of Use",
         "Terms of Use for the KoolHippo LLC website.",
         f"""<section class="wrap narrow legal">
  <h1>Terms of Use</h1>
  <p class="meta">Last updated: {TERMS_UPDATED}</p>
  <p>These terms apply to your use of the koolhippo.com website, operated by KoolHippo LLC, an Alabama limited
  liability company. By using this site, you agree to these terms. Each of our apps comes with its own end user license agreement (EULA), which governs your use of
  that app.</p>

  <h2>1. Using this site</h2>
  <p>You may browse this site for personal, non-commercial purposes. Please don't misuse it, for example by trying
  to break its security, overload it, or copy its content for resale.</p>

  <h2>2. Intellectual property</h2>
  <p>The KoolHippo name, the hippo logo, app names such as Kurotone, Kiramote, Pochipad, Mochikaba, Otonikki and Kirikaba, and the content of this
  site are owned by KoolHippo LLC; the app names are unregistered trademarks of KoolHippo LLC. Nothing here grants you a license to use them except as allowed by law. Other
  product names mentioned belong to their respective owners.</p>

  <h2>3. Apps and purchases</h2>
  <p>Apps listed as "coming soon" are not yet available for purchase. When an app is released, it will be sold
  through third-party stores, and that store's terms and refund policy will apply to your purchase in addition to the
  app's EULA.</p>

  <h2>4. Trademarks</h2>
  <p>Platform names such as Steam, Android and Windows are trademarks of their owners and are used only to describe where our apps are planned to be available. We are not affiliated with or endorsed by those companies. All artwork, logos and illustrations on this site were created for KoolHippo LLC; no third-party logos are used.</p>

  <h2>5. Product information</h2>
  <p>Descriptions and screenshots of apps that are not yet released show software in development. Features, platforms
  and names may change before release, and we do not promise release dates or prices until a store page says so.</p>

  <h2>6. Links to other sites</h2>
  <p>This site may link to stores and other websites we don't control. We aren't responsible for their content or practices.</p>

  <h2>7. Disclaimer</h2>
  <p>This site is provided "as is" and "as available", without warranties of any kind, to the fullest extent
  permitted by law.</p>

  <h2>8. Limitation of liability</h2>
  <p>To the fullest extent permitted by law, KoolHippo LLC will not be liable for any indirect, incidental, special or
  consequential damages arising from your use of this site.</p>

  <h2>9. Governing law</h2>
  <p>These terms are governed by the laws of the State of Alabama, United States, without regard to its conflict of
  law rules. Any dispute about this site will be handled in the state or federal courts located in Alabama. If any part of
  these terms is found unenforceable, the rest stays in effect.</p>

  <h2>10. Changes</h2>
  <p>We may update these terms from time to time. The date at the top shows the latest version.</p>

  <h2>11. Contact</h2>
  <p>Questions? Email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
</section>""")

    page("404.html", "Page not found", "Page not found.",
         """<section class="wrap narrow center">
  <h1>Page not found</h1>
  <p class="lead">This hippo wandered off. Let's get you back home.</p>
  <p><a class="btn" href="/">Go to the home page</a></p>
</section>""")

    (OUT / "favicon.svg").write_text(LOGO.replace('class="logo" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""), encoding="utf-8")
    
    apps_txt = "\n".join(f"- [{a['name']}]({SITE}/{a['id']}): {a['short']} Status: {a['status']}. Planned for {', '.join(a['plats'])}." for a in APPS)
    (OUT / "llms.txt").write_text(f"""# KoolHippo LLC

> KoolHippo LLC is a small, independent software company in Alabama, United States, founded by Wesly Goris. It makes cute, simple apps for artists, creators and players. All apps are in development and not on sale yet.

## Apps

{apps_txt}

## Company

- [About]({SITE}/about): company details
- [Contact and support]({SITE}/contact): {CONTACT}
- [Privacy Policy]({SITE}/privacy)
- [Terms of Use]({SITE}/terms)
""", encoding="utf-8")
    # IndexNow key (lets Bing, Yahoo, Yandex and others know right away when pages change)
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    # Google Search Console ownership file (keep it, or the site loses verification)
    (OUT / "google7a25043874be52f1.html").write_text("google-site-verification: google7a25043874be52f1.html", encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://koolhippo.com/sitemap.xml\n")
    urls = "".join(f"<url><loc>{clean_url(f)}</loc><lastmod>2026-12-12</lastmod></url>" for f in [n for n, _ in NAV] + [a["id"] + ".html" for a in APPS])
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')


if __name__ == "__main__":
    build()
