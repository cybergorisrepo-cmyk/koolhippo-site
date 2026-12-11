#!/usr/bin/env python3
"""Builds the static koolhippo.com site into the given output folder."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])
CONTACT = "koolhippollc@gmail.com"
UPDATED = "December 11, 2026"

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


import hashlib as _h, pathlib as _p
CSS_VER = _h.sha256((_p.Path(__file__).parent / "style.css").read_bytes()).hexdigest()[:10]


def page(fname, title, desc, body):
    links = "".join(
        f'<a href="/{"" if f == "index.html" else f}"{" aria-current=\"page\"" if f == fname else ""}>{n}</a>'
        for f, n in NAV)
    NOINDEX = '\n<meta name="robots" content="noindex">' if fname == "404.html" else ""
    full_title = "KoolHippo LLC" if fname == "index.html" else f"{title} | KoolHippo LLC"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self' data:; font-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#ffffff">{NOINDEX}
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={CSS_VER}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koolhippo.com/{'' if fname == 'index.html' else fname}">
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
      <div><h2 class="foot-h">Apps</h2><a href="/apps.html#kurotone">Kurotone</a><a href="/apps.html#kiramote">Kiramote</a><a href="/apps.html#pochipad">Pochipad</a></div>
      <div><h2 class="foot-h">Company</h2><a href="/about.html">About KoolHippo</a><a href="/contact.html">Contact &amp; support</a></div>
      <div><h2 class="foot-h">Legal</h2><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Use</a></div>
    </div>
    <div class="foot-base">
      <span>&copy; 2026 KoolHippo LLC. All rights reserved.</span>
      <span>An Alabama limited liability company &middot; United States</span>
    </div>
    <p class="tm">Steam is a trademark of Valve Corporation. Android is a trademark of Google LLC. Windows is a trademark of the Microsoft group of companies. These names are used only to describe the platforms our apps are planned for; KoolHippo LLC is not affiliated with or endorsed by these companies. App screenshots are of our own software in development and may change.</p>
  </div>
</footer>
</body>
</html>
"""
    (OUT / fname).write_text(html, encoding="utf-8")


APPS = [
    ("Kurotone", "黒トーン", "Desktop &amp; Android",
     "A manga-style art studio for turning sketches and photos into clean ink lines, screentones and "
     "cel shading, with practice tools such as gesture drawing sessions to help artists improve."),
    ("Kiramote", "キラモテ", "Desktop",
     "A sparkly emote maker for streamers and artists. Animate your own artwork with a simple keyframe "
     "editor and export emotes and badges in the sizes chat platforms ask for."),
    ("Pochipad", "ポチパッド", "Windows",
     "A gamepad toolkit for the desktop. Control your PC with a controller, and tidy up game windows "
     "with borderless, centering and cursor-lock tools."),
]


def app_cards(limit=None):
    out = []
    for name, jp, plat, text in APPS[:limit]:
        out.append(f"""<article class="card app">
  <div class="app-head"><h3>{name}</h3><span class="jp" lang="ja">{jp}</span></div>
  <p class="meta"><span class="pill soon">Coming soon</span><span class="pill">{plat}</span></p>
  <p>{text}</p>
</article>""")
    return "\n".join(out)


