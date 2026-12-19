#!/usr/bin/env python3
"""Builds the static koolhippo.com site into the given output folder."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])
CONTACT = "support@koolhippo.com"
DISCORD = "https://discord.gg/2upfzVVbz"  # permanent invite; koolhippo.com/discord redirects here (netlify.toml)
UPDATED = "December 11, 2026"
TERMS_UPDATED = "December 12, 2026"
PRIVACY_UPDATED = "December 12, 2026"

# KoolHippo v3 family icon (same art as /mnt/project-files/koolhippo-icons-v3/koolhippo).
LOGO = '<img class="logo" src="/img/apps/koolhippo-v3-256.png" width="40" height="40" alt="">'
HERO_ART = '<img src="/img/apps/koolhippo-v3-512.png" width="152" height="152" alt="" fetchpriority="high">'
BRAND_SVG = pathlib.Path(__file__).parent / "brand" / "koolhippo-small.svg"





NAV = [("index.html", "Home"), ("about.html", "About"), ("apps.html", "Apps"),
       ("open-source.html", "Open source"), ("cloud-security.html", "<span class=\"nav-long\">Cloud &amp; Security</span><span class=\"nav-short\">Business</span>"), ("contact.html", "Contact"), ("privacy.html", "Privacy"), ("terms.html", "Terms")]

import hashlib as _h, pathlib as _p, json as _json, re as _re
CSS_VER = _h.sha256((_p.Path(__file__).parent / "style.css").read_bytes()).hexdigest()[:10]
SITE = "https://koolhippo.com"
INDEXNOW_KEY = "7c1e9b4a2f6d48e3a05b91c7d2e4f8a6"
OG_IMAGE = SITE + "/img/og/og-koolhippo-v3.jpg"
OG_ALT = "KoolHippo LLC: Small apps. Big smiles. Screens from KoolHippo apps in development"
# Netlify "pretty URLs" serves /about.html as /about, so search engines get the short address.
def clean_url(fname):
    return SITE + "/" + ("" if fname == "index.html" else fname[:-5])


def ld(data):
    """JSON-LD block (data only, never run by the browser, so the strict CSP is unaffected)."""
    text = _json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'\n<script type="application/ld+json">{text}</script>'


ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "KoolHippo LLC",
       "alternateName": ["KoolHippo", "Kool Hippo"], "url": SITE + "/",
       # The company's own profiles; helps Google tie "KoolHippo" searches to this site.
       "sameAs": ["https://www.youtube.com/@koolhippo", "https://www.instagram.com/koolhippo.studio/",
                  "https://www.facebook.com/profile.php?id=61597189094221", "https://x.com/koolhippostudio",
                  "https://www.tiktok.com/@koolhippo.studio", "https://www.threads.com/@koolhippo.studio"],
       "logo": SITE + "/apple-touch-icon.png", "email": CONTACT,
       "founder": {"@type": "Person", "name": "Wesly Goris"},
       # Same legal identity as the Alabama Secretary of State record, D-U-N-S, SAM.gov, AWS and Steam,
       # so business verifiers (Apple, Microsoft, AWS, D&B) can match this site to the company.
       "legalName": "KoolHippo LLC", "foundingDate": "2026-12-09",
       "identifier": {"@type": "PropertyValue", "propertyID": "Alabama Secretary of State Entity ID",
                      "value": "001-290-406"},
       "address": {"@type": "PostalAddress", "addressLocality": "Madison", "addressRegion": "AL",
                   "postalCode": "35758", "addressCountry": "US"},
       "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": CONTACT,
                        "availableLanguage": "en"},
       "description": "Independent Alabama software company making cute, simple apps for artists, creators and players."}


def page(fname, title, desc, body, extra_ld=None, nav_current=None, canon_path=None, og=None, og_alt=None):
    """og: share-card file name under /img/og/ (1200x630), shown when the page is linked on social media."""
    nav_current = nav_current or fname
    url = SITE + canon_path if canon_path else clean_url(fname)
    # Menu links are hidden on small screens by class, never by href: Netlify rewrites /about.html to /about live.
    links = "".join(
        f'<a class="nav-{f[:-5]}" href="/{"" if f == "index.html" else f}"{" aria-current=\"page\"" if f == nav_current else ""}>{n}</a>'
        for f, n in NAV)
    NOINDEX = '\n<meta name="robots" content="noindex">' if fname == "404.html" else ""
    full_title = "KoolHippo LLC | Cute, simple apps from Alabama" if fname == "index.html" else f"{title} | KoolHippo LLC"
    canon = "" if fname == "404.html" else f'\n<link rel="canonical" href="{url}">'
    graph = [ORG]
    if fname == "index.html":
        graph.append({"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "KoolHippo",
                      "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-US"})
    graph += extra_ld or []
    jsonld = "" if fname == "404.html" else ld({"@context": "https://schema.org", "@graph": graph})
    foot_apps = "".join(f'<a href="/{a["id"]}.html">{a["name"]}</a>' for a in APPS)
    TM_NAMES = ", ".join([a["name"] for a in APPS] + ["Kodzy", "Idzy"])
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
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE + "/img/og/" + og if og else OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_alt or OG_ALT}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE + "/img/og/" + og if og else OG_IMAGE}">
<meta name="twitter:image:alt" content="{og_alt or OG_ALT}">{jsonld}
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
      <div><h2 class="foot-h">Company</h2><a href="/about.html">About KoolHippo</a><a href="/open-source.html">Open source</a><a href="/contact.html">Contact &amp; support</a><a href="/contact.html#accessibility">Accessibility</a></div>
      <div><h2 class="foot-h">For business</h2><a href="/cloud-security">Cloud &amp; Security</a><a href="/wordpress.html">WordPress Products</a></div>
      <div><h2 class="foot-h">Legal</h2><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Use</a></div>
      <div class="foot-follow"><h2 class="foot-h">Follow us</h2><div class="foot-social"><a href="https://www.youtube.com/@koolhippo" rel="me noopener">YouTube</a><a href="https://www.instagram.com/koolhippo.studio/" rel="me noopener">Instagram</a><a href="https://www.facebook.com/profile.php?id=61597189094221" rel="me noopener">Facebook</a><a href="https://x.com/koolhippostudio" rel="me noopener">X</a><a href="https://www.tiktok.com/@koolhippo.studio" rel="me noopener">TikTok</a><a href="https://www.threads.com/@koolhippo.studio" rel="me noopener">Threads</a><a href="{DISCORD}" rel="me noopener">Discord</a></div></div>
    </div>
    <div class="foot-base">
      <span>&copy; 2026 KoolHippo LLC. All rights reserved.</span>
      <span>An Alabama limited liability company &middot; United States</span>
    </div>
    <p class="tm">{TM_NAMES} and KoolHippo are trademarks of KoolHippo LLC. Steam is a trademark of Valve Corporation. Android and Google Play are trademarks of Google LLC. Windows is a trademark of the Microsoft group of companies. These platform names are used only to describe where our apps are planned to be available; KoolHippo LLC is not affiliated with or endorsed by these companies. App screenshots are of our own software in development and may change.</p>
  </div>
</footer>
</body>
</html>
"""
    (OUT / fname).write_text(html, encoding="utf-8")



# ---------- open source (free, public projects; licensed, so never "coming soon") ----------
GH = "https://github.com/KoolHippoLLC/"
OSS = [
    {"id": "kodzy", "kw": "QR Code Maker", "name": "Kodzy", "jp": None, "line": "Free QR codes that never expire.",
     "short": "A QR code maker for small businesses, schools and anyone else. It makes static codes only, so the code works without any server, account or subscription.",
     "license": "Apache-2.0", "license_name": "Apache License 2.0", "license_url": "https://www.apache.org/licenses/LICENSE-2.0",
     "plats": ["Windows", "macOS", "Linux"], "later": "Android coming to Google Play", "lang": ["Rust", "Kotlin"],
     "feats": ["No account, no subscription, no scan limits",
               "Works offline, with no ads, tracking or analytics",
               "Wi-Fi signs, menus, review cards and batch printing",
               "Checks a code scans before you print it"],
     "download": GH + "kodzy/releases/latest/download/Masukaba-Windows.exe", "help": "https://koolhippollc.github.io/kodzy/#g-win",
     "shot": ("/img/oss/kodzy-make-v1.jpg", 1180, 780, "Kodzy making a QR code for a menu web address, with a Scans perfectly check")},
    {"id": "idzy", "kw": "Passport Photo Maker", "name": "Idzy", "jp": None, "line": "Passport and ID photos at home. Free, forever.",
     "short": "A passport and ID photo maker for families and travelers. It sizes the head for each document, checks the photo, and makes print sheets for home or any photo counter.",
     "license": "Apache-2.0", "license_name": "Apache License 2.0", "license_url": "https://www.apache.org/licenses/LICENSE-2.0",
     "plats": ["Windows"], "later": "Android, Mac and Linux later", "lang": ["Rust", "Kotlin"],
     "feats": ["No subscription, no watermark, no ads",
               "Photos never leave your computer",
               "U.S., Canada, UK, EU, Australia, Japan and more",
               "Never edits your face, as agencies require"],
     "download": GH + "idzy/releases/latest/download/Pasukaba-Windows.exe", "help": GH + "idzy#download-windows",
     "shot": ("/img/oss/idzy-sheet-v1.jpg", 1000, 640, "A print sheet made by Idzy: six 2 by 2 inch photos of our hippo mascot on 5 by 7 inch paper, with a ruler to check the print size")},
    {"id": "cryptolab", "name": "CryptoLab", "jp": None, "line": "Learn cryptography by building it, then breaking it.",
     "short": "An open workbench for students, developers and defenders: hands-on labs from number theory to post-quantum standards, each showing how an idea is attacked and which vetted standard to use instead.",
     "license": "GPL-3.0-or-later", "license_name": "GNU GPL 3.0 or later", "license_url": "https://www.gnu.org/licenses/gpl-3.0.html",
     "plats": ["Windows", "macOS", "Linux"], "later": None, "lang": ["Rust"],
     "feats": ["Ten labs in one window, every step shown",
               "Design a toy cipher and test it against real attacks",
               "Benchmarks including ML-KEM and ML-DSA",
               "For learning only, never for protecting real data"],
     "download": GH + "cryptolab/releases/latest/download/CryptoLab-Setup.exe", "help": GH + "cryptolab/blob/main/docs/INSTALL.md#opening-it-the-first-time",
     "icon_v": "v2",
     "shot": ("/img/oss/cryptolab-hippo-coins-v2.jpg", 1280, 820, "CryptoLab's Hippo Coins lab: a practice blockchain with pretend wallets, minting, sending and mining, at level 3 of 5"),
     "more": [("/img/oss/cryptolab-welcome-v2.jpg", 1280, 820, "Welcome", "CryptoLab's welcome screen with three ways to start: new to crypto, design and attack, or defend systems"),
              ("/img/oss/cryptolab-cipher-v2.jpg", 1280, 820, "Cipher Sandbox", "CryptoLab's Cipher Sandbox testing a toy cipher with avalanche and randomness charts"),
              ("/img/oss/cryptolab-ec-v2.jpg", 1280, 820, "Elliptic curves", "CryptoLab's Elliptic Curve Explorer adding two points on a curve, step by step")]},
]


def oss_icon(o, size, alt=""):
    return (f'<img class="oss-icon" src="/img/oss/{o["id"]}-icon-{o.get("icon_v", "v1")}-{128 if size <= 64 else 256}.png" '
            f'width="{size}" height="{size}" alt="{alt}" loading="lazy" decoding="async">')


def oss_ld():
    return [{"@type": "SoftwareSourceCode", "@id": f"{SITE}/open-source#{o['id']}", "name": o["name"],
             "description": o["short"], "codeRepository": GH + o["id"], "license": o["license_url"],
             "programmingLanguage": o["lang"], "url": f"{SITE}/open-source#{o['id']}",
             "image": f"{SITE}/img/oss/{o['id']}-icon-{o.get('icon_v', 'v1')}-256.png",
             "author": {"@id": SITE + "/#org"}, "copyrightHolder": {"@id": SITE + "/#org"}} for o in OSS]


