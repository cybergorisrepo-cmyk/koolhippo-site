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
