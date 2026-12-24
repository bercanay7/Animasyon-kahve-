"""162v çizgi düzeltmeleri: siler, yamalar, elle fırça çizgisi ve tarama ekler (birim: 1x baskı). Boyacı bu çizgiyi görür.
duzelt(L4, islem) -> yeni 4x çizgi.  islem: [('sil', cokgen[, tuy]), ('yama', cokgen, dx, dy[, ayna_x]), ('ciz', noktalar, en), ('tara', cokgen, aci_derece, aralik, en[, egri, tohum]), ('kivrim', [ust egrisi], [alt egrisi], n, en, tohum)]"""
import numpy as np, cv2
from y_yuz import egri, serit_poligon
f32 = np.float32
def _m(P, h, w, tuy=.5):
    P = np.asarray(P, np.float64)*4; p = int(tuy*12+8); x0, y0, x1, y1 = max(0, int(P[:, 0].min())-p), max(0, int(P[:, 1].min())-p), min(w, int(P[:, 0].max())+p), min(h, int(P[:, 1].max())+p)
    if x1 <= x0 or y1 <= y0: return None
    m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m.astype(f32)/255, (0, 0), max(.4, tuy*4)); return m, slice(y0, y1), slice(x0, x1)
def _ciz(L, P, en):
    h, w = L.shape; q = _m(serit_poligon(P, np.asarray(en, np.float64) if np.ndim(en) else [en*.65, en, en*.55], (.2, .12)), h, w, .12)
    if q is not None: m, a, b = q; L[a, b] = np.minimum(L[a, b], 255*(1-np.clip(m*1.15, 0, 1)))
def duzelt(L4, islem):
    L = L4.astype(f32).copy(); K = L.copy(); h, w = L.shape
    for q in islem:
        k = q[0]
        if k == 'sil': m, a, b = _m(q[1], h, w, q[2] if len(q) > 2 else .4); L[a, b] = L[a, b]*(1-m)+255*m
        elif k == 'yama':
            r = _m(q[1], h, w, .7); m, a, b = r; dx, dy = int(q[2]*4), int(q[3]*4); yy, xx = np.arange(a.start, a.stop)+dy, np.arange(b.start, b.stop)+dx
            if len(q) > 4 and q[4]: xx = xx[::-1]
            yy = np.abs(yy); yy = np.where(yy >= h, 2*h-2-yy, yy); xx = np.abs(xx); xx = np.where(xx >= w, 2*w-2-xx, xx); s = K[np.ix_(yy, xx)]; L[a, b] = L[a, b]*(1-m)+s*m
        elif k == 'ciz': _ciz(L, q[1], q[2])
        elif k == 'tara':
            P = np.asarray(q[1], np.float64); an = np.radians(q[2]); ar, en = q[3], q[4]; eg = q[5] if len(q) > 5 else 0.; r = np.random.default_rng(q[6] if len(q) > 6 else 1); c, n = np.cos(an), np.sin(an); u, v = P[:, 0]*c+P[:, 1]*n, -P[:, 0]*n+P[:, 1]*c; kat = np.zeros((int((P[:, 1].max()-P[:, 1].min())*2)+4, int((P[:, 0].max()-P[:, 0].min())*2)+4), np.uint8); o = P.min(0); cv2.fillPoly(kat, [np.round((P-o)*2+1).astype(np.int32)], 1); t = v.min()+ar*.5
            while t < v.max():
                s = np.linspace(u.min(), u.max(), 60); vv = t+eg*np.sin((s-u.min())/max(1, np.ptp(u))*np.pi)+.35*np.sin(s*.13+t)+r.normal(0, .12); X = np.stack([s*c-vv*n, s*n+vv*c], 1); i = np.round((X-o)*2+1).astype(int); ic = (i[:, 0] >= 0) & (i[:, 1] >= 0) & (i[:, 0] < kat.shape[1]) & (i[:, 1] < kat.shape[0]); ic[ic] = kat[i[ic][:, 1], i[ic][:, 0]] > 0; j = np.where(np.diff(np.r_[0, ic.astype(int), 0]) != 0)[0]
                for a_, b_ in zip(j[::2], j[1::2]):
                    if b_-a_ > 4: p0 = a_+int(r.uniform(0, .12)*(b_-a_)); p1 = b_-1-int(r.uniform(0, .16)*(b_-a_)); _ciz(L, X[np.linspace(p0, max(p0+2, p1), 7).astype(int)], en*r.uniform(.8, 1.2))
                t += ar*r.uniform(.88, 1.14)
        elif k == 'kivrim':
            A, B = egri(q[1], 20), egri(q[2], 20); r = np.random.default_rng(q[5] if len(q) > 5 else 1)
            for j in range(q[3]):
                u = (j+.5+r.uniform(-.2, .2))/q[3]; a = A[int(u*(len(A)-1))]; b = B[int(np.clip(u+r.uniform(-.05, .05), 0, 1)*(len(B)-1))]; s0, s1 = r.uniform(0, .35), r.uniform(.55, 1.); d = b-a; nn = np.array([-d[1], d[0]])/max(1e-6, np.hypot(*d)); _ciz(L, [a+d*s0, a+d*(s0+s1)/2+nn*r.uniform(-1.6, 1.6), a+d*s1], q[4]*r.uniform(.7, 1.3))
    return np.clip(L, 0, 255).astype(np.uint8)
