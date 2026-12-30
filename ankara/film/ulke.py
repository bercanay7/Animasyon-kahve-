"""Bütün ülke: 3840x2160 tek işleme. J (sabah), K, O bölümleri aynı dünyayı ayrı yakınlıktan görür."""
from yardim import *
import s_h, s_i
UW, UH, GX, GY, GR = 3840, 2160, 2160, 560, 132
SIRT = [(-100, 905), (420, 850), (900, 880), (1400, 830), (1850, 862), (2300, 800), (2760, 850), (3300, 806), (3940, 870)]
SIRT2 = [(-100, 1110), (500, 1050), (1050, 1090), (1600, 1040), (2150, 1100), (2700, 1050), (3300, 1096), (3940, 1050)]
def tac(P, alt=2400): return egri([(P[0][0], alt, 's'), (*P[0], 's')]+P[1:-1]+[(*P[-1], 's'), (P[-1][0], alt, 's')])
def _gok_(b, c1, c2, bulutlar, ic, tohum):
    b.save(); b.olc(2); gok(b, GX/2, GY/2, rgb(c1), rgb(c2), 44, None, 12, tohum=tohum, ton=.05); b.restore(); [bulut(b, x, y, s, rgb(c), .95, 'bez', tohum=i+tohum*10, ic=rgb(ic), en=1.5, h=6+i % 3) for i, (x, y, s, c) in enumerate(bulutlar)]
    for P, c in (([(-100, 760), (300, 640), (700, 730), (1200, 620), (1700, 720), (2100, 690), (2600, 730), (3100, 640), (3500, 720), (3940, 650)], DAGR[0]), ([(-100, 830), (500, 740), (1000, 800), (1500, 730), (2000, 790), (2500, 760), (3000, 800), (3940, 750)], DAGR[1])): q = tac(P); b.parca(q, c, 'kece', 8, 60, 24); b.save(); b.kirp(q); [b.kivrim([(x, y-10), (x+90, y+130), (x+40, y+260)], 50, 11, q) for x, y in P[1:-1]]; b.restore()
