"""Yılan: noktalardan geçen kıvrılan gövde (pul, altın sırt çizgisi, kan kırmızısı ibik) ve 162v baskısındaki yılan başının çizgisinden boyanmış baş.
Her şey dünya biriminde. Gövde her pikselde şerit koordinatından hesaplanır: her yakınlıkta keskindir. Isırma ve kan yok.

  yilan(K, P, kam, t, en=22)                      P: BAŞTAN kuyruğa noktalar (dünya birimi), en: gövdenin en kalın yerindeki yarı genişlik (dünya birimi)
  P, d = sarma((x0,y0),(x1,y1), r=60, tur=2.2)     bir figürün çevresine dolanan yol (alttan üste) ve derinlik (+ önde, - arkada)
  P, d = yol_uzerinde(YOL, h, L, derin)            YOL başlangıçtan hedefe; baş h uzaklığında, gövde L boyunda. h büyüdükçe yılan yol boyunca ilerler
  yilan(..., derin=d, hangi='arka'); koy(figür); yilan(..., derin=d, hangi='on')
  P, bat = yuzen(YOL, h, L, A=30, dalga=190, t=t)  su üstünde yüzüş: kıvrımlar suyun üstünde görünüp kaybolur
  yilan(K, P, kam, t, en, bat=bat)                 bat > 0 olan yer su altındadır; suya giriş çıkışta köpük ve halka çizilir
  bas(K, x, y, kam, en, aci, agiz, dil, ayna)      yalnız baş
  bas_on(K, x, y, kam, en, aci, agiz, dil)         önden bakan baş (iki göz, yelpaze ibik)
  yukselen(K, x, su_y, kam, t, en, yuk, agiz, dil)  sudan dikine yükselen boyun + önden baş; yuk 0..1.. (dünya birimi yükseklik = yuk*7*en)
  kabarti(K, x, y, kam, r, g, t)                   suyun altından bir şey geçiyor: dalga çizgileri tümsek olur (yuk'tan önce)
Öteki ayarlar: roll: gövdenin kendi ekseninde dönüşü (-1.3: karın bize dönük) · renk 'yesil'|'mavi', ton (BGR çarpanı: arkadaki parça için .7), golge, ibik (0..1.5), agiz 0..1, dil 0..1, sirt (+1/-1: sırtın yanı; None: baş yukarıda kalacak biçimde seçilir)."""
import os, math, functools, json, numpy as np, cv2
import motor as M
from motor import f32, S, koy, KLASOR
R = lambda *q: np.array(q, f32); SIYAH = R(.095, .080, .080); ALTIN0, ALTIN1, ALTIN2 = R(.13, .30, .46), R(.27, .54, .72), R(.50, .75, .88)
RENK = dict(yesil=(R(.115, .105, .035), R(.40, .43, .085), R(.62, .74, .27), R(.44, .60, .16)), mavi=(R(.17, .115, .04), R(.58, .47, .12), R(.80, .78, .34), R(.62, .62, .20)))      # derin, orta, ışık, pul ortası
KIZIL = (R(.045, .028, .20), R(.075, .050, .60), R(.16, .20, .90))
def lerp(a, b, u): return a+(b-a)*u
def sg(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def egri(P, n=40):
    """Catmull-Rom, eşit aralıklı örnek"""
    P = np.asarray(P, np.float64)
    if len(P) == 2: P = np.vstack([P[0], (P[0]+P[1])/2, P[1]])
    Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        u = np.linspace(0, 1, n, endpoint=i == len(Q)-3)[:, None]; a, b, c, d = Q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.vstack(o)
def uzunluk(P): return np.r_[0, np.cumsum(np.hypot(*np.diff(np.asarray(P, np.float64), axis=0).T))]
def esit(P, adim, *ek):
    """eşit aralıkla yeniden örnekle; ek diziler de birlikte"""
    L = uzunluk(P); n = max(4, int(L[-1]/adim)+1); s = np.linspace(0, L[-1], n); i = np.interp(s, L, np.arange(len(L))); f = lambda A: np.interp(i, np.arange(len(A)), A); return (np.stack([f(P[:, 0]), f(P[:, 1])], 1), s)+tuple(None if e is None else f(np.asarray(e, np.float64)) for e in ek)
def profil(u, kuyruk=.55):
    """0 baş, 1 kuyruk ucu: boyun ince, gövde kalın, kuyruk uzun incelir"""
    return np.interp(u, [0, .05, .16, .32, kuyruk, .78, .92, 1], [.70, .66, .84, 1., .96, .62, .28, .05])
# ---------------------------------------------------------------- pul dokusu: şerit koordinatından renk
_kar = {}
_KT = np.random.default_rng(12).random((64, 64)).astype(f32)
def _karma(i, j, t=0): return _KT[(i+t*7) & 63, (j+t*13) & 63]
def doku(sb, ph, wpx, nx, ny, renk, sirt, roll=0.):
    """sb: boy koordinatı (yarı genişlik birimi), ph: -pi/2..pi/2 (sırt yanı +), wpx: yarı genişlik px, nx,ny: yüzey dönüklüğü. -> renk (N,3), altın (N,)"""
    D, O, I, PO = RENK[renk]; nz = np.cos(ph); lam = np.clip(nx*-.50+ny*-.62+nz*.60, 0, 1.2); kenar = np.abs(np.sin(ph)); ph = ph+roll; ph = np.where(ph < -math.pi/2, -math.pi-ph, ph)
    # pul: eşkenar dörtgen örgü, uçları kuyruğa bakar
    a, b = sb/.46, ph/(math.pi/7.2); u, v = (a+b)/2, (a-b)/2; i, j = np.floor(u).astype(np.int64), np.floor(v).astype(np.int64); fu, fv = u-i, v-j; bn = np.minimum(fu, fv); uc = np.minimum(1-fu, 1-fv); g = (fu+fv)/2; px = .46*wpx; q = np.clip((px-2.6)/4.5, 0, 1); h = _karma(i, j)
    t = np.clip(.10+.98*lam-.34*kenar**5, 0, 1); T = np.where(t[:, None] < .5, lerp(D, O, (t*2)[:, None]), lerp(O, I, (t*2-1)[:, None])); T = T*(1+(.20*(h-.5)*q)[:, None])
    ic = q*sg(g, .25, .85)*(1-sg(uc, .0, .12)*0); T = lerp(T, PO*np.clip(.55+.75*lam, 0, 1.25)[:, None], (ic*.42)[:, None]); T = T*(1-(q*.50*(1-sg(bn, .03, .26)))[:, None])      # her pulun dibi gölge, ucu açık
    ciz = q*(1-sg(uc, .035+.35/np.maximum(px, 1), .10+1.0/np.maximum(px, 1))); T = lerp(T, SIYAH, (ciz*.88)[:, None]); G = np.zeros(len(sb))
    al = q*sg(lam, .44, .78)*sg(g, .38, .66)*(1-ciz)*(1-sg(np.abs(fu-fv), .16, .52))*(h > .10); T = lerp(T, lerp(ALTIN1, ALTIN2, np.clip(lam-.2, 0, 1)[:, None]), (al*.86)[:, None]); G = np.maximum(G, al*.9)
    # karın: enine plakalar, açık lavanta
    kr = 1-sg(ph, -.98, -.84); kp = sb/.62; kf = kp-np.floor(kp); K_ = lerp(R(.42, .385, .395), R(.90, .885, .885), np.clip(.34+.95*lam, 0, 1)[:, None])*(1-(.30*kf)[:, None]); kc = np.clip((.62*wpx-2.2)/4, 0, 1)*(1-sg(np.minimum(kf, 1-kf), .03, .13)); K_ = lerp(K_, SIYAH, (kc*.9)[:, None]); T = lerp(T, K_, kr[:, None]); G = G*(1-kr)
    ks = np.exp(-((ph+.90)/.055)**2); T = lerp(T, SIYAH, (ks*.8*np.clip(wpx/9, 0, 1))[:, None])
    # altın sırt çizgisi ve iki yanında altın tane dizisi
    kal = np.maximum(.085, .8/np.maximum(wpx, 1)); d = np.abs(ph-.56); T = lerp(T, SIYAH, ((1-sg(d, kal*1.5, kal*2.3))*.85)[:, None]); s = 1-sg(d, kal*.75, kal*1.15); T = lerp(T, lerp(ALTIN0, ALTIN2, np.clip(.15+1.05*lam, 0, 1)[:, None]), s[:, None]); G = np.maximum(G, s)
    for k in (.56-.27, .56+.27):
        tn = sb/.46-np.round(sb/.46); r = np.hypot(tn*.46, (ph-k)*.9); n = (1-sg(r, .060, .100))*q; T = lerp(T, ALTIN2*np.clip(.45+.7*lam, 0, 1.1)[:, None], (n*.95)[:, None]); G = np.maximum(G, n)
    return T, G, lam
def govde_px(F, E, P, w, sirt=1, renk='yesil', a=1., golge=0., sira=None, goster=None, ton=None, sbas=0., gx=5., gy=8., su=None, roll=None):
    """Tuvale çizim (px). P: (n,2) eşit aralıklı orta çizgi (en çok 1 px adım), w: yarı genişlik px (n), goster: (n) 0..1 görünürlük, sira: (n) derinlik (küçük önce çizilir), su: (n) su çizgisinin orta çizgiden aşağı uzaklığı px"""
    H, W = F.shape[:2]; n = len(P); st = np.hypot(*(P[1]-P[0])) if n > 1 else 1.; T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(T[:, 0], T[:, 1]), 1e-6)[:, None]; s = np.arange(n)*st; sb = (sbas+np.cumsum(st/np.maximum(w, .25*w.max()+1e-3))).astype(f32); PF, TF = P.astype(f32), T.astype(f32); w = w.astype(f32); wm = float(w.max()); par = max(int(max(56., 2.0*wm)/st), 8); C = [(k, min(n, k+par)) for k in range(0, n, par)]
    C = C[::-1] if sira is None else sorted(C, key=lambda c: float(np.mean(sira[c[0]:c[1]])))
    for k0, k1 in C:
        if goster is not None and goster[k0:k1].max() <= .003: continue
        m = int(1.6*wm/st)+3; e0, e1 = max(0, k0-m), min(n, k1+m); Q = P[e0:e1]; pay = int(wm+3+(golge > 0)*(gy+3*wm*.30)); x0, y0 = int(math.floor(P[k0:k1, 0].min()))-pay, int(math.floor(P[k0:k1, 1].min()))-pay; x1, y1 = int(P[k0:k1, 0].max())+pay+2, int(P[k0:k1, 1].max())+pay+2; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if X1-X0 < 2 or Y1-Y0 < 2: continue
        zx, zy = X0-pay, Y0-pay; zw, zh = X1-X0+2*pay, Y1-Y0+2*pay; z = np.full((zh, zw), 255, np.uint8); qi = np.round(Q-(zx, zy)).astype(int); o = (qi[:, 0] >= 0) & (qi[:, 1] >= 0) & (qi[:, 0] < zw) & (qi[:, 1] < zh); ix = np.arange(e0, e1)[o]; qi = qi[o]
        if not len(qi): continue
        z[qi[:, 1], qi[:, 0]] = 0; _, lab = cv2.distanceTransformWithLabels(z, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); lut = np.zeros(lab.max()+1, np.int64); lut[lab[qi[:, 1], qi[:, 0]]] = ix; I = lut[lab[pay:pay+Y1-Y0, pay:pay+X1-X0]]; yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(f32); dx, dy = xx-PF[I, 0], yy-PF[I, 1]; tx, ty = TF[I, 0], TF[I, 1]; ds = dx*tx+dy*ty; v = -dx*ty+dy*tx; ww = w[I]; al = np.clip(ww-np.abs(v)+.5, 0, 1); uc = ((I <= 3) & (ds < -1.6)) | ((I >= n-4) & (ds > 1.6)); al[uc] = 0
        icte = (I >= k0-1) & (I < k1+1)
        if su is not None: al = al*np.clip(su[I]+.30*ww*np.sqrt(np.clip(1-(v/np.maximum(ww, 1))**2, 0, 1))-dy+.5, 0, 1)
        if goster is not None: al = al*goster[I]
        if golge > 0:
            q = cv2.GaussianBlur((al*icte).astype(f32), (0, 0), max(1., wm*.26)); q = cv2.warpAffine(q, np.array([[1, 0, gx], [0, 1, gy]], f32), (X1-X0, Y1-Y0)); q = q*(1-np.clip(al*1.0, 0, 1).astype(f32)); F[Y0:Y1, X0:X1] *= 1-q[..., None]*golge*a
        al = al*icte; my, mx = np.where(al > .003)
        if not len(my): continue
        i = I[my, mx]; vv = v[my, mx]; wi = np.maximum(ww[my, mx], .6); r = np.clip(vv/wi, -1, 1); ph = np.arcsin(r*.992)*sirt; nx, ny = -TF[i, 1]*r, TF[i, 0]*r; sbb = sb[i]+ds[my, mx]/np.maximum(w[i], .25*wm+1e-3); rk, G, lam = doku(sbb, ph, wi, nx, ny, renk, sirt, 0. if roll is None else roll[i]); kt = 1-sg((1-np.abs(r))*wi, .55+.045*wi, 1.2+.085*wi); rk = lerp(rk, SIYAH, (kt*.95)[:, None]); G = G*(1-kt)
        if ton is not None: rk = rk*np.asarray(ton); G = G*float(np.mean(ton))
        A = (al[my, mx]*a)[:, None].astype(f32); yy_, xx_ = my+Y0, mx+X0; F[yy_, xx_] = F[yy_, xx_]*(1-A)+rk.astype(f32)*A
        if E is not None: E[yy_, xx_] = E[yy_, xx_]*(1-A)+np.stack([G, .5+.20*nx, .5+.20*ny], 1).astype(f32)*A
    return F
