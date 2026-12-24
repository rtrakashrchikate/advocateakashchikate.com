# Unlighthouse, 24 December 2026

- Skill installed from skilld.dev (harlan-zw/unlighthouse, commit 8fca9028, verified). Runs with unlighthouse@1.0.0-beta.8 and Node 24 in a scratch folder, `--auditor riplh --layer static`: 208 pages in one minute.
- Google Lighthouse 13, mobile, one run each: NDPS service page 84 performance, 93 accessibility, 100 best practices, 100 SEO. Mutual divorce page 93, 97, 100, 100.
- Fixed: `.akc-cta-note` text on nine service pages was dark on navy (contrast 1.2 to 2.4). Also disclaimer text, a main landmark, and heading levels in the footer and sidebar. Theme files edited: header, footer, single, single-practice_area, single-case_result. Backup: `backups/a11y-24dec`.
- Left alone: ten `/free-*` guide pages are noindex on purpose. Render-blocking CSS (about 1 second estimated) not changed.

## Second run (same day)

Google Lighthouse 13, mobile, one run each. Performance: home 82, bail 91, Bombay High Court 92, which-bail 80, Pune Camp 93, contact 71. SEO and best practices 100 on all six.

- Contact: the Google map now loads only on scroll. 71 to 80; largest content 7.0 s to 4.4 s.
- Which-bail article (3265): image replaced with a 53 KB WebP (the old PNG stays in the media library). 80 to 91; 4.5 s to 2.9 s.
- "Learn More" button on articles is now "View This Service". Pale text on the contact page darkened.
- Not changed: render-blocking styles (about 1.1 s estimated on every page) and web fonts. Revisit after 7 January.
