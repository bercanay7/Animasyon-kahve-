"""156v göğü: levhanın kendi göğünden (Cleveland 1974.40, CC0). Renk geçişi ve ışıltılı kabuk dokusu ölçülerek, altın bulutçuklar tek tek alınarak levhadaki oranla serpilir.
python k_gok.py -> VERI/k156/gok.npy (baskı 4x, sol üst (0,0), 352 birim yüksek)"""
import numpy as np, cv2
cv2.setNumThreads(1)
from k_mine import _al, IS, bula, yum, alan, f32, GB
B = [(740, 764, 865, 812), (1100, 790, 1172, 836), (1207, 803, 1258, 838), (1254, 740, 1320, 780), (1338, 752, 1400, 780), (1464, 780, 1564, 824), (1735, 756, 1878, 798), (1662, 828, 1830, 876), (1378, 858, 1516, 902), (1616, 906, 1726, 954), (1885, 867, 1950, 906), (920, 914, 1018, 958), (739, 960, 841, 1010), (1092, 975, 1222, 1018), (1137, 880, 1206, 922), (1417, 997, 1508, 1036), (1803, 942, 1924, 992), (739, 872, 832, 914), (893, 825, 988, 870), (1330, 930, 1404, 970)]
YER = [(462, 26), (520, 58), (452, 92), (574, 96), (498, 140), (590, 140), (452, 172), (640, 112), (690, 88), (560, 18), (742, 72), (800, 104), (836, 24), (908, 36), (968, 22), (1036, 48), (924, 84), (1040, 92), (902, 112), (340, 214), (398, 206), (250, 214), (232, 262), (36, 292), (104, 276), (30, 176), (92, 160), (160, 176), (486, 200), (590, 6), (1000, 60), (296, 196)]
def yaz():
    k = 4; w, h = GB*k, 352*k; a = _al(1040, 722, 1950, 1044, 2).astype(f32)/255; r = a[..., 2]; m = bula(cv2.dilate((r > .27).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(f32), 1.); ta = a*(1-m[..., None]); dol = bula(ta, 9)/np.maximum(bula(1-m, 9), .02)[..., None]
    q = a*(1-m[..., None])+dol*m[..., None]; ince = q/np.maximum(bula(q, 14), .02); n = np.random.default_rng(4).normal(size=q.shape[:2]).astype(f32); n = bula(n, 1.1); n /= n.std(); ince = ince*(1-m[..., None])+(1+.10*n[..., None])*m[..., None]; ince = np.clip(ince, .70, 1.6); L = (ince.mean(-1)-1)*1.5+1
    o = .56; T = cv2.resize(L, (int(L.shape[1]/2*o*k), int(L.shape[0]/2*o*k)), interpolation=cv2.INTER_AREA); th, tw = T.shape; D = np.zeros((h, w), f32)      # aynalı döşeme
    for i in range(h//th+1):
        for j in range(w//tw+1): p = T[::-1] if i % 2 else T; p = p[:, ::-1] if (i+j) % 2 else p; y, x = i*th, j*tw; v = D[y:y+th, x:x+tw]; v[:] = p[:v.shape[0], :v.shape[1]]
    # sıradan renk geçişi: levhanın ölçülen ortancaları (üstte lacivert mor, altta turkuaz)
    y = np.linspace(0, 1, h, dtype=f32)[:, None]+.045*cv2.resize(alan(60, 31)[:352], (w, h), interpolation=cv2.INTER_CUBIC)+.03*cv2.resize(alan(16, 32)[:352], (w, h), interpolation=cv2.INTER_CUBIC); X = np.array([0, .12, .35, .55, .68, .80, 1.]); R_ = np.array([(.50, .145, .115), (.60, .165, .110), (.61, .165, .075), (.62, .23, .085), (.655, .345, .140), (.665, .42, .185), (.65, .45, .205)])
    C = np.stack([np.interp(y, X, R_[:, c]) for c in range(3)], -1).astype(f32); n2 = cv2.resize(alan(26, 33)[:352], (w, h), interpolation=cv2.INTER_CUBIC); n3 = cv2.resize(alan(9, 34)[:352], (w, h), interpolation=cv2.INTER_CUBIC); C = C*D[..., None]*np.clip(.97+.10*n2+.05*n3, .6, 1.25)[..., None]
    rr = np.random.default_rng(12)
    for i, (x0, y0) in enumerate(YER):
        s = rr.uniform(.34, .46)                            # levhadaki orana yakın
        for j in range(int(rr.integers(2, 4))):             # bulutçuğun altındaki altın çizgiler
            bx, by, L_ = x0+rr.uniform(-22, 14), y0+7+j*rr.uniform(2.6, 4.2), rr.uniform(34, 78); P = np.zeros((16, int(L_*k)), f32); P[7:9+int(rr.integers(0, 2))] = 1; u = np.linspace(0, 1, P.shape[1], dtype=f32)[None]; P = bula(P, 1.)*yum(u, 0, .22)*yum(1-u, 0, .30)*np.clip(.62+.30*np.interp(u, np.linspace(0, 1, 12), rr.random(12))+.1, 0, 1); a0, b0 = int(by*k)-8, int((bx-L_/2)*k); ys, xs = slice(max(0, a0), min(h, a0+16)), slice(max(0, b0), min(w, b0+P.shape[1])); p = P[ys.start-a0:ys.stop-a0, xs.start-b0:xs.stop-b0]
            if p.size: C[ys, xs] = C[ys, xs]*(1-p[..., None]*.62)+np.array((.62, .60, .66), f32)*p[..., None]*.62
        q0 = B[int(rr.permutation(len(B))[0]) if i >= len(B) else i]; c = _al(*q0, 4).astype(f32)/255; al = yum(bula(c[..., 2], 1.), .30, .52); n_, lab, st, _ = cv2.connectedComponentsWithStats((al > .4).astype(np.uint8)); iyi = (st[:, 4] > 260) & (st[:, 3] > 22); iyi[0] = False; al = al*bula(cv2.dilate(iyi[lab].astype(np.uint8), np.ones((9, 9), np.uint8)).astype(f32), 1.5); e = np.minimum(np.minimum(np.arange(al.shape[0]), np.arange(al.shape[0])[::-1])[:, None], np.minimum(np.arange(al.shape[1]), np.arange(al.shape[1])[::-1])[None]); al = al*np.clip(e/12, 0, 1)
        z = np.dstack([c*al[..., None], al]); z = z[:, ::-1] if rr.random() < .5 else z; z = cv2.resize(z, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); H, W_ = z.shape[:2]; a0, b0 = int(y0*k-H/2), int(x0*k-W_/2); ys, xs = slice(max(0, a0), min(h, a0+H)), slice(max(0, b0), min(w, b0+W_)); z = z[ys.start-a0:ys.stop-a0, xs.start-b0:xs.stop-b0]
        if z.size: C[ys, xs] = C[ys, xs]*(1-z[..., 3:])+z[..., :3]
    C = np.clip(C*255+.5, 0, 255).astype(np.uint8); np.save(f'{IS}/gok.npy', C); cv2.imwrite(f'{IS}/gok.jpg', cv2.resize(C, None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA)); print(C.shape)
if __name__ == '__main__': yaz()
