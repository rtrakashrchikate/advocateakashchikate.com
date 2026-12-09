# SEO audit: advocateakashchikate.com (7 Dec 2026)

## Scope and sources

**Scope:** full site. Technical, on-page, content and measurement. This is a read-only audit; nothing was changed.

**Sources:**
- Own crawl of all 175 sitemap URLs on 7 Dec 2026, with the iPhone user agent.
- robots.txt, redirects and response headers.
- Ubersuggest: PageSpeed (7 Dec), rank tracking (3 Dec; next update 10 Dec) and AI visibility (3 Dec).
- Rank Math fields via the WordPress REST API.

**Labels used:**
- VERIFIED: measured directly.
- ESTIMATED: a third-party estimate (Ubersuggest volumes).
- NOT AVAILABLE: no data.

## Executive summary

The technical foundation is strong (VERIFIED):
- All 175 sitemap URLs return 200.
- No page in the sitemap is noindex, redirected or carries a wrong canonical.
- There are no duplicate titles or descriptions.
- Every page has exactly one H1.
- No image is missing alt text, and no internal link is nofollow.
- Schema is present on every page: LegalService, Person, BreadcrumbList; BlogPosting on 107 posts; FAQ on 111 pages.
- HTTPS is enforced with HSTS, and non-www and http redirect correctly.

**Top issues, in priority order:**

1. **Hindi language signals are wrong on the new pages.** The Hindi 109 and 318 pages are declared as Marathi (`lang="mr-IN"`) and have no hreflang link to their English pairs. Two Marathi pages lost their hreflang when their English partners were merged on 3 Dec. Hindi is the largest search demand for these topics (109: 12.1K; 318(4): 12.1K a month, ESTIMATED).
2. **Topic overlap (cannibalisation) in five money clusters:** cheque bounce, anticipatory bail, regular bail, FIR quashing and 498A. Several of these pages target the same head terms. Their pages do not rank for those terms in the top 100: "138 ni act" (14.8K), "section 138 ni act" (12.1K), "anticipatory bail" (33.1K), "section 528 bnss" (1.9K) and "section 85 bns" (5.4K). Rankings are VERIFIED (Ubersuggest, 3 Dec); volumes are ESTIMATED.
3. **Commercial terms sit just off the top results:** "criminal lawyer in pune", "criminal advocate in pune" and "criminal lawyer pune" are at #10–11 (VERIFIED, 3 Dec, desktop India). These searches bring the most direct leads.
4. **Mobile speed is middling** (VERIFIED, Ubersuggest PageSpeed, 7 Dec): Time to Interactive 6.7 s, Speed Index 4.8 s and 133 KB of unused JavaScript. LCP is 2.2 s and CLS 0, both fine.
5. **Measurement gaps:**
   - No Search Console data is reachable from this session; the Ryze subscription has ended.
   - Rank tracking covers desktop and India-wide only: no mobile, no Pune.
   - The new 109 and 318 pages have no featured image, so there is no social or Discover image.

## Technical findings

| Issue | Impact | Evidence | Fix | Priority |
|---|---|---|---|---|
| Hindi pages 3325 (109) and 3334 (318) carry `lang="mr-IN"` and no hreflang | High | Crawl: `lang` attribute; 0 hreflang tags. Snippet 24 lists only Hindi IDs 2984 and 3202, and pairs only 2710↔2923 and 2913↔3202. | Add 3325 and 3334 to the Hindi list in snippet 24. Add pairs 3324↔3325 and 3333↔3334. | 1 |
| Marathi pages 2940 (default bail) and 2928 (FIR quashing) have lost hreflang | Medium | 0 hreflang tags. Their `akc_en_slug` meta still points to the retired URLs (default-bail-167…, fir-quashing-bombay-high-court-pune). | Update `akc_en_slug` to default-bail-bnss-section-187 and quash-fir-india. Then check the reciprocal tags on 3295 and 3285. | 1 |
| Mobile interactivity | Medium | TTI 6.7 s, Speed Index 4.8 s, TBT 133 ms. Ubersuggest flags 133 KB unused JS and 11 KB unused CSS. Field data: LCP AVERAGE, INP FAST, CLS FAST. | Review which plugins load JS on every page: Elementor, Jetpack, Site Kit and Font Awesome are the likely candidates. Defer or remove unused scripts on article pages. | 3 |
| `/category/bail-arrests/` is indexable but not in the sitemap | Low | robots "index"; self-canonical | Either add a short unique intro and keep it, or noindex the category archives. | 4 |
| robots.txt repeats user-agent groups (Rank Math rules plus the Elementor "Agent Ready" block) | Low (cosmetic) | Two GPTBot, ClaudeBot and `*` groups. Google merges them, so there is no harm today. | Keep one block. | 5 |
| Uppercase URL `/ABOUT/` returns 200 | Low | It canonicalises to /about/ | No action needed. | — |

