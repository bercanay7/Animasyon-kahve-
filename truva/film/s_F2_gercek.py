"""F2, gerçek yarı (F10-F13): bir damla altın bütün şehri ağlatır.
  gözyaşı   babanın altın yüzü gözden açılır, altından gencin mine yüzü çıkar; toz göz pınarında toplanır, damla olur. "Ağladı": göz kırpar, damla süzülür
  düşüş     damla çeneden kopar, kamera onunla düşer; damlanın içinde baş aşağı, hâlâ gülen kalabalık. "şimdi"de yere vurur
  dalga     vurduğu yerden altın halka yayılır; hangi yüze değse gülüşü söner, gözü dolar. Biri gözünü siler
  kral      başını eğer, eli kalkar; bekçi ipin ucunu çeker, düğüm açılır, ip düşer
  sarılma   "Artık": asasını bırakır; "bizdensin": sarılır. Genç adamın yüzü kralın omzundan bu yana çıkar. DONMA 2
  yılan     yerdeki ip kendi kendine kalkar, otların arasından atın bacağına dolanır, boynunu sarar; atın beyazına dalınır"""
from motor import *
from zaman import A, Z, DURMA
import oyun as O, portre as P, s_F2_masal as MS, s_F2_ip as IP, s_F2_yuz as Y
from at import at, SAG, SOL, BIZ
zf = lambda: levha('levha_zg')
# ---------- anlar
tAG, tBI, tAL, tSI, tAC, tKR, tEL, tCZ = A('F10'), A('F11'), A('F11@alay'), A('F11@şimdi'), A('F11@acıyordu'), A('F11@Kral'), A('F11@ellerini'), A('F11@çözdürdü'); eCZ = A('F11$')
tKI, tOL, tON, tUN, tAR, tBZ = A('F12'), A('F12@ol'), A('F12@onları'), A('F12@unut'), A('F12@Artık'), A('F12@bizdensin'); eBZ = A('F12$'); tDN = DURMA[1][0]
tAY, tAD, tE2, tKM, tCM = A('F13'), A('F13@adamın'), A('F13@ellerini'), A('F13@kim'), A('F13@çözmez'); eCM = A('F13$'); tSN = Z['SAHNE']['G']
tDM = min(tBI-.35, tAG+1.75)                          # damla çeneden kopar
tVR = tSI-.06                                         # yere vurur
tKP = eCZ+.28                                         # ellerden krala
tYL = max(tDN+.02, tAY-.62)                           # sarılmadan yere
# ---------- 1. gözyaşı (karanlık minede portre)
PX, PY, PB = 960., 600., 980.
bas_ = lambda t: O.gec(t, [(0, .22), (tAG-.06, .52), (tDM-.15, .62)], .5, 0, .06); nef = lambda t: .5+.5*math.sin(t*2.3)
def yas_(t): return .10*float(sg(t, tAG-.80, tAG-.12))+.90*kis((t-tAG-.04)/(tDM-tAG-.04))**1.45
def omz(t): return .55*O.zarf(t, tAG+.26, .10, .04, .34)+.42*O.zarf(t, tAG+.92, .10, .04, .34)+.3*O.zarf(t, tAG+1.42, .08, .04, .3)      # iç çekişler
def aglayan(K, t, kay=0., maske=None, **k):
    kp = max(1-float(sg(t, tAG-.74, tAG-.46)), O.zarf(t, tAG-.09, .08, .05, .13), .9*O.zarf(t, tAG+.86, .09, .10, .2), .20); by = O.gec(t, [(0, .8), (tAG-.60, .35), (tAG+.02, .95)], .2, 0, .05)
    return P.sinon(K, PX, PY-kay, PB, bakis=(-.32, by), kirp=min(1, kp), agiz=.05+.10*O.zarf(t, tAG+.24, .10, .05, .4)+.12*O.zarf(t, tAG+.90, .10, .05, .4)+.012*math.sin(t*31)*(t > tAG), yas=yas_(t), bas=bas_(t), omuz=omz(t), nefes=nef(t), maske=maske, **k)
_g = P.yeri('sinon', 'goz', PX, PY, PB, bas=.22, nefes=.5); MS.GOZ[:] = [MS.EX-960+_g[0]-2, MS.EY-540+_g[1]+16]; MS.ALT = lambda K, kam, t: aglayan(K, t, maske=MS.yuz_acik(t, kam) if t < MS.tDOK+.1 else None)
def cene(t): x, y, k = P.yeri('sinon', (1207.6, 2005.2), PX, PY, PB, bas=bas_(t), nefes=nef(t)); return x, y
# ---------- 2. kalabalık
KISI = ('08', '06', '07', '05', '04', '03', '02', '01', 'bekci'); VURUS = (1236., 2706.)
def varis(kim):                                       # halkanın o yüze değdiği an
    g = Y.YUZ[kim]['goz'][-1]; d = math.hypot(g[0]-VURUS[0], g[1]-VURUS[1]); return tVR+float(np.interp(d, [0, 760, 1500], [0, .20, 1.12]))
