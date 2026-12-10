import sys, numpy as np, cv2
img = cv2.imread(sys.argv[1]); h, w = img.shape[:2]
mask = np.full((h, w), cv2.GC_BGD, np.uint8)
mask[1060:2559, 600:1190] = cv2.GC_PR_BGD          # search region
# probable foreground: head/body silhouette ellipse-ish
cv2.ellipse(mask, (902, 1210), (95, 125), 0, 0, 360, cv2.GC_PR_FGD, -1)      # head
cv2.rectangle(mask, (660, 1310), (1140, 2540), cv2.GC_PR_FGD, -1)              # gown/body
# definite foreground: centre of face and centre of gown/shirt
cv2.ellipse(mask, (902, 1225), (55, 75), 0, 0, 360, cv2.GC_FGD, -1)
cv2.rectangle(mask, (760, 1380), (1040, 2450), cv2.GC_FGD, -1)
bgd, fgd = np.zeros((1, 65)), np.zeros((1, 65))
cv2.grabCut(img, mask, None, bgd, fgd, 8, cv2.GC_INIT_WITH_MASK)
m = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
if n > 1:
    big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); m = np.where(lab == big, 255, 0).astype(np.uint8)
cv2.imwrite(sys.argv[2], m)
viz = img.copy(); viz[m == 0] = (viz[m == 0] * 0.25).astype(np.uint8)
cv2.imwrite(sys.argv[3], cv2.resize(viz[800:2559, 300:1500], (600, 880)))
