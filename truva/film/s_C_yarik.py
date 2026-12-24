"""C06'nın yakın planı: kapağın aralığı bu ölçek için ayrı çizildi (levha birimi, 14 px/birim). Kenarlar at()'ın kapağıyla aynı yerde (ac=.08'de ölçüldü), kapak menteşesinden döner.
  python s_C_yarik.py yap -> ../parca/sC_yz_sol (atın minesi + açıklığın tahta kalınlığı), sC_yz_kapak (beyaz tahta, altın kenar)
  ciz(K, kam, ac, bakis, kirp, t, acil)   karanlık + göz + iki kat"""
import kukla_ince, sys
from motor import *
KP = 14; X0, Y0, X1, Y1 = 1796, 3010, 2016, 3146
SOL_L = [(1901, 2990), (1901.4, 3010), (1901, 3030), (1899.6, 3044), (1896, 3060), (1893.4, 3070), (1890.8, 3080), (1888.2, 3090), (1885.4, 3100), (1879.4, 3120), (1870, 3140), (1862, 3156)]      # karanlığın sol kıyısı
DIS_L = [(1893, 2990), (1890, 3010), (1887.4, 3030), (1885.6, 3046), (1883.4, 3058), (1879.4, 3068), (1877.4, 3079), (1872, 3090), (1866, 3101), (1857, 3115), (1840, 3130), (1822, 3150)]                 # açıklığın dış konturu
KAP_L = [(1905, 2990), (1908.6, 3006), (1911, 3020), (1911.6, 3040), (1910.8, 3058), (1910.2, 3075), (1909.4, 3090), (1907.8, 3102), (1904, 3120), (1898.6, 3140), (1892, 3158)]                              # kapağın kenarı, ac=.08
MEN = (1928., 2945.); GOZ = (1906.5, 3079.)                                       # kapağın dönme noktası; gözün ortası
def yap():
    from at_firca import firca, gurultu, egri as eg; from s_C_parca import yaz
    w, h = (X1-X0)*KP, (Y1-Y0)*KP; P = lambda q: [((x-X0)*KP, (y-Y0)*KP) for x, y in q]; SI = (.080, .062, .080); r = np.random.default_rng(4); yy_, xx_ = np.mgrid[0:h, 0:w].astype(f32); yy_ = yy_/KP+Y0; xx_ = xx_/KP+X0
    at_ = lambda L: np.interp(yy_[:, 0], [q[1] for q in L], [q[0] for q in L]).astype(f32)[:, None]; sol, dis, kap = [cv2.GaussianBlur(at_(L), (1, 0), sigmaX=.1, sigmaY=2.*KP) for L in (SOL_L, DIS_L, KAP_L)]; X_ = lambda L, y: float(np.interp(y, [q[1] for q in L], [q[0] for q in L]))
    F_ = lambda C, q, ww, c=SI, al=.95, t=0, kuru=.10, uc=(.10, .45): firca(C, P(q), np.array(ww, float)*KP if np.ndim(ww) else ww*KP, c, al, kuru, uc, t, 1.2, .08)
    mine = lambda t: (.930+.012*gurultu(h, w, 26*KP, t)+.007*gurultu(h, w, 1.2*KP, t+1)+.006*gurultu(h, w, 3, t+2))[..., None]*np.array((.950, .925, .935), f32)
    # ---------- sol kat
    C = mine(1); d = dis-xx_; C *= (1-.30*np.exp(-np.clip(d, 0, None)/7.)-.10*np.exp(-np.clip(d, 0, None)/26.))[..., None]
    for i, y in enumerate(np.arange(3000, 3156, 4.3)):   # atın gövdesindeki yay taraması: kontura doğru sıklaşır
        xe = X_(DIS_L, y); b = 34+16*math.sin(i*.55)+r.uniform(-3, 3); F_(C, [(xe-1.2, y-3.), (xe-b*.30, y+3.2), (xe-b*.68, y+6.4), (xe-b, y+7.2)], [.85, .72, .45, .12], t=i)
        if i % 2 == 0: F_(C, [(xe-1.4, y-.9), (xe-7, y+1.5), (xe-14, y+3.2)], [.55, .40, .10], t=100+i)
        F_(C, [(xe-3., y-1.7), (xe-b*.30, y+4.4), (xe-b*.60, y+7.4)], [.35, .5, .12], (.995, .985, .99), .8, 200+i)
    for i in range(9): y = 3020+i*13+r.uniform(-3, 3); x = 1812+r.uniform(0, 26)-i*1.2; F_(C, [(x, y), (x+11, y-2.2), (x+22, y-6.6)], [.12, .42, .12], (.48, .44, .47), .8, 300+i)
    u = np.clip((xx_-dis)/np.maximum(sol-dis, .5), 0, 1); T = np.array((.135, .285, .455), f32)*(1+.16*gurultu(h, w, 5*KP, 7)+.08*gurultu(h, w, 8, 8))[..., None]*(1.16-.62*u[..., None]); ic = (xx_ > dis); C = np.where(ic[..., None], T, C)      # açıklığın kalınlığı: kesilmiş tahta
    for i in range(7):                                   # damar kenar boyunca
        v = (i+.6)/7.4; F_(C, [(X_(DIS_L, y)+(X_(SOL_L, y)-X_(DIS_L, y))*v+.25*math.sin(y*.21+i), y) for y in np.arange(3004, 3152, 9)], .34+.16*(i % 2), (.045, .10, .175) if i % 3 else (.26, .50, .70), .85, 400+i, .25, (.02, .02))
    for i, y in enumerate(np.arange(3002, 3152, 2.35)): a, b = X_(DIS_L, y)+.9, X_(SOL_L, y); g = .45+.5*abs(math.sin(i*.8)); F_(C, [(b-.4, y+.9), (b-(b-a)*g, y-.5)], [.44, .10], SI, .9, 500+i)      # iç kenardan kısa tarama
    F_(C, DIS_L, 1.25, SI, 1., 1, .04, (0, 0)); F_(C, [(x+1.25, y) for x, y in DIS_L], .55, (.46, .74, .90), .95, 2, .15, (0, 0)); F_(C, [(x-.35, y) for x, y in SOL_L], 1.05, SI, 1., 3, .04, (0, 0)); F_(C, [(x-1.35, y) for x, y in SOL_L], .42, (.34, .60, .80), .8, 4, .3, (0, 0))
    a = np.clip((sol-xx_)*KP/1.4+.5, 0, 1); yaz('sC_yz_sol', np.dstack([np.clip(C, 0, 1)*255, a*255]).clip(0, 255).astype(np.uint8), KP, X0, Y0, MEN)
    # ---------- kapak: altın kenar, beyaz tahta
    C = mine(11); e = xx_-kap; C *= (1-.16*np.exp(-np.clip(e-4.6, 0, None)/6.)-.05*np.exp(-((e-34)/5.)**2))[..., None]
    for i, x in enumerate(np.arange(6.5, 120, 4.6)):     # tahtanın düşey taraması
        y0 = 3022+20*abs(math.sin(i*.7))+r.uniform(-4, 4); b = 58+30*math.sin(i*.9+1); q = [(X_(KAP_L, y)+x+1.6*math.sin((y-3000)/38.+i*.2)+(y-3060)*.05, y) for y in (y0, y0+b*.35, y0+b*.7, y0+b)]; F_(C, q, [.14, .62, .55, .12], t=600+i); F_(C, [(p_+.75, y) for p_, y in q], [.10, .40, .36, .10], (.995, .985, .99), .75, 700+i)
        if i % 3 == 0: F_(C, [(p_+2.0, y+5) for p_, y in q[1:]], [.10, .34, .10], t=800+i)
    for x_ in (43.5,): L = [(X_(KAP_L, y)+x_, y) for y in np.arange(3000, 3156, 12)]; F_(C, L, .85, SI, .95, 31, .05, (0, 0)); F_(C, [(p_+.95, y) for p_, y in L], .5, (.995, .985, .99), .85, 32, .1, (0, 0))      # iki tahtanın eki
    al = (e > 0)*(e < 4.4); n = np.clip(.52+.20*gurultu(h, w, 6*KP, 15)+.16*gurultu(h, w, 1.1*KP, 16)+.10*gurultu(h, w, 4, 17), 0, 1); pr = np.clip(1-np.abs(e-1.7)/2.4, 0, 1); G = np.array((.13, .33, .55), f32)+(np.array((.52, .82, .97), f32)-np.array((.13, .33, .55), f32))*np.clip(n*.62+pr*.52, 0, 1)[..., None]; C = np.where(al[..., None], G, C)
    for i, y in enumerate(np.arange(3003, 3154, 1.75)): x = X_(KAP_L, y); F_(C, [(x+4.1, y), (x+4.1-(1.2+1.3*abs(math.sin(i*.6))), y+.5)], [.36, .10], (.05, .10, .17), .85, 900+i)
    for y in np.arange(3012, 3150, 17.5): cx, cy = P([(X_(KAP_L, y)+2.3, y)])[0]; [cv2.circle(C, (int((cx+dx*KP)*16), int((cy+dy*KP)*16)), int(R*KP*16), c, -1, cv2.LINE_AA, 4) for R, dx, dy, c in ((1.55, 0, 0, SI), (1.12, 0, 0, (.32, .60, .80)), (.50, -.28, -.32, (.80, .95, 1.)))]
    F_(C, [(x+.25, y) for x, y in KAP_L], 1.0, SI, 1., 41, .04, (0, 0)); F_(C, [(x+4.7, y) for x, y in KAP_L], .8, SI, 1., 42, .05, (0, 0)); F_(C, [(x+5.7, y) for x, y in KAP_L], .45, (.995, .985, .99), .9, 43, .1, (0, 0))
    a = np.clip((xx_-kap)*KP/1.4+.5, 0, 1); yaz('sC_yz_kapak', np.dstack([np.clip(C, 0, 1)*255, a*255]).clip(0, 255).astype(np.uint8), KP, X0, Y0, MEN)