def yaricap(t): u = t-tVR; return float(np.interp(u, [0, .20, 1.12, 2.], [0, 760, 1500, 2150])) if u > 0 else 0.
def duygu(kim, t): a = varis(kim); return float(sg(t, a+.02, a+.42))
def kalabalik(K, kam, t, kisi=KISI, golge=.35, bul=0., sil=None):
    for i, no in enumerate(kisi):
        ad = 'l_kisi_'+no if no != 'bekci' else 'l_bekci'; f = i*1.9+.4
        if no not in Y.YUZ: O.kisi(K, ad, kam, t, egil=.02*math.sin(t*1.3+f), bas=.04*float(sg(t, tVR+.6, tVR+1.0)), golge=golge, bul=bul); continue
        e = duygu(no, t); sar = (1-e)*math.sin(2*math.pi*(2.7+.23*i)*t+f); gul = .55+.45*math.sin(2*math.pi*(1.35+.12*i)*t+f*1.7); yn = Y.YUZ[no]['yon']; sr = O.zarf(t, varis(no)-.02, .07, .03, .3)              # sar: gülme sarsıntısı; sr: halka değince irkilme
        kw = dict(e=e, bakis=(-.75 if yn < 0 else -.35, .25+.55*e), kirp=max(O.kirpma(t, i, 2.2+.3*i) if e > .8 else 0., .16*e), yas=kis((t-varis(no)-.50-.17*(i % 3))/1.25) if no in ('03', '04', '01', '06') else 0., gulme=gul, golge=golge*.6, bul=bul); sil_ = sil if sil and sil[0] == no else None
        if sil_: kw['kirp'] = max(kw['kirp'], sil_[1]); kw['yas'] = kw['yas']*(1-sil_[1]);
        if no in ('02', '06', 'bekci'): m = parca('sF2_b'+no).mil; Y.bas(K, no, m[0]-3*e, m[1]+3*sar*(1-e)+5*e-5*sr, kam, 1., (.012*sar+.045*e*(1 if yn > 0 else -1))*(0 if no == 'bekci' else 1), **kw); continue
        p = parca(ad); P_, Q_ = O.omurga(p, t, egil=(.035+.012*sar)*(1-e)-.045*e+.03*sr, bas=0., nefes=1., tohum=i, ek=()); koy(K, p, kam=kam, golge=golge, bul=bul, kukla=(P_, Q_)); b = parca('sF2_b'+no); hx, hy, ha = O.tasi(P_, Q_, *b.mil); Y.bas(K, no, hx, hy, kam, 1., ha+(1-e)*(.11*(-yn)*-1*(1 if yn < 0 else -1)*-1+.030*sar)+e*.10*(-1 if yn < 0 else 1)+.05*sr, **kw)
    return K
def parmak(K, kam, x, y, sc, t, f, a=1., bul=0.):     # alay eden parmak; halka değince düşer
    e = float(sg(t, tVR+.24, tVR+.52)); koy(K, 'l_el', x+4*math.sin(t*9+f)*(1-e)+10*e, y+3*math.sin(t*13+f)*(1-e)+120*e*e, kam, sc=sc, rot=.06*math.sin(t*9+f)*(1-e)-.75*e, golge=.4, a=a*(1-e*.0), bul=bul)
