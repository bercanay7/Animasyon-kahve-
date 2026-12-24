"""164v yüzleri. Baskının göz, burun, ağız noktalarına kanonik yüz oturur; dış çizgi baskıdan kalır, iç taraf gerçek levhadaki gibi yumuşak gri, ince siyah çizgi, pembe yanakla boyanır.
Fırça ve göz: 162v'nin y_yuz.py'sinden (Firca, goz) uyarlandı. Birim: 1x baskı. GOZ sözlüğü sahne için göz yerlerini verir: ad -> [(x, y, en, dönme)]."""
import numpy as np, cv2
f32 = np.float32; R = lambda *q: np.array(q, f32)
SIYAH = R(.105, .088, .092); GOLGE = R(.50, .455, .48); KOYU = R(.36, .315, .335); AK = R(.90, .885, .895); PEMBE = R(.72, .73, .94); DUDAK = R(.46, .45, .76); ISIK = R(.965, .955, .96)
def egri(P, n=14):
    P = np.asarray(P, np.float64)
    if len(P) == 2: return P[0]+(P[1]-P[0])*np.linspace(0, 1, n)[:, None]
    Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        u = np.linspace(0, 1, n, endpoint=i == len(Q)-3)[:, None]; a, b, c, d = Q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.vstack(o)
def serit_poligon(P, en, uc=(.15, .15)):
    P = egri(P); n = len(P); d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); s = np.linspace(0, 1, n); en = np.interp(s, np.linspace(0, 1, len(en)), en) if np.ndim(en) else np.full(n, en); k = en*np.clip(uc[0]+(1-uc[0])*np.clip(s*4, 0, 1), 0, 1)*np.clip(uc[1]+(1-uc[1])*np.clip((1-s)*4, 0, 1), 0, 1); nn = np.stack([-d[:, 1], d[:, 0]], 1)*(k/2)[:, None]; return np.vstack([P+nn, (P-nn)[::-1]])
