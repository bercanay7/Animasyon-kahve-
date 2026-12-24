"""Kralın baktığı mazgal (C01): iki dendan, taş denizlik, on çentik, kralın elindeki demir kalem. Ekran birimi (1080p px, kamera dururken); kaçış noktası ufukta (KN).
  python s_C_siper.py yap  -> ../parca/sC_siper, sC_cent_0..9, sC_kalem   (sur dokusu s_C_parca.sur ile aynı usul)"""
import sys, math, json, numpy as np, cv2
cv2.setNumThreads(1)
f32 = np.float32; K = 2; X0, Y0, X1, Y1 = -90, 262, 2010, 1130; KN = (1128., 330.); ORAN = .824
YK, YU = 706., 330+(706-330)*ORAN                                               # denizliğin yakın ve uzak kenarı
SOL, SAG = 60., 1760.; uz = lambda x, y: (KN[0]+(x-KN[0])*ORAN, KN[1]+(y-KN[1])*ORAN)
TEPE = 296.                                                                       # dendanın üstü
CEN5 = [(a-104, b, c-104, d) for a, b, c, d in ((800, 744, 795, 872), (846, 740, 843, 874), (892, 746, 894, 868), (938, 741, 942, 875), (772, 850, 978, 760), (1062, 743, 1058, 870), (1108, 746, 1107, 875), (1154, 740, 1158, 872), (1200, 745, 1203, 868), (1034, 854, 1246, 756))]
def sg(x, a, b): u = np.clip((np.asarray(x, f32)-a)/(b-a), 0, 1); return u*u*(3-2*u)
def tas_doku(w, h, Y, X, tohum=5, renk=(.150, .108, .250), isik=1., tarama=1., en=11):
    """taş örgü: yuvarlak köşeli, kenarı titrek taşlar; harç altın; alt ve sağ kenarda usta taraması"""
    from at_firca import firca, gurultu
    r = np.random.default_rng(tohum); PL, AL0, AL1, AL2 = [np.array(q, f32) for q in (renk, (.16, .28, .40), (.35, .55, .69), (.55, .78, .89))]
    C = PL*isik*(1+.15*gurultu(h, w, 420, tohum+1)+.09*gurultu(h, w, 80, tohum+2)+.05*gurultu(h, w, 5, tohum+3))[..., None]; huc = np.zeros((h, w), np.uint8); T = []
    for j, (a, b) in enumerate(zip(Y, Y[1:])):
        for c, d in zip(X[j], X[j][1:]):
            g = en; x0, y0, x1, y1 = c+g, a+g, d-g, b-g; R = 24+r.integers(0, 20); P = []
            for cx, cy, th in ((x1-R, y0+R, -90), (x1-R, y1-R, 0), (x0+R, y1-R, 90), (x0+R, y0+R, 180)): P += [(cx+R*math.cos(math.radians(th+q)), cy+R*math.sin(math.radians(th+q))) for q in np.linspace(0, 90, 8)]
            P = np.array(P); n = len(P); Q = []
            for i in range(n): p, q = P[i], P[(i+1) % n]; m = max(1, int(np.hypot(*(q-p))/16)); Q += [p+(q-p)*u/m for u in range(m)]
            Q = np.array(Q); f = cv2.GaussianBlur(np.tile(r.normal(size=(len(Q), 2)), (3, 1)).astype(f32), (1, 0), sigmaX=.1, sigmaY=5.5)[len(Q):2*len(Q)]*20; T.append((j, x0, y0, x1, y1)); cv2.fillPoly(huc, [np.round((Q+f)*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    hf = huc.astype(f32)/255; e = cv2.GaussianBlur(hf, (0, 0), 2.2)+.10*gurultu(h, w, 7, 8)+.05*gurultu(h, w, 2.2, 9); harc = 1-sg(e, .42, .58); ic = cv2.GaussianBlur(hf, (0, 0), 24); dx, dy = cv2.Sobel(ic, cv2.CV_32F, 1, 0), cv2.Sobel(ic, cv2.CV_32F, 0, 1)
    C *= np.clip(1.06-(1-ic)*.50+np.clip(dx*.8+dy*1.0, -.05, .05)*3.8, .3, 1.5)[..., None]
    for i in range(int(w*h/2900)): x, y = r.uniform(0, w), r.uniform(0, h); L = r.uniform(5, 26); firca(C, [(x, y), (x+L, y+r.uniform(-2, 2))], r.uniform(1.2, 3.4), (.17, .13, .44) if r.random() < .7 else (.09, .055, .12), r.uniform(.25, .7), .2, (.4, .4), i)
    for j, x0, y0, x1, y1 in T:
        if tarama <= 0: break
        for i, x in enumerate(np.arange(x0+22, x1-10, 16+4*((j+int(x0)) % 3))): b = (24+46*abs(math.sin(i*.37+x0*.01))+r.uniform(-8, 14))*tarama; firca(C, [(x, y1-8), (x-b*.16, y1-8-b*.5), (x-b*.42, y1-8-b)], [4.2, 3.4, 1.0], AL1*r.uniform(.70, .95), .85, .35, (.05, .5), int(x*3+y0) % 9973)
        for i, y in enumerate(np.arange(y0+30, y1-20, 18)): b = (18+30*abs(math.sin(i*.5+x0)))*tarama; firca(C, [(x1-8, y), (x1-8-b, y+b*.22)], [3.6, 1.], AL1*r.uniform(.68, .9), .8, .35, (.05, .5), int(y*5+x0) % 9973)
        for i, y in enumerate(np.arange(y0+16, y1-26, 15)): b = (26+34*abs(math.sin(i*.41+x1)))*tarama; firca(C, [(x0+9, y), (x0+9+b, y-b*.10)], [3.0, 1.], (.075, .045, .095), .8, .3, (.05, .5), int(y*7+x1) % 9973)      # sol kenarda siyah gölge taraması
    n = np.clip(.5+.24*gurultu(h, w, 150, 12)+.20*gurultu(h, w, 22, 13)+.13*gurultu(h, w, 3.2, 14), 0, 1)[..., None]; G = np.where(n < .5, AL0+(AL1-AL0)*n/.5, AL1+(AL2-AL1)*(n-.5)/.5); kur = sg(gurultu(h, w, 4.5, 15)+.35*gurultu(h, w, 40, 16), 1.5, 2.3); C = C*(1-harc[..., None])+G*harc[..., None]*(1-.55*kur[..., None])
    kn = cv2.GaussianBlur(harc, (0, 0), 3.2)-cv2.GaussianBlur(np.roll(harc, (4, 5), (0, 1)), (0, 0), 3.2); return np.clip(C*(1-.75*np.clip(-kn, 0, 1)*(1-harc))[..., None], 0, 1)
def yap():
    from at_firca import firca, gurultu; from s_C_parca import yaz
    w, h = (X1-X0)*K, (Y1-Y0)*K; P_ = lambda x, y: ((x-X0)*K, (y-Y0)*K); O = np.zeros((h, w, 3), f32); A = np.zeros((h, w), f32); r = np.random.default_rng(8)
    def yuz(q, Tx, kar=1.):                          # dörtgene dokuyu oturt
        th, tw = Tx.shape[:2]; M = cv2.getPerspectiveTransform(np.array([(0, 0), (tw, 0), (tw, th), (0, th)], f32), np.array([P_(*p) for p in q], f32)); D = cv2.warpPerspective(Tx, M, (w, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(np.array([P_(*p) for p in q])*16).astype(np.int32)], 255, cv2.LINE_AA, 4); a = m.astype(f32)/255; O[:] = O*(1-a[..., None])+D*kar*a[..., None]; A[:] = np.maximum(A, a)
    # dendanların iç yanları (denizden ışık alır), denizliğin üstü, ön yüz
    yan = tas_doku(420, 860, [-60, 196, 470, 700, 990], [[-60, 250, 520], [-120, 160, 520], [-60, 270, 520], [-130, 180, 520]], 21, (.215, .165, .345), 1.05, .8); yuz([(SOL, TEPE), uz(SOL, TEPE), uz(SOL, YK), (SOL, YK)], yan); yuz([uz(SAG, TEPE), (SAG, TEPE), (SAG, YK), uz(SAG, YK)], yan[:, ::-1], .50)
    ust = tas_doku(3400, 300, [-40, 340], [[-60, 420, 1010, 1660, 2230, 2840, 3460]], 31, (.265, .222, .340), 1.12, .0, 9); u_ = cv2.GaussianBlur(ust, (0, 0), 1.0); yuz([uz(SOL, YK), uz(SAG, YK), (SAG, YK), (SOL, YK)], u_)
    on = tas_doku((X1-X0)*K, int((Y1-YK)*K), [-14, 398, 860], [[-60, 380, 820, 1380, 2660, 3260, 3700, 4260], [-200, 560, 1130, 1890, 2560, 3420, 4300]], 41, (.158, .115, .262), 1.06, 1.); yuz([(X0, YK), (X1, YK), (X1, Y1), (X0, Y1)], on)
    dn = tas_doku(560, int((YK-TEPE)*K), [-60, 250, 560, 840], [[-160, 330, 700], [-60, 190, 700], [-160, 300, 700]], 51, (.158, .115, .262), 1.0, 1.); yuz([(X0, TEPE), (SOL, TEPE), (SOL, YK), (X0, YK)], dn[:, -int((SOL-X0)*K):]); yuz([(SAG, TEPE), (X1, TEPE), (X1, YK), (SAG, YK)], dn[:, :int((X1-SAG)*K)])
    # kenarlar: siyah çizgi, üstünde yıpranmış altın
    def kenar(p, q, kal=9., al=6., a=.9, koy_=True):
        p, q = np.array(P_(*p)), np.array(P_(*q)); L = np.hypot(*(q-p)); n = max(3, int(L/90)); N = np.array((-(q-p)[1], (q-p)[0]))/L; Q = [p+(q-p)*i/n+N*r.normal(0, 2.0) for i in range(n+1)]
        if koy_: firca(O, [v+N*5 for v in Q], kal*1.6, (.045, .030, .055), .9, .1, (0, 0), int(L))
        i = 0
        while i < n:                                   # altın kesik kesik: taşın aşınmış kenarı
            j = min(n, i+int(r.integers(1, 5))); firca(O, Q[i:j+1], [al*.6, al, al*.7], (.42, .66, .82), a, .35, (.1, .1), i+int(L)); i = j+(1 if r.random() < .22 else 0)
    kenar((SOL, YK), (SAG, YK), 10, 8.); kenar(uz(SOL, YK), uz(SAG, YK), 6, 3., .5); kenar((SOL, TEPE), (SOL, YK), 8, 6.); kenar((SAG, YK), (SAG, TEPE), 8, 5., .7); kenar(uz(SOL, YK), uz(SOL, TEPE), 6, 3.5, .8); kenar(uz(SAG, TEPE), uz(SAG, YK), 6, 3., .5); kenar((X0, TEPE), (SOL, TEPE), 8, 6.); kenar((SAG, TEPE), (X1, TEPE), 8, 6.); kenar((SOL, TEPE), uz(SOL, TEPE), 6, 4.); kenar(uz(SAG, TEPE), (SAG, TEPE), 6, 4.)
    # denizliğin üstünde perspektif taraması ve dendan dibinde gölge
    yy, xx = np.mgrid[0:h, 0:w].astype(f32); yy = yy/K+Y0; xx = xx/K+X0; us = (yy < YK) & (yy > YU-1)
    for i, x in enumerate(np.arange(110, 1740, 13)):
        u = abs(math.sin(i*.23))*.5+.15; a_, b_ = (x, YK-3), uz(x, YK-3); q = [a_, (a_[0]+(b_[0]-a_[0])*u, a_[1]+(b_[1]-a_[1])*u)]; firca(O, [P_(*v) for v in q], [3.4, 1.], (.40, .58, .74), .55, .3, (.05, .5), i)
    for sx, yon in ((SOL, 1), (SAG, -1)): fx = uz(sx, YK)[0]+(sx-uz(sx, YK)[0])*np.clip((yy-YU)/(YK-YU), 0, 1); g = np.clip(1-(xx-fx)*yon/ (150 if yon > 0 else 90), 0, 1)*((xx-fx)*yon > 0)*us; O *= (1-.45*g**1.3)[..., None]
    O *= (1-.42*np.exp(-np.clip(yy-YK, 0, None)/16.)*(yy >= YK)*(1-np.clip((np.abs(xx-X0)), 0, 0)))[..., None]      # denizliğin ön yüze düşen dudak gölgesi
    A = A*(1-0); im = np.dstack([O*255, A*255]).clip(0, 255).astype(np.uint8); yaz('sC_siper', im, K, X0, Y0, KN)
    # ---------- çentikler: her biri ayrı parça; koyu oyuk, taze altın yüz, keskin ışık
    KC = 3
    for i, (ax, ay, bx, by) in enumerate(CEN5):
        x0, y0, x1, y1 = min(ax, bx)-26, min(ay, by)-26, max(ax, bx)+26, max(ay, by)+26; B = np.zeros(((y1-y0)*KC, (x1-x0)*KC, 3), f32); S1 = np.zeros(B.shape, f32); p, q = (np.array((ax-x0, ay-y0))*KC).astype(float), (np.array((bx-x0, by-y0))*KC).astype(float); d = q-p; L = np.hypot(*d); d /= L; N = np.array((-d[1], d[0])); o = p+d*L*.5+N*r.uniform(-4, 4); W_ = np.array([7, 21, 25, 22, 17, 5.])*1.18; sag = np.array((3.6, 1.4))*1.3
        def F_(P, ww, c, a, t, ti=.16): firca(B, P, ww, c, a, .10, (.06, .08), i*7+t, titre=ti); firca(S1, P, ww, (1, 1, 1), a, .10, (.06, .08), i*7+t, titre=ti)
        F_([p-sag*1.4, o-sag*1.4, q-sag*1.4], W_*1.42, (.055, .035, .060), .95, 1); F_([p, o, q], W_, (.27, .47, .62), 1., 2); F_([p+sag, o+sag, q+sag], W_*.52, (.56, .84, .97), .97, 3); F_([p-sag*.9, o-sag*.9, q-sag*.9], W_*.30, (.09, .15, .24), .9, 4)
        for u in range(11): c_ = p+(d*r.uniform(-.02, .12)+N*r.uniform(-.08, .08))*L; F_([c_, c_+r.uniform(-10, 10, 2)], r.uniform(2, 5.5), (.42, .68, .82), .8, u+9)
        al = S1[..., :1]; C = np.where(al > .02, B/np.maximum(al, .02), 0); yaz(f'sC_cent_{i}', np.dstack([C*255, al*255]).clip(0, 255).astype(np.uint8), KC, x0, y0, (ax, ay))
    # ---------- demir kalem: ucu bilenmiş, sapında altın bilezik; mil uçta, sap yukarı
    k = 6; w_, h_ = 40, 190; B = np.zeros((h_*k, w_*k, 3), f32); S1 = np.zeros(B.shape, f32); c = w_*k/2
    def G_(P, ww, renk, a=1., t=0, kuru=.1, uc=(0, 0)): P = [(c+x*k, (h_-6+y)*k) for x, y in P]; firca(B, P, np.array(ww)*k, renk, a, kuru, uc, t); firca(S1, P, np.array(ww)*k, (1, 1, 1), a, kuru, uc, t)
    G_([(0, 1), (0, -30), (0, -176)], [2.5, 15, 17, 17, 17, 18], (.05, .04, .055), 1., 1); G_([(0, -2), (0, -30), (0, -174)], [1.4, 10.5, 12.5, 12.5, 12.5, 13.5], (.30, .27, .25), 1., 2); G_([(-2.4, -12), (-2.6, -40), (-2.6, -168)], [1., 3.4, 3.6, 3.4], (.80, .78, .76), .9, 3); G_([(3.4, -20), (3.6, -166)], [2., 2.8], (.12, .10, .11), .8, 4)
    for y in (-128, -150): G_([(-8, y), (0, y+2.4), (8, y)], [9.6]*3, (.05, .04, .055), 1., 5); G_([(-7, y), (0, y+2.2), (7, y)], [6.4]*3, (.36, .60, .78), 1., 6); G_([(-5, y-1.4), (1, y+.6)], [2.]*2, (.72, .92, 1.), .9, 7)
    G_([(0, -174), (0, -177)], [21, 21], (.05, .04, .055), 1., 8); G_([(0, -174), (0, -176.5)], [16, 16], (.34, .31, .29), 1., 9); al = S1[..., :1]; C = np.where(al > .02, B/np.maximum(al, .02), 0); yaz('sC_kalem', np.dstack([C*255, al*255]).clip(0, 255).astype(np.uint8), k, -w_/2, -(h_-6), (0, 0))
if __name__ == '__main__': yap()
