import sys, numpy as np, cv2
img = cv2.imread(sys.argv[1]); m = cv2.imread(sys.argv[2], 0); outdir = sys.argv[3]
h, w = img.shape[:2]
a = cv2.GaussianBlur(m, (0, 0), 2.5).astype(np.float32)[..., None] / 255.0
f = img.astype(np.float32) / 255.0
# background: calm the midday glare and shift toward the site's navy/gold palette
bg = cv2.GaussianBlur(f, (0, 0), 1.6)
hsv = cv2.cvtColor((bg * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
hsv[..., 1] *= 0.6; hsv[..., 2] *= 0.6
bg = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255.0
navy = np.array([46, 27, 14], np.float32) / 255.0
bg = bg * 0.72 + navy * 0.28
# subject: soften harsh sun, gentle contrast and warmth (no retouching of the face)
s = f / (1 + 0.16 * f)
s = np.clip((s - 0.5) * 1.05 + 0.5 + 0.02, 0, 1)
s[..., 2] = np.clip(s[..., 2] * 1.02, 0, 1); s[..., 0] = np.clip(s[..., 0] * 0.99, 0, 1)
comp = s * a + bg * (1 - a)
yy, xx = np.mgrid[0:h, 0:w]
d = np.sqrt(((xx - 900) / (w * 0.6)) ** 2 + ((yy - 1500) / (h * 0.6)) ** 2)
comp *= (1 - 0.4 * np.clip(d - 0.3, 0, 1))[..., None]
comp = (np.clip(comp, 0, 1) * 255).astype(np.uint8)
x0, y0, cw, ch = 330, 860, 1140, 1425                     # 4:5, face in the upper third
crop = comp[y0:y0 + ch, x0:x0 + cw]
crop = cv2.addWeighted(crop, 1.35, cv2.GaussianBlur(crop, (0, 0), 1.2), -0.35, 0)   # light unsharp
for wd in (1000, 847):
    ht = round(wd * 1.25)
    r = cv2.resize(crop, (wd, ht), interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{outdir}/akash-chikate-hero-hc-{wd}w.webp', r, [cv2.IMWRITE_WEBP_QUALITY, 84])
cv2.imwrite(f'{outdir}/akash-chikate-hero-hc-1000w.jpg', cv2.resize(crop, (1000, 1250), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 90])
print('ok')