def open_source_page():
    cards = []
    for i, o in enumerate(OSS):
        jp_html = " " + jp(o)
        plats = "".join(f'<span class="pill">{x}</span>' for x in o["plats"])
        later = f'<span class="pill">{o["later"]}</span>' if o["later"] else ""
        feats = "".join(f"<li>{f}</li>" for f in o["feats"])
        dl = (f'<a class="btn" href="{o["download"]}">Download for Windows<span class="sr"> ({o["name"]}, free)</span></a>'
              if o["download"] else "")
        help_link = (f'<p class="note">Free, about a minute to set up. Windows may ask "are you sure?" the first time: '
                     f'<a href="{o["help"]}">see how to open it</a>.</p>' if o.get("help") else "")
        src_cls = "btn ghost" if o["download"] else "btn"
        img, w, h, alt = o["shot"]
        more = ""
        if o.get("more"):
            figs = "".join(f'<figure><a href="{m[0]}"><img src="{m[0]}" width="{m[1]}" height="{m[2]}" loading="lazy" decoding="async" alt="{m[4]}"></a><figcaption>{m[3]}</figcaption></figure>' for m in o["more"])
            more = f'\n    <div class="oss-more" aria-label="More {o["name"]} screens">{figs}</div>'
        cards.append(f"""<article class="oss-project{' flip' if i % 2 else ''}" id="{o['id']}" aria-labelledby="{o['id']}-h">
    <div class="oss-text">
      {oss_icon(o, 88)}
      <h2 id="{o['id']}-h">{o['name']}{jp_html}</h2>
      <p class="tagline">{o['line']}</p>
      <p class="tags"><span class="pill lic">Free &middot; {o['license']}</span>{plats}{later}</p>
      <p>{o['short']}</p>
      <ul class="ticks">{feats}</ul>
      <p class="cta">{dl}<a class="{src_cls}" href="{GH}{o['id']}">Source on GitHub<span class="sr"> for {o['name']}</span></a></p>
      {help_link}
    </div>
    <figure class="shot oss-shot"><img src="{img}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}"></figure>{more}
  </article>""")
    nl = "\n"
    page("open-source.html", "Open source",
         "KoolHippo LLC supports the open-source community with free, public software: Kodzy, a QR code maker whose codes never expire; Idzy, a passport and ID photo maker; and CryptoLab, a cryptography learning workbench.",
         f"""<section class="wrap center oss-hero">
  <p class="eyebrow">Open source</p>
  <h1>Built in the open.<br><span class="grad">Free for everyone.</span></h1>
  <p class="lead">Alongside our apps, KoolHippo LLC creates free, open-source software. The source code is public, so anyone can use it, study it and help make it better.</p>
</section>

<section class="wrap oss-list" aria-label="Our open-source projects">
  {(nl + "  ").join(cards)}
</section>

<section class="band" aria-labelledby="oss-how-h">
  <h2 id="oss-how-h" class="sr">How we work in the open</h2>
  <div class="wrap grid3 values">
    <div><h3>Open.</h3><p>Full source code on GitHub under well-known open-source licenses.</p></div>
    <div><h3>Welcoming.</h3><p>Bug reports, ideas and pull requests are welcome. Each project explains how to contribute.</p></div>
    <div><h3>Responsible.</h3><p>Security issues can be reported privately, as described in each project's security policy.</p></div>
  </div>
</section>

<section class="wrap narrow oss-notes">
  <h2>Good to know</h2>
  <ul class="ticks">
    <li>These projects are free to use, copy and change under their licenses: Kodzy and Idzy under the <a href="https://www.apache.org/licenses/LICENSE-2.0">Apache License 2.0</a>, CryptoLab under the <a href="https://www.gnu.org/licenses/gpl-3.0.html">GNU General Public License 3.0 or later</a>.</li>
    <li>They are provided as is, without warranty, as their licenses explain. Downloads are not code-signed yet, so your computer may show a warning the first time you open them.</li>
    <li>Idzy helps you meet published photo size rules, but the agency that gets your photo decides if it is accepted. It is not made by, or affiliated with, any government agency.</li>
    <li>Have a question or idea? Open an issue on the project's GitHub page, or email <a href="mailto:{CONTACT}">{CONTACT}</a>.</li>
  </ul>
  <p class="note">Copyright 2026 KoolHippo LLC (CryptoLab: KoolHippo LLC and CryptoLab contributors). The KoolHippo name, the hippo artwork and the Kodzy and Idzy names are trademarks of KoolHippo LLC and are not licensed under the open-source licenses. QR Code is a registered trademark of DENSO WAVE INCORPORATED. Windows is a trademark of Microsoft Corporation. GitHub is a trademark of GitHub, Inc. Other names belong to their owners.</p>
</section>""", extra_ld=oss_ld(), og="og-open-source-v4.jpg",
         og_alt="KoolHippo open source: Kodzy QR maker, Idzy passport photo maker and CryptoLab")


