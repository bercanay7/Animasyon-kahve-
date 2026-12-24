"""Yürüyen kalabalık: gerçek levhanın kişileri bacaklarından kesilir, iki kemikli bacakla adım atar. Basan ayağın ucu yerde çivili kalır (gövde üstünden geçer), kalkan ayak bükülür; gövde iner çıkar, etek dizin ardından gelir.
  yuru(K, no, kam, t, x, y, boy, faz, dirx, diry, ...)   (x,y): kalçanın altındaki yer noktası; faz: çevrim (1 = iki adım); dirx: yürüyüş yönünün ekrandaki payı (-1 sola .. 1 sağa); diry: derinlik payı (+ bize doğru)
  Yol'dan gelen kişi: iz(x0, y0, t0, vx, vy, t) -> (x, y, boy, faz)   hız boy/sn; faz gidilen yoldan hesaplanır (ayak kaymaz)"""
import kukla_ince
from motor import *
import oyun as O
from s_C_halk import hafif, _eyuz, EYUZ, ifad, kar
P_ = lambda s: [tuple(map(float, q.split(','))) for q in s.split()]
# etek: bu çizginin altı gövdeden silinir (bacak orada ayrı parça). bacak: yandan görünen iyi bacak (iki bacak da ondan). taban: ayak ucu, tarak, topuk
TARIF = {
 '20': dict(ad='l_kisi_20', yon=-1, yer=3985, kalca=(3042, 3468), etek=P_('2800,3700 2890,3717 2945,3728 2990,3731 3060,3731 3110,3736 3150,3734 3230,3723'), bacak=P_('2936,3722 3029,3726 3031,3822 3004,3882 2993,3930 2991,3992 2858,3996 2856,3950 2930,3940 2944,3900 2940,3800'), diz=(2984, 3746), bilek=(2968, 3940), taban=P_('2870,3983 2906,3988 2986,3977')),
 '21': dict(ad='l_kisi_21', yon=-1, yer=4004, kalca=(3212, 3488), etek=P_('3000,3718 3090,3725 3150,3730 3190,3733 3250,3730 3300,3721 3350,3708 3380,3694 3420,3670'), bacak=P_('3086,3720 3187,3726 3185,3800 3173,3890 3171,3930 3153,3960 3153,3990 3122,4000 3020,4013 3016,3985 3060,3960 3097,3930 3102,3890 3098,3800'), diz=(3138, 3750), bilek=(3134, 3925), taban=P_('3026,4000 3062,4007 3148,3990')),
 '23': dict(ad='l_kisi_23', yon=-1, yer=3997, kalca=(3558, 3452), etek=P_('3390,3632 3440,3660 3480,3676 3530,3686 3580,3685 3640,3676 3680,3664 3720,3636'), bacak=P_('3454,3668 3567,3688 3567,3960 3571,3975 3569,3998 3458,4005 3453,3965 3520,3955 3535,3945 3515,3880 3488,3810 3460,3760'), diz=(3512, 3742), bilek=(3545, 3942), taban=P_('3463,3992 3500,3999 3566,3987')),
 '15': dict(ad='l_kisi_15', yon=-1, yer=3966, kalca=(2275, 3440), etek=P_('2070,3752 2150,3753 2200,3757 2245,3772 2275,3777 2300,3794 2385,3792 2404,3768 2412,3790 2460,3790'), bacak=P_('2160,3748 2247,3766 2252,3800 2242,3850 2216,3900 2207,3940 2207,3964 2180,3967 2083,3965 2080,3935 2130,3925 2163,3895 2166,3850 2159,3800'), diz=(2206, 3768), bilek=(2188, 3925), taban=P_('2090,3955 2130,3963 2200,3960')),
 'bk': dict(ad='sE_bekci', yon=-1, yer=2712, kalca=(1455, 2262), etek=P_('1340,2424 1392,2430 1455,2437 1510,2439 1560,2444 1600,2444'), bacak=P_('1386,2424 1461,2432 1459,2520 1456,2600 1446,2650 1433,2684 1382,2718 1353,2716 1356,2697 1418,2665 1413,2610 1398,2540 1386,2490'), diz=(1426, 2478), bilek=(1430, 2670), taban=P_('1361,2713 1388,2713 1429,2694')),
 '17': dict(ad='l_kisi_17', yon=-1, yer=3918, kalca=(2508, 3430), etek=P_('2340,3650 2400,3676 2432,3694 2470,3718 2500,3740 2545,3748 2592,3749 2636,3730 2680,3700'), bacak=P_('2424,3684 2502,3732 2502,3800 2497,3835 2480,3872 2475,3900 2455,3925 2398,3922 2386,3905 2392,3886 2376,3865 2376,3848 2400,3833 2433,3820 2440,3790'), diz=(2468, 3735), bilek=(2452, 3850), taban=P_('2394,3914 2425,3922 2470,3908'), gen=.75),
 'c1': dict(ad='x_kisi_01', yon=1, yer=3541, kalca=(1338, 3215), etek=P_('1130,3368 1240,3372 1330,3388 1400,3386 1450,3374 1530,3368'), bacak=P_('1351,3380 1409,3380 1404,3420 1388,3470 1388,3498 1432,3512 1434,3536 1418,3545 1358,3527 1351,3500 1358,3440'), diz=(1380, 3412), bilek=(1372, 3498), taban=P_('1428,3535 1404,3541 1360,3516')),
 'k2': dict(ad='x_kisi_02', yon=1, yer=3556, kalca=(1850, 3140), uzun=1), 'k3': dict(ad='x_kisi_03', yon=-1, yer=3566, kalca=(2262, 3160), uzun=1)}