def build():
    OUT.mkdir(parents=True, exist_ok=True)

    page("index.html", "Home",
         "KoolHippo LLC is an independent Alabama software studio making cute, simple apps for artists, creators and players.",
         f"""<section class="hero">
  <div class="wrap center">
    <div class="hero-art" aria-hidden="true">{LOGO}</div>
    <h1>Small apps.<br><span class="grad">Big smiles.</span></h1>
    <p class="lead">KoolHippo LLC makes cute, simple software for artists, creators and players.</p>
    <p class="cta"><a class="btn" href="#kurotone">Meet the apps</a><a class="btn ghost" href="/about.html">About us</a></p>
  </div>
</section>

<section class="tile dark reveal" id="kurotone">
  <div class="wrap center">
    <p class="eyebrow">Planned for Steam and Android</p>
    <h2 class="tile-title">Kurotone</h2>
    <p class="tile-sub">Turn your sketches and photos into manga-style art.</p>
    <p class="links"><a href="/apps.html#kurotone">Learn more<span class="sr"> about Kurotone</span></a><span class="soon-tag">Coming soon</span></p>
    <figure class="shot shot-styles"><img src="/img/kurotone-styles.webp" width="956" height="672" loading="lazy" decoding="async"
      alt="Four Kurotone styles applied to the same still life: screentone, cel shading, focus lines and clean anime lines"></figure>
    <p class="caption">16 one-click styles planned, from clean anime lines to screentone and speed lines.</p>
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
  <div class="wrap center">
    <p class="eyebrow">Planned for Steam</p>
    <h2 class="tile-title">Kiramote</h2>
    <p class="tile-sub">Your art. Now it sparkles.</p>
    <p class="links"><a href="/apps.html#kiramote">Learn more<span class="sr"> about Kiramote</span></a><span class="soon-tag">Coming soon</span></p>
    <figure class="shot"><picture><source media="(max-width:900px)" srcset="/img/kiramote-editor-phone.webp" width="880" height="686">
      <img src="/img/kiramote-editor.webp" width="1280" height="800" loading="lazy" decoding="async"
      alt="Kiramote editor cleaning up a cute cat emote with live dark and light chat previews"></picture></figure>
    <p class="caption">Clean up, animate and export emotes from your own artwork. Designed to work offline, without uploading your art.</p>
  </div>
</section>

<section class="tile light reveal" id="pochipad">
  <div class="wrap center">
    <p class="eyebrow">Planned for Steam</p>
    <h2 class="tile-title">Pochipad</h2>
    <p class="tile-sub">Your couch. Your PC. One controller.</p>
    <p class="links"><a href="/apps.html#pochipad">Learn more<span class="sr"> about Pochipad</span></a><span class="soon-tag">Coming soon</span></p>
    <div class="pad-wrap"><svg class="pad" viewBox="0 0 400 240" role="img" aria-label="Illustration of a game controller">
  <defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9b8cff"/><stop offset="1" stop-color="#f48fb8"/></linearGradient></defs>
  <path d="M110 40h180c45 0 70 30 82 80l14 60c8 35-25 55-50 35l-40-35H104l-40 35c-25 20-58 0-50-35l14-60c12-50 37-80 82-80z" fill="url(#pg)"/>
  <rect x="88" y="90" width="20" height="60" rx="5" fill="#fff"/><rect x="68" y="110" width="60" height="20" rx="5" fill="#fff"/>
  <circle cx="300" cy="96" r="12" fill="#fff"/><circle cx="326" cy="120" r="12" fill="#fff" opacity=".85"/>
  <circle cx="274" cy="120" r="12" fill="#fff" opacity=".85"/><circle cx="300" cy="144" r="12" fill="#fff"/>
  <circle cx="160" cy="160" r="18" fill="#1d1b2e" opacity=".25"/><circle cx="240" cy="160" r="18" fill="#1d1b2e" opacity=".25"/>
  <circle cx="200" cy="84" r="7" fill="#fff" opacity=".7"/>
</svg></div>
    <p class="caption">Drive your Windows desktop with a gamepad, plus borderless and window tools for games.</p>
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

<section class="wrap center closing reveal">
  <h2>Made in Alabama.<br>Made with care.</h2>
  <p><a class="btn" href="/contact.html">Say hello</a></p>
</section>""")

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

    page("apps.html", "Apps",
         "Apps in development at KoolHippo LLC: Kurotone (planned for Steam and Android), Kiramote and Pochipad.",
         """<section class="wrap">
  <h1>Our apps</h1>
  <p class="lead">All of our apps are in development and not on sale yet. Store links will appear here when each one launches.</p>

  <article class="app-detail" id="kurotone">
    <div class="app-head"><h2>Kurotone</h2><span class="jp" lang="ja">黒トーン</span></div>
    <p class="meta"><span class="pill soon">Coming soon</span><span class="pill">Steam (PC)</span><span class="pill">Android</span></p>
    <p>A manga-style art studio. Open a sketch or photo and turn it into clean ink lines, screentone or cel shading in one click, then practice drawing it yourself.</p>
    <ul class="ticks">
      <li>16 line-art styles, including clean anime lines, bold manga ink, screentone, cel shading and speed or focus lines.</li>
      <li>Practice mode with a side-by-side guide, timer and accuracy score.</li>
      <li>Gesture drawing sessions using your own reference folders.</li>
      <li>Pen pressure and eraser support, and export to PNG, PSD and SVG.</li>
    </ul>
  </article>

  <article class="app-detail" id="kiramote">
    <div class="app-head"><h2>Kiramote</h2><span class="jp" lang="ja">キラモテ</span></div>
    <p class="meta"><span class="pill soon">Coming soon</span><span class="pill">Steam (PC)</span></p>
    <p>A sparkly emote maker for streamers and artists. Animate your own artwork with a simple keyframe editor.</p>
    <ul class="ticks">
      <li>Remove backgrounds, touch up edges and add a sticker outline or shadow.</li>
      <li>Animate with ready-made presets or your own keyframes.</li>
      <li>Export every size popular chat platforms ask for, checked against their file limits.</li>
      <li>Designed to work offline. Your art stays on your computer unless you export or share it.</li>
    </ul>
  </article>

  <article class="app-detail" id="pochipad">
    <div class="app-head"><h2>Pochipad</h2><span class="jp" lang="ja">ポチパッド</span></div>
    <p class="meta"><span class="pill soon">Coming soon</span><span class="pill">Steam (Windows)</span></p>
    <p>A gamepad toolkit for the Windows desktop.</p>
    <ul class="ticks">
      <li>Move the mouse, click, scroll and type with a controller.</li>
      <li>Window tools for games: borderless windows, ultrawide centering and cursor lock.</li>
      <li>Designed to pause itself while full-screen games and anti-cheat software run.</li>
      <li>Designed to need no drivers and no admin rights.</li>
    </ul>
  </article>
  <p class="note">Names, features and platforms may change before release. Other product names belong to their owners.</p>
</section>""")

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
</section>""")

    page("privacy.html", "Privacy Policy",
         "Privacy Policy for KoolHippo LLC's website and apps.",
         f"""<section class="wrap narrow legal">
  <h1>Privacy Policy</h1>
  <p class="meta">Effective date: {UPDATED} &middot; Last updated: {UPDATED}</p>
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
  reasonable measures to protect information, but no method of transmission or storage is completely secure.</p>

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

  <h2>9. Changes</h2>
  <p>We may update this policy. We'll change the date at the top when we do, and significant changes will be noted on this page.</p>

  <h2>10. Contact</h2>
  <p>KoolHippo LLC, Alabama, United States. Email: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