def ibik_px(F, E, P, w, sirt, n=11, boy=1.6, a=1., goster=None, t=0., tohum=0, son=.20, ton=None):
    """boyundan geriye doğru küçülen kızıl alevler (gövdeden önce çizilir)"""
    N = len(P); r = np.random.default_rng(tohum); T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(T[:, 0], T[:, 1]), 1e-6)[:, None]; nn = np.stack([-T[:, 1], T[:, 0]], 1)*sirt; L = N*son; ks = np.linspace(.0, 1, n)
    for k in range(n-1, -1, -1):
        i = int(ks[k]*L); wi = w[min(i, N-1)]; h = boy*wi*(1.10-.72*ks[k])*r.uniform(.80, 1.15); al = a*(1. if goster is None else float(goster[min(i, N-1)]))
        if al <= .01 or h < 1: continue
        g = wi*.80; c = P[min(i, N-1)]+nn[min(i, N-1)]*wi*.55; td, nd = T[min(i, N-1)], nn[min(i, N-1)]; sal = .16*math.sin(t*5.2+k*.85)+.08*math.sin(t*9.1+k*1.9); pt = lambda u, v: c+td*(u*g)+nd*(v*h); uc = (1.55+sal, 1.0); X = egri([pt(-.75, 0), pt(-.35, .42), pt(.45+sal*.5, .80), pt(*uc)], 10); Y = egri([pt(*uc), pt(.95+sal*.4, .52), pt(.80, .22), pt(.85, 0)], 10); Pg = np.vstack([X, Y]); poly(F, E, Pg, SIYAH, al, max(.9, wi*.055)); poly(F, E, Pg, KIZIL[1] if ton is None else KIZIL[1]*np.asarray(ton, f32), al); O = np.vstack([egri([pt(-.40, .02), pt(-.05, .40), pt(.65+sal*.5, .74), pt(1.35+sal, .95)], 10), egri([pt(1.35+sal, .95), pt(.70, .48), pt(.35, .05)], 8)]); poly(F, E, O, KIZIL[2] if ton is None else KIZIL[2]*np.asarray(ton, f32), al*.85)
        if wi > 5: cz = egri([pt(-.66, .06), pt(-.25, .44), pt(.52+sal*.5, .84), pt(1.46+sal, .99)], 10); cizgi(F, E, cz, max(.8, wi*.055), ALTIN1, al*.95, 1.)