# The public line-up. Internal tools (Hondana, Tax Desk, StockThumbs) are never listed here.
APPS = [
    dict(id="kurotone", name="Kurotone", jp="黒トーン", plats=["Steam (PC)", "Android"], status="Coming soon",
         demo="https://koolhippo.itch.io/kurotone-demo",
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
    dict(id="hipplo", kw="Desktop Pet", name="Hipplo", jp=None, plats=["Steam (Windows)"], status="Coming soon",
         line="A tiny hippo friend for your desktop.",
         short="A cozy desktop pet. Feed it watermelon, play mini-games and keep each other company while you work.",
         cat="GameApplication", os="Windows",
         feats=["A cute hippo that lives on your desktop, plus a cat and a dog to choose from at the start.",
                "More animal friends, outfits and achievements unlocked by playing, never by paying or by random draws.",
                "A gentle focus timer, a melon garden and the Melon Catch mini-game.",
                "Designed to stay light on your PC and to hide while you play full-screen games."]),
    dict(id="stackzo", kw="Block Build Helper", name="Stackzo", jp=None, plats=["Steam (PC)"], status="Coming soon",
         line="Build anything, block by block, with a hippo buddy.",
         short="A cute build helper for Minecraft builds: exact block counts, layer-by-layer steps and block art from your pictures.",
         cat="DesignApplication", os="Windows, macOS, Linux",
         feats=["Open a build file (.litematic, .schem, .nbt or .mcstructure) for exact block counts, in stacks and shulker boxes.",
                "Layer-by-layer steps with a 3D view, plus where to find each block and how to craft it.",
                "Turn any picture or screenshot into a block art plan with a shopping list.",
                "Original starter builds, a toy-brick parts list, and one-tap sharing. No ads, no accounts, no tracking."]),
    dict(id="bopzo", kw="Music Player", name="Bopzo", jp=None, plats=["Steam (PC)"], status="Coming soon",
         line="Your music. Your year. Your diary.",
         short="A cute music player for the songs you own, with listening stats and a song diary.",
         cat="MultimediaApplication", os="Windows",
         feats=["Plays the music files already on your computer. No account and no streaming needed.",
                "Listening stats: top songs, artists and hours, plus a yearly recap card you can share.",
                "A song diary for the moments behind the music, with cute stickers and buddy characters.",
                "Your listening history stays on your device."]),
    dict(id="splizo", kw="Video Editor", name="Splizo", jp=None, plats=["Steam (Windows)"], status="In development",
         line="Edit videos faster, with optional AI help.",
         short="A friendly video editor for creators, with captions and an optional AI assistant you can switch off.",
         cat="MultimediaApplication", os="Windows",
         feats=["A simple timeline for cutting clips, music and titles.",
                "Captions made on your own computer, plus audio and color touch-ups.",
                "An optional AI assistant that suggests cuts, hooks and titles. You approve every change, and the editor works fully with AI turned off.",
                "Export settings for popular video and social platforms."]),
    # Free Android apps (ad-supported). Each one has its own privacy policy at /<id>/privacy,
    # built from docs/app-legal/<id>-privacy.md (copied from the app's own repo).
    dict(id="kofio", kw="Coffee Finder", name="Kofio", jp=None, plats=["Google Play (Android)"], status="Coming soon", phone=True,
         line="Find your next favorite cup.",
         short="A cute coffee finder for cafes, roasters and bean shops, from big chains to small independents.",
         cat="TravelApplication", os="Android",
         feats=["A map of nearby cafes, roasters and bean shops, with Indie only and Open now filters.",
                "Search any city or ZIP code, see today's hours, Wi-Fi and outdoor seating, and get directions in one tap.",
                "A coffee passport with stamps and badges, private notes, and walking coffee crawls.",
                "Your location stays on your phone and is never given to advertisers. Free with one small banner."]),
    dict(id="risey", kw="Alarm Clock", name="Risey", jp=None, plats=["Google Play (Android)"], status="Coming soon", phone=True,
         line="The cute alarm clock that actually rings.",
         short="A free alarm clock with a sleepy hippo, gentle wake-ups and fun wake-up missions.",
         cat="UtilitiesApplication", os="Android",
         feats=["Built to ring on time: from deep sleep, after a restart, and across time zone and daylight saving changes.",
                "A “Will my alarm ring?” check that finds anything blocking your alarm, with one-tap fixes and a 10-second test.",
                "Wake-up missions: quick math or “Boop the hippo” taps.",
                "No ads while your alarm rings or for 30 minutes after you wake. A one-time purchase removes ads."]),
    dict(id="centzo", kw="Expense Tracker", name="Centzo", jp=None, plats=["Google Play (Android)"], status="Coming soon", phone=True,
         line="Track spending with a tiny hippo friend.",
         short="A cute, private expense tracker. Your money records stay on your phone, with no account and no bank login.",
         cat="FinanceApplication", os="Android",
         feats=["Log spending and income in seconds, with categories, notes and a monthly spending goal.",
                "Insights: spending by category, the month so far and the last six months at a glance.",
                "Private by design: records stay on your phone, with optional app lock, backup files and CSV export.",
                "Free with one small labelled banner, and a one-time “Remove ads forever” purchase."]),
    dict(id="glugly", kw="Water Reminder", name="Glugly", jp=None, plats=["Google Play (Android)"], status="Coming soon", phone=True,
         line="Sip, splash, smile.",
         short="A cute water reminder starring Kaba the hippo, whose little pool fills up every time you drink.",
         cat="HealthApplication", os="Android",
         feats=["One-tap cups plus custom amounts for water, tea, coffee, juice and milk.",
                "Gentle reminders only while you are awake, with an “I drank” button right in the notification.",
                "Streaks, a weekly chart and a 30-day calendar to keep you going.",
                "Cute outfits for Kaba, and a one-time purchase that removes ads. A wellness reminder, not a medical device."]),
]
DESKTOP = [a for a in APPS if not a.get("phone")]
PHONE = [a for a in APPS if a.get("phone")]
# Per-app legal pages served at /<id>/privacy and /<id>/terms (Netlify rewrites, see netlify.toml).
LEGAL_DIR = pathlib.Path(__file__).parent.parent / "docs" / "app-legal"
def app_legal(a):
    """Links for an app: its own policy if it has one, otherwise the company-wide pages."""
    has = lambda kind: (LEGAL_DIR / f"{a['id']}-{kind}.md").exists()
    return {"privacy": f"/{a['id']}/privacy" if has("privacy") else "/privacy.html",
            "terms": f"/{a['id']}/terms" if has("terms") else "/terms.html"}
APP = {a["id"]: a for a in APPS}


def jp(a):
    """Small line beside an app name: the Japanese name, or the store keyword ("Glugly: Water Reminder")."""
    if a.get("jp"):
        return f'<span class="jp" lang="ja">{a["jp"]}</span>'
    return f'<span class="jp kw"><span class="sr">: </span>{a["kw"]}</span>' if a.get("kw") else ""


def icon(app_id, size, alt="", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/img/apps/{app_id}-v3-256.png" srcset="/img/apps/{app_id}-v3-512.png 2x" '
            f'width="{size}" height="{size}" alt="{alt}" loading="lazy" decoding="async">')


def tags(a):
    st = "dev" if a["status"] == "In development" else "soon"
    return (f'<p class="tags"><span class="pill {st}">{a["status"]}</span>'
            + "".join(f'<span class="pill">{p}</span>' for p in a["plats"]) + "</p>")


def demo_html(a):
    """Free test demo box (Kurotone on itch.io). Wording rules: "test demo", Windows, no security claims."""
    if not a.get("demo"):
        return ""
    return (f'<div class="demo-box"><p><strong>Free test demo for Windows.</strong> An early build to try now and tell us what you think. '
            f'Bugs are possible. Windows may show a warning because the demo is not code-signed yet: please keep your protection turned on, '
            f'and report any problem in the demo&#8217;s comments.</p>'
            f'<p class="cta"><a class="btn" href="{a["demo"]}">Try the free test demo<span class="sr"> of {a["name"]} on itch.io</span></a></p></div>')


def app_grid():
    out = []
    for a in APPS:
        out.append(f"""<li><article class="app-card">
  {icon(a['id'], 72)}
  <h3><a class="stretch" href="/{a['id']}.html">{a['name']}</a> {jp(a)}</h3>
  {tags(a)}
  <p>{a['short']}</p>
  <span class="more" aria-hidden="true">Learn more</span>
</article></li>""")
    return "\n".join(out)


def next_card(a, theme):
    feats = "".join(f"<li>{f}</li>" for f in a["feats"][:3])
    return f"""<article class="next {theme}">
  {icon(a['id'], 72)}
  <h3>{a['name']} {jp(a)}</h3>
  <p class="line">{a['line']}</p>
  {tags(a)}
  <ul>{feats}</ul>
  <p><a href="/{a['id']}.html">Learn more<span class="sr"> about {a['name']}</span> &#8250;</a></p>
</article>"""


def software_ld():
    return [{"@type": "SoftwareApplication", "@id": f"{SITE}/{a['id']}#app", "name": a["name"],
             **({"alternateName": a["jp"]} if a.get("jp") else {}), "description": a["short"], "applicationCategory": a["cat"],
             "operatingSystem": a["os"], "url": f"{SITE}/{a['id']}",
             "image": f"{SITE}/img/apps/{a['id']}-v3-512.png",
             "publisher": {"@id": SITE + "/#org"}, "author": {"@id": SITE + "/#org"}} for a in APPS]


# ---------- one page per app (each app can rank for its own name and topic) ----------
LONG = {
    "kurotone": dict(
        title="Kurotone: manga art studio and drawing practice",
        desc="Kurotone by KoolHippo LLC turns sketches and photos into manga-style ink lines, screentone and cel shading, with gesture drawing and practice tools. Coming soon to Steam and Android.",
        about=["Kurotone is a manga and anime art studio for people who love black-and-white comic art. Open a sketch, a photo or your own reference, and Kurotone turns it into clean line art, screentone shading, cel shading or dramatic speed and focus lines in one click.",
               "It is also a place to get better at drawing. Kurotone is planned to include timed gesture drawing sessions with your own reference folders, side-by-side practice with a guide, and an accuracy score, so you can see your progress over time."],
        who="Manga and comic artists, anime fans, art students and anyone who wants to practice drawing.",
        shots=[("/img/kurotone-styles.jpg", 956, 672, "Four Kurotone styles applied to the same still life: screentone, cel shading, focus lines and clean anime lines", "shot-styles"),
               ("/img/kurotone-gesture-v2.jpg", 1280, 504, "Kurotone gesture drawing session with a timer, a reference picture and a drawing canvas", "")]),
    "kiramote": dict(
        title="Kiramote: emote maker for streamers and artists",
        desc="Kiramote by KoolHippo LLC is an emote maker for streamers and artists: remove backgrounds, add sticker outlines, animate emotes and export every chat size. Works offline. Coming soon to Steam.",
        about=["Kiramote helps streamers and artists turn their own art into chat emotes and badges that sparkle. Clean up the background, touch up edges, add a sticker outline or shadow, and preview the result on dark and light chat themes before you export.",
               "Animated emotes are made with ready-made presets or a simple keyframe editor. Kiramote is designed to export every size popular streaming and chat platforms ask for, checked against their file limits, and to work offline so your art stays on your computer."],
        who="Streamers, VTubers, community managers and artists who make emotes for others.",
        shots=[("/img/kiramote-editor.jpg", 1280, 800, "Kiramote editor cleaning up a cute cat emote with live dark and light chat previews", "")]),
    "pochipad": dict(
        title="Pochipad: control your Windows PC with a gamepad",
        desc="Pochipad by KoolHippo LLC lets you use a game controller as a mouse and keyboard on Windows, plus borderless window, ultrawide centering and cursor lock tools for games. Coming soon to Steam.",
        about=["Pochipad turns a game controller into a comfortable way to use your Windows desktop from the couch. Move the pointer, click, scroll and type with a gamepad, without reaching for the mouse.",
               "For PC gamers it adds window tools: make games borderless, center them on ultrawide monitors and lock the cursor to the game window. It is designed to step aside while full-screen games and anti-cheat software run, and to need no drivers and no admin rights."],
        who="Couch and living-room PC users, ultrawide monitor owners and PC gamers.",
        shots=[]),
    "hipplo": dict(
        title="Hipplo: cute hippo desktop pet for Windows",
        desc="Hipplo by KoolHippo LLC is a cozy desktop pet for Windows: a tiny hippo friend with mini-games, a focus timer and animal friends you unlock by playing, never by paying. Coming soon to Steam.",
        about=["Hipplo is a tiny hippo who lives on your desktop and keeps you company while you work or play. Feed it watermelon, play the Melon Catch mini-game, grow a melon garden and dress it up in outfits.",
               "More animal friends join as you play. Nothing is sold in random draws and nothing is locked behind payments. A gentle focus timer helps you work in short sessions, and Hipplo is designed to stay light on your PC and hide during full-screen games."],
        who="Anyone who wants a cute, calm companion on their desktop, and people who like focus timers.",
        shots=[("/img/shots/hipplo-moods-v1.jpg", 800, 380, "The Hipplo hippo in seven moods and outfits: idle, a bow, a sleepy beanie, a crown while eating watermelon, a flower, sitting and cheering", ""),
               ("/img/shots/hipplo-friends-v1.jpg", 1140, 720, "Twenty-one Hipplo animal friends, including a hippo, cat, dog, bunny, chick, capybara, axolotl, red panda, penguin and panda", "")],
        shot_note="Work-in-progress art from the game in development. It will change before release."),
    "stackzo": dict(
        title="Stackzo: cute build helper for Minecraft builds",
        desc="Stackzo by KoolHippo LLC is a cute build helper for Minecraft builds: exact block counts from build files, layer-by-layer steps, where to find and how to craft each block, and block art from your pictures. Coming soon to Steam.",
        about=["Stackzo is a friendly build buddy for anyone who builds with blocks. Pick one of our original starter builds, open a build file, or choose a picture, and Stackzo tells you exactly what you need, where to find it, how to craft it and how to build it, layer by layer.",
               "Turn the 3D view to see every side, tick off each layer as you go and rank up from New Builder to Master Builder. Stackzo has no ads, no accounts and no tracking: your files and pictures stay on your computer, and it only shares when you choose to."],
        who="Builders of every age, families building together, and parents looking for a calm, ad-free helper.",
        shots=[("/img/shots/stackzo-materials-v1.jpg", 1280, 720, "Stackzo build plan for the Hippo Cottage starter build, with a 3D view and the list of blocks it is made of", ""),
               ("/img/shots/stackzo-craft-v1.jpg", 1280, 720, "Stackzo showing where to find Spruce Stairs and how to craft them", "")],
        shot_note="Screens from the app in development, showing our own original starter builds. They may change before release.",
        notice="Stackzo is an independent app made by KoolHippo LLC. NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT. Minecraft is a trademark of Mojang Synergies AB. Stackzo uses no game art; its toy-brick lists are not affiliated with any toy company.",
        faq_extra=[("Is Stackzo made by Mojang or Microsoft?", "No. Stackzo is an independent app made by KoolHippo LLC. It is not an official Minecraft product and is not approved by or associated with Mojang or Microsoft."),
                   ("Does Stackzo collect my data?", "No. There are no ads, no accounts and no tracking. Build files and pictures stay on your computer. The full details are in the Stackzo Privacy Policy.")]),
    "bopzo": dict(
        title="Bopzo: cute music player with listening stats",
        desc="Bopzo by KoolHippo LLC is a cute offline music player for the songs you own, with listening stats, a yearly recap card and a song diary with stickers. Coming soon to Steam.",
        about=["Bopzo plays the music files already on your computer, with no account and no streaming subscription. It keeps track of what you listen to, so you can see your top songs, artists and listening hours, and make a yearly recap card to share.",
               "The song diary lets you write down the moments behind the music, decorated with cute stickers and buddy characters. Your listening history stays on your device."],
        who="People with their own music collections who want stats and memories without streaming.",
        shots=[("/img/shots/bopzo-now-v1.jpg", 1280, 800, "Bopzo Now Playing screen with album art, an up-next queue and playback controls", ""),
               ("/img/shots/bopzo-stats-v1.jpg", 1280, 800, "Bopzo listening stats with minutes listened, top songs and a weekly chart", "")],
        shot_note="Screens from the app in development. They may change before release."),
    "splizo": dict(
        title="Splizo: easy video editor with optional AI help",
        desc="Splizo by KoolHippo LLC is a friendly video editor for creators with local captions, audio and color tools, and an optional AI assistant you can switch off. In development for Steam.",
        about=["Splizo is a video editor for creators who want to finish videos faster. Cut clips on a simple timeline, add music and titles, make captions on your own computer, and touch up audio and color.",
               "An optional AI assistant can suggest cuts, hooks and titles. You approve every change, and the editor works fully with AI turned off. Splizo is planned to include export settings for popular video and social platforms."],
        who="YouTubers, short-video creators, small businesses and anyone editing their own videos.",
        shots=[]),
    "kofio": dict(
        title="Kofio: cute coffee shop and roaster finder for Android",
        desc="Kofio by KoolHippo LLC is a free Android app that finds cafes, coffee roasters and bean shops near you, with Indie only and Open now filters, a coffee passport and walking coffee crawls. Coming soon to Google Play.",
        about=["Kofio finds coffee: cafes, roasters and bean shops, from big chains to small independent spots. Open the map to see what is nearby, filter to Indie only or Open now, or search any city or ZIP code before a trip.",
               "Each place shows today's hours and handy details like Wi-Fi, outlets and outdoor seating, with directions in one tap. Collect stamps in your coffee passport, keep private notes on places you love, and plan a walking coffee crawl. Place data comes from OpenStreetMap, and your location stays on your phone."],
        who="Coffee lovers, remote workers looking for a good table, and travelers in a new town.",
        shots=[]),
    "risey": dict(
        title="Risey: cute Android alarm clock that actually rings",
        desc="Risey by KoolHippo LLC is a free, cute Android alarm clock built to ring on time, with a sleepy hippo, wake-up missions and no ads while your alarm rings. Coming soon to Google Play.",
        about=["Risey is an alarm clock with one job done well: waking you up on time. It is built to ring from deep sleep, after your phone restarts, and when the clock changes for time zones or daylight saving time. A “Will my alarm ring?” check finds settings that could block your alarm and fixes them in one tap.",
               "A sleepy lavender hippo keeps mornings gentle, and wake-up missions like quick math or “Boop the hippo” make sure you are really up. Ads never appear while your alarm rings or for 30 minutes after you wake, and a one-time purchase removes them. Risey is planned in eight languages."],
        who="Heavy sleepers, early risers and anyone who has ever missed an alarm.",
        shots=[], phones=[("/img/shots/risey-list-v1.jpg", "Risey alarm list with the sleepy hippo and the next alarm at 7:00 AM"),
                          ("/img/shots/risey-ringing-v1.jpg", "Risey ringing screen with the hippo, a Snooze 9 min button and Dismiss")]),
    "centzo": dict(
        title="Centzo: cute, private expense tracker for Android",
        desc="Centzo by KoolHippo LLC is a free, cute expense tracker for Android. Log spending in seconds, see where your money goes, and keep your records on your phone with no account or bank login. Coming soon to Google Play.",
        about=["Centzo makes tracking money feel friendly. Log spending and income in a few taps, set a monthly goal, and a tiny hippo shows how the month is going. Insights show spending by category and the last six months at a glance.",
               "Your records stay on your phone. There is no account, no sign-in and no bank connection. Add an app lock if you like, and save a backup file or a CSV export whenever you want. Centzo is planned in eight languages, with light and dark looks."],
        who="Anyone who wants a simple, private way to see where their money goes, without linking a bank.",
        shots=[], phones=[("/img/shots/centzo-home-v1.jpg", "Centzo home screen showing money spent this month, a spending goal ring and recent expenses"),
                          ("/img/shots/centzo-insights-v1.jpg", "Centzo insights screen with a spending by category chart"),
                          ("/img/shots/centzo-dark-v1.jpg", "Centzo home screen in dark mode")]),
    "glugly": dict(
        title="Glugly: cute water reminder app for Android",
        desc="Glugly by KoolHippo LLC is a free, cute water-drinking reminder for Android. Kaba the hippo's pool fills up as you drink, with gentle reminders, streaks and a 30-day calendar. Coming soon to Google Play.",
        about=["Glugly helps you drink enough water, with a little help from Kaba the hippo. Kaba sits in a pool that fills up every time you log a drink, and changes mood with your pace, from sleepy and thirsty to happily splashing.",
               "Gentle reminders arrive only while you are awake and step back after you drink. Streaks, a weekly chart and a 30-day calendar show your progress, and your drink history stays on your phone. Glugly is a wellness reminder, not a medical device, and gives no medical advice."],
        who="Anyone who forgets to drink water during a busy day.",
        shots=[], phones=[("/img/shots/glugly-today-v1.jpg", "Glugly today screen with Kaba the hippo floating in a pool and one-tap cup buttons"),
                          ("/img/shots/glugly-history-v1.jpg", "Glugly history screen with streaks, a weekly chart and a 30-day calendar")]),
}

APP_FAQ = [
    ("When will {name} be released?", "{name} is in development. We have not announced a release date yet. The store link will appear on this page when it launches."),
    ("How much will {name} cost?", "We have not announced a price yet. Pricing will be shown on the store page before you can buy."),
    ("Which platforms will {name} support?", "{name} is planned for {plats}. Platforms may change before release."),
    ("Who makes {name}?", "{name} is made and published by KoolHippo LLC, an independent software company in Alabama, United States."),
]
# Free, ad-supported Android apps answer the price and data questions differently.
PHONE_FAQ = [
    APP_FAQ[0],
    ("How much will {name} cost?", "{name} is planned to be free to download, with a small ad. An optional one-time purchase removes the ads. Prices are shown in Google Play before you buy."),
    ("Does {name} collect my data?", "What you save in {name} stays on your phone. The free version shows ads from Google AdMob, which may collect device information to show and measure ads, and you can change your ad choices in the app. The full details are in the {name} Privacy Policy."),
    APP_FAQ[3],
]

SITE_FAQ = [
    ("What is KoolHippo LLC?", "KoolHippo LLC is a small, independent software company in Alabama, United States, founded by Wesly Goris. We make cute, simple apps for your PC and your phone."),
    ("What apps does KoolHippo make?", "For PC: Kurotone (manga-style art and drawing practice, also planned for Android), Kiramote (emote maker), Pochipad (gamepad desktop control), Hipplo (hippo desktop pet), Stackzo (build helper for block builds), Bopzo (music player with listening stats) and Splizo (video editor with optional AI help). For Android phones: Kofio (coffee shop finder), Risey (alarm clock), Centzo (expense tracker) and Glugly (water reminder)."),
    ("Can I get KoolHippo apps yet?", "Not yet. All of our apps are in development. Store links for Steam and Google Play will appear on each app's page when it launches."),
    ("Do KoolHippo apps collect my data?", "Our apps are designed to keep your files and records on your device, and we do not sell personal data. Our PC apps have no ads. Our free Android apps show a small ad from Google AdMob, which may collect device information to show ads, and each one has its own privacy policy that explains it."),
    ("Do KoolHippo apps use AI?", "Some apps may offer optional AI features, such as Splizo's editing assistant. They are off unless you turn them on, and we disclose AI use on each store page."),
    ("How do I contact KoolHippo?", "Email support@koolhippo.com. We answer support, business and press questions ourselves."),
    ("Does KoolHippo have a Discord server?", 'Yes! Join the KoolHippo Discord at <a href="/discord">koolhippo.com/discord</a> to chat with us, see early previews and share ideas for each app. It is free to join.'),
]


def faq_html(items, hid):
    rows = "".join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f'<section class="faq" aria-labelledby="{hid}"><h2 id="{hid}">Questions and answers</h2>{rows}</section>'


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": _re.sub(r"<[^>]+>", "", a)}} for q, a in items]}


def support_html(a):
    """Help and support block: Google Play and Steam both ask for a support link and a privacy link."""
    links = app_legal(a)
    subject = a["name"].replace(" ", "%20") + "%20support"
    feedback = ("<li>In the app, open <strong>Settings</strong> and tap <strong>Send feedback</strong> to tell us what you like or what to fix. It opens an email you can read before sending.</li>"
                if a.get("phone") else "")
    return f"""<section class="support card" id="support" aria-labelledby="support-h">
    <h2 id="support-h">Help and support</h2>
    <p>Questions, ideas or something not working? Email us and a real person at KoolHippo will answer, usually within two business days.</p>
    <p><a class="btn" href="mailto:{CONTACT}?subject={subject}">Email {a['name']} support</a></p>
    <p>Prefer to chat? Ask in the <a href="{DISCORD}">KoolHippo Discord</a>, where each app has its own channel.</p>
    <ul class="ticks">{feedback}<li>Tell us your device, its system version and the app version, plus what you expected to happen.</li><li>Please never send passwords or payment details by email.</li></ul>
    <p class="support-links"><a href="{links['privacy']}">{a['name']} Privacy Policy</a><a href="{links['terms']}">{a['name']} Terms of Use</a><a href="/contact.html#accessibility">Accessibility</a></p>
  </section>"""


def app_pages():
    for i, a in enumerate(APPS):
        L = LONG[a["id"]]
        plats = " and ".join(a["plats"])
        faqs = [(q.format(name=a["name"]), ans.format(name=a["name"], plats=plats))
                for q, ans in (PHONE_FAQ if a.get("phone") else APP_FAQ)] + L.get("faq_extra", [])
        feats = "".join(f"<li>{f}</li>" for f in a["feats"])
        about = "".join(f"<p>{t}</p>" for t in L["about"])
        shots = "".join(f'  <figure class="shot {c}"><img src="{src}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}"></figure>'
                        + "\n" for src, w, h, alt, c in L["shots"])
        if L["shots"] and L.get("shot_note"):
            shots += f'  <p class="shot-note">{L["shot_note"]}</p>\n'
        if L.get("phones"):
            shots += ('  <div class="phones">' + "".join(
                f'<figure class="phone"><img src="{src}" width="540" height="1171" loading="lazy" decoding="async" alt="{alt}"></figure>'
                for src, alt in L["phones"]) + "</div>\n"
                + '  <p class="shot-note">Screens from the app in development. They may change before release.</p>\n')
        others = "".join(f'<li><a href="/{o["id"]}.html">{icon(o["id"], 40)}<span>{o["name"]}</span></a></li>' for o in APPS if o is not a)
        ld_app = software_ld()[i]
        ld_app["description"] = L["desc"]
        crumbs = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Apps", "item": SITE + "/apps"},
            {"@type": "ListItem", "position": 3, "name": a["name"], "item": f"{SITE}/{a['id']}"}]}
        credit = ('<p class="note">Kofio place data &copy; OpenStreetMap contributors, available under the Open Database License (ODbL).</p>'
                  if a["id"] == "kofio" else "")
        page(f"{a['id']}.html", L["title"], L["desc"], f"""<section class="wrap app-page">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/apps.html">Apps</a> <span aria-hidden="true">/</span> <span aria-current="page">{a['name']}</span></nav>
  <header class="app-hero">
    {icon(a['id'], 128).replace(' loading="lazy"', ' fetchpriority="high"')}
    <div>
      <h1>{a['name']} {jp(a)}</h1>
      <p class="tagline">{a['line']}</p>
      {tags(a)}
    </div>
  </header>
  {demo_html(a)}
  <div class="app-body">
    {about}
    <p><strong>Made for:</strong> {L['who']}</p>
    <h2>Planned features</h2>
    <ul class="ticks">{feats}</ul>
  </div>
{shots}  {faq_html(faqs, 'faq-h')}
  {support_html(a)}
  <h2 class="more-h">More from KoolHippo</h2>
  <ul class="more-apps">{others}</ul>
  <p class="note">{a['name']} is in development and not on sale yet. Names, features and platforms may change before release. {a['name']} is a trademark of KoolHippo LLC.</p>
  {credit}{f'<p class="note">{L["notice"]}</p>' if L.get("notice") else ""}
</section>""", extra_ld=[ld_app, crumbs, faq_ld(faqs)], nav_current="apps.html",
             og=f"og-{a['id']}-v1.jpg", og_alt=f"{a['name']} by KoolHippo LLC: {a['line']} {a['status']}.")


