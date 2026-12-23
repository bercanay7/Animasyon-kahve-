"""Levhanın çiçekleri ve altın otları (Cleveland 1974.40, CC0) toprağa serpilir. yaz() -> VERI/k156/cicek.npy (baskı 4x, BGRA uint8)"""
import numpy as np, cv2, math
from k_mine import _al, IS, bula, yum, f32, GB, GH
# levhadaki yerleri (dünya birimi)
C = dict(h1=(3452, 2468, 3560, 2590), h2=(3558, 2870, 3668, 2980), h3=(2520, 2538, 2632, 2648), h4=(2588, 2790, 2702, 2898), h5=(1843, 3428, 1952, 3550),      # h: beyaz halkalı
         m1=(3546, 2618, 3650, 2728), m2=(2386, 2574, 2480, 2676), m3=(2680, 2572, 2768, 2660), m4=(2398, 2736, 2492, 2832), m5=(2764, 2670, 2862, 2778), m6=(2826, 2808, 2914, 2906), m7=(1786, 3598, 1882, 3702), m8=(1842, 3834, 1957, 3954), m9=(2008, 3834, 2108, 3918),      # m: mavi
         o1=(1742, 3536, 1800, 3716), o2=(1852, 3930, 2116, 4054), o3=(1938, 3800, 2012, 3922), o4=(1300, 3862, 1452, 3952), o5=(1434, 3880, 1536, 4054), o6=(2736, 3966, 2906, 4054), o7=(2456, 2620, 2600, 2772), o8=(3630, 2880, 3700, 3040), o9=(3560, 2470, 3704, 2616),      # o: altın ot
         c1=(2392, 2650, 2968, 2892))      # c: çayır parçası
def sprit(ad):
    x0, y0, x1, y1 = C[ad]; a = _al(x0, y0, x1, y1, 4).astype(f32)/255; q = bula(a, 1.2); b, g, r = q[..., 0], q[..., 1], q[..., 2]; alt = np.clip((np.minimum(r, g*1.25)-b-.04)/.11, 0, 1)*yum(r, .26, .40); mav = np.clip((b-np.maximum(r, g)-.045)/.07, 0, 1); bey = yum(np.minimum(np.minimum(r, g), b), .34, .48); E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    if ad[0] in 'hmc': mm = cv2.morphologyEx((mav > .5).astype(np.uint8), cv2.MORPH_CLOSE, E(31)); mm = cv2.morphologyEx(mm, cv2.MORPH_OPEN, E(25)); mav = np.maximum(mav*bula(cv2.dilate(mm, E(9)).astype(f32), 2.), bula(mm.astype(f32), 2.))      # mavi yaprağın içi dolsun
    else: mav = mav*0
    m = np.maximum(np.maximum(mav, bey if ad[0] in 'hc' else bey*0), alt); n, lab, st, _ = cv2.connectedComponentsWithStats((m > .35).astype(np.uint8)); iyi = st[:, 4] > (90 if ad[0] != 'c' else 150); iyi[0] = False; k = bula(cv2.dilate(iyi[lab].astype(np.uint8), E(7)).astype(f32), 1.); m = np.clip(m*1.15, 0, 1)*np.clip(k, 0, 1)
    q = 26 if ad[0] in 'oc' else 6; ry = np.minimum(np.arange(m.shape[0]), np.arange(m.shape[0])[::-1])[:, None]; rx = np.minimum(np.arange(m.shape[1]), np.arange(m.shape[1])[::-1])[None]; m = m*np.clip(np.minimum(ry, rx)/q, 0, 1)
    if ad[0] in 'hm': h, w = m.shape; yy, xx = np.mgrid[0:h, 0:w]; m = m*yum(np.hypot((xx-w/2)/(w/2), (yy-h/2)/(h/2)), 1.10, .98)
    if ad in KIR: z = np.zeros(m.shape, np.uint8); cv2.fillPoly(z, [((np.array(KIR[ad])-(x0, y0))*4).astype(np.int32)], 1); m = m*bula(z.astype(f32), 3.)
    return np.dstack([a*m[..., None], m]).astype(f32)      # önceden çarpılmış
KIR = dict(o2=[(1852, 4040), (1862, 3985), (1900, 3990), (1925, 3945), (1965, 3932), (1985, 3950), (2060, 3955), (2116, 4000), (2112, 4040), (2030, 4044), (2020, 4054), (1900, 4050)], o6=[(2736, 3966), (2790, 3966), (2806, 3985), (2850, 3990), (2880, 3985), (2906, 4000), (2906, 4046), (2736, 4046)], o3=[(1938, 3810), (1990, 3800), (2012, 3800), (2012, 3880), (1990, 3922), (1960, 3922), (1945, 3870)],
           o8=[(3640, 2880), (3700, 2880), (3700, 3040), (3632, 3040), (3632, 2965), (3664, 2950)], o7=[(2470, 2690), (2470, 2640), (2560, 2640), (2590, 2650), (2585, 2740), (2550, 2770), (2500, 2770), (2480, 2745)], o9=[(3560, 2570), (3570, 2470), (3640, 2470), (3704, 2480), (3704, 2616), (3620, 2616)])
