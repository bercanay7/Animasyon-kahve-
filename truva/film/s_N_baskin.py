"""N02: kapak açılır, inerler, kapıdan ordu akar, bekçi uyanır, şehir yanar. Savrulma yok: beş plan, dört düz kesme; her planın tek işi var.
kapak(t)   M'nin son karesi: karanlıkta zırhlı bir yüz, kenarı tutan el; kapak kalkar, içerideki altın yüzler bize bakar
inis(t)    ay ışığında çayır: ipten kayan, yere inen, uyuyan bekçinin yanından parmak ucunda geçen (bekçi baştan sona orada)
kapi(t)    C02'nin altın kemeri, bu kez gece: zincir çekilir, parmaklık kalkar, meşaleler ve miğferler sıra sıra bize akar
yuz(t)     uyuyan bekçinin yüzü; miğferli bir gölge düşer; gözü açılır
yangin(t)  on yıldır korkmadan uyuyan şehrin bedeli: ateşin rengi atta, denizde, damlarda; duman göğü kapatır, kule çöker"""
from s_N_gece import *
from s_N_gece import _r
from k_levha import ciz as lev
import ates, at_goz, at_kapak as AK, ic2 as IC, oyun as O, sb_oynat as SB
from at import at, mizrak
from zaman import A
from s_N import T0, TIK, tPAR, tACI, tBIZ, tKON, KON, tKAP, tACT, tAKIN, tUYK, tBAS, tGOL, tUYAN, tSEH, tYAN, tKULE, tYBIT
KAM1 = (960., 540., 1.); _r2 = np.random.default_rng(4).random(200)
KOR_ = np.array((.10, .36, .92), f32)      # ateş rengi (BGR)
def poli(kam, P, tuy=.8):
    X, Y, z = kam; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.array(P, np.float64)-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), max(.6, tuy*S))
def zrf_(t, t0, a, b, c): return sg(t, t0, t0+a)*(1-sg(t, t0+a+b, t0+a+b+c))
def titrek(t, s=0): return 1+.10*gur(t, 5+s, 6.)+.05*gur(t, 9+s, 13.)
# ---------- yürüyen, koşan zırhlı (s_C_halk.insan'ın zırhlı eşi: ayak yerde, bel ve baş gecikir)
KAT = (0., .14, .30, .48, .64, .78, .93)
@functools.lru_cache(None)
def iskelet(ad):
    p = parca(ad); k, R, _ = p.d[min(2, len(p.d)-1)]; a = R[..., 3].astype(f32)/255; ys = np.where(a.max(1) > .5)[0]; y0, y1 = ys[0], ys[-1]; L = []
    for u in KAT: y = y1-(y1-y0)*u; q = a[max(0, int(y-(y1-y0)*.035)):int(y+(y1-y0)*.035)+1].sum(0); c = (q*np.arange(len(q))).sum()/max(q.sum(), 1e-6); s = math.sqrt(max(1., (q*(np.arange(len(q))-c)**2).sum()/max(q.sum(), 1e-6))); L.append((u, c/k+p.x0, 1.25*s/k))
    return L, y1/k+p.y0, (y1-y0)/k
def kukla_(ad, t, egil=0., bas=0., kos=0., faz=0., cok=0., adim=1.):
    """iğneler: ayaktan başa. kos: koşu 0..1, faz: adımın yeri, cok: diz kırma 0..1"""
    L, yt, h = iskelet(ad); P, Q = [], []; X, Y = L[0][1], yt; oc, ou = L[0][1], 0.
    for i, (u, cx, hw) in enumerate(L):
        th = egil*(.25+u)+kos*.050*math.sin(faz+.6-u*2.)+bas*float(sg(u, .70, .86))+.007*gur(t, faz*.7+3, .8); dx, dy = cx-oc, -(u-ou)*h*(1-(.40*cok if u <= .5 else .08*cok)); c, s = math.cos(th), math.sin(th); X += dx*c-dy*s; Y += dx*s+dy*c; oc, ou = cx, u
        for j in (-1, 1):
            P.append((cx+j*hw, yt-u*h)); qx, qy = X+j*hw*c, Y+j*hw*s
            if kos > 0 and i < 2: w = (1. if i == 0 else .55)*adim; f = faz+(0 if j > 0 else math.pi); qx += kos*w*h*.060*math.sin(f); qy -= kos*w*h*.070*max(0., math.cos(f))
            Q.append((qx, qy))
    return P, Q
def asker(K, k, ad, x, y, boy, t, kos=0., faz=0., egil=0., bas=0., cok=0., rot=0., ayna=False, ton=None, kenar=None, maske=None, bul=0., golge=0., zipla=.030, a=1., bak=None, kirp=0., temas=.7, adim=1.):
    """x,y: ayak (dünya), boy: dünya boyu. kenar: (BGR, kay_x, kay_y) arkadan vuran ışığın çizgisi. temas: ayak dibindeki karanlık"""
    p = parca(ad); L, yt, h = iskelet(ad); sc = boy/h; X, Y, z = k; ex, ey = (x-X)*z+960, (y-Y)*z+540; g = boy*z; yon = -1 if ayna else 1
    if ex < -g*.7 or ex > 1920+g*.7 or ey-g*1.35 > 1080 or ey < -30 or a <= 0: return None
    kk = kukla_(ad, t, egil*yon, bas*yon, kos, faz, cok, adim) if g > 60 else None; hop = abs(math.sin(faz))*kos*boy*zipla
    if temas > 0 and 0 < ey < 1200:                    # ayak dibinde temas karanlığı
        F = K[0]; rx, ry = g*.20, g*.036; x0, y0, x1, y1 = max(0, int((ex-rx*2)*S)), max(0, int((ey-ry*2.2)*S)), min(W, int((ex+rx*2)*S)), min(H, int((ey+ry*2.6)*S))
        if x1-x0 > 2 and y1-y0 > 2: d = ((xx[y0:y1, x0:x1]/S-ex)/rx)**2+((yy[y0:y1, x0:x1]/S-ey-ry*.2)/ry)**2; m = np.exp(-d*1.1)*temas*a*(1-.5*hop/max(1e-6, boy*zipla+1e-6)*(kos > 0)); m = m*maske[y0:y1, x0:x1] if maske is not None else m; F[y0:y1, x0:x1] *= (1-m)[..., None]
    ox, oy = (p.mil[0]-L[0][1])*yon*sc, (p.mil[1]-yt)*sc; c, s = math.cos(rot), math.sin(rot); px, py = x+ox*c-oy*s, y-hop+ox*s+oy*c
    if kenar is not None: renk, kx, ky = kenar; koy(K, p, px+kx/z, py+ky/z, k, sc, rot, ayna=ayna, a=a, bul=bul+.6, kukla=kk, maske=maske, dolu=(renk, 1.))
    koy(K, p, px, py, k, sc, rot, ayna=ayna, a=a, ton=ton, golge=golge, bul=bul, kukla=kk, maske=maske)
    if bak is not None and g > 260 and bul < 1.5 and 'goz' in p.j:      # canlı göz
        for gx, gy, en in p.j['goz'][:2]:
            v = O.tasi(kk[0], kk[1], gx, gy) if kk is not None else (gx, gy, 0.); dx, dy = (v[0]-p.mil[0])*yon*sc, (v[1]-p.mil[1])*sc; wx, wy = px+dx*c-dy*s, py+dx*s+dy*c; te = np.array((.80, .79, .82), f32)*(1 if ton is None else np.asarray(ton, f32)); goz(K, (wx-X)*z+960, (wy-Y)*z+540, en*1.35*sc*z, bak, kirp, rot, acik=.60, ustkapak=tuple(te), ak=tuple(te*1.16), cizgi_=1.1)
    return px, py, sc, kk
def omuz(ad, r, P):
    """asker()'in döndürdüğünden parçanın kendi noktası P'nin şimdiki dünya yeri"""
    px, py, sc, kk = r; p = parca(ad); v = O.tasi(kk[0], kk[1], *P) if kk is not None else (*P, 0.); return px+(v[0]-p.mil[0])*sc, py+(v[1]-p.mil[1])*sc
# ---------- 1. kapak
def _mkam():
    try: import s_M; return s_M.kam_(T0), s_M.kapak_ac(T0-.001)
    except Exception: return (2002., 3044., 4.8), .33
