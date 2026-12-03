# Four AnswerThePublic articles (published 3 Dec 2026, 17:28–17:34 IST): review and changes

## Legal check (VERIFIED against the BNSS text, Indian Kanoon doc 91117739)

The statements on the following provisions are correct: s.35(3)–(7), s.187(2)–(3), s.482, s.487, s.490 and s.531 (savings).

**Errors found in the OLD default-bail guide (post 2605).** These were not carried over:
- NDPS commercial-quantity cases are given "90 days". The NDPS Act allows longer.
- The guide counts the period from judicial remand only.

## Owner decisions and what was done

### Default bail: kept post 3295, /default-bail-bnss-section-187/

- Old post 2605 was set to draft and now redirects (301) to 3295.
- The link to the retired page was repointed.
- Links to the practice page and the Marathi version were added.

### FIR quashing: kept post 3285, /quash-fir-india/

Old post 2586, /fir-quashing-bombay-high-court-pune/, was merged into it:
- the "quash petition" meaning;
- the FIRs commonly taken to the High Court;
- the documents table;
- interim relief (*Neeharika*);
- fees, what decides the cost, and timelines;
- the call/WhatsApp box;
- 6 FAQs and the related-guides list.

Other changes:
- New Rank Math title: "Quash an FIR in India: Grounds, Process, Fees and Time". The old guide ranked #8 for "fir quashing fees".
- The line "This is information, not solicitation." was removed.
- Post 2586 was set to draft and now redirects (301) to 3285.

### Release after bail: split by topic

**Post 3290 is now THE release page.** Added to it:
- s.487 (release order) and s.490 (cash deposit);
- the *In Re: Policy Strategy for Grant of Bail* (31 Jan 2023) directions. These replace an unsourced "some guidance mentions…" sentence.
- 2 Hinglish FAQs.

**Post 3050, the Yerwada page, now covers mulakat only.**
- Its release sections and FAQs were removed and replaced by a short section linking to 3290. The legal-aid paragraph was kept.
- Title: "Yerwada Jail Mulakat and e-Mulakat: A Guide for Families in Pune".
- Rank Math title, description and focus keywords were updated.
- The URL is unchanged.

### Section 35 notice: merged post 3280 into practice page 2906

The following moved from 3280 to the practice page:
- verifying the notice;
- asking for a new date;
- taking a lawyer;
- how to reply: what to include, two sample letters, what to leave out, and how to deliver;
- documents to carry;
- originals and receipts.

Practice page Rank Math title: "Section 35 BNSS (41A) Notice: What to Do and How to Reply".

Post 3280 was set to draft and now redirects (301) to /practice-areas/police-notice-section-35-bnss/.

### Fixes on every surviving page

- Internal links no longer carry nofollow or open in a new tab.
- Links to third-party blogs (scconline, niyam.ai, righttoinformation.wiki, legalrepublic, lawizard, juniorlawyer, drishtijudiciary, livelaw, lawbeat, scribd) were removed; the anchor text stays.
- Kept: Indian Kanoon, the Supreme Court site (digiscr), and news reports.
- The hand-coded JSON-LD was removed.
- Added: "Reviewed by Adv. Akash R. Chikate (MAH/4681/2020) on 3 December 2026".
- Featured images 3294, 3289 and 3284 now have alt text.

### Site-wide

- Internal links were repointed in 20 pages and posts. Backups are named `<type>-<id>-before-link.json`.
- Links to the Yerwada page that said "mulakat and release after bail" now link to both pages.
- Snippet 33 now holds four 301 redirects. Code: `wp-plugins/akc-redirects-dec2026/redirects.php`.
- W3TC, Cloudflare and the Rank Math sitemap cache were cleared, using temp snippet 27, which was then emptied and deactivated.

## Verified live (3 Dec)

- All four old URLs return 301 to the right page.
- The surviving pages return 200.
- None of them has third-party blog links or internal nofollow links.
- The sitemap lists the new URLs and not the old ones.

## Undo

1. Remove the redirect line from snippet 33.
2. Set the old post back to "publish".
3. Restore the content from the JSON files in this folder.
