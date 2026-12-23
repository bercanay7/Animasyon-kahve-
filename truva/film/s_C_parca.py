"""C (Kumsal) sahnesinin kendi parçaları: python s_C_parca.py bulut bacak sur cadir migfer [...]  -> ../parca/sC_*.png/.json (sur: VERI/sahne_C/sur_*.npy)
  bulut   156v'nin bulut kümesi üç kesik: sC_bulut_1 (sağ, tombul), sC_bulut_2 (orta), sC_bulut_3 (sol, uzun): dev atın başının önünden ve ardından geçer
  bacak   gerçek levhadaki atın ön ve arka toynakları 4x (at_temiz): 'Kumsalda bir at' yakın planı; l_at'ın üstüne aynı mille konur
  sur     surun yakın plan taşı (kendi dünyası 1 birim = 1080p'de 1 px): boş hâli, on çentikli hâli, çentik sırası
  cadir   altın çizgiyle Aşil'in çadırı (m_ parçaları gibi masal.ciz ile çizilir)
  migfer  kampta unutulmuş miğfer (k_asker_1'den)"""
import sys, os, json, math, numpy as np, cv2
cv2.setNumThreads(1)
from motor import levha, KLASOR, VERI
f32 = np.float32; CIK = f'{VERI}/sahne_C'; os.makedirs(CIK, exist_ok=True)
def sg(x, a, b): u = np.clip((np.asarray(x, f32)-a)/(b-a), 0, 1); return u*u*(3-2*u)
def yaz(ad, im, k, x0, y0, mil, **ek): cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump(dict(olcek=k, x0=float(x0), y0=float(y0), mil=[float(v) for v in mil], **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape, mil)
def cokgen(h, w, P, k, x0, y0, tuy=0.):
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((np.asarray(P, np.float64)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; return cv2.GaussianBlur(m, (0, 0), tuy*k) if tuy else m
def kirp(im, k, x0, y0, pay=3): ys, xs = np.where(im[..., 3] > 6); a, b, c, d = max(0, xs.min()-pay), max(0, ys.min()-pay), xs.max()+pay, ys.max()+pay; return im[b:d, a:c], x0+a/k, y0+b/k
def ell(r): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2)
# ---------- bulutlar
def bulut():
    k = 4; A = np.ascontiguousarray(np.asarray(levha('156v_z').d[0][3][:215*k, :430*k])); B, R = A[..., 0].astype(f32), A[..., 2].astype(f32); m = (1-sg(B-R, 40, 80)); m = np.maximum(m, sg(R, 95, 130)); b = (m > .5).astype(np.uint8); b[int(188*k):, 175*k:215*k] = 0
    b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, ell(22)); P = {1: ([(288, 14), (430, 14), (430, 206), (296, 206), (284, 170), (280, 120), (286, 60)], (345, 110)), 2: ([(124, 90), (150, 52), (215, 0), (300, 0), (292, 24), (286, 60), (292, 120), (290, 170), (286, 198), (190, 198), (160, 178), (126, 158)], (215, 110)), 3: ([(-2, 52), (90, 46), (150, 66), (168, 100), (225, 128), (236, 138), (122, 148), (60, 150), (-2, 152)], (90, 105))}
    for i, (p, mil) in P.items():
        c = cokgen(*b.shape, p, k, 0, 0) > .5; q = (b*c).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(q); j = 1+int(np.argmax(st[1:, 4])); q = (lab == j).astype(np.uint8); d = cv2.floodFill(cv2.copyMakeBorder(q, 1, 1, 1, 1, cv2.BORDER_CONSTANT), None, (0, 0), 2)[1][1:-1, 1:-1]; q = (d != 2).astype(np.uint8); a = cv2.GaussianBlur(q.astype(f32), (0, 0), 2.2); a = sg(a, .35, .85); C = A.astype(f32); im = np.dstack([C, a*255]).astype(np.uint8); im, x0, y0 = kirp(im, k, 0, 0); yaz(f'sC_bulut_{i}', im, k, x0, y0, mil)
# ---------- toynaklar
def bacak():
    X0, Y0, k = 1330, 2100, 4; A = np.load(f'{VERI}/at_is/at_temiz.npy', mmap_mode='r'); M = np.load(f'{VERI}/at_is/at_m4.npy', mmap_mode='r'); x0, y0, x1, y1 = 1440, 3330, 2170, 3950; sl = (slice((y0-Y0)*k, (y1-Y0)*k), slice((x0-X0)*k, (x1-X0)*k)); C = np.ascontiguousarray(A[sl]); m = np.ascontiguousarray(M[sl]); a = sg(cv2.GaussianBlur((m > 0).astype(f32), (0, 0), 2.4), .42, .92); yy = np.arange(a.shape[0], dtype=f32)[:, None]/k; a = a*sg(yy, 0, 70); a8 = (a*255+.5).astype(np.uint8); im = np.dstack([C, a8]); im, x0, y0 = kirp(im, k, x0, y0); yaz('sC_bacak', im, k, x0, y0, (1800, 3870), kaynak='levha')
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
