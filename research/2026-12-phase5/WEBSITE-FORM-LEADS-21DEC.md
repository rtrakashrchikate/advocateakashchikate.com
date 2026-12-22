# Website form enquiries going to an unread inbox, 21 Dec 2026

## Finding (VERIFIED)

- The contact page form (Contact Form 7, "Consultation Form", ID 2561) emails every enquiry to contact@ (the domain inbox). The owner does not read this inbox, and forwarding is still pending; it was already an open owner action, including an unread 25 Nov enquiry from Lohgaon.
- Flamingo, an active plugin, stores a copy of each submission in WordPress (WP Admin → Flamingo → Inbound Messages).
- **Count:** 45 submissions between 2 Dec, 23:54, and 21 Dec 2026, 09:23 (server time). They come from 37 distinct minutes: four same-minute bursts (4 + 4 + 2 + 2) are likely duplicates or bots.
- **Pages:** all came from the homepage or /contact/.
- **Spam:** none is marked as spam. Whether each one is genuine has not been checked, because the message contents were deliberately not read, to keep enquirers' personal data out of this log.
- **Method:** a temporary, admin-only REST route (snippet 36) returned only the date, status, form name and page URL. It was deactivated and emptied straight after use.

**For comparison:** GA4 shows about 125 call and WhatsApp clicks a month. Form enquiries are therefore a large, unanswered lead channel.

## Proposed (awaiting owner approval)

1. Change the Consultation Form recipient to the owner's main inbox. Optionally keep contact@ as CC.
2. Add an auto-reply to the enquirer (CF7 Mail (2)): received, plus call or WhatsApp numbers for urgent matters. No advice and no promises (Rule 36).
3. Track a form submission as a GA4 key event, so it is counted alongside calls and WhatsApp clicks.

## Owner action now

Open WP Admin → Flamingo → Inbound Messages and call back the genuine December enquiries.

## Done, 21 Dec 2026 (owner: "Yes to all")

1. **Form 2561:** the recipient is now the owner's main Gmail, with `Cc: contact@advocateakashchikate.com`. The address is not recorded here, for privacy. The pre-change backup is kept only in the session scratchpad, because it contains the address.
2. **Mail (2) auto-reply** is on. It goes to `[akc_email]` with this text:
   > We have received your message. For urgent matters call 84119 82241 or WhatsApp 86984 00302.

   It is followed by the office signature and "This is an automatic reply. It is not legal advice."
   - CF7 shows a config warning for this, because the email field is optional. The CF7 6.2.6 source shows that a failed Mail (2) does not affect the main mail or the form status (`submission.php`, `mail()`), so the form still works when the email box is left empty.
3. **Akismet spam check** was added to the name and email fields (`akismet:author`, `akismet:author_email`).
4. **GA4 tracking:** already in place. The site script fires `generate_lead` on `wpcf7mailsent`, and it is already a key event. GA4 counted only **2** generate_lead events from 21 Nov to 20 Dec, against 45 Flamingo records. This suggests most stored submissions were bots posting directly, without a browser.

## Live test (one submission labelled "TEST … please ignore")

- **HeadlessChrome user agent:** HTTP **406 from ModSecurity** (the host firewall).
- **iPhone Safari user agent:** `mail_sent`.
- Empty posts from Windows Chrome, Mac Safari and Android Chrome user agents all returned 200 (validation_failed). So real browsers are not blocked.

## Deliverability problem found (VERIFIED)

- WP Mail SMTP is set to the **"mail" (PHP mail) mailer**, not SMTP.
- DNS for the domain:
  - SPF = `v=spf1 a mx include:websitewelcome.com ~all`;
  - DMARC = `p=quarantine`;
  - no DKIM record found at the `default` selector.
- The test email did **not** arrive in the inbox. Gmail shows **2 messages in Spam** from the last 2 days; their content is hidden by the connector.
- Likely cause: PHP mail without DKIM, so DMARC fails and Gmail quarantines the message. Auto-replies to clients will probably go to their spam folders too.
- The lead-magnet plugin also emails its admin notices to the Yahoo admin address through the same mailer.

## Owner actions needed

1. In Gmail, open **Spam** and mark the two test emails **Not spam**. On a computer, also create a filter: from `wordpress@advocateakashchikate.com` → Never send to Spam.
2. Fix the sending, choosing one:
   - **(a)** In WP Mail SMTP, switch the mailer to "Other SMTP" (mail.advocateakashchikate.com, 587, TLS) and enter the mailbox password in WordPress yourself; or
   - **(b)** turn on DKIM in the hosting cPanel (Email Deliverability).

## Correction (22 Dec 2026)

Items 1–3 above did **not** save on 21 Dec. The Contact Form 7 REST endpoint returned the new settings but did not write them to the database (form 2561 still showed "last modified 4 Oct 2026"). Found during the 22 Dec full pass.

Fixed on 22 Dec by saving through CF7's own `WPCF7_ContactForm::save()` in a one-time admin-only route (removed afterwards). Checked directly in the database:

- recipient is the owner's Gmail, with `Cc: contact@advocateakashchikate.com` and `Reply-To: [akc_email]`;
- Mail (2) auto-reply is on, to `[akc_email]`;
- Akismet tags are on the name and email fields.

The same save also made the message box optional and added the privacy warning (see `FULL-PASS-REPORT-22DEC.md`).

Test: one enquiry marked "TEST website form check 22 Dec" returned `mail_sent`. It reached the Gmail **inbox** (not spam), with Cc to contact@.
