"""E sahnesinin kendi parçaları (hepsi gerçek levhanın kesiklerinden ya da onların diliyle boyanmış): python s_E_parca.py sinon|camur|bekci|golcuk|hepsi
  sE_sinon        genç adamın başsız gövdesi: levhadaki beden + bağlı eller + portrenin omuzları, tek kat (4x). Mil ayakta (1262,2690), boyun (1256,2008)
  sE_sinon_camur  aynı yere oturan çamur katı: sıçrıntı, süzülen damla, bacaklarda sıva
  sE_bekci, sE_bekci_kol   ipi tutan çoban: başsız kolsuz gövde, dirsekten dönen kol (başı: s_E_yuz '13b')
  sE_golcuk_a, sE_golcuk_o çamur birikintisi: arka ve ön yarı (ön yarı bacakların önüne gelir). Mil ortası (0,0)"""
import sys, json, numpy as np, cv2, math
from motor import KLASOR, f32
import portre
def oku(ad): im = cv2.imread(f'{KLASOR}/{ad}.png', -1).astype(f32); return im, json.load(open(f'{KLASOR}/{ad}.json'))
def yaz(ad, im, k, x0, y0, mil, **ek): cv2.imwrite(f'{KLASOR}/{ad}.png', np.clip(im+.5, 0, 255).astype(np.uint8)); json.dump(dict(olcek=k, x0=x0, y0=y0, mil=list(mil), **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape)
def yerles(ad, k, x0, y0, w, h, al=None):
    """parçayı (x0,y0,k) tuvaline önçarpımlı koyar"""
    im, j = oku(ad); a = im[..., 3:]/255; im = np.dstack([im[..., :3]*a, im[..., 3]]); s = k/j['olcek']
    if s < 1: im = cv2.GaussianBlur(im, (0, 0), .35/s) if s < .9 else im
    q = cv2.warpAffine(im, np.float32([[s, 0, (j['x0']-x0)*k], [0, s, (j['y0']-y0)*k]]), (w, h), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); q = np.clip(q, 0, 255); return q if al is None else q*al
def ust_uste(A, B): return A*(1-B[..., 3:]/255)+B
def coz(P): a = P[..., 3:]/255; return np.dstack([P[..., :3]/np.maximum(a, 1e-3), P[..., 3]])
K_, X0, Y0, W_, H_ = 4, 1062., 1952., 1480, 2992
def izgara(): yy, xx = np.mgrid[0:H_, 0:W_].astype(f32); return (xx+.5)/K_+X0, (yy+.5)/K_+Y0
def sinon():
    X, Y = izgara(); yum = portre.yum; G = yerles('l_sinon_govde', K_, X0, Y0, W_, H_); e = yerles('l_sinon_eller', K_, X0, Y0, W_, H_, (1-yum(Y, 2322, 2372))[..., None]*yum(Y, 2146, 2172)[..., None]); p = yerles('p_sinon_govde', K_, X0, Y0, W_, H_, (1-yum(Y, 2150, 2185))[..., None])
    kot = np.clip(1-np.abs(X-1246)/200, 0, 1)           # alt etek: levhanın kendi eteği ellerin altındaki yeni bordoya karışsın
    p *= np.maximum(1-yum(Y, 2085, 2120), np.clip(np.maximum(G[..., 3], e[..., 3])/255, 0, 1))[..., None]; T = ust_uste(ust_uste(G, e), p); L = T[..., :3] @ np.array([.114, .587, .299], f32); m = (yum(Y, 2300, 2360)*(1-yum(Y, 2410, 2450))*(1-yum(L, 26, 60)))[..., None]*(T[..., 3:]/255); T[..., :3] = T[..., :3]*(1-.55*m)+np.array((26, 14, 58), f32)*.55*m; yaz('sE_sinon', coz(T), K_, X0, Y0, (1262., 2690.), boyun=[1256., 2008.])
# ---------- çamur
CK, CO, CA = np.array((13, 17, 25), f32), np.array((30, 44, 66), f32), np.array((78, 122, 158), f32)       # koyu, orta, parlak kenar
def leke(m, k, r=3., tohum=0, isl=1.):
    """yumuşak yükseklik alanından (0..1) parlak, kabarık çamur boyası: BGRA"""
    h, w = m.shape; a = np.clip((m-.42)*9, 0, 1); hh = cv2.GaussianBlur(np.clip(m, 0, 1), (0, 0), r); nx, ny = cv2.Sobel(hh, cv2.CV_32F, 1, 0, ksize=3)*r*2.2, cv2.Sobel(hh, cv2.CV_32F, 0, 1, ksize=3)*r*2.2; isik = np.clip(nx*.55+ny*.85, -1, 1.4); g = portre.tane(h, w, k, tohum); C = CK+(CO-CK)*np.clip(.45+isik*1.1+.06*g, 0, 1)[..., None]; C = C+(CA-C)*(np.clip(isik*1.9-.62, 0, 1)**1.3)[..., None]*(.35+.65*isl); pr = np.clip(isik*2.6-1.9, 0, 1)[..., None]*isl; C = C*(1-pr)+np.array((196, 206, 212), f32)*pr; kn = np.clip(1-np.abs(m-.46)/.07, 0, 1)[..., None]*a[..., None]; C = C*(1-.6*kn)+np.array((14, 14, 18), f32)*.6*kn; return np.dstack([C, a*255])
def gurultu(h, w, s, r): n = cv2.resize(cv2.GaussianBlur(r.normal(size=(int(h/s)+4, int(w/s)+4)).astype(f32), (0, 0), .9), (w, h), interpolation=cv2.INTER_CUBIC); return n/n.std()
def camur():
    X, Y = izgara(); r = np.random.default_rng(21); G, _ = oku('sE_sinon'); go = G[..., 3]/255; h, w = X.shape; n1, n2, n3 = gurultu(h, w, 46, r), gurultu(h, w, 18, r), gurultu(h, w, 9, r); yum = portre.yum
    M = np.zeros((h, w), f32)
    M = np.maximum(M, .30*yum(Y, 2470, 2560)+.34*yum(Y, 2560, 2665)+.13*n1*yum(Y, 2470, 2560)+.06*n2)                          # ayaklar ve bilekler sıvalı
    M = np.maximum(M, (.52*np.exp(-((Y-2504)/40)**2)+.13*n1+.05*n3)*yum(Y, 2425, 2470))                  # dizler
    M = np.maximum(M, (.42*np.exp(-((Y-2434)/36)**2)+.16*n1+.05*n2)*yum(Y, 2330, 2420))                  # etek ucu
    def damla(x, y, b, a=0., uz=1.): return np.clip(1.15-np.sqrt((((X-x)*math.cos(a)+(Y-y)*math.sin(a))/(b*uz))**2+((-(X-x)*math.sin(a)+(Y-y)*math.cos(a))/b)**2)*.62, 0, 1)
    for i in range(150):                                 # sıçrıntı: aşağıda iri ve sık, yukarı çıktıkça ufak
        u = r.random()**1.7; y = 2660-u*640; x = 1246+r.normal()*92; b = (1.6+7.5*r.random()**2.2)*(1-.55*u); a = math.atan2(y-2720, x-1230)+r.normal()*.25; M = np.maximum(M, damla(x, y, b, a, 1.+1.3*r.random()*(b > 3)))
    for x, y, b, l in ((1138, 2498, 4.2, 70), (1158, 2524, 3.2, 48), (1246, 2512, 4.4, 84), (1282, 2532, 3.4, 60), (1120, 2440, 3.6, 40), (1312, 2424, 3.8, 34), (1190, 2392, 3.0, 40)):      # süzülen damlalar
        q = np.exp(-((X-x-1.6*np.sin((Y-y)*.09))/(b*.52))**2)*yum(Y, y-6, y+4)*(1-yum(Y, y+l-3, y+l+1)); M = np.maximum(M, .9*q); M = np.maximum(M, damla(x+1.6*math.sin(l*.09), y+l, b*.95, math.pi/2, 1.35))
    im = leke(cv2.GaussianBlur(M, (0, 0), 1.6), K_, 3.2, 7); im[..., 3] *= np.clip(cv2.erode(go, np.ones((5, 5), np.uint8)), 0, 1); yaz('sE_sinon_camur', im, K_, X0, Y0, (1262., 2690.))
def golcuk():
    k = 3; x0, y0, w, h = -470., -130., 940*k, 300*k; yy, xx = np.mgrid[0:h, 0:w].astype(f32); X, Y = (xx+.5)/k+x0, (yy+.5)/k+y0; r = np.random.default_rng(5); n1, n2, n3 = gurultu(h, w, 150, r), gurultu(h, w, 48, r), gurultu(h, w, 16, r)
    a, b = 400., 84.; d = np.sqrt((X/a)**2+(Y/b)**2); th = np.arctan2(Y/b, X/a); M = np.clip(1.32-d*(.86+.055*np.sin(th*5+1)+.04*np.sin(th*9+2))+.035*n1+.02*n2, 0, 1)
    for i in range(26): t = r.random()*6.283; q = 1.02+.20*r.random(); s = 3+7*r.random()**2; M = np.maximum(M, np.clip(1.2-np.sqrt(((X-a*q*math.cos(t))/(s*1.7))**2+((Y-b*q*math.sin(t))/(s*.8))**2)*.62, 0, 1))
    im = leke(cv2.GaussianBlur(M, (0, 0), 2.6), k, 9., 3, .22); C = im[..., :3]; ic = np.clip((M-.62)*5, 0, 1)      # içi düz ve parlak su: levhanın altın taramasıyla halkalar
    for q, al in ((.24, .55), (.40, .5), (.56, .55), (.70, .6)):
        e = np.abs(d*(1+.03*np.sin(th*4+q*9)+.012*n2)-q)*a/1.9; ln = np.clip(1.15-e, 0, 1)*np.clip(.55+.75*np.sin(th*3.1+q*17)+.25*n3, 0, 1)*ic; C[:] = C*(1-(ln*al)[..., None])+np.array((70, 122, 160), f32)*(ln*al)[..., None]
    par = np.exp(-(((X+120)/150)**2+((Y+34)/11)**2))+.7*np.exp(-(((X-170)/90)**2+((Y+48)/7)**2)); C[:] = C+np.array((92, 84, 80), f32)*(par*ic*np.clip(.6+.25*n3, 0, 1))[..., None]
    y_on = 6+5*np.sin(X*.021)+3*np.sin(X*.057+1); on = np.clip((Y-y_on)*k+.5, 0, 1); dud = np.exp(-((Y-y_on-2.2)/2.0)**2)*on; O = im.copy(); O[..., :3] = O[..., :3]*(1-.62*dud[..., None])+np.array((96, 140, 170), f32)*.62*dud[..., None]; O[..., 3] *= on; yaz('sE_golcuk_a', im, k, x0, y0, (0., 0.)); yaz('sE_golcuk_o', O, k, x0, y0, (0., 0.))
# ---------- çoban
def bekci():
    im, j = oku('l_bekci'); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]
    def cok(P, y=1.2): m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((np.array(P, np.float64)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), y)
    BAS = [(1340,1840),(1600,1840),(1600,1957),(1546,1959),(1551,1985),(1548,2008),(1526,2024),(1506,2037),(1482,2036),(1467,2016),(1459,2002),(1424,2003),(1395,1975),(1340,1968)]; b = cok(BAS); q = im.copy(); q[..., 3] *= b; yaz('sE_bekci_bas', q[:int((2042-y0)*k)], k, x0, y0, (1484., 2022.))
    KOL = [(1344,2262),(1392,2255),(1430,2257),(1452,2242),(1484,2231),(1504,2237),(1512,2256),(1506,2282),(1478,2299),(1440,2307),(1400,2309),(1366,2310),(1344,2296)]; ko = cok(KOL); q = im.copy(); q[..., 3] *= ko; a, c = int((2215-y0)*k), int((2325-y0)*k); yaz('sE_bekci_kol', q[a:c], k, x0, y0+a/k, (1496., 2262.))
    g = im.copy(); UST = [(1330,1830),(1610,1830),(1610,1962),(1556,1962),(1549,1990),(1530,2004),(1512,2014),(1496,2009),(1472,2012),(1462,2007),(1330,2007)]; g[..., 3] *= 1-cok(UST); ic = (cok(KOL, .5) > .02).astype(np.uint8); ic = cv2.dilate(ic, np.ones((9, 9), np.uint8)); dis = (g[..., 3] < 60).astype(np.uint8)
    s = .25; kk = cv2.resize(g[..., :3], None, fx=s, fy=s, interpolation=cv2.INTER_AREA).astype(np.uint8); mm = (cv2.resize(ic, (kk.shape[1], kk.shape[0]), interpolation=cv2.INTER_AREA) > 0).astype(np.uint8); dm = (cv2.resize(dis, (kk.shape[1], kk.shape[0])) > 0).astype(np.uint8); X = np.arange(kk.shape[1])/(k*s)+x0; kk[..., :][(mm > 0) & (X[None] < 1398)] = (40, 26, 24); dolu = cv2.inpaint(kk, ((mm > 0) & (dm == 0)).astype(np.uint8), 5, cv2.INPAINT_TELEA); dolu = cv2.resize(cv2.GaussianBlur(dolu.astype(f32), (0, 0), 1.2), (w, h), interpolation=cv2.INTER_CUBIC)+portre.tane(h, w, 4, 2)[..., None]*4; a = cv2.GaussianBlur(ic.astype(f32), (0, 0), 2)[..., None]; g[..., :3] = g[..., :3]*(1-a)+dolu*a; X2, Y2 = (np.arange(w)+.5)/k+x0, (np.arange(h)+.5)/k+y0; cik = (X2[None] < np.interp(Y2, (2250, 2316), (1396, 1373))[:, None]) & (Y2[:, None] > 2250) & (Y2[:, None] < 2318); g[..., 3] = np.where(cik & (ic > 0), 0, g[..., 3]); yaz('sE_bekci', g, k, x0, y0, (1440., 2700.), boyun=[1484., 2022.])