## On-page findings

| Issue | Impact | Evidence | Fix | Priority |
|---|---|---|---|---|
| Titles over 60 characters | Low | 7 pages, 61–64 characters (interim bail, cancellation of bail, agrim jamanat, consumer court, 3 case notes) | Trim when those pages are next edited. | 4 |
| Meta descriptions over 160 characters | Low | 7 pages, 166–181 characters (bail format, mutual divorce, bank-freeze Hindi, agrim jamanat, mr-POCSO, /about/, 1 case note) | Trim. | 4 |
| No featured image on 109 and 318 (EN and HI) | Low–Medium | featured_media = 0 on posts 3324, 3325, 3333 and 3334 | Add one image per pair, with alt text. | 3 |

## Content findings: topic overlap

Text overlap between these pages is low (5-word shingle similarity of 0.00–0.04), so this is **not duplicate copy**. The problem is that several pages target the same search intent and the same focus keywords (from Rank Math):

| Cluster | Pages competing | Overlapping focus terms | Ranking evidence |
|---|---|---|---|
| Cheque bounce | Post 2592 /cheque-bounce-ni-act-pune/ (692 words, title "Cheque Bounce Case in Pune — S.138 NI Act Defence") and practice page 2576 (2,804 words, title "Cheque Bounce Case in Pune: Section 138 NI Act") | "cheque bounce case pune", "cheque bounce case" | "138 ni act", "section 138 ni act", "cheque bounce lawyer": not in top 100 |
| Anticipatory bail | Practice 2565; posts 3066 (438/482 explainer), 2585 (how to get), 2826 (conditions) | Both 2565 and 3066 target "section 482 bnss" and "anticipatory bail meaning" | "anticipatory bail": not in top 100. "section 482 bnss": #14. "anticipatory bail lawyer in pune": #14. |
| Regular bail | Practice 2566; posts 2594 (bail after arrest, 756 words), 3067 (439/483 explainer), 3265 (which bail) | General "bail" terms | "bail lawyer in pune": #9, served by /practice-areas/criminal-defence/, not the bail page |
| FIR quashing | Post 3285 (quash FIR India); post 3069 (482/528 explainer, focus "quashing of FIR"); practice 2567 | "quashing of FIR" / "quash fir" | "section 528 bnss": not in top 100. "fir quashing high court": #16. |
| 498A | Post 2588 (783 words); post 2815 (498A FIR against husband); practice 2571 | "498a defence pune" / "498a lawyer in pune" | "section 85 bns": not in top 100. "498a lawyer pune": #11. |

**Recommendation:** give each page one intent and its own focus terms. Do not delete pages.

- **Cheque bounce:** make the practice page the commercial page ("cheque bounce lawyer / case in Pune"). Make the post the Section 138 explainer: retitle it "Section 138 NI Act: …", target "138 ni act" and "section 138 ni act", and expand it. Alternatively, merge the post into the practice page.
- **Anticipatory bail:** the practice page owns "anticipatory bail lawyer in Pune" and "anticipatory bail". Post 3066 owns "section 482 bnss / 438 crpc". Remove "section 482 bnss" and "anticipatory bail meaning" from the practice page's focus terms. Link all three posts to the practice page with consistent anchors.
- **Regular bail:** the practice page owns "bail lawyer in Pune". The 756-word "bail after arrest" guide either becomes the process guide (expanded) or is merged into 3265.
- **FIR quashing:** post 3069 owns "section 528 bnss / 482 crpc". Post 3285 owns "quash FIR". Remove "quashing of FIR" from 3069's focus terms.
- **498A:** the practice page owns "498A lawyer Pune / section 85 BNS". The 783-word post 2588 is either merged into the practice page or refocused on the Domestic Violence Act (protection orders).

