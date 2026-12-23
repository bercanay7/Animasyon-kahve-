"""F1: altın masalın ilk yarısı (F01-F07). Kaba kurgu."""
from masal import *
from zaman import A, Z
import masal as M, oyun as O, portre as P
# ---------- anlar
T0 = A('F01')-.28; tBIL, tKUR, tKUZ, tBEN, tSEV, tSON, tKAH, tYAN, tCEK, tVE = [A('F01@'+w) for w in ('bilirsiniz', 'kurnazların', 'kurnazı', 'Beni', 'sevmedi', 'Sonunda', 'kâhini', 'yanına', 'çekti', 've')]; tVE += .06
tBOS, tVER, tOLD, tGIT, tONUN, tISTE, tZAT = [A('F02@'+w) for w in ('Boş', 'verin', 'Öldürün', 'gitsin', 'onun', 'istediği', 'zaten')]
tKEZ, tTRU, tISR, tETT, tANL, tDED = [A('F03@'+w) for w in ('Bu', 'Truvalılar', 'ısrar', 'etti', 'anlat', 'dediler')]
HEV = (tISR, tETT, tANL)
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
# ---------- kalabalık: 162v'nin yüzleri, boyanmış gözle; ipliği tutan yumruklar
GOZ = {1: [(580.6, 493, 8.6, .02)], 2: [(532.6, 566, 11., .06)], 3: [(491, 593.6, 8.4, -.10)], 5: [(588, 562.6, 8.8, .06)], 6: [(561, 625.6, 9.6, .06)], 7: [(634.4, 554.6, 6.6, .10)], 8: [(975.4, 598, 11., .10), (993.6, 603.4, 8.4, .30)], 9: [(1024.6, 656, 13., .04), (1004.6, 669.6, 6.6, .45)], 10: [(1051, 599.6, 10.6, .05)]}
def kisi(K, kam, t, no, hx, hy, sc, ayna=False, egil=0., bas=0., bakis=(-1., 0.), kirp=0., isik=1., golge=.35, **kw):
    """no: y_seyirci_no; hx,hy: yakın gözün dünya yeri"""
    p = parca(f'y_seyirci_{no}'); f = -1 if ayna else 1; gx, gy = GOZ[no][0][:2]; x, y = hx-(gx-p.mil[0])*sc*f, hy-(gy-p.mil[1])*sc; U, V = O.omurga(p, t, egil*f, bas*f, 1., no); tn = tuple(isik*q for q in (.95, .98, 1.)); koy(K, p, x, y, kam, sc=sc, ayna=ayna, ton=tn, golge=golge, kukla=(U, V), **kw)
    for a, b, en, r in GOZ[no]: ex, ey, ea = O.tasi(U, V, a, b); goz(K, (x+(ex-p.mil[0])*sc*f-kam[0])*kam[2]+960, (y+(ey-p.mil[1])*sc-kam[1])*kam[2]+540, en*sc*kam[2]*1.06, (bakis[0]*f, bakis[1]), kirp, rot=(ea+r)*f, ayna=ayna, acik=.56, ustkapak=tuple(v*isik for v in (.90, .885, .895)), ak=tuple(v*min(1, isik*1.15) for v in (.95, .94, .95)))
def yumruk(K, kam, no, x, y, sc=2.3, lean=.17, ayna=True, **kw): return koy(K, f'sF1_el_{no}', x, y, kam, sc=sc, rot=(-1.57-lean if ayna else 1.40-lean), ayna=ayna, golge=.5, **kw)
HALK = [(8, 1500, 330, 4.4, False), (10, 1800, 350, 4.7, False), (2, 2150, 410, 5.2, True), (9, 1335, 420, 5.2, False), (3, 1985, 470, 5.2, True), (6, 1620, 500, 5.6, True)]      # arkadan öne: no, göz yeri, ölçek, ayna
YUM = [(1, 1325, .26, True, 2.35, 5), (2, 1540, .04, False, 2.5, 4), (2, 1690, .22, True, 2.45, 1), (3, 1860, .12, False, 2.3, 3), (4, 1998, .30, True, 2.4, 2), (5, 2170, .10, True, 2.35, 0)]      # yumruk: kol no, x, yatıklık, ayna, ölçek, kalkış sırası
# ---------- kamera
def kam_(t):
    L = [(T0, (960, 540, 1.)), (tBIL, (1050, 520, 1.), io), (tKUR-.1, (1110, 520, 1.03), io), (tKUR+.55, (1360, 610, 1.8), git), (tKUZ+.1, (1340, 640, 2.1), io), (tBEN-.12, (1340, 645, 2.25), io), (tBEN+.30, (1150, 560, 1.), git), (tSEV+.10, (1180, 560, .98), io), (tSON+.35, (1760, 590, .84), git), (tCEK, (1790, 590, .86), io), (tVE, (1760, 600, .87), io), (tVE+.50, (1560, 690, .88), gir), (tBOS+.10, (1100, 640, .93), cik), (tONUN-.1, (1120, 640, .95), io), (tONUN+.45, (1060, 610, 1.08), git), (tZAT+.4, (1075, 610, 1.11), io), (tKEZ+.30, (1270, 640, .84), git), (tISR-.05, (1290, 640, .86), io), (tANL, (1270, 640, .84), io), (tDED+.10, (1330, 640, .84), io)]
    x, y, z = yol(t, L); a, b = el(t, 1.6, 3); s = O.sars(t, [(h, 7.) for h in HEV]); return x+(a+s[0])/z, y+(b+s[1])/z, z