DAGR = [rgb('a9b8d0'), rgb('97b3b8')]
def _u_gok(b): _gok_(b, '4fa3c6', 'ffedb0', ((520, 300, 1.7, 'fdf4e2'), (1330, 210, 1.2, 'fff6e4'), (3000, 280, 1.8, 'fbeedb'), (3560, 480, 1.1, 'fff4e0'), (1000, 540, .9, 'fff6e6'), (2720, 560, .8, 'fff6e6')), 'c3d9dc', 31)
def _u_gok2(b): _gok_(b, 'e8793c', 'ffd28a', ((520, 300, 1.7, 'f9b27a'), (1330, 210, 1.2, 'ffc68e'), (3000, 280, 1.8, 'f3a066'), (3560, 480, 1.1, 'ffc48a'), (1000, 540, .9, 'ffd49c'), (2720, 560, .8, 'ffd49c')), 'ffe3b4', 32)
YOL = [(-60, 1330), (700, 1290), (1300, 1268), (1900, 1262), (2420, 1200), (2860, 1120), (3240, 1092)]
KIY = [(1180, 2300), (1130, 2060), (1010, 1880), (1060, 1700), (930, 1540), (760, 1450), (560, 1420), (330, 1360), (100, 1380), (-100, 1350)]
def _u_yer(b):
    y0 = 760
    for P, c, c2, s, n, der in ((SIRT, 'c9b65c', '8fae5a', 101, 20, 170), (SIRT2, 'd2a84c', '7fa652', 102, 18, 260)): q = tac(P); b.parca(q, rgb(c), 'kece', 12, 60, 26); tarla(b, q, P, s, rgb(c), rgb(c2), n, der, .9, .20)
    P3 = [(-100, 1500), (900, 1470), (1700, 1510), (2600, 1480), (3940, 1520)]; q = tac(P3); b.parca(q, rgb('9db45a'), 'kece', 14, 60, 22); tarla(b, q, P3, 103, rgb('c6b252'), rgb('6f9a4e'), 15, 360, .9, .2)
    yolcuk(b, YOL, (74, 30), rgb('ecdcae'), 24)
    # deniz
    d = egri([(1180, 2300, 's')]+KIY[1:-1]+[(-100, 1350, 's'), (-100, 2300, 's')]); b.kordon(d, rgb('f0d7a2'), 40, met=0, h=8); b.parca(d, rgb('2c5ca8'), 'atlas', 18, 40, 16, ton=(0, 2160, 0, 1380, rgb('6fa3d4')), dokuH=.4); b.save(); b.kirp(d); r = _r(801)
    for i in range(15):
        y = 1420+48*i; X = np.arange(-60, 1260, 60.); q_ = egri([(x, y+15*math.sin(x*.02+i*1.9)+8*math.sin(x*.047+i)) for x in X], False); b.kabart(serit(np.array([(x, y+15*math.sin(x*.02+i*1.9)+8*math.sin(x*.047+i)) for x in X]), 20), 14, 9, d)
        if i % 2: b.dikis(q_, rgb('e8f2f4'), 26, 26, 4.4, .85, faz=i*17)
    b.restore(); b.kordon(d, rgb('f6f6ee'), 11, met=0, h=5)
    # ağaçlar, köyler
    for i in range(46):
        x, y = r.uniform(150, 3700), r.choice([r.uniform(900, 1010), r.uniform(1120, 1230), r.uniform(1560, 1960)])
        if (x < 1330 and y > 1300) or (2150 < x < 3420 and y > 1480) or (2780 < x < 3700 and 880 < y < 1200) or (1330 < x < 1830 and 1100 < y < 1500): continue
        (agac(b, x, y, .30+.34*(y-880)/1100, kar(ZEYTIN, rgb('4a8a4a'), r.random()), i) if i % 4 else b.parca(egri([(x-14, y, 's'), (x-22, y-70), (x, y-150, 's'), (x+22, y-70), (x+14, y, 's')]), rgb('2f5a44'), 'kadife', 20, 14, 10))
    for x0, y0_ in ((2560, 985), (1130, 1190), (3480, 1330)):
        for i in range(7): x, y = x0+r.uniform(-120, 120), y0_+r.uniform(-24, 34); w, h = r.uniform(34, 52), r.uniform(28, 44); b.parca(dik(x, y-h, x+w, y, 2), (rgb('f0e2c0'), rgb('e0c79a'))[i % 2], 'keten', 26+i, 8, 6, dokuH=.4); b.parca(yol([(x-6, y-h+2), (x+w/2, y-h-24), (x+w+6, y-h+2)], True), rgb('b04e34'), 'kadife', 30+i, 8, 6)
    b.save(); b.tasi(3240, 1100); b.olc(.50); s_h.bursa(b); b.restore()
def _u_sofra(b):
    """Çayıra serilmiş sofra: kızıl çiçekli örtü."""
    X, Y, w, h = 2790, 1740, 560, 250; K = [(X-w*.80, Y-h), (X+w*.80, Y-h), (X+w, Y+h), (X-w, Y+h)]; q = _p(Color=renk((20, 40, 20), .34), MaskFilter=bul(18)); b.C.drawPath(yol([(x+16, y+22) for x, y in K], True), q)
    D = [];
    for (xa, ya), (xb, yb) in zip(K, K[1:]+K[:1]): D += dilim([(xa, ya), ((xa+xb)/2, (ya+yb)/2), (xb, yb)], 14, 24)
    b.parca(yol(D, True), rgb('fbf8ee'), 'keten', 30, 14, 9, dokuH=.8); k = lambda u: yol([(X+(x-X)*u, Y+(y-Y)*u) for x, y in K], True); b.dikis(k(.93), SUL, 16, 10, 5); b.dikis(k(.88), rgb('d9b56a'), 9, 9, 3.4)
    b.save(); b.tasi(X, Y); b.olc(1, .5); b.tasi(-X, -Y); [tabak(b, X+dx, Y+dy, r, n, 40) for dx, dy, r, n in ((-430, -260, 86, 0), (-460, 260, 92, 1), (430, -260, 86, 1), (470, 260, 92, 5), (-190, -370, 66, 2), (190, -370, 66, 3), (-200, 390, 70, 3), (210, 390, 70, 2))]; b.restore(); b.save(); b.tasi(X, Y+6); b.olc(.95, .62); s_i.cicek(b, 0, 0, 1.0, 1.); b.restore()