def poly(F, E, P, renk, a=1., sis=0., altin=0.):
    H, W = F.shape[:2]; P = np.asarray(P, np.float64); p = int(sis+4); x0, y0, x1, y1 = max(0, int(P[:, 0].min())-p), max(0, int(P[:, 1].min())-p), min(W, int(P[:, 0].max())+p), min(H, int(P[:, 1].max())+p)
    if x1-x0 < 1 or y1-y0 < 1: return
    m = np.zeros((y1-y0, x1-x0), np.uint8); q = np.round((P-(x0, y0))*16).astype(np.int32); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4)
    if sis > 0: cv2.polylines(m, [q], True, 255, max(1, int(round(sis*2))), cv2.LINE_AA, 4)
    al = m.astype(f32)[..., None]*f32(a/255); f = F[y0:y1, x0:x1]; f *= 1-al; f += al*np.asarray(renk, f32)
    if E is not None: e = E[y0:y1, x0:x1]; e *= 1-al; e += al*np.array((altin, .5, .5), f32)
def cizgi(F, E, P, en, renk, a=1., altin=0.):
    P = np.asarray(P, np.float64); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; n = len(P); s = np.linspace(0, 1, n); en = np.interp(s, np.linspace(0, 1, len(en)), en) if np.ndim(en) else np.full(n, en); k = en*np.clip(.25+3*np.minimum(s, 1-s), 0, 1); nn = np.stack([-d[:, 1], d[:, 0]], 1)*(k/2)[:, None]; poly(F, E, np.vstack([P+nn, (P-nn)[::-1]]), renk, a, 0., altin)
# ---------------------------------------------------------------- baş: 162v'deki yılan başının çizgisi (birim: boynun yarı genişliği)
BK = 130; BX, BY, BW, BH = 2.6, 3.4, 7.8, 6.6      # px/birim, sol ve üst pay, en, boy
UST = [(-.42, -.60), (-.18, -.98), (.12, -1.06), (.50, -1.14), (1.04, -1.06), (1.60, -.82), (2.10, -.72), (2.70, -.72), (3.25, -.66), (3.80, -.50), (4.20, -.20), (4.36, .10), (4.24, .36), (3.95, .46), (3.36, .47), (2.80, .42), (2.20, .40), (1.62, .56), (1.20, .74), (.70, .95), (.22, 1.02), (-.14, .92), (-.38, .55), (-.48, 0.)]
CENE = [(.55, .55), (1.30, .52), (1.80, .42), (2.40, .40), (3.00, .46), (3.62, .50), (3.86, .60), (3.78, .78), (3.30, .90), (2.60, 1.04), (1.90, 1.12), (1.25, 1.14), (.60, 1.04), (.30, .92), (.35, .70)]
def _tuval(): return np.zeros((int(BH*BK), int(BW*BK), 3), f32)+SIYAH, np.zeros((int(BH*BK), int(BW*BK)), f32)
def _T(P): return (np.asarray(P, np.float64)+(BX, BY))*BK
def _maske(P, sis=0.):
    m = np.zeros((int(BH*BK), int(BW*BK)), np.uint8); q = np.round(P*16).astype(np.int32); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4)
    if sis: cv2.polylines(m, [q], True, 255, int(sis*2), cv2.LINE_AA, 4)
    return m.astype(f32)/255
def _pullu(m, Pk, renk='yesil', yon=0., isik=(-.35, -.80), kucuk=.17, altin=.9):
    """kapalı biçimi yuvarlak gövde gibi ışıklandırır, küçük pulla örer"""
    D, O, I, PO = RENK[renk]; h, w = m.shape; ic = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/BK; H_ = np.sqrt(np.clip(ic*1.35, 0, .85)); H_ = cv2.GaussianBlur(H_.astype(f32), (0, 0), BK*.07); gx, gy = cv2.Sobel(H_, cv2.CV_32F, 1, 0, ksize=5)*BK/128., cv2.Sobel(H_, cv2.CV_32F, 0, 1, ksize=5)*BK/128.; nz = 1/np.sqrt(1+gx*gx+gy*gy); lam = np.clip((-gx*isik[0]-gy*isik[1])*nz*.72+nz*.52, 0, 1.1)
    yy, xx = np.mgrid[0:h, 0:w].astype(f32); x, y = xx/BK-BX, yy/BK-BY; c, n = math.cos(yon), math.sin(yon); a, b = (x*c+y*n)/kucuk, (-x*n+y*c)/(kucuk*.72); u, v = (a+b)/2, (a-b)/2; i, j = np.floor(u).astype(np.int64), np.floor(v).astype(np.int64); fu, fv = u-i, v-j; uc = np.minimum(1-fu, 1-fv); bn = np.minimum(fu, fv); g = (fu+fv)/2; hh = _karma(i, j, 3)
    t = np.clip(.06+1.02*lam, 0, 1)[..., None]; T = np.where(t < .5, lerp(D, O, t*2), lerp(O, I, t*2-1))*(1+.20*(hh-.5))[..., None]; T = T*(1-.42*(1-sg(bn, .03, .28)))[..., None]; T = lerp(T, PO*np.clip(.55+.8*lam, 0, 1.3)[..., None], (sg(g, .3, .9)*.35)[..., None]); T = lerp(T, SIYAH, ((1-sg(uc, .05, .15))*.80)[..., None]); al = sg(lam, .52, .84)*sg(g, .45, .72)*(1-sg(np.abs(fu-fv), .10, .42))*(hh > .10)*altin; return lerp(T, lerp(ALTIN1, ALTIN2, np.clip(lam-.1, 0, 1)[..., None]), (al*.90)[..., None]), lam
