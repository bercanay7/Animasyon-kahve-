"""C01, tek kadraj: kral mazgaldan denize bakar. Levhanın denizine dalış -> altın filo -> geri çekilip kralın omzu -> on çentik, uyku -> sabah, önce bir göz -> gemiler yaprak yaldız gibi silinir -> kralın yanından bomboş denize (DENIZ_KAM, K sahnesi geceleyin aynı kadraja döner).
Yakın kat (mazgal, kral) ekran birimindedir, ufuktaki kaçış noktasına göre büyür; uzak kat s_H_deniz (y_deniz göğü ve iki tepeli ada + çizgili su)."""
import kukla_ince
from motor import *
import oyun as O, masal as MS, portre as PO, s_H_deniz as HD
from s_C_siper import KN, CEN5, YK, YU, TEPE, SOL, uz
DENIZ_KAM = (520., 200., 4.2)                                                     # dünya: y_deniz; ufuk (y=150) ekranda 330/1080
DENIZ_AY = dict(yh=330., zz=1., ada_x=520., gokz=4.2, dal=.35)                    # aynı kadraj: s_H_deniz.deniz(t=t, **DENIZ_AY)
DIREK = (556.5, 120.5)                                                            # ipucu direk: adanın belindeki çukur (y_deniz)
BEL = [(536, 105.4), (540, 111.5), (544, 113.6), (548, 115.9), (552, 118.4), (556, 120.5), (560, 120.3), (564, 119.4), (568, 118.8), (572, 117.6)]
KRAL_X, KRAL_Y, KRAL_B, KOL = 512., 372., 640., 447.
FILO = [('m_gemi_3', 672, 156.4, 0)]+[('m_gemi_2' if j < 0 else 'm_gemi_1' if i % j == 1 else 'm_gemi_2', x, y, (i*3+i//2) % 2) for i, (j, x, y) in enumerate(((3, 404, 156.6), (3, 432, 157.2), (3, 462, 156.5), (3, 494, 157.4), (3, 527, 156.8), (3, 590, 157.2), (3, 622, 156.6), (3, 650, 157.5), (3, 712, 156.8), (3, 740, 157.2), (3, 372, 157.2), (3, 418, 164), (3, 470, 163), (4, 520, 165), (4, 573, 163.5), (4, 628, 165), (4, 680, 163.6), (3, 742, 165), (3, 352, 165), (-1, 447, 178), (-1, 556, 175), (-1, 606, 184), (-1, 700, 178), (-1, 764, 180), (-1, 326, 180), (-1, 492, 200), (-1, 652, 212), (-1, 790, 214), (-1, 380, 214)))]
GEMI_BOY = dict(m_gemi_1=1.02, m_gemi_2=.92, m_gemi_3=.80)
def gok_kam(yh, zz, ada_x, gokz): return ada_x, 150-(yh-540)/(gokz*zz), gokz*zz
def filo(K, kam, t, sil=lambda i, x: 0., a=1.):
    """altın filo; sil(i,x) 0..1: o gemi yaprak yaldız gibi dağılır (rüzgâr sağa)"""
    X, Y, z = kam
    for i, (ad, x, y, ay_) in sorted(enumerate(FILO), key=lambda q: q[1][2]):
        p = MS.resim(ad); boy = (.92*(y-150)+5)*GEMI_BOY[ad]; sc = boy/p.boy; sal = math.sin(t*1.2+i*1.7); yy_ = y+(p.mil[1]-p.y0-p.boy)*sc*.955+.008*boy*sal; ex = (x-X)*z+960; ey = (y-Y)*z+540; g = boy*z
        if ex < -g or ex > 1920+g or ey-g > 1080: continue
        v = kis(sil(i, x)); pr = .80 if y > 190 else .92; sx = -1 if ay_ else 1
        if v <= 0: MS.ciz(K, ad, kam, 1., x, yy_, sc=sc, rot=.012*math.sin(t*1.0+i*2), sx=sx, ortu=.95, a=a, parlak=pr)
        elif v < 1 and g < 130: MS.ciz(K, ad, kam, 1., x+boy*.9*v*v, yy_-boy*.10*v*v, sc=sc, sx=sx, ortu=.95*(1-v)**1.6, a=a*(1-v)**1.3, parlak=pr*(1-.3*v))
        elif v < 1: MS.dagit(K, ad, kam, v, ruzgar=(560, -150), x=x, y=yy_, sc=sc, ortu=.95*(1-v), a=a*(1-.35*v), tane=int(min(9000, 300+g*13)), parlak=pr*.72)
    return K
def direk(K, t, g, kam=DENIZ_KAM):
    """adanın belinin ardında tek bir direk ucu: ince altın, ucunda küçük flama; g 0..1 parlaklık"""
    if g <= 0: return K
    F, E = K; X, Y, z = kam; e = lambda x, y: ((x-X)*z*S+W/2, (y-Y)*z*S+H/2); x, y = DIREK; sal = .25*math.sin(t*1.1); m = np.zeros((H, W), np.uint8); P = np.array([e(a, b) for a, b in BEL]+[e(BEL[-1][0], 60), e(BEL[0][0], 60)]); cv2.fillPoly(m, [np.round(P*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)[..., None]/255*g
    G = F.copy(); u = (x+sal, y-16.5); koyu, al = (.10, .075, .09), (.42, .72, .90)
    for dx_ in (-6.5, 7.5): cizgi(G, np.array([e(u[0], u[1]+1.5), e(x+dx_, y+9)]), .62*z*S, koyu, .8); cizgi(G, np.array([e(u[0], u[1]+1.5), e(x+dx_, y+9)]), .30*z*S, al, .9)
    cizgi(G, np.array([e(x, y+6), e(*u)]), 1.75*z*S, koyu, 1.); cizgi(G, np.array([e(x, y+6), e(*u)]), .85*z*S, al, 1.)
    v = np.linspace(0, 1, 12); fl = np.array([e(u[0]+6.4*a, u[1]+1.0+.9*math.sin(a*5-t*6)*a+.7*a) for a in v]); cizgi(G, fl, 2.3*z*S, koyu, 1., uc=(.02, .6)); cizgi(G, fl, 1.4*z*S, (.30, .52, .86), 1., uc=(.02, .6)); F *= 1-m; F += G*m
    ex, ey = e(*u); pr = g*(.35+.65*max(0, math.sin(t*2.6-1))**6); isik_noktasi(F, ex/S, ey/S, 26, .55*pr); return K
def yakin_kam(s, dx=0., dy=0.): return KN[0]-168/s+dx/s, KN[1]+210/s+dy/s, s
def kral(K, x, y, boy, bakis, kir, agiz, bas, nefes, rot, bul=0.):
    """portre.priamos'un iki gözü ayrı kapanan eşi. kir=(yakın göz, uzak göz)"""
    P = PO.PRIAMOS; D = 9.5*agiz
    def f(R, E, p, k):
        if D > .05:
            def alan(X, Y): d = D*np.exp(-((X-931)/(21+20*PO.yum(Y, 1962, 1995)))**2)*PO.yum(Y, 1946.5, 1958+D*1.1)*(1-PO.yum(Y, 1994, 2036)); return d*0, d
            PO.buk(R, E, p, k, (880, 1940, 964, 2040), alan)
        PO.agiz_boya(R, E, p, k, P['agiz'], D, float(np.clip(agiz*1.1-.08, 0, 1))); PO.goz_boya(R, E, p, k, P['uzak'], bakis, kir[1], 0, 0, .45, 6, 0.); PO.goz_boya(R, E, p, k, P['yakin'], bakis, kir[0], 0, 0, 1., 5, 0.)
    return PO._kur(K, 'priamos', [('p_priamos_govde', None, (893, 1992-1.7*nefes), 0., {}), PO._bas('priamos', 'p_priamos_bas', f, bas, nefes, None)], x, y, boy, None, rot, False, dict(bul=bul) if bul > 0 else {})
def mazgal(K, s, t, n, uc=None, kir=(0., 0.), bas=0., bakis=(1., .05), agiz=0., egil=0., dx=0., dy=0., bul=0., uyku=0., kalk=0., sars=(0., 0.)):
    """n: kazınmış çentik sayısı; uc=(x, y, yatıklık): kalemin ucu; kir: göz kapakları; uyku: gevşer; kalk: doğrulur; egil: sağa uzanır"""
    k = yakin_kam(s, dx+sars[0], dy+sars[1]); F, E = K; X, Y, z = k; kx, ky = KRAL_X+58*egil+4*kalk, KRAL_Y+16*uyku-20*kalk; yu = (YU-Y)*z+540
    koy(K, 'sC_siper', kam=k, bul=bul)
    for i in range(n): koy(K, f'sC_cent_{i}', kam=k, bul=bul)
    tx, ty, ya = uc or (*CEN5[9][2:], .12); tx, ty, ya = tx-34*uyku, ty+16*uyku, ya+.62*uyku; kc, ks_ = math.cos(ya), math.sin(ya); fx, fy = tx+66*ks_, ty-66*kc
    if (fy-120-Y)*z+540 < 1080:
        th = math.asin(kis((fy-(YU-40))/KOL, -.9, .9)); rot = math.radians(180-163.6)+th; koy(K, 'sC_kalem', tx, ty, k, 1., ya, golge=.45, gx=9, gy=7, gb=6, bul=bul); mx = (((uz(SOL, YK)[0]+6-X)*z+960)*S); koy(K, 'sF1_el_5', fx, fy, k, .9, rot, sx=1.14, ayna=True, golge=.55, gx=8, gy=18, gb=10, bul=bul, ton=(.72, .76, .86), maske=np.clip((xx-mx)/(14*z*S), 0, 1) if mx > 0 else None)
    bx = (kx-X)*z+960; by = (ky-Y)*z+540; bb = KRAL_B*z
    if yu > -100 and bx+.42*bb > 0:                  # bust denizliğin ardında; sol omzu dendanın arkasında kalır
        PK = (K[0].copy(), K[1].copy()); kral(PK, bx, by, bb, bakis, kir, agiz, bas, .5+.5*math.sin(t*2.0), .03*egil, bul); w = np.clip((yu*S-yy)/1.2, 0, 1)
        dx_, dy_ = uz(SOL, TEPE); ex, ey = ((dx_-X)*z+960)*S, ((dy_-Y)*z+540)*S; w = (w*np.clip(np.maximum((xx-ex)/1.2, (ey-yy)/1.2), 0, 1))[..., None]; F *= 1-w; F += PK[0]*w; E *= 1-w; E += PK[1]*w
        g = np.exp(-np.clip(yy-yu*S, 0, None)/(13*z*S))*(yy >= yu*S)*np.clip((((kx+250-X)*z+960)*S-xx)/(60*z*S), 0, 1); F *= (1-.55*g)[..., None]                                        # göğsünün taşa değdiği yerde temas karanlığı
    return K
def kamera(t, q):
    """(yh, zz, s, dx): ufuk, uzak kat yakınlığı, yakın kat büyütmesi, yakın kat kayması"""
    a = 1-kis((t-q.tDAL+.05)/(q.CEN[0]-.10-q.tDAL+.05)); g = a**2.5; b = git((t-q.tKI-.10)/1.22, 1.75)                                        # geri çekiliş; kralın yanından ileri
    zz = math.exp(math.log(2.3)*g)*(.94+.06*b); return 330-1040*g, zz, math.exp(math.log(4.6)*g+math.log(3.5)*b), 230*b
def uc_yolu(t, CEN):
    L = []
    for i, c in enumerate(CEN): ax, ay, bx, by = CEN5[i]; y = .12 if i in (4, 9) else -.18; L += [(c-.052, (ax, ay, y)), (c+.030, (bx, by, y))]
    return kf(t, L)
def duvar(t, q):
    """q: anlar (tDAL tON tKUS tSAB tUYA tKI tDEN tYOK, CEN)"""
    yh, zz, s, dx = kamera(t, q); ax = DENIZ_AY['ada_x']; gz = DENIZ_AY['gokz']; k = gok_kam(yh, zz, ax, gz); K = HD.deniz(yh=yh, zz=zz, t=t, dal=DENIZ_AY['dal'], ada_x=ax, gokz=gz); K = (K[0].copy(), K[1].copy()); r = lambda i: (i*.61803+.17) % 1
    n = O.adim(t, q.CEN); f = kis((n-1+min(1., (t-q.CEN[n-1])/.10))/9) if n else 0.; gun = float(sg(t, q.tSAB-.10, q.tUYA+.30))
    t0 = q.tKI-.26; sil = lambda i, x: (t-t0-.26*r(i))/.50
    if t < q.tDEN+.35: filo(K, k, t, sil if t > t0 else (lambda i, x: 0.))
    direk(K, t, float(sg(t, q.tYOK-.12, q.tYOK+.25)), k)
    hz = abs(kamera(t+.017, q)[0]-kamera(t-.017, q)[0])
    F, E = K
    if hz > 3: F[:] = hareket(F, 0, -hz, 1., .45)
    if s < 4.4:                                      # yakın kat
        uyu = float(sg(t, q.CEN[-1]+.04, q.CEN[-1]+.38))*(1-float(sg(t, q.tUYA+.10, q.tUYA+.42))); g1 = O.vur(t, q.tUYA-.02, .10, 0, .10); g2 = O.vur(t, q.tUYA+.36, .10, 0, .10); kalk = O.vur(t, q.tUYA+.34, .26, .10, .14); sas = float(sg(t, q.tKI-.30, q.tKI-.12)); kap = .22+.42*f if n < 10 else kf(t, [(q.CEN[-1], .64), (q.CEN[-1]+.22, 1.)])
        kir1 = kap*(1-kis(g1)*(.55+.45*float(sg(t, q.tUYA+.30, q.tUYA+.40)))); kir2 = kap*(1-kis(g2)); kir1, kir2 = max(0., kir1), max(0., kir2)
        if t > q.tKI-.2: kir1, kir2 = (max(kir1, O.zarf(t, q.tKI-.10, .04, .03, .06)),)*2                              # inanamaz, bir kez kırpar
        sek = sum(math.exp(-(t-c)/.05) for c in q.CEN if 0 <= t-c < .3); bas = (.10+.75*f)*(1-uyu)*(1-kalk)+1.62*uyu+.05*math.sin(t*2.3)*uyu+.10*sek*(1-uyu)-.25*kalk*sas; bk = (.75, .55) if t < q.tUYA+.05 else (.55, .15) if t < q.tKI-.30 else (1., -.05)
        sr = O.sars(t, [(c, 4.5+(5. if i in (4, 9) else 0)) for i, c in enumerate(q.CEN)]); v = abs(kamera(t+.017, q)[2]-kamera(t-.017, q)[2])*330; mazgal(K, s, t, n, uc_yolu(t, q.CEN), (kir1, kir2), bas, bk, .30*sas+.06, .15+.85*f, dx, 0., min(5., max(0., v-9)*.10), uyu*float(t > q.CEN[-1]), kalk, sr)
        yk = yakin_kam(s, dx+sr[0], sr[1])
        for i, c in enumerate(q.CEN):
            if 0 <= t-c < .5: O.kivilcim(F, yk, CEN5[i][2], CEN5[i][3]-14, t, c, n=18 if i not in (4, 9) else 30, hiz=430, sure=.34, r=2.8, tohum=i, aci=-1.2, yay_=1.9, guc=1.)
    # yıllar: gece ve gündüz gölgeleri üstünden geçer; sonra sabah
    yil = float(sg(t, q.CEN[0]-.25, q.CEN[0]+.05))*(1-float(sg(t, q.CEN[-1], q.tSAB+.05))); ph = (uu+1)*.5*1.15+(vv+1)*.12-(t-q.tON)*1.45; ge = np.clip(.5+.62*np.sin(2*math.pi*ph), 0, 1); ge = ge*ge*(3-2*ge); g_ = (.10+.34*ge*yil)*(1-gun)+.0*gun; F *= (1-g_)[..., None]*(1-np.array((-.10, .10, .22), f32)*g_[..., None])
    sic = np.exp(-(((yy/S-yh)/(330.))**2))*gun; F *= 1+np.array((.03, .10, .17), f32)*sic[..., None]*.9
    isikla(K, t, kf(t, [(q.tDAL, -.1), (q.tKUS, -.6), (q.tUYA, .2), (q.tYOK, .55)]), -.55, guc=.55+.35*gun, altin=.95, cam=.6+.5*gun); return parla(K[0], .86, 16, .28+.08*gun)
if __name__ == '__main__':
    import sys, time, types; from zaman import A
    import s_C as C
    q = types.SimpleNamespace(**{k: getattr(C, k) for k in 'tDAL tSEH tON tKUS tSAB tUYA tKI tDEN tTEK tYOK CEN'.split()}); print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in vars(q).items()}); T = []
    for t in map(float, sys.argv[2:]): t0 = time.time(); F = bitir(duvar(t, q), int(t*30)); print(t, round(time.time()-t0, 2), flush=True); T.append(cv2.resize(F, (854, 480), interpolation=cv2.INTER_AREA))
    while len(T) % 3: T.append(T[-1]*0)
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i+3]) for i in range(0, len(T), 3)]), [1, 90])