All of these need owner approval (Phase 5 rule 5). Any merge follows the pattern used on 3 Dec: merge, 301 redirect, repoint internal links.

**Location pages (15):** 729–1,185 words each. Average pairwise overlap is 0.15 (maximum 0.23), so they are not near-duplicates. Each has only about 3 internal inbound links; link them from the relevant guides where an area is mentioned.

## Authority and AI visibility

From earlier runs; see BACKLINK-TRIAGE.md and AI-VISIBILITY-BASELINE-3DEC.md.

**AI visibility (3 Dec):**
- ChatGPT names the practice first for "anticipatory bail lawyer in Pune", "MCOCA bail lawyer in Pune" and "FIR quashing Bombay HC". Two of these are not counted, because of the "Adv." alias; the owner can add the alias in the Ubersuggest app.
- Not named for "regular bail, Pune Sessions Court". That page was improved on 3 Dec.

**Backlinks:** low. The commercial "criminal lawyer in pune" cluster at #10–11 most needs links from legal directories and local or legal publications.

## Prioritised action plan

### 1. Critical fixes (small, low risk; need a "yes")

- Hindi `lang` and hreflang for 109 and 318 (snippet 24).
- Marathi hreflang meta for posts 2940 and 2928.

### 2. High impact

- Resolve the cheque bounce overlap, targeting "138 ni act" (14.8K) and "section 138 ni act" (12.1K).
- Resolve the anticipatory bail overlap ("anticipatory bail", 33.1K).
- Strengthen /practice-areas/criminal-defence/, which ranks #10–11 for "criminal lawyer in pune":
  - add internal links from all guides with the anchor "criminal lawyer in Pune";
  - write a stronger opening answer;
  - add the new case notes.
- Continue the BNS section series: 115(2), 352, 351, 3(5), 308, 316.

### 3. Quick wins

- Trim the 7 long titles and 7 long descriptions.
- Add featured images to 109 and 318.
- Link the location pages from relevant guides.

### 4. Measurement (owner actions)

- Reconnect Search Console in a connector this session can read. Without it, CTR and impressions cannot be verified, and Phase 5 rule 2 makes GSC the primary source.
- In the Ubersuggest app, turn on mobile rank tracking and add Pune as a location.
- Add the "Adv. Akash R. Chikate" brand alias in Ubersuggest's AI Visibility settings.

### 5. Longer term

- Mobile JS weight review (plugin audit).
- Backlinks: pursue the directory and publication opportunities in BACKLINK-TRIAGE.md.
- Tidy robots.txt.
- Decide whether category archives should be indexed.

## Not checked or not available

- Search Console coverage, CTR and queries: NOT AVAILABLE in this session.
- Core Web Vitals per URL: only the homepage-level PageSpeed result was available.
- Off-site citations and NAP consistency across directories: not re-checked in this audit.

## Applied 9 Dec 2026: critical fix 1 (owner: "yes")

**Snippet 24** (renamed "AKC Hindi/Marathi page language + hreflang pairs"; code in `wp-plugins/akc-hindi-lang/akc-hindi-lang.php`; backup at `advocateakashchikate.com-audit/backups/v22-atp-articles/snippet-24-before.json`):
- Posts 3325 and 3334 are now declared `lang="hi-IN"`.
- New hreflang pairs, each with en-IN, hi-IN and an x-default pointing to the English page: 3324↔3325 (109) and 3333↔3334 (318).
- New Marathi hreflang pairs: 3295↔2940 (default bail) and 3285↔2928 (FIR quashing).

**Supporting change:** the `akc_en_slug` meta on posts 2940 and 2928 was updated to the new English slugs, via one-time snippet 27, which was then emptied and deactivated. On its own this did not restore the tags, so the pairs were also added to snippet 24.

**Caches:** W3TC and Cloudflare were flushed.

**VERIFIED live:** all six pages, plus their English partners, now output reciprocal hreflang tags and the correct `lang` attribute.