def _bas_uret(renk='yesil'):
    """üç kesik: ust (kafa ve ibik), cene, dil. parca/y_yilan_ust.png ..."""
    A = _T(egri(UST+[UST[0]], 14)); B = _T(egri(CENE+[CENE[0]], 14)); C = lambda F, P, en, r=SIYAH, a=1.: cizgi(F, None, _T(egri(P, 16)), np.asarray(en)*BK, r, a)
    # ---- çene
    F, _ = _tuval(); m = _maske(B); al = _maske(B, .055*BK); T, lam = _pullu(m, B, renk, .06, (-.2, .5), .16, .5); F = F*(1-m[..., None])+T*m[..., None]
    ag = _T(egri([(.62, .62), (1.40, .55), (2.20, .47), (3.00, .52), (3.70, .55), (3.55, .64), (2.80, .68), (2.0, .72), (1.2, .80), (.7, .80)], 12)); poly(F, None, ag, R(.10, .06, .34), 1., .015*BK); poly(F, None, _T(egri([(1.3, .64), (2.2, .54), (3.1, .57), (2.6, .64), (1.8, .70)], 12)), R(.24, .20, .60), .85)
    for x, q in zip(np.linspace(1.75, 3.55, 9), (.13, .11, .12, .10, .12, .11, .13, .15, .19)): poly(F, None, _T([(x-.055, .60), (x+.055, .60), (x+.01, .60-q)]), R(.90, .90, .92), 1., 1.)
    C(F, [(.75, .80), (1.6, .76), (2.6, .70), (3.4, .66), (3.80, .62)], .10, R(.58, .62, .40), .9); C(F, [(.75, .87), (1.6, .82), (2.6, .765), (3.4, .72), (3.82, .67)], .035); C(F, [(1.0, 1.0), (1.8, .985), (2.7, .92), (3.4, .82)], .040, ALTIN1, .95); m2 = np.maximum(al, _maske(ag))
    for x in np.linspace(1.75, 3.55, 9): pass
    _yaz('y_yilan_cene', F, np.maximum(al, _maske(_T([(1.7, .62), (3.65, .62), (3.62, .40), (1.7, .44)]))*0))
    # ---- dil
    F, _ = _tuval(); d = egri([(1.4, .60), (2.6, .52), (3.8, .58), (4.5, .42)], 14); dl = np.vstack([d]); al = np.zeros(F.shape[:2], f32); F[:] = R(.12, .07, .52); G = np.zeros((*F.shape[:2], 3), f32); cizgi(G, None, _T(d), np.array([.17, .15, .10, .07])*BK, (1, 1, 1)); cizgi(G, None, _T(egri([(4.30, .47), (4.70, .30), (4.98, .30)], 10)), .055*BK, (1, 1, 1)); cizgi(G, None, _T(egri([(4.30, .47), (4.75, .47), (5.02, .60)], 10)), .055*BK, (1, 1, 1)); al = G[..., 0]; k = cv2.erode(al, np.ones((7, 7), np.uint8)); F = F*k[..., None]+R(.05, .03, .16)*(1-k[..., None]); _yaz('y_yilan_dil', F, al)
    # ---- üst: ibik, kafa
    F, _ = _tuval(); al = np.zeros(F.shape[:2], f32); r = np.random.default_rng(4); K = [(1.46, -.84, .95, .60), (1.10, -.96, 1.30, .68), (.70, -1.03, 1.62, .76), (.26, -1.02, 1.80, .80), (-.16, -.90, 1.76, .80)]
    for k, (x, y, h, g) in enumerate(K):
        eg = .95+.10*k; p = lambda u, v: (x-u*g*.9, y-v*h); X = np.vstack([egri([p(-.55, -.12), p(-.30, .42), p(.45*eg, .84), p(1.25*eg, 1.02)], 14), egri([p(1.25*eg, 1.02), p(.72, .56), p(.55, .20), p(.62, -.25)], 14)]); Q = _T(X); poly(F, None, Q, SIYAH, 1., .05*BK); al = np.maximum(al, _maske(Q, .05*BK)); poly(F, None, Q, KIZIL[0]); poly(F, None, _T(np.vstack([egri([p(-.50, -.1), p(-.26, .40), p(.46*eg, .81), p(1.18*eg, .98)], 14), egri([p(1.18*eg, .98), p(.60, .50), p(.30, .05)], 12)])), KIZIL[1]); poly(F, None, _T(np.vstack([egri([p(-.42, .02), p(-.18, .42), p(.45*eg, .76), p(1.05*eg, .93)], 14), egri([p(1.05*eg, .93), p(.36, .52), p(-.05, .05)], 12)])), KIZIL[2], .75); C(F, [p(-.46, .02), p(-.24, .40), p(.46*eg, .80), p(1.18*eg, .985)], .045, ALTIN1, 1.)
        for q in (.18, .42): C(F, [p(q, .08), p(q+.12, .34), p(q+.42*eg, .62)], .028, KIZIL[0], .9)
    m = _maske(A); al = np.maximum(al, _maske(A, .055*BK)); T, lam = _pullu(m, A, renk, .10, (-.40, -.85), .20, .95); poly(F, None, A, SIYAH, 1., .055*BK); F = F*(1-m[..., None])+T*m[..., None]
    # burun sırtı düz ve altın çizgili, dudak açık
    yz = cv2.GaussianBlur(_maske(_T(egri([(1.75, -.40), (2.3, -.56), (3.0, -.52), (3.7, -.36), (4.12, -.06), (4.1, .14), (3.4, .16), (2.5, .10), (1.9, .06)], 12))), (0, 0), BK*.10)*m; tt = np.clip(.12+1.0*lam, 0, 1)[..., None]; Dd, Oo, Ii, _p = RENK[renk]; sade = np.where(tt < .5, lerp(Dd, Oo, tt*2), lerp(Oo, Ii, tt*2-1)); F = lerp(F, sade, yz[..., None]*.92)
    for k in range(9): x = 2.05+k*.215; C(F, [(x, -.60+.012*k*k*.55), (x+.10, -.42+.012*k*k*.55), (x+.12, -.27+.010*k*k*.5)], .034, ALTIN2, .9)
    C(F, [(1.72, -.70), (2.2, -.645), (2.75, -.645), (3.25, -.585), (3.75, -.435), (4.10, -.17)], .050, ALTIN2, 1.); C(F, [(4.22, .24), (3.92, .34), (3.36, .355), (2.80, .305), (2.20, .285), (1.62, .44), (1.22, .61)], .13, R(.60, .64, .42), .92); C(F, [(4.20, .16), (3.90, .255), (3.36, .275), (2.80, .222), (2.20, .20), (1.60, .355), (1.20, .53)], .034); C(F, [(4.25, .36), (3.95, .45), (3.36, .46), (2.80, .41), (2.20, .39), (1.62, .55), (1.20, .73)], .05)
    for x, q in ((3.92, .30), (3.62, .14), (3.36, .12), (3.10, .11), (2.84, .12), (2.58, .11), (2.32, .12)): y = float(np.interp(x, [2.2, 2.8, 3.36, 3.95], [.40, .42, .47, .46])); P = _T([(x-.065, y-.03), (x+.065, y-.03), (x-.02, y+q)]); poly(F, None, P, SIYAH, 1., .02*BK); al = np.maximum(al, _maske(P, .02*BK)); poly(F, None, P, R(.91, .91, .93))
    b = _T(egri([(3.80, -.24), (3.98, -.16), (3.96, -.02), (3.82, -.06), (3.74, -.16), (3.80, -.24)], 10)); poly(F, None, b, SIYAH*.6); C(F, [(3.66, -.20), (3.78, -.33), (3.98, -.27)], .045, ALTIN2, 1.)
    # yanak yüzgeci (baskıdaki ağız ardı çizgileri)
    for q, (x, y) in enumerate(((.95, .30), (.72, .42), (.50, .50))): C(F, [(x+.16, y-.30), (x-.10, y-.02), (x-.05, y+.34)], .055); C(F, [(x+.11, y-.29), (x-.155, y-.02), (x-.105, y+.33)], .038, ALTIN1, .95)
    # göz: altın halka, kehribar, dik göz bebeği
    ex, ey = 1.34, -.30; e = lambda rx, ry, dx=0., dy=0., rt=-.12: _T(np.stack([ex+dx+rx*np.cos(q_)*math.cos(rt)-ry*np.sin(q_)*math.sin(rt), ey+dy+rx*np.cos(q_)*math.sin(rt)+ry*np.sin(q_)*math.cos(rt)], 1)); q_ = np.linspace(0, 2*np.pi, 50); poly(F, None, e(.46, .37), SIYAH, .95); poly(F, None, e(.40, .31), ALTIN1); poly(F, None, e(.345, .265), SIYAH); poly(F, None, e(.325, .245), R(.10, .52, .86)); poly(F, None, e(.24, .13, 0, .08), R(.32, .82, .97), .8); poly(F, None, e(.085, .225), SIYAH*.6); poly(F, None, e(.055, .05, -.11, -.10), R(.96, .97, .98)); C(F, [(.86, -.28), (1.10, -.60), (1.45, -.66), (1.80, -.44)], .12); C(F, [(.84, -.36), (1.10, -.70), (1.47, -.755), (1.86, -.50)], .052, ALTIN2, 1.); C(F, [(.98, -.10), (1.30, .06), (1.68, -.04)], .045, SIYAH, .9)
    _yaz('y_yilan_ust', F, al)