# (ad, x, y, ölçek (baskı birimi / levha birimi), açı°, ayna)
YER = [('m2', 34, 1022, .36, 10, 0), ('h1', 30, 1118, .38, 0, 0), ('m5', 178, 1068, .34, -14, 0), ('o7', 250, 1112, .40, 6, 0), ('h5', 196, 1228, .38, 0, 0), ('m1', 262, 1282, .38, 8, 0), ('o3', 304, 1244, .42, 0, 0), ('m7', 316, 1346, .36, 0, 0), ('o1', 222, 1262, .34, -6, 1),
       ('o4', 232, 965, .34, -8, 1), ('m3', 120, 968, .32, 0, 0), ('h2', 246, 846, .30, 0, 0), ('o9', 196, 850, .30, 0, 1), ('m4', 78, 1192, .30, 0, 0),
       ('m6', 404, 1262, .34, 12, 0), ('h3', 474, 1166, .40, 0, 0), ('o7', 478, 1240, .42, 0, 1), ('m8', 486, 1372, .36, 0, 0), ('o2', 610, 1366, .40, 0, 0), ('m9', 590, 1246, .34, -8, 0), ('h4', 676, 1282, .38, 0, 0), ('o8', 700, 1342, .40, 0, 0), ('m2', 756, 1392, .34, 20, 0), ('o6', 820, 1388, .36, 0, 0),
       ('o3', 548, 1312, .36, 0, 1), ('m5', 530, 1070, .34, 0, 0), ('h1', 600, 1118, .36, 20, 0), ('o9', 640, 1190, .40, 0, 0), ('m1', 722, 1212, .36, -10, 0), ('c1', 860, 1206, .36, 0, 0), ('m3', 760, 1126, .34, 0, 0), ('o1', 710, 1120, .36, 0, 0), ('h5', 940, 1118, .38, 0, 0), ('m7', 1026, 1172, .36, 0, 0), ('o7', 1010, 1262, .42, 0, 0), ('m6', 930, 1318, .34, 0, 0), ('h2', 1030, 1330, .38, 0, 0), ('o5', 986, 1356, .40, 0, 0), ('m4', 868, 1322, .34, 0, 0), ('o4', 780, 1314, .38, 0, 0), ('h3', 806, 1262, .36, 30, 0),
       ('m9', 712, 802, .28, 0, 0), ('h2', 668, 762, .27, 0, 0), ('o3', 620, 800, .28, 0, 0), ('m2', 756, 772, .27, 0, 0), ('o1', 846, 736, .28, 0, 1), ('m6', 876, 648, .25, 0, 0), ('h4', 846, 566, .22, 0, 0), ('o8', 886, 560, .20, 0, 0), ('m3', 772, 760, .24, 0, 0),
       ('m8', 772, 988, .32, 0, 0), ('o9', 836, 1018, .34, 0, 0), ('h1', 980, 990, .34, 0, 0), ('m5', 900, 1030, .32, 0, 0), ('o1', 1046, 1000, .34, 0, 0)]
def yaz():
    O = np.zeros((GH*4, GB*4, 4), f32); T = {}
    for ad, x, y, s, ac, ay in YER:
        if ad not in T: T[ad] = sprit(ad)
        p = T[ad]; p = p[:, ::-1] if ay else p; k = s           # sprit 4x levha -> 4x baskı: ölçek aynı
        q = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = q.shape[:2]; R_ = int(math.hypot(h, w)/2)+3; M = cv2.getRotationMatrix2D((w/2, h/2), ac, 1); M[:, 2] += (R_-w/2, R_-h/2); q = cv2.warpAffine(q, M, (2*R_, 2*R_), flags=cv2.INTER_LINEAR); X, Y = int(x*4)-R_, int(y*4)-R_
        a0, b0, a1, b1 = max(0, Y), max(0, X), min(GH*4, Y+2*R_), min(GB*4, X+2*R_)
        if a1 <= a0 or b1 <= b0: continue
        q = q[a0-Y:a1-Y, b0-X:b1-X]; O[a0:a1, b0:b1] = O[a0:a1, b0:b1]*(1-q[..., 3:])+q
    a = O[..., 3:]; O[..., :3] = np.where(a > .004, O[..., :3]/np.maximum(a, .004), 0); np.save(f'{IS}/cicek.npy', np.clip(O*255+.5, 0, 255).astype(np.uint8)); print('cicek', O.shape, len(YER))
def tabaka(o):
    S = []
    for ad in C: q = sprit(ad); f = 250/max(q.shape[:2]); q = cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); z = np.zeros((250, 250, 3), f32)+np.array((.07, .12, .08), f32); z[:q.shape[0], :q.shape[1]] = z[:q.shape[0], :q.shape[1]]*(1-q[..., 3:])+q[..., :3]; z = np.ascontiguousarray((np.clip(z, 0, 1)*255).astype(np.uint8)); cv2.putText(z, ad, (4, 244), 0, .5, (255, 255, 255), 1); S.append(z)
    while len(S) % 6: S.append(np.zeros((250, 250, 3), np.uint8))
    cv2.imwrite(o, np.vstack([np.hstack(S[i:i+6]) for i in range(0, len(S), 6)]))
if __name__ == '__main__':
    import sys
    tabaka(sys.argv[1]) if len(sys.argv) > 1 else yaz()