# ---------- iplik
def don_(t):                                          # Odysseus'un sırtını dönmesi: yatay ölçek
    d = kis((t-tSEV+.04)/.26); return math.copysign(max(.10, abs(1-2*git(d, 1.8))), .5-git(d, 1.8)) if 0 < d < 1 else (-1. if d >= 1 else 1.)
def yol1(t): lx, ly = dudak(nefes=nef(t)); ux, uy = od_yer((1064, 436), don_(t)); return [(lx+9, ly-1), (lx-60, ly+22), (lx-190, ly-20), (185, 520), (200, 290), (400, 110), (760, 60), (min(1010, ux-70), 170), (ux, uy)]
nef = lambda t: .5+.5*math.sin(t*1.9)
@functools.lru_cache(1)
def dusus():
    """kopan ipliğin düşüşü (Verlet): genç adamın dudağından asılı kalır. (dt, konumlar)"""
    n = 64; Q = egri(yol1(tVE), 260); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; s = np.linspace(0, L[-1], n); p = np.stack([np.interp(s, L, Q[:, 0]), np.interp(s, L, Q[:, 1])], 1); r = L[-1]/(n-1); dt = 1/180; e = p.copy(); w = np.linspace(0, 1, n)[:, None]; e -= np.array((-1100., -500.))*dt*w**4; C = []; N = int((tKEZ+1.2-tVE)/dt)
    for i in range(N):
        t = tVE+i*dt; v = (p-e)*.9972; e = p.copy(); p = p+v; p[:, 1] += 3000*dt*dt; a = np.array(dudak(nefes=nef(t), bas=pbas(t)))+(9, -1)
        for _ in range(16):
            p[0] = a
            for k in (0, 1): d = p[k+1::2]-p[k:-1:2]; l = np.maximum(np.hypot(*d.T), 1e-6)[:, None]; c = .5*(l-r)/l*d; p[k:-1:2] += c; p[k+1::2] -= c
        p[0] = a
        if i % 3 == 0: C.append(p.copy())
    return 3*dt, np.array(C)
def asili(t): dt, C = dusus(); u = kis((t-tVE)/dt, 0, len(C)-1.001); i = int(u); return C[i]*(1-u+i)+C[i+1]*(u-i)
def cek(t, d=0.): return sum(O.vur(t, h+d, .15, .16, .10)-(io(g_(t, h+d+.25, .15)) if h != tANL else 0) for h in HEV)      # 0..1: asılma, sonra ele yeniden alma
def yum_yer(t, j):
    """j. yumruğun ipliği tuttuğu yer. Kalkmadan önce kadrajın altında: iplik hep içinden geçer"""
    no, x, ln, ay, sc, sira = YUM[j]; t0 = tKEZ-.05 if sira == 0 else tTRU-.10+.085*(sira-1); k = O.vur(t, t0, .26, 0, .10); c = cek(t, .018*j); lx, ly = dudak(True); return x+120*c, ly+4-.012*(x-lx)+(1-k)*820+7*math.sin(t*2.1+j), ln+.10*c, k
def sarkik(a, b, D, n=9):
    u = np.linspace(0, 1, n); q = 1+1.6*min(1, D/500); h = u**q/(u**q+(1-u)**q); return [(a[0]+(b[0]-a[0])*x, a[1]+(b[1]-a[1])*v+D*4*v*(1-v)) for x, v in zip(h, u)]
