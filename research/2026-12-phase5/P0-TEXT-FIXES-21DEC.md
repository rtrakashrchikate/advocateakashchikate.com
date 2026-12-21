# P0 text fixes, 21–22 Dec 2026 (owner instruction, exact wording)

Backups of every changed post, and of snippet 29, are in `advocateakashchikate.com-audit/backups/p0-text-fixes-21dec/`.

All items were verified on the live page after clearing W3TC and Cloudflare, by fetching the page with a mobile user agent.

## 1. /criminal-lawyer/criminal-lawyer-shivajinagar-pune/ (location_page 2612, post content)

| | Before | After |
|---|---|---|
| a | "Shivajinagar is the legal heart of Pune — home to the **Pune District and Sessions Court**, the **Bombay High Court Annexe (Bombay High Court)**, the Family Court, and the Labour Court, all within walking distance of each other." (live showed "the Bombay High Court (Bombay High Court)") | "Shivajinagar is the legal heart of Pune — home to the Pune District and Sessions Court, the Family Court, and the Labour Court, all within walking distance of each other. High Court matters go to the Bombay High Court in Mumbai." |
| b | "Advocate Akash Chikate is a criminal defence lawyer based in Shivajinagar with over a decade of regular practice at Pune Sessions Court and the Bombay High Court." | "Advocate Akash Chikate is a criminal defence lawyer based in Shivajinagar, enrolled in 2020, practising at Pune Sessions Court and the Bombay High Court." |
| c | "…having a lawyer who practises daily in this precinct is a decisive advantage." | "…it helps to have a lawyer who is familiar with this precinct's courts and procedures." |
| d | "…every matter is handled personally — not delegated to a junior." | "…every matter is read on its own facts." |

Live: all four VERIFIED. The bold formatting on "Pune District and Sessions Court" was kept.

## 2. /about/ (theme template page-about.php)

The text comes from the template, not page content. It was changed through snippet 29 (the existing front-end wording filter that already covers /about/). The repo's theme file was updated to match where the same text exists.

| | Before | After |
|---|---|---|
| a | "a criminal defence attorney enrolled at the Bombay High Court and practicing" | "a criminal defence attorney enrolled with the Bar Council of Maharashtra & Goa (MAH/4681/2020) and practicing" |
| b | "Yes. from matters he has appeared in are published and publicly searchable on Indian Kanoon." | "Yes. Orders from matters he has appeared in are published and publicly searchable on Indian Kanoon." |
| c | "See the Legal Fees & Consultation Charges page for how fees are structured beyond that." | "See the Legal Fees & Consultation Charges page for how consultation and case fees are structured." |
| d | "I am accessible when you need me — not just during court hours." | "I am available during office hours, Monday to Saturday, 10 AM – 7 PM." |
| e | Stats (99+ Cases, 5 Courts, 10+ Awards, 10+ HC Judges) | Not touched. The before/after HTML is identical for the stats. |

- Live: a–d VERIFIED.
- Note: the FAQ text in b and c does not exist in the repo copy of page-about.php. The live theme differs from the repo, so only the live filter covers b and c.

## 3. Homepage

- Before: "Every legal matter has a solution."
- After: "Understand your options before you decide the next step."
- The following sentence is unchanged: "Get a confidential consultation and understand your options — with no pressure and no obligations."
- Source: theme front-page.php, which is the only occurrence. Changed through snippet 29; the repo front-page.php was updated to match.
- Live: VERIFIED.

## 4. /practice-areas/mcoca-defence/ (practice_area 2574)

- **Post content:** "We have represented clients in exactly this kind of proceeding — in one matter, **Rupesh Marne — MCOCA + BNSS — Proclamation Stayed via Writ Petition — 2025:BHC-AS:29231**, a stay was secured on proclamation proceedings through a writ petition before the Bombay High Court." became "Reported orders in MCOCA matters are published and publicly searchable; each matter is decided on its own facts."
- **FAQ answer:** the FAQ is stored in post meta `akc_pa_faqs` (JSON) and is used for both the visible FAQ and the FAQ schema. "We have secured a stay in exactly this kind of situation." was replaced with the same sentence, using a one-time snippet 27 that was then emptied.
- Live: VERIFIED. "Rupesh Marne", "a stay was secured" and "secured a stay in exactly" no longer appear. The new sentence appears 3 times (body, visible FAQ, FAQ schema).
- The separate case-result page for that matter was not touched.

## 5. Sitewide "enrolled at the Bombay High Court" → "enrolled with the Bar Council of Maharashtra & Goa (MAH/4681/2020)"

| Post | Page | Live |
|---|---|---|
| 3022 | /consumer-dispute-representation-pune/ | VERIFIED |
| 2827 | /economic-offences-bail-bombay-high-court/ | VERIFIED |
| 2826 | /anticipatory-bail-conditions-pune/ | VERIFIED |
| 2825 | /pmla-ed-summons-rights-india/ | VERIFIED |
| 2824 | /false-fir-pune-legal-remedies/ | VERIFIED |
| 2818 | /husband-arrested-pune-what-to-do/ | VERIFIED |
| 2817 | /business-partner-criminal-complaint-pune/ | VERIFIED |
| page 2820 | /nri-criminal-lawyer-india-pune/ (wording was "Enrolled at the Bombay High Court") | VERIFIED |
| about | /about/ (see 2a) | VERIFIED |

**Not live:** theme functions.php has a homepage FAQ-schema answer containing "enrolled at the Bombay High Court". It is not in the live homepage HTML (another snippet replaces the homepage schema), so no change was made.

**Phone fix (PMLA 2825 and NRI 2820):**
- Before: `📞 <a href="tel:+918698400302">+91 86984 00302</a>`
- After: `📞 <a href="tel:+918411982241">+91 84119 82241</a>`
- Live shows "📞 Call +91 84119 82241"; an existing site filter adds "Call". The WhatsApp lines (86984 00302) were already labelled WhatsApp and were not changed.
- **Correction made during the work:** I first added a "Call" label myself, which showed as "Call Call" live. I removed it and re-verified.

**Flagged, NOT changed (outside the instruction):** posts 2827, 2826, 2824, 2818 and 2817 also show the WhatsApp number 86984 00302 as the 📞 / tel: call number.
