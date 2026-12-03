# Weeks 2–3 changes (3 Dec 2026)

Owner approvals: "Q1–Q8 yes", "titles ok", fees "yes" (remove), specialist "you decide".

| Item | Live change | Undo |
|---|---|---|
| Q1 | New site icon: media 3253 (original "AC" monogram). The old icon (media 2205) file was missing (404). | Set site_icon back to 2205 |
| Q2 | CSP line in the .htaccess "Security Headers" block: added static.cloudflareinsights.com (script-src) and cloudflareinsights.com (connect-src). The original line is in backups/v16-before-week2/htaccess-csp-line-before.txt. W3TC's CSP feature is disabled and is not the source of the header; its keys were briefly set and then reverted to empty. | Remove the two hosts from that line |
| Q3, Q4, Q6 | Snippet 30 (q3-q4-q6-fixes.php): the wp-i18n inline script waits for DOMContentLoaded; contrast CSS; /practice-areas/ meta description | Deactivate snippet 30 |
| Q5 | 9 in-sentence links: MCOCA ×3, consumer guide ×4, NRI ×2 | Restore posts from backups/v16-before-week2 |
| Q7 | Post 3081 Rank Math title changed to "How to File an FIR Online in Maharashtra: e-FIR and Zero FIR" | Restore rank_math_title |
| Q8 | L1: post 2585, MCOCA s.21(3) line. L2: post 3221, table row now includes MCOCA s.21(3). | Restore from backups |
| Titles | 7 case notes retitled without "Granted"; 4 Rank Math titles adjusted | Restore from backups |
| Fees | Page 2812: ₹ figures and "free first consultation" removed; meta description rewritten | Restore from backups/v16-before-week2/pages-2812.json |
| Specialist | Changed in posts 2710 (×3), 2602 (×2), 2609 (×2) and 2718. Kept in post 2601 and practice area 2572, where it is general advice. | Restore from backups |

## Verification (3 Dec)

- All 170 sitemap URLs return 200.
- "wp is not defined" console error is gone.
- The Cloudflare beacon loads.
- Lighthouse contrast failures: homepage 9 → 1, FIR guide 30 → 2. The remaining ones are the WhatsApp button (brand green) and one sidebar label.

## Housekeeping

- During Q2, a backup copy of .htaccess was web-readable; it was deleted within minutes and now returns 404.
- Two older copies are still readable: .htaccess.akc-bak-20261113192023 and .htaccess.bk. Deleting them needs the owner's OK.

Update 3 Dec (owner OK "delete the old copies"): .htaccess.akc-bak-20261113192023 and .htaccess.bk deleted; both now 404; no other .htaccess copies remain; site 200.

Update 3 Dec (owner request "Ubersuggest SEO Tools add this to wordpress site"): installed and activated the WordPress.org plugin ubersuggest-seo-tools 1.2.2 (author devneilpatel). Admin-only; nothing is added to public pages (homepage 200, 0 Ubersuggest references in public HTML). Its AI "fixes" write titles, meta descriptions and H1s only when Apply is clicked; review each one against Rank Math titles and Bar Council Rule 36 before applying. Undo: deactivate the plugin.
