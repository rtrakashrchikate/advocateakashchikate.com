# Ubersuggest site audit fixes (3 Dec 2026)

**Audit before fixes:** score 69. 707 URLs crawled: 195 OK, 511 "blocked", 1 broken. Issues: 513 errors, 191 warnings.

| Issue (count) | Cause | Action |
|---|---|---|
| page_allowed (501) | /wp-json/ REST and oEmbed URLs, advertised in every page head; robots.txt blocks /wp-json/ on purpose | Snippet 32 removes the REST, oEmbed and shortlink head links and the Link header. The REST API still works (200). |
| page_allowed (10) | Free-guide pages are noindex on purpose | None. Not a real issue. |
| have_broken_links_anchor (170) + response_code_4xx (1) | Cloudflare Email Obfuscation rewrites the footer email to /cdn-cgi/l/email-protection, which crawlers get as 404 | NOT CHANGED. Turning off the Cloudflare setting was blocked by the permission check. Owner decides. |
| content_count_words (2) | /blog/ index (105 words), /locations/ page (146 words) | /blog/: intro paragraph added via snippet 32. /locations/ (page 2745): "Which police and court handle a case from your area" section added (165 words). |
| title_long (5) | Rank Math titles over 60 characters | 3 shortened: post 3085, case notes 3209 and 3215. 2 kept: posts 2710 and 2923 (the BNS 103 pair, retitled 1 Dec; held 4 weeks for measurement). |
| seo_non_friendly_url (15) | Marathi/Hindi transliterated slugs and "mr-" prefixes | None. Changing URLs would need redirects and would lose rankings. |

**Backups:** advocateakashchikate.com-audit/backups/v18-ubersuggest-fixes/

**Undo:** deactivate snippet 32; restore the page and the meta from the backups.

**Update 3 Dec 2026** (owner: "Solve all the issues"): the BNS 103 pair was also shortened. It had been held for measurement.
- Post 2710: "Section 103(1) BNS (IPC 302): Punishment, Bailable or Not" (57 characters).
- Post 2923: "धारा 103(1) BNS क्या है? सज़ा और जमानत | 103 BNS in Hindi" (57 characters).
- Backups: posts-2710-before-title.json, posts-2923-before-title.json. The measurement baseline for these two pages restarts on 3 Dec.
