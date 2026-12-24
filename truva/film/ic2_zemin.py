"""Atın içi, karın: omurga kirişi, ona kaburga gibi bağlanan kavisli ağaçlar, boydan boya tahtalar, mızraklar; tabanda kapak ağzı, kapak kanadı, aralıktan görünen dış dünya. Hepsi kendi çizimimiz; yalnız kapaktan görünen yanan şehir 1502 Vergilius'unun 166r levhasından (kamu malı, boyaması bizim).
Göz: ufuk (960, 392), taban y = 392+F*1.1/Z. python ic2_zemin.py 1.5 -> ../parca/i2_zemin*.png · yakin -> i2_zemin_y (kapağın çevresi, 3x) · python ic2_zemin.py kapak -> i2_kapak*.png (3x, kendi düzleminde) · python ic2_zemin.py disari -> i2_disari_gece.png, i2_disari_gun.png"""
import sys, math, json, numpy as np, cv2
from ic2_boya import *
from ic2_giyim import mizrak, SAP
from motor import KLASOR, VERI
from at_firca import gurultu
VX, VY, F = 960., 392., 1000.
KAPAK = [(804, 806), (1116, 806), (1204, 962), (716, 962)]      # içeriden kapağın köşeleri: uzak sol, uzak sağ, yakın sağ, yakın sol
TAHTA, KIRIS = R(.060, .150, .300), R(.085, .215, .400)
Z_ = [1.18, 1.52, 1.95, 2.48, 3.12, 3.95, 5.1, 6.8]      # kaburgaların derinliği
def kesit(a):
    """karnın kesiti: a 0 omurga (tepe), +-pi/2 yan, +-pi taban ortası. Birim: metre"""
    c, s = math.cos(a), math.sin(a); X = 1.52*math.copysign(abs(s)**.80, s); return X, (-.93*max(0, c)**.86 if c > 0 else 1.10*min(1., (abs(c)*1.55)**.95))