def ip3(t, bas):
    """F03: dudaktan yumrukların içinden geçen iplik (dünya noktaları)"""
    sag = t > tISR+.08; a = np.array(dudak(sag, bas=bas, nefes=nef(t), dx=pdx(t)))+((-16, 0) if sag else (9, -1)); Y = [yum_yer(t, j) for j in range(6)]; g = 1-float(sg(t, tISR-.35, tISR+.05)); Q = sarkik(a, Y[0][:2], 60+420*g if t < tISR+.05 else 0)[:-1]; tt = 9*math.exp(-6*max(0, t-tISR))*(t > tISR)
    for p, q in zip(Y, Y[1:]): Q += sarkik(p[:2], q[:2], 26*g+300*g*(1-min(p[3], q[3])))[:-1]
    Q += [Y[-1][:2], (Y[-1][0]+500, Y[-1][1]+30*g+200*g), (Y[-1][0]+1100, Y[-1][1]+900*g)]; return Q
# ---------- portre oyunu
def pbas(t): return O.gec(t, [(T0, 0.), (tVE+.05, .45), (tBOS, .15), (tOLD+.02, -.75), (tONUN+.05, -.30), (tKEZ+.2, -.05), (tISR+.03, .10)], .34)+.35*max(0, cek(t))*(t > tISR)
def pdx(t): return 26*max(0, cek(t))
def genc(K, kam, t):
    sag = t > tISR+.08; w = kis((t-tISR)/.16); don = (w >= .5, max(.35, abs(1-2*w)**.7)) if 0 < w < 1 else (sag, 1.)
    b = O.gec(t, [(T0, (-1., 0.)), (tBEN+.32, (1.05, -.25)), (tSEV+.35, (-.6, .5)), (tSON, (-1., 0.)), (tVE+.05, (-.35, 1.)), (tVER, (-1., .2)), (tONUN+.10, (1.12, .12)), (tZAT+.35, (.5, .5)), (tKEZ+.10, (1.1, .4)), (tISR, (-1., 0.))], .15, 0, .04)
    kp = max(O.zarf(t, tVER-.10, .09, .30, .12), O.zarf(t, tOLD+.02, .14, max(.1, tONUN-tOLD-.10), .16), .42*O.zarf(t, tONUN+.12, .15, 1.2, .2), O.zarf(t, tISR-.05, .05, .02, .10), O.kirpma(t, 3, 3.1, yasak=((tBEN, tSEV+.4), (tVE, tKEZ+3))))
    gl = max(.55*O.zarf(t, tISTE, .3, 1.4, .3), .8*float(sg(t, tANL+.25, tANL+.6))); ag = P.soz_agzi(t, ['F01', 'F02'])*.7
    if t > tISR: ag = .25+.35*max(0, cek(t))+.25*float(sg(t, tANL, tANL+.12))
    por(K, kam, pdx(t), 0, bakis=b, kirp=kp, agiz=ag, gulus=gl, omuz=O.zarf(t, tVER-.02, .13, .20, .32), bas=pbas(t), nefes=nef(t), donus=don if w > 0 else None)
def halk(K, kam, t):
    g = float(sg(t, tVE+.75, tOLD+.2)); isik = .10+.42*g+.40*float(sg(t, tKEZ-.4, tTRU))
    if g <= 0: return
    c = cek(t)
    for i, (no, hx, hy, sc, ay) in enumerate(HALK):
        d = .11*((i*5) % 6); b = O.gec(t, [(tVE, (-.3, 1.)), (tOLD+.1+d, (-1., .1)), (tGIT+.25+d, ((.8, 0.) if i % 2 else (-.9, .1))), (tISTE+d*.6, (-1., 0.)), (tKEZ-.5+d*.5, (-.5, .9)), (tKEZ+.25+d*.5, (-1., .1))], .16, 0, .04); kp = max(O.kirpma(t, i*3+1, 2.7), .55*max(0, c)*(t > tISR))
        kisi(K, kam, t, no, hx+46*c, hy-26*float(sg(t, tISTE, tISTE+.6))+10*O.zarf(t, tKEZ-.55+d, .2, .3, .3), sc, ay, egil=-.035*float(sg(t, tISTE-.2+d, tISTE+.5+d))+.075*c, bas=.04*math.sin(t*.9+i*2), bakis=b, kirp=kp, isik=isik*(1.-.16*(i < 3)))
