"""H'nin kolları: omuzdan bileğe tek parça kumaş kol (dirsekte kırışır, ucunda altın manşet) ve parmakları okunan eller. Eller filmin kendi el takımından kesilir (sF1_el_2 yumruk, sF2_elk uzanan, l_el_goge açık avuç).
  python s_H_kol.py  -> parca/sH_el_yumruk, sH_el_uzan, sH_el_avuc, sH_lao_govde2, sH_ogul_kolsuz, sH_kisi01_kolsuz"""
import json, math, functools, numpy as np, cv2
from motor import *
import motor as M, s_H_yilan as V
V.TON['kumas'] = (1., 1., 1.); KOYU = (.075, .060, .070); A1, A2 = (.26, .54, .74), (.52, .78, .92)
RENK = dict(turuncu=(.060, .255, .56), bordo=(.115, .125, .235), turkuaz=(.36, .285, .075), ten=(.80, .765, .80))
@functools.lru_cache(None)
def kumas(ad):
    """gövde_px'in okuduğu şerit: kadife tanesi, altın noktalı ışık bantları, seyrek kıvrım"""
    r = np.random.default_rng(len(ad)*7+3); h, w = 256, 1024; g = cv2.GaussianBlur(r.normal(size=(h, w)).astype(f32), (0, 0), 1.3)*1.6; b = cv2.GaussianBlur(r.normal(size=(h, w)).astype(f32), (0, 0), 14); b /= b.std(); F = np.broadcast_to(np.array(RENK[ad], f32), (h, w, 3))*(1+(.10 if ad != 'ten' else .02)*g+(.10 if ad != 'ten' else .035)*b)[..., None]; F = F.copy(); al = np.zeros((h, w), f32)
    if ad != 'ten':
        m = np.zeros((h, w), np.uint8)
        for _ in range(1500): v = r.choice([64, 74, 150])+r.normal(0, 11); u = r.uniform(0, w); cv2.ellipse(m, (int(u*8), int(v*8)), (int(r.uniform(16, 34)), 11), 0, 0, 360, int(r.uniform(120, 235)), -1, cv2.LINE_AA, 3)
        al = m.astype(f32)/255; k = np.zeros((h, w), np.uint8)
        for _ in range(7): u = r.uniform(0, w); c = r.uniform(-70, 70); q = np.linspace(0, 1, 20); P = np.stack([u+c*q*q+20*np.sin(q*4), 30+190*q*r.uniform(.5, 1)], 1); cv2.polylines(k, [np.round(P*8).astype(np.int32)], False, 200, 4, cv2.LINE_AA, 3)
        F = F*(1-.62*k.astype(f32)[..., None]/255); F = F*(1-al[..., None])+np.array((.33, .60, .78), f32)*al[..., None]
    o = []; y = 128.; E = al*.8
    while y > 5: o.append((y, np.dstack([F, E]).astype(f32))); F = cv2.resize(F, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); E = cv2.resize(E, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); y /= 2
    return o, 1024/128.
def yol3(S_, E_, W_, r=.42):
    """omuz-dirsek-bilek: dirsekte yumuşak dönüş"""
    S_, E_, W_ = (np.array(p, np.float64) for p in (S_, E_, W_)); a, b = E_+(S_-E_)*r, E_+(W_-E_)*r; u = np.linspace(0, 1, 26)[:, None]; B = (1-u)**2*a+2*u*(1-u)*(E_*.86+(a+b)*.07)+u*u*b; return np.vstack([S_+(a-S_)*np.linspace(0, .97, 14)[:, None], B, b+(W_-b)*np.linspace(.03, 1, 14)[:, None]])
def yen(K, S_, E_, W_, en, ad, t=0., manset=True, kiris=True, golge=.35, ton=None, kapak=True):
    """en: (omuz, dirsek, bilek) yarı en px (1080p). Döner: bilekteki yön (radyan)"""
    if manset and kapak: c_ = tuple(int(round(v*S*16)) for v in S_); cv2.circle(K[0], c_, int((en[0]*.97+1.2)*S*16), KOYU, -1, cv2.LINE_AA, 4); cv2.circle(K[0], c_, int((en[0]*.97-1.6)*S*16), tuple(float(v)*.80*(1. if ton is None else ton[i]) for i, v in enumerate(RENK[ad])), -1, cv2.LINE_AA, 4)      # omuz başı yuvarlak kapanır
    P = yol3(S_, E_, W_); w = np.interp(np.linspace(0, 1, len(P)), [0, .30, .52, 1], [en[0], en[0]*.98, en[1], en[2]]); Q, _, w = V.esit(P*S, max(1., 2.2*S), w*S); es = V.serit; V.serit = lambda: kumas(ad)
    try: V.govde_px(K[0], K[1], np.asarray(Q), np.asarray(w), renk='kumas', golge=golge, ton=ton)
    finally: V.serit = es
    F, E = K; S_, E_, W_ = (np.array(p, np.float64) for p in (S_, E_, W_)); d1, d2 = (E_-S_)/max(1e-6, np.hypot(*(E_-S_))), (W_-E_)/max(1e-6, np.hypot(*(W_-E_)))
    if kiris:                                          # iç dirsekten yelpaze gibi açılan kırışıklar
        ic = d2-d1; ic = ic/max(1e-6, np.hypot(*ic)); c = E_*.90+(E_+(S_-E_)*.3+E_+(W_-E_)*.3)*.05+ic*en[1]*.62; a0 = math.atan2(-ic[1], -ic[0])
        for i, (da, L, k) in enumerate(((-.95, 1.05, 1.), (-.42, 1.30, .8), (.10, 1.15, 1.), (.62, 1.28, .8), (1.10, .95, .9))): q = np.linspace(.12, 1, 14); an = a0+da+.30*(q-.5)*(1 if i % 2 else -1); R_ = np.stack([c[0]+np.cos(an)*q*L*en[1], c[1]+np.sin(an)*q*L*en[1]], 1)*S; cizgi(F, R_, max(1., .085*en[1]*k*S), KOYU, .80, uc=(.3, .1)); cizgi(F, R_+np.array((.07, .05))*en[1]*S, max(.8, .035*en[1]*S), A1, .55, uc=(.2, .1))
    if manset:
        n = np.array((-d2[1], d2[0])); q = np.linspace(-1, 1, 16)[:, None]; B = (W_-d2*en[2]*.10+n*q*en[2]*1.10+d2*en[2]*.20*(1-q*q))*S
        for k, c in ((.62, KOYU), (.44, (.13, .32, .52)), (.30, A1), (.12, A2)): cizgi(F, B, k*en[2]*S, c, 1.)
    return math.atan2(d2[1], d2[0])
