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
