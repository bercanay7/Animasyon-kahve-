"""Dokunacak düz resmi çizer: örtülerin dili (kalın koyu kontur, düz renk, diş diş tarama, kırmızı çizgiyle yüz). Birim: 1920x1080 ekran pikseli; tuval yarı boyda."""
import numpy as np, cv2
f32 = np.float32
def R(h): return (int(h[4:6], 16)/255., int(h[2:4], 16)/255., int(h[0:2], 16)/255.)
KIR, KIR2, CIV, MAV, PET, KREM, KETEN, ALT, KAH, SOM, YES, KIZIL, TURUN = [R(q) for q in ('B0352A', '8E2A24', '22344F', '3F6C88', '4E7A76', 'D8CBAE', 'E6DCC6', 'C39F5C', '35201A', 'CF7C62', '7E7F58', 'A8401C', 'D2712F')]
class Tuval:
    def __init__(s, zemin=KIR, w=960, h=540, k=.5): s.a = np.empty((h, w, 3), f32); s.a[:] = zemin; s.k = k; s.M = np.eye(3)
    def yer(s, x=0, y=0, sc=1., rot=0., ayna=1): c, n = np.cos(rot)*sc, np.sin(rot)*sc; s.M = np.array([[c*ayna, -n, x], [n*ayna, c, y], [0, 0, 1.]]); return s
    def P(s, p): p = np.asarray(p, float).reshape(-1, 2); q = p@s.M[:2, :2].T+s.M[:2, 2]; return np.round(q*s.k*16).astype(np.int32)
    def ol(s, q): return abs(np.linalg.det(s.M[:2, :2]))**.5*q*s.k
    def dolu(s, p, r, kon=KAH, kal=7.):
        q = s.P(p); cv2.fillPoly(s.a, [q], r, cv2.LINE_8, 4)
        if kon is not None: cv2.polylines(s.a, [q], True, kon, max(1, round(s.ol(kal))), cv2.LINE_8, 4)
    def cizgi(s, p, r=KAH, kal=7., kapa=False): cv2.polylines(s.a, [s.P(p)], kapa, r, max(1, round(s.ol(kal))), cv2.LINE_8, 4)
    def maske(s, p): m = np.zeros(s.a.shape[:2], np.uint8); cv2.fillPoly(m, [s.P(p)], 1, cv2.LINE_8, 4); return m > 0
    def icine(s, p, f):
        """f(t) çizimini yalnız p çokgeninin içinde bırakır"""
        m = s.maske(p); e = s.a.copy(); f(s); s.a = np.where(m[..., None], s.a, e)
    def cizgili(s, p, renkler, en, aci=0., kay=0.):
        p = np.asarray(p, float); c = p.mean(0); b = np.abs(p-c).max()*1.6; d = np.array([np.cos(aci), np.sin(aci)]); n = np.array([-d[1], d[0]])
        def f(t):
            for i, u in enumerate(np.arange(-b, b, en)): u += kay; t.dolu([c+d*u+n*b, c+d*(u+en)+n*b, c+d*(u+en)-n*b, c+d*u-n*b], renkler[i % len(renkler)], None)
        s.icine(p, f)
    def disli(s, a, b, r, boy, en, ters=1):
        """örtülerin 'diş' taraması: a-b çizgisinden çıkan sivri dişler"""
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b-a); d = (b-a)/L; n = np.array([-d[1], d[0]])*ters; k = max(1, int(L/en))
        for i in range(k): q = a+d*L*i/k; e = L/k; s.dolu([q, q+d*e*.62, q+d*e*.31+n*boy*(1. if i % 2 else .72)], r, None)
def baklava(t, r, adim=112, boy=26, kay=0, x1=1920, y1=1080):
    for j, y in enumerate(range(-adim, y1+adim, adim)):
        for x in range(-adim, x1+adim, adim*2): X = x+(adim if j % 2 else 0)+kay; t.dolu([(X, y-boy), (X+boy*.8, y), (X, y+boy), (X-boy*.8, y)], r, None)
