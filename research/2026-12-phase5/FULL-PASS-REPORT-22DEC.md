# Full website pass: final report (22 Dec 2026)

**Scope:** sections 3–20 of the owner's execution brief.

**Status key:**
- ✅ done and verified live
- 🟡 done, waiting on Google or another outside system
- 🔴 blocked
- ⚪ kept as it is on purpose

Every figure below comes from a live check, Lighthouse or Search Console. Lighthouse figures are lab results from this container, not field data.

## 1. Summary

The site was already technically sound:
- all 190 sitemap URLs return 200;
- canonicals are correct;
- no URL in the sitemap is set to noindex;
- each page has one H1;
- no titles or descriptions are duplicated.

This pass fixed these real problems:
1. **The contact form's 21 Dec settings had never saved.** That covered the Gmail recipient, the auto-reply and the Akismet spam tags. They are now saved and tested.
2. **The form asked for a case description and showed no privacy warning.** The description is now optional, and the exact warning text from the brief appears above the button.
3. **Response times were inconsistent.** The site said "call back within 2 business hours" in one place and "WhatsApp answered the same day" in another. Both now say office hours.
4. **The 10 guide pages forced a form before download.** They now offer a direct PDF download.
5. **Accessibility and speed fixes:**
   - low-contrast WhatsApp text, links and headings;
   - the article featured image was lazy-loaded even though it is the largest element on screen;
   - the Marathi font blocked page rendering;
   - two WhatsApp buttons overlapped on desktop.
6. **Search Console finding.** The new Hindi BNS pages get about 30,000 impressions a month at positions 6–9, but their click rate is under 0.1%. Four titles were rewritten to lead with the searched phrase.

One substantive article was prepared as a **draft only**: "Grounds of Arrest in Writing", post 3515. It is not published and not marked as reviewed.

## 2. Changes, with evidence

| # | Item | Before | After | Evidence | Status |
|---|---|---|---|---|---|
| 1 | Backup | Last UpdraftPlus backup was 30 Sep, with no schedule | Full backup (db, plugins, themes, uploads, others) at 22 Dec 00:21 IST, about 180 MB. Also a JSON export of all content and settings in the repo | UpdraftPlus log: "The backup succeeded and is now complete (Dec 22 00:22:53)" | ✅ |
| 2 | Form recipient, auto-reply and Akismet tags | Saved by CF7 REST on 21 Dec but **never written** (DB modified date was 4 Oct) | Saved via `WPCF7_ContactForm::save()`. DB shows Gmail recipient, Cc contact@, Mail (2) on, Akismet tags | DB check after save; test enquiry reached the Gmail inbox | ✅ |
| 3 | Case description field | Required (`textarea*`) | Optional. Label: "Brief description (optional)" | Empty-message POST: only `akc_phone` flagged as invalid | ✅ |
| 4 | Privacy warning | None | The exact wording from the brief, above the button, on the homepage and /contact/ | Live HTML on both pages | ✅ |
| 5 | Submit button | "Submit — We'll Call You Back" | "Send message" | Live HTML | ✅ |
| 6 | Contact form intro | "we'll call you back within 2 business hours" | "The office replies during working hours (Mon–Sat, 10 AM – 7 PM)" | Live /contact/ (snippet 29) | ✅ |
| 7 | /contact/ meta description | "WhatsApp messages are answered the same day" | "Replies during office hours, Mon–Sat, 10 AM–7 PM" (157 characters) | Live meta tag | ✅ |
| 8 | 10 guide pages | Form required before download; promised "relevant legal updates" | 8 guides have a direct PDF link (all return 200). 2 guides with no PDF link to the full article. Data-use line rewritten. Pages stay noindex | Snippet 41, live check | ✅ |
| 9 | POCSO post 2602 | "early and expert legal intervention is critical" | "early legal advice matters" | Live content | ✅ |
| 10 | WhatsApp text contrast | White on #25D366 (1.98:1) | Navy #0E1B2E on green (about 9:1) | Computed colour rgb(14,27,46); Lighthouse colour-contrast now passes | ✅ |
| 11 | Gold links inside dark CTA boxes | #8a6516 on navy (3.25:1) | #E3C565 | Snippet 42; contrast audit passes | ✅ |
| 12 | Sidebar h5 headings | #c9a030 on cream (2.27:1) | #7A5A10 | Same | ✅ |
| 13 | Desktop WhatsApp buttons | Round button and pill overlapped; Top/Call sat under the pill | Duplicate round button hidden on desktop; Top/Call raised above the pill | 1440 px screenshots before and after | ✅ |
| 14 | Article featured image (LCP) | `loading="lazy"` | `loading="eager" fetchpriority="high"` on single posts only | Live HTML on the 318 article | ✅ |
| 15 | Marathi display font | Render-blocking stylesheet | Loaded with `media="print" onload`, plus a `<noscript>` fallback | Live homepage HTML | ✅ |
| 16 | Hindi 109/318 titles (owner said Yes) | Over 60 characters | 48 and 41 characters | Rank Math meta | ✅ |
| 17 | Hindi 115(2), 352, 351, 308 titles | e.g. "धारा 115(2) BNS: चोट, सज़ा, जमानत \| BNS 115 2 in Hindi" | e.g. "115(2) BNS in Hindi: धारा 115(2) क्या है, सज़ा, जमानत (IPC 323)". Each IPC number was checked in the page body | Rank Math meta; old titles saved in `hindi-titles-before-22dec.json` | 🟡 Google must recrawl |
| 18 | Two long descriptions (case result 3215, ACB 3474) | Over 160 characters | 157 and 153 characters | Rank Math meta | ✅ |
| 19 | New events | None for email, map or form start | `email_click`, `directions_click`, `form_start`, `guide_download`. They send only page path, link location and form type. No form values | Snippets 41 and 42 | 🟡 Appear in GA4 within 24–48 h |
| 20 | Existing events | `phone_click`, `whatsapp_click`, `generate_lead` | Kept as they are. Renaming them to `click_call` or `click_whatsapp` would break the GA4 key event and the Ads conversion | Site script `akc-cl-js` | ⚪ |
| 21 | robots.txt "Content-Signal ai-train=no" | Lighthouse SEO 92 ("invalid robots.txt") | Kept, per the owner's AI-training decision | — | ⚪ |
| 22 | Structured data | — | No duplicate top-level types on any of the 190 pages. Repeats are normal nested items, such as the two office addresses | Crawl of JSON-LD types | ✅ (no change needed) |