def legal_pages():
    """Each Android app's own Privacy Policy and Terms, from docs/app-legal/<id>-<kind>.md."""
    import md
    made = []
    for a in APPS:
        for kind, label in (("privacy", "Privacy Policy"), ("terms", "Terms of Use")):
            src = LEGAL_DIR / f"{a['id']}-{kind}.md"
            if not src.exists():
                continue
            title, body = md.convert(src.read_text(encoding="utf-8"))
            fname = f"{a['id']}-{kind}.html"
            other = ("terms", "Terms of Use") if kind == "privacy" else ("privacy", "Privacy Policy")
            page(fname, f"{a['name']} {label}",
                 f"{label} for {a['name']}, an app by KoolHippo LLC.",
                 f"""<section class="wrap narrow legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/{a['id']}.html">{a['name']}</a> <span aria-hidden="true">/</span> <span aria-current="page">{label}</span></nav>
  <div class="legal-head">{icon(a['id'], 56)}<h1>{title}</h1></div>
{body}
  <p class="meta">See also: <a href="{app_legal(a)[other[0]]}">{a['name']} {other[1]}</a> &middot; <a href="/privacy.html">KoolHippo LLC Privacy Policy</a> &middot; Questions: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
</section>""", nav_current="privacy.html" if kind == "privacy" else "terms.html", canon_path=f"/{a['id']}/{kind}")
            made.append(f"{a['id']}/{kind}")
    return made

# ---------- Quellio: a business tool sold only on AWS Marketplace ----------
# Kept apart from the games and apps on purpose: it is not in APPS, the nav, the footer, the home page,
# the apps list or llms.txt. Its own legal pages come from docs/quellio/*.md.
NEMU_DIR = pathlib.Path(__file__).parent.parent / "docs" / "quellio"
NEMU_PITCH = ("Quellio helps engineers investigate incidents across multiple clouds from one interface, "
              "with AI-assisted explanations supported by operational evidence.")
NEMU_HIGHLIGHTS = [
    ("Evidence first", "Every suggested cause links to the deploy, cloud change, log line or cost record behind it."),
    ("Everything on one timeline", "Deploys, Kubernetes rollouts, cloud changes and logs from around the alarm, side by side."),
    ("A person decides", "Quellio suggests fixes and can draft them for review. It never changes your cloud on its own."),
]
NEMU_TRUST = [
    ("Runs where you run it", "Your own cloud account, your own server with Docker or Kubernetes, or a Linux or Windows PC. Your data stays in your environment. It is never sent to KoolHippo."),
    ("Read-only by default", "Connects to AWS with a read-only IAM role you create, so it never needs your access keys. GitLab uses a token you create, read-only unless you allow drafted fixes."),
    ("AI only if you want it", "AI is off by default. If you turn it on, incident details go to the AI service you choose, under your own account, with secrets and personal data masked first."),
]
NEMU_STEPS = [
    ("Install", "Run Quellio in your own environment: Docker, Kubernetes, Linux or Windows."),
    ("Connect", "Add a read-only cloud role, GitLab and your alert tools. Choose where alerts go."),
    ("Investigate", "When an alarm fires, open its card to see the likely causes, the evidence and a suggested next step."),
]
NEMU_SHOTS = [
    ("incident", 1280, 800, "A Quellio incident card ranking likely causes, with the evidence for each, a suggested fix and a Security Watch panel"),
    ("not-sure", 1280, 889, "Quellio saying Not sure yet when the evidence is weak, with a list of what to check next"),
    ("security", 1280, 800, "Quellio Security Watch listing risky cloud changes"),
    ("costs", 1280, 800, "The Quellio cost view showing spend, a month-end estimate and a cost spike linked to changes"),
]
NEMU_PHONE_CROPS = {"incident": (604, 472), "not-sure": (604, 258), "security": (612, 542), "costs": (514, 350)}
# Quellio website demo (App/Dev is building it, owner 2026-12-19). Keep None until App/Dev + the owner approve the
# link; then the "Try the demo" button appears. The demo follows the 14-day trial rules; never call it "uncrackable".
QUELLIO_DEMO = "/demos/quellio/"  # demos-repo PR 6, try-quellio.html 0.1.0 (sha256 a7c8bd27...)
NEMU_FAQ = [
    ("What is Quellio?", "Quellio is incident investigation software for DevOps, SRE and platform teams. When a cloud alarm fires, it brings together the related deploys, cloud changes, logs, security warnings and cost data, and suggests the most likely causes with the evidence behind each one."),
    ("Is Quellio available now?", "Not yet. Quellio is in development and not on sale. We are inviting a small number of U.S. teams to try it early. Email us if your team would like to be one of them."),
    ("How much will it cost?", "Pricing will be announced at launch."),
    ("Where does Quellio run?", "In your own environment: your own cloud account, your own server with Docker or Kubernetes, or a Linux or Windows PC. Your data stays in your environment. It is never sent to KoolHippo. Alerts go only where you send them."),
    ("What does it work with?", "AWS first, including Amazon CloudWatch alarms and AWS CloudTrail. It also works with Kubernetes, GitLab, and alerts from tools such as Prometheus Alertmanager and Grafana. Microsoft Azure and Google Cloud support is in preview."),
    ("Does it replace our monitoring tools?", "No. Quellio works alongside the monitoring you already have. It helps your team investigate the alarms those tools raise."),
    ("What access does Quellio need?", "Read-only access to your cloud, through an IAM role you create, so it never needs your access keys. GitLab connects with a token you create. Read-only by default. Allow merge requests only if you want drafted fixes, and a person always approves them."),
    ("Does Quellio use AI?", "Only if you turn it on. AI is off by default, and the built-in rules suggest likely causes without it. If you turn on AI, incident details go to the AI service you choose under your own account, with secrets and personal data masked first. AI suggestions can be wrong, so your team reviews them."),
    ("Does Quellio sell or share my data?", "No. Your data stays in your environment. It is never sent to KoolHippo. Quellio has no ads, trackers or telemetry. See the Quellio Privacy Policy for details."),
    ("How do I get help?", f"Email {CONTACT}. A real person at KoolHippo LLC answers, usually within two business days."),
]