def _on_uret(renk='yesil'):
    """önden baş: y_yilan_on_ust (kafa, ibik), y_yilan_on_cene (alt çene, ağız içi). Birim: boynun yarı genişliği; mil boynun tepesi"""
    C = lambda F, P, en, r=SIYAH, a=1.: cizgi(F, None, _T(egri(P, 16)), np.asarray(en)*BK, r, a); ay = lambda P: [(-x, y) for x, y in P][::-1]; iki = lambda P: P+ay(P)
    # ---- alt çene ve ağız içi
    F, _ = _tuval(); sag = [(0, 1.62), (.42, 1.56), (.74, 1.30), (.96, .95), (1.06, .52), (1.02, .02), (.60, -.14), (0, -.18)]; B = _T(egri(iki(sag)[:-1]+[sag[0]], 12)); m = _maske(B); al = _maske(B, .055*BK); T, lam = _pullu(m, B, renk, 0., (-.2, .5), .16, .5); F = F*(1-m[..., None])+T*m[..., None]; ic = [(0, 1.30), (.36, 1.24), (.62, 1.04), (.78, .70), (.80, .20), (.45, -.04), (0, -.06)]; poly(F, None, _T(egri(iki(ic)[:-1]+[ic[0]], 12)), R(.075, .045, .22), 1., .03*BK); poly(F, None, _T(egri(iki([(0, 1.24), (.26, 1.17), (.42, .98), (.24, .78), (0, .74)])[:-1]+[(0, 1.24)], 12)), R(.22, .17, .62), .9); C(F, [(0, .80), (.01, 1.0), (0, 1.18)], .04, R(.10, .06, .36), .9)
    for x in (-.60, -.42, -.24, .24, .42, .60): y = 1.27-.42*abs(x)**1.6; P = _T([(x-.055, y), (x+.055, y), (x*.97, y-(.24 if abs(x) > .5 else .15))]); poly(F, None, P, SIYAH, 1., .018*BK); poly(F, None, P, R(.90, .90, .92))
    C(F, [(-.86, .80), (-.70, 1.12), (-.38, 1.36), (0, 1.43), (.38, 1.36), (.70, 1.12), (.86, .80)], .10, R(.58, .62, .40), .85); C(F, [(-.90, .84), (-.74, 1.17), (-.40, 1.42), (0, 1.49), (.40, 1.42), (.74, 1.17), (.90, .84)], .035); _yaz('y_yilan_on_cene', F, al)
    # ---- ibik yelpazesi ve kafa
    F, _ = _tuval(); al = np.zeros(F.shape[:2], f32)
    for k in (0, 8, 1, 7, 2, 6, 3, 5, 4):
        an = math.radians(-90+(k-4)*21.5); h = (1.55, 1.95, 2.25, 2.42, 2.50, 2.42, 2.25, 1.95, 1.55)[k]; g = .33; cx, cy = .55*math.cos(an)*1.5, -.42+.55*math.sin(an); u, v = np.array((math.cos(an), math.sin(an))), np.array((-math.sin(an), math.cos(an))); eg = .24*(k-4)/4.; p = lambda q, w: tuple(np.array((cx, cy))+v*(q*g+eg*w*w*1.4)+u*(w*h*.78)); X = np.vstack([egri([p(-1, -.1), p(-.95, .42), p(-.38, .82), p(.10, 1.05)], 14), egri([p(.10, 1.05), p(.52, .78), p(.95, .40), p(1, -.1)], 14)]); Q = _T(X); poly(F, None, Q, SIYAH, 1., .05*BK); al = np.maximum(al, _maske(Q, .05*BK)); poly(F, None, Q, KIZIL[0]); poly(F, None, _T(np.vstack([egri([p(-.86, -.05), p(-.82, .42), p(-.32, .78), p(.10, .99)], 14), egri([p(.10, .99), p(.34, .74), p(.52, .38), p(.55, 0)], 12)])), KIZIL[1]); poly(F, None, _T(np.vstack([egri([p(-.70, .02), p(-.62, .42), p(-.22, .72), p(.08, .90)], 14), egri([p(.08, .90), p(.06, .62), p(-.02, .30), p(-.10, .02)], 12)])), KIZIL[2], .75); C(F, [p(-.90, .02), p(-.86, .42), p(-.34, .80), p(.10, 1.02)], .042, ALTIN1); C(F, [p(.0, .10), p(.02, .45), p(.06, .80)], .032, KIZIL[0], .9); C(F, [p(.45, .12), p(.40, .42), p(.20, .70)], .026, KIZIL[0], .8)
    sag = [(0, -1.02), (.40, -1.00), (.78, -.82), (1.08, -.46), (1.24, -.04), (1.20, .32), (1.02, .60), (.80, .80), (.52, .93), (.24, .99), (0, 1.0)]; A = _T(egri(iki(sag)[:-1]+[sag[0]], 12)); m = _maske(A); al = np.maximum(al, _maske(A, .055*BK)); T1, lam = _pullu(m, A, renk, .55, (-.35, -.80), .20, .95); T2, _l = _pullu(m, A, renk, -.55+math.pi, (-.35, -.80), .20, .95); yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]].astype(f32); u = sg(xx/BK-BX, -.05, .05)[..., None]; T = T1*u+T2*(1-u); poly(F, None, A, SIYAH, 1., .055*BK); F = F*(1-m[..., None])+T*m[..., None]
    # burun: düz ve parlak
    br = [(0, -.42), (.20, -.36), (.30, -.05), (.44, .26), (.60, .52), (.56, .74), (.30, .84), (0, .86)]; yz = cv2.GaussianBlur(_maske(_T(egri(iki(br)[:-1]+[br[0]], 12))), (0, 0), BK*.07)*m; tt = np.clip(.16+1.0*lam+.28*np.exp(-((xx/BK-BX+.10)/.16)**2), 0, 1)[..., None]; Dd, Oo, Ii, _p = RENK[renk]; sade = np.where(tt < .5, lerp(Dd, Oo, tt*2), lerp(Oo, Ii, tt*2-1)); F = lerp(F, sade, yz[..., None]*.94)
    for s in (-1, 1):
        q = lambda P: [(x*s, y) for x, y in P]
        C(F, q([(.16, -.40), (.24, -.08), (.40, .24), (.57, .50)]), .040, ALTIN2, 1.); C(F, q([(.62, .60), (.50, .74), (.28, .82), (0, .84)]), .030, SIYAH, .8)
        for k in range(6): y = -.24+k*.135; C(F, q([(.05, y+.03), (.13+.012*k, y), (.21+.035*k, y+.05)]), .026, ALTIN2, .85)
        b = _T(egri(q([(.20, .52), (.30, .44), (.38, .52), (.34, .64), (.24, .64), (.20, .52)]), 10)); poly(F, None, b, SIYAH*.6); C(F, q([(.16, .50), (.29, .38), (.43, .50)]), .042, ALTIN2)
        # göz: içe eğik
        ex, ey, rt = .68*s, -.22, .42*s; q_ = np.linspace(0, 2*np.pi, 50); e = lambda rx, ry, dx=0., dy=0.: _T(np.stack([ex+dx+rx*np.cos(q_)*math.cos(rt)*1.-ry*np.sin(q_)*math.sin(rt)*-1.*-1., ey+dy+rx*np.cos(q_)*math.sin(rt)*-1.+ry*np.sin(q_)*math.cos(rt)], 1)); poly(F, None, e(.37, .275), SIYAH, .95); poly(F, None, e(.325, .23), ALTIN1); poly(F, None, e(.285, .195), SIYAH); poly(F, None, e(.268, .178), R(.10, .52, .86)); poly(F, None, e(.20, .095, 0, .055), R(.32, .82, .97), .8); poly(F, None, _T(np.stack([ex-.03*s+.052*np.cos(q_), ey+.172*np.sin(q_)], 1)), SIYAH*.6); poly(F, None, _T(np.stack([ex-.11+.045*np.cos(q_), ey-.07+.04*np.sin(q_)], 1)), R(.96, .97, .98))
        C(F, q([(.22, .02), (.48, -.26), (.80, -.52), (1.06, -.50)]), .14); C(F, q([(.20, -.06), (.46, -.36), (.80, -.63), (1.10, -.58)]), .055, ALTIN2); C(F, q([(.40, .06), (.66, .10), (.98, -.06)]), .045, SIYAH, .9)
        for k, (x, y) in enumerate(((.96, .14), (.82, .30), (.68, .44))): C(F, q([(x+.20, y-.10), (x+.02, y+.02), (x-.02, y+.22)]), .050); C(F, q([(x+.18, y-.115), (x+.0, y+.005), (x-.04, y+.21)]), .032, ALTIN1, .95)
    # alın: altın sırt çizgisinin ucu ve tane dizisi; dudak ve dişler
    C(F, [(0, -1.00), (.005, -.72), (0, -.42)], .075, ALTIN2); 
    for k in range(4):
        for s in (-1, 1): poly(F, None, _T(elips(s*(.15+.02*k), -.92+k*.15, .036, .036, 14)), ALTIN2)
    C(F, [(-1.06, .54), (-.80, .74), (-.50, .87), (0, .94), (.50, .87), (.80, .74), (1.06, .54)], .115, R(.60, .64, .42), .92); C(F, [(-1.06, .48), (-.80, .675), (-.50, .80), (0, .87), (.50, .80), (.80, .675), (1.06, .48)], .032); C(F, [(-1.08, .60), (-.82, .81), (-.52, .94), (0, 1.0), (.52, .94), (.82, .81), (1.08, .60)], .05)
    for x, h in ((-.46, .34), (.46, .34), (-.70, .15), (.70, .15), (-.24, .15), (.24, .15), (0., .12)): y = .985-.20*abs(x)**1.7; P = _T([(x-.07, y-.03), (x+.07, y-.03), (x*.94, y+h)]); poly(F, None, P, SIYAH, 1., .02*BK); al = np.maximum(al, _maske(P, .02*BK)); poly(F, None, P, R(.91, .91, .93))
    _yaz('y_yilan_on_ust', F, al)
