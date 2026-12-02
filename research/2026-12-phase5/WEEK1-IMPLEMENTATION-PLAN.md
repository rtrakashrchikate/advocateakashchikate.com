# Week 1 implementation plan (w/c 7 Dec 2026)

Prepared 2 Dec 2026. **Nothing below has been applied.** Each change needs your "yes" for its number.
Live text was re-checked on 2 Dec 2026 (VERIFIED).

## Correction to the Phase 5 report

On **19 Nov 2026**, at your direction, I switched off the Rule 36 wording fixes:
- Snippet 15 (location pages) was deactivated and the page text on 11 location pages was restored.
- On the homepage, snippet 13 has `AKC_HOME_COPY_FIXES = false`.

That decision is recorded in `wp-plugins/akc-location-rule36/README.md`.

So the "24/7", "free consultation", "specialist" and "WhatsApp Emergency" wording is live **because you chose to keep it**, not by oversight. Sheet G should have said so. I am not proposing to reverse that decision in P1–P3. P4 asks you to decide again.

## Facts that change the plan

| Fact | Source | Label |
|---|---|---|
| Enrolment number MAH/4681/2020; date of enrolment **9 December 2020** | /bar-council-compliance/ (live) | VERIFIED |
| "6+ years" (/about/, location pages, 498A page) is **5 years 11 months today**. It becomes accurate on 9 Dec 2026. | arithmetic | VERIFIED |
| "over eight years of experience" on /bail-rejected-sessions-court-pune-what-next/ is **wrong** | live page | VERIFIED |
| The "you cannot be arrested without prior notice to your lawyer" FAQ comes from the theme file `archive-practice_area.php` line 112 and shows on /practice-areas/ | repo + live page | VERIFIED |
| Section 482(3) BNSS: "If such person is thereafter arrested without warrant by an officer in charge of a police station on such accusation, and is prepared ... to give bail, he shall be released on bail" | BNSS text, Indian Kanoon doc 91117739 | VERIFIED |
| "10+ years" in the crawl is a legal fact (default-bail periods), not a claim about you | live page | VERIFIED; no action |

---

## P1 — Correct the anticipatory-bail FAQ (J4). Legal accuracy.

- **Where:** /practice-areas/ FAQ "What is the difference between bail and anticipatory bail in India?"
- **Old:** "If anticipatory bail is granted, you cannot be arrested without prior notice to your lawyer."
- **New:** "If anticipatory bail is granted and you are later arrested on that accusation, the police must release you on bail on the terms the court has set (Section 482(3) BNSS)."
- **Method:**
  - Add a new snippet, "AKC practice-areas FAQ fix". It runs only on the /practice-areas/ archive and replaces that one sentence in the final HTML.
  - The page has no FAQ schema, so there is no JSON-LD to change.
  - The theme file in the repo is updated to match, so a future theme deploy keeps the fix.
- **Verify:** clear the W3TC cache and purge Cloudflare. Then fetch the page: the old sentence should appear 0 times and the new one once.
- **Rollback:** deactivate the snippet.

## P2 — Fix the "over eight years" claim. Factual accuracy.

- **Where:** /bail-rejected-sessions-court-pune-what-next/, in the author box at the end of the post.
- **Old:** "Adv. Akash R. Chikate has over eight years of experience in criminal defence before the Pune Sessions Court, Bombay High Court, …"
- **New:** "Adv. Akash R. Chikate (enrolled December 2020, MAH/4681/2020) practises criminal defence before the Pune Sessions Court, Bombay High Court, …" The rest of the sentence stays as it is.
- **Method:** save the post JSON to `backups/v15`, then make one string replacement through the REST API.
- **Verify:** fetch the live page; "eight years" should appear 0 times.
- **Rollback:** restore the post from the backup JSON or from WordPress revisions.

## P3 — Remove the Google ratings line (J1)

- **Where:** "★★★★★ 5.0 on Google · 20 reviews", printed by snippet 19 on 141 pages and in the homepage hero.
- **Why:**
  - Rule 36 risk (reputation/testimonial advertising).
  - It contradicts /bar-council-compliance/, which says the site shows no testimonials or ratings.
  - The line is hard-coded at 20 reviews, so it will drift from the real count.
- **Method:** edit snippet 19 so the rating function returns nothing. The "Recent results" strip is left unchanged until you decide P4(e).
- **Verify:** re-crawl all 170 URLs; "on Google" should appear on 0 pages.
- **Rollback:** restore snippet 19 from `wp-plugins/akc-trust-signals/akc-trust-signals.php`.
- **Note:** your Google Business Profile reviews are unaffected. Only the website line goes.

## P4 — Your fresh decision on the wording you kept on 19 Nov (J3)

Answer each one with **keep** or **change**:

| # | Live wording (2 Dec) | Where | If "change" |
|---|---|---|---|
| a | "Available 24/7" / "Bail Emergencies 24/7" / "Emergency bail matters: available 24/7" | homepage, /contact/, 15 location pages | "Phone and WhatsApp, Mon–Sat 10 AM–7 PM" (matches your Google hours) |
| b | "First consultation is free" / "Is the first consultation really free? Yes" | /about/, /practice-areas/, /case-results/, location pages | Remove the sentence. The /about/ FAQ points to the fees page instead. |
| c | "specialist" | Hinjewadi, Magarpatta, Pimpri-Chinchwad, Shivajinagar pages | "practises cybercrime defence…" |
| d | "WhatsApp Emergency" button | /practice-areas/, /case-results/, location pages | "WhatsApp" |
| e | "Anticipatory Bail Granted: …" case-note titles and the results strip | /case-results/, service pages, homepage | Keep the factual case notes and order links. Retitle each note by issue, e.g. "Anticipatory bail, Section 482 BNSS: witness later made an accused". Drop the strip from service pages. |
| f | "6+ years" | /about/, location pages, 498A page | Accurate from 9 Dec 2026. Option: "Enrolled 2020" (never goes out of date). |

If you say "change" to a–d and f, I re-enable the reviewed snippet 15 and set `AKC_HOME_COPY_FIXES` back to true. Both were written and tested on 19 Nov. A small new snippet then covers /about/, /contact/ and the two archive pages, which snippet 15 did not reach. Item e is a separate content job; I would draft every new title for you to check first.

## P5 — Website enquiry email (J2)

This is unchanged from my earlier message. The wp-config SMTP login (claude@advocateakashchikate.com) fails with "Could not authenticate".

Steps:
1. Reset that mailbox's password on the server to the value already in wp-config.
2. Install Flamingo, so every form entry is also saved in WordPress.
3. Send one test enquiry and confirm it reaches you.

- **Rollback:** deactivate Flamingo. The mailbox reset is not reversible to an unknown old password, but nothing else uses that mailbox.

## After any approved change

1. Clear the W3TC cache (one-time snippet 22) and purge Cloudflare.
2. Re-crawl the 170 URLs and run the phrase scan.
3. Note the change date for GSC comparisons. These dates go in the Phase 5 workbook, sheet B.
4. Commit the backups and the snippet copies to the repo.

## Reply format

For example: "P1 yes, P2 yes, P3 yes, P4 a change b change c change d change e keep f enrolled, P5 yes".