def quellio_pages():
    import md
    made = []
    kinds = (("privacy", "Privacy Policy"), ("terms", "Terms of Use"), ("security", "Security"))
    for kind, label in kinds:
        title, body = md.convert((NEMU_DIR / f"quellio-{kind}.md").read_text(encoding="utf-8"))
        page(f"quellio-{kind}.html", f"Quellio {label}", f"{"How Quellio keeps your AWS account and data safe" if kind == "security" else label + " for Quellio"}, incident investigation software by KoolHippo LLC.",
             f"""<section class="wrap narrow legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/quellio">Quellio</a> <span aria-hidden="true">/</span> <span aria-current="page">{label}</span></nav>
  <div class="legal-head"><img src="/img/quellio/quellio-icon-256.png" width="56" height="56" alt=""><h1>{title}</h1></div>
{body}
  <p class="meta">See also: {" &middot; ".join(f'<a href="/quellio/{k}">Quellio {l}</a>' for k, l in kinds if k != kind)} &middot; Questions: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
</section>""", nav_current="", canon_path=f"/quellio/{kind}")
        made.append(f"quellio/{kind}")
    icon_img = ('<img class="nemu-icon" src="/img/quellio/quellio-icon-256.png" srcset="/img/quellio/quellio-icon-512.png 2x" '
                'width="128" height="128" alt="" fetchpriority="high">')
    # Phones get a close-up crop of the same screen, so the text stays readable at 320-430px wide.
    def shot(n, w, h, alt, lazy=True):
        pw, ph = NEMU_PHONE_CROPS[n]
        return (f'<figure class="shot"><picture><source media="(max-width:40em)" srcset="/img/quellio/quellio-{n}-phone-v1.jpg" '
                f'width="{pw}" height="{ph}"><img src="/img/quellio/quellio-{n}-v3.jpg" width="{w}" height="{h}"'
                f'{" loading=\"lazy\"" if lazy else ""} decoding="async" alt="{alt}"></picture></figure>')
    highlights = "".join(f'<li><h3>{h}</h3><p>{t}</p></li>' for h, t in NEMU_HIGHLIGHTS)
    trust = "".join(f'<li><h3>{h}</h3><p>{t}</p></li>' for h, t in NEMU_TRUST)
    steps = "".join(f'<li><h3>{h}</h3><p>{t}</p></li>' for h, t in NEMU_STEPS)
    pilot = f"mailto:{CONTACT}?subject=Quellio%20early%20access"
    desc = ("Quellio by KoolHippo LLC helps engineers investigate cloud incidents from one place. It suggests likely causes "
            "with the evidence behind them. Runs in your own environment. In development.")
    ld_app = {"@type": "SoftwareApplication", "name": "Quellio", "applicationCategory": "DeveloperApplication",
              "operatingSystem": "Linux, Windows, Docker, Kubernetes", "url": SITE + "/quellio", "description": desc,
              "image": SITE + "/img/quellio/quellio-icon-512.png", "publisher": {"@id": SITE + "/#org"}}
    page("quellio.html", "Quellio: cloud incidents, explained", desc, f"""<section class="nemu-hero">
  <div class="wrap center">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/cloud-security">Cloud &amp; Security</a> <span aria-hidden="true">/</span> <span aria-current="page">Quellio</span></nav>
    {icon_img}
    <h1>Quellio</h1>
    <p class="nemu-headline">Know why it broke.</p>
    <p class="lead">{NEMU_PITCH}</p>
    <p class="cta"><a class="btn light" href="{pilot}">Request early access</a><a class="btn ghost" href="#how">See how it works</a></p>
    <p class="nemu-status">In development. Not on sale yet.</p>
    {shot(*NEMU_SHOTS[0], lazy=False)}
  </div>
</section>

<section class="tile white" aria-labelledby="why-h">
  <div class="wrap center">
    <p class="eyebrow">Why Quellio</p>
    <h2 id="why-h" class="tile-title small">One alarm. Every clue.</h2>
    <p class="tile-sub">An alarm tells you something is wrong, but not why. Quellio puts the recent deploys, cloud changes, logs and costs next to it, so your on-call engineer starts with answers to check, not five consoles.</p>
    <ul class="nemu-grid">{highlights}</ul>
  </div>
</section>

<section class="tile light" aria-labelledby="inv-h">
  <div class="wrap wide split nemu-split">
    <div class="split-text">
      <p class="eyebrow">Investigation</p>
      <h2 id="inv-h" class="tile-title small">Honest about what it knows.</h2>
      <p class="tile-sub">Quellio ranks the likely causes and shows how strong the evidence is for each one. When the evidence is weak, it says &ldquo;Not sure yet&rdquo; and lists what to check next.</p>
      <p class="caption">Built-in rules work without AI. AI explanations are off until you turn them on.</p>
    </div>
    {shot(*NEMU_SHOTS[1])}
  </div>
</section>

<section class="tile dark" aria-labelledby="sec-h">
  <div class="wrap wide split nemu-split flip">
    <div class="split-text">
      <p class="eyebrow">Security Watch</p>
      <h2 id="sec-h" class="tile-title small">Bad deploy, or something else?</h2>
      <p class="tile-sub">Every incident checks the cloud changes around it and flags common risky ones, like root account use, audit logging turned off, ports opened to the internet and new access keys.</p>
      <p class="caption">Security Watch adds context to your investigation. It is not a replacement for dedicated security products or audits.</p>
    </div>
    {shot(*NEMU_SHOTS[2])}
  </div>
</section>

<section class="tile light" aria-labelledby="cost-h">
  <div class="wrap wide split nemu-split">
    <div class="split-text">
      <p class="eyebrow">Cost</p>
      <h2 id="cost-h" class="tile-title small">Spot the spike. See the change.</h2>
      <p class="tile-sub">Daily spend by service, month-end estimates and cost spikes linked to the changes made around them. The same screen suggests ways to save that your team can review.</p>
      <p class="caption">Suggestions are estimates. Your team decides what to change.</p>
    </div>
    {shot(*NEMU_SHOTS[3])}
  </div>
</section>

<section class="tile white" aria-labelledby="mgr-h">
  <div class="wrap wide split nemu-split flip">
    <div class="split-text">
      <p class="eyebrow">For engineers and managers</p>
      <h2 id="mgr-h" class="tile-title small">The right view for each role.</h2>
      <p class="tile-sub">Engineers get the full evidence, timeline and logs. IT managers get impact, cost, trends and printable reports, without raw logs.</p>
      <p class="caption">Role-based access is enforced on the server, with a tamper-evident audit log.</p>
    </div>
    <div class="phones"><figure class="phone"><img src="/img/quellio/quellio-phone-v3.jpg" width="540" height="919" loading="lazy" decoding="async" alt="The Quellio manager overview on a phone"></figure></div>
  </div>
</section>

<section class="tile dark" id="privacy" aria-labelledby="trust-h">
  <div class="wrap center">
    <p class="eyebrow">Privacy and control</p>
    <h2 id="trust-h" class="tile-title small">Your cloud. Your data. Your call.</h2>
    <ul class="nemu-grid">{trust}</ul>
    <p class="links nemu-links"><a href="/quellio/security">How Quellio keeps you safe</a><a href="/quellio/privacy">Privacy Policy</a></p>
  </div>
</section>

<section class="tile white" id="how" aria-labelledby="how-h">
  <div class="wrap center">
    <p class="eyebrow">How it works</p>
    <h2 id="how-h" class="tile-title small">Set up in your own environment.</h2>
    <ol class="nemu-grid nemu-steps">{steps}</ol>
    <p class="nemu-works"><strong>Works with</strong> AWS, Kubernetes, GitLab, Docker, Linux and Windows. Alerts to Slack, Microsoft Teams or email. Microsoft Azure and Google Cloud support is in preview.</p>
  </div>
</section>

<section class="tile light" id="demo" aria-labelledby="demo-h">
  <div class="wrap center">
    <p class="eyebrow">Free demo</p>
    <h2 id="demo-h" class="tile-title small">See it for yourself.</h2>
    <p class="tile-sub">Take a guided tour of Quellio in your browser, with made-up practice incidents, costs and security warnings. No sign-in, nothing to install, and nothing to connect.</p>
    {f'<p class="cta"><a class="btn" href="{QUELLIO_DEMO}">Try it in your browser</a></p>' if QUELLIO_DEMO else '<p class="links"><span class="soon-tag">Free demo coming soon</span></p>'}
    <p class="caption">The demo is read-only and uses made-up data. To try Quellio on your own cloud, request early access below.</p>
  </div>
</section>

<section class="nemu-cta" aria-labelledby="cta-h">
  <div class="wrap center">
    {icon_img.replace(' fetchpriority="high"', ' loading="lazy"')}
    <h2 id="cta-h">Be one of the first teams.</h2>
    <p class="lead">We are inviting a small number of U.S. DevOps, SRE and platform teams to try Quellio early and tell us what works.</p>
    <p class="cta"><a class="btn light" href="{pilot}">Request early access</a></p>
  </div>
</section>

<section class="wrap narrow">
  {faq_html(NEMU_FAQ, 'faq-h')}
  <section class="support card" id="support" aria-labelledby="support-h">
    <h2 id="support-h">Help and support</h2>
    <p>Questions, or something not working? Email us and a real person at KoolHippo LLC will answer, usually within two business days.</p>
    <p><a class="btn" href="mailto:{CONTACT}?subject=Quellio%20support">Email Quellio support</a></p>
    <ul class="ticks"><li>Found a security problem? Email <a href="mailto:security@koolhippo.com">security@koolhippo.com</a>. See <a href="/quellio/security">how Quellio keeps you safe</a>.</li><li>Please never send passwords, access keys or tokens by email.</li></ul>
    <p class="support-links"><a href="/quellio/privacy">Quellio Privacy Policy</a><a href="/quellio/terms">Quellio Terms of Use</a><a href="/quellio/security">Quellio Security</a><a href="/contact.html#accessibility">Accessibility</a></p>
  </section>
  <p class="shot-note">Screens from Quellio in development, using its built-in practice data. They may change before release.</p>
  <p class="note">Quellio is made by KoolHippo LLC, Madison, AL. It is in development and not on sale yet. Features may change before release. Quellio is a trademark of KoolHippo LLC. AWS and Amazon Web Services are trademarks of Amazon.com, Inc. or its affiliates. Kubernetes, GitLab, Docker, Linux, Windows, Microsoft Azure, Microsoft Teams, Google Cloud and Slack are trademarks of their respective owners. KoolHippo LLC is not affiliated with, endorsed by or sponsored by these companies.</p>
</section>""", extra_ld=[ld_app, faq_ld(NEMU_FAQ)], nav_current="cloud-security.html",
         og="og-quellio-v1.jpg", og_alt="Quellio by KoolHippo LLC: know why it broke. Cloud incident investigation, in development.")
    return made

# ---------- Cloud & Security: business tools for AWS cloud and security teams ----------
# A separate hub, kept apart from the Steam and Android games and apps: not in APPS, the nav, the home page, the apps
# list or llms.txt; its only site-wide entry point is the "For business" footer link. Rules (owner, 2026-12-15): never
# claim "certified", "FedRAMP", "compliant", "SOC 2", "audited" or "approved by any agency"; never name agencies or
# competitors; say "helps meet" and "coming to AWS Marketplace". Other tools stay off the site until their legal review.
CLOUD_DIR = pathlib.Path(__file__).parent.parent / "docs" / "cloud-security"
CLOUD_TOOLS = [
    dict(id="quellio", name="Quellio", line="Incident investigation for cloud teams",
         icon='<img src="/img/quellio/quellio-icon-256.png" srcset="/img/quellio/quellio-icon-512.png 2x" width="88" height="88" alt="" loading="lazy" decoding="async">',
         intro="When an alarm fires, Quellio gathers the alarms, logs, recent deploys and cloud changes, and suggests in plain English what most likely happened and what to check next, with the evidence behind it.",
         feats=["Built for AWS: Amazon CloudWatch alarms, AWS CloudTrail and cost data, plus Kubernetes and GitLab",
                "Security Watch flags risky changes like open ports, new admin rights and logging turned off",
                "Every suggestion shows its evidence, and a person approves every fix",
                "Cost tracking, spike alerts and suggested ways to save",
                "Read-only access by default, with a tamper-evident audit log"],
         links=[("/quellio", "About Quellio"), ("/quellio/security", "Quellio security")]),
]
CLOUD_POINTS = [
    ("Runs in your own environment", "Your AWS account, your servers or your own computers. Your data stays in your environment. It is never sent to KoolHippo."),
    ("Read-only by default", "Our tools connect through IAM roles you create, never with your access keys, and ask for more only when you turn a feature on."),
    ("A person decides", "Tools explain and suggest. Fixes are drafts a person approves, and nothing in your cloud changes on its own."),
    ("Shows the evidence", "Every finding links to the CloudTrail event, deploy, log line or cost record behind it."),
]


def cloud_security_pages():
    import md
    title, body = md.convert((CLOUD_DIR / "cloud-security-trust.md").read_text(encoding="utf-8"))
    page("cloud-security-trust.html", "Cloud & Security Trust",
         "How KoolHippo cloud and security tools, including Quellio, keep your data in your own environment.",
         f"""<section class="wrap narrow legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/cloud-security">Cloud &amp; Security</a> <span aria-hidden="true">/</span> <span aria-current="page">Trust</span></nav>
  <div class="legal-head"><img src="/img/apps/koolhippo-v3-256.png" width="56" height="56" alt=""><h1>{title}</h1></div>
{body}
  <p class="meta">See also: <a href="/cloud-security">Cloud &amp; Security</a> &middot; <a href="/quellio/security">Quellio security</a> &middot; Questions: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
</section>""", nav_current="cloud-security.html", canon_path="/cloud-security/trust")
    cards = ""
    for t in CLOUD_TOOLS:
        feats = "".join(f"<li>{f}</li>" for f in t["feats"])
        links = "".join(f'<a class="btn{" ghost" if i else ""}" href="{u}">{l}</a>' for i, (u, l) in enumerate(t["links"]))
        cards += f"""  <section class="card" id="{t['id']}" aria-labelledby="{t['id']}-h">
    <div class="app-hero">{t['icon']}<div><h2 id="{t['id']}-h">{t['name']}</h2><p class="tagline">{t['line']}</p>
      <p class="tags"><span class="pill soon">Coming soon</span><span class="pill">In development</span></p></div></div>
    <p>{t['intro']}</p>
    <ul class="ticks">{feats}</ul>
    <p class="cta">{links}</p>
  </section>
"""
    points = "".join(f"<li><strong>{h}.</strong> {t}</li>" for h, t in CLOUD_POINTS)
    desc = "KoolHippo Cloud & Security: tools for AWS cloud and security teams that run in your own environment. Quellio explains AWS alarms, security changes and costs. Your data is never sent to KoolHippo."
    page("cloud-security.html", "Cloud & Security for AWS teams", desc, f"""<section class="wrap app-page">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">Cloud &amp; Security</span></nav>
  <header class="app-hero">
    <img src="/img/apps/koolhippo-v3-512.png" width="128" height="128" alt="" fetchpriority="high">
    <div>
      <h1>Cloud &amp; Security</h1>
      <p class="tagline">Tools for AWS cloud and security teams. They run in your own environment, and your data is never sent to KoolHippo.</p>
      <p class="tags"><span class="pill">For businesses</span><span class="pill">AWS</span><span class="pill">Security</span></p>
    </div>
  </header>
  <div class="app-body">
    <p>This is the business side of KoolHippo LLC: software for the people who keep AWS running and secure. It is separate from our games and creative apps, which you can find on the <a href="/apps.html">Apps page</a>.</p>
    <h2>How we build cloud and security tools</h2>
    <ul class="ticks">{points}</ul>
  </div>
  <h2 class="more-h">Products</h2>
{cards}  <section class="support card" id="trust" aria-labelledby="trust-h">
    <h2 id="trust-h">Trust and security</h2>
    <p>Buying for a team? See how our tools handle access, data and AI, or ask for our security packet with architecture, data flow and permission details.</p>
    <p class="cta"><a class="btn" href="/cloud-security/trust">How we keep you safe</a><a class="btn ghost" href="mailto:{CONTACT}?subject=Cloud%20%26%20Security%20packet">Ask for the security packet</a></p>
  </section>
  <p class="note">KoolHippo LLC &middot; Madison, AL &middot; <a href="mailto:{CONTACT}">{CONTACT}</a></p>
  <p class="note">These tools are in development and not on sale yet. Features may change before release. They help you meet your own security requirements; your organization decides whether they fit its rules. Quellio is a trademark of KoolHippo LLC. AWS, Amazon CloudWatch and AWS CloudTrail are trademarks of Amazon.com, Inc. or its affiliates; Kubernetes and GitLab are trademarks of their owners. KoolHippo LLC is not affiliated with or endorsed by these companies.</p>
</section>""", nav_current="cloud-security.html")