YON = dict(yumruk=math.radians(197.3), uzan=math.radians(-41.8), avuc=math.radians(-102.6)); BOY_ = dict(yumruk=505., uzan=1340., avuc=1490.)      # bilekten uca yön ve boy (parça pikseli)
def el_koy(K, kip, x, y, yon, boy, ayna=False, a=1., ton=None, golge=.3, sx=1., kukla=None):
    """bilek (x,y)'de, el 'yon'a bakar, boy: bilekten parmak ucuna px (1080p)"""
    b = YON[kip]; b = math.pi-b if ayna else b; koy(K, 'sH_el_'+kip, x, y, (960., 540., 1.), sc=boy/BOY_[kip], rot=yon-b, ayna=ayna, a=a, ton=ton, golge=golge, gx=4, gy=8, gb=7, kukla=kukla)
def dirsek(S_, W_, a, b, yan=1):
    """iki kemik: omuz, bilek, üst kol boyu, ön kol boyu, dirseğin yanı"""
    d = np.array(W_, np.float64)-S_; L = min(np.hypot(*d), (a+b)*.985); u = d/max(1e-6, np.hypot(*d)); x = (a*a-b*b+L*L)/(2*max(L, 1e-6)); h = math.sqrt(max(0., a*a-x*x)); return tuple(np.array(S_)+u*x+np.array((-u[1], u[0]))*h*yan), tuple(np.array(S_)+u*L)
def yap():
    from s_H_gravur import yaz, lerp as L_, SIYAH as SY, sg as yg; from s_H_baba_yap import ac, mas
    def kes(ad, o, P, mil, kutu):
        im = cv2.imread(f'{KLASOR}/{ad}.png', -1).astype(f32)/255; x0, y0, x1, y1 = kutu; im = im[y0:y1, x0:x1]; m = mas(im.shape[:2], P, 1., x0, y0, 1.6); yaz(o, im[..., :3], im[..., 3]*m, 1., x0, y0, mil, ad)
    kes('sF1_el_2', 'sH_el_yumruk', [(-20, -20), (560, -20), (560, 172), (548, 176), (478, 392), (466, 420), (-20, 420)], (520, 282), (0, 0, 600, 430)); kes('sF2_elk', 'sH_el_uzan', [(1130, 700), (1100, 772), (1180, 850), (1300, 990), (1400, 1130), (1448, 1212), (1600, 1230), (2445, 1230), (2445, 0), (1300, 0)], (1262, 965), (1080, 0, 2445, 1240)); kes('l_el_goge', 'sH_el_avuc', [(-10, -10), (1200, -10), (1200, 1300), (1010, 1330), (1004, 1420), (1030, 1506), (780, 1524), (535, 1506), (520, 1420), (300, 1420), (-10, 1300)], (775, 1490), (0, 0, 1200, 1530))
    F, al, k, x0, y0, mil = ac('sH_lao_govde'); m = mas(al.shape, [(2880, 2205), (2959.5, 2205), (2959.5, 2380), (2880, 2380)], k, x0, y0, 1.); al = al*(1-m); d = cv2.distanceTransform((al > .5).astype(np.uint8), cv2.DIST_L2, 5); X = np.arange(al.shape[1], dtype=f32)[None]/k+x0; yaz('sH_lao_govde2', L_(F, SY, ((1-yg(d, 3, 9))*(X < 2975))[..., None]*.95), al, k, x0, y0, mil, 'sH_lao_govde; ön omuzluk silindi')
    for ad, o in (('sH_ogul', 'sH_ogul_kolsuz'), ('x_kisi_01', 'sH_kisi01_kolsuz')): F, al, k, x0, y0, mil = ac(ad); m = np.maximum(mas(al.shape, [(1411, 2980), (1560, 2980), (1560, 3205), (1424, 3205), (1409, 3176), (1406, 3098), (1402, 3080)], k, x0, y0, .8), mas(al.shape, [(1120, 3080), (1226, 3096), (1252, 3104), (1270, 3128), (1284, 3152), (1296, 3143), (1304, 3150), (1300, 3180), (1290, 3208), (1278, 3236), (1120, 3245)], k, x0, y0, .8)); al = al*(1-m); d = cv2.distanceTransform((al > .5).astype(np.uint8), cv2.DIST_L2, 5); X, Y = np.arange(al.shape[1], dtype=f32)[None]/k+x0, np.arange(al.shape[0], dtype=f32)[:, None]/k+y0; yaz(o, L_(F, SY, ((1-yg(d, 1.5, 4.5))*((X > 1396) | (X < 1306))*(Y > 3076)*(Y < 3240))[..., None]*.9), al, k, x0, y0, mil, ad+'; kolları silindi')
if __name__ == '__main__': yap()
