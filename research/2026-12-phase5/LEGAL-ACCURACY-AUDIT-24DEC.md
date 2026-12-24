# Legal accuracy audit, 24 December 2026

Why: two older pages (divorce, discharge) had wrong law. All 210 published items were then checked.

- **Section numbers (machine check):** 354 CrPC to BNSS pairs compared with the BNSS text; IPC to BNS pairs compared with the BNS text. Only 2816 needed a change.
- **Older articles read in full (28), 25 corrected:** see `wp-plugins/akc-legal-fixes-dec2026/fixes.py` for every old and new passage.
- **Main errors fixed:** 2818 negligent death shown as non-bailable (Section 106(1) BNS is bailable); 2719 accused's statement is Section 351 BNSS and police statements Section 180; 2716 and 2589 stalking is Section 78 BNS, up to 5 years on repeat conviction; 2714 defamation is non-cognizable and bailable, certificate is Section 63(4) BSA; 2713 no three-day deadline for protection orders; 2587 Sections 53 BNSS and 23 BSA; 2816 route after arrest and MCOCA; 2817 and 2824 withdrawal of FIR and interim relief; 2712 India is not in the Hague Convention.
- **Claims removed:** "8+ years of experience" (2815, 2821; enrolled December 2020), "vast majority of bail applications succeed" (2818, 2819), "enrolled at the Bombay High Court" (2816, 2819, 2821).
- **Eight free PDF guides rebuilt:** `lead-magnets/corrections.py`, built by `create_pdfs.py`. Worst error: guide 6 said Section 85 BNS can be compounded. Guide 4 had the wrong methamphetamine quantities and default bail period. Live version 1.1.0. Download page wording fixed in akc-lead-magnets.php.
- **Not read in this pass:** 2593 POSH, 2597 IP, 2599 consumer, 2601 and 2829 choosing a lawyer (2829 partly), 2607 legal notice, 2828 fees. 2592 cheque bounce says "30 days" where Section 142 says one month: not changed, Section 138 work is paused.
- **Undo:** `advocateakashchikate.com-audit/backups/legal-fixes-24dec/` (pages) and `guides-24dec/` (PDFs and plugin files).

- Note: the admin email is removed from the backup copy of akc-lead-magnets.php. Put it back (wp_mail line) if that file is ever restored.

## Second pass, same day (owner: "Go ahead")

Read in full: 2593, 2597, 2599, 2601, 2607, 2828, 2829, 2592, 2812. Corrected: 2593 (appeal, annual report, training, Presiding Officer), 2599 (limits follow the amount paid, fee, time target), 2607 (notice not compulsory for consumer cases), 2592 (one month, Section 142(2) court, security cheque, notice service, settlement), 2601 (repeated words only). No change needed: 2597, 2828, 2829, 2812.
- Kept: "free consultation" and similar wording, under the owner's 19 November decision.
- 2592 is a correction only; Section 138 promotion stays paused.
- Not verified: current address of the Pune District Consumer Commission and current consumer filing fee; the page tells readers to check.
- All passages: `wp-plugins/akc-legal-fixes-dec2026/fixes2.py`. Undo: `backups/legal-fixes2-24dec/`.