</section>""")

    page("terms.html", "Terms of Use",
         "Terms of Use for the KoolHippo LLC website.",
         f"""<section class="wrap narrow legal">
  <h1>Terms of Use</h1>
  <p class="meta">Last updated: {UPDATED}</p>
  <p>These terms apply to your use of the koolhippo.com website, operated by KoolHippo LLC, an Alabama limited
  liability company. By using this site, you agree to these terms. Each of our apps comes with its own end user license agreement (EULA), which governs your use of
  that app.</p>

  <h2>1. Using this site</h2>
  <p>You may browse this site for personal, non-commercial purposes. Please don't misuse it, for example by trying
  to break its security, overload it, or copy its content for resale.</p>

  <h2>2. Intellectual property</h2>
  <p>The KoolHippo name, the hippo logo, app names such as Kurotone, Kiramote and Pochipad, and the content of this
  site are owned by KoolHippo LLC; the app names are unregistered trademarks of KoolHippo LLC. Nothing here grants you a license to use them except as allowed by law. Other
  product names mentioned belong to their respective owners.</p>

  <h2>3. Apps and purchases</h2>
  <p>Apps listed as "coming soon" are not yet available for purchase. When an app is released, it will be sold
  through third-party stores, and that store's terms and refund policy will apply to your purchase in addition to the
  app's EULA.</p>

  <h2>4. Trademarks</h2>
  <p>Platform names such as Steam, Android and Windows are trademarks of their owners and are used only to describe where our apps are planned to be available. We are not affiliated with or endorsed by those companies. All artwork, logos and illustrations on this site were created for KoolHippo LLC; no third-party logos are used.</p>

  <h2>5. Links to other sites</h2>
  <p>This site may link to stores and other websites we don't control. We aren't responsible for their content or practices.</p>

  <h2>6. Disclaimer</h2>
  <p>This site is provided "as is" and "as available", without warranties of any kind, to the fullest extent
  permitted by law.</p>

  <h2>7. Limitation of liability</h2>
  <p>To the fullest extent permitted by law, KoolHippo LLC will not be liable for any indirect, incidental, special or
  consequential damages arising from your use of this site.</p>

  <h2>8. Governing law</h2>
  <p>These terms are governed by the laws of the State of Alabama, United States, without regard to its conflict of
  law rules. Any dispute about this site will be handled in the state or federal courts located in Alabama. If any part of
  these terms is found unenforceable, the rest stays in effect.</p>

  <h2>9. Changes</h2>
  <p>We may update these terms from time to time. The date at the top shows the latest version.</p>

  <h2>10. Contact</h2>
  <p>Questions? Email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
</section>""")

    page("404.html", "Page not found", "Page not found.",
         """<section class="wrap narrow center">
  <h1>Page not found</h1>
  <p class="lead">This hippo wandered off. Let's get you back home.</p>
  <p><a class="btn" href="/">Go to the home page</a></p>
</section>""")

    (OUT / "favicon.svg").write_text(LOGO.replace('class="logo" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""), encoding="utf-8")
    
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://koolhippo.com/sitemap.xml\n")
    urls = "".join(f"<url><loc>https://koolhippo.com/{'' if f == 'index.html' else f}</loc></url>" for f, _ in NAV)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')


if __name__ == "__main__":
    build()
