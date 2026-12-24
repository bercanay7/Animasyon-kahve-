"""Ahşap baskı çizgisiyle çalışan tuval: siler, başka baskıdan (aynı kitap) parça taşır, oyma kalemi gibi çizgi ve tarama çeker. Birim: 1x baskı pikseli; tuval 4x gri."""
import numpy as np, cv2, json
from boya import cizgi4, TAHTA
from motor import egri
f32 = np.float32
def poli(P, x0, y0, w, h, yum=0., k=4):
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((np.asarray(P, f32)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; return cv2.GaussianBlur(m, (0, 0), yum*k) if yum > 0 else m
class Tuval:
    def __init__(s, ad=None, boy=None): s.L = cizgi4(ad).astype(f32) if ad else np.full((boy[1]*4, boy[0]*4), 255, f32); s.h, s.w = s.L.shape; s.r = np.random.default_rng(7)
    def _kutu(s, P, pay=8): P = np.asarray(P, f32); x0, y0 = np.floor(P.min(0)-pay).astype(int); x1, y1 = np.ceil(P.max(0)+pay).astype(int); return max(0, x0), max(0, y0), min(s.w//4, x1), min(s.h//4, y1)
    def sil(s, P, yum=.7):                              # kâğıda döndürür
        x0, y0, x1, y1 = s._kutu(P); m = poli(P, x0, y0, (x1-x0)*4, (y1-y0)*4, yum); q = s.L[y0*4:y1*4, x0*4:x1*4]; q[:] = q*(1-m)+255*m; return s
    def tasi(s, ad, P, yer, olcek=1., rot=0., ayna=False, yum=.6, carp=False, mil=None, kalin=0., oy=1.):
        """ad baskısındaki P çokgenini alır, mili (yoksa çokgenin ortası) yer'e koyar. carp: yalnız çizgi eklenir (altı görünür). kalin: + kalınlaştır (px 4x)"""
        K = cizgi4(ad) if isinstance(ad, str) else ad; P = np.asarray(P, f32); mx, my = mil if mil else P.mean(0); H, W = K.shape; x0, y0 = np.floor(P.min(0)-4).astype(int); x1, y1 = np.ceil(P.max(0)+4).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W//4, x1), min(H//4, y1)
        k = K[y0*4:y1*4, x0*4:x1*4].astype(f32); m = poli(P, x0, y0, k.shape[1], k.shape[0], yum); c, n = np.cos(rot)*olcek, np.sin(rot)*olcek; a = -1. if ayna else 1.; M = np.array([[c*a, -n*oy, 0], [n*a, c*oy, 0]], np.float64); M[:, 2] = (yer[0]*4, yer[1]*4)-M[:, :2] @ (((mx-x0)*4, (my-y0)*4))
        ks = np.array([[0, k.shape[1], 0, k.shape[1]], [0, 0, k.shape[0], k.shape[0]]], np.float64); q = M[:, :2] @ ks+M[:, 2:]; X0, Y0, X1, Y1 = max(0, int(q[0].min())), max(0, int(q[1].min())), min(s.w, int(q[0].max())+1), min(s.h, int(q[1].max())+1)
        if X1 <= X0 or Y1 <= Y0: return s
        M[:, 2] -= (X0, Y0); ip = cv2.INTER_AREA if olcek < .7 else cv2.INTER_CUBIC; k = cv2.warpAffine(k, M, (X1-X0, Y1-Y0), flags=cv2.INTER_CUBIC if olcek > .7 else cv2.INTER_LINEAR, borderValue=255); m = cv2.warpAffine(m, M, (X1-X0, Y1-Y0), flags=cv2.INTER_LINEAR); k = np.clip(k, 0, 255)
        if kalin > 0: k = cv2.erode(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(kalin)*2+1,)*2))
        d = s.L[Y0:Y1, X0:X1]; d[:] = d*(1-m)+k*m if not carp else np.minimum(d, 255*(1-m)+k*m); return s
    def cizgi(s, P, kalin=1.5, uc=(.25, .25), pur=.10, duz=False, kes=None, renk=0):
        """oyma çizgisi: kalın ortası, incelen ucu, hafif titrek kenarı. kalin: birim. kes: çokgen maskesi (yalnız içi)"""
        Q = np.asarray(P, np.float64) if duz else egri(P, max(12, int(np.linalg.norm(np.diff(np.asarray(P, f32), axis=0), axis=1).sum()/2.2)));
        if kes is not None:                             # maskede çizgi kesilmez, incelerek biter
            ix, iy = np.clip((Q[:, 0]*4).astype(int), 0, s.w-1), np.clip((Q[:, 1]*4).astype(int), 0, s.h-1); a = np.r_[0, (kes[iy, ix] > .5).astype(int), 0]; bas, son = np.where(np.diff(a) == 1)[0], np.where(np.diff(a) == -1)[0]; kq = np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(kalin)), kalin) if np.ndim(kalin) else np.full(len(Q), float(kalin))
            for p, q in zip(bas, son):
                if q-p >= 5: s.cizgi(Q[p:q], kq[p:q], uc, pur, True, None, renk)
            return s
        n = len(Q); u = np.linspace(0, 1, n); kl = np.interp(u, np.linspace(0, 1, len(kalin)), kalin) if np.ndim(kalin) else np.full(n, float(kalin)); kl = kl*np.minimum(1, uc[0]+(1-uc[0])*np.clip(u*7, 0, 1)**.7)*np.minimum(1, uc[1]+(1-uc[1])*np.clip((1-u)*5, 0, 1)**.7); r = cv2.GaussianBlur(s.r.normal(size=(1, n+8)).astype(f32), (0, 0), 1.6)[0, 4:n+4]*2.4; kl = kl*(1+pur*r); Q = Q+(cv2.GaussianBlur(s.r.normal(size=(n+16, 2)).astype(f32), (1, 0), 0, sigmaY=4)[8:n+8]*.9 if n > 6 else 0)
        t = np.gradient(Q, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-6); nn = np.stack([-t[:, 1], t[:, 0]], 1)*(kl/2)[:, None]; C = np.vstack([Q+nn, (Q-nn)[::-1]]); x0, y0, x1, y1 = s._kutu(C, 3)
        if x1 <= x0 or y1 <= y0: return s
        m = poli(C, x0, y0, (x1-x0)*4, (y1-y0)*4); m = np.clip((cv2.GaussianBlur(m, (0, 0), .8)-.15)*1.35, 0, 1)
        q = s.L[y0*4:y1*4, x0*4:x1*4]; q[:] = q*(1-m)+renk*m; return s
    def tarama(s, ust, alt, n, kalin=(1.1, 1.7), kopuk=.25, pay=(0, .25, .75, 1), kes=None, uc=(.15, .15), egim=0., bas=0.):
        """iki kılavuz eğri arasında n çizgi. pay: (başlangıcın en küçüğü, en büyüğü, bitişin en küçüğü, en büyüğü) 0..1. kopuk: çizginin bölünme olasılığı"""
        A, B = egri(ust, 120), egri(alt, 120); A = A[np.linspace(0, len(A)-1, 120).astype(int)]; B = B[np.linspace(0, len(B)-1, 120).astype(int)]
        for i in range(n):
            u = (i+.5+s.r.uniform(-.22, .22))/n; u = u**(1+bas); a, b = s.r.uniform(pay[0], pay[1]), s.r.uniform(pay[2], pay[3]); v = np.linspace(a, b, 40); j = np.clip(v*119, 0, 119); P = np.stack([np.interp(j, np.arange(120), A[:, q]*(1-u)+B[:, q]*u) for q in (0, 1)], 1); P[:, 1] += np.sin(v*s.r.uniform(3, 7)+s.r.uniform(0, 6))*s.r.uniform(0, .55); kl = s.r.uniform(*kalin)
            if s.r.random() < kopuk and len(P) > 16: c = s.r.integers(9, 31); g = s.r.integers(1, 3); s.cizgi(P[:c], kl, uc, kes=kes, duz=True); s.cizgi(P[c+g:], kl*s.r.uniform(.7, 1), uc, kes=kes, duz=True)
            else: s.cizgi(P, kl, uc, kes=kes, duz=True)
        return s
    def deniz(s, kes, y0, y1, ara=(3.2, 9.), dalga=(90, 190), gen=(1.2, 5.), kalin=(.75, 1.45), tohum=3):
        """levhadaki deniz gibi: iç içe yay demetleri, demetler arasında dikiş. kes: 4x maske. ara/dalga/gen/kalin: ufuktan kıyıya"""
        r = np.random.default_rng(tohum); y = y0+ara[0]*.6; band, kalan, faz, L, g = 0, 0, 0., 100., 2.; lp = lambda q, u: q[0]+(q[1]-q[0])*u; xs = np.where(kes.max(0) > .5)[0]/4.; X0, X1 = xs.min(), xs.max()
        while y < y1:
            u = (y-y0)/(y1-y0)
            if kalan <= 0: kalan = r.integers(5, 10); L = lp(dalga, u)*r.uniform(.8, 1.25); faz = r.uniform(0, L); g = lp(gen, u)*r.uniform(.7, 1.3); eg = r.uniform(-.012, .012)
            x = X0-faz
            while x < X1:
                a, b = x+r.uniform(-.07, .05)*L, x+L*(1+r.uniform(-.06, .07)); v = np.linspace(0, 1, 26); yy_ = y-g*np.sin(np.pi*np.clip(v, 0, 1))**.85+(v-.5)*eg*L+np.sin(v*5+r.uniform(0, 6))*.22
                if r.random() > .06: s.cizgi(np.stack([a+(b-a)*v, yy_], 1), lp(kalin, u)*r.uniform(.75, 1.25), (.2, .12), .07, True, kes)
                x += L
            y += lp(ara, u)*r.uniform(.82, 1.18); kalan -= 1
        return s
    def sirt(s, P, boy, n, kalin=3., egik=0., pay=(0, .22, .55, 1), ince=(1.1, 1.8), kes=None, kopuk=.3):
        """toprak sırtı: koyu tepe çizgisi, altında ona uyan, aşağı indikçe seyrelen tarama"""
        P = np.asarray(P, f32); u = np.linspace(0, 1, len(P))[:, None]; alt = P*.45+(P[0]*(1-u)+P[-1]*u)*.55; alt[:, 1] += boy; alt[:, 0] += egik; s.tarama(P+(0, 2.2), alt, n, ince, kopuk, pay, kes=kes, bas=.12); s.cizgi(P, [kalin*.35, kalin, kalin*.9, kalin*.3], (.3, .2), pur=.22, kes=kes); return s
    def cakil(s, HAM, P, mil, x, y, b, ayna=False): return s.tasi(HAM, P, (x, y), b, float(s.r.uniform(-.05, .05)), ayna, mil=mil, carp=True)
    def maske(s, P, yum=0.): return poli(P, 0, 0, s.w, s.h, yum)
    def yaz(s, ad): cv2.imwrite(f'{TAHTA}/{ad}_4x.png', np.clip(s.L, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 3]); print(ad, 'çizgi', s.L.shape)
    def bak(s, o, x0=0, y0=0, x1=None, y1=None, w=1400, ad=0):
        x1, y1 = x1 or s.w/4, y1 or s.h/4; z = w/(x1-x0); a = cv2.resize(np.clip(s.L[int(y0*4):int(y1*4), int(x0*4):int(x1*4)], 0, 255).astype(np.uint8), (w, int((y1-y0)*z)), interpolation=cv2.INTER_AREA); a = cv2.cvtColor(a, cv2.COLOR_GRAY2BGR); q = ad or next(v for v in (10, 20, 50, 100) if v*z >= 80)
        for v in range(int(x0//q+1)*q, int(x1), q): X = int((v-x0)*z); cv2.line(a, (X, 0), (X, a.shape[0]), (255, 170, 60), 1); cv2.putText(a, str(v), (X+2, 14), 0, .45, (0, 0, 255), 1, cv2.LINE_AA)
        for v in range(int(y0//q+1)*q, int(y1), q): Y = int((v-y0)*z); cv2.line(a, (0, Y), (w, Y), (255, 170, 60), 1); cv2.putText(a, str(v), (2, Y-3), 0, .45, (0, 0, 255), 1, cv2.LINE_AA)
        cv2.imwrite(o, a, [1, 88]); print(o, a.shape)
