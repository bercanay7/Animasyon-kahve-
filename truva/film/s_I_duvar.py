"""I01: surun İÇ yüzü. Biz şehrin içindeyiz; küçük kapının kemerinden dışarısı (gerçek levhanın dünyası) görünür. Tuğlalar tek tek sökülür, duvar bize doğru yıkılır.
Duvarın kendi dünyası: 640 x 360 birim (kam=(320,180,3) tam kare). Kemer ortası (236, 226), açıklık yarı eni 41, tepesi y 185, eşik y 322.
  duvar(K, kam, t, VURUS, SOKUM, dis)   K: dışarısının karesi (F, E): sökülen yerlerden görünür. Döner: açıklık maskesi (ekran, 0..1)
  python s_I_duvar.py kur     parçaları üretir (sI_duvar, sI_yer, sI_parmak, sI_uzanan_1..3)"""
import sys, math, functools, numpy as np, cv2
from motor import *
import motor, oyun as O
CX, KY0, RI, RO, YER_ = 236., 226., 41., 55., 322.      # kemerin ortası, yay başlangıcı, iç/dış yarıçap, eşik
BO, EN = 14., 31.
@functools.lru_cache(None)
def tuglalar():
    """[(x0, y0, en, tür)] tür 0 tuğla; kemer taşları ayrı: tas()"""
    r = np.random.default_rng(41); o = []; y = -8.; i = 0
    while y < YER_:
        x = -34+(i % 2)*EN/2+r.uniform(-3, 3)
        while x < 660: w = EN*r.uniform(.80, 1.20); o.append((float(x), float(y), float(w))); x += w
        y += BO; i += 1
    return o
@functools.lru_cache(None)
def taslar():
    """kemerin taşları: yayda 9, iki söğede dörder; her biri çokgen (dünya)"""
    o = []; A = np.linspace(math.pi, 2*math.pi, 10)
    for a, b in zip(A, A[1:]): t = np.linspace(a, b, 8); o.append(np.vstack([np.stack([CX+RO*np.cos(t), KY0+RO*np.sin(t)], 1), np.stack([CX+RI*np.cos(t[::-1]), KY0+RI*np.sin(t[::-1])], 1)]))
    for s in (-1, 1):
        for k in range(4): y0, y1 = KY0+k*24, KY0+(k+1)*24; d = RO+(3 if k % 2 else -2); o.append(np.array([(CX+s*RI, y0), (CX+s*d, y0), (CX+s*d, y1), (CX+s*RI, y1)]))
    return o
ACIK = np.vstack([[(CX-RI, YER_+40)], np.stack([CX+RI*np.cos(np.linspace(math.pi, 2*math.pi, 40)), KY0+RI*np.sin(np.linspace(math.pi, 2*math.pi, 40))], 1), [(CX+RI, YER_+40)]])
# ---------------------------------------------------------------- yıkım
@functools.lru_cache(8)
def plan(V, SOK):
    """her tuğlanın kopma anı, hızı. V: ((an,(x,y),yarıçap)..) vuruşlar; SOK: ((an,(x,y))..) elle çekilen tek tuğlalar"""
    r = np.random.default_rng(9); o = []
    for x, y, w in tuglalar():
        cx, cy = x+w/2, y+BO/2; T = 1e9; kay = (cx, cy)
        for t0, (a, b), R in V:
            d = math.hypot((cx-a)/1.12, cy-b); g = R*(1+.16*math.sin(3.1*math.atan2(cy-b, cx-a)+a)+.10*r.uniform(-1, 1))
            if d < g and t0+d/520.+max(0, d-60)/330. < T: T = t0+d/520.+max(0, d-60)/330.; kay = (a, b)
        el = 0
        for t0, (a, b) in SOK:
            if x <= a < x+w and y <= b < y+BO: T = min(T, t0); el = 1
        u = np.array((cx-kay[0], cy-kay[1])); u = u/max(10., np.hypot(*u)); o.append((T+(0 if el else r.uniform(0, .09)), x, y, w, float(u[0]*r.uniform(40, 170)+r.uniform(-30, 30)), float(-r.uniform(30, 150)+u[1]*40), float(r.uniform(-6, 6)), int(r.integers(0, 8)), float(r.uniform(1.0, 1.9)), el))
    k = []
    for i, P in enumerate(taslar()):
        cx, cy = P.mean(0); T = min([t0+math.hypot(cx-a, cy-b)/520.+.05 for t0, (a, b), R in V if math.hypot((cx-a)/1.12, cy-b) < R*1.02] or [1e9]); k.append((T+r.uniform(0, .10), float(cx), float(cy), i))
    return o, k
