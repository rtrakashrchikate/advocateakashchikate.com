# Leads and ranking round 2: 10 Dec 2026

Approved by the owner: "Do all". Backups are in `advocateakashchikate.com-audit/backups/v24-bhc-keywords/`. All changes below are live; caches were purged and titles were checked on the live site.

## Done

1. **MCOCA (post 2595).** 10,759 impressions, CTR 0.37%, position 7.6. New Rank Math title "MCOCA Act Explained: Full Form, Punishment, Bail Rules". The new description gives a reason to click instead of the whole answer.
2. **"PCR full form police"** (about 5,000 impressions a month across its variants, almost no clicks; Google was showing the Marathi post 2921).
   - **English practice page 2904:** added a "PCR and MCR full form in police and court" section (Police Custody Remand / Magisterial Custody Remand) and retitled it "PCR, MCR Full Form | Police Custody Remand Lawyer, Pune".
   - **Marathi post 2921:** title changed to Marathi first.
3. **Online FIR (post 3081).** "online fir" had 3,567 impressions at position 9.1.
   - Added a quick-steps box at the top, linking the official portal citizen.mahapolice.gov.in (checked: HTTP 200).
   - New title "Online FIR Maharashtra: How to File a Police Complaint Online".
4. **Lawyer searches.**
   - EOW page 2578 retitled "EOW and MPID Act Lawyer in Pune: Financial Crime Defence" ("mpid act lawyer pune" is at position 20.6).
   - False FIR post 2824 retitled "Criminal Lawyer for False FIR in Pune: Remedies and Steps".
5. **Internal links.** 18 top-traffic guides (English, Hindi and Marathi) now have a "Facing this in Pune?" line before their FAQ. It links to /practice-areas/criminal-defence/, one practice page that fits the topic, and the Shivajinagar and Pimpri-Chinchwad area pages.
6. **Marathi MCOCA (post 2934).** "mcoca act in marathi" gets about 1,000 a month and the page ranks around 12. Retitled "MCOCA Act in Marathi: मकोका कायदा, शिक्षा आणि जामीन", and "मकोका" plus the Marathi full form added to the opening.
7. **Pages competing with each other: refocused, nothing merged.**
   - Post 2592 is now the "Section 138 NI Act" explainer.
   - Practice page 2576 is now "Cheque Bounce Lawyer in Pune".
   - "section 482 bnss" and "anticipatory bail meaning" were removed from the focus terms of anticipatory bail practice page 2565.
   - "bail lawyer in pune" was added to regular bail practice page 2566.
8. **Descriptions.** Eight descriptions over 160 characters were trimmed (3202, 3085, 3080, 3069, 2984, 2983, 2938, About 2553). Titles over 65 characters: only the thank-you page remains, which is not relevant.
9. **Featured images.** Added to 109 and 318, English and Hindi (media 3401, 3403, 3405, 3407). Each is 1200x800 with alt text, rendered from a library stock photo plus text.
10. **Lead tracking.** It already exists: GA4 GT-M3SMZ4NS fires the events generate_lead and whatsapp_click. Reading the numbers needs one more Porter account slot (owner to approve).
11. **Speed.** Measured on a Pixel 7 profile, /quash-fir-india/: DOMContentLoaded 1.8 s, load 2.5 s. About 1 MB of uncompressed JavaScript comes from two gtag.js loads (GA4 GT-M3SMZ4NS, already delayed, plus Google Ads AW-10830296684). Left unchanged, to avoid breaking Ads conversion tracking.

## Waiting for the owner

- **Hindi MCOCA page.** Draft at `drafts-mcoca-hindi/mcoca_hi.html`. Publishing was blocked pending explicit approval. Target demand is about 1,500 a month across "mcoca act in hindi" (1,000), "kya hai", "meaning in hindi" and "punishment in hindi" (AnswerThePublic, ESTIMATED). The legal text was checked on Indian Kanoon (doc 38034089): s.2(1)(d)–(f), s.3, s.4, s.18, s.21(2)–(5) and s.23. When published, also add the new ID to snippet 24 (`$hindi` list, plus hreflang hi-IN on 2595 and 2934).
- **Google Business Profile post.** It cannot be undone, so it needs approval. The Ryze plan has ended; Porter's google_my_business.post_create is available.
- **Merges needing 301 redirects.** 2594 (bail after arrest) into 3265, and 2588 (498A post) into practice page 2571.
- **GA4 reporting.** Needs one Porter account slot.

## Published 10 Dec (owner: "Yes")

