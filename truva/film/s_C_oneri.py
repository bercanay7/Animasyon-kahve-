"""C05: "içeri alalım / denize / yakalım / delelim": her öneri atın başına altın çizgiyle gelir. Hepsi levha dünyasında (at kendi yerinde), lacivert dolgu üstünde altın.
  alev(K, kam, t, g)                      sırtından ve yelesinden yükselen altın diller (at'tan ÖNCE çağır), alev_on: alnındaki küçükler (sonra)
  burgu(K, kam, ux, uy, t, tur, u, aci)   el burgusu: ucu (ux,uy), sağdan gelir; tur: kaç tur döndü; u 0..1 çizilme"""
from motor import *
LACI_ = (.155, .062, .036); KOYU = (.09, .05, .045); PARLAK = (.62, .90, 1.)
def _dol(F, E, P, renk, a=1.):
    x0, y0, x1, y1 = max(0, int(P[:, 0].min())-2), max(0, int(P[:, 1].min())-2), min(W, int(P[:, 0].max())+3), min(H, int(P[:, 1].max())+3)
    if x1-x0 < 2 or y1-y0 < 2: return
    m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); w = m.astype(f32)[..., None]*(a/255); f = F[y0:y1, x0:x1]; f *= 1-w; f += w*np.asarray(renk, f32); E[y0:y1, x0:x1, 0] *= 1-w[..., 0]
def altin_ciz(K, P, kalin, a=1., alt=True, par=1.):
    """altın çizgi; beyazın üstünde de okunsun diye altında koyu hat"""
    F, E = K
    if alt: cizgi(F, P, np.asarray(kalin)*1.0+2.6*S, KOYU, a*.85, uc=(.3, .2))
    cizgi(F, P, kalin, np.array((.30, .64, .88), f32)*par, a, E=None, uc=(.3, .2))      # E verilmez: ışık bu çizgileri ayrıca parlatıp patlatmasın
DIL = [(1500, 2560, 1380, 2250, 100, .10), (1555, 2380, 1455, 2010, 110, -.08), (1600, 2230, 1560, 1840, 96, .10), (1690, 2215, 1705, 1740, 130, -.06), (1790, 2220, 1850, 1850, 100, .10), (1840, 2420, 1950, 2080, 104, -.10), (1900, 2620, 1990, 2230, 118, .08), (1990, 2640, 2060, 2170, 132, -.07), (2090, 2640, 2150, 2210, 122, .09), (2190, 2660, 2290, 2260, 118, -.08), (2290, 2720, 2420, 2380, 104, .1), (2350, 2830, 2490, 2560, 88, -.1), (1430, 2760, 1290, 2510, 88, .1)]
DIL2 = [(1655, 2262, 1630, 2080, 46, .12), (1712, 2255, 1722, 2040, 54, -.10), (1768, 2262, 1800, 2090, 44, .1)]
def alev(K, kam, t, g=1., L=DIL, a=1.):
    if g <= .01: return K
    F, E = K; X, Y, z = kam; q = z*S; e2 = lambda p: np.array(((p[0]-X)*q+W/2, (p[1]-Y)*q+H/2)); s = np.linspace(0, 1, 30); w2 = 2*math.pi
    for j, (bx, by, ux, uy, en, kv) in enumerate(L):
        f = (j*.618) % 1; gj = kis(g*1.5-.5*f); 
        if gj <= .02: continue
        hz = 1.05+.5*f; b, u = e2((bx, by)), e2((ux, uy)); d = (u-b)*gj*(1+.12*math.sin(w2*(hz*.8*t+f*3))+.07*math.sin(w2*(hz*1.9*t+f*7))); L_ = np.hypot(*d); e = d/max(L_, 1e-6); N = np.array((-e[1], e[0])); sal = kv*np.sin(math.pi*s)+(.05+.03*f)*(1 if f > .5 else -1)*np.sin(w2*s*.95)+s**1.6*(.10*np.sin(w2*(hz*t-.80*s+f*11))+.05*np.sin(w2*(hz*2.1*t-1.6*s+f*5.3))); P = b+e*(s*L_)[:, None]+N*(sal*L_)[:, None]; T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(T[:, 0], T[:, 1]), 1e-6)[:, None]; n = np.stack([-T[:, 1], T[:, 0]], 1); g_ = np.maximum(np.sin(math.pi*s**.62)**1.1, .55*np.clip(1-s/.3, 0, 1)); h = (g_*en*.52*q*(.4+.6*gj))[:, None]; _dol(F, E, np.vstack([P+n*h, (P-n*h)[::-1]]), LACI_, .90*a); k = max(1.1*S, 4.2*q)
        for c in (1, -1): altin_ciz(K, P+n*h*c, k, a, False, 1.05)
        for c, s0, kk in ((.52, .10, .50), (.10, .05, .62), (-.38, .16, .50), (.80, .3, .32), (-.72, .3, .32)): i = s > s0; altin_ciz(K, (P+n*h*c)[i], k*kk, a*.92, False, .92)
        isik_noktasi(F, *(P[-1]/S), 11*z, .32*a*gj)
    return K