tabak = s_i.tabak
def _u_cerceve(b):
    """Kilim kenar."""
    d = 118; p = skia.Op(dik(-60, -60, UW+60, UH+60, 0), dik(d, d, UW-d, UH-d, 26), skia.PathOp.kDifference_PathOp); b.parca(p, rgb('7c1a28'), 'kece', 60, 26, 18); b.kordon(dik(d, d, UW-d, UH-d, 26), ALTIN, 14, h=8); b.kordon(dik(20, 20, UW-20, UH-20, 26), ALTIN, 10, h=6)
    def el_(x, y, i, a): b.save(); b.tasi(x, y); b.don(a); b.parca(egri([(-46, 0, 's'), (0, -30, 's'), (46, 0, 's'), (0, 30, 's')]), (rgb('24507a'), rgb('d9a441'), rgb('2f6b4e'))[i % 3], 'kece', 68, 9, 7); b.parca(egri([(-22, 0, 's'), (0, -14, 's'), (22, 0, 's'), (0, 14, 's')]), FIL, 'kece', 74, 6, 5); b.restore()
    n = 32; [el_(125+i*(UW-250)/(n-1), y, i, 0) for i in range(n) for y in (69, UH-69)]; m = 17; [el_(x, 180+i*(UH-360)/(m-1), i+1, 1.571) for i in range(m) for x in (69, UW-69)]
def _u_erg(b):
    import erguvan
    for i, (x, y, s, yo) in enumerate(((1950, 1150, .62, 1), (2360, 1130, .52, -1), (1240, 1180, .50, 1), (2620, 1420, .72, 1), (2010, 1560, .86, -1), (1480, 1650, .80, 1), (3560, 1560, .74, -1), (3420, 1240, .42, 1))): erguvan.erguvan(b, x, y, s, 1., i+3, 0., yo)
def kam(cx, cy, z): return (cx, cy, z)
def kur(b, k): b.tasi(W/2, H/2); b.olc(k[2]); b.tasi(-k[0], -k[1])
J_KAM = (1920, 800, 1.)
TUM_KAM = (1920, 1080, .5)
CAT = ([(1700, 846), (1660, 1000), (1760, 1130), (1690, 1290), (1800, 1420), (1740, 1620), (1860, 1900), (1800, 2200)], [(1710, 1190), (1400, 1210), (1150, 1160), (900, 1230), (600, 1180), (-60, 1240)], [(1790, 1410), (2100, 1380), (2380, 1440), (2700, 1370), (3100, 1420), (3500, 1360), (3900, 1410)])
def catlak(b, i, u, t=0., acik=1.):
    """i. yarık: u'ya kadar dikilmiş (0 açık, 1 kapalı); iğnenin yerini döndürür."""
    Q = ornek(CAT[i], 120); n = 120; j = int(u*(n-1)); r = _r(802, i); w = np.array([26+16*math.sin(k*.35+i)+8*math.sin(k*.9) for k in range(n)])*acik; w[:8] *= np.linspace(.2, 1, 8)
    if j < n-3: ww = w[j:].copy(); m = min(18, len(ww)); ww[:m] *= np.linspace(.12, 1, m)**.8; g = serit(Q[j:], ww+14); b.parca(g, rgb('e9dcbc'), 'keten', 34, 6, 5, dokuH=.7); g = serit(Q[j:], ww); b.parca(g, rgb('2a1a26'), 'bez', 36, 12, -12, ol=.8)
    if j > 2:
        p = skia.Path(); d = np.gradient(Q, axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1)
        b.ip(egri(Q[:j:2], False), rgb('5a4a3a'), 4, .5, 1.); [(p.moveTo(*(Q[k]-N[k]*17)), p.lineTo(*(Q[k]+N[k]*17+d[k]*9))) for k in range(2, j, 4)]; b.ip(p, KIZIL, 8, 1., 6., .55)
    q = Q[min(j, n-1)]; return float(q[0]), float(q[1])
