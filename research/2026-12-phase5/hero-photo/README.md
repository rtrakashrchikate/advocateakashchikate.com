# Hero photo, Bombay HC steps (prepared 10 Dec 2026; NOT live)

**Source:** the owner's photo IMG_8976.jpeg (1919×2559), uploaded 10 Dec 2026, intended to replace the AI-generated hero image.

## Edits (scripts: mask.py, final.py)

- **Crop:** 4:5, matching the hero arch frame, with the face in the upper third. The building sign is cropped out.
- **Background:** separated from the subject with OpenCV GrabCut, then toned down (saturation ×0.6, brightness ×0.6) and blended 28% toward site navy #0E1B2E. It has a slight depth blur and a soft vignette.
- **Subject:** harsh midday highlights softened, mild contrast and warmth added. The face is not retouched.

## Files

- **Sizes:** 1000w (jpg/webp), 847w and 800w webp. The site currently uses akash-chikate-hero-desktop-847w.webp and akash-chikate-hero-800w.webp.
- **Previews:** hero-desktop.png and hero-mobile-portrait.png. Both are live homepage screenshots with only the image swapped in the browser.

## To go live (needs the owner's OK)

1. Upload to the media library.
2. Change the hero `<img>` src in snippet 13, and the 800w reference.
3. Flush caches.

The About section reuses the same file with alt text "in his Pune office". Either keep the current image there, or change that alt text, because the new photo was taken at the High Court, not in the office.

## Live, 10 Dec 2026 (owner: "Yes to both")

**Media:**
- 3361: akash-chikate-hero-hc-847w.webp
- 3362: akash-chikate-hero-hc-1000w.webp

Uploaded as multipart form data; a raw binary upload was blocked by ModSecurity (406). Alt text on 3361: "Advocate Akash R. Chikate, criminal lawyer in Pune, at the Bombay High Court".

**Snippet 13:** only the hero `<img>` was changed. It now uses the new src with an 847w/1000w srcset and the new alt text; height 1059 matches the new 4:5 file.

**About section:** unchanged. It still uses the 2026/07 image with the alt text "in his Pune office".

**Backup:** `advocateakashchikate.com-audit/backups/v23-hero-photo/snippet-13-before.json`

**Caches:** W3TC and Cloudflare flushed.

**VERIFIED:** live screenshots `live-desktop.png` and `live-mobile.png`. On desktop the page loads the 847w file; on mobile it loads the 1000w file.

**Not changed:** the schema `image` for Person and LegalService still points to the old akash-chikate-hero-800w.webp. That value is set outside snippet 13.

**Undo:** restore the snippet 13 code from the backup, then flush the caches.

## Schema photo, 10 Dec 2026 (owner: "Yes")

**Source of the old image:** the AKC Compliance & Leads plugin (`akc-compliance-leads/schema.php`) hard-codes `$hero = .../2026/07/akash-chikate-hero-800w.webp` as the image for the Person, LegalService and Pimple Gurav office nodes. The file was located with a temporary read-only REST helper in snippet 27. The first attempt threw a PHP error on that one REST request only; the site stayed 200 throughout. The helper was then emptied and deactivated.

**Fix:** snippet 34, "AKC schema photo" (code in `wp-plugins/akc-schema-photo/akc-schema-photo.php`). It replaces that URL with `2026/12/akash-chikate-hero-hc-1000w.webp`, but only inside `<script id="akc-schema">`. It runs on both `w3tc_process_content` and an output buffer.

**VERIFIED:** on /, /about/, /contact/ and the 109 page, the schema uses the new photo, contains no old URL, and the JSON-LD is valid.

**Left unchanged on purpose:**
- the About page photo (option `akc_about_photo`);
- the homepage og:image and twitter:image (social share preview), which still use the old image through i0.wp.com. These are awaiting the owner's decision.

## Homepage share preview, 10 Dec 2026 (owner: "Yes")

**Why a filter was needed:** the front page (2551) has no featured image or share-image meta, so Rank Math fell back to the old AI portrait (served via i0.wp.com, 800×993 webp, twitter:card "summary").

**New share image:** media 3363, `akash-chikate-advocate-share-1200x630-1.jpg`. It is a 1200×630 landscape crop of the same edited photo, with alt text.

**Snippet 34, extended (front page only):**
- og:image, og:image:secure_url and twitter:image now point to media 3363;
- width 1200, height 630, type image/jpeg;
- twitter:card changed to summary_large_image.

**Backup:** `advocateakashchikate.com-audit/backups/v23-hero-photo/snippet-34-before-share.json`

**VERIFIED** after cache flushes, fetched as an iPhone browser, facebookexternalhit and WhatsApp: the new tags are served and no old URL remains. Other pages are unaffected; /about/ and /contact/ keep their own cover image.

**Note:** WhatsApp and Facebook cache previews. Old shares can keep the old picture for a few days. Facebook's Sharing Debugger ("Scrape Again") refreshes it immediately.