def burgu(K, kam, ux, uy, t, tur=0., u=1., aci=.0, a=1., olc=1.):
    """eksen +x yönünde (sağa) uzanır, aci ile döner. u: uçtan sapına doğru çizilir"""
    if u <= 0 or a <= 0: return K
    F, E = K; X, Y, z = kam; q = z*S*olc; c, s = math.cos(aci), math.sin(aci); ex, ey = (ux-X)*z*S+W/2, (uy-Y)*z*S+H/2; T = lambda P: (np.asarray(P, np.float64) @ np.array([[c, s], [-s, c]]))*q+(ex, ey); LU = 46.; LS = 300.; LG = 470.; KOL = 250.; tam = LG+KOL+150.; son = u*tam; kal = lambda k: max(1.*S, k*q); fz = tur*2*math.pi
    R = lambda x: 30.*np.clip(np.asarray(x)/LU, 0, 1)**.8                       # ucun konisi, sonra silindir
    # gövde dolgusu
    x = np.linspace(0, min(LS, son), 30); _dol(F, E, T(np.vstack([np.stack([x, -R(x)], 1), np.stack([x, R(x)], 1)[::-1]])), LACI_, .94*a)
    if son > LS: x2 = min(LG, son); _dol(F, E, T([(LS, -11), (x2, -11), (x2, 11), (LS, 11)]), LACI_, .94*a)
    A = 128*math.cos(fz); krank = np.array([(LG, 0), (LG+18, A*.12), (LG+34, A*.88), (LG+52, A), (LG+KOL-52, A), (LG+KOL-34, A*.88), (LG+KOL-18, A*.12), (LG+KOL, 0)]); Kp = egri(krank, 70)
    # sarmal: iki ağız, öndeki yarısı kalın ve taramalı, arkadaki ince
    for ag in (0, math.pi):
        for ofs, kk, on_ in ((0., 5.6, 1), (.32, 2.0, 1), (.62, 2.0, 1), (.94, 1.8, 1), (1.26, 1.5, 1), (1.62, 4.2, 1)):
            x = np.linspace(2, min(LS, son), 220); f = 2*math.pi*x/118-fz+ag+ofs; on = np.cos(f) > -.05; y = R(x)*np.sin(f); i = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0]))
            for p, r in zip(i[::2], i[1::2]):
                if r-p > 3: altin_ciz(K, T(np.stack([x[p:r], y[p:r]], 1)), kal(kk), a, kk > 3, 1.08 if kk > 3 else .9)
    x = np.linspace(LU*.4, min(LS, son), 30)
    for g_ in (-1, 1): altin_ciz(K, T(np.stack([x, g_*R(x)], 1)), kal(2.4), a, False, .85)
    if son > LS:
        for g_ in (-1, 1): altin_ciz(K, T([(LS, g_*11), (min(LG, son), g_*11)]), kal(4.), a, False)
        for i in range(12): xx_ = LS+10+i*14; altin_ciz(K, T([(xx_, 10), (xx_+5, -2)]), kal(1.8), a, False, .85) if xx_ < son else None
        altin_ciz(K, T([(LS, -30), (LS+3, 0), (LS, 30)]), kal(6.), a, False)
    if son > LG:
        n = max(3, int(70*min(1, (son-LG)/KOL))); P = T(Kp[:n]); cizgi(F, P, kal(25.), KOYU, a); cizgi(F, P, kal(19.), LACI_, a); d = np.gradient(P, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1)
        for g_ in (-1, 1): altin_ciz(K, P+N*g_*9.5*q, kal(4.), a, False)
        if n > 45: P2 = T([(LG+66, A), (LG+KOL-66, A)]); cizgi(F, P2, kal(46.), KOYU, a); cizgi(F, P2, kal(39.), LACI_, a); [altin_ciz(K, T([(LG+66, A+g_*19), (LG+KOL-66, A+g_*19)]), kal(4.4), a, False) for g_ in (-1, 1)]; [altin_ciz(K, T([(LG+74+i*13, A+16), (LG+79+i*13, A-3-6*math.sin(i))]), kal(2.), a, False, .85) for i in range(9)]
    if son > LG+KOL+20:                                 # topuz
        x0 = LG+KOL; P = np.array([(x0, -11), (x0+34, -13), (x0+44, -40), (x0+66, -58), (x0+92, -52), (x0+106, -28), (x0+108, 0)]); P = egri(np.vstack([P, (P*[1, -1])[::-1][1:]]), 60); _dol(F, E, T(P), LACI_, .95*a); altin_ciz(K, T(P), kal(5.), a, False); [altin_ciz(K, T([(x0+58+i*8, 44-i*3), (x0+66+i*9, 12-i*2)]), kal(2.), a, False, .85) for i in range(5)]
    isik_noktasi(F, ex/S, ey/S, 7*z, .35*a*(1 if u >= 1 else .3)); return K
