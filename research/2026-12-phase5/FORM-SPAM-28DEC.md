# Contact form spam, 28 December 2026

Checked by counts and patterns only; no message was opened or shown.
- 140 entries from 2 to 28 Dec, 87 of them on 28 Dec; 84 of those came from one address. Form had no spam protection (Akismet has no key; no captcha).
- 94 phone entries had 9 digits. 13 entries carried one identical message with 13 different phones and emails.
- INFERRED: few or none of the 140 are genuine enquiries. Of 19 with an Indian mobile format: 13 are the identical message, 3 contain links, 3 match our own test period or test browser. Two more had a + country code. Earlier advice to "call back" Flamingo enquiries was therefore wrong.
- The automatic reply was switched on, so it went to whatever addresses the bot typed in.

## Fix: snippet 45, code in wp-plugins/akc-form-guard-dec2026/form-guard.php
Phone format check (Indian mobile or landline; + country code for others); hidden trap field; needs a real tap or keypress and 3 seconds; no links or Cyrillic/Chinese/Korean/Thai text; same message seen twice before; more than 5 per hour per address. Blocked spam gets no email and no auto-reply and stays in Flamingo > Spam. The visitor is shown the call and WhatsApp numbers. Wrong phone numbers are not stored.

Tests with email off: two real-visitor runs sent (Indian and UK number); 9-digit phone, link, and two direct bot posts refused. Test entries deleted; temporary test switch cleared.
Undo: turn off snippet 45. Next step if spam returns: Cloudflare Turnstile (needs the owner's free keys).

Owner approved: 132 old bot entries moved to Flamingo > Spam (85 flood address, 31 invalid phone, 16 identical message); 8 left in the inbox. IDs in form-spam-moved-ids-28dec.json; set post_status back to publish to undo. The time stamp Flamingo uses to clear spam after 30 days was not set, so these are not auto-cleared.