def gunes(b, x, y, r, isin=1., a=0.):
    """Sarı kaftandan güneş."""
    if isin > 0:
        for k in range(18): q = a+k*2*math.pi/18; L = r*(1.34+.22*(k % 2))*isin; b.parca(yaprak(x+r*.96*math.cos(q), y+r*.96*math.sin(q), q, L*.62, r*.105), (rgb('ffd76a'), rgb('f3b43a'))[k % 2], 'atlas', 5, 8, 6)
    b.parca(daire(x, y, r), kar(MUS, SAFRAN, .35), 'kadife', 14, r*.8, r*.34); b.kordon(daire(x, y, r-3), ALTIN, 9, h=5); b.dikis(daire(x, y, r*.80), rgb('fff0b0'), 15, 12, 4.4); b.kordon(egri([(x+r*.62*(1-j/34)*math.cos(a+j*.42), y+r*.62*(1-j/34)*math.sin(a+j*.42)) for j in range(33)], False), rgb('e2a02c'), 7, .8, h=4)
_NZ = {}
def _hucre():
    if not _NZ:
        r = _r(803); P = np.stack([r.uniform(0, UW, 520), r.uniform(700, UH, 520)], 1); v = r.random(520); X, Y = np.meshgrid(np.arange(0, UW, 8.), np.arange(0, UH, 8.)); best = np.full(X.shape, 1e9, np.float32); o = np.zeros(X.shape, np.float32)
        for (px, py), vv in zip(P, v): d = ((X-px)*.62)**2+(Y-py)**2; m = d < best; best[m] = d[m]; o[m] = vv
        _NZ['n'] = cv2.GaussianBlur(o, (0, 0), 1.6)
    return _NZ['n']
def karart(A, S, k, acil, kapsam=1.):
    """Gece: renkler çekilir; acil 0→1 güneşten başlayıp tarla tarla geri gelir."""
    if acil >= 1: return A
    h, w = A[0].shape[:2]; N = _hucre(); z = k[2]*S; M = np.float32([[8*z, 0, w/2-k[0]*z], [0, 8*z, h/2-k[1]*z]]); n = cv2.warpAffine(N, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); X, Y = np.meshgrid((np.arange(w, dtype=np.float32)-w/2)/z+k[0], (np.arange(h, dtype=np.float32)-h/2)/z+k[1]); yk = np.clip((acil*4300-380-np.hypot(X-GX, (Y-880)*1.5)-(n-.5)*700)/150., 0, 1); gk = np.clip((acil*4300-np.hypot((X-GX)*.7, (Y-900)*1.6))/1300., 0, 1); sr = np.interp(X[0], [p[0] for p in SIRT], [p[1] for p in SIRT])[None]; m = np.where(Y < sr-8, gk*gk*(3-2*gk), yk)[..., None]; C = A[0].astype(np.float32); g = C[..., :3].mean(-1, keepdims=True)
    G = (C[..., :3]*.35+g*.65)*np.array((.46, .62, 1.04), np.float32); C[..., :3] = C[..., :3]*m+np.clip(G*.72, 0, 255)*(1-m)*kapsam+C[..., :3]*(1-m)*(1-kapsam); A = list(A); A[0] = np.clip(C, 0, 255).astype(np.uint8); return A
k_YA = (1780, 700, 2420, 1010)
def zemin(S, k, t, acil=1., gunesu=1., dikis=(1., 1., 1.), turuncu=0., erg=0., cerceve=True, sofra=1., kabar=None, catlakli=True, gunes_y=None):
    """Ülkenin yeri göğü (beş dizi). k: (cx, cy, z). gunesu: güneşin doğuşu 0-1. dikis: üç yarığın dikilişi."""
    b = Bez(S); b.save(); kur(b, k); bolge(b, 'ugok', _u_gok, 0, 0, UW, 1000, .6); (bolge(b, 'ugok2', _u_gok2, 0, 0, UW, 1000, .6, turuncu) if turuncu > 0 else None); gy = lerp(1010, GY, gunesu) if gunes_y is None else gunes_y
    if k[2] > 2.2: bolge(b, 'ugoky', _u_gok, k_YA[0], k_YA[1]-120, k_YA[2], 1000, 4.)
    if gunesu > 0: gunes(b, GX, gy, GR, sm(gunesu, .55, 1.), .15*t*.1)
    bolge(b, 'uyer', _u_yer, 0, 740, UW, UH, 1.); uc = None
    if k[2] > 2.2: bolge(b, 'uyery', _u_yer, k_YA[0], k_YA[1], k_YA[2], k_YA[3], 4.)              # yamanın çevresi yakından da keskin
    if catlakli: uc = [catlak(b, i, dikis[i], t) for i in range(3)]
    if erg > 0: bolge(b, 'uerg', _u_erg, 900, 600, UW, 1900, .8, erg)
    if k[2] < .95 or k[1] > 1000: bolge(b, 'usofra', _u_sofra, 2150, 1440, 3430, 2060, 1., sofra)
    if cerceve and k[2] < .95: bolge(b, 'ucer', _u_cerceve, 0, 0, UW, UH, .5)
    b.restore(); A = b.dizi(); return karart(A, S, k, acil), uc