### Lighthouse (lab, this container)

| Page / device | Perf before → after | A11y before → after | LCP before → after |
|---|---|---|---|
| Home, mobile | 88 → 91–92 | 95 → 99 | 3.1 s → 2.9 s |
| Section 318 article, mobile | 85 → 93 | 95 → 98 | 3.8 s → 2.6 s |
| Home, desktop | 87 → 89 | 92 → 95 | 1.6 s → 1.5 s |
| Section 318 article, desktop | 87 → 86 | 91 → 95 | 1.6 s → 1.6 s |

- The first "after" mobile run straight after the cache purge scored 69/78 (cold cache). The table shows the two warm runs that followed. All runs are in `full-pass-22dec-evidence/lighthouse-summary.txt`.
- Best practices: 100 on every run.
- SEO: 92 on every run, because of the robots.txt line in row 21.
- **Left over:**
  - heading order in the theme footer and sidebar (template-level);
  - two accessibility-name mismatches: the disclaimer "OK" button and the "Chat on WhatsApp" pill.

### Screenshots
`full-pass-22dec-evidence/` holds before and after homepage screenshots at 375 px and 1440 px. All 7 widths in the brief (320, 375, 390, 430, 768, 1024, 1440) were checked; none has horizontal scroll.

## 3. Search Console (23 Nov – 20 Dec, 28 days)

The Porter plan gives only the last 30 days, so 90-day and 6-month data are not available (🔴, plan limit).

| Query cluster | Page | Impressions | Clicks | Avg. position | Note |
|---|---|---|---|---|---|
| 115(2) BNS in Hindi (all variants) | /bns-dhara-115-2-…-hindi/ | about 15,000 | about 8 | 5–7 | Page is 12 days old. Title rewritten (row 17) |
| 352 BNS in Hindi | /bns-dhara-352-…-hindi/ | about 8,000 | 1 | 7–10 | Title rewritten |
| 109(1) BNS in Hindi | /bns-dhara-109-…-hindi/ | about 9,000 | about 4 | 7–9 | Title shortened 21 Dec |
| 103(1) BNS in Hindi | /bns-dhara-103-…-hindi/ | about 7,500 | about 150 | 1.4–4 | Best performer; the pattern for the others |
| online FIR Maharashtra | /file-fir-online-maharashtra-pune-mumbai/ | about 10,000 | about 55 | 8–10 | Position is what holds it back |
| MCOCA act | /mcoca-charges-bail-defence-maharashtra/ | about 7,500 | about 20 | 5–8 | — |
| PCR / MCR full form | /police-kothadi-…-farak/ (Marathi) | about 7,000 | about 50 | 2–7 | English "pcr full form police" gets 3,216 impressions and 0 clicks on the Marathi page |
| EOW full form | /eow-economic-offence-wing-pune-summons/ | about 4,000 | about 10 | 5–9 | — |
| consumer court Pune | /consumer-court-pune-how-to-file-complaint/ | about 2,150 | 21 | 7–9 | — |