def n_(a, Z, ic=0.): X, Y = kesit(a); return VX+(X*(1-ic))*F/Z, VY+(Y*(1-ic))*F/Z
def yolu(a0, a1, Z, n=16, ic=0.): return [n_(a, Z, ic) for a in np.linspace(a0, a1, n)]
def zemin(k, kutu=(-60, -60, 1980, 1200), ad='zemin'):
    s = Tuval(kutu, k, 4); r = np.random.default_rng(4); boyu = lambda X, Y: np.log(np.maximum(np.hypot(X-VX, (Y-VY)*1.35), 20))*230; s.C[:] = R(.030, .020, .022); s.A[:] = 1; s.O[:] = 1; s.Q[:] = .5
    N = 30; T = [math.pi*(2*(j+.5+.10*r.normal())/N-1) for j in range(N)]; T = [t for t in T]+[T[0]+2*math.pi]      # tahtaların araları
    der = [1.0, 1.35, 1.8, 2.5, 3.5, 5., 8., 40.]
    for j in range(N):      # boydan boya tahtalar: ışığa dönük iç yüz
        a, b = T[j], T[j+1]; P = [(*n_(a, Z), 1) for Z in der]+[(*n_(b, Z), 1) for Z in der[::-1]]; m = (a+b)/2; X, Y = kesit(m); L = math.hypot(X, Y); eg = (-X/L*.62, -Y/L*.62); q0, q1 = n_(a, 1.8), n_(b, 1.8); W = math.hypot(q1[0]-q0[0], q1[1]-q0[1]); ac = math.hypot(math.atan2(q1[1]-VY, q1[0]-VX)-math.atan2(q0[1]-VY, q0[0]-VX), 0); ac = min(ac, 2*math.pi-ac); Rk = 9*5.4/max(ac, .02)*(1. if abs(m) < 2.1 else 3.4); tn = r.uniform(.82, 1.14)
        s.sek(P, TAHTA*tn, 0, yar=1, q=.62, par=.22, kont=1.5, agir=(0, 0), koyu=.34, genis=11, golge=0, ara=5.4, faz=lambda X_, Y_, Rk=Rk: np.arctan2(Y_-VY, X_-VX)*Rk, buk=0, titre=.13, sert=.34, lif=boyu, egik=eg, bulut=.10)
        for g in range(5): u = r.uniform(.12, .88); th = a+(b-a)*u; z0 = r.uniform(1.1, 3.6); s.cizgi([n_(th+r.normal()*.004, z0*q_) for q_ in (1, 1.12, 1.28)], [.4, 1.3/z0**.3, .4], .55, tohum=j*7+g, uc=(.4, .5))
    for j in range(N): s.cizgi([n_(T[j], Z) for Z in der], [5.2, 4., 3.1, 2.3, 1.7, 1.2, .8, .4], 1., uc=(0, 0), tohum=j); s.boya([n_(T[j]+.007, Z) for Z in der[:-1]], [1.7, 1.4, 1.2, .9, .7, .5, .3], KIRIS*1.6, .8, kuru=.5, uc=(0, 0), tohum=j+40, q=.8, t=.35)
    yy, xx = s.Y, s.X; dd = np.hypot((xx-VX)/860, (yy-VY)/520); s.O *= np.clip(.05+.95*ss(dd, .10, .66), 0, 1); s.C *= np.clip(.10+.90*ss(dd, .05, .40), 0, 1)[..., None]; s.Q[:] = s.Q*ss(dd, .04, .16)+.5*(1-ss(dd, .04, .16))      # uzağa doğru karanlık
    # omurga: tepeden uzağa giden kalın kiriş
    om = [n_(0, Z) for Z in der[:-1]]; w = [250/Z for Z in der[:-1]]; s.sek([(VX-250/Z/2, VY-.93*F/Z, 1) for Z in der]+[(VX+250/Z/2, VY-.93*F/Z, 1) for Z in der[::-1]], KIRIS*.9, 0, yar=1, q=.70, par=.4, kont=2.2, golge=.7, gr=12, ara=5.2, faz=lambda X, Y: np.arctan2(Y-VY, X-VX)*150, buk=0, titre=.13, sert=.34, lif=boyu, egik=(0, .72), koyu=.4, genis=14)
    for x in (-.32, .32): s.oluk([(VX+250*x/Z, VY-.93*F/Z) for Z in der[1:-1]], 7, -5); s.cizgi([(VX+250*x/Z, VY-.93*F/Z) for Z in der[:-1]], [3., 2.4, 2, 1.6, 1.2, .8, .5], .9, uc=(0, .2))
    for i, Z in reversed(list(enumerate(Z_))):      # kaburgalar: uzaktan yakına
        w = 122/Z; say = (.42 if i > 5 else 1); kr = KIRIS*(1.04 if i % 2 else .94)
        for yon in (-1, 1):
            P = yolu(.03*yon, 2.45*yon, Z, 18); nk = [w*1.22]+[w]*8+[w*.94]*8; s.serit(P, nk, kr, kab=w*.42, q=.74, ara=max(3.4, 6.6/Z**.35), kont=max(1.3, 3./Z**.5), golge=.8, gr=26/Z, buk=.55, par=.5); s.oluk(yolu(.14*yon, 2.4*yon, Z, 18, .028), w*.13, w*.13); s.cizgi(yolu(.12*yon, 2.4*yon, Z, 18, .055), [1.2, 2.2/Z**.4, 2.2/Z**.4, 1.], .85)
            if Z < 4:
                for a in np.arange(.38, 2.3, .27): x, y = n_(a*yon, Z, -.018); s.percin(x, y, 7.4/Z, KIRIS*1.5)
        x, y = n_(0, Z); u = 150/Z      # omur: kaburganın omurgaya bağlandığı yumru
        s.sek([(x-u*.98, y-u*.10), (x-u*.62, y-u*.34), (x+u*.62, y-u*.34), (x+u*.98, y-u*.10), (x+u*.80, y+u*.26), (x+u*.36, y+u*.50), (x, y+u*.40), (x-u*.36, y+u*.50), (x-u*.80, y+u*.26)], kr*1.08, u*.30, us=.6, q=.74, ara=max(3.2, 6/Z**.4), yon=0, buk=.5, par=.6, kont=max(1.3, 3/Z**.5), golge=.8, gr=24/Z, tugla=0.)
        for x_ in (-.55, .55): s.percin(x+u*x_, y+u*.06, 13/Z, KIRIS*1.5)
        s.cizgi([(x-u*.14, y+u*.32), (x, y+u*.02), (x+u*.14, y+u*.32)], [.7, 2.2/Z**.4, .7], .8)
    # taban: kapağın ağzı, çevresinde kalın çerçeve
    K = np.array(KAPAK, np.float64); O = K.mean(0); buy = lambda a, b: [tuple(O+(p-O)*np.array((a, b))) for p in K]; D1, D0 = buy(1.17, 1.26), buy(1.02, 1.03)
    for (i, j_), yon in zip(((0, 1), (3, 0), (1, 2), (2, 3)), (0, -60, 60, 0)): s.sek([(*D1[i], 1), (*D1[j_], 1), (*D0[j_], 1), (*D0[i], 1)], KIRIS*1.02, 7, 7, q=.74, par=.45, kont=2.6, golge=.75, gr=9, yon=yon, ara=5., titre=.12, sert=.34, egik=(0, -.35), koyu=.35, genis=12, tugla=0.)
    for i in range(4): p = np.array(D1[i])*.5+np.array(D0[i])*.5; s.percin(*p, 6.5, KIRIS*1.6)
    # mızraklar: duvara yaslı, birbirini kesmez
    for q in ((556, 520, 538, 96), (1366, 560, 1384, 92), (214, 420, 176, 118), (1838, 420, 1868, 128)): mizrak(s, *q, w=10.5)
    s.yaz(ad, (0, 0), 'kendi çizimimiz', kapak=KAPAK, kacis=[VX, VY], kutu=list(kutu))
