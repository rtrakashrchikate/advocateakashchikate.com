# Leads round 3, 21 Dec 2026 (owner: "Do all")

## Why these steps (data, 21 Nov – 20 Dec 2026; VERIFIED in GA4 and Search Console)

**Calls and WhatsApp clicks by page:**

| Page | Calls | WhatsApp |
|---|---|---|
| Hindi bail page 2919 | 13 | 3 |
| Hindi 103 page | 4 | 11 |
| FIR check 2916 | 0 | 8 |
| Contact | 7 | 5 |

Hindi pages bring the most leads.

**Search Console:**

| Query | Page | Impressions | Position | Clicks |
|---|---|---|---|---|
| criminal lawyer pune (and variants) | /practice-areas/criminal-defence/ | about 400 | 8–12 | 1 |
| fee / cost queries | /criminal-lawyer-fees-pune/ | about 200 | 3–6 | 0 |
| police custody lawyer pune | the family-lawyer article 2829 (wrong page, ranking on "child custody") | – | – | – |

## Done

### 1. New Hindi pages (category 45, published)

- **3487** /fir-kaise-check-kare-maharashtra-hindi/
  - Paired with 2916 (hreflang).
  - Facts are carried over from the English page, which was already verified: portal steps, ss.173(1)–(3) and 230 BNSS, and *Youth Bar Association* (2016).
- **3489** /police-custody-kitne-din-pcr-mcr-hindi/
  - Paired with practice page 2904.
  - Verified against the BNSS text:
    - s.38 (meeting an advocate during interrogation, though not throughout);
    - s.47 (grounds of arrest and right to bail);
    - s.48 (informing a relative or friend);
    - s.53 (medical examination);
    - s.58 (24 hours, excluding travel);
    - s.187(2) (police custody up to 15 days, whole or in parts, within the first 40 or 60 days);
    - s.187(3) (60 or 90 days, then default bail);
    - s.187(4) (production in person).
- Snippet 24: both IDs added to `$hindi`, plus 2 en/hi pairs. Backup: `snippet24-before-leads-21dec.json`.
- Featured images: media IDs are in the scratchpad (fir-check-hi.jpg, custody-hi.jpg).

### 2. Titles

| Page | Before | After |
|---|---|---|
| 2828 | "Criminal Lawyer Fees in Pune: What It Costs and Why" | "Criminal Lawyer Cost in Pune: How Fees Are Fixed" |
| 2904 | "PCR, MCR Full Form \| Police Custody Remand Lawyer, Pune" | "Police Custody Lawyer in Pune \| PCR, MCR Full Form, Remand" |

- The 2828 description was rewritten. No prices were added (owner preference).
- The 2904 description was also changed.

### 3. Criminal-defence page (2568)

- A "Someone arrested? The first 24 hours" box was added above "What a criminal lawyer in Pune does".
  - It cites ss.47, 48, 38, 58 and 187 BNSS.
  - It links to 2904 and the new Hindi custody page.
- FAQ schema is unchanged (19 questions).
- A "Facing this in Pune? / पुणे में वकील चाहिए?" line linking to 2568 was added before the FAQ on:
  - 3050 (Yerwada jail / release);
  - 3056 (MPID);
  - 2913 (bank account frozen);
  - 3202 (Hindi bank freeze).

Backups: `*-before-leads-21dec.json`.

### Verified live

- All pages return 200 and are set to "index, follow".
- The Hindi pages have lang hi-IN, and the hreflang tags on both sides of each pair are correct.
- The new titles are live.
- The new Hindi pages are in the post sitemap.
- On an iPhone 13 screen, the page width is 390 px, so there is no sideways scrolling.

### Not done

- 2829 (family lawyer) was left unchanged. It ranks for "police custody lawyer" only because of "child custody". The 2904 retitle addresses this instead.

## Review

On 7 Jan 2027, compare against this note:
- clicks on "criminal lawyer pune" (2568);
- the CTR of the fees page (2828);
- which page ranks for "police custody lawyer pune";
- leads from 3487 and 3489.