- **Hindi MCOCA page: post 3410**, /mcoca-act-hindi-makoka-saza-jamanat/, category Criminal Law.
  - **Snippet 24 updated.** The repo copy is `wp-plugins/akc-hindi-lang/akc-hindi-lang.php`; the backup is `snippet-24-before-mcoca.json`.
  - **Language tags:** 3410 now has `lang="hi-IN"`. The hreflang trio was checked live: 2595 = en-IN and x-default, 2934 = mr-IN, 3410 = hi-IN.
  - **Visible links between the three pages:** English 2595 links to the Hindi and Marathi pages; Marathi 2934 links to the Hindi page.
- **Google Business Profile post** on the Shivajinagar location (locations/2716754342383561910), localPost 8549064221744243493. It covers Bombay High Court bail, anticipatory bail and Section 528 quashing, uses the High Court share photo, and has a "Learn more" button linking to /bombay-high-court-lawyer-pune/ (utm_campaign=gbp_post). Google returned state PROCESSING.
- **Second listing found.** The same Google account has a second listing, locations/14876344322776914031, "Advocate Akash Chikate" at Pimple Gurav, primary category "Lawyer". The owner should decide whether it is wanted: duplicate listings can split reviews and ranking.
- **Owner decision, 10 Dec: keep both Google listings** (Shivajinagar and Pimple Gurav). No change made.

## Done 10 Dec (owner: "Yes to both"; no tracking tag on Pimple Gurav; focus on the Shivajinagar listing)

- **Merge: post 2594 into post 3265.** 2594 (/bail-after-arrest-pune-guide/) was merged into 3265. Added "Common bail conditions in Pune courts" and "If you cannot arrange a surety" (personal bond, DLSA, link to 3224). 2594 is now a draft.
- **Merge: post 2588 into practice page 2571.** 2588 (/498a-domestic-violence-defence-pune/) was merged into practice page 2571. Added "Can a 498A case be settled?" (*B.S. Joshi*, 2003), the free 498A guide download box, and 4 FAQs. 2588 is now a draft.
- **Testimonials removed.** The 5-star client testimonial blocks were removed from the stored content of 2571 and 2572 (cyber). They were already hidden on the live site, but were removed from the source for BCI Rule 36.
- **Redirects.** Snippet 33 now has 301s for both old URLs; the repo copy is wp-plugins/akc-redirects-dec2026/redirects.php. Both were checked live and return 301.
- **Marathi pairing.** Snippet 24 now pairs Marathi post 2930 with practice page 2571 (en-IN/mr-IN/x-default), checked live.
- **Internal links.** Links were repointed on 11 pages: 3285, 3224, 3222, 3068, 3067, 3066, 3052, 2919, 2930, 2568 and 2565.
- **GA4 report.** See GA4-LEADS-10DEC.md.

## Done 10 Dec, later (owner: approved both)

- **Criminal defence page (practice page 2568).**
  - **New opening paragraph** that answers "criminal lawyer in Pune" directly: name, enrolment number, Shivajinagar office, areas of work, the courts covered (Pune, Pimpri-Chinchwad, Bombay High Court) and languages.
  - **WhatsApp/call box added.** The page had none before.
  - **New "Recent case notes" section** linking 6 case notes (3216, 3215, 3210, 3209, 2638, 2632), using the same Rule 36 disclaimer framing as the case notes themselves.
- **Anticipatory bail page (practice page 2565).**
  - **New section "When anticipatory bail is not available".** Each exclusion was checked:
    - s.482(4) BNSS (BNS s.65 and s.70(2)), checked on Indian Kanoon doc 73182733;
    - MCOCA s.21(3), checked earlier on doc 38034089;
    - SC/ST Act s.18, with the prima facie exception;
    - UAPA s.43D(4), checked on doc 96524627.
  - **Comparison table** of anticipatory, regular and interim bail.
  - **Hindi and Marathi summaries** (lang attributes), with a link to the Hindi page 2984.
- **Checks.** Both pages were checked live and on mobile (no horizontal page scroll).

- **Owner decision, 10 Dec:** do not work on Section 138 / cheque bounce for now.

## Published 10 Dec, later (owner: "Yes")

- **Hindi Section 528 BNSS page: post 3425**, /dhara-528-bnss-hindi-fir-radd-482-crpc/, category Criminal Law.
  - **Target searches:** "section 528 bnss in hindi" (210 a month), "under section 528 bnss in hindi" (30) and "528 bnss kya hai", from AnswerThePublic (ESTIMATED).
  - **Legal content:** taken from the facts already verified for English page 3069 and judgments page 3080 (Bhajan Lal, Gian Singh, Neeharika, Pradnya Pranjal Kulkarni). The bare text of s.528 is given as a plain summary, not an official translation.
  - **Language tags (snippet 24):** 3425 now has `lang="hi-IN"`, and the hreflang pair en 3069 / hi 3425 was checked live. English page 3069 now has a visible "हिंदी में पढ़ें" link.
  - **Checks:** mobile check passed (no horizontal page scroll). The draft is kept in drafts-528-hindi/.
