"""Kutunun ön yüzündeki Venüs ile Adonis yerine Callot'nun Pandora baskısının manzarası (figürsüz bölüm, aynalı). Açıklamada söylenir.
/root/.venv-buyut/bin/python3 tools/kutu_yuz.py CALLOT.jpg   girdi: kapak/kaynak/kutu.webp → varlik/film/kutu.webp"""
import cv2, numpy as np, sys
k = cv2.imread('varlik/film/kutu.webp', -1); c = cv2.imread(sys.argv[1]); h, w = k.shape[:2]; hs = cv2.cvtColor(k[..., :3], cv2.COLOR_BGR2HSV)
m = np.zeros((h, w), np.uint8); m[498:932, 112:1078] = 255; m &= ((hs[..., 1] < 62)*255).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((17, 17), np.uint8))
cv2.ellipse(m, (598, 580), (92, 88), 0, 0, 360, 0, -1); m[498:560, 520:675] = 0; n, lb, st, _ = cv2.connectedComponentsWithStats(m); m = (lb == 1+np.argmax(st[1:, 4])).astype(np.float32)
m = cv2.erode(m, np.ones((5, 5))); m = cv2.GaussianBlur(m, (0, 0), 2.2)[..., None]
p = cv2.cvtColor(c[610:1395, 1532:2330], cv2.COLOR_BGR2GRAY); p = np.hstack([p[:, ::-1], p]); x0, x1, y0, y1 = 104, 1088, 486, 944; p = cv2.resize(p, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA).astype(np.float32); p = np.clip((p-60)/(190-60), 0, 1)
t = np.ones((h, w), np.float32); t[y0:y1, x0:x1] = p; isik = cv2.GaussianBlur(k[..., :3].astype(np.float32).mean(-1), (0, 0), 60); g = (.16+.84*t)*np.clip(isik*1.22, 90, 205); y = np.dstack([g*1.0, g*.985, g*.985])
k[..., :3] = (k[..., :3]*(1-m)+y*m).clip(0, 255).astype(np.uint8); cv2.imwrite('varlik/film/kutu.webp', k, [cv2.IMWRITE_WEBP_QUALITY, 92])