# ---------- 3. düşen damla: mercek
def damla3(F, B, x, y, R, sy=1., kuy=1.7, a=1.):
    """B: arkadaki keskin görüntü. Damlanın içinde baş aşağı görünür. (x,y) ve R 1080p birimi"""
    x, y, R = x*S, y*S, R*S
    if R < 1.2: return F
    x0, y0, x1, y1 = max(0, int(x-R*1.5-3)), max(0, int(y-R*(kuy+1.2)*sy-3)), min(W, int(x+R*1.5+4)), min(H, int(y+R*1.6*sy+4))
    if x1-x0 < 3 or y1-y0 < 3: return F
    X_, Y_ = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]; nx, ny = (X_-x)/R*sy**.5, (Y_-y)/(R*sy); ust = np.clip(-ny/kuy, 0, 1); h = np.where(ny < 0, np.sqrt(np.clip(1-ust**2, 0, 1))*(1-ust)**.55, np.sqrt(np.clip(1-ny*ny, 0, 1))); ro = np.where(ny < 0, np.abs(nx)/np.maximum(h, 1e-3), np.sqrt(nx*nx+ny*ny)); ro = np.where(ny < -kuy, 9, ro); m = np.clip((1-ro)*R*np.clip(h, .15, 1)+.5, 0, 1); yk = np.sqrt(np.clip(1-ro*ro, 0, 1)); gx, gy = np.clip(np.where(ny < 0, nx/np.maximum(h, .2), nx), -1, 1), np.clip(ny+.0, -1.2, 1)
    f = F[y0:y1, x0:x1]; go = cv2.GaussianBlur(np.roll(m, (int(.10*R), int(.05*R)), (0, 1)), (0, 0), max(.6, .10*R))[..., None]; f *= 1-go*.35*a
    ke = 1+.9*(1-yk)**2; sx_, sy_ = (x-gx*R*2.7*ke).astype(f32), (y-gy*R*1.75*ke).astype(f32); ic = cv2.remap(B, sx_, sy_, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101); L = (ic @ np.array([.114, .587, .299], f32))[..., None]; AL = np.array((.26, .62, .93), f32); C = (L*1.25*AL+ic*.55*np.array((.55, .82, 1.), f32))*(.55+.60*yk[..., None])+AL*.10                    # altın camdan bakış
    alt_ = np.clip(gy*.9+gx*.25, 0, 1)**2*np.clip(1.25-ro, 0, 1)*np.clip((ro-.35)/.4, 0, 1); C += (alt_*.75)[..., None]*np.array((.40, .80, 1.), f32); C *= (1-.80*np.clip((ro-.80)/.20, 0, 1)**1.6)[..., None]                        # altta toplanan ışık, koyu kenar
    p1 = np.exp(-(((gx+.42)*1.0+(gy+.40)*.55)/.17)**2-(((gy+.40)-(gx+.42)*.55)/.10)**2*1.0); p2 = np.exp(-((gx-.48)/.10)**2-((gy-.52)/.06)**2); C += (p1*1.05+p2*.45)[..., None]*np.array((.92, .98, 1.), f32); q = (m*a)[..., None]; f *= 1-q; f += C*q; return F
