# Ubersuggest "next actions" exports (22 Dec 2026)

**What the files contain:**
- The "done" and "ignored" files are empty.
- The to-do file has 28 quick wins, 1,317 competitor-gap keywords and 2 SEO issues.

## SEO issues

| Issue | Status |
|---|---|
| "10 pages blocked from search engines" | ⚪ Intentional. These are the 10 free guide pages, which are noindex. |
| "2 titles too long" | ✅ Already fixed on 21 Dec (posts 3325 and 3334, now 48 and 41 characters). Ubersuggest's crawl predates the fix. |

## Quick wins acted on (titles; old titles backed up in `quickwin-titles-before-22dec.json`)

| Page | Ubersuggest position | New title |
|---|---|---|
| 2710 murder 103 | #89 for "murder bns section" | Section 103(1) BNS Murder (IPC 302): Punishment and Bail |
| 2828 fees | #24 for "criminal lawyer fees" | Criminal Lawyer Fees in Pune: How the Cost Is Fixed |
| 2916 view FIR | #11–#20 for "maharashtra police online fir" | Maharashtra Police FIR Online: View and Download FIR Copy |
| 2604 online fraud | #26 for "cyber crime helpline number pune" | Online Fraud in Pune: Cyber Helpline 1930 and How to Complain |
| 2920 charge sheet | #37 for "what is charge sheet" | What Is a Charge Sheet? What Happens After It Is Filed (BNSS) |

The remaining quick wins point to pages that already target the keyword in their title. Many of them also got content and link work this month.

## Competitor gaps

Most of the 1,317 keywords are not relevant:
- US-style searches (immigration, DUI, personal injury);
- other cities;
- cheque bounce (Section 138), which the owner paused;
- generic definitions.

Relevant gaps:

1. **Pune District Court, Shivajinagar.** Ubersuggest, India, ESTIMATED volumes:
   - "pune district court" 9,900
   - "pune district court case status" 8,100
   - "shivajinagar court pune" 3,600
   - "pimpri chinchwad court" 1,600

   The live search results show the official site first, then indrajitdongre.com's guide, which Google's AI answer cites.

   **Draft created: post 3544** "Pune District Court, Shivajinagar: Case Status, Cause List and Contact" (`?p=3544`). It uses only facts from pune.dcourts.gov.in:
   - address, Registrar phone and email;
   - the 1928 opening;
   - case-status search options and court complexes;
   - the cause list;
   - the police-station-wise Magistrate list (dated Nov 2023) and the duty Magistrate;
   - Office Orders Tech/Criminal/17/2026 and Tech/Civil/22/2026, dated 23 Jan 2026 and effective 25 Jan 2026, which moved pending PCMC criminal (Sessions) and civil/matrimonial cases to new Pimpri-Chinchwad courts. I read the scanned orders themselves.

   Publishing was held for the owner's approval, so it is a draft. Local copy: `drafts-full-pass/pune-district-court-shivajinagar.html`.
2. **"section 85 bns"** (the new 498A). The 498A practice page covers it. A standalone Section 85 BNS explainer (English and Hindi, like the BNS series) is the next candidate, as a draft.
3. **"csr full form in police", "complaint about police", "case withdrawal letter from police station":** possible small FAQ additions. Not done.

## Follow-up (same day, after the owner's instruction "publish the court guide and do section 85 BNS")

### Court guide published
- Post 3544 is live at /pune-district-court-shivajinagar-case-status/ (200, index, canonical correct, FAQ schema).
- Linked from the Pimpri-Chinchwad location page (2613), the Shivajinagar location page (2612) and FIR status (3082).
- Backup: `court-guide-links-before.json`.

### Section 85 BNS: two drafts for owner review (not published, no "Reviewed by" line)

| Language | Post | Slug |
|---|---|---|
| English | 3547 | /section-85-bns-cruelty-ipc-498a/ |
| Hindi | 3548 | /bns-dhara-85-kroorta-498a-saza-jamanat-hindi/ |

Local copies are in `drafts-full-pass/`.

**Statute:** BNS ss.85, 86 and 80 (Indian Kanoon text).

**BNSS First Schedule entry for s.85** (doc 91117739):
- 3 years and fine;
- cognizable only on information from the aggrieved woman, a relative by blood, marriage or adoption, or a notified public servant;
- non-bailable;
- triable by a Magistrate of the first class;
- not in either s.359 compounding table.

**Judgments.** Each was read from the Indian Kanoon full text, and every quotation was checked against it. (CaseBench's daily limit was used up, so verify_quotes was not available.)

| Case | Paras relied on | What it supports |
|---|---|---|
| *Achin Gupta v. State of Haryana*, 3 May 2024 (doc 172613397) | 39, 40 | "verbatim reproduction"; request to the Legislature |
| *Arnesh Kumar v. State of Bihar*, 2014 (doc 2982624) | directions | no automatic arrest; extends to offences up to 7 years |
| *Dara Lakshmi Narayana v. State of Telangana*, 10 Dec 2024 (doc 93461652) | 18, 21, 33 | vague and omnibus allegations; retaliatory FIR; quashed |
| *Mukesh Bansal v. State of U.P.*, Allahabad HC, 13 Jun 2022 (doc 120691251) | 35 | 2-month cooling period; Family Welfare Committee |
| *Shivangi Bansal v. Sahib Bansal*, SC, 22 Jul 2025 (doc 41565735) | 26 | the guidelines "shall remain in effect and be implemented by the appropriate authorities" |

The page says plainly that how these guidelines apply in Maharashtra has to be checked case by case.

**For the owner to check:** the Family Welfare Committee paragraph, and whether to mention any Bombay High Court practice on it.

**When publishing:** add the 3547/3548 en/hi pair to snippet 24 (hreflang) and add 3548 to the `$hindi` list.

### Section 85 BNS published (22 Dec 2026, owner: "Good to go")

- **Live, both 200 and indexable:**
  - 3547 /section-85-bns-cruelty-ipc-498a/
  - 3548 /bns-dhara-85-kroorta-498a-saza-jamanat-hindi/
- The internal draft comment was removed. No "Reviewed by" line was added.
- **hreflang:** the en/hi pair 3547/3548 was added to snippet 24 and to the repo file `wp-plugins/akc-hindi-lang/akc-hindi-lang.php`; 3548 was added to `$hindi`. Live check: hreflang en-IN, hi-IN and x-default are correct, and the Hindi page renders `lang="hi-IN"`. Backup: `snippet24-before-s85.json`.
- **Links in:**
  - 498A practice page (2571)
  - 498A FIR for husbands (2815)
  - Bharosa Cell (2922)
  - the converter-table row 498A → 85 (2924)

  Backup: `s85-links-before.json`.
