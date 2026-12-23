"""Oyma çizgisiyle alev dili: S kıvrılan omurga, incelen uç, yandan çıkan küçük çatallar, içinde uca koşan çizgiler.
dil(): kenarlar; parcalar(): bir dilin çatallarıyla listesi (arkadan öne); ciz(): tuvale çizer; cokgenler(): boyama bölgeleri."""
import numpy as np
def dil(x, y, w, h, eg, kv=1.):
    """(x,y) dibin ortası, w genişlik, h boy, eg: ucun yana kayması, kv: kıvrım yönü -> sol, sağ kenar (60'ar nokta)"""
    t = np.linspace(0, 1, 60); a = min(w*.34, h*.13); X = x+eg*t**1.5+kv*a*np.sin(np.pi*(1.9*t+.02))*np.clip(t*3.2, 0, 1)*(1.12-.35*t); Y = y-h*t; O = np.stack([X, Y], 1); d = np.gradient(O, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); n = np.stack([-d[:, 1], d[:, 0]], 1)
    k = .5*w*(1-t)**.80*(1+.34*np.sin(np.pi*np.clip(t*2.1, 0, 1)))*(.80+.20*np.clip(t/.12, 0, 1)); n[:, 1] *= np.clip(t*4, 0, 1); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6); return O-n*k[:, None], O+n*k[:, None]
def parcalar(d):
    """ana dilin arkasında, ona sokulan küçük çatallar + kendisi. d'nin 7. öğesi 0 ise çatal yok"""
    x, y, w, h, eg, kv = d[:6]; r = np.random.default_rng(int(abs(x)*7+abs(y)*13+h*3)); P = []; sol, sag = dil(*d[:6])
    if h > 44 and w > 17 and (len(d) < 7 or d[6]):
        for yan, t0 in (((-1, r.uniform(.22, .34)), (1, r.uniform(.34, .48))) if kv > 0 else ((1, r.uniform(.22, .34)), (-1, r.uniform(.34, .48)))): j = int(t0*59); e = (sol if yan < 0 else sag)[j]; o = (sol[j]+sag[j])/2; b = o*.52+e*.48; P.append((float(b[0]), float(b[1]+h*.20), w*r.uniform(.50, .64), h*r.uniform(.40, .52), yan*w*r.uniform(.20, .40)+eg*.42, float(-yan)))
    return P+[tuple(map(float, d[:6]))]
def cokgenler(d): return [[(round(float(a), 2), round(float(b), 2)) for a, b in np.vstack([sol, sag[::-1]])] for sol, sag in (dil(*q) for q in parcalar(d))]
def ciz(T, d, ana=1.):
    r = T.r
    for q in parcalar(d):
        x, y, w, h = q[:4]; sol, sag = dil(*q); kal = ana*float(np.clip(w/(26*ana), .5, 1)); T.sil(np.vstack([sol, sag[::-1]]), .15); N = len(sol); T.cizgi(sol, [2.2*kal, 2.7*kal, 2.4*kal, 1.4*kal], (.6, .4), duz=True, pur=.14); T.cizgi(sag, [2.5*kal, 3.2*kal, 2.8*kal, 1.5*kal], (.6, .4), duz=True, pur=.14)
        ara = lambda v, a, c: np.stack([np.interp(np.linspace(a, c, 30)*(N-1), np.arange(N), sol[:, j]*(1-v)+sag[:, j]*v) for j in (0, 1)], 1)
        for v in np.linspace(.15, .88, max(1, int(w/(10.5*kal)))): T.cizgi(ara(v, r.uniform(.0, .16), r.uniform(.42, .86)), r.uniform(1.2, 2.)*kal, (.5, .12), duz=True)
        if w > 20*kal: [T.cizgi(ara(v, a, c), 1.2*kal, (.3, .12), duz=True) for v, a, c in ((.94, .10, .60), (.80, .30, .72))]
# yanan şehrin ocakları (170r): [(x, y, genişlik, boy, eğim, kıvrım)]; arkadaki önce
OCAK = [[(2, 737, 34, 104, -8, 1), (56, 737, 48, 128, 10, 1), (22, 737, 48, 168, -4, -1), (122, 738, 40, 112, 14, 1), (90, 737, 42, 92, 6, -1), (148, 738, 26, 62, 8, 1), (40, 738, 30, 62, -6, 1), (72, 738, 30, 54, 6, 1), (106, 738, 26, 46, -4, -1)], [(228, 650, 32, 96, -10, 1), (244, 648, 22, 60, 6, -1)], [(322, 641, 38, 134, 8, 1), (300, 641, 32, 100, -8, -1), (340, 630, 22, 60, 10, 1), (311, 642, 24, 50, 2, 1)], [(382, 602, 28, 92, 16, 1), (362, 608, 30, 72, 6, -1), (350, 612, 20, 42, -4, 1)],
        [(496, 577, 26, 76, -4, 1), (510, 577, 16, 40, 6, -1)], [(530, 566, 24, 52, 6, 1), (516, 562, 16, 34, -6, 1)], [(556, 547, 30, 96, -6, 1), (576, 547, 26, 74, 8, -1)], [(680, 531, 38, 108, 6, 1), (656, 532, 30, 74, -8, -1), (700, 530, 22, 52, 10, 1)], [(744, 658, 38, 112, -14, 1), (770, 658, 38, 88, 6, -1), (788, 657, 24, 54, 10, 1)], [(1128, 470, 36, 110, 6, 1), (1104, 472, 30, 78, -6, -1), (1150, 470, 28, 72, 6, -1)], [(1146, 528, 26, 58, 4, 1), (1120, 522, 28, 54, -4, -1)],
        [(776, 818, 30, 90, 6, 1), (756, 818, 26, 66, -6, -1), (792, 817, 18, 40, 8, 1)], [(104, 1083, 32, 82, 8, 1), (84, 1083, 28, 62, -4, -1), (118, 1083, 18, 38, 8, 1), (72, 1083, 16, 32, -6, 1)], [(188, 806, 34, 102, 10, 1), (164, 806, 32, 82, -4, -1), (203, 805, 18, 46, 8, 1), (150, 802, 18, 44, -6, 1)], [(788, 562, 24, 74, 4, 1), (808, 522, 20, 54, 6, -1)], [(290, 421, 34, 92, 6, 1), (268, 421, 30, 70, -6, -1), (304, 420, 18, 42, 8, 1)], [(454, 386, 24, 62, -4, 1), (471, 403, 24, 58, 8, -1)], [(56, 906, 28, 74, 6, 1), (34, 906, 26, 54, -6, -1)]]