class Firca:
    """pencereye (x0,y0,kat) boyayan küçük fırça takımı"""
    def __init__(s, O, x0, y0, kat): s.O, s.x0, s.y0, s.k = O, x0, y0, kat; s.h, s.w = O.shape[:2]
    def dolu(s, P, renk, a=1., bul=0., maske=None):
        P = np.asarray(P, np.float64); q = (P-(s.x0, s.y0))*s.k; p = int(bul*s.k*3+4); a0, b0 = max(0, int(q[:, 1].min())-p), max(0, int(q[:, 0].min())-p); a1, b1 = min(s.h, int(q[:, 1].max())+p), min(s.w, int(q[:, 0].max())+p)
        if a1-a0 < 2 or b1-b0 < 2: return
        m = np.zeros((a1-a0, b1-b0), np.uint8); cv2.fillPoly(m, [np.round((q-(b0, a0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255
        if bul > 0: m = cv2.GaussianBlur(m, (0, 0), max(.3, bul*s.k))
        if maske is not None: m = m*maske[a0:a1, b0:b1]
        o = s.O[a0:a1, b0:b1]; m = (m*a)[..., None]; o *= 1-m; o += m*np.asarray(renk, f32)
    def cizgi(s, P, en, renk=SIYAH, a=1., bul=0., uc=(.15, .15), maske=None): s.dolu(serit_poligon(P, en, uc), renk, a, bul, maske)
    def elips(s, x, y, a_, b_, renk, a=1., bul=0., rot=0., maske=None):
        t = np.linspace(0, 2*np.pi, 40); c, n = np.cos(rot), np.sin(rot); u, v = a_*np.cos(t), b_*np.sin(t); s.dolu(np.stack([x+u*c-v*n, y+u*n+v*c], 1), renk, a, bul, maske)
def goz(f, x, y, en, rot=0., bx=0., by=0., acik=1., kas=1., maske=None, ak=(.93, .925, .93)):
    c, n = np.cos(rot), np.sin(rot); T = lambda P: np.stack([x+en*(P[:, 0]*c-P[:, 1]*n), y+en*(P[:, 0]*n+P[:, 1]*c)], 1); A = lambda *q: T(np.array(q, np.float64)); u = np.linspace(-.5, .5, 21); h = acik
    ust = np.stack([u, -h*.27*np.cos(u*np.pi)**.75+.02+.03*u], 1); alt = np.stack([u, h*.185*np.cos(u*np.pi)**.9+.02+.03*u], 1)
    f.elips(*T(np.array([[0., -.10]]))[0], en*.70, en*.42, GOLGE, .50, en*.13, rot, maske); f.elips(*T(np.array([[0., .24]]))[0], en*.46, en*.12, GOLGE, .32, en*.09, rot, maske)
    if acik > .12:
        P = T(np.vstack([ust, alt[::-1]])); f.dolu(P, ak, 1., .010*en, maske); q = (P-(f.x0, f.y0))*f.k; m = np.zeros((f.h, f.w), np.uint8); cv2.fillPoly(m, [np.round(q*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255
        if maske is not None: m = m*maske
        i = T(np.array([[bx*.22, by*.08-.035*h]]))[0]; r = en*.175; f.elips(*i, r, r, R(.25, .205, .215), 1., .012*en, 0, m); f.elips(i[0]+r*.05, i[1]+r*.28, r*.62, r*.50, R(.50, .45, .45), .70, .035*en, 0, m); f.elips(*i, r*.50, r*.50, SIYAH*.7, 1., .012*en, 0, m); f.elips(i[0]-r*.36, i[1]-r*.42, r*.17, r*.15, R(.93, .92, .92), .8, .012*en, 0, m)
        f.cizgi(T(ust+(0, .05)), [en*.05, en*.13, en*.05], KOYU, .55, .03*en, maske=m)
    f.cizgi(T(np.vstack([ust, [[.60, .055]]])) if acik > .12 else T(np.stack([u, .10*np.cos(u*np.pi)], 1)), [en*.05, en*.092, en*.06], SIYAH, .97, .008*en, (.35, .1), maske)
    if acik > .12: f.cizgi(T(alt), [en*.030, en*.045, en*.04], SIYAH, .80, .008*en, (.2, .3), maske)
    f.cizgi(A([-.42, -.20*h-.12], [-.05, -.36*h-.10], [.44, -.17*h-.10]), en*.040, SIYAH, .75, .008*en, maske=maske)
    if kas: f.cizgi(A([-.62, -.40-.10*kas], [-.12, -.66], [.60, -.42+.05*kas]), [en*.05, en*.105, en*.04], SIYAH, .86, .014*en, maske=maske); f.cizgi(A([-.50, -.34], [.0, -.52], [.48, -.32]), en*.12, GOLGE, .45, .05*en, maske=maske)
# u: üç çeyrek yüz (yakın göz, uzak göz, burun ucu, ağız ortası) · o: önden (sol göz, sağ göz, burun, ağız) · y: yandan (göz, en, dönme; çizgiler elle)
# bak: bakış (izleyiciye göre sağ +, aşağı +) · acik · kas · yas: kırışık 0..1 · en: göz büyüklüğü çarpanı
Y = {
 'ks': dict(b=['ks_yuz'], u=((752.8, 1026.6), (771.2, 1031.6), (767.2, 1043.4), (761.4, 1049.)), bak=(-.15, .05)),
 'c1': dict(b=['c1_yuz'], u=((540.5, 851.2), (554.2, 859.2), (548.4, 867.2), (541.4, 869.8)), bak=(-.45, .25)),
 'c2': dict(b=['c2_yuz'], u=((617.3, 860.6), (633.2, 866.), (624.8, 874.8), (618.4, 879.3)), bak=(-.50, .20)),
 'c4': dict(b=['c4_yuz'], u=((513., 747.8), (532., 753.6), (523., 765.2), (514., 769.4)), bak=(-.15, .15)),
 'c5': dict(b=['c5_yuz'], y=(602.4, 732.2, 8.6, .04), bak=(.55, .05), c=[([(611.6, 744.2), (609.6, 743.4), (609., 741.4)], .42, .75)], a=(615.2, 751.3, 6.4, 1), s=[([(607., 734.), (608.4, 740.)], 1.8, .4), ([(592, 742), (594, 756), (602, 763)], 3.4, .45)], i=[([(611.6, 735.5), (614.4, 739.6)], 1.3, .85), ([(602, 744), (605, 746)], 3., .7)], p=[(601.6, 746.4, 4.4)]),
 'c6': dict(b=['c6_yuz'], u=((697., 671.6), (682.2, 665.8), (681.6, 683.), (684.8, 693.2)), bak=(-.5, .2), yas=.45),
 'c7': dict(b=['c7_yuz'], y=(545.4, 627.4, 9.6, .10), bak=(.6, -.1), c=[([(559.6, 638.4), (556.6, 638.), (555.8, 635.6)], .46, .8)], s=[([(551, 630), (552.4, 636.)], 2., .4), ([(529, 640), (531, 656), (538, 667)], 4., .4)], i=[([(554.4, 628.6), (558.6, 633.)], 1.4, .85), ([(541, 641), (546, 642)], 3.4, .75), ([(536, 619), (546, 616.6)], 3., .55)], p=[(541.6, 642.6, 4.6)], a=(557.4, 645.4, 4.6, 1)),
 'c9': dict(b=['c9_yuz'], u=((747.6, 630.), (733.6, 620.6), (729., 630.4), (729., 639.8)), bak=(-.4, .5)),
 'k1': dict(b=['k1_yuz'], u=((633.4, 443.8), (645.2, 441.4), (641.2, 448.4), (643.4, 452.4)), bak=(.1, .1)),
 'k2': dict(b=['k2_yuz'], y=(684.4, 461., 6.2, .06), bak=(.55, .05), a=(693.6, 469.6, 3.8, 1), c=[([(692.4, 465.8), (690.6, 465.2)], .34, .7)], i=[([(688.4, 460.4), (692.4, 463.2)], 1.2, .8), ([(680, 466), (683, 467)], 2.2, .7)], p=[(680.8, 467, 2.8)]),
 'k3': dict(b=['k3_yuz'], y=(711.8, 438.6, 5.6, .02), bak=(.4, .1), a=(717., 445.2, 3.7, 1), c=[([(716.2, 442.4), (714.6, 441.8)], .32, .7)], i=[([(715, 437.6), (717, 440.4)], 1., .8), ([(708, 443), (710.6, 444)], 2., .7)], p=[(708.4, 443.8, 2.5)]),
 'k4': dict(b=['k4_yuz'], y=(738.6, 412., 5., .12), bak=(.45, .1), a=(744.4, 420.2, 3.3, 1), c=[([(744.6, 416.8), (743.2, 416.4)], .30, .7)], p=[(737.8, 418, 2.2)]),
 'k7': dict(b=['k7_yuz'], u=((630.6, 492.4), (641.6, 487.2), (637.6, 496.2), (641.2, 501.)), bak=(.35, .1)),
 'k8': dict(b=['k8_yuz'], y=(604., 490.8, 5.6, .22), bak=(.4, .5), acik=.8, a=(612.8, 503., 3.6, 1), c=[([(611.8, 499.2), (610., 498.4)], .32, .7)], i=[([(607.6, 491.6), (611., 496.8)], 1.1, .8), ([(600, 498), (603, 499)], 2., .7)], p=[(600.6, 498.8, 2.6)]),
 'k9': dict(b=['k9_yuz'], u=((695.8, 507.2), (708.2, 509.4), (703.4, 518.8), (698.8, 523.4)), bak=(.05, .25)),
 'k10': dict(b=['k10_yuz'], u=((744.4, 527.6), (729.6, 523.8), (732.4, 535.), (735., 542.6)), bak=(-.25, .15)),
 'k11': dict(b=['k11_yuz'], y=(572.2, 561.2, 6., .42), bak=(.4, .3), acik=.55, p=[(571, 569, 2.8)]),
 'bz1': dict(b=['bz1_yuz'], o=((407., 93.4), (415.8, 90.4), (411.6, 97.4), (412.6, 102.2)), bak=(-.35, .5), acik=.8, agiz=None, d=[[(410.6, 100.8), (413., 100.), (415., 101.2), (414.6, 103.6), (411.6, 104.2)]], c=[([(410.6, 101.), (412.8, 100.2), (415., 101.4)], .42, .9)]),
 'bz2': dict(b=['bz2_yuz'], y=(499.2, 77.6, 6.8, .02), bak=(.6, .15), c=[([(511., 83.8), (508.8, 83.6), (508.2, 82.2)], .40, .75), ([(511.4, 87.2), (507.6, 87.4), (505.4, 86.2)], .46, .9)], i=[([(505.6, 77.4), (509.6, 80.4)], 1.2, .8), ([(497, 84), (500, 85)], 2.2, .7)], p=[(498.6, 84.6, 3.4)]),
 's1': dict(b=['s1_yuz'], u=((824.6, 1004.4), (803., 1007.), (811.6, 1024.4), (815.8, 1031.6)), bak=(-.5, .15), yas=.75, c=[([(803., 1035), (808, 1046.4), (818, 1051.6), (830, 1049.4), (840, 1040)], .62, .90), ([(812, 1040.8), (819, 1043.), (827, 1040.)], .46, .7), ([(809, 1055), (822, 1058.4), (838, 1053)], .50, .6)], s=[([(812, 1041), (820, 1042.4), (828, 1040)], 2., .5), ([(806, 1052), (820, 1057), (836, 1050)], 3., .5)]),
 's3': dict(b=['s3_yuz'], u=((978.6, 1000.2), (994.6, 1009.6), (988.2, 1025.2), (980.6, 1030.2)), bak=(-.45, .15), yas=.15),
 's4': dict(b=['s4_yuz'], y=(1036.6, 1005.4, 9.4, -.06), bak=(-.6, .05), c=[([(1022.6, 1016.6), (1026.4, 1017), (1027.6, 1014.6)], .48, .8), ([(1030.6, 1015.4), (1034, 1019), (1034.6, 1023)], .36, .4)], a=(1024.8, 1023.4, 7.2, -1), s=[([(1028.6, 1006), (1027, 1012)], 2., .42)], i=[([(1025.2, 1006), (1022.6, 1012.4)], 1.4, .85), ([(1036, 1016), (1040, 1017)], 3.2, .7)], p=[(1038., 1017.4, 4.2)], yas=.0),
 'a1': dict(b=['a1_yuz'], u=((45.6, 1012.8), (62.4, 1019.4), (55.6, 1030.8), (50.2, 1037.6)), bak=(.35, .45), yas=1.),
 'a2': dict(b=['a2_yuz'], u=((118.2, 1001.6), (135.4, 995.2), (138.4, 1008.8), (136.8, 1015.6)), bak=(.55, -.05), agiz=.75, yas=.2),
 'pr': dict(b=['pr_yuz'], y=(865.6, 1029.4, 11.6, .06), bak=(-.55, .10), c=[([(856.6, 1022.6), (856.8, 1029), (854.6, 1036.), (853.6, 1041.4), (855.4, 1044.4), (860.4, 1043.6)], .66, .95), ([(857.8, 1040.6), (861.4, 1041.4), (862., 1044.4)], .52, .8), ([(852.6, 1020.), (851.4, 1025.6), (852.8, 1030.4)], .40, .5), ([(858.8, 1036.6), (866, 1038.4), (872.4, 1036.6)], .42, .55), ([(869, 1040.6), (873, 1043.6), (875, 1047.6)], .42, .5), ([(875, 1027.6), (879.6, 1026.4)], .36, .5), ([(875, 1030.4), (880.4, 1031.4)], .36, .5), ([(857.6, 1016.6), (866, 1016), (876, 1018.4)], .36, .45)], s=[([(860.4, 1024), (859.8, 1033), (861, 1039)], 2.8, .55), ([(861, 1035.6), (868, 1036.4), (873, 1034)], 1.9, .5), ([(884, 1022), (887, 1036), (892, 1054)], 4., .5)], i=[([(858., 1030), (856.6, 1036.4), (856.4, 1040.4)], 1.5, .9), ([(866, 1041.4), (872, 1040.4)], 2.8, .75), ([(862, 1019.4), (874, 1020.4)], 1.8, .55)], p=[(868.6, 1041.6, 3.8)], kas=1.5, yas=.0),
 's2': dict(b=['s2_yuz'], y=(934.6, 988.6, 7.4, -.08), bak=(-.55, .1), acik=.9, c=[([(923.8, 1001.2), (927., 1001.6), (928.2, 999.6)], .44, .8)], a=(924.6, 1007.7, 6.6, -1), s=[([(929.4, 990), (928.6, 996)], 1.8, .42)], i=[([(926.4, 991), (923.8, 997.4)], 1.2, .85), ([(934, 999), (937.4, 1000)], 2.6, .7)], p=[(935.6, 1000.4, 3.4)]),
}
GOZ = {}
def agiz_yan(f, x, y, en, yon, ag=0.):
    """yandan görünen ağız: (x,y) dudakların yüz kenarındaki ucu, en: içeri doğru uzunluk. ag 0 kapalı..1 şarkı/bağırış"""
    L = lambda *P: np.array([(x-yon*u*en, y+v*en) for u, v in P])
    if ag > .04:
        h = .12+.66*ag; f.dolu(egri(L((-.03, -.05), (.22, -.20), (.62, -.12), (1.0, .06), (.78, .10+h*.66), (.34, .16+h*1.06), (.02, .10+h), (-.03, -.05))), DUDAK, .80, en*.05); f.dolu(egri(L((-.06, .0), (.30, -.02), (.90, .07), (.66, .08+h*.60), (.28, .04+h*.90), (-.04, .02+h*.86), (-.06, .0))), R(.095, .065, .135), .97, en*.03)
        f.dolu(egri(L((.0, .0), (.30, .0), (.62, .05), (.56, .11+.05*ag), (.24, .09+.05*ag), (.0, .08+.05*ag))), R(.86, .85, .87), .85*min(1, ag*2.2), en*.03); f.cizgi(L((-.02, -.07), (.24, -.22), (.62, -.13), (1.04, .07)), [en*.05, en*.075, en*.06, en*.03], SIYAH, .9, en*.015, (.5, .3)); f.cizgi(L((.02, .12+h), (.34, .20+h*1.06), (.70, .16+h*.75)), en*.055, SIYAH, .55, en*.02, (.4, .2))
    else: f.dolu(egri(L((-.02, .0), (.26, -.28), (.62, -.16), (1., .06), (.62, .14), (.30, .42), (.04, .26), (-.02, .0))), DUDAK, .52, en*.06); f.cizgi(L((-.02, .0), (.40, -.02), (1.02, .10)), [en*.07, en*.10, en*.05], SIYAH, .94, en*.012, (.6, .3)); f.cizgi(L((.22, .56), (.62, .52)), en*.05, SIYAH, .45, en*.02)
def _uc(near, far, h, t):      # t noktasını (u, v) taşıyacak ey: near+(u+1)*ex+v*ey = t
    ex = (np.array(far, float)-near)/1.85; u, v = h; return ex, (np.array(t, float)-near-(u+1)*ex)/v
def _taban(f, q, on, k, A, B, M, L, yn, rot, yas):
    # yanak, alın, çene
    c1, c2 = M((-.92, .90))[0], M((1.0 if on else 1.04, .90 if on else .74))[0]; r1, r2 = k*.44, k*(.44 if on else .27); a = .40*(1-.35*yas)
    for (x, y), r in ((c1, r1), (c2, r2)): f.elips(x, y, r*1.25, r*.80, PEMBE, a, r*.55, rot+.3*yn); f.elips(x, y-r*.2, r*.6, r*.4, PEMBE, a*.5, r*.3, rot)
    f.cizgi(M((-.75, -.92), (.35, -.98)), k*.50, ISIK, .50, k*.20, (.5, .5)); f.cizgi(M((-.98, .66), (-.62, .74)), k*.26, ISIK, .70, k*.11, (.5, .5)); f.cizgi(L((-.10, .56), (.12, .56)), k*.22, ISIK, .60, k*.09, (.5, .5)); f.cizgi(L((-.26, .33), (.20, .33)), k*.13, GOLGE, .52, k*.05, (.4, .4))
    # burun
    if on: rd, kn, gl, isk = B((.24, -.36), (.20, .08), (.25, .50), (.31, .76), (.14, .95), (-.06, .92)), B((-.27, .72), (-.31, .86), (-.18, .95)), B((.34, .0), (.36, .40), (.42, .68)), B((.02, .02), (.02, .42), (.0, .70))
    else: rd, kn, gl, isk = B((.32, -.40), (.36, .0), (.47, .40), (.635, .72), (.60, .89), (.40, .95)), B((.03, .70), (-.05, .85), (.08, .965), (.24, .92)), B((.10, -.05), (.14, .35), (.13, .66)), B((.32, .02), (.40, .42), (.49, .72))
    f.cizgi(gl, k*.32, GOLGE, .46, k*.12, (.5, .5)); f.cizgi(B((.16 if not on else -.16, 1.06), (.50 if not on else .2, 1.05)), k*.13, GOLGE, .48, k*.05, (.4, .4)); f.cizgi(isk, k*.16, ISIK, .90, k*.055, (.4, .4))
    f.cizgi(rd, [k*.035, k*.052, k*.060, k*.072, k*.055], SIYAH, .94, k*.006, (.2, .25)); f.cizgi(kn, k*.050, SIYAH, .80, k*.006)
    if yas > .3:      # yaş: burun kenarı, göz altı, alın, kaz ayağı
        a = .30+.35*yas; w = k*.040; f.cizgi(M((-.08, .86), (-.36, 1.12), (-.42, 1.40)), w, SIYAH, a, k*.008); f.cizgi(M((-1.42, .30), (-1., .44), (-.55, .34)), w, SIYAH, a*.8, k*.008); f.cizgi(M((-1.40, .40), (-1., .55), (-.55, .45)), k*.14, GOLGE, .45*yas, k*.06); f.cizgi(M((-.95, -.90), (-.3, -1.0), (.45, -.90)), w*.9, SIYAH, a*.75, k*.01); f.cizgi(M((-1.62, -.12), (-1.82, -.22)), w, SIYAH, a*.7, k*.006); f.cizgi(M((-1.62, .02), (-1.86, .06)), w, SIYAH, a*.7, k*.006)
        if yas > .6: f.cizgi(M((-.80, -1.16), (-.2, -1.26), (.45, -1.14)), w*.9, SIYAH, a*.65, k*.01); f.cizgi(M((1.0, .42), (1.2, .74)), w, SIYAH, a*.6, k*.008)
def kanonik(f, q, ad, iz, kat='hepsi', bakis=None, kirp=0., agiz=None, kas=None):
    """üç çeyrek ya da önden yüz. kat: 'taban' (yanak, burun, kırışık) | 'oyun' (ağız, gözler) | 'hepsi'"""
    on = 'o' in q; n, fa, bu, ag = [np.array(v, float) for v in (q['o'] if on else q['u'])]; nb, na = ((0., .85), (0., 1.42)) if on else ((.62, .80), (.25, 1.40))
    if on: ex = (fa-n)/2.; eb = (bu-n-(nb[0]+1)*ex)/nb[1]; em = (ag-n-(na[0]+1)*ex)/na[1]
    else: ex, eb = _uc(n, fa, nb, bu); _, em = _uc(n, fa, na, ag)
    k = float(np.hypot(*ex)); A = lambda e: (lambda *P: np.array([n+(u+1)*ex+v*e for u, v in P])); B, M = A(eb), A(em); L = lambda *P: np.array([ag+u*ex+v*em*.92 for u, v in P]); yn = 1 if ex[0] > 0 else -1; rot = float(np.arctan2(ex[1]*yn, ex[0]*yn)); yas = q.get('yas', 0.); bx, by = bakis if bakis is not None else q.get('bak', (0, 0)); ac, ka = q.get('acik', 1.)*(1-kirp), q.get('kas', 1.) if kas is None else kas; em_ = q.get('en', 1.); tb, oy = kat in ('hepsi', 'taban'), kat in ('hepsi', 'oyun')
    e1, e2 = k*1.04*em_, k*(1.04 if on else .84)*em_
    if tb: _taban(f, q, on, k, A, B, M, L, yn, rot, yas)
    # ağız
    if not oy: return
    ag_ = q.get('agiz', 0.) if agiz is None else (agiz if q.get('agiz', 0.) is not None else None)
    if ag_ is not None and ag_ > .04:      # açık ağız: üst dudak yerinde, çene iner
        h_ = .10+.62*ag_; g_ = 1-.16*ag_; A_ = L((-.46*g_, .02), (-.18, -.07), (.0, -.03), (.16, -.07), (.40*g_, .03), (.30*g_, .10+h_*.62), (.06, .10+h_), (-.18, .10+h_*.94), (-.37*g_, .10+h_*.55), (-.46*g_, .02)); f.dolu(egri(L((-.52*g_, .02), (-.20, -.20), (.0, -.13), (.17, -.20), (.46*g_, .03), (.40*g_, .16+h_*.70), (.08, .24+h_*1.10), (-.20, .23+h_*1.04), (-.46*g_, .15+h_*.60), (-.52*g_, .02))), DUDAK, .80, k*.02); f.dolu(egri(A_), R(.095, .065, .135), .97, k*.010); f.dolu(egri(L((-.26*g_, .02), (.0, .035), (.24*g_, .03), (.20*g_, .10+.05*ag_), (.0, .13+.05*ag_), (-.22*g_, .10+.05*ag_))), R(.86, .85, .87), .90*min(1, ag_*2.2), k*.012)
        if ag_ > .3: f.dolu(egri(L((-.20, .08+h_*.86), (.02, .06+h_*.66), (.22, .08+h_*.84), (.10, .09+h_*.97), (-.10, .09+h_*.97))), R(.36, .30, .62), .75, k*.03)
        f.cizgi(L((-.54*g_, .03), (-.22, -.115), (.0, -.055), (.17, -.115), (.48*g_, .04)), [k*.04, k*.055, k*.05, k*.05, k*.036], SIYAH, .9, k*.006, (.35, .35)); f.cizgi(L((-.24, .27+h_*1.08), (.04, .31+h_*1.14), (.26, .27+h_*1.08)), k*.040, SIYAH, .55, k*.010); f.cizgi(L((-.70*g_, .0), (-.80*g_, .22+h_*.3), (-.70*g_, .44+h_*.6)), k*.10, GOLGE, .5*ag_, k*.05, (.3, .3)); f.cizgi(L((.60*g_, .04), (.70*g_, .24+h_*.3), (.60*g_, .44+h_*.6)), k*.09, GOLGE, .45*ag_, k*.05, (.3, .3))
    elif ag_ is not None:
        f.dolu(egri(L((-.50, .01), (-.18, -.15), (.01, -.095), (.15, -.15), (.41, .02))), DUDAK, .55, k*.02); f.dolu(egri(L((-.42, .02), (-.05, .03), (.35, .03), (.17, .17), (-.05, .20), (-.28, .14))), DUDAK, .42, k*.03); f.cizgi(L((-.12, .10), (.10, .10)), k*.055, ISIK, .55, k*.02, (.4, .4))
        f.cizgi(L((-.54, .03), (-.22, -.045), (.0, .018), (.16, -.035), (.44, .035)), [k*.045, k*.062, k*.058, k*.055, k*.040], SIYAH, .95, k*.006, (.35, .35)); f.cizgi(L((-.16, .235), (.12, .235)), k*.036, SIYAH, .50, k*.008)
    # gözler
    for (x, y), e in ((n, e1), (fa, e2)): goz(f, x, y, e, rot, bx, by, ac, ka)
    iz[ad] = [(round(float(n[0]), 1), round(float(n[1]), 1), round(e1, 1), round(rot, 2)), (round(float(fa[0]), 1), round(float(fa[1]), 1), round(e2, 1), round(rot, 2))]
def goz_yeri(k):
    """[(x, y, göz genişliği, dönme)]"""
    q = Y[k]
    if 'y' in q: return [tuple(q['y'])]
    iz = {}; kanonik(Firca(np.zeros((4, 4, 3), f32), -9999, -9999, 1.), q, k, iz); return iz[k]
def yuz_ciz(f, k, kat='hepsi', bakis=None, kirp=0., agiz=None, kas=None):
    """k yüzünü fırçayla boyar. bakis (bx,by): -1..1, (0,0) bize; kirp 0 açık..1 kapalı; agiz 0 kapalı..1 bağırır; kas: kaş (1 olağan, 1.6 çatık)"""
    q = Y[k]; tb, oy = kat in ('hepsi', 'taban'), kat in ('hepsi', 'oyun')
    if 'y' not in q: kanonik(f, q, k, {}, kat, bakis, kirp, agiz, kas)
    if tb:
        for x, y, r in q.get('p', []): f.elips(x, y, r*1.25, r*.80, PEMBE, .40, r*.55, .5); f.elips(x+r*.2, y-r*.25, r*.6, r*.4, PEMBE, .22, r*.3, -.4)
        for p, en, al in q.get('s', []): f.cizgi(p, en, GOLGE, al, en*.36, (.5, .5))
        for p, en, al in q.get('i', []): f.cizgi(p, en, ISIK, al, en*.34, (.5, .5))
        for p in q.get('d', []): f.dolu(p, DUDAK, .55, .22)
        for p, en, al in q.get('c', []): f.cizgi(p, [en*.7, en, en*.7], SIYAH, al, .05)
    if oy and 'y' in q:
        x, y, en, rot = q['y']; b = bakis if bakis is not None else q.get('bak', (0, 0)); goz(f, x, y, en, rot, *b, acik=q.get('acik', 1.)*(1-kirp), kas=q.get('kas', 1.) if kas is None else kas)
        if 'a' in q: agiz_yan(f, *q['a'], agiz or 0.)
def boya(O, T, c, sadece=None, kat='hepsi'):
    """T: Tuval; c: pencere sözlüğü. O üstüne boyanmış yüzleri koyar (dış çizgi baskıdan kalır)"""
    katman = kat; kat, x0, y0, h, w = [c[k] for k in ('kat', 'x0', 'y0', 'h', 'w')]; adlar = {b['ad']: i+1 for i, b in enumerate(T.B)}
    for k, q in Y.items():
        I = [adlar[a] for a in q['b'] if a in adlar]
        if not I or (sadece and k not in sadece): continue
        G = [q['y'][:2]] if 'y' in q else [v for v in (q.get('u') or q.get('o'))]; gx, gy = [g[0] for g in G], [g[1] for g in G]; X0, X1, Y0, Y1 = int(max(0, (min(gx)-34-x0)*kat)), int(min(w, (max(gx)+34-x0)*kat)), int(max(0, (min(gy)-34-y0)*kat)), int(min(h, (max(gy)+40-y0)*kat))
        if X1-X0 < 4 or Y1-Y0 < 4: continue
        a, b = x0+X0/kat, y0+Y0/kat; hh, ww = Y1-Y0, X1-X0; m = T.al((np.isin(T.E, I)*255).astype(np.uint8), a, b, hh, ww, kat, 2).astype(f32)/255
        if m.max() <= 0: continue
        m = cv2.GaussianBlur(m, (0, 0), .60*kat); m = np.clip((m-.46)*2.6*max(1, .60*kat/2.2)+.5, 0, 1); ic = T.al(T.IC, a, b, hh, ww, kat, 2); D, Wd = c['D'][Y0:Y1, X0:X1], c['Wd'][Y0:Y1, X0:X1]; n1, n2 = c['n1'][Y0:Y1, X0:X1], c['n2'][Y0:Y1, X0:X1]
        P = np.zeros((hh, ww, 3), f32)+AK; ed = np.exp(-ic/2.0); yl = T.al(T.isik_yon, a, b, hh, ww, kat, 2) if hasattr(T, 'isik_yon') else .5; ed = np.clip(ed*(.42+.55*yl), 0, 1); P = P*(1-ed[..., None])+GOLGE*ed[..., None]; P *= (1+.014*n1+.010*n2)[..., None]; f = Firca(P, a, b, kat); iz = GOZ
        yuz_ciz(f, k, katman); GOZ.setdefault(k, goz_yeri(k))
        dis = np.clip((.50*Wd+.08-D)*kat+.5, 0, 1)*np.clip((1.75-ic)/.5, 0, 1)*np.clip((Wd-.36)/.22, 0, 1); P = P*(1-dis[..., None]*.95)+SIYAH*dis[..., None]*.95; m = m[..., None]; o = O[Y0:Y1, X0:X1]; o *= 1-m; o += P*m
    return O
def yuz_maske(T, k, a, b, hh, ww, kat):
    """k yüzünün 0..1 maskesi (dünya penceresi a,b; hh x ww piksel)"""
    adlar = {b_['ad']: i+1 for i, b_ in enumerate(T.B)}; I = [adlar[q] for q in (['at_bas'] if k == 'at' else Y[k]['b']) if q in adlar]; m = T.al((np.isin(T.E, I)*255).astype(np.uint8), a, b, hh, ww, kat, 2).astype(f32)/255; ic = T.al(T.IC, a, b, hh, ww, kat, 2); m = cv2.GaussianBlur(m, (0, 0), .60*kat); return np.clip((m-.46)*2.6*max(1, .60*kat/2.2)+.5, 0, 1)*np.clip((ic-1.1)/.6, 0, 1)
# ------------------------------------------------------------------ atın yüzü (166r'den gelen başın üstüne, gerçek levhadaki at gibi)
AT_GOZ = ((451.2, 692.0, 13.6, .30), (477.4, 685.6, 8.6, -.10))      # yakın, uzak: x, y, genişlik, dönme
def at_goz(f, x, y, en, rot, bx=.55, by=.15, kirp=0., ayna=False, m=None, kas=True):
    """at gözü: ağır üst kapak, koyu iris, ak kenar. ayna: uzak göz"""
    c, n = np.cos(rot), np.sin(rot); s_ = -1 if ayna else 1; T = lambda P: np.stack([x+en*(P[:, 0]*s_*c-P[:, 1]*n), y+en*(P[:, 0]*s_*n+P[:, 1]*c)], 1); A = lambda *q: T(np.array(q, np.float64)); u = np.linspace(-.5, .5, 25); h = 1-kirp; by = by-.10
    ust = np.stack([u, -h*(.30*np.cos(u*np.pi)**.62)*(1+.35*u)-.03-.10*u], 1); alt = np.stack([u, (.235*np.cos(u*np.pi)**.85)*(1-.25*u)+.02-.10*u], 1); ust = ust*(1-kirp)+alt*kirp if kirp > 0 else ust
    f.elips(*A((-.02, -.02))[0], en*.86, en*.62, GOLGE, .52, en*.17, rot, m); f.cizgi(A((-.62, .24), (-.1, .46), (.52, .22)), en*.16, GOLGE, .55, en*.07, (.3, .3), m); f.cizgi(A((-.40, -.50), (.05, -.56), (.50, -.40)), en*.16, ISIK, .75, en*.07, (.3, .3), m)
    if kirp < .93:
        P = T(np.vstack([ust, alt[::-1]])); f.dolu(P, R(.80, .785, .80), 1., .012*en, m); q = (P-(f.x0, f.y0))*f.k; w = np.zeros((f.h, f.w), np.uint8); cv2.fillPoly(w, [np.round(q*16).astype(np.int32)], 255, cv2.LINE_AA, 4); w = w.astype(f32)/255
        if m is not None: w = w*m
        i = A((.02+bx*.17*s_, -.02+by*.10))[0]; r = en*.225; f.elips(*i, r*1.08, r, R(.155, .115, .135), 1., .014*en, rot, w); f.elips(i[0]+r*.06, i[1]+r*.34, r*.72, r*.46, R(.34, .275, .29), .75, .05*en, rot, w); f.elips(*i, r*.62, r*.50, SIYAH*.55, 1., .02*en, rot, w); f.elips(i[0]-r*.34, i[1]-r*.40, r*.22, r*.17, R(.95, .94, .94), .95, .012*en, 0, w); f.elips(i[0]+r*.36, i[1]+r*.40, r*.10, r*.08, R(.80, .78, .80), .6, .02*en, 0, w); f.cizgi(T(ust+(0, .06)), [en*.04, en*.16, en*.06], KOYU, .62, .035*en, maske=w)
    f.cizgi(T(np.vstack([[[-.62, .05]], ust, [[.60, .02]]])), [en*.05, en*.105, en*.12, en*.10, en*.05], SIYAH, .97, .010*en, (.2, .15), m); f.cizgi(T(np.vstack([alt, [[.60, .02]]])), [en*.03, en*.052, en*.045], SIYAH, .88, .010*en, (.2, .3), m)
    f.cizgi(A((-.56, -.18*h-.10), (-.10, -.36*h-.16), (.46, -.26*h-.14)), en*.046, SIYAH, .80, .010*en, (.1, .1), m); f.cizgi(A((-.44, .33), (-.05, .40), (.34, .30)), en*.036, SIYAH, .62, .010*en, (.1, .1), m)
    if kas: f.cizgi(A((-.70, -.30), (-.35, -.62), (.12, -.70), (.62, -.42)), [en*.05, en*.10, en*.12, en*.04], SIYAH, .80, .02*en, (.1, .1), m); f.cizgi(A((-.60, -.24), (-.20, -.50), (.40, -.44)), en*.16, GOLGE, .5, .07*en, (.3, .3), m)
def at_yuzu(f, m=None, bakis=(.55, .15), kirp=0., goz=True):
    """başın gözü, burun delikleri, ağzı; m: baş maskesi"""
    f.elips(444, 662, 15, 11, ISIK, .55, 5, .5, m); f.elips(462, 700, 5, 17, ISIK, .60, 3.2, .05, m)      # alın, burun sırtı ışığı
    f.cizgi([(440, 684), (446, 694), (456, 702), (462, 712)], 7, GOLGE, .34, 3.2, (.3, .2), m); f.cizgi([(470, 690), (471, 708), (469, 724)], 4.6, GOLGE, .42, 2., (.3, .3), m); f.cizgi([(434, 704), (446, 712), (456, 724)], 6, GOLGE, .36, 3., (.3, .3), m)
    if goz: at_goz(f, *AT_GOZ[0], *bakis, kirp, False, m); at_goz(f, *AT_GOZ[1], *bakis, kirp, True, m, False)
    # burun delikleri, dudak
    for x, y, a, b_, t in ((471.4, 741.6, 3.3, 5.0, .42), (483.2, 738.2, 1.9, 4.0, -.12)): f.elips(x, y, a*1.9, b_*1.6, GOLGE, .50, a*.55, t, m); f.elips(x, y, a, b_, R(.17, .135, .155), .96, a*.16, t, m); f.elips(x+a*.22, y+b_*.30, a*.5, b_*.42, R(.40, .345, .37), .7, a*.25, t, m); f.cizgi([(x-a*1.25, y+b_*.2), (x-a*.75, y-b_*1.05), (x+a*.7, y-b_*1.15), (x+a*1.35, y-b_*.1)], a*.30, SIYAH, .88, .06, (.2, .2), m)
    f.cizgi([(463.6, 748.6), (469, 752.8), (476, 753.6), (482.8, 751.4), (486, 748)], [.6, 1.0, 1.1, .9, .5], SIYAH, .93, .06, (.2, .3), m); f.cizgi([(466, 755.4), (473, 757), (480, 755.4)], 1.9, GOLGE, .55, .8, (.3, .3), m); f.cizgi([(466.6, 731.6), (472.6, 729.2), (478.6, 730.4)], .5, SIYAH, .45, .08, (.1, .1), m)
def at_boya(O, T, c, kat='hepsi', **k):
    adlar = {b['ad']: i+1 for i, b in enumerate(T.B)}
    if 'at_bas' not in adlar: return O
    kat_, x0, y0, h, w = [c[q] for q in ('kat', 'x0', 'y0', 'h', 'w')]; X0, X1, Y0, Y1 = int(max(0, (424-x0)*kat_)), int(min(w, (494-x0)*kat_)), int(max(0, (642-y0)*kat_)), int(min(h, (766-y0)*kat_))
    if X1-X0 < 4 or Y1-Y0 < 4: return O
    a, b = x0+X0/kat_, y0+Y0/kat_; m = T.al((T.E == adlar['at_bas']).astype(np.uint8)*255, a, b, Y1-Y0, X1-X0, kat_, 2).astype(f32)/255
    if m.max() <= 0: return O
    ic = T.al(T.IC, a, b, Y1-Y0, X1-X0, kat_, 2); m = np.clip((cv2.GaussianBlur(m, (0, 0), .4*kat_)-.5)*3+.5, 0, 1)*np.clip((ic-.5)/.7, 0, 1); at_yuzu(Firca(O[Y0:Y1, X0:X1], a, b, kat_), m, goz=kat != 'taban', **k); return O