def maske_(t, V, SOK, k=2, son=(-24., -20., 664., 372.)):
    """duvarın kalan yeri: k px/birim, uint8 (255 duvar)"""
    x0, y0, x1, y1 = son; m = np.full((int((y1-y0)*k), int((x1-x0)*k)), 255, np.uint8); B, T = plan(V, SOK); q = lambda P: [np.round((np.asarray(P, float)-(x0, y0))*k*16).astype(np.int32)]
    for b in B:
        if t >= b[0]: cv2.rectangle(m, (int(round((b[1]-x0)*k)), int(round((b[2]-y0)*k))), (int(round((b[1]+b[3]-x0)*k)), int(round((b[2]+BO-y0)*k))), 0, -1)
    kal = [(n, P) for n, P in enumerate(taslar()) if t < T[n][0]]; [cv2.fillPoly(m, q(P), 255, cv2.LINE_AA, 4) for _, P in kal]; cv2.fillPoly(m, q(ACIK), 0, cv2.LINE_AA, 4); return m, son, k
def _ekrana(m, son, k, kam): X, Y, z = kam; z = z*S; M = np.array([[z/k, 0, (son[0]-X)*z+W/2], [0, z/k, (son[1]-Y)*z+H/2]], np.float64); return cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=255).astype(f32)*f32(1/255)
VP = (300., 205.)      # duvarın kalınlığının kaçtığı nokta
def duvar(K, kam, t, V, SOK=(), isik=1., sars=(0., 0.), centik=0., ucan=1.):
    """K üstünde dışarısı hazır; duvarı, kalınlığını, içeri sızan ışığı ve düşen tuğlaları ekler. centik: 0..10 parlayan çentik sayısı"""
    F, E = K; m, son, k = maske_(t, V, SOK); kam = (kam[0]+sars[0], kam[1]+sars[1], kam[2]); al = _ekrana(m, son, k, kam); ac = 1-al; q = .945; ka = (VP[0]+(kam[0]-VP[0])/q, VP[1]+(kam[1]-VP[1])/q, kam[2]*q); al2 = _ekrana(m, son, k, ka); dis = F.copy()
    G = max(1., 30*S*kam[2]/3); kc = cv2.resize(ac, (W//4, H//4), interpolation=cv2.INTER_AREA); g1 = cv2.resize(cv2.GaussianBlur(kc, (0, 0), G/4*.45), (W, H), interpolation=cv2.INTER_LINEAR); g2 = cv2.resize(cv2.GaussianBlur(kc, (0, 0), G/4*2.4), (W, H), interpolation=cv2.INTER_LINEAR)
    # kalınlık: aynı duvarın biraz ötedeki kopyası, gün ışığında
    koy(K, 'sI_duvar', 0, 0, ka, maske=al2, ton=(1.02, 1.10, 1.20)); ic = np.clip(ac*al2, 0, 1)[..., None]; F *= 1+ic*.35*isik
    # ön yüz: karanlık, açıklığın çevresi ışık alır
    N = kara(); koy(N, 'sI_duvar', 0, 0, kam); D, DE = N; amb = np.clip(.34+isik*(1.05*g1+.95*g2), 0, 1.45)[..., None]; D = D*amb*np.array((.98, .96, 1.), f32)
    if centik > 0: D = centikler(D, DE, kam, centik, amb)
    a = al[..., None]; F *= 1-a; F += D*a; E *= 1-a; DE[..., 0] *= np.clip(.30+isik*(1.0*g1+.8*g2), 0, 1.3); E += DE*a
    ken = cv2.GaussianBlur(al, (0, 0), max(.6, 1.1*S*kam[2])); F += (np.clip(ken*(1-ken)*4-.2, 0, 1)*al*.34*isik)[..., None]*np.array((.62, .86, 1.), f32)      # kırık kenarda ışık çizgisi
    # içeri uzanan ışık huzmesi: aşağı ve bize doğru
    hz = np.zeros_like(kc)
    for i in range(7): s_ = 1+.10*i; hz += cv2.warpAffine(kc, np.array([[s_, 0, W/8*(1-s_)], [0, s_, H/8*(1-s_)*.55]], f32), (W//4, H//4), flags=cv2.INTER_LINEAR)*(.86**i)
    hz = cv2.resize(cv2.GaussianBlur(hz, (0, 0), G/4*.6), (W, H), interpolation=cv2.INTER_LINEAR)/5; F += (hz*al*.13*isik)[..., None]*np.array((.92, .97, 1.), f32)
    return ac
def centik_yeri(i): return 398+i*11.6, 198+1.5*math.sin(i*2.3)
def centikler(D, DE, kam, n, amb=1.):
    """on yılın on çentiği: altın, taşa kazınmış"""
    X, Y, z = kam; z = z*S; r = np.random.default_rng(8)
    for i in range(10):
        a, b, c = r.uniform(-1, 1, 3); x, y = centik_yeri(i); u = kis(n-i, 0, 1.)
        P = np.array([(x+a*1.0, y+b*1.6), (x+.6*c, y+14), (x+a*-1.2, y+29+c*2)]); e = (egri(P, 16)-(X, Y))*z+(W/2, H/2); cizgi(D, e+np.array((1.1, 1.0))*z*.55, 2.4*z, (.03, .025, .03), .85, uc=(.3, .1)); g = .22+1.15*u*(1+1.6*math.exp(-3.2*max(0, n-i-1)) if n > i else 0); cizgi(D, e, 1.75*z, np.array(ALTIN)*g, 1., E=DE if u > .5 else None, uc=(.35, .1))
        if .02 < n-i < 3: isik_noktasi(D, *(e[len(e)//2]/S), 26*kam[2]/4, .55*math.exp(-2.4*(n-i-.5)))
    return D
def dusen(K, kam, t, V, SOK=(), a=1., ton=(.80, .80, .84)):
    """kopan tuğlalar bize doğru büyüyerek düşer, yerde kalır"""
    B, T = plan(V, SOK); X, Y, z = kam
    for i, b in enumerate(B):
        u = t-b[0]
        if u <= 0 or u > 3.2 or (i % 5 > 2 and not b[9]): continue
        cx, cy = b[1]+b[3]/2, b[2]+BO/2; h = YER_+6+(i*29 % 34)-cy; g = 780.; vy = max(0., b[5]*.2)+8.; b = list(b); b[4] = b[4]*.26; b[8] = b[8]*.30; b[6] = b[6]*.6; Td = (-vy+math.sqrt(max(1., vy*vy+2*g*max(4., h))))/g; n = min(u, Td); yk = b[8]*(1-math.exp(-1.7*n))*.55; x, y, r = cx+b[4]*n, cy+vy*n+.5*g*n*n, b[6]*n
        if u > Td: s = u-Td; v2 = -.24*(vy+g*Td); T2 = -2*v2/g; q = min(s, T2); x += b[4]*.4*q; y = cy+h+v2*q+.5*g*q*q; r += b[6]*.4*q
        sc = b[3]/27.*(1+yk); koy(K, f'c_tugla_{b[7]}', 236+(x-236)*(1+yk*.5), y+yk*14, kam, sc=sc, rot=r, golge=.4, gx=4, gy=9, gb=7, ton=ton, a=a*float(1-sg(u, 2.6, 3.2)))
    for T_, cx, cy, i in T:
        u = t-T_
        if u <= 0 or u > 3: continue
        n = min(u, 1.1); koy(K, f'c_tugla_{i % 8}', cx+(cx-CX)*.5*n, min(YER_+16, cy-40*n+320*n*n), kam, sc=1.0+.5*n, rot=(i-8)*.5*n, ton=(1.2, 1.4, 1.55), golge=.4, gx=4, gy=9, gb=7, a=a*float(1-sg(u, 2.4, 3)))
    return K
# ---------------------------------------------------------------- üretim
def kur(adlar):
    import kass_kes as KS, kass_cizim as KC
    from motor import egri as eg
    def yap_duvar(C):
        r = C.r; C.bolge('duvar', 'tugla', [(-24, -20), (664, -20), (664, YER_+8), (-24, YER_+8)])
        for i, (x, y, w) in enumerate(tuglalar()):
            if r.random() < .34: C.bolge(f't{i}', 'tugla', [(x, y), (x+w, y), (x+w, y+BO), (x, y+BO)], ton=[float(v) for v in r.uniform(.66, 1.24)*np.array((1, 1, 1))+r.uniform(-.06, .06, 3)])
        for x, y, w in tuglalar():
            C.firca([(x, y+r.uniform(-.5, .5)), (x+w/2, y+r.uniform(-.7, .7)), (x+w, y+r.uniform(-.5, .5))], 1.35*r.uniform(.8, 1.25), (.9, .9), n=22); C.firca([(x+r.uniform(-.5, .5), y+.4), (x+r.uniform(-.8, .8), y+BO/2), (x+r.uniform(-.5, .5), y+BO-.4)], 1.2*r.uniform(.8, 1.25), (.9, .9), n=14)
            if r.random() < .34: [C.firca([(x+w*u, y+BO*.60), (x+w*u+1.6, y+BO*.92)], .7, (.4, .3), n=8) for u in np.linspace(.14, .88, 7)]
            if r.random() < .10: a = x+w*r.uniform(.2, .7); C.firca([(a, y+1), (a+r.uniform(-3, 3), y+BO*.5), (a+r.uniform(-5, 5), y+BO-1)], [.9, .6, .3], (.8, .1), n=16)
        for i, P in enumerate(taslar()): C.dolu(f'k{i}', 'altin', P, 1.5, ton=[.80, .82, .84]); c = P.mean(0); [C.firca([c+(-6+3*j, 4), c+(-4.6+3*j, 7.4)], .6, (.4, .3), n=8) for j in range(4)]
        C.sil(ACIK); cv2.fillPoly(C.E, [np.round(C.T(ACIK)*2*16).astype(np.int32)], 0, cv2.LINE_8, 4); C.firca(ACIK[1:-1], 1.6, (1, 1), n=200); C.firca([(CX-RI, KY0), (CX-RI, YER_+8)], 1.6, (1, 1)); C.firca([(CX+RI, KY0), (CX+RI, YER_+8)], 1.6, (1, 1))
    KS.KESIK['sI_duvar'] = dict(fig=[], mil=(0, 0), ek=yap_duvar, kutu=(-24, -20, 664, 332), olcek=4, delik=400, kontur=.1)
    def yap_yer(C):
        r = C.r; P = np.vstack([[(x, YER_-3+2.2*math.sin(x*.045)+1.3*math.sin(x*.13+1)) for x in np.linspace(-24, 664, 80)], [(664, 440), (-24, 440)]]); C.bolge('yer', 'yesil', P); C.firca(P[:80], 1.4, (1, 1), n=300)
        for i in range(40): x, y = r.uniform(-20, 640), YER_+r.uniform(6, 90); L = r.uniform(18, 60); C.firca([(x, y), (x+L*.5, y-1.6), (x+L, y+.6)], [.4, 1.2, .4], (.1, .1), n=40)
        for i in range(8): x, y = r.uniform(0, 640), YER_+r.uniform(10, 60); [C.firca([(x+j*2, y), (x+j*2.6-2, y-6-abs(2-j)*-1.2)], .8, (.7, .1), n=10) for j in range(5)]
    KS.KESIK['sI_yer'] = dict(fig=[], mil=(0, 0), ek=yap_yer, kutu=(-24, 306, 664, 440), olcek=4, delik=4000, kontur=.1)
    def parmak(C):      # tuğlanın kenarından içeri kıvrılan dört parmak: kenar x=0, uçlar solda
        for i, (y, l) in enumerate(((10.6, 13.), (3.8, 16.4), (-3.2, 17.4), (-10.0, 15.6))): B = KC.boru([(8, y*.86), (0, y), (-l*.6, y*1.02), (-l, y*1.0+1.4)], [6.6, 6.8, 6.4, 5.0], 40, .3); C.dolu(f'p{i}', 'ten', B, 1.1); C.firca([(-l*.42, y-2.4), (-l*.46, y), (-l*.42, y+2.2)], .6, (.3, .3), n=12); C.firca([(-l-1.8, y-1.0), (-l+1.6, y-1.5), (-l+2.2, y+1.4), (-l-.6, y+2.8)], .55, (.4, .4), n=16)
    KS.KESIK['sI_parmak'] = dict(fig=[], mil=(0, 0), ek=parmak, kutu=(-30, -26, 24, 26), olcek=10, delik=60, ada=60, kontur=1.05)
    def uzanan(no, sinif):      # duvarın dışından uzanan kol ve el sırtı (açıklığın içinde görünür): el (0,0), kol sağa aşağı
        def f(C):
            C.dolu('el', 'ten', eg(np.array([(-3, -14), (10, -14.6), (20, -9), (23, 0), (20, 8.6), (10, 13.4), (-3, 13), (-3, -14)], float), 60), 1.2); [C.firca([(-1, v), (6, v*.94), (11, v*.8)], [.9, .7, .3], (.8, .1), n=16) for v in (-6.8, .2, 6.8)]
            C.kol('kol', sinif, (118, 58), (70, 16+no*5), (24, 0), (36, 30, 17)); 
        return f
    for i, s_ in enumerate(('kahve', 'bordo', 'lacivert')): KS.KESIK[f'sI_uzanan_{i+1}'] = dict(fig=[], mil=(0, 0), ek=uzanan(i, s_), kutu=(-20, -40, 150, 100), olcek=6, delik=200)
    for a in adlar or ('sI_duvar', 'sI_yer', 'sI_parmak', 'sI_uzanan_1', 'sI_uzanan_2', 'sI_uzanan_3'): KS.yap(a)
if __name__ == '__main__':
    if sys.argv[1] == 'kur': kur(sys.argv[2:])
