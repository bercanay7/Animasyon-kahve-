"""Pelerinin önündeki kürk manşonu çıkarır (küçük ekranda hamile karnı okunuyordu: Neon ve Carbon, 23 Aralık). python3 tools/pelerin_mansonsuz.py ASIL.webp [onizleme.jpg]"""
import cv2, numpy as np, sys
a = cv2.imread(sys.argv[1], -1); h, w = a.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); line = np.interp(Y[:, 0], [540, 690, 900, 1100, 1300, 1900], [252, 230, 190, 150, 116, 50])
hsv = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2HSV); gri = ((hsv[..., 1] < 120) & (Y > 690) & (Y < 1330) & (X < 400)).astype(np.uint8); m = np.zeros((h, w), np.uint8)
cv2.fillPoly(m, [np.array([[0, 700], [230, 690], [400, 700], [405, 900], [380, 1100], [335, 1330], [90, 1330], [0, 1200]], np.int32)], 1); g = cv2.dilate(cv2.morphologyEx(gri & m, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)) & m, np.ones((13, 13)))
kum = np.zeros_like(a); kum[:, :w-300] = a[:, 300:]; etek = a.copy(); etek[:h-330] = a[330:]; alt = (Y > 1010+(330-X)*1.35).astype(np.float32); alt = cv2.GaussianBlur(alt, (0, 0), 1.6)[..., None]
kat = np.clip(.58+.42*((X-line[:, None])/210), .58, 1)[..., None]; s = kum[..., :3].astype(np.float32)*kat*(1-alt)+etek[..., :3].astype(np.float32)*alt; golge = 1-.55*np.exp(-np.maximum(0, Y-1010-(330-X)*1.35)/38)*(alt[..., 0] > .5); s *= golge[..., None]
kn = np.exp(-((Y-1010-(330-X)*1.35)/7)**2)*(X < 330)*(g > 0); s = s*(1-kn[..., None])+np.array([24, 20, 120], np.float32)*kn[..., None]
yum = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 3)[..., None]; o = a.astype(np.float32); o[..., :3] = o[..., :3]*(1-yum)+s*yum; bol = (Y > 545) & (Y < 1905); kes = np.clip((X-line[:, None])/3+.5, 0, 1)
al = np.where(bol, np.minimum(np.where(g > 0, 255, o[..., 3]), kes*255), o[..., 3]); ken = (np.abs(X-line[:, None]-6) < 6) & bol & (Y > 640) & (Y < 1890); o[..., :3] = np.where(ken[..., None], np.array([214, 228, 236], np.float32), o[..., :3]); o[..., 3] = al
o = o.clip(0, 255).astype(np.uint8); cv2.imwrite('varlik/film/pelerin.webp', o, [cv2.IMWRITE_WEBP_QUALITY, 93])
if len(sys.argv) > 2: v = o[..., :3].copy(); v[o[..., 3] < 100] = (120, 160, 120); cv2.imwrite(sys.argv[2], cv2.resize(v, None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA))