def _yaz(ad, F, al):
    os.makedirs(KLASOR, exist_ok=True); cv2.imwrite(f'{KLASOR}/{ad}.png', np.dstack([np.clip(F*255+.5, 0, 255), np.clip(al, 0, 1)*255]).astype(np.uint8)); json.dump(dict(olcek=BK/10, x0=-BX*10, y0=-BY*10, mil=[0., 0.], kaynak='162v, yılan başı (1x 176..228, 628..660) çizgisinden'), open(f'{KLASOR}/{ad}.json', 'w'))
def bas(K, x, y, kam, en, aci=0., agiz=0., dil=0., ayna=False, ton=None, a=1., t=0., bul=0., golge=0.):
    """x,y: boynun başa bağlandığı yer; en: boynun yarı genişliği (dünya birimi); aci: başın baktığı yön (radyan, 0 sağa). ayna: sola bakarken ibik yukarıda kalsın"""
    sc = en/10.; sy = -1. if ayna else 1.; ac = agiz*.42; s = -1 if ayna else 1; c, n = math.cos(aci), math.sin(aci); mx, my = .75*en, .62*en*s; hx, hy = x+mx*c-my*n, y+mx*n+my*c      # çene menteşesi
    k = dict(ton=ton, a=a, bul=bul); cp = M.parca('y_yilan_cene'); q = aci+ac*s; ox, oy = hx-(mx*math.cos(q)-my*math.sin(q)), hy-(mx*math.sin(q)+my*math.cos(q)); koy(K, 'y_yilan_cene', ox, oy, kam, sc, q, sy=sy, golge=golge, **k)
    if dil > 0: u = dil*(1+.05*math.sin(t*31)); w = aci+ac*s*.45+.10*math.sin(t*17)*dil; koy(K, 'y_yilan_dil', hx-(mx*math.cos(w)-my*math.sin(w))-(1-u)*1.6*en*math.cos(w), hy-(mx*math.sin(w)+my*math.cos(w))-(1-u)*1.6*en*math.sin(w), kam, sc, w, sy=sy, **k)
    koy(K, 'y_yilan_ust', x, y, kam, sc, aci-ac*.35*s, sy=sy, golge=golge, **k); return K
def bas_on(K, x, y, kam, en, aci=0., agiz=0., dil=0., ton=None, a=1., t=0., bul=0., golge=0., don=0.):
    """önden baş. x,y: kafanın ortası; en: boynun yarı genişliği; aci: başı yana yatırma; agiz 0..1; don -1..1: başı hafifçe sola/sağa çevirir (enine daralır)"""
    sc = en/10.; k = dict(ton=ton, a=a, bul=bul); c, n = math.cos(aci), math.sin(aci); ac = agiz*.62*en; sx = 1-.16*abs(don); koy(K, 'y_yilan_on_cene', x-n*(ac-.34*en*(1-agiz)), y+c*(ac-.34*en*(1-agiz)), kam, sc, aci, sx=sx, golge=golge, **k)
    if dil > 0:
        w = aci+math.pi/2+.22*math.sin(t*15)*dil; q = max(.05, dil); koy(K, 'y_yilan_dil', x+.33*en*c-n*(.62*en+ac)-math.cos(w)*.8*en, y+.33*en*n+c*(.62*en+ac)-math.sin(w)*.8*en-.45*en*(1-q), kam, sc*.62*(.55+.45*q), w, **k)
    koy(K, 'y_yilan_on_ust', x+don*.10*en, y, kam, sc, aci, sx=sx, golge=golge, **k); return K