def alacakaranlik(F, g): return F*(1-g)
def kam_dus(t): x, y, z = yol(t, [(tDM, (2030, 1700, 2.25)), (tBI+.02, (2030, 1872, 2.15), cik), (tVR-.50, (1990, 1925, 2.10), io), (tVR, (VURUS[0]+34, VURUS[1]-62, 2.3), gir), (tVR+.01, (VURUS[0]+34, VURUS[1]-62, 2.3))]); a, b = el(t, 2., 4); return x+a/z, y+b/z, z
def damla_yer(t): x0, y0 = cene(tDM); return kf(t, [(tDM, (x0, y0, 6.4)), (tDM+.20, (x0+14, y0+120, 15)), (tDM+.62, (960, 570, 118), io), (tVR-.30, (962, 560, 138), io), (tVR, (960+(-34)*2.3, 540+62*2.3-20, 34), gir)])
def dusus(t):
    """(kare, ek). boşluktan levhaya: damla kareyi taşır"""
    g = float(sg(t, tDM+.14, tDM+.50)); x, y, R = damla_yer(t)
    if g < 1:
        kb = (MS.EX, MS.EY, 1.); K = MS.zemin(kb, t); kay = 1500*gir(kis((t-tDM-.05)/.52)); aglayan(K, t, kay); F0 = isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0]; F0 = hareket(parla(F0, .72, 16, .42), 0, -1500*3*kis((t-tDM-.05)/.52)**2/.52/30, 1., .5)
    if g > 0:
        k = kam_dus(t); K = zf().ciz(k); parmak(K, k, 1985, 2068, .80, t, .3); kalabalik(K, k, t); parmak(K, k, 1745, 2030, .92, t, 2.1)
        if k[1] > 2150: iki(K, k, t)
        F, E = K; isikla(K, t, -.3, -.5, guc=.75, altin=.9, cam=.4); B = F.copy(); q = float(sg(t, tVR-.30, tVR-.06)); bl = 11*(1-q)+1.; F = cv2.GaussianBlur(cv2.resize(F, (W//2, H//2), interpolation=cv2.INTER_AREA), (0, 0), bl*S/2); F = cv2.resize(F, (W, H), interpolation=cv2.INTER_LINEAR)*(.62+.30*q); F = yolbul(F, kam_dus, t, 30, .6)
        F = F if g >= 1 else F0*(1-g)+F*g; B = B if g >= 1 else F0*(1-g)+B*g
    else: F = B = F0
    u = t-tDM; sy = 1+(.13*math.exp(-1.6*u)+.035)*math.sin(u*13); damla3(F, B, x, y, R, sy, 1.75-.25*float(sg(t, tVR-.12, tVR))); isik_noktasi(F, x, y, R*1.5+8, .16, (.34, .72, 1.)); return parla(F, .84, 16, .35)
# ---------- 4. levhanın içinde: dalga, kral, eller
def halka_(K, kam, R, en=74., guc=1., bukme=9., x=VURUS[0], y=VURUS[1]):
    """oyun.halka gibi, yarıçapı elle verilen altın dalga"""
    if R <= 0 or guc <= 0: return K
    F, E = K; X, Y_, z = kam; q = z*S; dx, dy = xx-((x-X)*q+W/2), yy-((y-Y_)*q+H/2); r = np.sqrt(dx*dx+dy*dy)+1e-3; v = (r/q-R)/en; b = np.exp(-v*v); eg = -2*v*b; b2 = np.exp(-((r/q-R*.86)/(en*.6))**2)*.45; k = eg*bukme*S*guc; mx, my = (xx+dx/r*k).astype(f32), (yy+dy/r*k).astype(f32); F[:] = cv2.remap(F, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); E[:] = cv2.remap(E, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); F += ((E[..., 0]*(b+b2)*2.6+(b**3)*.30+b2*.06)*guc)[..., None]*np.array((.40, .78, 1.), f32); return K
def kam_g(t):
    y = [(tVR-.02, (VURUS[0]+34, VURUS[1]-62, 2.3)), (tVR+.08, (VURUS[0]+40, VURUS[1]-70, 2.3), io), (tVR+.52, (1900, 1912, 2.15), git), (tAC+.02, (1955, 1902, 2.25), io), (tAC+.36, (1945, 1862, 4.1), git), (tKR-.34, (1940, 1866, 4.4), io), (tKR+.06, (1010, 2010, 2.75), git), (tEL+.04, (1004, 2022, 2.9), io), (tEL+.40, (1268, 2262, 6.3), git), (tCZ+.10, (1266, 2264, 6.45), io), (tKP, (1262, 2272, 6.2), io), (tKP+.46, (1058, 1950, 3.35), git), (tON, (1052, 1948, 3.45), io), (tAR-.06, (1050, 1946, 3.55), io), (tBZ+.18, (1000, 1932, 3.62), git), (tDN, (1002, 1930, 3.78), lambda u: u), (tYL, (1003, 1930, 3.80), io), (tYL+.44, (1262, 2660, 2.9), git), (tAY+.30, (1270, 2664, 3.05), io), (tE2-.02, (1470, 3480, 1.75), io), (tKM, (1560, 3560, 1.70), io), (tCM+.02, (1650, 2700, 1.42), git), (eCM-.05, (1652, 2690, 1.55), io), (tSN-.10, (1640, 2800, 9.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 2.0, 9); s = O.sars(t, [(tVR, 16.), (tCZ+.02, 8.), (tBZ+.06, 9.), (tCM+.10, 12.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
def iki(K, kam, t, kral=True, genc=True):
    """kral ve genç adam, levha boyunda (geniş plan)"""
    sr = float(sg(t, tAR, tBZ+.1)) if t > tAR else 0.
    if genc: koy(K, 'l_sinon', 1262-70*sr, 2690, kam, golge=.35)
    if kral:
        el_ = O.zarf(t, tKR+.10, .20, .5, .5); nd = .16*O.zarf(t, tKR+.04, .16, .10, .28); p = parca('l_priamos_govde'); P_, Q_ = O.omurga(p, t, egil=.02*el_, nefes=1., tohum=2, ek=[((908, 2213), (52*el_, -66*el_)), ((905, 2170), (30*el_, -34*el_))]); x = p.mil[0]+165*sr; koy(K, p, x, p.mil[1], kam, golge=.35, kukla=(P_, Q_)); hx, hy, ha = O.tasi(P_, Q_, 893, 1992)
        P._koy(K, 'l_priamos_bas', P.yuz_priamos((.9, .25), max(.12, O.kirpma(t, 3, 2.6)), None, .24+.6*kis((t-tKR+.1)/1.6)), hx+165*sr, hy, kam, 1., ha+nd, dict(golge=.2))
    return K
# ---------- eller: bileklerde ip, düğüm açılır
IPLER = dict(sol=[[(1220, 2283.6), (1230, 2287.4), (1240, 2289), (1251, 2288.4), (1262, 2285), (1272, 2280)], [(1222, 2276.6), (1232, 2280.6), (1242, 2282.2), (1252, 2281.4), (1262, 2278), (1270, 2273)]], sag=[[(1256, 2264.6), (1267, 2269), (1278, 2271), (1289, 2270.4), (1299, 2267.4), (1312, 2262)], [(1258, 2257.4), (1268, 2262), (1279, 2264), (1289, 2263.4), (1299, 2260), (1309, 2255)]], bog=[[(1259.6, 2252), (1260.6, 2262), (1262.4, 2274), (1265.4, 2286), (1270, 2296)], [(1266.4, 2251), (1267.4, 2261), (1269, 2272), (1272, 2283), (1276, 2292)]], dugum=[[(1257, 2267), (1261, 2261.4), (1268.4, 2261), (1273.4, 2265.4), (1271.4, 2272), (1264, 2273.4), (1258.6, 2270.4)]], uc=[[(1267, 2270), (1272, 2279), (1272.4, 2291), (1277.4, 2300), (1275, 2312), (1280, 2324), (1277, 2336)], [(1260, 2265), (1252, 2257.6), (1243.4, 2257.6), (1237, 2263.4), (1235.4, 2272)]])
def bag_maske(kam):                                   # bileklerin arkasına dolanan turlar kesilir
    p = parca('l_ip_bag'); X, Y_, z = kam; q = z*S; d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    m = q/d[0]; return cv2.warpAffine(d[1][..., 3], np.array([[m, 0, (p.x0-X)*q+W/2], [0, m, (p.y0-Y_)*q+H/2]], np.float64), (W, H), flags=cv2.INTER_LINEAR).astype(f32)*f32(1/255)
def eller(K, kam, t):
    ay = float(sg(t, tCZ+.12, tCZ+.75)); p = parca('l_sinon_eller_bos'); sL, sR = -7*ay, 9*ay; ov = 3*math.sin(t*5)*ay                        # çözülen eller hafifçe ayrılır, bilek ovulur
    ek = [((1235, 2300), (sL, 2*ay+ov*.4)), ((1290, 2290), (sR, 1*ay-ov*.4)), ((1262, 2180), (0, 0)), ((1130, 2250), (0, 0)), ((1395, 2230), (0, 0)), ((1180, 2370), (0, 0)), ((1340, 2370), (0, 0)), ((1262, 2366), (0, 0))]; koy(K, p, kam=kam, kukla=([q[0] for q in ek], [(q[0][0]+q[1][0], q[0][1]+q[1][1]) for q in ek]))
    c = kis((t-tCZ+.26)/.30); d = kis((t-tCZ-.03)/.62); dd = 34*d+330*d*d; bk = (1372+46*cik(kis((t-tCZ+.24)/.34)), 2292+10*cik(c))            # c: çekiliş, d: dökülüş, bk: bekçinin yumruğu
    mk = bag_maske(kam) if d <= 0 else None; w = lambda q, j, f=1.: [(1266+(x-1266)*(1+.30*d)+9*d*math.sin(j*2+i*.9), y+dd*(1+.10*j)*f+16*d*math.sin(i*1.1+j*1.7)) for i, (x, y) in enumerate(q)]; a = 1.
    if t < tCZ+.62:
        for j, q in enumerate(IPLER['sol']+IPLER['sag']): IP.ip(K, kam, w(q, j), 5.6, golge=.35, maske=mk, kay=-12*c)
    # bekçinin tuttuğu uç: gergin, çekince uzar
    dg = (1267, 2270); u1 = [(dg[0], dg[1]+dd*.9), (1290, 2281+dd*.7+7*(1-c)), (1326, 2291+dd*.35+4*(1-c)), bk]; tt = 1.6*math.sin(t*60)*O.zarf(t, tCZ-.28, .06, .16, .1); u1 = [(x, y+tt*(0 < i < 3)) for i, (x, y) in enumerate(u1)]
    if t < tCZ+.62: [IP.ip(K, kam, w(q, j+4), 5.4, golge=.35, s0=.0, s1=1-.45*c, kay=-10*c) for j, q in enumerate(IPLER['bog'])]
    IP.ip(K, kam, u1, 4.6, golge=.4, kay=-34*c-30*d)
    if c < 1: IP.ip(K, kam, IPLER['uc'][1], 3.9, s1=1-.96*c, kay=20*c)
    if t < tCZ+.62: q = IPLER['dugum'][0]; cx, cy = 1265.4, 2267; k_ = 1-.30*c+1.3*d; IP.ip(K, kam, w([(cx+(x-cx)*k_, cy+(y-cy)*k_) for x, y in q], 6), 5.2, golge=.35, s1=1-.18*c-.3*d, kay=14*c)
    # bekçinin yumruğu
    pb = parca('l_bekci'); koy(K, pb, pb.mil[0]+(bk[0]-1372)+10, pb.mil[1]+(bk[1]-2292)+4, kam, golge=.35, bul=1.2); return K
# ---------- 5. kral konuşur, sarılır
def yer_(kim, kam, dx=0., dy=0.): o = P.TARIF[kim]; return (o['orta'][0]+dx-kam[0])*kam[2]+960, (o['orta'][1]+dy-kam[1])*kam[2]+540, (o['kutu'][3]-o['kutu'][1])*kam[2]
def kral_(K, kam, t, dx=0., dy=0., rot=0., asa=0., a=1., **k):
    """asa 0: elinde .. 1: bırakmış (yana devrilip kareden düşer)"""
    x, y, boy = yer_('priamos', kam, dx, dy); nf = k.pop('nefes', 0.); b = k.pop('bas', 0.); L = [('sF2_kral', None, (893, 1992-1.7*nf), 0., {})]
    if asa < 1: L.append(('sF2_asa', None, (905-60*asa*asa, 2150+190*asa*asa), -1.05*asa, {}))
    L.append(P._bas('priamos', 'p_priamos_bas', P.yuz_priamos(**k), b, nf, None)); return P._kur(K, 'priamos', L, x, y, boy, None, rot, False, dict(a=a, golge=.40, gx=8, gy=10, gb=14))
def genc_(K, kam, t, dx=0., dy=0., rot=0., a=1., **k): x, y, boy = yer_('sinon', kam, dx, dy); return P.sinon(K, x, y, boy, rot=rot, a=a, golge=.35, gx=6, gy=10, gb=12, **k)
HK, HS = (168., 4., .055), (-292., -58., -.10)        # sarılmış hâl: kralın ve gencin (dx, dy, dönme)
def sarilma(t):
    """0 ayrı .. 1 sarılmış; kral önce davranır"""
    return O.vur(t, tAR+.06, .46, .10, .05), O.vur(t, tAR+.16, .44, .06, .06)
def ikili(K, kam, t, don=None, a=1.):
    uk, ug = sarilma(t); pt = O.zarf(t, tBZ+.36, .10, .02, .14)+O.zarf(t, tBZ+.62, .10, .02, .14)+O.zarf(t, tBZ+.86, .10, .02, .14)            # sırtına iki üç kez vurur
    ag = P.soz_agzi(t, 'F12'); nf = .5+.5*math.sin(t*1.9); bas_yok = O.gec(t, [(0, .1), (tKI, .22), (tOL-.05, .42), (tON, .05), (tUN, .30), (tAR, .25), (tBZ, .95)], .3, .05, .08); yan = .030*math.sin((t-tON)*9)*O.zarf(t, tON, .1, .6, .3)                      # "onları unut": başını iki yana sallar
    kp = max(O.kirpma(t, 2, 2.3), O.zarf(t, tUN+.25, .10, .12, .14), float(sg(t, tBZ-.05, tBZ+.18)), .10); ky = .26+.74*kis((t-tUN-.1)/(tDN-tUN)); bk = O.gec(t, [(0, (1., .25)), (tON-.02, (.15, -.35)), (tUN+.12, (1., .15)), (tAR, (1., .35))], .16, 0, .05)
    # genç adam arkada: sarılırken kralın başının ardından geçip omzundan çıkar
    gz = O.gec(t, [(0, (-.35, 1.)), (tOL, (-.85, .1)), (tUN, (-.35, 1.))], .16, 0, .05); kg = max(O.zarf(t, tOL-.14, .07, .03, .10), .30, .97*float(sg(t, tAR+.1, tAR+.34))-.42*float(sg(t, tBZ+.1, tBZ+.5)), O.zarf(t, tUN+.4, .08, .05, .12))
    if don is not None: gz, kg = (0., 0.), max(.04, 1-abs(don-.55)/.09 if abs(don-.55) < .09 else 0.)
    ug2 = kis(ug, 0, 1.2); yk = -34*math.sin(math.pi*kis(ug)); genc_(K, kam, t, HS[0]*ug2, HS[1]*ug2+yk*0+2.2*pt, HS[2]*ug2, a, bakis=gz, kirp=min(1, kg), yas=.62 if t < tKI+4 else .62, bas=.62-.52*float(sg(t, tAR, tBZ+.1))-.25*O.zarf(t, tOL-.05, .15, .5, .3), nefes=.5+.5*math.sin(t*2.6), omuz=.25*O.zarf(t, tKI+.9, .1, .05, .3)+.3*O.zarf(t, tBZ+.42, .1, .05, .3), agiz=.04, ton=(.80, .80, .82) if ug > .5 else None)
    kral_(K, kam, t, HK[0]*uk+1.5*pt, HK[1]*uk+1.2*pt, HK[2]*uk+yan+.008*pt, kis((t-tAR+.10)/.46), a, bakis=bk, kirp=min(1, kp), agiz=ag, yas=ky, bas=bas_yok, nefes=nf); return K
def zemin2(K, kam, t):                               # ikilinin arkası: levha, mercek dışı
    F, E = K; F[:] = cv2.resize(cv2.GaussianBlur(cv2.resize(F, (W//2, H//2), interpolation=cv2.INTER_AREA), (0, 0), 3.4*S), (W, H), interpolation=cv2.INTER_LINEAR)*.80; E[..., 0] *= .4; return K
# ---------- 6. ip yılan olur
YOL = [(1196, 2712), (1232, 2726), (1268, 2712), (1296, 2736), (1330, 2790), (1352, 2870), (1316, 2950), (1330, 3040), (1396, 3110), (1420, 3200), (1376, 3290), (1384, 3390), (1440, 3480), (1452, 3580), (1420, 3680), (1436, 3780), (1490, 3842)]
@functools.lru_cache(1)
def yol_ip():
    Q = egri(YOL, 700); return Q, np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]
def yilan(K, kam, t, on=True, arka=True):
    """yerde yatan ip kalkar, sürünür, sol ön bacağa sarılıp göğüsten boyna çıkar"""
    Q, L = yol_ip(); boy = 330.; g = kf(t, [(tAY-.10, boy), (tAY+.34, boy+10), (tE2-.04, L[-1]), (tKM, L[-1]+430, lambda u: u), (tCM+.16, L[-1]+1500, io)], io); bas_u = min(g, L[-1]); kuy = max(0., g-boy-420*float(sg(g, L[-1], L[-1]+500)))
    kv = 13*float(sg(t, tAY+.20, tAY+.45))*(1-float(sg(t, tE2-.10, tE2+.05))); s = np.linspace(min(kuy, bas_u-1), bas_u, 150); C = np.stack([np.interp(s, L, Q[:, 0]), np.interp(s, L, Q[:, 1])], 1)
    if kv > .1: d = np.gradient(C, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); C = C+np.stack([-d[:, 1], d[:, 0]], 1)*(kv*np.sin(s*.042-t*2.))[:, None]*np.clip((bas_u-s)/40, 0, 1)[:, None]
    kalk = O.zarf(t, tAY-.02, .22, .16, .2)*(1 if g < L[-1] else 0)        # başını kaldırır, sağa sola bakar
    if kalk > 0: w = np.clip((s-(bas_u-86))/86, 0, 1); C = C+np.stack([w*w*(26*math.sin(t*9))*kalk, -w**1.6*92*kalk], 1)
    if arka: IP.ip(K, kam, C, 7.5, hazir=True, golge=.5, gx=5, gy=10+26*kalk, gb=7+6*kalk, kay=-g/1.34)
    tm = g-L[-1]                                     # bacağa sarılan boy
    if tm > 0:
        BAC = lambda y: (np.interp(y, [2900, 3200, 3350, 3500, 3650, 3780, 3840], [1470, 1530, 1560, 1562, 1566, 1562, 1550]), np.interp(y, [2900, 3200, 3350, 3500, 3650, 3780, 3840], [100, 62, 50, 42, 36, 42, 56])); n_ = 420; tur = np.linspace(0, 5.0, n_); yb = 3838-tur*106; bx, br = BAC(yb); th = tur*2*math.pi+math.pi*.95; xs, ys_ = bx+br*np.cos(th)*1.08, yb+np.sin(th)*13; Ls = np.r_[0, np.cumsum(np.hypot(np.diff(bx+br*1.08*np.cos(th)), np.diff(yb+13*np.sin(th))))]; u = np.sin(th) > -.02; m = Ls <= tm*2.6
        parc = np.split(np.arange(n_), np.nonzero(np.diff(u.astype(int)))[0]+1)
        for pp in parc:
            if u[pp[0]] and m[pp].sum() > 3 and on: pp = pp[m[pp]]; IP.ip(K, kam, np.stack([xs[pp], ys_[pp]], 1), 8.5, hazir=True, golge=.55, gx=3, gy=8, gb=6, kay=-g/1.5)
        ty = tm-520                                  # göğüsten boyna: iki tur
        if ty > 0 and on:
            GO = egri([(1500, 3310), (1440, 3180), (1420, 3020), (1450, 2860), (1500, 2730), (1500, 2640)], 160); Lg = np.r_[0, np.cumsum(np.hypot(*np.diff(GO, axis=0).T))]; q = kis(ty/420); IP.ip(K, kam, GO, 9., s1=max(.02, q), hazir=True, golge=.55, gx=4, gy=8, gb=7, kay=-g/1.6)
            for j, (y0, gec_) in enumerate(((2636, 400), (2606, 560), (2578, 720))):
                v = kis((ty-gec_)/170); sk = 1-.045*O.vur(t, tCM+.10, .12, 0, .5)*(t > tCM)
                if v > 0: thb = np.linspace(math.pi*1.02, -.10, 70); cx, rx = 1640+j*7, (154-j*9)*sk; IP.ip(K, kam, np.stack([cx+rx*np.cos(thb), y0+np.sin(thb)*(52-3*j)*sk], 1), 10., s1=max(.03, v), hazir=True, golge=.6, gx=3, gy=9, gb=7, kay=-g/1.8)
    return K
# ---------- kare
def gercek(t, don=None):
    if t < tVR: return dusus(t), None
    k = kam_g(t); K = zf().ciz(k); F, E = K; x, y, z = k
    if t < tKP+.36:
        sil = O.zarf(t, tAC+.42, .14, .22, .16); kisi = KISI if x > 1500 else ('bekci',) if x < 1330 and z < 5 else ()
        if z < 5 and y < 2300: parmak(K, k, 1985, 2068, .80, t, .3)
        if z < 5: kalabalik(K, k, t, kisi, sil=('03', sil) if sil > 0 else None)
        if x < 1700 and z < 5: iki(K, k, t)
        if x > 1500 and z < 3.6 and y < 2300: parmak(K, k, 1745, 2030, .92, t, 2.1)
        if sil > 0 and x > 1600: silen(K, k, sil, t)
        if t > tEL-.05 and x < 1500: eller(K, k, t) if z > 3.4 else None
        halka_(K, k, yaricap(t), 80, 1.0*(1-float(sg(t, tVR+.75, tVR+1.15)))) if t < tVR+1.2 else None
        if t < tVR+.6: MS.damlacik(K, k, *VURUS, t, tVR, 90, 560, .55, 7, 1.1); MS.su_halka(K, k, *VURUS, t, tVR, 2, 330, .7); isik_noktasi(F, (VURUS[0]-x)*z+960, (VURUS[1]-y)*z+540, 70, 1.1*math.exp(-9*(t-tVR)))
    if t >= tKP+.10 and t < tYL+.30:
        g = float(sg(t, tKP+.12, tKP+.34))*(1-float(sg(t, tYL+.14, tYL+.28))); K0 = (F.copy(), E.copy()) if g < 1 else None; zemin2(K, k, t); ikili(K, k, t, don)
        if g < 1: F *= g; F += K0[0]*(1-g); E *= g; E += K0[1]*(1-g)
    if t >= tYL+.10:
        gf = float(sg(t, tYL+.12, tYL+.2))
        if t > tE2-.6 or y > 3000: pass
        if y < 3080: iki(K, k, t)
        b = O.gec(t, [(0, SOL), (tCM+.14, BIZ)], .18, 0, .05) if False else tuple(p+(q-p)*O.vur(t, tCM+.16, .20, 0, .05) for p, q in zip(SOL, BIZ)); yilan(K, k, t, on=False)
        if y > 2300 and t > tAY+.3: at(K, k, bakis=b, kirp=.95*O.zarf(t, tCM+.02, .07, .03, .12), bas=-.02+.05*O.zarf(t, tCM+.10, .10, .1, .5), t=t)
        yilan(K, k, t, arka=False)
    lx = kf(t, [(tVR, -.5), (tKR, .2), (tKI, -.45), (tDN, -.30), (tCM, .3)]); isikla(K, t, lx, -.5, guc=.80, altin=.95, cam=.45); F = parla(F, .84, 16, .34)
    if z > 3.0 and t < tKP: F = odak(F, 0, 0, .62, 4., float(sg(z, 3.2, 4.2)))
    return F, kam_g
def silen(K, kam, u, t): return K
def kare_f(t, don=None):
    F, yl = gercek(t, don)
    if yl is not None: F = yolbul(F, yl, t, 30, .5)
    g = float(sg(t, tSN-.42, tSN-.10)); return O.ortu(F, g, (.93, .95, .97))
DON_YUZ = None
def don_yuz():
    k = kam_g(tDN); uk, ug = sarilma(tDN); x, y, boy = yer_('sinon', k, HS[0]*ug, HS[1]*ug); a = P.yeri('sinon', (1214, 1950), x, y, boy, bas=.10, rot=HS[2]*ug); return round(a[0], 1), round(a[1], 1), round(70*boy/200., 1)
