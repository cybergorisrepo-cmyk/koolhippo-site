# Getting koolhippo.com into search engines (free)

The site already has what search engines read: a unique title and description
on every page, canonical links, Open Graph share tags and image,
schema.org structured data (Organization, WebSite, SoftwareApplication),
`sitemap.xml`, `robots.txt` (allows every crawler, including Googlebot,
Bingbot and Applebot) and `llms.txt` for AI search.

Sign-ups are free and are done by the owner in their own browser.

## 1. Google Search Console (Google)
1. Go to https://search.google.com/search-console and sign in with the
   KoolHippo Google account.
2. Add property -> **Domain** -> `koolhippo.com`.
3. Google shows a TXT record (`google-site-verification=...`). In GoDaddy:
   My Products -> koolhippo.com -> DNS -> Add New Record -> Type **TXT**,
   Name **@**, Value = the text Google gave, TTL default. Save.
   **Only add this new TXT record. Never edit or delete the MX, SPF/DMARC TXT,
   DKIM or autodiscover records (they run the company email).**
4. Back in Search Console press Verify (can take a few minutes up to a day).
5. Sitemaps -> enter `sitemap.xml` -> Submit.
6. URL inspection -> `https://koolhippo.com/` -> Request indexing.

## 2. Bing Webmaster Tools (Bing, Microsoft Copilot, Yahoo, DuckDuckGo)
1. Go to https://www.bing.com/webmasters and sign in.
2. Choose **Import from Google Search Console** (after step 1 is verified).
   This copies the site and sitemap, no DNS change needed.
3. Bing's index also feeds Yahoo and DuckDuckGo, so no separate sign-up.

## 3. Apple (Safari, Siri, Spotlight)
Apple has no sign-up. Applebot crawls on its own, and `robots.txt` allows it.

## Good habits
- When pages change, update `<lastmod>` in the sitemap (build.py does it).
- When an app launches, add its store link on the Apps page; links from
  Steam pages back to koolhippo.com help ranking.
- New results take days to weeks to appear. That is normal.

## Status (2026-12-14)
- Google Search Console: on 2026-12-14 neither the business account nor the
  owner's other Google accounts had the property, so the 2026-12-12 note was
  wrong. The business account (koolhippollc) now verifies the URL-prefix
  property `https://koolhippo.com/` with the HTML file
  `google7845add569f79860.html`. The older file `google7a25043874be52f1.html`
  is kept in case another account uses it. build.py writes both; never remove them.
- Bing Webmaster Tools: site and sitemap imported from Google.
- IndexNow key file: `7c1e9b4a2f6d48e3a05b91c7d2e4f8a6.txt` (build.py writes it).
  After a big change, open this address once to tell Bing, Yahoo, Yandex,
  Seznam and Naver right away:
  `https://api.indexnow.org/indexnow?url=https://koolhippo.com/&key=7c1e9b4a2f6d48e3a05b91c7d2e4f8a6`

## Free listings that link back to koolhippo.com (owner signs up)

Ready-to-paste text for each listing is in [LAUNCH-LISTINGS.md](LAUNCH-LISTINGS.md).
Do these with the KoolHippo LLC name, the logo, the one-line description
"Independent Alabama software studio making cute, simple apps for artists,
creators and players" and the link https://koolhippo.com.
1. LinkedIn company page (free) for KoolHippo LLC.
2. GitHub profile: set the website field to https://koolhippo.com.
3. Social profiles you actually use (YouTube, X, Instagram, TikTok, Bluesky):
   put https://koolhippo.com in each bio. Same name everywhere.
4. Crunchbase free company profile.
5. At launch: Steam developer/publisher page (homepage link), each Steam
   store page's website link, Google Play developer page for Kurotone,
   Product Hunt launch, AlternativeTo and SaaSHub app listings.

Skip: Google Business Profile, Apple Maps (Business Connect) and Bing Places.
They are for businesses that meet customers in person; an online-only
software company isn't eligible, and a home address would become public.
Avoid paid link schemes or "submit to 1,000 directories" services; search
engines penalise them.