# ---------- alaycı parmak: l_el + bağlı ellerin yeninden aynalanmış, turkuaza boyanmış kol
def parmak():
    k = 8; x0, y0, w, h = 2076., 3040., 250*k, 200*k; el, j = oku('l_el'); yen, jy = oku('l_sinon_eller'); P = [(1126,2206),(1140,2198),(1160,2195),(1188,2191),(1216,2206),(1252,2243),(1256,2251),(1246,2257),(1238,2264),(1233,2274),(1232,2284),(1215,2281),(1186,2272),(1150,2256),(1129,2234),(1120,2214)]
    m = np.zeros(yen.shape[:2], np.uint8); cv2.fillPoly(m, [np.round((np.array(P, np.float64)-(jy['x0'], jy['y0']))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); yen = yen.copy(); yen[..., 3] *= cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 1.5)
    q = yen[..., :3]/255; yes = np.clip((q[..., 1]-q[..., 2])*9, 0, 1)[..., None]; L = (q @ np.array([.114, .587, .299], f32))[..., None]; yen[..., :3] = (q*(1-yes)+yes*np.clip(L*np.array((3.0, 1.75, .55), f32)+np.array((.03, .012, 0), f32), 0, 1))*255      # yeşil -> turkuaz lacivert
    a = yen[..., 3:]/255; Y_ = np.dstack([yen[..., :3]*a, yen[..., 3]]); s = 1.02; th = math.radians(-6); c, n = math.cos(th)*s, math.sin(th)*s      # ayna: x -> -x; kol ağzı (1243,2268) bileğe (2160,3186)
    ox, oy = (1243-jy['x0'])*k, (2268-jy['y0'])*k; tx, ty = (2158-x0)*k, (3185-y0)*k; M = np.float32([[-c, -n, tx+c*ox+n*oy], [-n, c, ty+n*ox-c*oy]]); K = cv2.warpAffine(Y_, M, (w, h), flags=cv2.INTER_CUBIC); T = np.zeros((h, w, 4), f32); ae = el[..., 3:]/255; E = np.dstack([el[..., :3]*ae, el[..., 3]]); a0, b0 = int((j['x0']-x0)*k), int((j['y0']-y0)*k); T[b0:b0+E.shape[0], a0:a0+E.shape[1]] = E; T = ust_uste(T, np.clip(K, 0, 255)); yaz('sE_parmak', coz(T), k, x0, y0, (2160., 3186.), uc=[2087., 3193.])
if __name__ == '__main__':
    for q in (['sinon', 'camur', 'bekci', 'golcuk'] if sys.argv[1] == 'hepsi' else sys.argv[1:]): globals()[q]()