# ---------------------------------------------------------------- ortak düzeltmeler (yılansız tam levha)
ORTAK = [
 ('sil', [(886, 638), (897, 631), (903, 627), (903, 643), (898, 652), (890, 654)], .25), ('ciz', [(884, 639), (886, 648), (890, 656)], 1.1), ('ciz', [(903, 628), (902.6, 642), (898, 654)], 1.3), ('ciz', [(891, 641), (893, 648)], .7),
 ('yama', [(890, 536), (905, 524), (930, 512), (960, 506), (1000, 506), (1001, 520), (1002, 548), (985, 549), (962, 552), (950, 562), (925, 562), (905, 575), (895, 574), (888, 560)], -18, -66),
 # yılan 1: Laokoon'un sırtı, sunağın sol yanı
 ('sil', [(134, 505), (112, 498), (112, 474), (120, 455), (140, 452), (154, 458), (160, 482), (156, 500), (146, 512), (147, 548), (152, 556), (166, 572), (176, 612), (166, 618), (150, 600), (136, 574), (128, 566), (126, 552), (134, 545), (137, 526)], .3),
 ('ciz', [(139, 460), (138.6, 500), (139.4, 552)], 1.7), ('tara', [(141, 474), (160, 474), (160, 548), (141, 551)], -1.5, 4.1, .85, 0, 3), ('ciz', [(134, 512), (135.6, 524), (133, 540), (128, 551)], 1.6), ('ciz', [(110, 499), (122, 503), (134, 512)], 1.5),
 ('tara', [(131, 570), (146, 570), (145, 598), (137, 594)], -2, 5.2, .8, 0, 5),
 ('yama', [(104, 452), (124, 450), (139, 458), (139, 552), (130, 552), (135, 526), (124, 503), (108, 496), (102, 470)], -84, -28), ('ciz', [(139, 458), (138.6, 500), (139.4, 552)], 1.7), ('ciz', [(134, 512), (135.6, 524), (133, 540), (128, 551)], 1.6), ('ciz', [(110, 499), (122, 503), (134, 512)], 1.5),
 # eski şerit
 ('sil', [(-4, 318), (44, 322), (54, 360), (51, 384), (41, 402), (33, 424), (33, 450), (42, 476), (14, 486), (-4, 470)], .3), ('tara', [(0, 326), (48, 334), (51, 384), (38, 400), (0, 400)], -1.5, 6.2, .9, 0, 8), ('yama', [(-2, 398), (40, 398), (34, 424), (34, 450), (42, 478), (14, 488), (-2, 474)], 22, 72),
 # yılan 1: oğulun gövdesine dolanan kısım
 ('sil', [(150, 551), (168, 546), (184, 547), (198, 558), (206, 578), (212, 598), (226, 608), (242, 609), (242, 621), (214, 622), (196, 613), (186, 598), (176, 578), (164, 568), (150, 564)], .3),
 ('ciz', [(144, 556), (160, 550), (178, 546), (192, 540)], 1.7), ('ciz', [(146, 598), (170, 610), (196, 616), (222, 618), (242, 616)], 1.8), ('ciz', [(160, 554), (178, 566), (190, 584), (198, 604)], 1.2), ('ciz', [(176, 550), (192, 562), (203, 584), (210, 606)], 1.3), ('ciz', [(150, 566), (164, 580), (174, 600)], 1.0), ('ciz', [(206, 590), (214, 604), (226, 612)], 1.0),
 # yılan 1: kuyruk, sağdaki toprak
 ('sil', [(268, 610), (296, 606), (318, 597), (334, 578), (346, 552), (360, 524), (378, 503), (396, 490), (408, 486), (404, 498), (388, 516), (374, 536), (362, 562), (350, 586), (338, 606), (320, 619), (292, 627), (268, 628)], .3),
 ('ciz', [(330, 610), (352, 596), (378, 588)], .8), ('ciz', [(336, 560), (352, 548), (372, 543)], .8), ('ciz', [(346, 540), (360, 530), (378, 526)], .7), ('ciz', [(322, 588), (340, 574), (360, 566)], .8), ('ciz', [(368, 520), (380, 512), (396, 507)], .7),
 ('sil', [(318, 614), (340, 592), (351, 566), (341, 556), (352, 526), (374, 498), (386, 504), (368, 530), (358, 556), (354, 592), (328, 618)], .3), ('ciz', [(346, 540), (360, 530), (378, 526)], .7), ('ciz', [(336, 566), (352, 556), (372, 552)], .8), ('ciz', [(330, 606), (350, 594), (376, 588)], .8),
 # yılan 2: yay, baş
 ('sil', [(156, 750), (168, 728), (186, 712), (194, 722), (178, 742), (164, 754)], .3), ('sil', [(164, 642), (180, 640), (186, 668), (166, 672)], .3),
 ('sil', [(90, 599), (106, 596), (132, 600), (156, 608), (176, 619), (194, 637), (208, 660), (216, 686), (217, 704), (208, 726), (190, 740), (178, 748), (166, 750), (160, 746), (180, 728), (192, 710), (195, 690), (190, 668), (176, 648), (156, 634), (132, 625), (108, 621), (90, 615)], .3),
 ('sil', [(182, 624), (200, 625), (220, 640), (231, 654), (226, 664), (214, 670), (198, 652)], .3), ('ciz', [(170, 616), (171, 640), (166, 662), (158, 680)], 1.8), ('kivrim', [(92, 598), (120, 600), (150, 606)], [(100, 624), (124, 628), (152, 636)], 9, 1.0, 4), ('ciz', [(88, 598), (93, 612), (95, 632)], 1.6), ('ciz', [(138, 604), (139, 622), (139, 650)], 1.2),
 ('ciz', [(196, 626), (222, 632), (240, 634)], .7), ('ciz', [(190, 640), (214, 645), (242, 646)], .7), ('ciz', [(200, 652), (224, 656), (250, 657)], .7),
 # yılan 2: ikinci oğulun omuzu
 ('sil', [(152, 742), (168, 742), (178, 748), (170, 754), (166, 768), (168, 786), (178, 798), (192, 802), (190, 818), (176, 814), (158, 800), (150, 782), (149, 762)], .3), ('ciz', [(148, 750), (160, 748), (172, 749)], 1.8), ('ciz', [(154, 756), (160, 768), (161, 782)], 1.0), ('ciz', [(150, 779), (160, 786), (168, 797), (180, 806)], 1.4), ('ciz', [(184, 815), (174, 821), (160, 819)], 1.6), ('ciz', [(164, 756), (163, 770), (166, 786), (174, 797)], 1.5), ('ciz', [(170, 756), (178, 762), (184, 772)], .8), ('ciz', [(168, 772), (178, 780), (186, 790)], .8),
]
# ---------------------------------------------------------------- yaprak: çalı ve ağaç taramasını baskının diliyle üretir
def yaprak(L, cok, boy=9., tohum=1):
    """çokgeni iç içe yay kümeleriyle doldurur (yaprak öbekleri); üst üste binen öbekler öndekini saklar"""
    P = np.asarray(cok, np.float64); r = np.random.default_rng(tohum); h, w = L.shape; x0, y0 = P.min(0); x1, y1 = P.max(0); q = np.float32(P)
    y = y0+boy*.2; sira = 0
    while y < y1+boy*.6:
        x = x0+(sira % 2)*boy*.55+r.uniform(-boy*.3, boy*.3)
        while x < x1+boy*.4:
            a, b = x+r.uniform(-.22, .22)*boy, y+r.uniform(-.24, .24)*boy; s = boy*r.uniform(.72, 1.22)
            if cv2.pointPolygonTest(q, (float(a), float(b)), False) >= 0:
                t = np.linspace(np.pi*1.06, np.pi*1.94, 9); e = r.uniform(-.35, .35); c, n = np.cos(e), np.sin(e); f = lambda g, dy: np.stack([a+(np.cos(t)*s*.62*g)*c-(np.sin(t)*s*.55*g+dy)*n, b+(np.cos(t)*s*.62*g)*n+(np.sin(t)*s*.55*g+dy)*c], 1); D = f(1., 0); m = _m(np.vstack([D, [[a+s*.5, b+s*.42], [a-s*.5, b+s*.42]]]), h, w, .25)
                if m: k, u, v = m; L[u, v] = L[u, v]*(1-k)+255*k
                _ciz(L, D, [.5, 1.35, 1.5, .8])
                for j in range(int(r.integers(1, 4))): g = .74-.24*j; i0 = int(r.integers(0, 3)); K = f(g, s*.10*(j+1))[i0:9-int(r.integers(0, 3))]; _ciz(L, K, r.uniform(.6, 1.1))
                if r.random() < .5: _ciz(L, [(a-s*.2, b+s*.1), (a-s*.05, b+s*.38)], .9)
            x += boy*r.uniform(.84, 1.16)
        y += boy*.52; sira += 1
_d0 = duzelt
def duzelt(L4, islem):
    """'yaprak' işlemi eklenmiş duzelt: ('yaprak', cokgen, boy, tohum)"""
    L = L4; g = []
    for q in islem:
        if q[0] == 'yaprak':
            if g: L = _d0(L, g); g = []
            L = L.astype(f32).copy(); yaprak(L, *q[1:]); L = np.clip(L, 0, 255).astype(np.uint8)
        else: g.append(q)
    return _d0(L, g) if g else L