# ---------- WordPress Products: Quitzo, Tattlo, Nulbo, Darnzo (DRAFT, owner 2026-12-19) ----------
# Do NOT merge until App/Dev and the owner say the products are ready. Rules: no prices, no "certified",
# "compliant" or "guaranteed" claims, say "helps", every product is "in development, not on sale yet".
# Demo buttons stay off (None) until each demo link is approved; then put the https link in WP_DEMOS.
# DRAFT 2026-12-19: each product now links to its own demo page at /demos/<id>/ (built by wp_demo_pages below).
WP_DEMOS = {"quitzo": "/demos/quitzo/", "tattlo": "/demos/tattlo/", "nulbo": "/demos/nulbo/", "darnzo": "/demos/darnzo/"}
WP_PRODUCTS = [
    dict(id="quitzo", name="Quitzo", kind="Plugin for WooCommerce stores", line="Auto-renewal rules, handled with care.",
         short="Clear renewal terms and one-click cancel for subscription stores.",
         sub="Quitzo helps subscription stores show clear renewal terms at checkout, get the customer's consent and let people cancel online in one click, with a record of every step.",
         feats=["Clear renewal terms and a required consent box at checkout",
                "A one-click online cancel page. No phone call, no extra steps",
                "An evidence log of terms, consents and cancellations you can export",
                "A health check that points out what to fix"],
         caption="Built around U.S. auto-renewal and click-to-cancel rules, including California and New York. Quitzo is a tool, not legal advice.",
         shot=("quitzo-cancel", 1414, 1271, 900, 493, "A Quitzo cancel page in a sample store, with a Cancel subscription button for each plan"),
         demo_kind="Free browser demo", demo_note="Opens a sample store in your browser. Nothing to install."),
    dict(id="tattlo", name="Tattlo", kind="For plugin and theme makers", line="Security reports, on time.",
         short="Keeps track of EU Cyber Resilience Act reporting clocks.",
         sub="The EU Cyber Resilience Act brings tight reporting clocks for software sold in the EU. Tattlo tracks each clock, drafts each report from what you know and keeps your records in one place.",
         feats=["Countdowns for the 24-hour early warning, 72-hour notification and final report",
                "Report drafts, ready for you to review and send",
                "A get-prepared checklist, plus your products and records in one place"],
         caption="Tattlo helps you prepare. It never sends anything for you, and it is not legal advice.",
         shot=("tattlo-overview", 1600, 1117, 900, 336, "The Tattlo overview with the next reporting deadline, a countdown and a get-prepared checklist"),
         demo_kind="Free browser demo", demo_note="Opens a sample plugin shop in your browser. Nothing to install."),
    dict(id="nulbo", name="Nulbo", kind="For WordPress agencies", line="Is that premium plugin the real thing?",
         short="Checks that premium plugins and themes are genuine copies.",
         sub="Nulbo compares the premium plugins and themes on a client site with the genuine releases you bought, and flags pirated (&ldquo;nulled&rdquo;) copies and the hidden code they often carry.",
         feats=["Read-only: it reads files and changes nothing",
                "Plain-English findings, file by file",
                "Client-ready reports from the Windows app",
                "A free Nulbo Check plugin for WordPress"],
         caption="Nulbo reports known warning signs. A clear result does not guarantee that a site is free of malware.",
         shot=("nulbo-report", 1600, 1343, 900, 383, "A Nulbo Check report on a sample site, listing changed files and hidden code found in a pirated plugin copy"),
         demo_kind="Free browser demo", demo_note="Opens a made-up client site in your browser. Nothing to install."),
    dict(id="darnzo", name="Darnzo", kind="Windows app for site rescue", line="White screen? Find the cause.",
         short="Finds what crashed a WordPress site and helps bring it back.",
         sub="Darnzo connects to a broken site over SFTP, finds the plugin or theme behind the crash and walks you through switching it off safely.",
         feats=["Finds the plugin or theme behind a fatal error",
                "Safety alerts, like leftover config backups and PHP files in uploads",
                "Checks every plugin and theme before a PHP upgrade",
                "You approve every change"],
         caption="Use Darnzo only on sites you own or have permission to work on.",
         shot=("darnzo-overview", 1600, 699, 900, 416, "Darnzo showing that a sample plugin is crashing a bakery site, with a Switch it off button"),
         demo_kind="Free demo for Windows", demo_note="Comes with a made-up broken site to practice on."),
]
# Launch order (App/Dev 2026-12-19, after rival research): Quitzo, Nulbo, Darnzo, Tattlo.
WP_PRODUCTS.sort(key=lambda p: ["quitzo", "nulbo", "darnzo", "tattlo"].index(p["id"]))
WP_HOW = [
    ("Try it first", "Every product has a free demo with made-up sample sites, so you never connect a real site to try it."),
    ("Tell us what you think", "Each demo ends with a short feedback email. You choose whether to send it. We ask everyone, offer no rewards and quote people only with their yes."),
    ("No accounts, no tracking", "No sign-ups to try a demo, and this website has no trackers or ads."),
]
WP_FAQ = [
    ("Are these products available now?", "Not yet. Quitzo, Tattlo, Nulbo and Darnzo are in development and not on sale. Free demos will be offered here first."),
    ("How much will they cost?", "Pricing will be announced at launch."),
    ("Do the demos need a server?", "No. The browser demos run a sample WordPress site inside your own browser. The Darnzo demo is a Windows app with a made-up site to practice on."),
    ("Is my data sent to KoolHippo?", "No. The demos use made-up sample data, and feedback is only sent if you send the email yourself."),
    ("Are these legal or security services?", "No. They are software tools that help you do the work. They are not legal advice, and no tool can promise a site is free of every problem."),
    ("How do I get help?", f"Email {CONTACT}. A real person at KoolHippo LLC answers, usually within two business days."),
]


def wordpress_page():
    def shot(p):
        n, w, h, pw, ph, alt = p["shot"]
        return (f'<figure class="shot"><picture><source media="(max-width:40em)" srcset="/img/wordpress/{n}-phone-v1.jpg" '
                f'width="{pw}" height="{ph}"><img src="/img/wordpress/{n}-v1.jpg" width="{w}" height="{h}" '
                f'loading="lazy" decoding="async" alt="{alt}"></picture></figure>')
    def wp_icon(pid, size, cls=""):
        two = pathlib.Path(__file__).parent.parent / "img" / "wordpress" / f"{pid}-icon-512.png"
        srcset = f' srcset="/img/wordpress/{pid}-icon-512.png 2x"' if two.exists() else ""
        return (f'<img{" class=\"" + cls + "\"" if cls else ""} src="/img/wordpress/{pid}-icon-256.png"{srcset} '
                f'width="{size}" height="{size}" alt="" loading="lazy" decoding="async">')
    def demo(p):
        url = WP_DEMOS.get(p["id"])
        if url:
            return (f'<p class="links"><a href="{url}" rel="noopener">Try the {p["demo_kind"].lower()}<span class="sr"> of {p["name"]}</span></a>'
                    f'<a href="mailto:{CONTACT}?subject={p["name"]}%20question">Ask a question</a></p>'
                    f'<p class="caption">{p["demo_note"]} {p["caption"]}</p>')
        return (f'<p class="links"><span class="soon-tag">{p["demo_kind"]} coming soon</span>'
                f'<a href="mailto:{CONTACT}?subject={p["name"]}%20question">Ask a question<span class="sr"> about {p["name"]}</span></a></p>'
                f'<p class="caption">{p["caption"]}</p>')
    jump = "".join(f'<li><a href="#{p["id"]}">{wp_icon(p["id"], 56)}<span><strong>{p["name"]}</strong>'
                   f'<span class="oss-mini-line">{p["short"]}</span></span></a></li>' for p in WP_PRODUCTS)
    themes = ["white", "light", "white", "light"]
    tiles = ""
    for i, p in enumerate(WP_PRODUCTS):
        feats = "".join(f"<li>{f}</li>" for f in p["feats"])
        tiles += f"""
<section class="tile {themes[i]}" id="{p['id']}" aria-labelledby="{p['id']}-h">
  <div class="wrap wide split nemu-split{' flip' if i % 2 else ''}">
    <div class="split-text">
      {wp_icon(p['id'], 88, 'tile-icon')}
      <p class="eyebrow">{p['kind']}</p>
      <h2 id="{p['id']}-h" class="tile-title small">{p['name']}</h2>
      <p class="tile-sub">{p['line']} {p['sub']}</p>
      <ul class="ticks wp-ticks">{feats}</ul>
      {demo(p)}
    </div>
    {shot(p)}
  </div>
</section>"""
    how = "".join(f'<li><h3>{h}</h3><p>{t}</p></li>' for h, t in WP_HOW)
    desc = ("WordPress products from KoolHippo LLC: Quitzo, Tattlo, Nulbo and Darnzo. Tools for WooCommerce stores, "
            "plugin makers and agencies, each with a free demo. In development.")
    items = [{"@type": "SoftwareApplication", "name": p["name"], "description": p["short"],
              "applicationCategory": "BusinessApplication",
              "operatingSystem": "Windows" if p["id"] == "darnzo" else "WordPress",
              "url": SITE + "/wordpress#" + p["id"], "image": SITE + f"/img/wordpress/{p['id']}-icon-256.png",
              "publisher": {"@id": SITE + "/#org"}} for p in WP_PRODUCTS]
    page("wordpress.html", "WordPress Products", desc, f"""<section class="nemu-hero wp-hero">
  <div class="wrap center">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">WordPress Products</span></nav>
    <h1>WordPress Products</h1>
    <p class="nemu-headline">Small tools for the people who build the web.</p>
    <p class="lead">Four focused tools for WooCommerce stores, plugin makers and agencies. Each one comes with a free demo, so you can try it before anything else.</p>
    <p class="nemu-status">In development. Not on sale yet.</p>
    <nav aria-label="WordPress products"><ul class="oss-mini wp-jump">{jump}</ul></nav>
  </div>
</section>
{tiles}

<section class="tile dark" aria-labelledby="how-h">
  <div class="wrap center">
    <p class="eyebrow">How the demos work</p>
    <h2 id="how-h" class="tile-title small">Try it. Then tell us.</h2>
    <ul class="nemu-grid">{how}</ul>
  </div>
</section>

<section class="wrap narrow">
  {faq_html(WP_FAQ, 'faq-h')}
  <section class="support card" id="support" aria-labelledby="support-h">
    <h2 id="support-h">Questions?</h2>
    <p>Email us and a real person at KoolHippo LLC will answer, usually within two business days.</p>
    <p><a class="btn" href="mailto:{CONTACT}?subject=WordPress%20products">Email KoolHippo</a></p>
    <ul class="ticks"><li>Found a security problem? Email <a href="mailto:security@koolhippo.com">security@koolhippo.com</a>.</li><li>Please never send passwords or site logins by email.</li></ul>
  </section>
  <p class="shot-note">Screens from our products in development, on made-up sample sites. They may change before release.</p>
  <p class="note">Quitzo, Tattlo, Nulbo and Darnzo are made by KoolHippo LLC, Madison, AL. They are in development and not on sale yet. Features may change before release. Quitzo, Tattlo, Nulbo and Darnzo are trademarks of KoolHippo LLC. WordPress is a trademark of the WordPress Foundation. WooCommerce is a trademark of its owner. Windows is a trademark of the Microsoft group of companies. KoolHippo LLC is not affiliated with, endorsed by or sponsored by these organizations.</p>
</section>""", extra_ld=[*items, faq_ld(WP_FAQ)], nav_current="")