def goz_ic(F, kam, cx, cy, bakis, kirp, t, isik=1.):
    """karanlıktaki göz: gölgede ten, mine beyazı ak, telli iris, ıslak bebek; her karede yeniden, keskin"""
    X, Y, z = kam; q = z*S; ex, ey = (cx-X)*q+W/2, (cy-Y)*q+H/2; x0, x1, y0, y1 = int(max(0, ex-44*q)), int(min(W, ex+44*q)), int(max(0, ey-34*q)), int(min(H, ey+34*q))
    if x1-x0 < 8 or y1-y0 < 8: return
    f = F[y0:y1, x0:x1]; u = (xx[y0:y1, x0:x1]-ex)/q; v = (yy[y0:y1, x0:x1]-ey)/q; b0, b1 = kis(bakis[0], -1.2, 1.2), kis(bakis[1], -1., 1.); kp = kis(kirp); T_ = lambda P: np.stack([np.asarray(P)[:, 0]*q+ex, np.asarray(P)[:, 1]*q+ey], 1)
    ten = np.exp(-((u+1)/25.)**2-((v+1.5)/17.)**2)*isik; cu = np.exp(-((v+11.5-.1*u)/3.4)**2)*.34+np.exp(-((v-11.)/3.2)**2)*.26+np.clip((u-9)/22., 0, .35); f *= (1-ten)[..., None]; f += (ten*(1-cu))[..., None]*np.array((.560, .530, .575), f32)
    a = np.linspace(-1, 1, 41); ust = -(7.6*(1-np.abs(a)**2.1))-.9*a; alt = 6.0*(1-np.abs(a)**2.3)-.9*a; ka = ust+(alt-ust)*kp*.97; en = 16.5; U = np.stack([a*en, ka], 1); D = np.stack([a*en, alt], 1); m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((T_(np.vstack([U, D[::-1]]))-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255
    kay = np.interp(u, a*en, ka); sc = .985-.50*np.exp(-np.clip(v-kay, 0, None)/2.6)-.22*np.clip((np.abs(u)-8)/9., 0, 1); ak = sc[..., None]*np.array((.965, .945, .955), f32); ix, iy = b0*6.2, b1*2.6-.3; R = np.hypot(u-ix, v-iy); th = np.arctan2(v-iy, u-ix)
    tel = .5+.5*np.sin(th*31+2.2*np.sin(th*7))*np.clip((R-2.6)/2., 0, 1); ir = np.array((.050, .110, .210), f32)+np.array((.10, .27, .42), f32)*(np.clip((R-2.4)/3.4, 0, 1)*tel*np.clip(1.25-.55*np.exp(-np.clip(v-kay, 0, None)/3.), 0, 1))[..., None]; e1 = lambda r_: np.clip((r_-R)*q/1.3+.5, 0, 1)[..., None]
    ak = ak*(1-e1(6.6))+np.array((.045, .040, .050), f32)*e1(6.6); ak = ak*(1-e1(5.9))+ir*e1(5.9); ak = ak*(1-e1(2.9))+np.array((.020, .018, .024), f32)*e1(2.9)
    for hx, hy, hr, g in ((-2.0, -2.2, 1.35, 1.), (1.9, 1.9, .60, .55)): g_ = np.clip((hr-np.hypot(u-ix-hx, v-iy-hy))*q/1.3+.5, 0, 1)[..., None]*g; ak = ak*(1-g_)+g_*np.array((1., .99, .985), f32)
    f *= (1-m)[..., None]; f += ak*m[..., None]*(.35+.65*isik); SI = (.050, .038, .050)
    cizgi(F, T_(U), np.interp(np.linspace(0, 1, 41), [0, .25, .6, 1], [.7, 1.7, 1.9, .8])*q, SI, isik, uc=(.03, .03)); cizgi(F, T_(D), np.interp(np.linspace(0, 1, 41), [0, .5, 1], [.45, .75, .5])*q, SI, .9*isik, uc=(.05, .05))
    for dy, kk, al in ((-3.4, .62, .85), (-6.0, .34, .6)): cizgi(F, T_(np.stack([a[3:-2]*en*1.04, ust[3:-2]*(1-.25*kp)+dy+1.2*np.abs(a[3:-2])**2*2], 1)), kk*q, SI, al*isik, uc=(.2, .25))
    for i in range(9): p = 4+i*4; cizgi(F, T_([(a[p]*en, ka[p]), (a[p]*en-.8+a[p]*2.6, ka[p]-2.3-.8*math.sin(i*1.7)+3.6*kp)]), [.55*q, .12*q], SI, .85*isik) if q > 6*S else None
    for i in range(7): x_ = -12+i*4.; cizgi(F, T_([(x_, 9.4+.35*math.sin(i)-.03*x_*x_), (x_+3.2, 10.4-.03*x_*x_)]), [.38*q, .10*q], SI, .7*isik)
    for i in range(8): x_ = -15+i*4.1; cizgi(F, T_([(x_, -16.4+.035*x_*x_), (x_+2.4, -13.2+.035*x_*x_)]), [.75*q, .12*q], SI, .85*isik)      # kaşın alt telleri
def ciz(K, kam, ac, bakis, kirp, t, isik=1.):
    F, E = K; X, Y, z = kam; q = z*S; F[:] = np.array((.022, .024, .034), f32); E[..., 0] = 0; E[..., 1:] = .5
    for x in (1880, 1889, 1899.5, 1908, 1918, 1929): ex = (x-X)*q+W/2; cizgi(F, np.array([(ex, -5), (ex+3*S, H+5)]), 1.0*q, (.060, .072, .098), .9)      # içerinin tahtaları, zar zor
    goz_ic(F, kam, *GOZ, bakis, kirp, t, isik); th = (ac-.08)*1.95; c, s = math.cos(th), math.sin(th)
    # kapağın ve çerçevenin yüze düşen gölgesi
    ys = (np.arange(H)-H/2)/q+Y; sol = np.interp(ys, [p[1] for p in SOL_L], [p[0] for p in SOL_L]); KL = np.array(KAP_L)-MEN; kx, ky = KL[:, 0]*c+KL[:, 1]*s*1.+MEN[0], -KL[:, 0]*s+KL[:, 1]*c+MEN[1]; kap = np.interp(ys, ky, kx); wx = (xx[0]-W/2)/q+X; g = 1-.70*np.exp(-np.clip(wx[None]-sol[:, None], 0, None)/2.6)-.62*np.exp(-np.clip(kap[:, None]-wx[None], 0, None)/3.4); F *= np.clip(g, .0, 1)[..., None].astype(f32)
    koy(K, 'sC_yz_sol', kam=kam); koy(K, 'sC_yz_kapak', kam=kam, rot=-th, golge=.0); return K
if __name__ == '__main__':
    if sys.argv[1] == 'yap': yap()
    else:
        T = []
        for ac, k, b, kp in ((.08, (1902, 3078, 14.5), (-.8, -.2), 0.), (.125, (1902, 3078, 15.), (.05, .05), 0.), (.12, (1902, 3078, 15.), (.05, .05), .55), (.03, (1905, 3078, 10.), (0, 0), 1.)): K = kara(); ciz(K, k, ac, b, kp, 72.); isikla(K, 72., -.5, -.5, guc=.8, altin=1., cam=.6); T.append(bitir(parla(K[0], .90, 14, .22)))
        cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[:2]), np.hstack(T[2:])]), [1, 90])
