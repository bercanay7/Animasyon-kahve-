"""F1: altın masalın ilk yarısı (F01-F07). Yardımcılar: s_F1_halk (ipliği çeken Truvalılar), s_F_dinle (dinleyen üç yüz), s_F1_kol / s_F1_tapinak / s_F1_yuz (parça üretir)."""
from masal import *
from zaman import A, Z
import masal as M, oyun as O, portre as P, s_F1_halk as H_, s_F_dinle as D
# ---------- anlar
T0 = A('F01')-.28; tBIL, tKUR, tKUZ, tBEN, tSEV, tSON, tKAH, tYAN, tCEK, tVE = [A('F01@'+w) for w in ('bilirsiniz', 'kurnazların', 'kurnazı', 'Beni', 'sevmedi', 'Sonunda', 'kâhini', 'yanına', 'çekti', 've')]; tVE += .06
tBOS, tVER, tOLD, tGIT, tONUN, tISTE, tZAT = [A('F02@'+w) for w in ('Boş', 'verin', 'Öldürün', 'gitsin', 'onun', 'istediği', 'zaten')]
tKEZ, tTRU, tISR, tETT, tANL, tDED = [A('F03@'+w) for w in ('Bu', 'Truvalılar', 'ısrar', 'etti', 'anlat', 'dediler')]
tCIK = H_.tCIK                                       # ipliğin ucu dudaktan çıkar (ses)
HEV = (tISR, tETT, tANL); tPAN = tDED+.60; tKES = tPAN+.16      # tKES: gemi kareyi doldururken Truvalılardan denize düz kesme (gemi yerinde kalır, dünya değişir)
tEVE, tIST, tZAM, tYEL, tDEN, tKAL = [A('F04@'+w) for w in ('Eve', 'istiyorduk', 'zaman', 'yelken', 'deniz', 'kalkıyordu')]
tAPO, tSOR, tGEL, tRUZ, tKIZ, tKUR2, tETM, tDON, tICI, tBIR, tCAN, tISD = [A('F05@'+w) for w in ('Sonunda', 'sorduk', 'Gelirken', 'rüzgâr', 'kız', 'kurban', 'etmiştik', 'dönüş', 'içimizden', 'bir#2', 'can', 'istedi')]
tKIM, tCNI, tDDK, tODY, tKHN, tORT, tSUR, tKAH2, tON, tAGZ, tACM, tSNR, tISM, tSOY = [A('F06@'+w) for w in ('Kimin', 'canı', 'dedik', 'Odisseus', 'kâhini', 'ortaya', 'sürükledi', 'Kâhin#2', 'on', 'ağzını', 'açmadı', 'Sonra', 'isim', 'söyledi')]
tHER, tRAH, tNEF, tALD, tBNM, tADI = [A('F07@'+w) for w in ('Herkes', 'rahat', 'nefes', 'aldı', 'Benim', 'adımdı')]; tSON_ = A('F08')-.35
g_ = lambda t, a, s: kis((t-a)/s)
# ---------- sahne dünyası: masalın odysseus köşesi. Genç adam (620,600), boyu 900
PX, PY, PB = 620., 600., 900.
def por(K, kam, dx=0., dy=0., **k): X, Y, z = kam; return P.sinon(K, (PX+dx-X)*z+960, (PY+dy-Y)*z+540, PB*z, **k)
def dudak(sag=False, bas=0., nefes=0., dx=0., dy=0.): return P.yeri('sinon', (2*1256-1187, 1981) if sag else 'dudak', PX+dx, PY+dy, PB, bas=bas, nefes=nefes)[:2]      # dünya noktası
ek1 = lambda kam, Q: [((x-kam[0])*kam[2]+960, (y-kam[1])*kam[2]+540) for x, y in Q]
# ---------- Odysseus: arkasını kapatan biçim (bellekte), yerleşim, gülüş
SIL = [(1062, 437), (1062, 455), (1090, 490), (1125, 492), (1160, 520), (1165, 545), (1200, 563), (1215, 575), (1205, 610), (1195, 640), (1195, 655), (1225, 660), (1230, 678), (1240, 690), (1243, 705), (1245, 730), (1240, 750), (1240, 790), (1250, 808), (1310, 806), (1330, 800), (1310, 825), (1260, 850), (1215, 890), (1195, 950), (1195, 990), (1215, 1002), (1270, 985), (1300, 955), (1360, 930), (1480, 900), (1600, 885), (1690, 880), (1655, 850), (1600, 785), (1535, 710), (1530, 690), (1560, 690), (1600, 692), (1635, 680), (1638, 650), (1600, 648), (1580, 620), (1590, 580), (1610, 555), (1640, 490), (1635, 440), (1632, 300), (1635, 215), (1645, 200), (1700, 170), (1690, 60), (1655, 50), (1640, 110), (1600, 180), (1560, 172), (1500, 180), (1470, 200), (1475, 225), (1530, 235), (1575, 255), (1560, 270), (1500, 262), (1455, 250), (1400, 250), (1340, 290), (1300, 340), (1280, 390), (1235, 425), (1215, 450), (1180, 468), (1100, 465)]
@functools.lru_cache(1)
def od_ort(): p = resim('m_odysseus'); m = np.zeros((int(p.boy), int(p.en)), np.uint8); cv2.fillPoly(m, [np.round((np.array(SIL, float)-(p.x0, p.y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); p.ort = cv2.GaussianBlur(m, (0, 0), 1.2); return p
OX, OY, OS = 1430., 520., 1.10
def od_yer(p, sx=1., x=OX, y=OY, sc=OS): return x+(p[0]-1360)*sc*sx, y+(p[1]-540)*sc
def ody(K, kam, t, u=1., x=OX, y=OY, sc=OS, sx=1., rot=0., gul=0., **k):
    od_ort(); b = None
    if gul > 0: mx, my = od_yer((1286, 690), sx, x, y, sc); b = Bukum(lambda X, Y: ((lambda g: (g*13*sx*gul, -g*17*gul))(np.exp(-((X-mx)/30)**2-((Y-my)/24)**2))), 40)
    return ciz(K, 'm_odysseus', kam, u, x, y+2*math.sin(t*.8), sc=sc, sx=sx, rot=rot, ortu=1, bukum=b, **k)
# ---------- kamera
def kam_(t):
    """savrulma yok: F01'de ağır yaklaşma, "Beni"de düz kesme, tKES'te gemi üstünden düz kesme; gerisi ağır kayma"""
    ya = lambda u: float(sg(u, 0, 1)); L = [(T0, (960, 540, 1.)), (tBIL+.75, (990, 540, 1.02), io), (tKUZ+.30, (1345, 622, 1.72), io), (tBEN-.16, (1350, 625, 1.75), io), (tBEN+.04, (1262, 600, .84), kesme), (tVE, (1290, 604, .85), io), (tBOS+.45, (1215, 640, .905), io), (tKEZ-.40, (1200, 636, .93), io), (tKEZ+.70, (1285, 640, .84), io), (tKES-.10, (1310, 640, .85), io), (tKES+.10, (3040, 656, 1.), kesme), (tEVE+.90, (3800, 545, 1.), ya), (tDEN-.05, (3860, 540, 1.04), io), (tDEN+.75, (3890, 505, 1.), io), (tK1, (3930, 490, 1.03), io)]
    x, y, z = yol(t, L); a, b = el(t, 1.6, 3); s = O.sars(t, [(h, 7.) for h in HEV]+[(tDEN+.32, 14.), (tKAL+.36, 16.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
# ---------- iplik
def don_(t):                                          # Odysseus'un sırtını dönmesi: yatay ölçek
    d = kis((t-tSEV+.04)/.26); return math.copysign(max(.10, abs(1-2*git(d, 1.8))), .5-git(d, 1.8)) if 0 < d < 1 else (-1. if d >= 1 else 1.)
def yol1(t): lx, ly = dudak(nefes=nef(t)); ux, uy = od_yer((1064, 436), don_(t)); return [(lx+15, ly+5), (lx-60, ly+22), (lx-190, ly-20), (185, 520), (200, 290), (400, 110), (760, 60), (min(1010, ux-70), 170), (ux, uy)]
nef = lambda t: .5+.5*math.sin(t*1.9)
@functools.lru_cache(1)
def dusus():
    """"ve…"de ağız kapanır, iplik dudaktan kopar: iki ucu da serbest düşer (Verlet). (dt, konumlar)"""
    n = 64; Q = egri(yol1(tVE), 260); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; s = np.linspace(0, L[-1], n); p = np.stack([np.interp(s, L, Q[:, 0]), np.interp(s, L, Q[:, 1])], 1); r = L[-1]/(n-1); dt = 1/180; e = p.copy(); w = np.linspace(0, 1, n)[:, None]; e -= np.array((-1100., -500.))*dt*w**4+np.array((-520., -260.))*dt*np.exp(-w*14); C = []; N = int(1.75/dt)
    for i in range(N):
        v = (p-e)*.9972; e = p.copy(); p = p+v; p[:, 1] += 2600*dt*dt
        for _ in range(16):
            for k in (0, 1): d = p[k+1::2]-p[k:-1:2]; l = np.maximum(np.hypot(*d.T), 1e-6)[:, None]; c = .5*(l-r)/l*d; p[k:-1:2] += c; p[k+1::2] -= c
            p[1:-1] += .018*(.5*(p[:-2]+p[2:])-p[1:-1])
        if i % 3 == 0: C.append(p.copy())
    return 3*dt, np.array(C)
solma = lambda t: 1-float(sg(t, tVE+.35, tBOS+.10))          # düşen iplik havada söner: "Boş verin"de ağızda ve havada iplik yok
def parcala(Q, on):
    """düşen ipliğin önde (on) ya da başın arkasında kalan parçaları: yüzün solu ve çenenin altı öndedir, yüzü hiçbir yerde kesmez"""
    m = (Q[:, 0] < 412) | (Q[:, 1] > 830); m = m if on else ~m; o = []; i = 0
    while i < len(Q):
        if not m[i]: i += 1; continue
        j = i
        while j+1 < len(Q) and m[j+1]: j += 1
        if j-i >= 2: o.append(Q[max(0, i-1):j+2])
        i = j+1
    return o
def asili(t): dt, C = dusus(); u = kis((t-tVE)/dt, 0, len(C)-1.001); i = int(u); return C[i]*(1-u+i)+C[i+1]*(u-i)
cek = H_.cek
# ---------- F03'ün ipliği: ucu ışıklı çıkar, ellerden önce kareyi geçer; çekilince gerilir, sonra ufka uzanır
def f03_ip(K, kam, t):
    if t < H_.tCIK: return
    m = agz(t); w = float(cik(g_(t, tISR-.01, .15))); gm = float(sg(t, tANL+.12, tANL+.60)); Q = H_.ip_noktalari(t, m, w, gm, lambda X: cizgi_y(X, t)); h = [t-q for q in HEV if t > q]
    if h: v = 15*math.exp(-6.*h[-1])*math.sin(2*math.pi*7*h[-1]); Q = [(x, y+v*math.sin(math.pi*min(1, i/6))) for i, (x, y) in enumerate(Q)]
    u1 = H_.uzama(t); P_ = ek1(kam, Q); iplik(K, P_, 0, u1, 6.6*kam[2], t, uc_isik=0); E_ = egri(P_, 160); L = np.r_[0, np.cumsum(np.hypot(*np.diff(E_, axis=0).T))]; i = int(np.searchsorted(L/L[-1], u1)); i = min(i, len(E_)-1); s = 1-gm
    if s > 0: isik_noktasi(K[0], *E_[i], 30*kam[2], 1.5*s); isik_noktasi(K[0], *E_[i], 130*kam[2], .30*s, (.36, .72, 1.))
# ---------- portre oyunu
def pbas(t): return O.gec(t, [(T0, 0.), (tVE+.05, .45), (tBOS, .15), (tOLD+.02, -.75), (tONUN+.05, -.30), (tKEZ-.1, -.05), (tISR+.12, .10)], .34)+.35*max(0, cek(t))*(t > tISR+.1)
def pdx(t): return 26*max(0, cek(t))*float(sg(t, tISR+.10, tISR+.22))
# başın dönüşü: göz kapanır, baş eğilir, kafa boynun üstünde yana kayarak döner; omuz üç kare geriden gelir
tDN, DNS, DGC = tISR-.03, .25, .10; KAY = 140.                         # KAY: yandan duran başın ağırlığı boyundan bu kadar yanda
def _bask(t):
    """[(sağa mı, sx, dx, örtücülük)]: başın o andaki katları"""
    u = g_(t, tDN, DNS)
    if u <= 0 or u >= 1: return [(u >= 1, 1., 0., 1.)]
    c = KAY*(2*float(git(u, 1.7))-1); sx = 1-.22*math.sin(math.pi*u)**1.3; return [(False, sx, c+KAY*sx, 1.) if u < .5 else (True, sx, c-KAY*sx, 1.)]
def _basyer(t, sag, dx):
    b = pbas(t); a, ex, ey = P._donus('sinon', b); s = -1 if sag else 1; u = g_(t, tDN, DNS); eg = 22*math.sin(math.pi*u); return (1256+ex*s+(dx+pdx(t))/4.5, 2008+ey-1.1*nef(t)+eg/4.5), (a-.10*math.sin(math.pi*u))*s+.006*nef(t)*s
def agz(t):
    """dudağın dünyadaki yeri (dönüş boyunca kesintisiz)"""
    o = []
    for sag, sx, dx, w in _bask(t): (X, Y), r = _basyer(t, sag, dx); u, v = (1187-1256)*(-sx if sag else sx), 1981-2008; c, s = math.cos(r), math.sin(r); o.append((np.array((PX+(X+u*c-v*s-1225)*4.5+(-19 if sag else 15), PY+(Y+u*s+v*c-1955)*4.5+5)), w))
    return tuple(o[0][0]) if len(o) == 1 else tuple(o[0][0]*(1-o[1][1])+o[1][0]*o[1][1])
def genc(K, kam, t):
    b = O.gec(t, [(T0, (-1., 0.)), (tBEN+.32, (1.05, -.25)), (tSEV+.35, (-.6, .5)), (tSON, (-1., 0.)), (tVE+.05, (-.35, 1.)), (tVER, (-1., .2)), (tONUN+.10, (1.12, .12)), (tZAT+.35, (.5, .5)), (tKEZ-.25, (1.1, .4)), (tISR, (-1., 0.)), (tANL+.35, (-.95, .30))], .15, 0, .04)
    kp = max(O.zarf(t, tVER-.10, .09, .30, .12), O.zarf(t, tOLD+.02, .14, max(.1, tONUN-tOLD-.10), .16), .42*O.zarf(t, tONUN+.12, .15, 1.2, .2), O.zarf(t, tDN-.08, .07, .20, .12), O.kirpma(t, 3, 3.1, yasak=((tBEN, tSEV+.4), (tVE, tKEZ+3))))
    gl = max(.55*O.zarf(t, tISTE, .3, 1.4, .3), .8*float(sg(t, tANL+.25, tANL+.6))); ag = P.soz_agzi(t, ['F01', 'F02'])*.7
    if t > H_.tCIK: ag = max(ag, .16*float(sg(t, H_.tCIK, H_.tCIK+.15)))
    if t > tDN+.12: ag = .25+.35*max(0, cek(t))+.25*float(sg(t, tANL, tANL+.12))
    om = O.zarf(t, tVER-.02, .13, .20, .32); ub = g_(t, tDN+DGC, DNS); sb = 1-.13*math.sin(math.pi*ub) if 0 < ub < 1 else 1.; wb = float(ub >= .5); G = lambda sag, a: ('p_sinon_govde', None, (1256+pdx(t)*.35/4.5, 2008-6*om-1.7*nef(t)), 0., dict(ayna=sag, sx=sb, a=a)); L = [G(wb > 0, 1.)]; Bs = []
    for sag, sx, dx, w in _bask(t): (X, Y), r = _basyer(t, sag, dx); Bs.append(('p_sinon_bas', P.yuz_sinon(b, kp, ag, 0., gl), (X, Y), r+.10*om*P.SINON['egim'][0]*(-1 if sag else 1), dict(ayna=sag, sx=sx, a=w)))
    X, Y, z = kam; kur = lambda Q, L, **k: P._kur(Q, 'sinon', L, (PX-X)*z+960, (PY-Y)*z+540, PB*z, None, 0., False, k); u = g_(t, tDN, DNS); hiz = 2*KAY*(float(git(kis(u+.5/30/DNS), 1.7))-float(git(kis(u-.5/30/DNS), 1.7)))*z*2.1; hb = 60*z*(g_(t, tDN+DGC+.5/30, DNS)-g_(t, tDN+DGC-.5/30, DNS))*math.sin(math.pi*ub)
    kaydir(K, lambda Q, **k: kur(Q, L, **k), hb); kaydir(K, lambda Q, **k: kur(Q, Bs, **k), hiz)
def kaydir(K, ciz_, dx):
    """yalnız bu katı yatay hareket bulanıklığıyla koyar (dx: karede kayan piksel, 1080p)"""
    n = int(abs(dx)*S*.5) | 1
    if n < 5: ciz_(K); return
    L = (np.zeros((H, W, 3), f32), np.dstack([np.zeros((H, W), f32), np.full((H, W), .5, f32), np.full((H, W), .5, f32)])); A_ = (np.zeros((H, W, 3), f32), np.zeros((H, W, 3), f32)); ciz_(L); ciz_(A_, dolu=((1., 1., 1.), 1.)); k = np.hanning(n+2)[1:-1].astype(f32)[None]; k /= k.sum(); f = lambda q: cv2.filter2D(q, -1, k, borderType=cv2.BORDER_REPLICATE); a = np.clip(f(A_[0][..., 1]), 0, 1)[..., None]; K[0][:] = K[0]*(1-a)+f(L[0]); K[1][:] = K[1]*(1-a)+f(L[1])*a
def halk(K, kam, t):
    """karanlıktan sokulan Truvalılar: önce arkadakiler, sonra üç asıl"""
    g = H_.isik(t); ba = lambda d: float(sg(t, tVE+.62+d, tVE+1.12+d)); yz = (560., 560.); m = agz(t); P_ = H_.ip_noktalari(t, m, 0., 0.); uc_ = egri(P_, 120)[int(min(119, 119*H_.uzama(t)))]; w = float(sg(t, H_.tCIK, H_.tCIK+.2))*(1-float(sg(t, tISR-.05, tISR+.15))); gm = float(sg(t, tG0+.15, tG0+.40)); hed = np.array(yz)*(1-w)+np.array(uc_)*w; hed = hed if t < tISR else hed*(1-float(sg(t, tISR, tISR+.2)))+np.array((900., 640.))*float(sg(t, tISR, tISR+.2)); hed = hed*(1-gm)+np.array((gemi_x(t), 640.))*gm; bk = O.zarf(t, tGIT+.18, .12, .42, .14)
    for ad, d, q in (('ar2', .0, .42), ('ar1', .06, .48), ('sakal', .16, 1.), ('kulah', .10, 1.), ('cocuk', .22, 1.04)):
        a = ba(d)
        if a <= 0: continue
        h = hed*(1-bk)+np.array(dict(kulah=(2230, 420), sakal=(1620, 420), ar1=(1850, 380), ar2=(1600, 420), cocuk=(1740, 380))[ad], float)*bk; H_.kisi(K, kam, t, ad, h, g*q, a)
def kor(F, kam, t):
    """dökülen altının aşağıdan vuran ışığı"""
    g = .42*float(sg(t, tVE+.45, tVE+1.1))*(1-.62*float(sg(t, tTRU, tISR+.2)))*(1+.06*math.sin(t*7.3)+.05*math.sin(t*12.1+1))
    if g <= 0: return F
    X, Y, z = kam; cx, cy = (1640-X)*z*S+W/2, (1260-Y)*z*S+H/2; r = 860*z*S; d = np.exp(-(((xx-cx)/(r*1.2))**2+((yy-cy)/r)**2)); F *= (1+.85*g*d)[..., None]*(1-(1-np.array((.62, .90, 1.05), f32))*(d*g*.75)[..., None]); F += (d*d*.09*g)[..., None]*np.array((.30, .72, 1.), f32); return F
def gulus(K, kam, t):
    """"kurnazı": miğferin gölgesinde yalnız dudağın kıvrımı ışır"""
    g = float(sg(t, tKUR+.25, tKUR+.75))*(1-float(sg(t, tBEN-.16, tBEN+.10)))
    if g <= 0: return
    X, Y, z = kam; f = lambda p: ((od_yer(p)[0]-X)*z*S+W/2, (od_yer(p)[1]+2*math.sin(t*.8)-Y)*z*S+H/2); cx, cy = f((1262, 690)); d = np.exp(-(((xx-cx)/(300*z*S))**2+((yy-cy)/(230*z*S))**2)); K[0][:] *= (1-g*.74*(1-d))[..., None]
    u = g_(t, tKUZ-.02, .42)
    if u <= 0: return
    for P, w, a, b in (([(1238, 687), (1250, 692), (1266, 694), (1281, 689), (1294, 677), (1301, 663)], 5.2, 0., .72), ([(1306, 650), (1314, 664), (1315, 682), (1307, 699)], 3.4, .45, 1.)):
        q = kis((u-a)/(b-a))
        if q <= 0: continue
        E_ = egri(P, 60); n = max(3, int(len(E_)*q)); e = np.array([f(p) for p in E_[:n]]); cizgi(K[0], e, w*z*S*np.interp(np.linspace(0, 1, n), [0, .25, .8, 1], [.35, .9, 1., .45]), np.array(ALTIN)*1.25, g, E=K[1], uc=(.2, .3))
        if q < 1: isik_noktasi(K[0], *(e[-1]/S), 20*z, .9*g)
    isik_noktasi(K[0], *(np.array(f((1300, 664)))/S), 26*z, .9*g*math.exp(-3.2*max(0, t-tKUZ-.40))*float(sg(t, tKUZ+.25, tKUZ+.40)))
def f01(K, kam, t):
    sx = don_(t); kx = 2350-370*O.vur(t, tCEK, .24, .12, .10); kr = -.12*O.zarf(t, tCEK-.03, .10, .05, .35); ku = g_(t, tSON+.10, .85); dus = kis((t-tVE)/1.25); ky, ks = 1060, .74
    if dus <= 0:
        m = od_yer((1250, 693), sx); w = g_(t, tKAH+.02, .50); s = g_(t, tYAN, .2); r = 60+90*w-26*s; cx, cy = m[0]+(kx-m[0])*cik(w), m[1]+(ky-118-m[1])*cik(w)-170*math.sin(math.pi*w); kem = t > tKAH and sx < 0; e = lambda a: (cx+r*math.cos(a), cy+r*.24*math.sin(a))
        iplik(K, ek1(kam, yol1(t)), 0, kis((t-T0-.06)/.75), 5.2*kam[2], t)
        ody(K, kam, t, kis((t-T0-.55)/1.5), sx=sx, gul=float(sg(t, tKUZ, tKUZ+.45)), rot=.05*O.zarf(t, tBEN-.1, .25, .2, .2), parlak=1-.22*float(sg(kam[2], 1.2, 2.)))
        gulus(K, kam, t)
        if kem: iplik(K, ek1(kam, [e(a) for a in np.linspace(math.pi, 2*math.pi, 13)]), 0, 1, 5.*kam[2], t, uc_isik=0)      # ilmeğin arkası
        if ku > 0: ciz(K, 'm_kahin', kam, ku, kx, ky, sc=ks, rot=kr, ortu=1, parlak=.95)
        if kem: gr = 1-.8*s-.2*float(sg(t, tCEK-.05, tCEK+.05)); iplik(K, ek1(kam, [m, (m[0]+(cx-r-m[0])*.33, m[1]+(cy-m[1])*.25+70*gr), (m[0]+(cx-r-m[0])*.72, m[1]+(cy-m[1])*.75+46*gr)]+[e(a) for a in np.linspace(math.pi, 0, 13)]), 0, 1, 5.5*kam[2], t, uc_isik=0)
    else:
        X, Y, z = kam; Ka = (K[0][:, ::-1], K[1][:, ::-1]); ux, uy = od_yer((1064, 436), -1.); isik_noktasi(K[0], (ux-X)*z+960, (uy-Y)*z+540, 46, 1.5*math.exp(-9*(t-tVE))); dagit(Ka, 'm_odysseus', (-X, Y, z), dus, ruzgar=(30, 0), kip='pul', x=-OX, y=OY, sc=OS, dusme=900, tane=46000); dagit(K, 'm_kahin', kam, kis(dus*1.05-.05), ruzgar=(-30, 0), kip='pul', x=kx, y=ky, sc=ks, dusme=900, tane=46000)
# ikinci yarı: gemi, fırtına, tapınak, kız, sıra, kâhin, "Benim"
# ---------- F03 sonu: ağızdan çıkan gemi, ipin üstünde denize kadar gider
tG0, tG1 = tANL-.02, tKES+.30
def gemi_x(t): u = g_(t, tG0, tKES-tG0); return 1052+598*(.30*u+.70*u*u) if t < tKES else 3329+120*cik(g_(t, tKES, 1.3))
for _ad, _x in (('cocuk', 1090.), ('kulah', 1280.)): H_.BIRAK[_ad] = next(_t for _t in np.arange(tG0, tKES, 1/60) if gemi_x(_t) > _x)
H_.BIRAK['sakal'] = tPAN-.06
def gemi(t):
    x = gemi_x(t); sc = float(np.interp(x, [1052, 1110, 1210, 1380, 1650, 2600, 3449], [.06, .17, .36, .60, .94, .95, 1.])); w = float(sg(x, 1900, 3200)); return x, 722+4*w+w*14*math.sin(t*1.9), sc, .05*math.sin(t*2.6)*(1-w)+w*.07*math.sin(t*1.5+.2)
def cizgi_y(x, t): w = np.clip((np.asarray(x, float)-1900)/800, 0, 1); return 718-6*np.clip((np.asarray(x, float)-1070)/800, 0, 1)+w*30*np.sin(np.asarray(x, float)*.013-t*5)
# ---------- F04: iki kez açılan yelken, iki kez kalkan deniz
tGE = tKES                                           # gemi bu ana kadar kalabalığın önünde, sonra dalgaların arasında çizilir
tK0, tK1 = tKAL+.62, tKAL+1.00                      # tK0: dalga kareyi örter ve söner; tK1: tapınağın karanlığı
yel = lambda t: O.gec(t, [(0, 1.), (tZAM-.24, .04), (tYEL-.05, 1.), (tDEN+.50, .20)], .20, 0, .10)
def dev(t): return kf(t, [(tDEN-.10, 0.), (tDEN+.40, .86, cik), (tKAL-.02, .80, io), (tKAL+.44, 1.12, cik), (tK1, 1.17)])
def kuyu(F, x, y, rx, ry, g):                          # ekranda yumuşak lacivert boşluk: altın çizgi renkli kalabalığın önünde okunsun
    d = ((xx/S-x)/rx)**2+((yy/S-y)/ry)**2; m = (np.exp(-d*d)*g)[..., None]; F *= 1-m; F += m*np.array(LACI, f32)*.55
def agizdan(K, kam, t):
    """dudağın arasından süzülen gemi: dudağın solu görünmez"""
    X, Y, z = kam; x, y, sc, r = gemi(t); lx = (agz(t)[0]+13-X)*z*S+W/2; m = np.clip((xx-lx)/(6*S), 0, 1); kuyu(K[0], (x-X)*z+960, (y-250*sc-Y)*z+540, 250*sc*z, 350*sc*z, .62*float(sg(x, 1100, 1300))); ciz(K, 'm_gemi_1', kam, 1., x, y, sc=sc, rot=r, ortu=1, kivilcim=0, parlak=1.14, maske=m)
EV = (3915., 676.)
def evcik(K, kam, t):
    """ufukta küçük ev: istenen şey (F09'da büyüğü gelir). Dalga üstüne kapanır"""
    X, Y, z = kam; a = 1-float(sg(t, tDEN+.16, tDEN+.40)); u = g_(t, tEVE-.40, .60); ciz(K, 'm_ev', kam, u, *EV, sc=.25, a=a, ortu=1, parlak=1.45); l = float(sg(t, tEVE, tEVE+.35))*a*(1+.10*math.sin(t*5)+.07*math.sin(t*11)); ex, ey = (EV[0]+7-X)*z+960, (EV[1]-60-Y)*z+540; isik_noktasi(K[0], ex, ey, 20*z, 1.0*l, (.40, .80, 1.)); isik_noktasi(K[0], ex, ey, 90*z, .42*l, (.34, .70, 1.))
SEYIR = [('sE_y_18', 'l_kisi_18', 'l_kisi_18_bas', 212, 972, 1.42, 0, 0, 0.), ('sE_y_04', 'sF1_kulah', 'l_kisi_07_bas', 1716, 962, 1.52, 0, 1, 2.3), ('sE_y_c1', 'sF1_cocuk', 'x_kisi_01_bas', 1512, 1036, 1.45, 1, 1, 4.1)]      # önde oturan aynı üç dinleyici: baş, gövde, boynun gövdedeki yeri, ekran yeri, ölçek, gövde/baş aynası, tohum
def seyirci(K, kam, t):
    """altın masalı perde gibi izleyenler: koyu siluet, kenarında masalın ışığı. Dalga kalkınca başlarını eğerler"""
    g = float(sg(t, tEVE-.35, tEVE+.25))*(1-float(sg(t, tKAL+.40, tKAL+.72)))
    if g <= 0: return
    kc = max(O.zarf(t, tDEN+.22, .14, .20, .45), 1.2*O.vur(t, tKAL+.22, .20, 0, .1)); A_ = (np.zeros((H, W, 3), f32), np.zeros((H, W, 3), f32))
    for i, (ad, gv, by, x, y, sc, ga, ba, f) in enumerate(SEYIR): sol = x < 960; k = kc*(1-.12*i); bx, by_ = x+(-24 if sol else 24)*k, y+210*(1-g)+52*k+3*math.sin(t*1.3+f); gp, m = parca(gv), parca(by).mil; koy(A_, gp, bx+(gp.mil[0]-m[0])*sc*(-1 if ga else 1), by_+(gp.mil[1]-m[1])*sc, (960., 540., 1.), sc=sc, ayna=bool(ga), dolu=((1., 1., 1.), 1.)); koy(A_, ad, bx, by_, (960., 540., 1.), sc=sc, ayna=bool(ba), rot=(-.12 if sol else .12)*k+.02*math.sin(t*.9+f), dolu=((1., 1., 1.), 1.))
    a = np.clip(A_[0][..., 1], 0, 1); F, E = K; F *= 1-a[..., None]; F += a[..., None]*np.array((.052, .026, .020), f32); E[..., 0] *= 1-a; b = cv2.GaussianBlur(a, (0, 0), 2.2*S); q = b-cv2.warpAffine(b, np.float32([[1, 0, 0], [0, 1, 5*S]]), (W, H), borderMode=cv2.BORDER_REPLICATE); yan = np.where(uu < 0, 1., -1.).astype(f32); q2 = b-cv2.warpAffine(b, np.float32([[1, 0, 4*S], [0, 1, 1*S]]), (W, H), borderMode=cv2.BORDER_REPLICATE); q3 = b-cv2.warpAffine(b, np.float32([[1, 0, -4*S], [0, 1, 1*S]]), (W, H), borderMode=cv2.BORDER_REPLICATE); ken = np.clip(q+.8*np.where(uu < 0, q3, q2), 0, 1)*a*(.80+.35*float(sg(dev(t), .1, 1.))); F += (ken*1.9)[..., None]*np.array((.24, .58, .86), f32); E[..., 0] = np.maximum(E[..., 0], ken*1.2)
def firt(K, kam, t):
    m = KAM['firtina'][:2]; g = .55+.75*float(sg(t, tDEN-.1, tDEN+.4)); pz = 1-.62*float(sg(kam[2], 1.6, 5.)); az = 1-float(sg(kam[2], 1.5, 3.2)); s = lambda f, p, a: a*g*(math.sin(t*f+p)+.35*math.sin(t*f*2.3+p*2)); C = lambda ad, uu_, **k: ciz(K, ad, kam, uu_, merkez=m, parlak=pz, a=1-float(sg(kam[2], 3.2, 7.2)) if 'dev' in ad else az, **k); d = dev(t); y = yel(t)
    ileri = O.gec(t, [(0, 0.), (tYEL, 95.), (tDEN+.34, -105.), (tKAL+.30, -170.)], .42, 0, .10); rol = O.gec(t, [(0, 0.), (tYEL, .07), (tDEN+.34, -.16), (tKAL+.30, -.26)], .34, .15, .15)
    if tEVE-.6 < t < tDEN+.6: evcik(K, kam, t)
    if d > .01: q = resim('m_firtina_dev'); C('m_firtina_dev', 1., y=q.mil[1]+(1-min(1, d))*640+s(.8, 0, 5), sy=.60+.40*d, sx=1+.06*max(0, d-1), bukum=dalgali(t, 5*g, 520, .9), akis=(.30*g, 3.2, t*.35), ortu=1)
    us = lambda a, b: g_(t, a, b-a)
    for i, f, p, dx, dy, r, a in ((3, 1.05, 2.1, 10, 11, .06, tDED+.55), (2, .92, .7, 12, 13, .07, tDED+.80)): q = resim(f'm_gemi_{i}'); C(f'm_gemi_{i}', min(us(a, a+.9), .5+.5*y), x=q.mil[0]+s(f*.7, p, dx)+ileri*.6, y=q.mil[1]+s(f, p+1.2, dy)-40*max(0, -rol), rot=s(f*.9, p, r)-.03+rol*.8, ortu=1)
    if t < tEVE+1.1: q = resim('m_firtina_orta'); C('m_firtina_orta', 1., x=2*q.x0-q.mil[0]+6+s(.5, .4, 14), y=q.mil[1]+s(.75, 2, 7), sx=-1, derin=1.03, bukum=dalgali(t, 7*g, 430, 1.2, 1), akis=(.22*g, 5, t*.4), ortu=1, kivilcim=0)
    q = resim('m_firtina_orta'); C('m_firtina_orta', us(tDED+.20, tEVE-.25), derin=1.03, x=q.mil[0]+s(.5, .4, 14), y=q.mil[1]+s(.75, 2, 7), bukum=dalgali(t, 7*g, 430, 1.2, 1), akis=(.22*g, 5, t*.4), ortu=1)
    x, y_, sc, r = gemi(t); w = float(sg(t, tG1-.3, tG1+.3)); (t < tGE) or C('m_gemi_1', .5+.5*max(0, y), x=x+(s(.62, .3, 12)+ileri)*w, y=y_+w*(s(.85, 1.6, 14)-60*max(0, -rol)), sc=sc, rot=r+w*rol, ortu=1, kivilcim=0)
    if t < tEVE+1.1: q = resim('m_firtina_on'); C('m_firtina_on', us(tDED+.62, tEVE-.35), x=2*q.x0-q.mil[0]+6+s(.55, 2.4, 26), y=q.mil[1]+s(.8, 3.4, 13), sx=-1, derin=1.14, bukum=dalgali(t, 11*g, 620, 1.3, 2), akis=(.25*g, 4, t*.45), ortu=1, kivilcim=0)
    q = resim('m_firtina_on'); C('m_firtina_on', us(tDED+.62, tEVE+.05), derin=1.14, x=q.mil[0]+s(.55, 2.4, 26), y=q.mil[1]+s(.8, 3.4, 13), bukum=dalgali(t, 11*g, 620, 1.3, 2), akis=(.25*g, 4, t*.45), ortu=1)
# ---------- F05
tT1 = max(tSOR+.62, min(tGEL-.10, tSOR+.85)); tC0 = tT1+.30
def kam_t(t): x, y, z = yol(t, [(tK1, (6860, 322, .94)), (tSOR, (6860, 326, .98), io), (tT1, (6860, 332, 1.01), io), (tC0+.02, (6860, 366, 1.11), gir)]); a, b = el(t, 1.4, 5); return x+a/z, y+b/z, z
tap_u = lambda t: g_(t, tK1-.12, 1.30)                 # saçak "Apollon'a" derken kapanır, alınlıktaki güneş en son
def tapi(K, kam, t, u):
    """altı sütunlu tapınak; ışık yalnız kapısından çıkar: eşikten basamaklara, oradan bize serilir"""
    ciz(K, 'sF1_tapinak', kam, u, merkez=KAM['tapinak'][:2], ortu=.94, kivilcim=.7); g = (.30*float(sg(t, tK1+.55, tK1+1.0))+.62*O.vur(t, tSOR+.04, .30, .1, .15)+1.1*float(sg(t, tT1, tC0)))*(1+.05*math.sin(t*6.1)+.03*math.sin(t*10.3+1))
    if g <= .01: return
    X, Y, z = kam; q = 3; h, w = H//q, W//q; e = lambda P: np.round(np.array([(((x-X)*z*S+W/2)/q, ((y-Y)*z*S+H/2)/q) for x, y in P])*16).astype(np.int32); kp, yl = np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8); cv2.fillPoly(kp, [e([(6799, 281), (6921, 281), (6927, 650), (6793, 650)])], 255, cv2.LINE_AA, 4); cv2.fillPoly(yl, [e([(6794, 650), (6926, 650), (6926+150, 1010), (6794-150, 1010)])], 255, cv2.LINE_AA, 4)
    r = z*S/q; kp, yl = kp.astype(f32)/255, yl.astype(f32)/255; wy = (np.mgrid[0:h, 0:w][0].astype(f32)*q-H/2)/(z*S)+Y; yl = cv2.GaussianBlur(yl, (0, 0), max(.8, 9*r))*np.clip(1-(wy-650)/360, 0, 1)**1.3; F = K[0]
    for m, k, renk in ((cv2.GaussianBlur(kp, (0, 0), max(.7, 2.5*r)), .95, (.50, .84, 1.)), (yl, .80, (.26, .66, 1.)), (cv2.GaussianBlur(kp, (0, 0), 34*r), .30, (.34, .70, 1.))): F += cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]*np.array(renk, f32)*k*min(1.35, g)
def kiz_(K, kam, t):
    m = KAM['kiz'][:2]; u = g_(t, tC0-.12, 1.45); us = lambda a, b: kis((u-a)/(b-a)); r = .25+.95*O.vur(t, tRUZ, .5, 0, .1); dok = g_(t, tKUR2+.16, max(1.1, tDON-tKUR2+.05)); g = r+1.4*dok; s, d = resim('m_kiz_sac'), resim('m_kiz_duman'); ne = 2.2*math.sin(t*.9); D = lambda ad, uu_, z, **k: ciz(K, ad, kam, uu_, merkez=m, **k) if z <= 0 else dagit(K, ad, kam, z, (1500, -150), merkez=m, burgu=1.5, tane=52000 if ad == 'm_kiz' else 15000, omur=.62, parlak=1+(.45 if ad == 'm_kiz' else -.35)*kis(z*2.5), **{a: k[a] for a in ('x', 'y', 'sc', 'rot', 'derin') if a in k}); dg_ = 1-float(sg(t, tKUR2-.22, tKUR2+.16))      # dg_: toza dönmeden önce saçın dalgası diner (toz düz resimden kopar)
    git_ = float(sg(t, tKUR2+.55, tDON+.25)); q = resim('m_kiz_gemi'); ciz(K, 'm_kiz_gemi', kam, us(.45, .95), merkez=m, derin=.86, x=q.mil[0]-150+1150*git_**2, y=q.mil[1]-34, sc=1.25, bukum=dalgali(t, 2.2, 210, 1.), parlak=.86+.3*git_, rot=.03*math.sin(t*2)*git_)
    ciz(K, 'm_kiz_duman', kam, us(0, .5), merkez=m, derin=.94, bukum=Bukum(lambda x, y: ((lambda h: (h*(15*np.sin(y*.013+t*1.5)+8*np.sin(y*.029+t*2.3)+22*h*g), h*4*np.sin(x*.016-t*1.3)))(np.clip((d.mil[1]-y)/330, 0, 1.8))), 110), akis=(.35, 3, t*.5), parlak=.92)
    D('m_kiz_sac', us(.62, .92), kis(dok*1.35), derin=.97, x=9978, y=248+ne*.6, sc=.94, rot=-.30, bukum=ucus(t, 9978, 10660, 38*g*dg_+.01, 520, 1.1, 1.3)); D('m_kiz_sac', us(.60, .91), kis(dok*1.3), derin=.985, x=9962, y=392+ne*.6, sc=.74, rot=-.10, bukum=ucus(t+1.7, 9962, 10480, 34*g*dg_+.01, 470, 1.2, 1.3)); D('m_kiz_sac', us(.58, .90), kis(dok*1.2), y=s.mil[1]+ne*.6, bukum=ucus(t, s.mil[0], s.mil[0]+640, 32*g*dg_+.01, 420, 1.3, 1.3)); D('m_kiz', us(.0, .72), dok, sy=1+.0022*math.sin(t*.9), ortu=1)
@functools.lru_cache(1)
def _ruz(): q = np.random.default_rng(17).random((46, 6)); return q[np.argsort(q[:, 3])]
def ruzgar(K, kam, t):
    """kızın saçından kopan rüzgâr: uzun altın teller kareyi sağa, dizinin üstüne taşır"""
    g = float(sg(t, tKUR2+.35, tETM+.15))*(1-float(sg(t, tDON+.42, tICI+.10)))
    if g <= 0: return
    X, Y, z = kam; F, E = K
    for a, b, c, d, e, f in _ruz():
        hz = 3800+2600*d; t0 = tKUR2+.20+a*(tDON+.15-tKUR2); x0 = 9950+900*b+hz*(t-t0)*max(0., 1+.4*(t-t0)); L = 520+900*c
        if t < t0 or x0-L > 17600: continue
        v = np.linspace(0, 1, 26); wx = x0-L*(1-v); wy = 90+820*e+(26+30*f)*np.sin(wx*.0042+f*6.3+t*2.)+18*np.sin(wx*.011+a*9); ex, ey = (wx-X)*z*S+W/2, (wy-Y)*z*S+H/2
        if ex[-1] < -20 or ex[0] > W+20: continue
        cizgi(F, np.stack([ex, ey], 1), np.interp(v, [0, .75, 1], [.6, 2.2+2.4*d, .8])*S, ALTIN, g*(.35+.55*d), E=E, uc=(.1, .3))
# ---------- F05 sonu, F06, F07: dizi, kâhin, tek kalan
NX, NY = KAM['nefes'][0]-960, KAM['nefes'][1]-540; SIRA = ('E', 'C', 'A', 'B', 'D', 'G')
def isik_x(t): return O.gec(t, [(0, 60.), (tDON+.42, 205.), (tICI+.02, 505.), (tBIR, 775.), (tCAN+.02, 1440.), (tISD+.02, 1712.), (tKIM+.02, 205.), (tCNI+.04, 505.), (tDDK+.02, 1712.), (tDDK+.32, 1440.), (tODY-.12, 945.), (tHER-.18, 1115.)], .13, 0, .05)
def isik_g(t): return kf(t, [(tDON+.30, 0.), (tDON+.55, 1.), (tKAH2-.1, 1.), (tKAH2+.2, 0.), (tSOY+.35, 0.), (tHER-.1, 1.)])
def dizi_(K, kam, t):
    sn = float(sg(t, tADI+.55, tSON_-.05)); u = g_(t, tDON-.02, .75); lx, lg = isik_x(t), isik_g(t); on_ = float(sg(t, tODY-.15, tODY+.25))*(1-float(sg(t, tSOY+.30, tHER))); sus = float(sg(t, tSUR+.35, tKAH2-.05))*(1-float(sg(t, tSOY+.35, tHER))); ger = (1-sn)*(1+1.5*float(sg(t, tHER, tRAH+.10))-3.1*O.vur(t, tNEF-.02, .34, .10, .14)+.9*float(sg(t, tALD+.3, tALD+.8))); geri = float(sg(t, tALD+.02, tALD+.55)); sil = float(sg(t, tALD+.25, tBNM-.05))*(1-float(sg(t, tSON_-.45, tSON_-.05))); gx, gy = NX+960, NY+14
    ciz(K, 'm_gunes', kam, kis(u*1.6), gx, gy, sc=.62, rot=t*.045, derin=.9, merkez=KAM['nefes'][:2], parlak=(.62+.45*lg)*(1-.75*sus), a=(1-sus)*(1-float(sg(t, tADI+.2, tADI+.6))*0), akis=(.18, 2, t*.5), ortu=1)
    M.isin(K, kam, (gx, gy), (NX+lx, NY+1000), 165, lg*.55, t)
    zz = kam[2]; yak = float(sg(zz, 1.9, 3.2))
    for ad in SIRA:
        x = ADAM[ad][0]; ic = math.exp(-((x-lx)/165)**4)*lg; i = 'ABDGCE'.index(ad); tk = ad == 'G'; kac_ = .075*math.copysign(1, x-lx)*math.exp(-((abs(x-lx)-240)/170)**2)*lg*(t < tODY)
        yon_ = 1 if ad in 'AD' else -1                                      # A sağa, ötekiler sola bakar (don_=1)
        hedef = (lx if t < tODY-.1 else 945. if t < tSOY+.2 else serit_yer(t)[0]-NX) ; ister = 1 if hedef > x else -1; dn = O.gec(t, _bakis(ad), .14, 0, 0) if ad in 'ABCG' else 1.
        mrk = None; bs = (.10 if ad != 'G' else .16-.50*float(sg(t, tBNM, tBNM+.4)))+.05*math.sin(t*1.3+i)-(.22*float(sg(t, tSOY+.45, tHER))*(1-float(sg(t, tNEF, tNEF+.3))) if not tk else 0.)
        a = (1-.72*on_)*(1-sus)*(1-(0 if tk else sil))*(1-(yak if tk else 0)); M.adam(K, ad, kam, t, kis((u-i/6*.5)/.5), 1. if tk else ger, 0. if tk else geri, bs, dn, ((.46+.72*ic)*(1-.35*on_)+.25*float(sg(t, tHER, tNEF))*(1-geri))*(1-sn)+sn*(1.10 if tk else .40), a, egil_=kac_*(-1 if ad in 'BGCE' else 1)*(1 if True else 1)+(-.05*math.sin(2.1*t+i)*0))
        if not tk and 0 < t-tNEF < 1.2: puf(K, kam, NX+AGIZ[ad][0], NY+AGIZ[ad][1], t-tNEF-.02*i, -1 if ad in 'BCE' else 1)
    M.isin(K, kam, (gx, gy), (NX+lx, NY+1000), 165, lg*.45*(1-sn), t+9)
AGIZ = dict(A=(262, 318), B=(540, 330), D=(842, 420), C=(1412, 318), E=(1690, 300), G=(1066, 300))
@functools.lru_cache(8)
def _bakis(ad):
    """başın yönü (don_): 1 kendi yönü, -1 öteki yan. Işığı izler, sonra birbirlerine bakarlar"""
    s = dict(A=[(0, 1.), (tICI-.20, -1.), (tICI+.25, 1.), (tKIM+.06, -1.), (tCNI, 1.), (tDDK+.25, 1.)], B=[(0, 1.), (tICI+.06, -1.), (tBIR+.05, 1.), (tKIM+.16, 1.), (tCNI+.10, -1.), (tODY-.1, 1.), (tODY+.2, -1.)], C=[(0, 1.), (tCAN+.10, -1.), (tISD+.10, 1.), (tDDK+.12, -1.), (tDDK+.42, 1.), (tODY-.05, 1.)], G=[(0, 1.), (tISD+.06, -1.), (tKIM, 1.), (tDDK+.30, -1.), (tODY-.2, 1.)]); return s[ad]
def puf(K, kam, x, y, u, yon_):
    """verilen soluk: ağızdan uzayıp dağılan altın buğu"""
    if not 0 < u < 1.1: return
    X, Y, z = kam; q = np.random.default_rng(int(x) % 97).random((150, 4)).astype(f32); v = 1-(1-min(1, u/1.1))**2.2; e = q[:, 0]**.8; px = x+yon_*(8+(20+150*e)*v); py = y+(q[:, 1]-.5)*(8+86*v*e)-16*v*e-10*v*v; w = (1-u/1.1)**1.4*min(1, u*9)*(.35+1.3*q[:, 2]**2)
    B = sac(np.zeros((H, W), f32), ((px-X)*z*S+W/2).astype(f32), ((py-Y)*z*S+H/2).astype(f32), (w*1.7*S*S).astype(f32)); K[0][:] += (cv2.GaussianBlur(B, (0, 0), 1.2*max(.6, S))*1.5+cv2.GaussianBlur(B, (0, 0), 9*S)*7)[..., None]*np.array((.42, .78, 1.), f32)
KX = 15560.-12660.
# on gün: ufukta soldan sağa sekerek on kez doğup batan küçük güneş; her batışta ufka bir çentik düşer. Günler gitgide hızlanır
_sr = (.42, .35, .30, .25, .21, .19, .17, .16, .15, .14); tGN0 = tKAH2+.02; GUNB = [tGN0+sum(_sr[:_i+1])/sum(_sr)*(tSNR-.10-tGN0) for _i in range(10)]      # GUNB: on batış anı (ses: on çentik)
UFX, UFY, ADM = 15900., 746., 82.
def on_gun(K, kam, t):
    F, E = K; X, Y, z = kam; e = lambda x, y: ((x-X)*z*S+W/2, (y-Y)*z*S+H/2); u = cik(g_(t, tKAH2-.32, .55)); s = 1-float(sg(t, tF0+.10, tF0+.50))
    if u <= 0 or s <= 0: return
    xs = np.linspace(UFX-40, UFX-40+960*u, 90); P_ = np.stack(e(xs, UFY+2.5*np.sin(xs*.021+t*1.1)), 1); cizgi(F, P_, 3.4*z*S, ALTIN, .80*s, E=E, uc=(.1, .1))
    for j, (y, a, b, al) in enumerate(((16, 60, 330, .40), (22, 420, 700, .34), (34, 170, 520, .26), (40, 610, 860, .22))): v = np.linspace(a, min(b, 960*u), 24); b > a and v[-1] > a+10 and cizgi(F, np.stack(e(UFX-40+v, UFY+y+1.5*np.sin(v*.05+t*1.6+j)), 1), 1.8*z*S, ALTIN, al*s, E=E, uc=(.1, .1))
    i = sum(t >= q for q in GUNB); a0 = tGN0 if i == 0 else GUNB[i-1]
    if i < 10 and t > tGN0:
        w = kis((t-a0)/(GUNB[i]-a0)); x, y = UFX+ADM*(i+w), UFY+60-262*math.sin(math.pi*w)**.85; m = np.clip((UFY-1-Y)*z*S+H/2-yy, 0, 1); yk = float(sg(UFY-y, -20, 90)); ciz(K, 'm_gunes', kam, 1., x, y, sc=.27, rot=t*.9, merkez=(x, y), maske=m, parlak=1.12, ortu=1, kivilcim=0); isik_noktasi(F, *(v/S for v in e(x, min(y, UFY-6))), 96*z, .26*yk, (.40, .76, 1.))
    for j, tb in enumerate(GUNB):
        if t < tb-.03: continue
        d = 1-float(sg(t, KESIK[j], KESIK[j]+.16)); v = kis((t-tb+.03)/.09); by = (62, 56, 60, 54, 84, 58, 62, 55, 59, 84)[j]; x = UFX+ADM*(j+1)
        if d <= 0: continue
        q = np.linspace(0, v, 14); cizgi(F, np.stack(e(x+by*.42*(1-2*q)+1.5*np.sin(q*5+j), UFY+by*(2*q-1)), 1), np.interp(q, (0, .25, .75, 1), (1.6, 8.5, 8., 1.6))*z*S, np.array(ALTIN)*1.08, d, E=E, uc=(.3, .3)); f_ = math.exp(-9*max(0, t-tb)); isik_noktasi(F, *(v_/S for v_ in e(x, UFY)), 30*z, .55*f_*d)
def kah(K, kam, t):
    """F06: Odysseus kâhini ilmekle ortaya sürükler; ağzı bağlı on gün; düğüm çözülür, ağzından adın yazılı olduğu şerit çıkar (arkası bize dönük)"""
    k = (kam[0]-KX, kam[1], kam[2]); c1, c2 = O.vur(t, tKHN+.05, .24, .10, .06), O.vur(t, tSUR, .28, .12, .10); dx = 1180-560*c1-620*c2; cik_ = float(sg(t, tSOY+.42, tSOY+.95)); od = O.vur(t, tODY-.06, .30, 0, .06)-float(sg(t, tKAH2-.45, tKAH2-.08)); ox, oy = 11700-640+930*od, 560.
    dg = min(g_(t, tKAH2-.12, .35), 1-g_(t, tSNR+.02, .22)); sr = g_(t, tISM-.02, .50); gn = sum(t >= q for q in GUNB); yor = .028*sum(float(sg(t, q-.05, q+.12))*.18 for q in GUNB)-.05*O.zarf(t, tSNR-.02, .16, .10, .3)      # her gün başı biraz daha düşer, konuşurken doğrulur
    if od > .01: ody(K, k, t, 1., ox, oy, 1.02, -1., rot=-.05*O.zarf(t, tSUR-.05, .10, .10, .30)+.03*od, gul=.9*float(sg(t, tSUR+.25, tSUR+.5)))
    if dx < 1160 and cik_ < 1:
        if od > .3:
            mo = od_yer((1250, 693), -1., ox, oy, 1.02); cx, cy, r = 12566+dx+8, 1004-104, 128.; e = lambda a: (cx+r*math.cos(a), cy+r*.24*math.sin(a)); sl = .15+.85*float(sg(t, tSUR+.30, tKAH2-.1)); b_ = 1-float(sg(t, tKAH2-.42, tKAH2-.20)); iplik(K, ek1(k, [e(a) for a in np.linspace(math.pi, 2*math.pi, 13)]), 0, 1, 5.*k[2], t, a=b_, uc_isik=0)
        if cik_ <= 0: M.kahin(K, k, t, 1., None, dg if t > tKAH2-.12 else 0., 0. if t > tF0 else sr, .90, bas=yor-.10*O.zarf(t, tSUR-.02, .10, .06, .30), dx=dx)
        else: dagit(K, 'm_kahin', k, cik_, (820, -120), x=12566+dx, y=1004, sc=.80, tane=26000, parlak=.90)
        if od > .3: iplik(K, ek1(k, [mo, (mo[0]+(cx-r-mo[0])*.35, mo[1]+(cy-mo[1])*.3+120*sl), (mo[0]+(cx-r-mo[0])*.75, mo[1]+(cy-mo[1])*.8+80*sl)]+[e(a) for a in np.linspace(math.pi, 0, 13)]), 0, 1, 5.5*k[2], t, a=b_, uc_isik=0)
tF0, tF1 = tSOY+.04, tHER+.10                          # şerit ağızdan kopar, ufku ve çentikleri süpürür, sıranın üstüne konar
def serit_yer(t):
    """uçan şerit: (sol ucunun yeri, ölçek, dönme) sıra dünyasında"""
    u = io(g_(t, tF0, tF1-tF0)); q = 1-u; P_ = ((15512., 756.), (16560., 860.), (16700., 60.), (15470., 205.)); x, y = (sum(c*p[i] for c, p in zip((q**3, 3*q*q*u, 3*q*u*u, u**3), P_)) for i in (0, 1)); s = .80-.20*u; return x, y+6*math.sin(t*1.7)*s, s, .10*math.sin(2*math.pi*u)-.05*math.sin(t*1.3)*u
KESIK = []                                             # her çentiğin şeritle süpürüldüğü an
for _j in range(10): KESIK.append(next((float(_t) for _t in np.arange(tISM, tF1, 1/60) if serit_yer(_t)[0]+700*serit_yer(_t)[2]*(kis((_t-tISM+.02)/.50) if _t < tF0 else 1.) > UFX+ADM*(_j+1)), tF0+.4))
def ucan(K, kam, t):
    if t < tF0: return
    x, y, s, r = serit_yer(t); ciz(K, 'm_kahin_serit', kam, 1., x, y, sc=s, rot=r, ortu=1, parlak=1.05, bukum=ucus(t, x, x+700*s, 20*s/.8, 460*s/.8, 1.3, 1.))
def kam_c(t):
    x, y, z = yol(t, [(tC0-.1, (9700, 560, .86)), (tC0+.55, (9770, 545, .98), cik), (tKUR2+.2, (9790, 532, 1.05), io), (tDON-.10, (9850, 535, 1.06), io), (tDON+.10, (15490, 540, .99), kesme), (tDN0, (15560, 535, 1.03), io), (tDN1, (15540, 540, 1.02), kesme), (tSUR+.12, (15560, 545, 1.02), io), (tKAH2+.08, (15905, 548, 1.09), io), (tSOY+.06, (15930, 542, 1.12), io), (tHER+.10, (15560, 540, 1.), io), (tALD+1., (15572, 536, 1.03), io)]); a, b = el(t, 1.6, 3); return x+a/z, y+b/z, z
def isit(K, t, lx=-.2, ly=-.6): return parla(isikla(K, t, lx, ly, guc=.6, altin=.8, cam=.8)[0], .72, 16, .42)
def bol_a(t):
    ac = float(sg(t, T0, T0+.60)); kam = kam_(t); K = zemin(kam, t, guc=.50+.50*ac, yildiz=ac); X, Y, z = kam; dk = tVE < t < tBOS+.12
    if t < tVE+1.3: f01(K, kam, t)
    if t >= tKES: firt(K, kam, t)
    if tVE < t < tKES: halk(K, kam, t); K = (kor(K[0], kam, t), K[1])
    for q in parcala(asili(t), False) if dk else (): iplik(K, ek1(kam, q), 0, 1, 5.4*z, t, a=solma(t), uc_isik=0)
    if t < tKES: genc(K, kam, t)
    for q in parcala(asili(t), True) if dk else (): iplik(K, ek1(kam, q), 0, 1, 5.4*z, t, a=solma(t), uc_isik=0)
    if tVE < t < tKES: f03_ip(K, kam, t); H_.kollar(K, kam, t, H_.isik(t))
    if tG0 < t < tGE: agizdan(K, kam, t)
    if tKES < t < tKAL+.9: seyirci(K, kam, t)
    if t > tK0: Z0 = zemin(kam, t); s = float(sg(t, tK0, tK1-.02)); K[0][:] = K[0]*(1-s)+Z0[0]*s; K[1][:] = K[1]*(1-s)+Z0[1]*s
    return yolbul(isit(K, t), kam_, t, 30, .5)
def tas(F, g, cx=0., cy=.04):
    """kapının ışığı kareyi doldurur: ortadan kenara yayılan sıcak beyaz"""
    if g <= 0: return F
    r = np.sqrt(((uu-cx)*1.15)**2+((vv-cy)*.85)**2); m = np.clip((g*2.1-r*1.05)/.75, 0, 1); m = (m*m*(3-2*m))[..., None]; return F*(1-m)+m*(np.array((.60, .86, 1.04), f32)+(np.exp(-(r/.55)**2)*.45*g)[..., None]*np.array((.9, .5, .2), f32))
def bol_b(t):
    kam = kam_t(t); K = zemin(kam, t); s = float(sg(t, tK1, tK1+.40))
    if s < 1: K0 = zemin(kam_(t), t); K[0][:] = K0[0]*(1-s)+K[0]*s; K[1][:] = K0[1]*(1-s)+K[1]*s      # dalganın gözündeki gökten tapınağın göğüne yumuşak geçiş
    tapi(K, kam, t, tap_u(t)); F = yolbul(isit(K, t, -.2*(1-s), -.6+.4*s), kam_t, t, 30, .5); return tas(F, g_(t, tC0-.26, .26))
def top(F, kam, t):
    """yüzsüz güneş: kapıdan taşan ışık toplanır, sunağın kabına konar, dumanı tutuşturur"""
    v = g_(t, tC0, .55)
    if v >= 1 and t > tC0+1.: return F
    X, Y, z = kam; ax, ay = ((9084-X)*z)/960, ((655-Y)*z)/540; w = git(kis(v*1.25-.25), 2.); cx, cy = ax*w, .04+(ay-.04)*w-.35*math.sin(math.pi*w)*.6
    if v < 1: F = tas(F, max(0., 1-cik(kis(v*1.9))), cx, cy)
    l = float(sg(v, .15, .4))*(1-.75*float(sg(t, tC0+.55, tC0+1.))); isik_noktasi(F, cx*960+960, cy*540+540, 62-34*w, 1.5*l, (.62, .88, 1.)); isik_noktasi(F, cx*960+960, cy*540+540, 190-60*w, .45*l, (.36, .72, 1.)); return F
tDN0, tDN1 = tKIM-.08, tODY-.40                        # "Kimin canı, dedik": masalı dinleyen üç yüz; sırıtış önce çocukta, sonra sakallıda, en son külahlıda ölür (s_F_dinle)
def bol_c(t):
    if tDN0 <= t < tDN1: return D.dinle_plan(t, .38+.62*float(sg(t, tDN0+.04, tDN0+.62)), 1., yaklas=1.+.075*g_(t, tDN0, tDN1-tDN0))
    kam = kam_c(t); K = zemin(kam, t); kz = kam[0] < 12000
    if kz: kiz_(K, kam, t)
    ruzgar(K, kam, t)
    if not kz: dizi_(K, kam, t)
    if tKAH2-.4 < t < tF0+.6: on_gun(K, kam, t)
    if tODY-.1 < t < tHER: kah(K, kam, t)
    ucan(K, kam, t); F = yolbul(isit(K, t), kam_c, t, 30, .5); return top(F, kam, t)
def kare(t, don=None): F = bol_a(t) if t < tK1 else bol_b(t) if t < tC0 else bol_c(t); return bitir(F, int(t*30))