def kor(F, kam, t):
    """dökülen altının aşağıdan vuran ışığı"""
    g = float(sg(t, tVE+.45, tVE+1.1))*(1-.55*float(sg(t, tISR, tANL)))*(1+.06*math.sin(t*7.3)+.05*math.sin(t*12.1+1))
    if g <= 0: return F
    X, Y, z = kam; cx, cy = (1640-X)*z*S+W/2, (1260-Y)*z*S+H/2; r = 640*z*S; d = np.exp(-(((xx-cx)/(r*1.5))**2+((yy-cy)/r)**2)); F *= (1+1.15*g*d)[..., None]*(1-(1-np.array((.62, .90, 1.06), f32))*(d*g*.8)[..., None]); F += (d*d*.10*g)[..., None]*np.array((.30, .72, 1.), f32); return F
def f01(K, kam, t):
    sx = don_(t); kx = 2350-370*O.vur(t, tCEK, .24, .12, .10); kr = -.12*O.zarf(t, tCEK-.03, .10, .05, .35); ku = g_(t, tSON+.10, .85); dus = kis((t-tVE)/1.25); ky, ks = 1060, .74
    if dus <= 0:
        m = od_yer((1250, 693), sx); w = g_(t, tKAH+.02, .50); s = g_(t, tYAN, .2); r = 60+90*w-26*s; cx, cy = m[0]+(kx-m[0])*cik(w), m[1]+(ky-118-m[1])*cik(w)-170*math.sin(math.pi*w); kem = t > tKAH and sx < 0; e = lambda a: (cx+r*math.cos(a), cy+r*.24*math.sin(a))
        iplik(K, ek1(kam, yol1(t)), 0, kis((t-T0-.06)/.75), 5.2*kam[2], t)
        ody(K, kam, t, kis((t-T0-.55)/1.5), sx=sx, gul=float(sg(t, tKUZ, tKUZ+.45)), rot=.05*O.zarf(t, tBEN-.1, .25, .2, .2))
        if kem: iplik(K, ek1(kam, [e(a) for a in np.linspace(math.pi, 2*math.pi, 13)]), 0, 1, 5.*kam[2], t, uc_isik=0)      # ilmeğin arkası
        if ku > 0: ciz(K, 'm_kahin', kam, ku, kx, ky, sc=ks, rot=kr, ortu=1, parlak=.95)
        if kem: gr = 1-.8*s-.2*float(sg(t, tCEK-.05, tCEK+.05)); iplik(K, ek1(kam, [m, (m[0]+(cx-r-m[0])*.33, m[1]+(cy-m[1])*.25+70*gr), (m[0]+(cx-r-m[0])*.72, m[1]+(cy-m[1])*.75+46*gr)]+[e(a) for a in np.linspace(math.pi, 0, 13)]), 0, 1, 5.5*kam[2], t, uc_isik=0)
    else:
        X, Y, z = kam; Ka = (K[0][:, ::-1], K[1][:, ::-1]); dagit(Ka, 'm_odysseus', (-X, Y, z), dus, ruzgar=(30, 0), kip='pul', x=-OX, y=OY, sc=OS, dusme=900, tane=46000); dagit(K, 'm_kahin', kam, kis(dus*1.05-.05), ruzgar=(-30, 0), kip='pul', x=kx, y=ky, sc=ks, dusme=900, tane=46000)
def kare(t, don=None):
    kam = kam_(t); K = zemin(kam, t); X, Y, z = kam
    if t < tVE+1.3: f01(K, kam, t)
    if t > tVE: halk(K, kam, t); K = (kor(K[0], kam, t), K[1])
    genc(K, kam, t)
    if t > tVE:
        if t < tKEZ+.05: iplik(K, ek1(kam, asili(t)), 0, 1, 5.4*z, t, uc_isik=0)
        if t > tKEZ-.05:
            iplik(K, ek1(kam, ip3(t, pbas(t))), 0, 1, 6.6*z, t, uc_isik=0)
            for j in sorted(range(6), key=lambda j: YUM[j][5]):
                x, y, ln, k = yum_yer(t, j)
                if k > .02: yumruk(K, kam, YUM[j][0], x, y, YUM[j][4], ln, YUM[j][3])
    F = isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0]; F = parla(F, .72, 16, .42); F = yolbul(F, kam_, t, 30, .5); return bitir(F, int(t*30))
