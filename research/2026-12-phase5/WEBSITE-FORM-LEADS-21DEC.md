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