Clusters are summed from the top 150 query and page rows, so these are ESTIMATED lower bounds.

**Note:** the high-traffic pages are information pages that are used by people searching about a case against them or a relative. They are not "lawyer" searches. Lead pages (criminal lawyer Pune, bail lawyer Pune) are mapped in section 4.

## 4. Keyword-to-page map (brief §12)

| Search intent | Primary page | Status |
|---|---|---|
| Criminal lawyer / advocate / defence lawyer Pune | /practice-areas/criminal-defence/ (home supports) | exists |
| Bail lawyer / regular bail Pune | /practice-areas/bail-application/ | exists |
| Anticipatory bail lawyer Pune | /practice-areas/anticipatory-bail/ | exists |
| Default bail | /practice-areas/default-bail-undertrial-release/ + /default-bail-bnss-section-187/ | exists |
| FIR quashing lawyer Pune | /practice-areas/fir-quashing/ | exists |
| Criminal advocate Shivajinagar | /criminal-lawyer/criminal-lawyer-shivajinagar-pune/ | exists |
| Criminal lawyer Pimpri-Chinchwad | /criminal-lawyer/criminal-lawyer-pimpri-chinchwad/ | exists |
| NDPS / POCSO / MCOCA lawyer Pune | /practice-areas/ndps-…/, /pocso-defence/, /mcoca-defence/ | exists |
| MPID / economic offences lawyer | /practice-areas/eow-financial-crimes-defence/ + /mpid-act-case-pune-bail-defence/ | exists |
| PMLA lawyer | /pmla-ed-summons-rights-india/ (no practice page) | gap: owner decision |
| ACB lawyer Pune | /practice-areas/anti-corruption-acb-defence/ | exists (20 Dec) |
| Cyber crime lawyer Pune | /practice-areas/cyber-it-law/ | exists |
| Criminal appeal, Bombay High Court | /practice-areas/criminal-appeals-suspension-of-sentence/ + /bombay-high-court-lawyer-pune/ | exists |
| Criminal revision | none | gap |
| Police notice BNSS | /practice-areas/police-notice-section-35-bnss/ | exists |
| Arrest rights Maharashtra | /rights-when-arrested-india/ | exists; new draft 3515 supports it |

## 5. The 25 topics in brief §13