KW, KH = 480, 400      # kapağın kendi düzlemindeki boyu
def kapak(k=3.):
    """kapağın içe bakan yüzü (kendi düzleminde): beş tahta, iki demir kuşak, halka"""
    s = Tuval((0, 0, KW, KH), k, 9); r = np.random.default_rng(3); n = 5
    for i in range(n):
        a, b = KW*i/n, KW*(i+1)/n; s.sek([(a+1, 0, 1), (b-1, 0, 1), (b-1, KH, 1), (a+1, KH, 1)], TAHTA*r.uniform(1.0, 1.3), 6, 9, q=.66, par=.3, kont=2., golge=0, koyu=.4, genis=14, ara=5.6, yon=90, titre=.16, sert=.36, bulut=.12, tugla=0.)
        for g in range(7): x, y = a+r.uniform(.15, .85)*(b-a), r.uniform(0, KH*.8); s.cizgi([(x, y), (x+r.normal()*2, y+30), (x+r.normal()*3, y+r.uniform(50, 110))], [.5, 1.4, .5], .6, tohum=g+i*9)
        x, y = a+r.uniform(.3, .7)*(b-a), r.uniform(60, KH-60); [s.cizgi([(x+q*3.2*math.cos(t), y+q*5.4*math.sin(t)) for t in np.linspace(0, 6.1, 14)], 1.1, .6) for q in (1, 2)]
    for y in (KH*.22, KH*.78):
        s.serit([(6, y), (KW/2, y+1.5), (KW-6, y)], 46, KIRIS*1.15, kab=13, q=.74, ara=5, kont=2.8, golge=.8, gr=9, par=.5); s.oluk([(8, y-13), (KW-8, y-13)], 4, 4); s.cizgi([(8, y+14), (KW/2, y+15), (KW-8, y+14)], 1.6, .8)
        for i in range(n):
            for q in (.28, .72): s.percin(KW*(i+q)/n, y, 6.2, KIRIS*1.6)
    x, y = KW*.5, KH*.5; s.percin(x, y-24, 9, KIRIS*1.6); s.serit([(x+27*math.cos(t), y+4+27*math.sin(t)) for t in np.linspace(-math.pi/2, 1.5*math.pi, 20)], 9.5, R(.20, .19, .20), kab=4.5, q=.4, ara=4, kont=2., golge=.8, gr=5, par=1.)
    s.yaz('kapak', (0, 0), 'kendi çizimimiz', boy=[KW, KH])