# ---------------------------------------------------------------- dünya biriminde yılan
def yilan(K, P, kam, t=0., en=22., aci=None, sirt=None, derin=None, hangi=None, bat=None, renk='yesil', ton=None, a=1., golge=.40, ibik=1., agiz=0., dil=0., bas_=True, kuyruk=.55, enler=None, su_=True, tohum=0, prof=None, roll=None):
    """P: baştan kuyruğa noktalar. aci: başın yönü (None: gövdenin yönü). enler: noktalara göre genişlik çarpanı (uzaklık için). prof: genişlik biçimi işlevi (u 0..1)"""
    F, E = K; X, Y, z = kam; zz = z*S; P = np.asarray(P, np.float64); n0 = len(P); C = egri(P, max(4, 360//max(1, n0-1))) if n0 < 90 else P; ar = lambda A: None if A is None else np.interp(np.linspace(0, n0-1, len(C)), np.arange(n0), np.asarray(A, np.float64)); Q = np.stack([(C[:, 0]-X)*zz+M.W/2, (C[:, 1]-Y)*zz+M.H/2], 1); boy = uzunluk(Q)[-1]
    if boy < 2: return K
    Q, s, d, b, ek, rl = esit(Q, .9, ar(derin), ar(bat), ar(enler), ar(roll)); u = s/s[-1]; w = (prof or (lambda v: profil(v, kuyruk)))(u)*en*zz*(1 if ek is None else ek); T0 = Q[0]-Q[min(len(Q)-1, max(2, int(w[0]*1.2)))]; yon = math.atan2(T0[1], T0[0]) if aci is None else aci
    if sirt is None: sirt = -1 if math.cos(yon) < 0 else 1      # sırt hep yukarıda kalır
    gs = np.ones(len(Q));
    if hangi is not None and d is not None: gs = gs*((d >= 0) if hangi == 'on' else (d < 0))
    sc = None
    if b is not None: sc = (-b*zz).astype(f32); gs = gs*((sc > -1.5*w)*1.)
    if b is not None and su_: su_izi(K, Q, w, b/en, t, once=True)
    if ibik > 0: ibik_px(F, E, Q, w, sirt, boy=1.65*ibik, a=a, goster=gs if sc is None else gs*(sc > .2*w), t=t, tohum=tohum, ton=ton)
    govde_px(F, E, Q, w, sirt, renk, a, golge, sira=d, goster=gs, ton=ton, gx=.22*en*zz, gy=.38*en*zz, su=sc, roll=rl)
    if b is not None and su_: su_izi(K, Q, w, b/en, t, once=False)
    if bas_ and gs[0] > .5: x, y = (Q[0, 0]-M.W/2)/zz+X, (Q[0, 1]-M.H/2)/zz+Y; bas(K, x, y, kam, w[0]/zz, yon, agiz, dil, ayna=sirt < 0, ton=ton, a=a, t=t, golge=golge*.8)
    return K
def su_izi(K, Q, w, b, t, once=True):
    """gövdenin suya girip çıktığı yerler: önce koyu yansıma, sonra beyaz köpük ve açılan siyah halka çizgileri"""
    F, E = K; i = np.where(np.diff(np.sign(b)) != 0)[0]; T = np.gradient(Q, axis=0); T /= np.maximum(np.hypot(T[:, 0], T[:, 1]), 1e-6)[:, None]
    for k, j in enumerate(i):
        r = float(w[j]); rx = r/max(.42, abs(T[j, 1])); x, y = Q[j]
        if x < -4*rx or y < -4*r or x > M.W+4*rx or y > M.H+4*r or r < 1.2: continue
        if once: poly(F, E, elips(x, y+r*.62, rx*1.7, r*.46), R(.40, .345, .35), .50); continue
        for m in range(3):
            f = (t*.8+k*.37+m*.333) % 1.; g = 1.10+f*1.05; al = (1-f)*.95; an = np.linspace(.10, math.pi-.10, 30); P = np.stack([x+rx*g*np.cos(an)*(1+.025*np.sin(an*9+t*4+m)), y+r*.10+r*.46*g*np.sin(an)], 1); cizgi(F, E, P, max(1., r*.10), R(.90, .885, .90), al); cizgi(F, E, P+(0, max(1., r*.10)), max(.8, r*.055), SIYAH, al*.95)
        an = np.linspace(-.18, math.pi+.18, 40); kp = np.stack([x+rx*1.06*np.cos(an), y+r*.02+r*.38*np.sin(an)*(1+.20*np.sin(an*7+t*6.3+k))], 1); cizgi(F, E, kp+(0, r*.13), r*.12, SIYAH, .55); cizgi(F, E, kp, [r*.08, r*.26, r*.08], R(.95, .94, .95), .96)
        for q in range(4): u = ((t*1.7+q*.27+k*.4) % 1.); a_ = .3+q*.8; sx, sy = x+rx*(1.05+.5*u)*math.cos(a_)*(1 if q % 2 else -1), y-r*(.9*u-1.1*u*u)*1.3; poly(F, E, elips(sx, sy, r*.075*(1-u)+.5, r*.075*(1-u)+.5, 10), R(.94, .93, .94), (1-u)*.9)
def yukselen(K, x, su_y, kam, t=0., en=22., yuk=1., agiz=0., dil=0., renk='yesil', sal=1., faz=0., aci=None, onden=True, ton=None, golge=.35, roll=-1.25):
    """sudan dikine yükselen boyun. x, su_y: suyu yardığı yer (dünya). yuk 0..1: başın suyun üstündeki yüksekliği yuk*7*en (0'da su altında). onden: baş bize bakar"""
    h = yuk*7.*en; s1, s2 = math.sin(t*1.7+faz)*sal, math.sin(t*1.7+faz-1.1)*sal; g = min(1., max(0., h)/(4.*en)); q = np.array([0., .16, .38, .62, .82, 1.]); P = np.stack([x+en*g*np.array([.95*s1, .72*s1-.15*s2, -.50*s2, .34*s2, .10*s2, 0.]), su_y-h+(h+3.2*en)*q], 1); b = P[:, 1]-su_y; F, E = K
    if h > -.4*en: yilan(K, P, kam, t, en, bat=b, renk=renk, bas_=False, ibik=0., ton=ton, golge=golge, roll=np.full(len(P), roll), prof=lambda u: np.interp(u, [0, .12, .5, 1], [.74, .72, 1., 1.05]), sirt=1)
    if h > .55*en:
        if onden: bas_on(K, P[0, 0], P[0, 1], kam, en*.92, .10*s1 if aci is None else aci, agiz, dil, ton=ton, t=t, golge=golge*.8, don=.6*s2)
        else: bas(K, P[0, 0], P[0, 1], kam, en*.86, (math.pi if s1 < 0 else 0.) if aci is None else aci, agiz, dil, ayna=(aci is None and s1 < 0) or (aci is not None and math.cos(aci) < 0), ton=ton, t=t, golge=golge*.8)
    return K
def kabarti(K, x, y, kam, r=60., g=1., t=0., halka=2):
    """suyun altından gelen tümsek: dalga çizgileri yukarı kabarır, tepesi parlar, önünde koyu yay. r: yarı en (dünya), g 0..1 güç"""
    if g <= 0: return K
    F, E = K; X, Y, z = kam; zz = z*S; px, py, R_ = (x-X)*zz+M.W/2, (y-Y)*zz+M.H/2, r*zz; x0, x1, y0, y1 = max(0, int(px-3*R_)), min(M.W, int(px+3*R_)), max(0, int(py-2.2*R_)), min(M.H, int(py+1.8*R_))
    if x1-x0 < 4 or y1-y0 < 4: return K
    xx, yy = np.meshgrid(np.arange(x0, x1, dtype=f32), np.arange(y0, y1, dtype=f32)); u, v = (xx-px)/R_, (yy-py)/R_; h = np.exp(-(u*u*1.1+(v+.10)**2*4.2)); d = h*.50*R_*g; mx, my = xx-x0-0.*u, yy-y0+d; f = cv2.remap(F[y0:y1, x0:x1].copy(), mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); e = cv2.remap(E[y0:y1, x0:x1].copy(), mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); tep = np.exp(-(u*u*1.6+(v+.42*g)**2*9)); alt = np.exp(-(u*u*1.2+(v-.30)**2*16)); f = f*(1+(.20*tep-.34*alt)*g)[..., None]; F[y0:y1, x0:x1] = f; E[y0:y1, x0:x1] = e
    for k in range(halka): q = (t*.55+k/halka) % 1.; an = np.linspace(.15, math.pi-.15, 40); w = R_*(1.05+.75*q); P = np.stack([px+w*np.cos(an), py+.12*R_+w*.34*np.sin(an)], 1); cizgi(F, E, P, max(1., .035*R_*(1-q)), R(.92, .90, .92), (1-q)*g*.9); cizgi(F, E, P+(0, max(1., .035*R_)), max(.8, .018*R_), SIYAH, (1-q)*g*.8)
    return K
def elips(x, y, a, b, n=36): q = np.linspace(0, 2*np.pi, n); return np.stack([x+a*np.cos(q), y+b*np.sin(q)], 1)
# ---------------------------------------------------------------- yollar
def yol_uzerinde(YOL, h, L, derin=None, n=460):
    """YOL: başlangıçtan hedefe noktalar. Başı h uzaklığında olan L boyunda yılanın orta çizgisi (baştan kuyruğa). Yolun gerisi düz uzatılır."""
    C = egri(YOL, 40); s = uzunluk(C); d = None if derin is None else np.interp(np.linspace(0, len(derin)-1, len(C)), np.arange(len(derin)), derin); q = np.linspace(h, h-L, n); f = lambda A: np.interp(q, s, A); P = np.stack([f(C[:, 0]), f(C[:, 1])], 1)
    if q.min() < 0: v = C[0]-C[3]; v = v/np.hypot(*v); m = q < 0; P[m] = C[0]+v*(-q[m])[:, None]
    if q.max() > s[-1]: v = C[-1]-C[-4]; v = v/np.hypot(*v); m = q > s[-1]; P[m] = C[-1]+v*(q[m]-s[-1])[:, None]
    return P if d is None else (P, f(d))
def yol_boyu(YOL): return float(uzunluk(egri(YOL, 40))[-1])
def yuzen(YOL, h, L, A=30., dalga=190., t=0., hiz=.35, bas_yuk=1.9, n=300, olcek=None):
    """suyun üstünde yüzen yılan: gövde kubbe kubbe çıkar ve batar, boyun dik durur. A: kubbe yüksekliği. Dönen: (P, bat). olcek(q): yol boyunca büyüklük çarpanı (uzakta küçük)"""
    P = yol_uzerinde(YOL, h, L, n=n); q = np.linspace(0, L, n); k = 2*np.pi/dalga; yuk = np.sin(q*k+1.9-t*2*np.pi*hiz)*.95-.12+.10*np.sin(q*k*.47+t*1.3); b0 = np.exp(-(q/(dalga*.34))**2); yuk = yuk*(1-b0)+b0*bas_yuk*(1+.05*math.sin(t*2.6)); son = sg(q, L*.86, L); yuk = yuk*(1-son)-son*.6; o = np.ones(n) if olcek is None else np.array([olcek(v) for v in (h-q)]); P = P.copy(); P[:, 1] -= np.maximum(yuk, -.5)*A*o; return P, -yuk*A*o
def sarma(alt, ust, r=60., tur=2.2, faz=0., egim=.42, n=140, r2=None):
    """alt'tan ust'e figürün çevresinde sarmal. Dönen: (YOL noktaları alttan üste, derinlik -1..1). r, r2: alttaki ve üstteki yarı en. faz: başlangıç açısı (radyan)"""
    a, b = np.asarray(alt, np.float64), np.asarray(ust, np.float64); u = np.linspace(0, 1, n); th = faz+u*tur*2*np.pi; rr = r+((r2 or r)-r)*u; d = (b-a)/np.hypot(*(b-a)); nn = np.array([-d[1], d[0]]); C = a+(b-a)*u[:, None]+nn*(rr*np.cos(th))[:, None]*(1 if nn[0] >= 0 else -1); C = C-d*(egim*rr*np.sin(th))[:, None]; return C, np.sin(th)
if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['bas']: _bas_uret(); _on_uret(); print('y_yilan_ust, y_yilan_cene, y_yilan_dil, y_yilan_on_ust, y_yilan_on_cene')
# ---------------------------------------------------------------- tuval üstünde (levha boyarken): motorun ekranına bağlı değil
def koy_px(F, ad, x, y, en, aci, sy=1., ton=None):
    """kesiği (mili x,y'ye) en px yarı boyun genişliğiyle tuvale basar"""
    p = M.parca(ad); q = en/10.; d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    k, Rr, _ = d; m = q/k; c, n = math.cos(aci), math.sin(aci); A = np.array([[m*c, -m*sy*n, 0], [m*n, m*sy*c, 0]], np.float64); A[:, 2] = (x, y)-A[:, :2] @ ((p.mil[0]-p.x0)*k, (p.mil[1]-p.y0)*k); h, w = Rr.shape[:2]; C = A[:, :2] @ np.array([[0, w, 0, w], [0, 0, h, h]], np.float64)+A[:, 2:]; x0, y0, x1, y1 = max(0, int(C[0].min())-2), max(0, int(C[1].min())-2), min(F.shape[1], int(C[0].max())+3), min(F.shape[0], int(C[1].max())+3)
    if x1-x0 < 2 or y1-y0 < 2: return
    A[:, 2] -= (x0, y0); r = cv2.warpAffine(Rr, A, (x1-x0, y1-y0), flags=cv2.INTER_CUBIC if m > 1.2 else cv2.INTER_LINEAR).astype(f32)/255; f = F[y0:y1, x0:x1]; f *= 1-r[..., 3:4]; f += r[..., :3]*(1 if ton is None else np.asarray(ton, f32))
def bas_px(F, x, y, en, aci, agiz=0., ayna=False, ton=None):
    s = -1 if ayna else 1; ac = agiz*.42; c, n = math.cos(aci), math.sin(aci); mx, my = .75*en, .62*en*s; hx, hy = x+mx*c-my*n, y+mx*n+my*c; q = aci+ac*s; koy_px(F, 'y_yilan_cene', hx-(mx*math.cos(q)-my*math.sin(q)), hy-(mx*math.sin(q)+my*math.cos(q)), en, q, s, ton); koy_px(F, 'y_yilan_ust', x, y, en, aci-ac*.35*s, s, ton)
def yilan_px(F, P, en0, en1, x0, y0, kat, renk='yesil', sirt=1, bas_=None, ibik=0., golge=.45, kuy=False, tohum=0):
    """P: 1x noktalar (baştan kuyruğa), en0..en1 yarı genişlik (1x). bas_: (aci, agiz, ayna) ya da None"""
    C = egri(P, 40); Q = (C-(x0, y0))*kat; Q, s = esit(Q, .9); u = s/s[-1]; w = (en0+(en1-en0)*u)*kat
    if kuy: w = w*np.interp(u, [0, .55, .85, 1], [1, .88, .5, .10])
    if ibik > 0: ibik_px(F, None, Q, w, sirt, n=7, boy=1.5*ibik, son=.42, tohum=tohum)
    govde_px(F, None, Q, w, sirt, renk, 1., golge, gx=.9*kat, gy=1.6*kat)
    if bas_: bas_px(F, Q[0, 0], Q[0, 1], w[0]*1.02, bas_[0], bas_[1], bas_[2])