# ---------- Demo pages: /demos/quitzo/, /demos/nulbo/, /demos/tattlo/, /demos/darnzo/ (DRAFT, owner 2026-12-19) ----------
# Sources: KoolHippoLLC/demos-repo (quitzo PR 2, nulbo PR 1, tattlo PR 3, darnzo PR 5). Quellio's demo page is the
# self-contained try-quellio.html at /demos/quellio/ (demos-repo PR 6). Do NOT merge until the owner OKs the demos.
# Wording rules: no prices, no "certified", "compliant" or "guaranteed", no partner claims, no rival names,
# say "suggests"/"helps", city + ZIP only.
WPD_DIR = pathlib.Path(__file__).parent.parent / "docs" / "wordpress-demos"
def _playground_link(pid):
    """Quitzo and Nulbo: the whole demo travels inside one WordPress Playground link (no hosting needed)."""
    f = WPD_DIR / f"{pid}-playground-link.txt"
    link = f.read_text(encoding="utf-8").strip()
    assert link.startswith("https://playground.wordpress.net/#"), f
    return link
# Tattlo: Playground loads blueprint.json + the demo zip from /demos/tattlo/ (CORS header in netlify.toml).
TATTLO_PLAYGROUND = "https://playground.wordpress.net/?blueprint-url=https://koolhippo.com/demos/tattlo/blueprint.json"
# Darnzo is a Windows app. Keep both None until App/Dev sends the signed build + video and the owner OKs them.
DARNZO_DOWNLOAD = None
DARNZO_VIDEO = None
WPD_STEPS = {
    "quitzo": ["Press <strong>Try the demo</strong>. A sample subscription store opens on a <strong>Start here</strong> page.",
               "Buy a sample plan and see the renewal terms and the consent box at checkout.",
               "Cancel the plan online in one click, then open the store owner view to see the evidence log.",
               "Finish on the short feedback form."],
    "nulbo": ["Press <strong>Try the demo</strong>. A made-up client site opens with three sample premium plugins and a theme.",
              "Tick the box and press <strong>Check plugins and themes</strong>.",
              "See which copies do not match the official release, and why. Two of them are planted pirated copies with harmless sample code.",
              "Finish on the <strong>Send feedback</strong> card."],
    "tattlo": ["Press <strong>Try the demo</strong>. A sample plugin shop opens on the Tattlo overview.",
               "Open the running sample case and watch its 24-hour and 72-hour clocks.",
               "Look at the report drafts, the get-prepared checklist and the records.",
               "Use <strong>Send feedback</strong> when you are done."],
    "darnzo": ["Download the free Windows demo and unzip it. There is nothing to install.",
               "Open the made-up broken site that comes with it: a bakery site with a white screen.",
               "Press <strong>Check site</strong>. Darnzo suggests the plugin behind the crash and shows safety alerts.",
               "Try the PHP upgrade check, then finish on the <strong>Send feedback</strong> card."],
}
WPD_TITLES = {"quitzo": "Try Quitzo in your browser", "nulbo": "Try Nulbo in your browser",
              "tattlo": "Try Tattlo in your browser", "darnzo": "Try the Darnzo demo for Windows"}


def wp_demo_pages():
    links = {"quitzo": _playground_link("quitzo"), "nulbo": _playground_link("nulbo"), "tattlo": TATTLO_PLAYGROUND}
    for p in WP_PRODUCTS:
        pid, name = p["id"], p["name"]
        n, w, h, pw, ph, alt = p["shot"]
        shot = (f'<figure class="shot"><picture><source media="(max-width:40em)" srcset="/img/wordpress/{n}-phone-v1.jpg" '
                f'width="{pw}" height="{ph}"><img src="/img/wordpress/{n}-v1.jpg" width="{w}" height="{h}" '
                f'loading="lazy" decoding="async" alt="{alt}"></picture></figure>')
        steps = "".join(f"<li>{t}</li>" for t in WPD_STEPS[pid])
        fb = f'mailto:{CONTACT}?subject={name}%20demo%20feedback'
        if pid == "darnzo":
            video = (f'<p class="cta"><a class="btn" href="{DARNZO_VIDEO}" rel="noopener">Watch the demo video</a></p>' if DARNZO_VIDEO else
                     f'<div class="card demo-video" role="img" aria-label="Placeholder for the Darnzo demo video">'
                     f'<p class="eyebrow">Demo video</p><p><span class="soon-tag">Video coming soon</span></p>'
                     f'<p class="caption">A short walk-through of Darnzo checking a made-up broken site.</p></div>')
            dl = (f'<p class="cta"><a class="btn" href="{DARNZO_DOWNLOAD}" download>Download the free demo for Windows</a></p>' if DARNZO_DOWNLOAD else
                  '<p class="links"><span class="soon-tag">Windows download coming soon</span></p>')
            action = f"""<section class="tile dark" id="video" aria-labelledby="video-h">
  <div class="wrap center">
    <h2 id="video-h" class="tile-title small">See it in action.</h2>
    {video}
  </div>
</section>
<section class="tile light" id="download" aria-labelledby="download-h">
  <div class="wrap center">
    <p class="eyebrow">Free demo for Windows</p>
    <h2 id="download-h" class="tile-title small">Download Darnzo.</h2>
    <p class="tile-sub">For 64-bit Windows. Comes with a made-up broken site to practice on, so you never need to connect a real site to try it.</p>
    {dl}
    <p class="caption">Windows may show a warning because the demo is not code-signed yet. Please keep your protection turned on. Use Darnzo only on sites you own or have permission to work on.</p>
  </div>
</section>"""
            how_note = "The demo is a Windows app. It never connects to a site unless you add one."
        else:
            action = f"""<section class="tile light" id="try" aria-labelledby="try-h">
  <div class="wrap center">
    <p class="eyebrow">Free browser demo</p>
    <h2 id="try-h" class="tile-title small">One click. Nothing to install.</h2>
    <p class="cta"><a class="btn" href="{links[pid]}" rel="noopener noreferrer">Try the demo<span class="sr"> of {name}</span></a></p>
    <p class="caption">Opens WordPress Playground, a free WordPress that runs only inside your own browser. No sign-up and no server. The sample site disappears when you close the tab, and nothing you type is sent to us. The first load can take up to a minute.</p>
  </div>
</section>"""
            how_note = "The demo uses made-up sample data and contains no paid features."
        body = f"""<section class="nemu-hero wp-hero">
  <div class="wrap center">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/wordpress#{pid}">WordPress Products</a> <span aria-hidden="true">/</span> <span aria-current="page">{name} demo</span></nav>
    <img class="tile-icon" src="/img/wordpress/{pid}-icon-256.png" width="96" height="96" alt="">
    <h1>{WPD_TITLES[pid]}</h1>
    <p class="nemu-headline">{p['line']}</p>
    <p class="lead">{p['sub']}</p>
    <p class="nemu-status">Free demo. In development, not on sale yet.</p>
  </div>
</section>
{action}
<section class="tile white" aria-labelledby="see-h">
  <div class="wrap wide split nemu-split">
    <div class="split-text">
      <p class="eyebrow">What you will see</p>
      <h2 id="see-h" class="tile-title small">A short tour.</h2>
      <ol class="ticks wp-ticks">{steps}</ol>
      <p class="caption">{how_note} {p['caption']}</p>
    </div>
    {shot}
  </div>
</section>
<section class="wrap narrow">
  <section class="support card" id="feedback" aria-labelledby="fb-h">
    <h2 id="fb-h">Tell us how it went</h2>
    <p>Good or bad, we want to hear it. The button opens an email in your own mail app. Nothing is sent unless you send it.</p>
    <p><a class="btn" href="{fb}">Send feedback</a></p>
    <ul class="ticks"><li>We ask everyone, offer no rewards and quote people only with their yes.</li><li>Please never send passwords or site logins by email.</li></ul>
  </section>
  <p class="shot-note">Screens from {name} in development, on a made-up sample site. They may change before release.</p>
  <p class="note">{name} is made by KoolHippo LLC, Madison, AL 35758, and is a trademark of KoolHippo LLC. It is in development and not on sale yet. {name} is a tool, not legal or security advice. WordPress is a trademark of the WordPress Foundation; WordPress Playground is a free WordPress.org project. {"Windows is a trademark of the Microsoft group of companies. " if pid == "darnzo" else ""}KoolHippo LLC is not affiliated with, endorsed by or sponsored by these organizations.</p>
</section>"""
        (OUT / "demos" / pid).mkdir(parents=True, exist_ok=True)
        ldp = {"@type": "SoftwareApplication", "name": name + " demo", "description": p["short"],
               "applicationCategory": "BusinessApplication",
               "operatingSystem": "Windows" if pid == "darnzo" else "WordPress",
               "url": SITE + f"/demos/{pid}/", "publisher": {"@id": SITE + "/#org"}}
        page(f"demos/{pid}/index.html", f"{name} demo", f"Try the free {name} demo from KoolHippo LLC. {p['short']} In development.",
             body, extra_ld=[ldp], nav_current="", canon_path=f"/demos/{pid}/")


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    oss_mini = "".join(
        f'<li><a href="/open-source.html#{o["id"]}">{oss_icon(o, 56)}<span><strong>{o["name"]}</strong>'
        f'<span class="oss-mini-line">{o["line"]}</span><span class="oss-mini-lic">{o["license"]} &middot; Free</span></span></a></li>' for o in OSS)
    icon_row = "".join(f'<li><a href="/{a["id"]}.html">{icon(a["id"], 72, a["name"])}</a></li>' for a in APPS)
    k = APP

    page("index.html", "Home",
         "KoolHippo LLC is an independent Alabama software studio making cute, simple apps for your PC and phone: Kurotone, Kiramote, Pochipad, Hipplo, Stackzo, Bopzo, Splizo, Kofio, Risey, Centzo and Glugly.",
         f"""<section class="hero">
  <div class="wrap center">
    <div class="hero-art" aria-hidden="true">{HERO_ART}</div>
    <h1>Small apps.<br><span class="grad">Big smiles.</span></h1>
    <p class="lead">KoolHippo LLC makes cute, simple apps for your PC and your phone.</p>
    <p class="cta"><a class="btn" href="#lineup">Meet the apps</a><a class="btn ghost" href="/about.html">About us</a></p>
    <p class="hero-news"><a href="{APP['kurotone']['demo']}"><span class="news-tag">New</span> Try the free Kurotone test demo for Windows</a></p>
    <nav aria-label="Our apps"><ul class="icon-row">{icon_row}</ul></nav>
    <p class="icon-row-note">{len(APPS)} apps on the way. All in development.</p>
  </div>
  <figure class="showcase"><img src="/img/showcase-v1-1320.png" srcset="/img/showcase-v1-1320.png 1320w, /img/showcase-v1.png 2640w"
    sizes="(min-width:100em) 60vw, (min-width:75em) 72rem, 100vw" width="1320" height="720" decoding="async"
    alt="A peek at KoolHippo apps in development: Risey's alarm screen, Kurotone manga styles, the Hipplo hippo, the Kiramote emote editor, and Centzo and Glugly on phones">
    <figcaption>Real screens from our apps in development.</figcaption></figure>
</section>

<section class="lineup" id="lineup" aria-labelledby="lineup-h">
  <div class="wrap wide">
    <div class="section-head">
      <p class="eyebrow">The line-up</p>
      <h2 id="lineup-h">Made for making things.</h2>
      <p>Drawing, streaming, listening, editing, coffee, mornings and a little bit of play. Every app is in development and not on sale yet.</p>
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
      <p class="links"><a href="/kurotone.html">Learn more<span class="sr"> about Kurotone</span></a><a href="{APP['kurotone']['demo']}">Try the free test demo<span class="sr"> of Kurotone</span></a><span class="soon-tag">Coming soon</span></p>
      <p class="caption">16 one-click styles planned, from clean anime lines to screentone and speed lines. The free test demo for Windows is an early build: bugs are possible, and Windows may show a warning because it is not code-signed yet.</p>
    </div>
    <figure class="shot shot-styles"><img src="/img/kurotone-styles.jpg" width="956" height="672" loading="lazy" decoding="async"
      alt="Four Kurotone styles applied to the same still life: screentone, cel shading, focus lines and clean anime lines"></figure>
  </div>
</section>

<section class="tile light reveal">
  <div class="wrap center">
    <h2 class="tile-title small">Practice that sticks.</h2>
    <p class="tile-sub">Timed gesture drawing, side-by-side practice and an accuracy score, planned for Kurotone.</p>
    <figure class="shot"><img src="/img/kurotone-gesture-v2.jpg" width="1280" height="504" loading="lazy" decoding="async"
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
    <figure class="shot"><picture><source media="(max-width:900px)" srcset="/img/kiramote-editor-phone.jpg" width="880" height="686">
      <img src="/img/kiramote-editor.jpg" width="1280" height="800" loading="lazy" decoding="async"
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
    <h2 class="tile-title small" id="next-h">Cozy, musical, quick and blocky.</h2>
    <p class="tile-sub">Four more apps in the works for your desktop.</p>
    <div class="next-grid four">
{next_card(k['hipplo'], 'mint')}
{next_card(k['stackzo'], 'sky')}
{next_card(k['bopzo'], 'peach')}
{next_card(k['splizo'], 'night')}
    </div>
  </div>
</section>

<section class="tile white reveal" id="phone" aria-labelledby="phone-h">
  <div class="wrap wide center">
    <p class="eyebrow">For your phone</p>
    <h2 class="tile-title small" id="phone-h">Little helpers for every day.</h2>
    <p class="tile-sub">Four free Android apps on the way to Google Play. Your data stays on your phone.</p>
    <div class="next-grid four">
{next_card(k['kofio'], 'latte')}
{next_card(k['risey'], 'peach')}
{next_card(k['centzo'], 'mint')}
{next_card(k['glugly'], 'sky')}
    </div>
  </div>
</section>

<section class="tile light reveal" id="open-source" aria-labelledby="oss-h">
  <div class="wrap wide center">
    <p class="eyebrow">Open source</p>
    <h2 class="tile-title small" id="oss-h">We give back, too.</h2>
    <p class="tile-sub">Free, open-source tools that anyone can use, study and improve.</p>
    <ul class="oss-mini">{oss_mini}</ul>
    <p><a class="btn ghost" href="/open-source.html">Explore open source</a></p>
  </div>
</section>

<section class="band reveal" aria-labelledby="values-h">
  <h2 id="values-h" class="sr">What we stand for</h2>
  <div class="wrap grid3 values">
    <div><h3>Private.</h3><p>Designed to keep your files and records on your device. We don't sell personal data.</p></div>
    <div><h3>Yours.</h3><p>What you make with our tools belongs to you.</p></div>
    <div><h3>Honest.</h3><p>Clear, upfront pricing. No ads in our PC apps, one small ad in free phone apps. Real support from the people who build it.</p></div>
  </div>
</section>

<div class="wrap narrow home-faq">
{faq_html(SITE_FAQ, 'home-faq-h')}
</div>

<section class="wrap center closing reveal">
  <h2>Made in Alabama.<br>Made with care.</h2>
  <p class="cta"><a class="btn" href="/contact.html">Say hello</a><a class="btn ghost" href="{DISCORD}">Join our Discord</a></p>
</section>""", extra_ld=[faq_ld(SITE_FAQ)])

    page("about.html", "About",
         "About KoolHippo LLC, an Alabama software company.",
         """<section class="wrap narrow">
  <h1>About KoolHippo LLC</h1>
  <p class="lead">KoolHippo LLC is a small, independent software company organized in the State of Alabama and founded by Wesly Goris.</p>
  <p>We make cute, simple software that feels good to use and doesn't get in the way. Our designs borrow from the
  playful style of Japanese apps and games, which is why our products have names like Kurotone and Kiramote.</p>
  <h2>What we make</h2>
  <ul class="ticks">
    <li><strong>PC apps on Steam</strong> for creative people: drawing, emotes, music, video editing and a cozy desktop pet. See <a href="/apps.html">Apps</a>.</li>
    <li><strong>Free Android apps on Google Play</strong> for everyday life: a coffee finder, an alarm clock, an expense tracker and a water reminder.</li>
    <li><strong>Games on Roblox</strong>, made with the same cute, friendly style.</li>
    <li><strong>Quellio</strong>, a cloud operations helper for businesses that explains AWS alarms. It is coming to AWS Marketplace, with Microsoft Azure and Google Cloud support planned. See <a href="/quellio">Quellio</a>.</li>
  </ul>
  <h2>How we work</h2>
  <ul class="ticks">
    <li>We build and test our own software, and we keep our apps small and fast.</li>
    <li>We plan to publish our apps under the KoolHippo LLC name on official stores such as Steam, Google Play, Roblox and AWS Marketplace.</li>
    <li>We follow each store's rules, including clear disclosure when any content was made with the help of AI tools.</li>
    <li>We answer support requests ourselves.</li>
    <li>We support the open-source community by sharing some of our software for free, with public source code. See <a href="/open-source.html">Open source</a>.</li>
  </ul>
  <h2>Company details</h2>
  <dl class="facts">
    <dt>Legal name</dt><dd>KoolHippo LLC</dd>
    <dt>Type</dt><dd>Limited liability company</dd>
    <dt>State</dt><dd>Alabama, United States</dd>
    <dt>Formed</dt><dd>December 9, 2026</dd>
    <dt>Alabama entity ID</dt><dd>001-290-406</dd>
    <dt>Location</dt><dd>Madison, Alabama 35758</dd>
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
      <div class="app-head"><h2>{a['name']}</h2>{jp(a)}</div>
      <p class="tagline">{a['line']}</p>
      {tags(a)}
      <p>{a['short']}</p>
      <ul class="ticks">{feats}</ul>
      <p><a class="more-link" href="/{a['id']}.html">More about {a['name']}<span aria-hidden="true"> &#8250;</span></a>{f' <a class="more-link" href="' + a['demo'] + '">Try the free test demo<span class="sr"> of ' + a['name'] + '</span><span aria-hidden="true"> &#8250;</span></a>' if a.get('demo') else ''}</p>
    </div>
  </article>""")
    jump = "".join(f'<li><a href="#{a["id"]}">{icon(a["id"], 32)}{a["name"]}</a></li>' for a in APPS)
    nl = "\n"
    page("apps.html", "Apps",
         "Apps in development at KoolHippo LLC: Kurotone, Kiramote, Pochipad, Hipplo, Stackzo, Bopzo and Splizo for Steam, and Kofio, Risey, Centzo and Glugly for Android on Google Play.",
         f"""<section class="wrap apps-page">
  <h1>Our apps</h1>
  <p class="lead">All of our apps are in development and not available yet. Store links will appear here when each one launches.</p>
  <nav aria-label="Jump to an app"><ul class="jump">{jump}</ul></nav>
{nl.join(details)}
  <p class="note">Names, features and platforms may change before release. We have not announced prices or release dates. Where an app uses AI, such as Splizo's optional assistant or AI-assisted translations, we will say so on its store page, as Steam requires. Stackzo is not an official Minecraft product and is not approved by or associated with Mojang or Microsoft; Minecraft is a trademark of Mojang Synergies AB. Other product names belong to their owners.</p>
</section>""", extra_ld=software_ld())
    app_pages()
    open_source_page()
    legal_made = legal_pages()
    nemu_made = quellio_pages()
    cloud_security_pages()
    wordpress_page()
    wp_demo_pages()

    SUPPORT_ROWS = "".join(
        f'<li>{icon(a["id"], 40)}<a class="support-name" href="/{a["id"]}.html#support">{a["name"]}</a>'
        f'<span class="support-sub"><a href="{app_legal(a)["privacy"]}">Privacy<span class="sr"> for {a["name"]}</span></a>'
        f'<a href="{app_legal(a)["terms"]}">Terms<span class="sr"> for {a["name"]}</span></a></span></li>' for a in APPS)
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
  <div class="card contact" id="discord">
    <h2>Discord</h2>
    <p>Chat with us and other fans, see early previews and share ideas. Each app has its own channel.</p>
    <p><a class="btn" href="{DISCORD}">Join the KoolHippo Discord</a></p>
    <p class="meta">Short link: <a href="/discord">koolhippo.com/discord</a></p>
  </div>
  <h2>Getting help faster</h2>
  <ul class="ticks">
    <li>Tell us which app and version you are using, and your operating system.</li>
    <li>Describe what you expected and what happened instead.</li>
    <li>Screenshots help a lot. Please don't send passwords or payment details by email.</li>
  </ul>
  <p>For privacy requests, such as asking what data we hold about you, write to the same address with "Privacy" in the subject line.</p>
  <h2 id="apps">Support for each app</h2>
  <ul class="support-list">{SUPPORT_ROWS}</ul>
  <h2 id="accessibility">Accessibility</h2>
  <p>We want everyone to be able to use this website, including people who use screen readers, keyboard navigation,
  zoom or reduced motion. We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA. If anything on
  the site is hard to use, email <a href="mailto:{CONTACT}">{CONTACT}</a> with "Accessibility" in the subject line and
  we will help and fix it.</p>