class Kesik:
    """parçanın bir bölümü: icte=True çokgenin içi, False dışı kalır; ust: üst kenarı bu kadar yukarı uzat (eteğin altında kalır)"""
    def __init__(s, p, poly, icte=True, mil=None, ust=0.):
        s.d = []; q = np.array(poly, np.float64); s.mil = tuple(mil or p.mil); s.ad = p.ad
        if icte: bx0, by0, bx1, by1 = q[:, 0].min()-3, q[:, 1].min()-ust, q[:, 0].max()+3, q[:, 1].max()+3
        else: bx0, by0, bx1, by1 = p.x0, p.y0, p.x0+p.en, p.y0+p.boy
        k0 = p.d[-1][0]; bx0, by0 = p.x0+math.floor((bx0-p.x0)*k0)/k0, p.y0+math.floor((by0-p.y0)*k0)/k0; s.x0, s.y0 = max(p.x0, bx0), by0 if icte else max(p.y0, by0)
        for k, R, E in p.d:
            m = np.zeros(R.shape[:2], np.uint8); cv2.fillPoly(m, [np.round((q-(p.x0, p.y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), max(.4, .5*k)).astype(f32)[..., None]/255; m = m if icte else 1-m
            a0 = int(round((s.x0-p.x0)*k)); b0 = int(round((s.y0-p.y0)*k)); a1 = int((bx1-p.x0)*k)+1; b1 = int((by1-p.y0)*k)+1
            if icte and ust > 0:                     # üst kenar: içeriyi yukarı aynala
                yt = int(round((q[:, 1].min()+10-p.y0)*k)); r, e = R[max(0, b0):b1, a0:a1].astype(f32)*m[max(0, b0):b1, a0:a1], E[max(0, b0):b1, a0:a1].astype(f32)*m[max(0, b0):b1, a0:a1]; c = yt-max(0, b0); n = min(c, len(r)-c-1)
                for u in (r, e): u[c-n:c] = u[c+1:c+1+n][::-1]
                dl = r[min(len(r)-1, c+int(12*k)), :, 3] > 60; ix = np.where(dl)[0]
                if len(ix) > 3:
                    cx, hw = (ix[0]+ix[-1])/2, (ix[-1]-ix[0])/2+1; yq, xq = np.mgrid[0:r.shape[0], 0:r.shape[1]].astype(f32); tb = c+22*k; d = np.sqrt(((xq-cx)/(hw+2.5*k))**2+((np.minimum(yq, tb)-tb)/((ust+22+10)*k))**2); w_ = np.clip((1-d)*hw/max(1., 1.2*k)+.5, 0, 1); w_ = np.where(yq < tb, w_, 1)[..., None]; r *= w_; e *= w_
            else: r, e = R[b0:b1, a0:a1].astype(f32)*m[b0:b1, a0:a1], E[b0:b1, a0:a1].astype(f32)*m[b0:b1, a0:a1]
            s.d.append((k, (r+.5).astype(np.uint8), (e+.5).astype(np.uint8)))
        s.h, s.w = s.d[0][1].shape[:2]; s.k = s.d[0][0]; s.en, s.boy = s.w/s.k, s.h/s.k
def boyali(p, renk):
    """giysisi başka renk eş: deri (açık, renksiz) ve altın aynı kalır"""
    import copy
    o = copy.copy(p); o.d = []; r_ = np.asarray(renk, f32)
    for k, R, E in p.d:
        a = R[..., 3:].astype(f32); c = R[..., :3].astype(f32)/np.maximum(a, 1); mx, mn = c.max(2), c.min(2); st = (mx-mn)/np.maximum(mx, .02); deri = np.clip((mx-.42)/.16, 0, 1)*(1-np.clip((st-.16)/.14, 0, 1)); al = np.clip((mx-.50)/.18, 0, 1)*np.clip((st-.34)/.12, 0, 1)*(c[..., 2] > c[..., 0]); w = np.clip(np.maximum(deri, al*.85), 0, 1); w = cv2.GaussianBlur(w, (0, 0), max(.5, .8*k))[..., None]; c = np.clip(c*(r_*(1-w)+w), 0, 1); o.d.append((k, np.dstack([c*a, a]).clip(0, 255).astype(np.uint8), E))
    return o
@functools.lru_cache(None)
def hazir(no, k=2., renk=None):
    if renk is not None: o = dict(hazir(no, k)); o['tam'] = boyali(o['tam'], renk); o['g'] = boyali(o['g'], renk); o['l'] = boyali(o['l'], renk) if not TARIF[no].get('uzun') else o['l']; return o
    c = TARIF[no]; p = hafif(c['ad'], k); b = hafif(c['ad']+'_bas', k); o = dict(c); a = b.d[0][1][..., 3]; ys = np.where(a.max(1) > 128)[0]; o['h'] = c['yer']-(b.y0+ys[0]/b.d[0][0]); o['b'] = b; o['tam'] = p
    if c.get('uzun'): o['g'] = p; ay = TARIF['20']; o['l'] = Kesik(hafif('l_kisi_20', k), P_('2856,3946 2934,3938 2992,3944 2991,3992 2858,3996'), True, (2940, 3985)); return o
    et = c['etek']; alt = et+[(et[-1][0], 4100+c['yer']), (et[0][0], 4100+c['yer'])]; o['g'] = Kesik(p, alt, False, (c['kalca'][0], c['yer'])); q = o['g'].d[-1]; r_ = q[1][int((c['etek'][2][1]-26-o['g'].y0)*q[0]), :, 3]; ix = np.where(r_ > 128)[0]/q[0]+o['g'].x0; sl, sr = c['kalca'][0]-ix[0], ix[-1]-c['kalca'][0]; o['on'], o['arka'] = (sl, sr) if c['yon'] < 0 else (sr, sl); yk = [v for v in c['bacak'] if abs(v[1]-c['diz'][1]) < 40]; o['yb'] = max(20., abs(c['diz'][0]-(min if c['yon'] < 0 else max)(v[0] for v in yk))); o['l'] = Kesik(p, c['bacak'], True, c['bilek'], 34*o['h']/1000); return o
def iz(x0, y0, vx, vy, dt, faz0=0., V=None, adim=.38):
    """dt sn sonra yeri. vx,vy: boy/sn (vy derinlik: + bize). boy(y)=.93*(y-1736): yer düzlemi. Dönüş (x, y, boy, faz)"""
    b0 = .93*(y0-1736); g = .93*vy; B = (math.exp(g*dt)-1)/g if abs(g) > 1e-6 else dt; V = V or math.hypot(vx, vy*4.5); return x0+vx*b0*B, y0+vy*b0*B, b0*math.exp(g*dt), faz0+V*dt/(2*adim)
def _ayak(F, kam, x, y, r, g):
    """ayak dibinde temas karanlığı"""
    X, Y, z = kam; ex, ey, q = (x-X)*z*S+W/2, (y-Y)*z*S+H/2, r*z*S
    x0, x1, y0, y1 = int(max(0, ex-q*2.4)), int(min(W, ex+q*2.4)+1), int(max(0, ey-q*.8)), int(min(H, ey+q*.8)+1)
    if x1-x0 < 2 or y1-y0 < 2 or g <= .02: return
    d = ((xx[y0:y1, x0:x1]-ex)/q)**2+((yy[y0:y1, x0:x1]-ey)/(q*.27))**2; F[y0:y1, x0:x1] *= (1-g*np.exp(-d*1.15))[..., None]
def bacak_coz(o, fz, A, dirx, diry, lift, bob, ofs, h):
    """bir bacağın çözümü, yerel birim (ileri +, aşağı +; kök: kalçanın altındaki yer). -> (bilek x, y, dönme, yerden kalkış, diz x)"""
    yn = o['yon']; L_ = lambda q: ((q[0]-o['kalca'][0])*yn, q[1]-o['yer']); K0, A0 = np.array(L_(o['diz'])), np.array(L_(o['bilek'])); T0 = [np.array(L_(q))-A0 for q in o['taban']]; hy = o['kalca'][1]-o['yer']; v0 = A0-K0; L2 = np.hypot(*v0); L1 = (-hy+A0[1]-L2)*1.010; th0 = math.atan2(v0[0], v0[1])
    fz = fz % 1; HX, HY = ofs, hy+bob
    if fz < .6: X = A*(1-fz/.6*2); Z = 0.
    else: w = (fz-.6)/.4; X = -A+2*A*(w-.55*math.sin(2*math.pi*w)/(2*math.pi)); Z = lift*math.sin(math.pi*w**.85)**1.15
    gx, gy = X*dirx+ofs, X*diry; th = 0.
    for _ in range(4):
        c, s = math.cos(th), math.sin(th); R = [np.array((q[0]*c+q[1]*s, -q[0]*s+q[1]*c)) for q in T0]                                            # ileri + dönme: üst uç ileri gider, ayak ucu iner (yerel eksende th>0 = bilek ileride)
        ax, ay = gx-R[1][0], gy-max(q[1] for q in R)-Z; dx, dy = ax-HX, ay-HY; D = min(math.hypot(dx, dy), (L1+L2)*.9995); a = math.acos(kis((L1*L1+D*D-L2*L2)/(2*L1*D), -1, 1)); ph = math.atan2(dx, dy)+a; kx, ky = HX+L1*math.sin(ph), HY+L1*math.cos(ph); tn = math.atan2(ax-kx, ay-ky)-th0; th = kis(tn, -.95, .42)
    return ax, ay, th, Z, kx-HX, X
def yuru(K, no, kam, t, x, y, boy, faz, dirx=-1., diry=0., ifade=None, adim=.38, kalk=.050, zipla=.016, egil=.060, bas=0., ton=None, bul=0., canli=1., k=2., temas=1., a=1., giysi=None, don=None):
    o = hazir(no, k, giysi); X, Y, z = kam; g = boy*z
    if x*z-g*.7 > X*z+960 or x*z+g*.7 < X*z-960 or (y-Y)*z+540-g*1.15 > 1080 or (y-Y)*z+540+g*.06 < 0: return None
    kalk = kalk*min(1., adim/.30); zipla = zipla*min(1., adim/.30); h = o['h']; sc = boy/h; yn = o['yon']; sag = 1 if dirx >= 0 else -1; ay_ = sag != yn; s = sag; mx = o['kalca'][0]; A = .6*adim*h*o.get('gen', 1.); dx_ = max(.25, abs(dirx)); F = K[0]; bob = zipla*h*(1-math.cos(4*math.pi*(faz-.30))); sal = .022*math.sin(2*math.pi*(faz-.08)); T_ = lambda px, py: (x+px*sc*s, y+py*sc); tb_ = ton; tn = (np.array((1, 1, 1), f32) if ton is None else np.asarray(ton, f32)); ton = tn
    if adim < .03 and not o.get('uzun'):             # duruyor: gerçek figürün kendi ayakları
        p = o['tam']; e = egil+.012*math.sin(t*1.3+boy); P, Q = O.omurga(p, t, e*yn, 0., 1., boy % 7); [_ayak(F, kam, x+(v[0]-mx)*yn*sc*s, y-.002*boy, .070*boy, .56*temas) for v in (o['taban'][1], (o['taban'][1][0]-yn*.115*h, 0))] if temas else None
        ux, uy = T_((p.mil[0]-mx)*yn, p.mil[1]-o['yer']); koy(K, p, ux, uy, kam, sc, 0., ayna=ay_, ton=ton, bul=bul, a=a, kukla=(P, Q))
    elif o.get('uzun'):                                # yere değen etek: ayak uçları sırayla görünür, etek dalgalanır
        p = o['g']; _ayak(F, kam, x, y-.004*boy, .15*boy, .5*temas) if temas else None
        for j in (0, 1):
            f = (faz+.5*j) % 1; u = 1-f/.6*2 if f < .6 else -1+2*(f-.6)/.4; w = max(0., math.sin(math.pi*(f-.6)/.4)) if f > .6 else 0.; px, py = T_(A*.62*u*dx_+.03*h, A*u*diry-.012*h-.02*h*w); koy(K, o['l'], px, py, kam, sc*.92, -.35*w*s*(1 if yn < 0 else 1)*0, ayna=s > 0, ton=tn*(.55 if j else .8), bul=bul, a=a) if u > .1 else None
        w, x0, yt = p.en, p.x0, p.y0; e = egil*s+sal*.7; P, Q = [], []
        for i, (u, amp) in enumerate(((0., 1.), (.16, .75), (.36, .35), (.56, 0.), (.80, 0.), (.97, 0.))):
            py = o['yer']-u*p.boy*.985; q = amp*.030*h*math.sin(2*math.pi*(faz*1.-u*.9)); th = e*max(0., u-.45)*1.6
            for j in (-.36, 0., .36): P.append((mx+j*w, py)); Q.append((mx+j*w+(q+(.45*A*dx_*max(0, math.cos(2*math.pi*(faz+(.5 if j > 0 else 0))))*amp*(1 if j*yn > 0 else -.4)*yn))*(1 if not ay_ else 1)+math.sin(th*(-1 if ay_ else 1))*u*p.boy, py+bob*(.25+.75*min(1, u*2))-amp*.010*h*abs(math.sin(2*math.pi*(faz+j)))))
        ux, uy = T_((p.mil[0]-mx)*yn, p.mil[1]-o['yer']); koy(K, p, ux, uy, kam, sc, 0., ayna=ay_, ton=ton, bul=bul, a=a, kukla=(P, Q), gx=0, gy=0)
    else:
        B = [(j, *bacak_coz(o, faz+.5*j, A, dx_, diry, kalk*h, bob, ((-.014-.055*max(0., 1-adim/.30)) if j else (.010+.030*max(0., 1-adim/.30)))*h, h)) for j in (1, 0)]
        for j, ax, ay, th, Z, kx, Xb in B: _ayak(F, kam, *T_(ax+(o['taban'][1][0]-o['bilek'][0])*yn*.7, Xb*diry-(.010*h if j else 0)), .070*boy, .56*temas*max(0., 1-Z/(.05*h)))
        for j, ax, ay, th, Z, kx, Xb in B: px, py = T_(ax, ay-(.010*h if j else 0)); koy(K, o['l'], px, py, kam, sc, -th*s, ayna=ay_, ton=tn*((.60, .60, .64) if j else (1, 1, 1)), bul=bul, a=a)      # yerel dönme ileri +; ekranda sağa bakan için saat yönünün tersi
        p = o['g']; w = p.en; kf_, kb_ = max(B[0][5], B[1][5]), min(B[0][5], B[1][5]); et = np.mean([q[1] for q in o['etek'][1:-1]]); P, Q = [], []; e = (egil+.012*math.sin(4*math.pi*faz))*1.+sal; top = p.y0; on = o['on']; ar = o['arka']; yb = o['yb']
        qf = max(.20*kf_, kf_+yb-on+10, 0.)*1.05; qb = min(.22*kb_, kb_-yb+ar-6)*.9                                       # dizin öne ve arkaya itmesi
        for i, (py, amp) in enumerate(((et, 1.), (et-(et-o['kalca'][1])*.45, .62), (o['kalca'][1], 0.), ((o['kalca'][1]+top)/2, 0.), (top+.03*p.boy, 0.))):
            u = max(0., (o['kalca'][1]-py)/max(1., o['kalca'][1]-top)); th = e*u
            for il, gen in ((1, on*.86), (-1, ar*.86)): q = amp*(qf if il > 0 else qb); P.append((mx+il*yn*gen, py)); Q.append((mx+il*yn*gen+q*yn+math.sin(th)*yn*(o['kalca'][1]-top)*u, py+bob-amp*.22*max(0., q)*(il > 0)))
        ux, uy = T_((p.mil[0]-mx)*yn, p.mil[1]-o['yer']); koy(K, p, ux, uy, kam, sc, 0., ayna=ay_, ton=ton, bul=bul, a=a, kukla=(P, Q))
    if no == 'bk':                                   # bekçinin kolu ayrı parça
        kl = hafif('sE_bekci_kol', k); hx, hy, ha = O.tasi(P, Q, *kl.mil); px, py = T_((hx-mx)*yn, hy-o['yer']); koy(K, kl, px, py, kam, sc, ha*yn*s, ayna=ay_, ton=ton, bul=bul, a=a)
    b = o['b']; yz = _eyuz(no, ifade, z*S*sc) if _eyuz and ifade is not None and no in EYUZ and g > 60 else None; b = yz or b; hx, hy, ha = O.tasi(P, Q, *b.mil); px, py = T_((hx-mx)*yn, hy-o['yer']); df, dsx = don or (False, 1.); koy(K, b, px, py, kam, sc, (ha*yn*s)+bas*s+.030*math.sin(4*math.pi*(faz-.12))*s*canli, sx=dsx, ayna=ay_ != df, ton=tb_, bul=bul, a=a); return px, py, sc
if __name__ == '__main__':
    import sys, time
    nolar = sys.argv[2].split(','); n = int(sys.argv[3]) if len(sys.argv) > 3 else 8; T = []
    for no in nolar:
        K = kara(); K[0][:] = (.42, .62, .74); K[1][..., 0] = 0; kam = (960, 540, 1.); K[0][int(470*S):int(472*S)] *= .8; t0 = time.time()
        for i in range(n): yuru(K, no, kam, i*.1, 120+i*1680/(n-1)-60, 470, 420, i/n, dirx=TARIF[no]['yon'] if len(sys.argv) < 5 else float(sys.argv[4]), diry=float(sys.argv[5]) if len(sys.argv) > 5 else 0., ifade=ifad('gul'))
        print(no, round((time.time()-t0)/n, 3), 'h', round(hazir(no)['h'])); isikla(K, 0., 0, -.5, guc=.6); T.append(bitir(K[0], ken=.3)[:int(520*S)])
    cv2.imwrite(sys.argv[1], np.vstack(T), [1, 88])