_MK, _MA = _mkam(); tCUT = tBIZ-.24                      # kapaktan çayıra kesme
def kam_kapak(t): x, y, z = yol(t, [(T0, _MK), (tACI-.05, (_MK[0]-3, _MK[1]+3, _MK[2]*1.035), io), (tACI+.62, (_MK[0]-2, _MK[1]-14, _MK[2]*.90), io), (tCUT, (_MK[0]-2, _MK[1]-14, _MK[2]*.905))]); a, b = el(t, 1.4*float(sg(t, T0, T0+.6)), 11); return x+a/z, y+b/z, z
def tik(t): return sum(g*math.exp(-9*w)*math.sin(2*math.pi*3.3*w) for w, g in ((t-TIK[0], .085), (t-TIK[1], .13)) if w > 0)
def kapak_ac(t): w = t-tACI; return _MA+tik(t)-.035*float(sg(t, tPAR+.44, tPAR+.56))*(1-float(sg(t, tACI-.12, tACI)))+((.80-_MA)*O.vur(t, tACI+.02, .46, .06, .07) if w > -.2 else 0.)
IK = (824., 446., 1.55); IR = 4.8/1.55                   # kapağın ağzından görünen iç: levha kamerası (2002,3044,4.8) iken ic2 kamerası
def ic_gor(t, k):
    """ağızdan görünen atın içi (ic2): kapanıkken yalnız bir yüzün gözü, burun sırtı, miğfer kenarı; açılınca hepsi ışıkta"""
    x, y, z = k; ki = (IK[0]+(x-2002)*IR*.85, IK[1]+(y-3044)*IR*.85, z/IR); a = float(sg(t, tACI, tACI+.40)); u = float(sg(t, tPAR-.12, tPAR+.30))
    return IC.ic(t, olay=[(tPAR-3, 'kapak'), (tPAR+.42, 'biz')], isik=.20*u+.95*a, karanlik=.80-.80*a, kam=ki, kapak=0., salla=0., pala=False, serit=.4, goz_isik=.35+.55*u)*(u*(1-a)+a)
