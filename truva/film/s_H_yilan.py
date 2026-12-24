"""H sahnesinin yılanı: yilan.py'nin yolları ve su izi, ama derisi ve başları gravürden (bkz. s_H_yap.py). yilan.py'nin ÖZEL bir kopyası üstünde çalışır, ortak modül değişmez.
  Y.yilan(K, P, kam, t, en, ...) aynı arayüz · bas_on(K,x,y,kam,en,aci,agiz,dil,ac=ibik 0..1) önden · bas(K,x,y,kam,en,aci,agiz,dil,ayna) yandan · ibik(K,x,y,kam,boy,ac,yon,ayna)
  yukselen(K, x, su_y, kam, t, en, yuk, ...) sudan dikilen boyun + önden baş"""
import importlib.util, os, math, functools, json, numpy as np, cv2
import motor as M
from motor import f32, KLASOR, koy, parca, kis, sg as sg1
_s = importlib.util.spec_from_file_location('s_H_yilan_kopya', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yilan.py')); Y = importlib.util.module_from_spec(_s); _s.loader.exec_module(Y)
R = Y.R; lerp, sg, egri, esit = Y.lerp, Y.sg, Y.egri, Y.esit; SIYAH = R(.085, .070, .070)
@functools.lru_cache(1)
def serit():
    """[(yarı genişlik px, renk BGR 0..1, altın)] büyükten küçüğe"""
    j = json.load(open(f'{KLASOR}/sH_serit.json')); im = cv2.imread(f'{KLASOR}/sH_serit.png'); E = M.ekle_hesapla(im)[..., 0].astype(f32)/255; F = im.astype(f32)/255; F[int(j['sinir'])+3:] *= np.array((.74, .86, .62), f32); o = []; y = j['yari']      # karın: ak değil soluk su yeşili (gövde her açıda camgöbeği okunsun)
    while y > 5: o.append((y, np.dstack([F, E]))); F = cv2.resize(F, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); E = cv2.resize(E, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); y /= 2
    return o, j['boy']/j['yari']
def govde_px(F, E, P, w, sirt=1, renk='yesil', a=1., golge=0., sira=None, goster=None, ton=None, sbas=0., gx=5., gy=8., su=None, roll=None):
    """yilan.py'dekinin hızlı eşi: şerit koordinatı kaba ızgarada bulunur, ekrana ara değerle açılır, pul dokusu tek örneklemeyle okunur"""
    Hh, Ww = F.shape[:2]; n = len(P); st = max(1e-3, float(np.hypot(*(P[1]-P[0])))) if n > 1 else 1.; T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(T[:, 0], T[:, 1]), 1e-6)[:, None]; wm = float(w.max()); sb = (sbas+np.cumsum(st/np.maximum(w, .25*wm+1e-3))).astype(f32); PF, TF, w = P.astype(f32), T.astype(f32), w.astype(f32)
    q = 1 if wm < 10 else 2 if wm < 40 else 3 if wm < 90 else 4; nc = 1 if sira is None else max(1, min(n//8 or 1, int(round(n*st/max(56., 2.2*wm))))); ke = np.linspace(0, n, nc+1).astype(int); C = list(zip(ke[:-1], ke[1:])); C = C[::-1] if sira is None else sorted(C,      # parça sayısı yolun boyuna bağlı: kamera yaklaşırken sınırlar kaymaz, kıvrımın üstü altı titremez
         key=lambda c: float(np.mean(sira[c[0]:c[1]]))); L, boy = serit(); D = next((e for e in reversed(L) if e[0] >= wm*.9), L[0])[1]; dh, dn = D.shape[:2]; tt = np.asarray(TON[renk], f32)*(1. if ton is None else np.asarray(ton, f32)); tm = 1. if ton is None else float(np.mean(ton))
    for k0, k1 in C:
        if goster is not None and goster[k0:k1].max() <= .003: continue
        m = int(1.6*wm/st)+3; e0, e1 = max(0, k0-m), min(n, k1+m); pay = int(wm+3+(golge > 0)*(gy+3*wm*.30)); X0, Y0, X1, Y1 = max(0, int(math.floor(P[k0:k1, 0].min()))-pay), max(0, int(math.floor(P[k0:k1, 1].min()))-pay), min(Ww, int(P[k0:k1, 0].max())+pay+2), min(Hh, int(P[k0:k1, 1].max())+pay+2)
        if X1-X0 < 2 or Y1-Y0 < 2: continue
        gw, gh, pg = (X1-X0-1)//q+2, (Y1-Y0-1)//q+2, int(math.ceil((wm+3)/q))+2; z = np.full((gh+2*pg, gw+2*pg), 255, np.uint8); qi = np.round((P[e0:e1]-(X0, Y0))/q+pg).astype(int); o = (qi[:, 0] >= 0) & (qi[:, 1] >= 0) & (qi[:, 0] < z.shape[1]) & (qi[:, 1] < z.shape[0]); ix = np.arange(e0, e1)[o]; qi = qi[o]
        if not len(qi): continue
        z[qi[:, 1], qi[:, 0]] = 0; _, lab = cv2.distanceTransformWithLabels(z, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); lut = np.zeros(lab.max()+1, np.int64); lut[lab[qi[:, 1], qi[:, 0]]] = ix; I = lut[lab[pg:pg+gh, pg:pg+gw]]
        dx, dy = X0+q*np.arange(gw, dtype=f32)[None]-PF[I, 0], Y0+q*np.arange(gh, dtype=f32)[:, None]-PF[I, 1]; tx, ty = TF[I, 0], TF[I, 1]; ds = dx*tx+dy*ty; v = -dx*ty+dy*tx; wi = w[I]; r = np.clip(v/np.maximum(wi, .6), -1, 1); nz = np.sqrt(1-r*r); nx, ny = -ty*r, tx*r; lam = np.clip(nx*-.50+ny*-.62+nz*.60, 0, 1.2); ek = np.ones_like(r) if su is None else np.clip((su[I]+.30*wi*nz-dy)*.5, -4, 4)
        if goster is not None: ek = np.where(goster[I] > .5, ek, -4.) if su is not None else goster[I].astype(f32)
        sat, sut = np.arange(Y1-Y0, dtype=f32)[:, None]/q, np.arange(X1-X0, dtype=f32)[None]/q; mx, my = np.repeat(sut, Y1-Y0, 0), np.repeat(sat, X1-X0, 1); G = cv2.remap(np.dstack([v, I*st+ds, sb[I]+ds/np.maximum(wi, .25*wm+1e-3), wi]).astype(f32), mx, my, cv2.INTER_LINEAR); J = cv2.remap(np.dstack([lam, nx, ny, ek]).astype(f32), mx, my, cv2.INTER_LINEAR); v, s_, sbb, ww = cv2.split(G); lam, nx, ny, ek = cv2.split(J)
        v0 = -dx*ty+dy*tx; kop = np.zeros(I.shape, np.uint8); kop[:, 1:] |= (np.abs(np.diff(v0, axis=1)) > 2.6*q).astype(np.uint8); kop[1:] |= (np.abs(np.diff(v0, axis=0)) > 2.6*q).astype(np.uint8)
        if kop.any():                                 # iki kıvrımın buluştuğu gözde (yan birden değişir) ara değer alınmaz; yoksa sıfırdan geçen yerde kıl gibi çizgi çıkar
            kb = cv2.remap(kop | cv2.dilate(kop, np.array([[0, 0, 0], [0, 1, 1], [0, 1, 1]], np.uint8), anchor=(1, 1)), mx, my, cv2.INTER_NEAREST) > 0; Gn = cv2.remap(np.dstack([v0, I*st+ds, sb[I]+ds/np.maximum(wi, .25*wm+1e-3), wi]).astype(f32), mx, my, cv2.INTER_NEAREST); v, s_, sbb, ww = [np.where(kb, Gn[..., i], z_) for i, z_ in enumerate((v, s_, sbb, ww))]
        uz = cv2.remap(np.maximum(np.abs(ds)-st-1.2, 0).astype(f32), mx, my, cv2.INTER_LINEAR)      # yolun keskin kıvrımında teğet boyunca taşan parça çizilmesin: köşe yuvarlak kapanır
        al = np.clip(ww-np.sqrt(v*v+uz*uz)+.5, 0, 1); al *= np.clip(ek*2+.5, 0, 1) if su is not None else np.clip(ek, 0, 1); al *= (s_ > -1.6) & (s_ < (n-1)*st+1.6); ic = ((s_ >= (k0-1)*st) & (s_ <= (k1+1)*st)).astype(f32)
        if golge > 0:
            g = cv2.resize(al*ic, (gw, gh), interpolation=cv2.INTER_AREA); g = cv2.GaussianBlur(g, (0, 0), max(1., wm*.26/q)); g = cv2.warpAffine(g, np.array([[1, 0, gx/q], [0, 1, gy/q]], f32), (gw, gh)); g = cv2.resize(g, (X1-X0, Y1-Y0), interpolation=cv2.INTER_LINEAR)*(1-al); F[Y0:Y1, X0:X1] *= (1-g*golge*a)[..., None]
        al = al*ic
        if al.max() <= .003: continue
        r = np.clip(v/np.maximum(ww, .6), -1, 1); nz = np.sqrt(1-r*r); ro = 0. if roll is None else float(np.mean(roll[k0:k1])); vt = (1-(r*(.992*sirt*math.cos(ro))+nz*math.sin(ro)))*(.5*(dh-1)); ut = (sbb*(1/boy) % 1.)*dn; R4 = cv2.remap(D, ut.astype(f32), vt.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); pr = np.clip(lam-.80, 0, 1)*1.1; K_ = np.clip((1-np.abs(r))*ww-(.55+.045*ww), 0, None)/(.65+.04*ww); K_ = np.clip(K_, 0, 1); K_ = K_*K_*(3-2*K_)
        Cc = R4[..., :3]*(np.clip(.26+.92*lam, .2, 1.22)[..., None]*tt)+(pr*pr*.5*tm)[..., None]*R(.9, 1., .95); kt = ((1-K_)*.95)[..., None]; Cc += (SIYAH-Cc)*kt; A_ = (al*a)[..., None]; f = F[Y0:Y1, X0:X1]; f += (Cc-f)*A_
        if E is not None: e = E[Y0:Y1, X0:X1]; e += (np.dstack([R4[..., 3]*np.clip(lam*1.2, 0, 1)*K_*tm, .5+.20*nx, .5+.20*ny])-e)*A_
    return F
Y.govde_px = govde_px
TON = dict(yesil=(1.34, 1.03, .78), mavi=(1.24, .95, .80)); BTON = dict(yesil=(1.24, 1.0, .86), mavi=(1.16, .94, .86))      # iki yılan aynı tür: camgöbeği pul, kızıl ibik; ikincisi bir ton koyu. BTON: başların tonu
# ---------- ibik: Goltzius'un kanadı, yelpaze gibi açılır
_I = None
def ibik(K, x, y, kam, boy, ac=1., yon=-math.pi/2, ayna=False, a=1., ton=None, sal=0., yay=None, bul=0.):
    """x,y: yelpazenin kökü (dünya); boy: en uzun dikenin boyu (dünya); ac: 0 kapalı .. 1 açık (1'i aşabilir); yon: ilk uzun dikenin açık durumdaki yönü (radyan, ekran); ayna: öteki yana açılır. yay: açık yelpazenin açısı (None: kanadın kendisi ~2 radyan)"""
    if ac <= .01 or a <= 0: return K
    p = parca('sH_ibik'); X, Y_, z = kam; z *= M.S; L = boy*z; F, E = K; cx, cy = (x-X)*z+M.W/2, (y-Y_)*z+M.H/2; R0 = 318.; q = L/R0; d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    k, Rr, Ek = d; ac = max(ac, .02); r = int(L*1.86*max(1., ac))+3; x0, y0, x1, y1 = max(0, int(cx)-r), max(0, int(cy)-r), min(M.W, int(cx)+r), min(M.H, int(cy)+r)
    if x1-x0 < 3 or y1-y0 < 3: return K
    s = -1. if ayna else 1.; yy, xx = np.mgrid[y0:y1, x0:x1].astype(f32); dx, dy = xx-cx, yy-cy; ph = np.arctan2(dy, dx); ph = (ph-yon)*s; ph = (ph+math.pi*1.25) % (2*math.pi)-math.pi*1.25; A0, A1 = -.70, 1.34; gen = (yay or (A1-A0))/(A1-A0); yel = max(.05, min(1.12, ac))*gen; f = ph/yel; ok = (f > -.25) & (f < A1-A0+.25); f_ = A0+f+sal*np.sin(np.clip(f, 0, 2)*3.)*.02; ge = np.clip(ac*1.35-.30*np.clip(f/2., 0, 1), .05, 1.10); ro = np.sqrt(dx*dx+dy*dy)/q/np.maximum(.42+.58*ge, .05); mx, my = (p.mil[0]-p.x0+ro*np.cos(f_))*k, (p.mil[1]-p.y0+ro*np.sin(f_))*k; mx[~ok] = -9; r_ = cv2.remap(Rr, mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(f32)/255; e = cv2.remap(Ek, mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(f32)/255
    if bul > 0: r_ = cv2.GaussianBlur(r_, (0, 0), bul*M.S)
    al = r_[..., 3:]*a; c = r_[..., :3]*a
    if ton is not None: c = c*np.asarray(ton, f32)
    g = F[y0:y1, x0:x1]; g *= 1-al; g += c; E[y0:y1, x0:x1] = E[y0:y1, x0:x1]*(1-al)+e*a*.6; return K
# ---------- başlar
EGIK = -.215                                          # gravürdeki baş yana yatık; düz durması için
def bas_on(K, x, y, kam, en, aci=0., agiz=0., dil=0., ton=None, a=1., t=0., bul=0., golge=0., don=0., ac=1., boy_ibik=3.45, ayna=False):
    """önden baş. x,y: kafanın ortası; en: boynun yarı genişliği"""
    sc = en/88.; r = aci+(EGIK if not ayna else -EGIK); s = -1 if ayna else 1; c, n = math.cos(aci), math.sin(aci); yer = lambda dx, dy: (x+(dx*c-dy*n)*en, y+(dx*n+dy*c)*en); k = dict(ton=ton, a=a, bul=bul); sx = 1-.14*abs(don)
    for q, w in ((-1, .06), (1, 0.)):
        u = kis(ac-w, 0., 1.2); ibik(K, *yer(q*.42, -.62), kam, en*boy_ibik*(.62+.38*min(1, u)), u, -math.pi/2+aci+q*(.02+.10*u), ayna=q < 0, a=a, ton=ton, sal=math.sin(t*3.1+q), bul=bul)
    yz = lambda ad, dx, dy, rr: koy(K, ad, *yer(dx, dy), kam, sc=sc*1.05*(.75+.25*min(1, ac)), rot=r+rr, ayna=ayna, **k)
    yz('sH_yuzgec_sol' , -1.05*s, .32, .30*s*(1-min(1, ac))+.05*math.sin(t*2.3)); yz('sH_yuzgec_sag', 1.06*s, .42, -.30*s*(1-min(1, ac))-.05*math.sin(t*2.3+1))
    ag = agiz; koy(K, 'sH_bas_on_cene', *yer(-.02*s, -.30+ag*1.30+.0), kam, sc=sc*(1-.05*ag), rot=r-.03*s, sx=sx*(1-.04*ag), ayna=ayna, golge=golge, **k)
    if dil > 0:                                       # çatal dil, öne ve aşağı sarkar, ucu kıvranır
        bx, by = yer(-.10*s, 1.35+.55*ag); X, Y_, z = kam; zz = z*M.S; q = np.linspace(0, 1, 26); lx = .30*np.sin(q*3.4-t*9.)*q*dil; ly = q*2.5*dil; P = np.stack([(bx-X+(lx*c-ly*n)*en)*zz+M.W/2, (by-Y_+(lx*n+ly*c)*en)*zz+M.H/2], 1); kk = en*zz*.30; F, E = K
        for g_, rk in ((1.34, SIYAH), (.94, R(.07, .05, .62)), (.30, R(.30, .34, .95))):
            Y.cizgi(F, E, P[:20], np.array([1., .95, .8, .62])*kk*g_, rk, a)
            for q2 in (-1, 1): e = P[19]; v = P[19]-P[15]; v = v/max(1e-6, np.hypot(*v)); w = np.array((-v[1], v[0]))*q2; b = np.stack([e+v*u*kk*2.6+w*(max(0., u)**1.5)*kk*1.5 for u in np.linspace(-.1, 1, 9)]); Y.cizgi(F, E, b, np.array([.60, .42, .15])*kk*g_, rk, a)
    koy(K, 'sH_bas_on', x+don*.12*en, y, kam, sc=sc, rot=r, sx=sx, ayna=ayna, golge=golge, **k); return K
def bas(K, x, y, kam, en, aci=0., agiz=0., dil=0., ayna=False, ton=None, a=1., t=0., bul=0., golge=0., ac=.85):
    """yandan baş. x,y: boynun bittiği yer; aci: başın baktığı yön. ayna True: sola bakar (yilan.py'nin anlamı)"""
    p = parca('sH_bas_yan'); sc = en/p.j['en']*1.12; k = dict(ton=ton, a=a, bul=bul); sag = not ayna; r = aci-p.j['yon'] if not sag else aci+p.j['yon']-math.pi*2; ez = 1 if ayna else -1       # gravür sola bakar; sağa bakan için yatay ayna
    c, n = math.cos(aci), math.sin(aci); yer = lambda b, u: (x+(b*c+u*n*ez*-1)*en, y+(b*n-u*c*ez*-1)*en) if ayna else (x+(b*c+u*n)*en, y+(b*n-u*c)*en); r = aci-p.j['yon'] if ayna else aci-(math.pi-p.j['yon'])
    yk = -1 if not ayna else 1; sy = (x+.35*en*c+yk*-.55*en*-n*-1, y+.35*en*n-.62*en*abs(c)); ibik(K, *yer2(x, y, aci, en, .15, .62, ayna), kam, en*3.0, ac, (aci-1.75 if not ayna else aci+1.75), ayna=not ayna, a=a, ton=ton, sal=math.sin(t*3.), yay=1.35, bul=bul)
    if dil > 0: koy(K, 'sH_dil', *yer2(x, y, aci, en, 2.35-(1-dil)*1.6, .52, ayna), kam, sc=sc, rot=r+.10*math.sin(t*16)*dil, ayna=sag, **k)
    koy(K, p, x, y, kam, sc=sc, rot=r, ayna=sag, golge=golge, **k); return K
def yer2(x, y, aci, en, b, u, ayna):
    """başın yerel ekseni: b ileri, u yukarı (sırt yanı)"""
    c, n = math.cos(aci), math.sin(aci); ux, uy = (n, -c) if not ayna else (-n, c); return x+(b*c+u*ux)*en, y+(b*n+u*uy)*en
Y.bas, Y.bas_on = bas, bas_on
yilan, yuzen, sarma, yol_uzerinde, yol_boyu, kabarti, su_izi = Y.yilan, Y.yuzen, Y.sarma, Y.yol_uzerinde, Y.yol_boyu, Y.kabarti, Y.su_izi
def boyun(K, P, kam, t, en, su_y=None, renk='yesil', ton=None, roll=-1.15, golge=.30, prof=None, **kw):
    """dikine boyun: P baştan suya noktalar; su_y verilirse altı suyun içinde"""
    P = np.asarray(P, np.float64); bat = None if su_y is None else P[:, 1]-su_y; return yilan(K, P, kam, t, en, bat=bat, renk=renk, bas_=False, ibik=0., ton=ton, golge=golge, roll=np.full(len(P), roll) if np.ndim(roll) == 0 else roll, prof=prof or (lambda u: np.interp(u, [0, .10, .45, 1], [.80, .78, 1., 1.12])), sirt=1, **kw)
# ---------- sudan dikilen boyun: enseden (başın ARKASINDAN) ince çıkar, kalınlaşarak suya iner
def ense_yolu(hx, hy, en, sx, sy, kip, sal=0.):
    """ekran noktaları, enseden suya. kip 'yan': (hx,hy) yandan başın boyun mili, baş sağa bakar; boyun arkaya, sola, S çizerek iner. 'on': (hx,hy) önden başın ortası; boyun tepenin ardından yükselir, kuğu gibi aşar, sağdan iner"""
    q = lambda a, b: (hx+a*en, hy+b*en)
    if kip == 'yan': return np.array([q(.25, -.02), q(-.95, -.10), q(-2.05+.10*sal, .75), q(-2.35+.22*sal, 2.2), ((hx-1.75*en)*.55+(sx-.35*en)*.45+.25*sal*en, hy+.66*(sy-hy)), (sx, sy), (sx+.3*en, sy+1.8*en)], np.float64)
    return np.array([q(.05, -.15), q(.50, -1.30), q(1.70+.05*sal, -1.72), q(2.75+.14*sal, -.72), q(2.80+.24*sal, 1.15), ((hx+2.2*en)*.45+(sx+.5*en)*.55+.25*sal*en, hy+.68*(sy-hy)), (sx, sy), (sx-.2*en, sy+1.8*en)], np.float64)
def dik(K, kip, hx, hy, en, sx, sy, kam, t, renk='yesil', aci=0., agiz=0., dil=0., ac=1., sal=0., bz=1., golge=.25, don=0., a=1.):
    """boyun + baş, tek yılan. en: baştaki yarı en (px); bz: başın büyütmesi"""
    P = ense_yolu(hx, hy, en*bz**.6, sx, sy, kip, sal); u_ = [0, .12, .45, 1]; e_ = [.94, .78, .94, 1.22] if kip == 'yan' else [.56, .66, .92, 1.22]
    boyun(K, P, kam, t, en*bz**.5, su_y=sy, renk=renk, roll=-.18 if kip == 'yan' else -.22, kuyruk=.99, golge=golge, prof=lambda u: np.interp(u, u_, e_))
    if kip == 'yan': c, n = math.cos(aci), math.sin(aci); koy(K, 'sH_yuzgec_sol', hx-.10*en*c, hy-.10*en*n+.42*en, kam, sc=en/88.*.95*(.7+.3*min(1, ac)), rot=aci-.55+.05*math.sin(t*2.6), ton=BTON[renk], a=a)      # ensedeki yüzgeç ek yerini örter
    if kip == 'yan': bas(K, hx, hy, kam, en*.92*bz, aci, agiz, dil, ton=BTON[renk], t=t, ac=ac, golge=golge*.5, a=a)
    else: bas_on(K, hx, hy, kam, en*1.02*bz, aci, agiz, dil, ton=BTON[renk], t=t, ac=ac, don=don, golge=golge*.5, a=a)
    return P