21 of the 25 topics already have a main page. Examples: default bail (#1), ACB trap (#4), bail after Sessions rejection (#5), PCR vs MCR (#6), MPID (#10), MCOCA (#11), NDPS s.37 (#12), discharge (#17), suspension of sentence (#18), police notice (#20), bail cancellation (#24).

Genuine gaps:

| Topic | Action |
|---|---|
| #2 Written grounds of arrest and #8 arrest memo | **Draft created: post 3515** (see section 6) |
| #9 CCTV footage under s.94 BNSS | Not drafted. Needs research |
| #25 BNS vs BNSS vs BSA | Partly covered by /crpc-to-bnss-ipc-to-bns-section-table/. A short section could be added there |
| #7 e-chargesheet and default bail; #19 chargesheet status | Fold into existing default-bail and chargesheet pages; not done |

## 6. New draft for the owner's legal review

**"Grounds of Arrest in Writing: Section 47 BNSS and Mihir Rajesh Shah"**
- Post 3515, status **draft**: `https://advocateakashchikate.com/?p=3515` (log in to preview).
- Local copy: `research/2026-12-phase5/drafts-full-pass/grounds-of-arrest-in-writing.html`.

**Sources** (each opened in full; quotations checked word for word with verify_quotes):
- Article 22(1), and BNSS ss.36, 47, 48 and 58 (bare act text).
- *Mihir Rajesh Shah v. State of Maharashtra*, 2025 INSC 1288 (SC, 6 Nov 2025), paras 51–52, 56 and 58.
- *Jaskaran Jeet Singh Deol v. State of Punjab*, 2026 INSC 1022 (SC, 21 Sep 2026): re-arrest only through the Mihir Rajesh Shah route.
- *State of Rajasthan v. Jhabra Ram*, 2026 INSC 1169 (SC, 28 Oct 2026, non-reportable): prejudice test; a hyper-technical objection is not a "blanket key" to bail.

The draft has **no "Reviewed by" line**. It carries an HTML comment marking it as pending review. **Please check:** how much weight to give *Jhabra Ram* (non-reportable) and *Sri Darshan* against *Mihir Rajesh Shah*.

## 7. Compliance review (Rule 36)

- ✅ No "best", "top", "expert" or "guaranteed" self-claims remain in the phrases scanned. "Expert legal intervention" (post 2602) was removed.
- ✅ No testimonials. Response-time promises were replaced with office hours.
- ⚪ **Flagged for the owner, not changed:**
  - **"Advocate Akash Chikate & Associates"** is the WordPress site title and the schema name. It appears in browser tabs, RSS, footer titles, and as the sender name on form emails. Please confirm whether "& Associates" is an intentional firm identity.
  - The lead-magnet firm block says "LLM — Science & Technology Laws (**First Class Distinction**)". Please confirm.
  - **Google Ads landing pages** (`*-ads`, noindex) exist. Paid advertising by advocates is a Rule 36 question for the owner.
  - **5 posts** (2827, 2826, 2824, 2818, 2817) show the WhatsApp number as the 📞 call number. A fix was offered earlier; awaiting the owner.

## 8. Blockers and items for the owner

| Item | Why it is blocked | Status |
|---|---|---|
| Email deliverability (SPF ~all, DMARC quarantine, no DKIM) | The owner must turn on DKIM in cPanel or enter SMTP details in WP Mail SMTP. The 22 Dec test reached the inbox, but this is not guaranteed | 🔴 owner action |
| Backups are stored only on the same server | Remote storage (e.g. Google Drive in UpdraftPlus) needs the owner to sign in | 🔴 owner action |
| 90-day and 6-month Search Console history | Porter plan limit | 🔴 |
| Theme template fixes (footer heading order, button labels) | Live theme files cannot be edited from here; they would need a theme upload | 🔴 |
| Lead-magnet admin emails go to the Yahoo address | Owner decision | ⚪ |

## 9. Rollback

- **Content and settings:** `advocateakashchikate.com-audit/backups/full-pass-22dec/` holds JSON exports of posts, pages, CPTs, snippets and Rank Math settings. The admin email is redacted in the committed copy.
- **Full site:** the UpdraftPlus backup set dated 2026-12-22-0021 (WP Admin → UpdraftPlus → Existing backups → Restore).
- **Snippets:**
  - snippet 41 (guide pages) and snippet 42 (contrast, LCP and events) can each be switched off in Code Snippets;
  - snippet 29: the pre-change copy is `snippet29-before-fullpass.json`;
  - snippet 13: `snippet13-before-fullpass.json`.
- **Form 2561:** the form markup before this change is in `cf7-2561-form-before.json`. Mail settings must be re-entered by hand because the copy containing the address is not in the repo.
- **Hindi titles:** `hindi-titles-before-22dec.json`.

## 10. Final checks

- ✅ Contact form: validation (empty message accepted, phone still required); one real test returned `mail_sent` and reached the inbox.
- ✅ Phone and WhatsApp links unchanged (tel:+918411982241, wa.me/918698400302).
- ✅ Guide PDFs: 8 out of 8 return 200.
- ✅ No horizontal scroll at any of the 7 widths.
- ✅ Caches purged (W3TC and Cloudflare) after each change.
- ✅ No content deleted, no URLs changed, no redirects added.

## 11. Follow-up after the owner said "Yes do all" (22 Dec, later)

| # | Item | Before | After | Evidence | Status |
|---|---|---|---|---|---|
| 23 | Automatic backups | None scheduled | UpdraftPlus: full site weekly (keep 2), database daily (keep 7). First run 23 Dec 01:55 IST. Destination set to Google Drive | Options read back after save; next runs scheduled | ✅ schedule / 🔴 Drive needs owner sign-in |
| 24 | Wrong call number | 9 pages dialled the WhatsApp number (86984 00302) from the 📞/Phone link: 2827, 2826, 2824, 2818, 2817, 2819, 2816, 2815, 2821. Post 2815's "WhatsApp:" link also dialled instead of opening WhatsApp | All now `tel:+918411982241`. The 2815 WhatsApp link now goes to wa.me | Live check: wrong tel = 0 on all 9. A full scan of published content finds no other wrong tel links | ✅ |
| 25 | Accessible names (WCAG 2.5.3) | "OK" button, WhatsApp pill and sticky "Consult" had labels that did not contain the visible text | The label now contains the visible text (snippet 42) | Lighthouse home: desktop a11y 95 → 99; mobile 99; only theme heading-order remains | ✅ |
| 26 | Draft: CCTV footage, s.94 BNSS (topic #9) | No page | **Post 3525, draft.** Sources: s.94 BNSS bare text; *Paramvir Singh Saini* (SC 2020, paras 17–20); *Debendra Nath Padhi* (2005); *Nitya Dharmananda* (SC 2017, para 9); *Nisar Ahmed* (Bom HC 2024, para 8); Bom HC order of 21 Nov 2026. All quotations checked with verify_quotes | `https://advocateakashchikate.com/?p=3525` | ✅ draft, awaiting owner review |
| 27 | BNS vs BNSS vs BSA (topic #25) | Not explained on the converter page | Short table "what each law covers" added to /crpc-to-bnss-ipc-to-bns-section-table/ (post 2924). Facts only; no new legal argument | Live; no horizontal scroll at 375 px | ✅ |

**Google Drive sign-in (owner, one time):**
1. Log in to WordPress.
2. Go to Settings → UpdraftPlus Backups → Settings tab.
3. Find "Google Drive" and click the sign-in link.
4. Allow access, then click "Complete setup".

Until this is done, backups still run and stay on the server.

**Still not done:**
- Topics #7 and #19 (e-chargesheet and chargesheet status): fold into existing pages later.
- "Criminal revision" page gap.
- Theme heading order.
- Email DKIM/SMTP: needs the owner.
- The identity, "First Class Distinction" and Ads questions: need the owner's answers.

Backups for this round: `five-posts-call-number-before.json`, `four-more-call-number-before.json` and `post2924-before-bns-bnss-bsa.json`, all in `backups/full-pass-22dec/`.

## 12. Owner answers (22 Dec)

1. **"Advocate Akash Chikate & Associates"** is the registered name on government documents (Shop Act). It is **kept as is** (⚪).
   - The site title, emails and schema already use it.
   - The schema adds the middle initial ("Akash R. Chikate & Associates"). This is set in the theme and in the akc-compliance-leads plugin files, so it was left alone.
   - The Google Business Profile name ("Advocate Akash Chikate") was not changed, because a name change can trigger re-verification.
2. **"First Class Distinction" (LL.M.)** is confirmed correct. Kept (⚪).
3. **Google Ads landing pages:** the owner asked for my recommendation.
   - **Evidence:** GA4 for 22 Nov – 21 Dec shows 0 Paid Search sessions (Organic 3,516, Direct 536). No Google Ads account is connected to Porter.
   - **The 5 pages:** 2738–2742 (`*-lawyer-pune-ads`), last edited 29 Mar 2026. They are noindex, not in the sitemap, and no page links to them.
   - **Recommendation:** retire them. Set them to draft, and 301 each one to its practice page:
     - criminal → /practice-areas/criminal-defence/
     - bail → /practice-areas/bail-application/
     - anticipatory → /practice-areas/anticipatory-bail/
     - NDPS → /practice-areas/ndps-drug-offence-defence/
     - divorce → /practice-areas/family-law-divorce/
   - **Why:**
     - they exist only for paid advertising, which is the clearest Rule 36 risk on the site;
     - they bring no traffic;
     - they duplicate the practice pages.
   - **Keep the Ads conversion tag**, so tracking works again if ads restart.
   - **Status: ✅ done 22 Dec, after the owner approved the exact change.** Pages 2738–2742 are now drafts. Snippet 33 sends each old URL to its practice page with a 301, and all 5 were checked live. The redirect targets return 200. Backup: `snippet33-before-ads-redirects.json`. To undo, remove the 5 lines from snippet 33 and publish the pages again.