</section>""")

    APP_POLICY_LINKS = ", ".join(f'<a href="{app_legal(a)["privacy"]}">{a["name"]}</a>' for a in PHONE)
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
  device unless you choose to share or export them. We do not sell personal data. Our PC apps do not include advertising.</p>
  <p><strong>Free Android apps and ads.</strong> Our free Android apps (Kofio, Risey, Centzo and Glugly) show ads from Google AdMob.
  Google's ad software in those apps may collect your device's advertising ID, IP address (which can suggest an approximate location),
  device and app information, and how you interact with ads, to show and measure ads and prevent fraud. Where the law requires, the app asks for
  your consent first, and you can change your choice any time in the app's privacy choices. What you type or save in these apps, such as alarms,
  expenses, drinks, notes or your location, stays on your phone and is never given to advertisers. Each app has its own privacy policy with the
  details: {APP_POLICY_LINKS}. How Google uses data: <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a>.</p>
  <p><strong>Purchases in apps.</strong> Optional purchases, such as removing ads, are handled by Google Play or Steam. We never see your payment details.</p>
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
  <p>We do not sell personal information we hold. In our free Android apps, Google may use ad data to personalize ads where you allow it,
  which some state laws call "sharing" or targeted advertising; you can opt out at any time in the app's privacy choices or by resetting or
  deleting your advertising ID in your phone's settings. Residents of California and other states
  with privacy laws may ask what personal information we hold, and ask us to correct or delete it. We will not treat
  you differently for making a request.</p>
  <p><strong>Do Not Track.</strong> This website does not track visitors across sites over time, so it responds the same
  way whether or not your browser sends a Do Not Track or Global Privacy Control signal.</p>

  <h2>8. International users</h2>
  <p>KoolHippo LLC is based in the United States. If you contact us from another country, your information will be
  processed in the United States.</p>

  <h2>9. AI features</h2>
  <p>Some of our apps may offer optional AI features, such as Splizo's editing assistant. These features are off unless you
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
  <p>The KoolHippo name, the hippo logo, app names such as {", ".join(a["name"] for a in APPS)}, and the content of this
  site are owned by KoolHippo LLC; the app names are unregistered trademarks of KoolHippo LLC. Nothing here grants you a license to use them except as allowed by law. Other
  product names mentioned belong to their respective owners.</p>

  <h2>3. Apps and purchases</h2>
  <p>Apps listed as "coming soon" are not yet available. When an app is released, it will be offered
  through third-party stores such as Steam or Google Play, and that store's terms and refund policy will apply to your purchase in addition to the
  app's own terms or EULA. Our Android apps have their own terms of use, linked from each app's page.</p>

  <h2>4. Trademarks</h2>
  <p>Platform names such as Steam, Google Play, Android and Windows are trademarks of their owners and are used only to describe where our apps are planned to be available. We are not affiliated with or endorsed by those companies. All artwork, logos and illustrations on this site were created for KoolHippo LLC; no third-party logos are used.</p>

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

    (OUT / "favicon.svg").write_bytes(BRAND_SVG.read_bytes())
    
    apps_txt = "\n".join(f"- [{a['name']}]({SITE}/{a['id']}): {a['short']} Status: {a['status']}. Planned for {', '.join(a['plats'])}.{' Free test demo for Windows: ' + a['demo'] if a.get('demo') else ''}" for a in APPS)
    (OUT / "llms.txt").write_text(f"""# KoolHippo LLC

> KoolHippo LLC is a small, independent software company in Alabama, United States, founded by Wesly Goris. It makes cute, simple apps for PC (Steam) and Android phones (Google Play). All apps are in development and not available yet.

## Apps

{apps_txt}

## Open source

{chr(10).join(f"- [{o['name']}]({GH}{o['id']}): {o['line']} {o['short']} Free, {o['license_name']}. Available for {', '.join(o['plats'])}." for o in OSS)}
- [Open source at KoolHippo]({SITE}/open-source)

## Company

- [About]({SITE}/about): company details
- [Contact and support]({SITE}/contact): {CONTACT}
- [Discord community]({SITE}/discord): chat, early previews and feedback
- [Privacy Policy]({SITE}/privacy)
- [Terms of Use]({SITE}/terms)

## App privacy policies

{chr(10).join(f"- [{m.split('/')[0].title()} {'Privacy Policy' if m.endswith('privacy') else 'Terms of Use'}]({SITE}/{m})" for m in legal_made)}
""", encoding="utf-8")
    # IndexNow key (lets Bing, Yahoo, Yandex and others know right away when pages change)
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    # Google Search Console ownership file (keep it, or the site loses verification)
    (OUT / "google7a25043874be52f1.html").write_text("google-site-verification: google7a25043874be52f1.html", encoding="utf-8")
    # Search Console ownership file for the business Google account (koolhippollc), added 2026-12-14
    (OUT / "google7845add569f79860.html").write_text("google-site-verification: google7845add569f79860.html", encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://koolhippo.com/sitemap.xml\n")
    urls = "".join(f"<url><loc>{clean_url(f)}</loc><lastmod>2026-12-12</lastmod></url>" for f in [n for n, _ in NAV] + [a["id"] + ".html" for a in APPS]) + "".join(
        f"<url><loc>{SITE}/{m}</loc><lastmod>2026-12-12</lastmod></url>" for m in legal_made) + "".join(
        f"<url><loc>{SITE}/{m}</loc><lastmod>2026-12-15</lastmod></url>" for m in ["quellio", "wordpress"] + nemu_made) + "".join(
        f"<url><loc>{SITE}/demos/{d}/</loc><lastmod>2026-12-19</lastmod></url>" for d in ["quellio", "quitzo", "nulbo", "darnzo", "tattlo"])
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')


if __name__ == "__main__":
    build()
