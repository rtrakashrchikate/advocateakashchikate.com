# Weeks 2–3 implementation plan (prepared 2 Dec 2026)

**Nothing below has been applied.** Each item needs your "yes". Live site checked on 2 Dec 2026 (VERIFIED).

## Corrections to the Phase 5 audit (found while preparing this)

- **T6/T7 internal-link counts were understated.** My first crawl ignored relative links (`/page/`). A recount of in-content links (excluding header, menu and footer) gives:
  - NRI page: 3 (not 0, so it is not orphaned)
  - MCOCA guide: 3
  - Passport/pending-case page: 7
  - Consumer-court guide: 2
- **T9 / J7 was a non-issue.** The 10 free-guide pages are already `noindex`, so leaving them out of the sitemap is correct. No decision is needed.

---

## Q1 — Favicon (J5)

- **Found:** the site icon file (media 2205) returns 404, both directly and through Jetpack. Every page requests it, and browsers show a blank icon. The file name (`…vector-art-600nw-2454067315`) looks like a stock-photo download, and its licence is unknown.
- **Change:** upload an original "AC" monogram (gold on navy, the site's colours; preview in `favicon-preview.png`) and set it as the Site Icon.
- **Undo:** set the Site Icon back to media 2205.

## Q2 — Allow Cloudflare Web Analytics in the security policy (J5)

- **Found:** the site's Content-Security-Policy blocks `static.cloudflareinsights.com`, so Cloudflare's visitor beacon fails on every page.
- **Change:** add `https://static.cloudflareinsights.com` to script-src and `https://cloudflareinsights.com` to connect-src in W3 Total Cache's security headers. This uses a one-time snippet, the same method as November's snippet 10.
- **Benefit:** free real-visitor speed data (Core Web Vitals). Sheet B lists that data as "not available".
- **Undo:** remove the two hosts.

## Q3 — "wp is not defined" console error (J5)

- **Found:** W3 Total Cache loads the WordPress translation script with `defer`, but a small inline line after it (`wp.i18n.setLocaleData…`) runs straight away, before that script has loaded.
- **Change:** a small snippet makes that inline line wait until the page has loaded (`DOMContentLoaded`). No visible change.
- **Undo:** deactivate the snippet.

## Q4 — Text contrast (J5, accessibility)

Lighthouse flags gold text on white/cream and grey footer text as too faint (WCAG AA needs 4.5:1).

| Element | Now | Proposed | Contrast |
|---|---|---|---|
| Links in articles | #a07820 (4.0:1) | #8a6516 | 5.3:1 |
| Gold section labels and title words on light backgrounds | #c9a030 (2.3–2.5:1) | #8a6516 | 4.9–5.3:1 |
| Footer paragraph text | #696e79 (3.8:1) | #8b919c | 6.1:1 |
| Footer small labels | 25% white (2.2:1) | 60% white | above 4.5:1 |

- **Effect:** gold on white becomes a slightly deeper gold. Gold on navy stays as it is.
- **Method:** one CSS snippet.
- **Not included:** the footer/sidebar heading-order warnings. Fixing them means changing theme markup for little gain.
- **Undo:** deactivate the snippet.

## Q5 — Internal links (J6)

These links go into existing sentences, with no new text added.

| Source page | Anchor text (already on the page) | Links to |
|---|---|---|
| /practice-areas/mcoca-defence/ | "MCOCA (the Maharashtra Control of Organised Crime Act, 1999)" | /mcoca-charges-bail-defence-maharashtra/ |
| /bail-after-arrest-pune-guide/ | "MCOCA" in "NDPS / MCOCA / POCSO" | same |
| /bail-or-anticipatory-bail-which-to-apply-after-fir/ | "MCOCA" in the comparison table | same |
| /practice-areas/consumer-court/ | "District Consumer Commission" | /consumer-court-pune-how-to-file-complaint/ |
| /consumer-dispute-representation-pune/ | "appearing before the Consumer Court" | same |
| /legal-notice-india-when-to-send-format/ | "filing at the Consumer Commission" | same |
| /property-fraud-cheating-case-pune/ | "Consumer Commission" | same |
| /anticipatory-bail-conditions-pune/ | "NRI accused" | /nri-criminal-lawyer-india-pune/ |
| /criminal-lawyer/criminal-lawyer-viman-nagar-pune/ | "NRIs" | same |

- **Method:** back up each post, then make one exact string edit through the REST API.
- **Undo:** restore from the backup.

## Q6 — /practice-areas/ meta description (J8)

- **Now:** "Practice Areas Archive - Advocate Akash Chikate & Associates" (auto-generated).
- **New (152 characters):** "Criminal law practice areas at the Shivajinagar, Pune office: regular and anticipatory bail, FIR quashing, trials, appeals, cyber crime, NDPS and POCSO."
- **Method:** a Rank Math filter for that archive only.

## Q7 — FIR pages: separate "file" from "view" (J10)

- **Found:** both pages' titles start with the same words (sheet E).
  - /how-to-check-fir…/: "View FIR Online Maharashtra…"
  - /file-fir-online…/: "Online FIR Maharashtra: How to File…"
  - Together they split 6,414 impressions for "online fir".
- **Change:** one title only. On /file-fir-online…/:
  - Old: "Online FIR Maharashtra: How to File in Pune and Mumbai"
  - New (60 characters): "How to File an FIR Online in Maharashtra: e-FIR and Zero FIR"
  - The H1 and intro already talk about filing, so they stay. No redirects.
- **Expected:** "online fir / view / download" searches go to the check page, and "file/register" searches go to the file page. I'll measure for 4 weeks.
- **Undo:** restore the old title.

## Q8 — Two legal corrections (your review as the advocate)

Verified against the MCOCA text: section 21(3) says "Nothing in section 438 of the Code shall apply in relation to any case involving the arrest of any person on an accusation of having committed an offence punishable under this Act" (Indian Kanoon, MCOCA s.21).

**L1 — /how-to-get-anticipatory-bail-pune/**, list "Why anticipatory bail is rejected":
- Old: "Filing at Sessions Court for NDPS (commercial quantity), POCSO, or MCOCA offences — these require the High Court"
- New: "Applying in an MCOCA case, where Section 21(3) of MCOCA excludes anticipatory bail"
- Why: the old line is wrong for MCOCA (anticipatory bail is barred, not moved to the High Court). It is also wrong for NDPS and POCSO: under Section 482 BNSS, the Sessions Court and the High Court both have jurisdiction.

**L2 — /bail-or-anticipatory-bail-which-to-apply-after-fir/** (published 30 Nov), table row "Not available", anticipatory-bail column:
- Old: "…barred by special laws such as Section 18 of the SC/ST Atrocities Act, subject to the prima facie exception"
- New: "…barred by special laws such as Section 18 of the SC/ST Atrocities Act (subject to the prima facie exception) and Section 21(3) of MCOCA"

---

## Still waiting on you from week 1

- Did the TEST enquiry reach your inbox (check spam too)?
- New case-note titles (7): "titles ok" or edits.
- /legal-fees-consultation/: keep the ₹ figures and "free first consultation", or remove them?
- "specialist" in 6 guides (murder, POCSO, legal aid, plea bargaining, choosing a lawyer, cyber law page): change or keep?

## Reply format

For example: "Q1–Q8 yes" or "Q1 yes, Q2 no…".
