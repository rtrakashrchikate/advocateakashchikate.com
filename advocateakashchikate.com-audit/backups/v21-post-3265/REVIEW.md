# Review: post 3265, "Which Bail to Apply for After an FIR: BNSS Decision Guide" (published 3 Dec 2026, 17:06 IST)

**Source:** the owner published it from AnswerThePublic. It is live, set to index, and in the category "Bail & Arrests".

## Legal check (VERIFIED against the BNSS text, Indian Kanoon doc 91117739)

| Statement in the post | Result |
|---|---|
| s.482(4) excludes s.65 and s.70(2) BNS | correct |
| s.187(3): 90 days (death, life, or 10 years or more); 60 days otherwise | correct |
| s.480(1): a police officer may release a person on bail in certain non-bailable cases | correct |
| s.478 = old s.436; s.479 = old 436A; s.35 = old 41A | correct |

No legal errors were found.

## Problems found

### 1. Cannibalisation (Phase 5 rule 6)

Post 3221, /bail-or-anticipatory-bail-which-to-apply-after-fir/ (30 Nov), covers the same question:
- Rank Math focus: "which bail after fir".
- It has an FAQ titled "Which bail should I apply for after an FIR is filed?". That is the new post's focus keyword word for word.

Both pages will compete for the same searches.

### 2. Internal links set to nofollow and opening in a new tab

Two links point to the site's own pages but carry `rel="nofollow" target="_blank"`:
- /how-to-get-anticipatory-bail-pune/, with the odd anchor "District and Sessions Court at Shivajinagar"
- /yerwada-jail-mulakat-release-after-bail-pune/

### 3. Weak external sources

The post cites taxmann.com, blog.ipleaders.in and scobserver.in instead of the bare act (India Code).

### 4. Duplicate schema in the post body

- A hand-coded Article schema names the author as an Organization, so there is no Person and no enrolment number.
- A second, hand-coded FAQPage schema adds to the one Rank Math outputs.

### 5. Missing trust and accessibility details

- There is no "Reviewed by Adv. Akash R. Chikate (MAH/4681/2020) on …" line, which the other guides carry.
- The featured image (media 3264) has no alt text.

### 6. No links to the practice pages

The post does not link to /practice-areas/bail-application/, /practice-areas/anticipatory-bail/ or post 3221.

## Bar Council Rule 36

No "best", "specialist", rating or testimonial wording was found.

## Backups

`posts-3265.json` and `posts-3221.json` in this folder.

## Applied 3 Dec 2026

Owner chose "Keep today's, retire 30 Nov" and "Yes, fix all".

### 1. Merge into post 3265

The parts unique to post 3221 were moved into post 3265:
- the "decision in four questions" table, covering the s.35(3) 7-year rule and s.480(1)(i);
- *Sushila Aggarwal* (2020);
- the MCOCA s.21(3) exclusion, previously approved on 3221;
- the "From our practice" case-note box;
- the stricter NDPS and MCOCA tests for regular bail;
- the detail on s.479 (half, or one-third for a first-time offender; VERIFIED against the BNSS);
- the *Satender Kumar Antil* section;
- the common-mistakes list, including *Kusha Duruka*;
- five FAQs;
- the contact line.

### 2. Fixes to post 3265

**Links**
- The two internal nofollow / new-tab links are now normal links.
- The taxmann, iPleaders and SC Observer links now point to the site's own explainers:
  - the s.482 explainer;
  - /practice-areas/bail-application/;
  - the default-bail guide.

**Other**
- A line linking to the practice pages and the bailable-offences list was added.
- Added: "Reviewed by Adv. Akash R. Chikate (MAH/4681/2020) on 3 December 2026".
- The hand-coded Article and FAQPage JSON-LD was removed. Rank Math's BlogPosting schema remains.
- The Rank Math focus keywords now include "which bail after fir" and "bail vs anticipatory bail".
- Media 3264 has alt text: "Decision guide: which bail to apply for after an FIR under the BNSS".

### 3. Post 3221: draft and redirect

- Post 3221 was set to **draft**.
- Snippet 33 (`wp-plugins/akc-redirects-dec2026/redirect-3221-to-3265.php`) sends /bail-or-anticipatory-bail-which-to-apply-after-fir/ to the new URL with a **301**. VERIFIED: it returns 301 to the new URL.

### 4. Internal links repointed

Eight posts now link to the new URL instead of the old one: 3223, 3222, 3085, 3068, 3067, 2710, 2594 and 2585. Backups are `posts-<id>-before-link.json`.

### 5. Caches and sitemap

- W3TC and Cloudflare were flushed.
- The Rank Math sitemap cache was cleared once, using temp snippet 27, which was then emptied and deactivated.
- post-sitemap.xml now lists the new URL and not the old one.

### Undo

1. Deactivate snippet 33.
2. Publish post 3221 again.
3. Restore post 3265 and the eight posts from the backup JSON in this folder.