def canli(b, t, k, gem=True):
    """Üstte kıpırdayan küçükler: gemi, kuş, duman."""
    if gem and k[2] < .95: gemi(b, 480+14*math.sin(t*.3), 1700, .80, 1, t); gemi(b, 820, 1960, .5, -1, t+2, FIL if False else rgb('5a3a34'), rgb('f0dcae'), LACI)
    for i in range(7): x = (900+i*330+t*(26+5*i)) % 3700; y = 300+60*math.sin(i*2.)+14*math.sin(t+i); s = 38; q = .55+.45*math.sin(t*6+i*1.9); b.parca(egri([(x-s, y-s*.5*q, 's'), (x-s*.45, y-s*.42*q), (x, y+2), (x+s*.45, y-s*.42*q), (x+s, y-s*.5*q, 's'), (x+s*.4, y-s*.16*q), (x, y+s*.24), (x-s*.4, y-s*.16*q)]), rgb('fdf6e4'), 'atlas', 24, 4, 3)
TX_, TY_ = 1560, 1290
def tahtta(b, t, kim='mehmed', u=1., otur=1., s=.86, ifade=None):
    """Ortadaki taht. u: çıkışı; otur: üstündeki."""
    import s_l
    if u <= 0: return
    b.save(); b.tasi(TX_, TY_+90*(1-u)); b.olc(1, .3+.7*u); b.tasi(-TX_, -TY_); b.kat(min(1, u*3)); taht(b, TX_, TY_, s, rgb('8c2230'), h=60)
    if otur > 0: b.kat(min(1, otur*2)); s_l.oturan(b, kim, TX_, TY_-60*(1-otur)**2, s, 1, dict(dict(bak=(.1, 0), gul=.25), **(ifade or {})), t=t, h=90); b.restore()
    b.restore(); b.restore()
SABAH_U = isik_((-.42, -.72, .56), (1.26, 1.10, .84), (.33, .36, .42), (.13, .10, .06), [], (1200, 300, 1700, ((255, 246, 196), (240, 214, 160), (130, 160, 160)), (0, .4, 1), .55), 1.02, ruz=.35)
GECE_U = isik_((.46, -.66, .56), (.70, .78, 1.10), (.24, .28, .44), (.06, .06, .10), [], (1200, 235, 1300, ((150, 160, 215), (104, 124, 205), (26, 34, 90)), (0, .3, 1), .45), 1.15, ruz=.45, parla=.8)
TUM_L = isik_((-.42, -.72, .56), (1.20, 1.08, .86), (.35, .37, .42), (.11, .09, .06), [], (1080, 280, 1700, ((255, 246, 206), (240, 220, 176), (150, 160, 150)), (0, .4, 1), .35), 1.02, ruz=.2)
def _dene(t, S):
    i = int(t)
    if i == 0: A, _ = zemin(S, J_KAM, t, 0., 0., (0, 0, 0)); return A, GECE_U, None
    if i == 1: A, _ = zemin(S, J_KAM, t, .45, .8, (0, 0, 0)); return A, SABAH_U, None
    A, _ = zemin(S, TUM_KAM if i < 4 else (1920, 1080, .5), t, turuncu=float(i == 3), erg=float(i == 3)); U = Bez(S, saydam=True); U.save(); kur(U, TUM_KAM); tahtta(U, t); canli(U, t, TUM_KAM); U.restore(); return ustune(A, U), TUM_L, None
kare = kareci(_dene)
__all__ = [n for n in globals() if not n.startswith('__')]