_SU, _SW = np.split(cv2.perspectiveTransform(AK.SERBEST[None].astype(np.float64), cv2.getPerspectiveTransform(np.array([AK.H0, AK.H1, AK.B1, AK.B0], f32), np.array([[0, 0], [1, 0], [1, 1], [0, 1]], f32)))[0], 2, 1)
def kapak_ciz(K, k, ac, ici):
    """at_kapak.kapak'ın eşi: karanlık ağza atın içi girer, kanat onun üstünden kalkar"""
    F, E = K; zs = k[2]*S; mil = np.array(parca('l_kapak').mil); koy(K, 'l_at_delik', *mil, k)
    if ici is not None: m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(AK._ekran(AK.DELIK, k)*8).astype(np.int32)], 255, cv2.LINE_AA, 3); m = m.astype(f32)/255; ke = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))), (0, 0), 13*S); m = m*np.clip(ke*2-.72, 0, 1); F *= 1-m[..., None]; F += ici*m[..., None]; E[..., 0] *= 1-m
    q, dis = AK.acik(ac); P = AK._ekran(q, k); a = math.radians(136)*ac; g = np.zeros((H//2, W//2), np.uint8); cv2.fillPoly(g, [np.round((P+(np.array([[0, 0], [0, 0], [-26, 34], [-26, 34]])*math.sin(a)*zs))*4).astype(np.int32)], 255, cv2.LINE_AA, 3); g = cv2.resize(cv2.GaussianBlur(g.astype(f32)/255, (0, 0), max(.8, 5*zs/2)), (W, H))[..., None]; F *= 1-.42*math.sin(min(a, 1.9))*g*(1-float(sg(ac, .45, .7)))
    M_ = cv2.getPerspectiveTransform(np.array([AK.H0, AK.H1, AK.B1, AK.B0], f32), P.astype(f32)); kal = 9.*zs*(np.array((-.60, .80)) if dis else np.array((.12, -1.)))*math.sin(min(a, math.pi/2))**.6; ala = abs(cv2.contourArea(P.astype(f32)))/(210*195*zs*zs); U = cv2.perspectiveTransform(AK.SERBEST[None].astype(np.float64), M_)[0] if ala >= .13 else (P[0]*(1-_SU)+P[1]*_SU)*(1-_SW)+(P[3]*(1-_SU)+P[2]*_SU)*_SW; V = U+kal*AK.SER_V[:, None]; m = np.zeros((H, W), np.uint8)      # tam yandayken homografi tekilleşir: kenar köşelerin arasında doğrusal
    for i in range(len(U)-1): cv2.fillPoly(m, [np.round(np.array([U[i], U[i+1], V[i+1], V[i]])*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    w = m.astype(f32)[..., None]/255; F *= 1-w; F += np.array((.070, .185, .34), f32)*w; cizgi(F, V, max(.8, 1.4*zs), (.09, .07, .08), .92); sic = float(sg(ac, .40, .72))
    if ala < .13: koy(K, 'l_halka', *mil, k); return K      # kanat tam yandan: yalnız kalınlığı görünür
    AK._warp(K, 'l_kapi' if dis else 'l_kapak_ic', M_, (1-.24*math.sin(a) if dis else np.array((.92, .82, .66), f32)*(.66+.30*kis((ac-.75)/.25)))*(np.array((1., 1., 1.), f32)*(1-sic)+np.array((.62, .82, 1.02), f32)*sic)); koy(K, 'l_halka', *mil, k); return K
def el_kapak(K, k, t, ac):
    """bilekli el (eller ekibinin parçası): karanlıktan uzanır, kenarı kavrar, kapağı iter, bırakır. kavrayana dek kanadın arkasında kalır"""
    u = O.vur(t, tPAR+.06, .20, 0, .06); w = t-tACI-.02; c = float(sg(w, .16, .42))
    if u <= .01 or c >= .99: return
    orta = lambda q: (np.array(AK.acik(q)[0][0])+np.array(AK.acik(q)[0][3]))/2; d_ = orta(min(ac, .46))-orta(_MA); sik = .8*math.sin(t*23)*float(sg(t, tPAR+.5, tPAR+.7))*(w < 0); kay = np.array((-62., 70.))*(1-min(1., u))+np.array((-46., 66.))*c; m = poli(k, AK.DELIK, .8); q, dis = AK.acik(ac); Pk = AK._ekran(q, k); kan = np.zeros((H, W), f32)
    if abs(cv2.contourArea(Pk.astype(f32))) > .13*210*195*(k[2]*S)**2: Kb = (np.ones((H, W, 3), f32), kara()[1]); AK._warp(Kb, 'l_kapi' if dis else 'l_kapak_ic', cv2.getPerspectiveTransform(np.array([AK.H0, AK.H1, AK.B1, AK.B0], f32), Pk.astype(f32)), 0.); kan = np.clip(1-Kb[0][..., 0], 0, 1)
    if not dis: kan = kan*0      # kanat kalkınca el önünde kalır
    ust = float(sg(u, .72, .93))*(1-float(sg(w, .10, .20))); mm = np.clip(m*(1-kan)+kan*ust, 0, 1); a = float(sg(t, tACI, tACI+.3))
    koy(K, 'l_el_kapak', 1927.+d_[0]+kay[0]+sik, 3064.+d_[1]+kay[1], k, rot=-.10*(1-min(1., u)), maske=mm, golge=.55*ust, gx=7, gy=10, gb=8, ton=np.array((.92, .90, .90), f32)*(1-a)+np.array((.66, .84, 1.02), f32)*a, a=1-float(sg(c, .55, 1.)))
def kapak(t):
    k = kam_kapak(t); K = levha('levha').ciz(k); ac = kapak_ac(t); at(K, k, bakis=at_goz.BIZ, ac=0., gozler=0., t=t); kapak_ciz(K, k, ac, ic_gor(t, k) if t > tPAR-.12 else None); mizrak(K, k); X, Y, z = k; q = AK.acik(ac)[0]; A_, B_ = np.array(q[0]), np.array(q[3]); d = B_-A_; n = np.array((-d[1], d[0])); n = n/np.linalg.norm(n)*(1 if -d[1] < 0 else -1)
    for i in range(9):                                 # dürtülünce kenardan kıymık dökülür
        w = t-TIK[i % 2]-.02-.02*i; r1, r2 = _r2[i], _r2[i+9]
        if 0 < w < .55: c = A_+d*(.25+.7*r1)+n*3+np.array((-(10+26*r2)*w, -20*w+330*w*w)); c = (c-(X, Y))*z*S+(W/2, H/2); g = np.array((math.cos(9*w+i), math.sin(9*w+i)))*(3+4*r2)*S; cizgi(K[0], np.array([c-g, c, c+g]), (2.2+1.6*r1)*S, (.50, .66, .76), .9*(1-w/.55), uc=(.4, .4))
    el_kapak(K, k, t, ac)
    a = float(sg(t, tACI, tACI+.4)); F = K[0]
    if a > 0: m = cv2.GaussianBlur(poli(k, AK.DELIK), (0, 0), 60*S); F += (F*m[..., None]*np.array((.02, .30, .75), f32)+.02*m[..., None]*KOR_)*a*titrek(t)*.8      # içerinin ışığı karnına vurur
    isikla(K, t, .5*math.sin(t*.7), -.5, guc=.95, altin=.55, cam=.55); return K, k
# ---------- 2. iniş: çayır, ay ışığı, karnından sızan sıcak ışık
tKP = tKAP-.30                                         # çayırdan kapıya kesme
@functools.lru_cache(1)
def _agiz():
    p = parca('g_at_acik'); k, R, _ = p.d[1]; m = ((R[..., 3] > 200) & (R[..., :3].max(2) < 60)).astype(np.uint8); _, et = cv2.connectedComponents(m); j, i = int((950-p.y0)*k), int((556-p.x0)*k); m = (et == et[j, i]).astype(np.uint8)*255; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); return cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))), k, p.x0, p.y0      # açma: bacağın ince çizgileri ağızdan sayılmasın
def agiz(kam, dx=0., dy=0., sc=1.):
    """atın karnındaki açıklık, ekranda 0..1"""
    m, q, x0, y0 = _agiz(); X, Y, z = kam; p = parca('g_at_acik'); mx, my = p.mil; s = z*S*sc/q; return cv2.warpAffine(m, np.array([[s, 0, (mx+dx+(x0-mx)*sc-X)*z*S+W/2], [0, s, (my+dy+(y0-my)*sc-Y)*z*S+H/2]]), (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR).astype(f32)/255
BEKX = 423.; IPX = 556.; ZEM = 1279.; ZB = 186.          # bekçi, ip, zemin çizgisi, zırhlının boyu (bekçiyle aynı düzlemde)
def kam_inis(t): x, y, z = yol(t, [(tCUT, (506, 1126, 3.26)), (tKP, (492, 1128, 3.42), lambda u: u)]); a, b = el(t, 1.5, 6); s_ = O.sars(t, [(tKON+q, 5.) for q in KON]); return x+(a+s_[0])/z, y+(b+s_[1])/z, z
def cokus(t, t0): w = t-t0; return 0. if w < 0 else .85*math.exp(-4.2*w)*min(1., w/.05)      # yere basınca diz kırar
def inis(t):
    k = kam_inis(t); X, Y, z = k; K = zemin(k, None); koy(K, 'g_at_acik', kam=k); F, E = K; ag = agiz(k); fl = titrek(t); yk = np.clip(((yy-H/2)/(z*S)+Y-1001)*z*S*.6, 0, 1); cik_ = np.maximum(ag, yk)      # ağızdan çıkan: karnın önünde yalnız açıklığın içinde ve altında görünür
    F += ag[..., None]*(np.array((.030, .105, .235), f32)*fl)*(.55+.45*np.clip(((yy-H/2)/(z*S)+Y-850)/150, 0, 1))[..., None]
    for x_, y_, ad, s_ in ((534, 1046, 'g_kral_4', .62), (570, 1060, 'g_kral_1', .60)): p = parca(ad); koy(K, p, x_, y_+p.boy*s_*.62+2*math.sin(t*2.1+x_), k, s_, ton=(.16, .24, .34), maske=ag)      # içeride sırasını bekleyen iki baş
    bekci(K, k, t, BEKX, 1262, egil=.105, bas=.23+.016*math.sin(t*2.1), kirp=1., alev=0., golge=.0)
    sal = 3.5*math.sin((t-tKON)*7)*math.exp(-1.5*max(0, t-tKON-KON[-1])); O.ip(K, k, [(IPX, 968), (IPX-3+sal, 1120), (IPX-6+sal*1.6, ZEM+3)], kalin=3.6, gergin=.99, t=t, titre=1.2)
    t2 = tKON+KON[1]; u = kis((t-(t2-.92))/.92); y2 = ZEM-1-(238)*(1-u)**1.25; c2 = cokus(t, t2)      # ikinci: ipten kayar, iner
    if t > t2-.92: asker(K, k, 'g_inen', IPX+7+14*float(sg(t, t2+.34, t2+.80)), y2, ZB*1.10, t, cok=c2, egil=.05*math.sin((t-t2)*5)*(t < t2), rot=.03*math.sin(t*6)*(t < t2), maske=cik_, bak=(-.6, -.7) if t < t2+.2 else (-1., .1), temas=.8*float(sg(t, t2-.25, t2)), zipla=0)
    t3_ = t2+.16; v = float(sg(t, t3_, t3_+.34)); s3 = .10*math.sin((t-t3_)*6.5)*math.exp(-1.1*max(0, t-t3_))      # üçüncünün bacakları: ağızdan sarkar, sallanır, ipi bulur
    if v > 0: asker(K, k, 'g_kral_5', IPX-36, 1003+82*v+30*float(gir((t-t3_-.62)/.7)), ZB, t, rot=s3*.5, egil=-s3, maske=cik_, temas=0., ton=(.92, .92, .95))
    t1 = tKON+KON[0]; w = t-t1-.30; x1 = IPX-10-(206*(w-.14*(1-math.exp(-w/.14))) if w > 0 else 0.); f1 = 9.2*max(0., w); yu = float(sg(w, 0, .2)); y1 = ZEM+6-(110*(1-kis((t-t1+.36)/.36))**1. if t < t1 else 0.)      # birinci: yere basar, bekçinin önünden parmak ucunda geçer
    asker(K, k, 'g_kral_3', x1, y1, ZB*1.04, t, kos=.75*yu, faz=f1, egil=.10*yu+.05*cokus(t, t1), cok=cokus(t, t1), bas=-.05*yu, ayna=True, bak=(.95, .45) if x1 > BEKX-60 else (-1., .1), temas=.8*float(sg(t, t1-.15, t1)), zipla=.022, maske=None)
    isik(F, k, [(556, 1004, 78, 1.25*fl), (556, 1150, 135, .62*fl), (552, 1284, 120, .55*fl)], .86); return K, k
# ---------- 3. kapı: C02'nin altın kemeri, içeriden
KEM = [((px-960)/6+708, (py-540)/6+425) for px, py in ((680, 882), (668, 760), (655, 700), (650, 500), (665, 380), (700, 300), (760, 230), (850, 190), (950, 178), (1030, 185), (1110, 215), (1180, 265), (1215, 320), (1235, 400), (1250, 480), (1255, 600), (1262, 700), (1265, 884))]
tYZ = tUYK-.04                                         # kapıdan yüze kesme
def kam_kapi(t): x, y, z = yol(t, [(tKP, (712, 446, 4.75)), (tAKIN, (710, 444, 4.95), io), (tYZ, (708, 440, 5.15), io)]); a, b = el(t, 1.7, 9); s_ = O.sars(t, [(tKAP+.02, 5.), (A('N02@içeriden'), 7.), (tACT, 12.)]); return x+(a+s_[0])/z, y+(b+s_[1])/z, z
def parmaklik(t): return kis(.13*O.vur(t, tKAP+.02, .16, 0, .22)+.25*O.vur(t, A('N02@içeriden'), .18, 0, .18)+.64*O.vur(t, tACT-.26, .26, .0, .02), 0, 1.02)
YH, BB = 404., 82.                                      # göz çizgisi; kemerin altındaki insan boyu
_ad = ('g_kral_1', 'g_kral_5', 'g_kral_3', 'g_asker_3', 'g_kral_2', 'g_kral_4', 'g_kral_1', 'g_kral_3', 'g_asker_3', 'g_kral_5'); ORDU = []
for _i in range(20):
    for _j, _l in enumerate((-23., 1., 24.) if _i % 2 else (-14., 13.)): ORDU.append((_ad[(_i*3+_j*4) % 10], _l+3.5*math.sin(_i*2.3+_j*4.1), 1.07+.115*_i+.035*_j+.02*math.sin(_i*5.1+_j), (_i*2+_j) % 3 == 0, _i*1.9+_j*2.6, .96+.07*math.sin(_i*3.3+_j*1.7)))
def zincir(F, kam, x, y0, y1, t, tit=0., isk=1.):
    X, Y, z = kam; q = z*S; n = int((y1-y0)/3.4)
    for i in range(n): v = i/max(1, n); yy_ = y0+(y1-y0)*v; dx = tit*math.sin(v*math.pi)*math.sin(t*46+v*9); c = np.array(((x+dx-X)*q+W/2, (yy_-Y)*q+H/2)); a = np.linspace(0, 2*math.pi, 16); r = np.array((1.15, 2.3) if i % 2 else (.45, 2.3))*q; P = c+np.stack([np.cos(a), np.sin(a)], 1)*r; cizgi(F, P, 1.35*q, (.06, .05, .07), 1.); cizgi(F, P, .75*q, tuple(np.array((.34, .60, .76))*isk), 1.)
CEK = (tKAP+.02, A('N02@içeriden'), tACT-.26); MAK = (775., 384., 7.4)      # üç çekiş; kemerin omuzundaki makara
def cekme(t):
    """0: elleri zincirde yukarıda, 1: çekmiş, geriye yatmış"""
    a, b, c = CEK; return max(O.vur(t, a, .17, 0, .05)*(1-float(sg(t, b-.20, b-.03))), O.vur(t, b, .18, 0, .05)*(1-float(sg(t, c-.19, c-.02))) if t > b-.02 else 0., O.vur(t, c, .27, 0, .05) if t > c-.02 else 0.)
def zincir_yol(F, kam, P, kay, isk=1.):
    """çizgi boyunca akan zincir. kay: şimdiye dek çekilen boy (dünya); baklalar yolun ucuna doğru kayar"""
    X, Y, z = kam; q = z*S; P = np.asarray(P, np.float64); d = np.r_[0., np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; a = np.linspace(0, 2*math.pi, 16)
    for i, v in enumerate(np.arange((kay % 7.6)-7.6, d[-1], 3.8)):
        if v < 0: continue
        x, y = np.interp(v, d, P[:, 0]), np.interp(v, d, P[:, 1]); x2, y2 = np.interp(min(v+1.5, d[-1]), d, P[:, 0]), np.interp(min(v+1.5, d[-1]), d, P[:, 1]); x1, y1 = np.interp(max(v-1.5, 0), d, P[:, 0]), np.interp(max(v-1.5, 0), d, P[:, 1]); th = math.atan2(y2-y1, x2-x1); u = np.stack([np.cos(a)*2.55, np.sin(a)*(1.35 if i % 2 else .5)], 1); c, s = math.cos(th), math.sin(th); L = (np.stack([x-X+u[:, 0]*c-u[:, 1]*s, y-Y+u[:, 0]*s+u[:, 1]*c], 1))*q+(W/2, H/2); cizgi(F, L, 1.6*q, (.05, .04, .06), 1.); cizgi(F, L, .85*q, tuple(np.array((.36, .64, .82))*isk), 1.)
def yumruk(F, kam, x, y, th, isk, r=4.3):
    """zinciri kavrayan yumruk"""
    X, Y, z = kam; q = z*S; a = np.linspace(0, 2*math.pi, 28); c, s = math.cos(th), math.sin(th); T = lambda u, v: np.stack([(x-X+u*c-v*s)*q+W/2, (y-Y+u*s+v*c)*q+H/2], 1); P = T(np.cos(a)*r*1.08*(1+.06*np.cos(3*a)), np.sin(a)*r*.86)
    cv2.fillPoly(F, [np.round(P*8).astype(np.int32)], tuple(float(v) for v in np.array((.70, .68, .74))*isk), cv2.LINE_AA, 3); cizgi(F, P, 1.15*q, (.05, .04, .06), 1.); [cizgi(F, T(np.array((u, u+.25, u)), np.array((-r*.62, 0., r*.55))), .62*q, (.08, .06, .09), .9) for u in (-r*.52, 0., r*.52)]
def cekici(K, k, t, fl):
    """kapıyı içeriden açan: yana dönük, ayakları açık, geriye yatmış; her çekişte dizleri kırılır, elleri göğsünden beline iner, zincir makaradan akar, boşu ayağının dibine yığılır"""
    F = K[0]; X, Y, z = k; c = cekme(t); ce = 104*parmaklik(t); ad = 'sN_ceken'; p = parca(ad); L, yt, h = iskelet(ad); sc = 112./h; x, y = 803., 494.; P, Q = kukla_(ad, t, egil=-(.16+.24*c), cok=.12+.46*c)
    hx, hy, _ = O.tasi(P, Q, 545., 694.); dx, dy = 5-7*c, -9+22*c; ex, ey, _ = O.tasi(P, Q, 561., 716.); P = P+[(545., 694.), (550., 691.), (541., 698.), (561., 716.)]; Q = Q+[(hx+dx, hy+dy), (hx+dx+5, hy+dy-3), (hx+dx-4, hy+dy+4), (ex-2*c, ey-5+12*c)]
    px, py = x-(p.mil[0]-L[0][1])*sc, y+(p.mil[1]-yt)*sc; dun = lambda v: np.array((px-(v[0]-p.mil[0])*sc, py+(v[1]-p.mil[1])*sc)); H0 = dun((hx+dx, hy+dy)); isk = np.array((.62, .70, .84), f32)*fl; M0 = np.array(MAK[:2]); r = MAK[2]; e = (H0-M0)/np.linalg.norm(H0-M0); n = np.array((e[1], -e[0])); T1 = M0+r*n; H1 = H0+(T1-H0)/np.linalg.norm(T1-H0)*(13+15*(1-c))
    for fx, g_ in ((x-1, 13.), (x+34, 11.)): F *= (1-.62*np.exp(-((((xx-W/2)/(z*S)+X-fx)/g_)**2+(((yy-H/2)/(z*S)+Y-y-.5)/2.4)**2)))[..., None]      # ayak dibinde temas karanlığı
    o = dun(O.tasi(P, Q, 531., 694.)[:2]); d_ = (o+H1)/2+np.array((3., 7.-4*c)); kol = (egri(np.array([o, d_, H1]), 24)-(X, Y))*z*S+(W/2, H/2); cizgi(F, kol, np.linspace(10.5, 7.6, 24)*z*S, (.05, .04, .06), 1.); cizgi(F, kol, np.linspace(7.8, 5.2, 24)*z*S, tuple(np.array((.16, .42, .66))*isk/.8), 1.); cizgi(F, kol+(-1.2*z*S, -1.4*z*S), np.linspace(2.2, 1.4, 24)*z*S, tuple(np.array((.34, .70, .92))*isk/.8), .85, uc=(.2, .2))      # öteki kolu: zincirin yukarısını tutar
    koy(K, p, px-2.2/z, py-1.2/z, k, sc, ayna=True, dolu=((.14, .46, 1.0), 1.), kukla=(P, Q), bul=.6); koy(K, p, px, py, k, sc, ayna=True, ton=isk, kukla=(P, Q))
    # makara: taşa çakılı tekerlek, beş delikli; dönüşü akan zincirle aynı
    tk = lambda q_, r_, n_=40: (M0+np.stack([np.cos(q_), np.sin(q_)], 1)*r_-(X, Y))*z*S+(W/2, H/2); a = np.linspace(0, 2*math.pi, 48); cv2.fillPoly(F, [np.round(tk(a, r+2.4)*8).astype(np.int32)], (.035, .03, .04), cv2.LINE_AA, 3); cv2.fillPoly(F, [np.round(tk(a, r)*8).astype(np.int32)], tuple(float(v) for v in np.array((.10, .24, .36))*isk/.7), cv2.LINE_AA, 3); cizgi(F, tk(a, r-.6), 1.5*z*S, tuple(np.array((.34, .62, .80))*isk/.7), 1.); don = ce/r
    for i in range(5): c_ = M0+(r*.56)*np.array((math.cos(don+i*1.2566), math.sin(don+i*1.2566))); cv2.fillPoly(F, [np.round(((c_+np.stack([np.cos(a), np.sin(a)], 1)*1.45-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], (.03, .025, .035), cv2.LINE_AA, 3)
    a0 = math.atan2(n[1], n[0]); yay = [M0+r*np.array((math.cos(q), math.sin(q))) for q in np.linspace(-math.pi*1.02, a0, 12)]; sol = [np.array((M0[0]-r-1.5, 401.))]; kuy = egri(np.array([H0, H0+(-1.5, 14.), (H0[0]-5, 474.), (x-15, 489.)]), 20); yig = [np.array((x-17+(10+.05*ce)*math.cos(q)*(1-.05*q), 491.5+(2.6+.018*ce)*math.sin(q)-.35*q)) for q in np.linspace(0, 2*math.pi*(1.2+.018*ce), 40)]
    zincir_yol(F, k, sol+yay+[T1, H1, H0]+list(kuy[1:])+yig, ce+1.2*math.sin(t*40)*math.exp(-9*max(0, t-tACT))*(t > tACT), float(isk[1])/.72); th = math.atan2(e[1], e[0]); yumruk(F, k, *H1, th, isk); yumruk(F, k, *H0, th, isk)
def kapi(t):
    """içerideki zırhlı zinciri çeker, parmaklık üç çekişte kalkar; ardında bekleyen meşaleler ve miğferler sıra sıra bize akar, ışık yerde uzar"""
    k = kam_kapi(t); X, Y, z = k; K = lev('156v_z', k); F, E = K; ph = parmaklik(t); m = poli(k, KEM); fl = titrek(t, 2); F[:] = gece(F, .92)*.62; E[..., 0] *= .55; w = t-tAKIN; yol_ = .92*(w-.22*(1-math.exp(-w/.22))) if w > 0 else 0.; ac = float(sg(ph, .05, .95))
    wx, wy = (xx[::4, ::4]-W/2)/(z*S)+X, (yy[::4, ::4]-H/2)/(z*S)+Y; sh = np.zeros(wx.shape, f32); L = []
    for i, (ad, l, d0, mes, fz, bo) in enumerate(ORDU):
        d = d0-yol_
        if d < .20: continue
        s = 1/d; x = 706+l*s+(math.copysign(19*(s-1.10)**1.20, l) if s > 1.10 else 0.); y = YH+.90*BB*s; L.append((d, ad, x, y, BB*s*bo, mes, fz, l, s))
    yak = kis(yol_/1.1); G = np.exp(-((wx-706)/(48+np.clip(wy-480, 0, None)*(1.05+1.2*yak)))**2)*np.exp(-np.clip(wy-480, 0, None)/(170+160*yak))*(wy > 476)*(.45+1.0*ac)*fl      # ışık kapıdan bize doğru uzar
    for d, ad, x, y, b, mes, fz, l, s in L:
        if d < 1.05: X0, Y0, q = (x-X)*z*S/4+W/8, (y-Y)*z*S/4+H/8, b*z*S/4; e = (x-706)/b*.25; cv2.fillPoly(sh, [np.round(np.array([(X0-.11*q, Y0), (X0+.11*q, Y0), (X0+(.24+e)*q, Y0+.95*q), (X0-(.24-e)*q, Y0+.95*q)])*8).astype(np.int32)], .75, cv2.LINE_AA, 3)
    sh = cv2.GaussianBlur(sh, (0, 0), 2.2*max(.5, S)); G = cv2.resize((G*(1-sh)).astype(f32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]; F *= 1+G*np.array((.4, 2.2, 5.2), f32); F += G*np.array((.020, .085, .205), f32); Dv = np.exp(-(((xx-W/2)/(z*S)+X-706)/(95+150*yak))**2-(((yy-H/2)/(z*S)+Y-430)/(90+60*yak))**2)*(ac*.75+.9*yak)*fl; F *= 1+Dv[..., None]*np.array((-.25, .55, 2.0), f32)      # meşale ışığı taşa vurur
    F *= (1-m)[..., None]; gx = np.exp(-(((xx-W/2)/(z*S)+X-706)/52)**2-(((yy-H/2)/(z*S)+Y-418)/46)**2); F += (m*gx*fl*(.42+.35*ac))[..., None]*np.array((.035, .115, .27), f32); E[..., 0] *= 1-m
    def biri(q):
        d, ad, x, y, b, mes, fz, l, s = q; hiz = float(sg(t, tAKIN-.05, tAKIN+.25)); yk = kis((1.9-d)/1.1); g = b*z; bul = min(8., (g-950)/90) if g > 950 else 0.; ton_ = np.array((.44, .52, .66), f32)*(.50+.62*yk)*fl; ay_ = l < 0
        r = asker(K, k, ad, x, y, b, t, kos=hiz, faz=(t-tAKIN)*10.5+fz, egil=(.10 if ad != 'g_asker_3' else .02)*hiz*(1 if l < 0 else -1)*.5, ayna=(ad in ('g_kral_4', 'g_kral_5', 'g_asker_3')) == ay_, ton=ton_, kenar=((.16, .52, 1.12), -2.2*math.copysign(1, l)*min(2.2, g/420), -2.6*min(2.2, g/420)), maske=m if d > 1.0 else None, bul=bul, temas=.75 if d < 1.05 else 0., bak=(0., .1) if g > 330 else None)
        if mes and r is not None:                         # meşale kolu omuzdan kalkar; adam öne gelip bulanıklaşınca da elinde kalır (bir karede kaybolmaz)
            sc = b/235; ox, oy = x-.10*b*(1 if ay_ else -1), y-.80*b; rt = (.16+.09*math.sin(t*9+fz))*(1 if l < 0 else -1); koy(K, 'g_mesale', ox, oy, k, sc, rot=rt, ton=ton_*1.25, maske=m if d > 1.0 else None, bul=bul); u = ates.uc(ox, oy, rt, sc)
            if d <= 1.0 or m[int(kis((u[1]-Y)*z*S+H/2, 0, H-1)), int(kis((u[0]-X)*z*S+W/2, 0, W-1))] > .5: alevli(K, k, *u, t+fz, 44*sc, 1., -.35*hiz, .85)
    L.sort(key=lambda q: -q[0]); [biri(q) for q in L if q[0] > 1.0]
    if ph < 1.01: koy(K, 'sC_parmaklik', 707.5, 478-104*ph, k, 1., maske=m, ton=(.60, .72, .92), rot=.004*math.sin(t*60)*math.exp(-max(0., t-tACT)*9)*(t > tKAP))
    cekici(K, k, t, fl)
    [biri(q) for q in L if q[0] <= 1.0]; O.toz(F, k, 707, 484, t, tACT, en=90, yuk=18, n=12, sure=.9, guc=.35, renk=(.30, .44, .60), tohum=3); return K, k
# ---------- 4. uyuyan yüz
tYG = tSEH-.10                                         # yüzden şehre kesme
@functools.lru_cache(1)
def _gogus():
    """arkada atın beyaz göğsü: netlik dışında, ışığın ve gölgenin düştüğü perde"""
    k = (428., 962., 10.5); K = zemin(k, None); koy(K, 'g_at_kapali', kam=k); return cv2.GaussianBlur(K[0], (0, 0), 7*S)
def _bas_yeri(p, xs, ys, x, y, sc, rt):
    """ekran pikselinden başın kendi ölçüsüne: gölge ve tarama başla birlikte döner"""
    c, s = math.cos(rt), math.sin(rt); X, Y = xs/S-x, ys/S-y; return p.mil[0]+(X*c+Y*s)/sc, p.mil[1]+(-X*s+Y*c)/sc
BOYUN = [(853, 1027), (868, 1033), (875, 1036.5), (872.5, 1042), (873, 1048), (877, 1054), (850, 1054), (848, 1040)]
_b = [(850.8, 1001.5, 6.2, .55), (850.6, 1005., 6.6, .60), (850.8, 1008.5, 6.4, .62), (851.2, 1012., 7.4, .62), (851.8, 1015.5, 8.6, .66), (852.6, 1019., 9.2, .70), (853.8, 1022.5, 9.0, .74), (855.4, 1026., 8.6, .80), (857.6, 1029.4, 8.2, .86), (860.6, 1032.6, 7.6, .90), (864.2, 1035.4, 6.8, .92)]
YANAK = [([(a_+u*l_, b_+3.1*u*e_+.9*math.sin(math.pi*u)) for u in np.linspace(0, 1, 9)], e_) for a_, b_, l_, e_ in _b]      # yanağın altından çeneye inen tarama: oymadaki gibi eğik, uca doğru incelir
def _yuz_isle(gv, p, x, y, sc, rt, T):
    """düz mine yüze hacim: şapkanın ve yanağın gölgesi, çene altı, göz çukuru, tarama; boynu da burada (başın altında kalır)"""
    F = gv[0]; q = lambda P: np.array([T(*v) for v in P])*S; A_, B_ = _bas_yeri(p, xx, yy, x, y, sc, rt); mx = F.max(2); ten = cv2.GaussianBlur((np.clip((F.min(2)-.36)*7, 0, 1)*np.clip(1-(mx-F.min(2)-.10)*8, 0, 1)*(A_ > 848)*(B_ < 1041)).astype(f32), (0, 0), .8*S)
    G = lambda a, b, ra, rb: np.exp(-((A_-a)/ra)**2-((B_-b)/rb)**2); k_ = np.clip(.52*np.exp(-np.clip(A_-849.5-.10*np.abs(B_-1010), 0, None)/5.2)+.34*np.exp(-np.clip(B_-986.5, 0, None)/5.)+.40*np.clip((B_-1029+.42*(A_-862))/9, 0, 1)+.26*G(859, 1019, 6, 9)+.24*G(868, 1000.5, 8, 3.2)+.18*G(874, 1016.5, 2.6, 4), 0, .80)
    F *= 1-(ten*k_)[..., None]*np.array((.70, .86, .94), f32); C = np.zeros((H, W), f32)[..., None].repeat(3, 2)
    for P, e_ in YANAK: cizgi(C, q(P), .62*sc*S*e_*.55, (1., 1., 1.), .85, uc=(.5, .15))
    for i in range(4): cizgi(C, q([(866+1.6*i, 1034.5+.4*i), (864.5+1.6*i, 1036.6+.3*i)]), .26*sc*S, (1., 1., 1.), .7)
    F *= 1-(C[..., 0]*ten)[..., None]*np.array((.62, .74, .80), f32)
MIGFER = [(-.30, .60), (-.36, .50), (-.41, .30), (-.43, .10), (-.41, -.08), (-.35, -.27), (-.21, -.43), (.0, -.50), (.22, -.46), (.38, -.29), (.45, -.04), (.43, .20), (.52, .42), (.36, .52), (.52, .66), (.86, .84), (1.12, 1.4), (1.2, 2.3), (-.70, 2.3), (-.66, 1.5), (-.56, 1.0), (-.38, .74)]
SORGUC = [(-.30, -.40), (-.36, -.56), (-.22, -.73), (.06, -.83), (.34, -.79), (.60, -.57), (.75, -.20), (.79, .20), (.76, .58), (.66, .70), (.60, .40), (.555, .06), (.46, -.20), (.20, -.40), (-.08, -.42)]
GOZLUK = [(-.37, -.01), (-.26, -.065), (-.13, -.02), (-.10, .03), (-.20, .055), (-.34, .05)]
def miger_golge(t, u):
    """sorguçlu miğfer, omuz ve boğaza uzanan kılıcın gölgesi (0..1). Miğferin burunluğu var, dudağı yok; nöbetçiden büyük"""
    m = np.zeros((H, W), np.uint8); q = 520.*S; cx, cy = (1520+430*(1-u)-7*math.sin(t*3))*S, (470+40*(1-u))*S; k_ = float(sg(u, .55, .98)); dol = lambda P: cv2.fillPoly(m, [np.round((np.asarray(P)*q+(cx, cy))*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    c = lambda P, n=150: egri(np.array(P+P[:1], np.float64), n); sr = c(SORGUC, 220); d = np.linalg.norm(sr-(0., .05), axis=1); sr = sr*(1+.030*np.abs(np.sin(np.arange(len(sr))*.62))*(d > .66))[:, None]; dol(c(MIGFER)); dol(sr); cv2.fillPoly(m, [np.round((c(GOZLUK)*q+(cx, cy))*8).astype(np.int32)], 0, cv2.LINE_AA, 3)
    el_ = np.array((-.56+.10*(1-k_), 1.02)); a = math.radians(-138+34*(1-k_)); y_ = np.array((math.cos(a), math.sin(a))); n = np.array((-y_[1], y_[0])); dol([el_+y_*r+n*w for r, w in ((-.10, .030), (.05, .030), (.10, .046), (.34, .040), (.52, .056), (.64, .040), (.76, .0), (.64, -.040), (.52, -.056), (.34, -.040), (.10, -.046), (.05, -.030), (-.10, -.030))]); dol(egri(np.array([(-.30, .84), (-.52, .90), (-.66, .96), (-.65, 1.08), (-.52, 1.13), (-.20, 1.20), (-.30, .84)]), 60)+(el_-(-.56, 1.02)))      # yaprak ağızlı kısa kılıç: çapraz siperi yok (haç okunmasın)
    return m.astype(f32)/255
def yuz(t):
    """uyur, soluk alır; meşale ışığı yaklaşır; arkasından yükselen miğferli birinin gölgesi önce atın göğsüne, sonra yüzüne düşer (gölgenin yüzü yok: miğfer, sorguç, kılıç); gözü açılır; kes"""
    F = _gogus().copy(); K = (F, kara()[1]); n = math.sin(2*math.pi*(t-tYZ)/2.4); yk = float(sg(t, tYZ-.1, tGOL-.1)); fl = titrek(t, 4); uy = O.vur(t, tUYAN, .09, 0, .08); p = parca('sK_bekci_bas'); sc = 7.7*(1+.012*(t-tYZ)); rt = .215+.012*n-.10*kis(uy); x, y = 760+4*n, 820-5*n-16*kis(uy); sag = np.clip((xx/W-.10)*1.2, 0, 1)[..., None]
    u = cik((t-tGOL+.16)/.75); m = cv2.GaussianBlur(miger_golge(t, u), (0, 0), 6.*S)[..., None]*float(sg(t, tGOL-.18, tGOL-.06))
    isk = np.array((.66, .60, .58), f32)*(1-.45*yk)+np.array((.16, .50, 1.02), f32)*yk*fl*(.35+.75*sag); F *= isk*(1-.84*m)
    c, s = math.cos(rt), math.sin(rt); T = lambda a, b: (x+((a-p.mil[0])*c-(b-p.mil[1])*s)*sc, y+((a-p.mil[0])*s+(b-p.mil[1])*c)*sc); bo = np.array([T(*q) for q in egri(np.array(BOYUN+BOYUN[:1], np.float64), 60)])*S; bm = np.zeros((H, W), np.uint8); cv2.fillPoly(bm, [np.round(bo*8).astype(np.int32)], 255, cv2.LINE_AA, 3); bm = bm.astype(f32)[..., None]/255
    gv = kara(); gv[0][:] = bm*np.array((.40, .35, .37), f32); [cizgi(gv[0], np.array([T(a_, 1037+2.7*i), T(a_+9-.7*i, 1039.4+2.7*i)])*S, .30*sc*S, (.13, .10, .12), .8, uc=(.3, .1)) for i, a_ in enumerate((857, 856, 855, 855, 856))]; koy(gv, p, x, y, KAM1, sc, rot=rt); al = np.maximum(np.clip(_ortu(p, x, y, sc, rt), 0, 1), bm[..., 0])[..., None]; ex, ey = T(865., 1006.); en = 14.5*sc; _yuz_isle(gv, p, x, y, sc, rt, T)
    if uy < .98: goz_kapa(gv, ex, ey, en*1.06, 1-kis(uy), 1, rt, ten=(.70, .68, .73))
    if uy > .02: b_ = O.gec(t, [(tUYAN-1, (.2, .9)), (tUYAN+.05, (1., -.35))], .08, 0, .05); goz(gv, ex+2, ey+1, en*.98, b_, kirp=1-kis(uy), rot=rt+.05, acik=.62, ustkapak=(.72, .70, .75), cizgi_=.8)
    g2 = np.roll(m, int(-90*S), 1); isk2 = np.array((.78, .70, .66), f32)*(1-.40*yk)+np.array((.14, .46, .96), f32)*yk*fl*(.30+.85*sag); F *= 1-.45*cv2.GaussianBlur(np.roll(al[..., 0], (int(26*S), int(34*S)), (0, 1)), (0, 0), 20*S)[..., None]; F *= 1-al; F += gv[0]*isk2*(1-.60*g2)
    sil = np.clip(al-np.roll(al, int(-6*S), 1), 0, 1); F += sil*np.array((.10, .40, .95), f32)*yk*fl*(1-.5*g2)*.9      # yüzünün önünde ateş çizgisi
    if uy > .02: isik_noktasi(F, ex+en*.20, ey-en*.06, 6, 1.1*kis(uy)*fl, (.12, .48, 1.)); isik_noktasi(F, ex+en*.02, ey+en*.04, en*.42, .20*kis(uy), (.8, .85, .95))
    return K, KAM1
def _ortu(p, x, y, sc, rot): D = kara(); koy(D, p, x, y, KAM1, sc, rot=rot, dolu=((1., 1., 1.), 1.)); return D[0][..., 0]
# ---------- 5. yangın
KY = (440., 300., 2.20); ATX, ATY = 722., 819.           # at önde, sağda: kentin yanışına bakar gibi
KULE = [(483, 258), (570, 258), (570, 330), (563, 330), (563, 414), (517, 414), (517, 330), (483, 330)]
def kam_yan(t): x, y, z = yol(t, [(tYG, KY), (tYBIT, (446, 292, 2.10), lambda u: u)]); a, b = el(t, 1.6, 13); s_ = O.sars(t, [(tKULE+.62, 9.)]); return x+(a+s_[0])/z, y+(b+s_[1])/z, z
ALV = [(1, 128, 478, .40, .55), (3, 222, 414, .44, .35), (5, 322, 462, .36, .75), (2, 392, 380, .54, .15), (4, 462, 470, .46, .60), (6, 610, 440, .42, .30), (3, 52, 566, .50, .95), (2, 268, 556, .46, 1.05), (4, 408, 574, .54, .90), (6, 520, 570, .48, 1.15), (1, 20, 420, .38, 1.2), (5, 170, 575, .44, .7), (2, 868, 330, .60, .5), (1, 934, 318, .55, .9), (3, 800, 352, .40, .2)]      # (çizim, x, y, ölçek, tutuşma gecikmesi)
DMN = [(3, 120, 400, 1.9, .0), (1, 262, 360, 1.7, .9), (4, 392, 330, 1.7, .5), (2, 512, 350, 1.9, 1.6), (3, 640, 320, 1.8, .3), (1, 40, 300, 1.8, 2.0), (4, 780, 260, 1.7, 1.2), (3, 360, 220, 2.0, 2.3), (2, 200, 200, 2.1, 1.4), (1, 560, 200, 1.9, 2.6), (4, 90, 170, 1.9, .7), (3, 700, 190, 1.9, 1.9), (3, 880, 300, 2.0, .8), (1, 450, 130, 2.0, .2), (2, 930, 220, 2.2, 2.1), (4, 280, 110, 2.0, 1.7)]
KX, KY_, KS = 548., 418., 1.42                         # kulenin dibi ve boyu (bu planda öne çıkar)
KBS, KGS, KTY = .84, .74, 302.                         # başın ve gövdenin ölçeği, başın oturduğu çizgi
KIRIK = (('sN_burc_a', .02, -115., -20., -2.7, .75, (2, -26, .36)), ('sN_burc_c', .07, 92., -34., 2.3, .55, (4, 26, .34)), ('sN_burc_b', .12, -24., -8., 1.2, 1.35, (5, 0, .42)))      # (parça, kopma, yatay hız, ilk dikey hız, dönme hızı, bize doğru büyüme, tepesindeki alev)
def kalas(F, k, x, y, L, w, th, isk):
    """kırık kalas: iki ucu kıymıklı ince tahta"""
    X, Y, z = k; q = z*S; c, s = math.cos(th), math.sin(th); P = np.array([(-L, -w), (L-3, -w*1.1), (L, -w*.4), (L-2.6, w*.1), (L+1.4, w*.7), (L-4, w), (-L+2, w*1.05), (-L-1.6, w*.4), (-L+1.6, -.1*w), (-L, -w)]); P = np.stack([(x-X+P[:, 0]*c-P[:, 1]*s)*q+W/2, (y-Y+P[:, 0]*s+P[:, 1]*c)*q+H/2], 1); cv2.fillPoly(F, [np.round(P*8).astype(np.int32)], tuple(float(v) for v in np.array((.05, .12, .26))*isk), cv2.LINE_AA, 3); cizgi(F, P, .55*q, (.16, .50, .95), .95)
def kule(K, k, t, fl):
    """mazgallı taş kule: tepesi tutuşur; başı üç parçaya kopar, parçalar ayrı ayrı dönerek öne düşer, kalaslar savrulur, gövdesi çöker; dibinden ve başından duman, kıvılcım"""
    w = t-tKULE; X, Y, z = k; y = float(sg(t, tSEH+.5, tYAN+.6)); isk = np.array((.66, .66, .72), f32)*(1-.35*y)+np.array((.0, .30, 1.05), f32)*y*fl; tit = .007*math.sin(t*31)*float(sg(w, -.7, 0)); r_ = np.random.default_rng(8)
    if w < .75: koy(K, 'sN_burc_g', KX, KY_+64*KS*gir(kis((w-.08)/.62)), k, KGS, rot=tit, sy=1.16-.62*gir(kis((w-.06)/.62)), ton=isk, maske=np.clip((KY_+3-((yy-H/2)/(z*S)+Y))*z*S, 0, 1))
    def puf(L):                                        # kopan başın çevresini saran duman
        for n, dx, dy, sc, g in L:
            v = kis((w-g)/1.0); a = .78*float(zrf_(w, g, .12, .42, .75))
            if a > .02: koy(K, f's_duman_{n}', KX+dx*(.4+1.2*v), KTY-26+dy*v, k, sc*(.35+.95*v), ayna=dx > 0, rot=.6*v*(1 if dx > 0 else -1), a=a, bul=(1.2+3*v)*S, ton=np.array((.30, .33, .46), f32)*fl)
    puf(((3, -44, -30, .60, .0), (1, 40, -46, .56, .04), (2, -6, -70, .62, .08)))
    alv = lambda n, x, y_, sc, i, a: SB.alev(K, n, x, y_, k, sc*KS, t*1.3, 40+i, a)
    if w < .02:
        for i, (_, _, _, _, _, _, (n, dx, sc)) in enumerate(KIRIK): u = float(sg(t, tSEH+.55+i*.18, tYAN+.35+i*.15)); alv(n, KX+dx, KTY-34, sc*(.3+.7*u), i, min(1., u*2)) if u > .02 else None      # alev dişlerin ardında: mazgallar önünde seçilir
        koy(K, 'sN_burc', KX, KTY, k, KBS, rot=tit, ton=isk*1.2)
    else:
        for i, (ad, g, vx, vy, vr, bu, (n, dx, sc)) in enumerate(KIRIK):
            v = max(0., w-g); p = parca(ad); x, y_ = KX+(p.mil[0]-71.1)*KBS+vx*v, KTY+(p.mil[1]-150)*KBS+vy*v+470*v*v; a = 1-float(sg(v, .50, .62))
            if a <= .01 or y_ > KY_+70: continue
            alv(n, x-.25*vx*v, y_-12, sc*(1-.35*v/.6), i, a*(1-float(sg(v, .30, .55)))); koy(K, p, x, y_, k, KBS*(1+bu*v/.6), rot=tit+vr*v, ton=isk*(1.2+.25*v), a=a)
    for i in range(9):                                 # kırık kalaslar: ayrı ayrı savrulur
        a_, b_, c_, d_ = r_.random(4); v = w-.02-.10*a_
        if v <= 0: continue
        x, y_ = KX+(i-4)*9.5+(i-4)*26*v+(b_-.5)*50*v, KTY-14-16*c_-(60+70*d_)*v+430*v*v
        if y_ < KY_+24: kalas(K[0], k, x, y_, 7.5+6*c_, 1.25+.5*a_, (-.5+1.0*b_)+(1 if i % 2 else -1)*(3+4*d_)*v, fl)
    puf(((4, -26, 54, .50, .10), (3, 30, 40, .46, .16), (1, 4, 96, .60, .24)))
    if w > .02: O.kivilcim(K[0], k, KX, KTY-22, t, tKULE+.03, n=60, hiz=260, sure=.95, r=2.3, tohum=9, aci=-1.57, yay_=3.0, guc=.8)
    r_ = np.random.default_rng(3)
    for i in range(34):                                # düşen taşlar
        a_, b_, c_, d_ = r_.random(4); v = w-.05-.34*a_
        if 0 < v < .9: x, yk = KX+(b_-.5)*56+(c_-.62)*120*v, KY_-120+80*d_-40*v+360*v*v
        else: continue
        if yk > KY_+30: continue
        q = (3+5*c_)*z*S; e = np.array(((x-X)*z*S+W/2, (yk-Y)*z*S+H/2)); th = d_*6+v*7; R = np.array([(math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))]); P = e+(np.array([(-1, -.6), (1, -.6), (1, .6), (-1, .6), (-1, -.6)])*q*.5) @ R; cv2.fillPoly(K[0], [np.round(P*8).astype(np.int32)], (.07, .13, .34), cv2.LINE_AA, 3); cizgi(K[0], P, 1.3*S, (.16, .55, 1.), .9)
def duman_(K, k, t, L, a):
    """kurşuni duman: önce yumuşak, koyu bir kütle, üstünde 170r'nin oyma kıvrımları soluk; dibi alevden biraz ısınır, yükseldikçe büyür, dağılır, kenarı yumuşar"""
    for i, (n, x, y, sc, fz) in enumerate(L):
        om = 4.2; p_ = ((t-tYG)/om+fz*.37+.35) % 1.; al = min(1., 1.7*math.sin(math.pi*p_)**.8)*a
        if al <= .02: continue
        p = parca(f's_duman_{n}'); r = (1-p_)*kis((y-60)/260., .15, 1.); X_, Y_ = x+22*math.sin(p_*2+i)+30*p_, y+66-190*p_; q = sc*(.72+.62*p_)*.62; ak = dict(rot=.22*math.sin(i*2.1)+.12*p_, ayna=bool(i % 2))
        koy(K, p, X_, Y_, k, q*1.16, a=al*.62, dolu=(tuple(np.array((.050, .046, .050), f32)+np.array((.0, .030, .105), f32)*r*titrek(t, i)), 1.), bul=(13+15*p_)*S, **ak)
        koy(K, p, X_, Y_, k, q, a=al*(.62-.34*p_), ton=np.array((.40, .37, .37), f32)+np.array((-.05, .06, .26), f32)*r*titrek(t, i), bul=(.8+3.2*p_)*S, **ak)
def yangin(t):
    k = kam_yan(t); X, Y, z = k; n = len(PEN); a, b = tSEH-.02, tYAN+.12; bas = lambda i: a+(b-a)*(RANK[i]/(n-1))**1.1; yan = [float(sg(t, bas(i), bas(i)+.10)) for i in range(n)]; K = zemin(k, yan, 1.9); F, E = K; koy(K, 'sN_kule_zemin', kam=k, ton=(.8, .8, .85)); [(koy(K, 'sN_burc_g', x_, 352., k, sc_*1.0, ton=(.60, .58, .64)), koy(K, 'sN_burc', x_, y_, k, sc_, ton=(.66, .64, .70))) for x_, y_, sc_ in ((868., 246., .98), (766., 268., .74))]; g = float(sg(t, tSEH, tYAN+.55)); g2 = float(sg(t, tYAN-.2, tYAN+1.0)); fl = titrek(t); wx, wy = (xx-W/2)/(z*S)+X, (yy-H/2)/(z*S)+Y
    gok = np.clip((330-wy)/330, 0, 1); F *= 1-.35*g2*gok[..., None]; F += (gok*np.exp(-((wx-380)/420)**2)*g2*fl)[..., None]*np.array((.02, .055, .20), f32)      # gök kızarır
    if g > 0: ates.kor(K, k, t, g=g, guc=.92); dz = ay.maske(k)*np.clip((345-wy)*.1, 0, 1); ay.yol(K, k, t*1.4, x=770, kay=770, renk=(.10, .38, 1.), y=((168, 332, 12, 60), (1000, 1118, 14, 26)), n=(46, 2), a=1.5*g*fl); F *= 1+(dz*g)[..., None]*np.array((-.30, .06, .72), f32)*fl
    isik(F, k, [(300, 430, 260, .30*g*fl), (560, 440, 200, .26*g*fl)], .92-.10*g); nz = .5+.5*np.sin(wx*.021+np.sin(wy*.03+t*.5)*1.6+t*.35)*np.sin(wy*.035+t*.8+np.sin(wx*.013)*2); c_ = (np.clip((400-wy)/330, 0, 1)**.8*(.62+.38*nz)*g2)[..., None].astype(f32); F *= 1-.90*c_; F += c_*(np.array((.050, .058, .125), f32)+np.array((.0, .05, .22), f32)*np.clip((wy-60)/330, 0, 1)[..., None]*fl)      # kurum: göğü ve tepeleri örter
    duman_(K, k, t, DMN[:7], g2)
    if g > 0: ates.sehir(K, k, t, g, isik=0)
    for i, ((x, y, w, h, gg), v) in enumerate(zip(PEN, yan)):
        if v > 0 and abs(x-X)*z < 1000 and abs(y-Y)*z < 600 and i % 2 == 0: u = float(sg(t, bas(i)+.05, bas(i)+.5)); ates.alev(K, k, ('k1', 'k3', 'k4', 'k5')[i % 4], t, x=x+w/2, y=y+h+1, olc=(.62+.25*_r2[i])*(.4+.6*u), g=u, tohum=i)
    kule(K, k, t, fl); F0 = F.copy(); em = F.max(2)
    for i, (nn, x, y, sc, ge) in enumerate(sorted(ALV, key=lambda q: q[2])):
        u = float(sg(t, tYAN-.15+ge*.7, tYAN+.45+ge*.7)) if ge > .1 else float(sg(t, tSEH+.5, tYAN+.3))
        if u > 0: SB.alev(K, nn, x, y+4, k, sc*(.35+.65*u)*(1+.05*gur(t, i, 2.)), t*1.25, i, min(1., u*2))
    df = np.clip(np.abs(F-F0).max(2)*7, 0, 1); df = cv2.GaussianBlur(df, (0, 0), 1.2*S)[..., None]; F *= 1+df*np.array((.25, .55, .55), f32)*fl; F += df*np.array((.0, .03, .10), f32); hl = cv2.resize(cv2.GaussianBlur(cv2.resize(df[..., 0], (W//8, H//8), interpolation=cv2.INTER_AREA), (0, 0), 5.5*S), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]; F += hl*np.array((.012, .070, .22), f32)*fl      # alevler kendi ışığını saçar
    duman_(K, k, t+.8, DMN[7:], g2); hale(F, k, yan, 1.2*(1-.7*g2), 7.)
    if t > tKULE+.40: O.kivilcim(F, k, KX-20, KY_-6, t, tKULE+.50, n=90, hiz=330, sure=1.2, r=2.8, tohum=5, aci=-1.57, yay_=2.6, guc=1.3); cb = float(zrf_(t, tKULE+.42, .30, .6, 1.2)); [koy(K, f's_duman_{n}', KX+dx, KY_+22-26*kis((t-tKULE-.42)/1.2), k, sc*(.5+.7*kis((t-tKULE-.42)/.9)), ayna=ay_, a=cb*.8, bul=1.6*S, ton=np.array((.34, .38, .52), f32)*fl) for n, dx, sc, ay_ in ((3, -46, .62, False), (1, 34, .56, True), (2, -4, .66, False))]
    ates.kivilcim(K, k, t, n=90, a=g2) if g2 > .1 else None
    A_ = kara(); koy(A_, 'g_at_acik', ATX, ATY, k, 1.); al = np.clip(A_[0].max(2)*0+cv2.GaussianBlur((A_[0].max(2) > .004).astype(f32), (0, 0), .8*max(.6, S)), 0, 1); D = kara(); koy(D, 'g_at_acik', ATX, ATY, k, 1., dolu=((1., 1., 1.), 1.)); al = np.clip(D[0][..., 0], 0, 1)      # at: soldaki ateş gövdesinde dalgalanır, sağı karanlık
    u = (wx-(ATX-125))/295; dal = .62+.24*np.sin(wy*.045+t*5.1+u*3)+.16*np.sin(wy*.11-t*8.3+u*7)+.10*gur(t, 3, 9.); Li = g*fl*np.clip(1.15-1.15*u, 0, 1.2)**1.2*np.clip(dal, .15, 1.2); nx = (A_[1][..., 1]-.5)*2.2; Li = Li*np.clip(1-nx*1.2, .35, 1.7); sil = np.clip(al-np.roll(al, int(7*S), 1), 0, 1); C = A_[0]*(np.array((.52, .44, .40), f32)*(1-.45*g)+Li[..., None]*np.array((.26, .74, 1.42), f32)); C += (sil*g*fl)[..., None]*np.array((.10, .42, .95), f32)*.8; F *= 1-al[..., None]; F += C*al[..., None]; E[..., 0] *= 1-al
    at_kp = max(O.zarf(t, tYBIT-1.05, .08, .06, .14), O.zarf(t, tYAN+.2, .07, .03, .12))
    for gx, gy, en in ((439, 698, 22), (483, 698, 17)): ex, ey = (ATX+gx-520-X)*z+960, (ATY+gy-1275-Y)*z+540; goz_kapa(K, ex, ey, en*z*.98, at_kp, 1, 0., ten=(.30, .52, .80)) if at_kp > .02 else isik_noktasi(F, ex-2, ey-2, 5, .8*g*fl, (.10, .42, 1.))
    return K, k
def kare(t):
    if t < tCUT: K, k = kapak(t); km = kam_kapak
    elif t < tKP: K, k = inis(t); km = kam_inis
    elif t < tYZ: K, k = kapi(t); km = kam_kapi
    elif t < tYG: K, k = yuz(t); km = None
    else: K, k = yangin(t); km = kam_yan
    F = parla(K[0], .84, 16, .34); return yolbul(F, km, t, 30, .5) if km is not None else F
