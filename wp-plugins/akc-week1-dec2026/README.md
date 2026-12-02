# Week 1 changes (2 Dec 2026), owner approved "yes to all"

| Item | Live change | Undo |
|---|---|---|
| P1 | Snippet 28 "AKC practice-areas FAQ fix": anticipatory-bail FAQ now states s.482(3) BNSS | Deactivate 28 |
| P2 | Post 2816: "over eight years" → "(enrolled December 2020, MAH/4681/2020) practises" | Restore from backups/v15-before-week1/post-bail-rejected.json |
| P3 | Snippet 19: rating line returns '' | Remove the early return (backup snippet-19.json) |
| P4e (part) | Snippet 19: results strip returns '' (case notes stay at /case-results/) | Same |
| P4a–d,f | Snippet 15 re-activated; snippet 13 AKC_HOME_COPY_FIXES = true; new snippet 29 (this folder, p4-*.php) for about, contact, archives, location body, 498A, FAQ "first consultation is free" | Deactivate 15 and 29; set flag false |
| P4e (rest) | Case-note retitles: drafted for owner check, not applied | — |

Not changed on purpose: /legal-fees-consultation/ (fee page; still says first consultation free and lists ₹ figures; owner decision).
Re-crawl after changes: backups/v15-before-week1/crawl-after-week1.json (170/170 200; 0 pages with rating line, 24/7, "years experience", "WhatsApp Emergency").

## P5 website email (2 Dec 2026)
- Before: wp_mail → "SMTP Error: Could not authenticate."
- Reset claude@ mailbox password on the server to the wp-config WPMS_SMTP_PASS value (temporary admin-only REST helper in snippet 27; password never returned; helper emptied and route now 404).
- After: wp_mail test sent OK; Contact Form 7 form 2561 test enquiry ("TEST - website form check") returned mail_sent.
- Flamingo 2.6.4 installed and active: every form entry is also stored in WordPress (Flamingo → Inbound Messages). Undo: deactivate Flamingo.
