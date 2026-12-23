"""Açılış varlıkları: kurt pozları (gravür + kesik kenar), ağzın önünde kalan katman, kız, 1697 sayfası. python acilis_varlik.py KURT_AN KIZ.png SAYFA.jpg CIKTI/"""
import cv2, numpy as np, sys, glob, os
A, K, P, C = sys.argv[1:5]; os.makedirs(C, exist_ok=True); W = lambda f, im: cv2.imwrite(f'{C}/{f}.webp', (im.clip(0, 1)*255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 92])
POL = np.array([[-10, -10], [1310, -10], [1310, 1120], [1215, 1075], [1120, 1050], [1010, 1012], [905, 985], [815, 1000], [770, 1060], [735, 1120], [690, 1210], [-10, 1310]])
kag = np.array([.80, .90, .94])
def kenarli(b, k, pay, ek=24):              # krem kâğıt payı
    b = np.pad(b, ((ek, ek), (ek, ek), (0, 0))); k = np.pad(k, ek); d = cv2.dilate(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*pay+1,)*2)); d = cv2.GaussianBlur(d, (0, 0), .8); return np.dstack([b*k[..., None]+kag*(1-k[..., None]), d])
for f in sorted(glob.glob(f'{A}/g_*.png')):
    i = f[-6:-4]; im = cv2.imread(f, -1).astype(np.float32)/255; h, w = im.shape[:2]; s = w/1300; a = im[..., 3]; n = np.zeros((h, w), np.uint8)
    pol = POL if int(i) > 90 else np.array([[-10, -10], [1310, -10], [1310, 1120], [1215, 1075], [1120, 1050], [1010, 1012], [905, 985], [860, 990], [800, 1060], [735, 1130], [690, 1210], [-10, 1310]]); cv2.fillPoly(n, [(pol*s).astype(np.int32)], 255)
    k = cv2.GaussianBlur((a > .35).astype(np.float32)*(n/255.), (0, 0), 4.5*s); k = np.clip((k-.5)*5*s+.5, 0, 1).astype(np.float32); sayi, et, ist, _ = cv2.connectedComponentsWithStats((k > .5).astype(np.uint8)); bu = 1+ist[1:, 4].argmax(); k *= cv2.dilate((et == bu).astype(np.uint8), np.ones((3, 3)))
    b = (im[..., :3]*a[..., None]+np.array([.055, .05, .055])*(1-a[..., None])).astype(np.float32); W(f'w{i}', kenarli(b, k, 6))
    M = cv2.resize(cv2.imread(f.replace('g_', 'n_'), -1)[..., :3].astype(np.float32)/255, (w, h)); ag = np.clip((M[..., 1]-M[..., 0]-M[..., 2])*2, 0, 1); ag[:int(h*.335)] = 0; ag = cv2.GaussianBlur(ag, (0, 0), 1.2); W(f'f{i}', np.pad(np.dstack([b, k*(1-ag)]), ((24, 24), (24, 24), (0, 0))))
im = cv2.imread(K, -1).astype(np.float32)/255; g = im[..., :3]*np.array([.865, .925, .955]); im = cv2.resize(np.dstack([g, im[..., 3]]), None, fx=1.7, fy=1.7, interpolation=cv2.INTER_CUBIC).clip(0, 1); W('kiz', kenarli(im[..., :3], im[..., 3].astype(np.float32), 6))
s = cv2.imread(P).astype(np.float32)/255; W('sayfa', s)