def disari(tur, k=2.5):
    """kapaktan görünen dışarı. gece: yanan Truva (Vergilius 1502, 166r; boyaması bizim, g166_boya.py), lacivert gece pusu içinde. gun: sıcak beyaz.
    Işıklı resim; alfa kanalı alevin titrediği yer. Kapak dörtgenini payıyla örter"""
    x0, y0, x1, y1 = 670, 774, 1250, 984; W, H = int((x1-x0)*k), int((y1-y0)*k); yy, xx = np.mgrid[0:H, 0:W].astype(f32); X, Y = xx/k+x0, yy/k+y0; n1 = gurultu(H, W, 60*k, 3)
    if tur == 'gun': v = np.clip((Y-790)/180, 0, 1)[..., None]; C = (R(.80, .93, 1.)*(1-v)+R(.50, .78, .98)*v)*(1+.05*n1)[..., None]; P = 0*xx; kay = 'kendi çizimimiz'
    else:
        a = cv2.imread(f'{VERI}/hz_166r.jpg')[770:1258, 150:1498]; a = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA).astype(f32)/255; b, g, r = [a[..., i] for i in range(3)]; al = np.clip((r-.72)/.14, 0, 1)*np.clip((r-b-.02)/.10, 0, 1); al = np.maximum(al, np.clip((a.min(2)-.62)/.15, 0, 1)); al = np.clip(cv2.GaussianBlur(al, (0, 0), 1.*k/2), 0, 1); hl = cv2.GaussianBlur(al, (0, 0), 9*k); h2 = cv2.GaussianBlur(al, (0, 0), 26*k)
        v = np.clip((Y-782)/170, 0, 1)[..., None]; C = a*R(1.0, .74, .62)*(.62+.25*v)+R(.120, .038, .014)*(1.15-.75*v); C = C+hl[..., None]*R(.03, .22, .62)*.9+h2[..., None]*R(.03, .16, .46)*1.1; C = C*(1-al[..., None])+np.clip(a*1.08, 0, 1)*al[..., None]; P = np.clip(al+hl*.8, 0, 1.4); kay = 'Vergilius, Strasbourg 1502, 166r (Heidelberg UB, Public Domain Mark); boyama bizim (g166_boya.py)'
    C = np.clip(C, 0, 1); cv2.imwrite(f'{KLASOR}/i2_disari_{tur}.png', np.dstack([(C*255+.5).astype(np.uint8), np.clip(P/1.6*255, 0, 255).astype(np.uint8)]), [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump(dict(k=k, x0=x0, y0=y0, kaynak=kay), open(f'{KLASOR}/i2_disari_{tur}.json', 'w'), ensure_ascii=False); print('disari', tur, C.shape)
if __name__ == '__main__':
    import time; t = time.time(); a = sys.argv[1] if len(sys.argv) > 1 else '1.5'
    if a == 'kapak': kapak()
    elif a == 'disari': disari('gece'); disari('gun')
    elif a == 'yakin': zemin(3., (650, 772, 1270, 1130), 'zemin_y')
    else: zemin(float(a))
    print(round(time.time()-t, 1), 'sn')
