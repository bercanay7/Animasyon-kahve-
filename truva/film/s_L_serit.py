"""Konuşma şeridi (banderol): eski resimlerde söz ağızdan çıkan beyaz şerittir. Levhanın ad şeritleriyle aynı mine: beyaz, kenarı altın kahve, siyah dış çizgi. Üstünde okunmayan yazı izi yürür.
  banderol(F, P, w, uz, d0=0, kivrim=.., faz=.., a=1.)   P: ağızdan uca ekran noktaları (1080p); w: en (px); uz: çıkmış uzunluk (px); d0: ağızdan kopmuş kısım (px). kivrim: burulma (radyan/100 px)"""
from motor import *
BEY, ARK, KAH, SIY = np.array((.965, .955, .955)), np.array((.70, .64, .655)), np.array((.33, .57, .74)), np.array((.10, .085, .095))
@functools.lru_cache(8)
def _iz(tohum):                                        # yazı izi: her harf yerinde birkaç kısa çizgi (en boyunca yer, yol boyunca yer)
    r = np.random.default_rng(tohum); H_ = [[(-.27, .27, 0, 0)], [(-.27, .27, -.25, .1), (-.27, .27, .35, .1)], [(-.27, .27, 0, 0), (-.27, -.24, 0, .45)], [(-.27, .27, -.2, -.2), (-.27, .0, -.2, .3)], [(-.27, .27, .25, -.25), (.02, .05, -.2, .2)], []]; return [H_[int(v)] for v in r.integers(0, 6, 90)]
def banderol(F, P, w, uz, d0=0., kivrim=.55, faz=0., a=1., tohum=1, yazi=1., sert=0., oteleme=(0., 0.), don=0.):
    if uz-d0 < 14 or a <= 0: return F
    P = egri(np.asarray(P, np.float64), 240) if not sert else np.asarray(P, np.float64); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; uz = min(uz, L[-1]); n = max(10, int((uz-d0)/7)); d = np.linspace(d0, uz, n); Q = np.stack([np.interp(d, L, P[:, i]) for i in (0, 1)], 1)
    if don: m_ = Q.mean(0); c_, s_ = math.cos(don), math.sin(don); Q = (Q-m_) @ np.array([[c_, s_], [-s_, c_]])+m_
    Q = Q+np.asarray(oteleme); T = np.gradient(Q, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-6); N = np.stack([-T[:, 1], T[:, 0]], 1); fi = kivrim*(d/100.)+faz; c = np.cos(fi); c = np.where(c >= 0, 1, -1)*np.maximum(np.abs(c), .05); W_ = w*(np.clip(d/150., .06, 1)**.8 if d0 <= 0 else np.clip((d-d0)/18.+.6, 0, 1))*np.clip((uz-d)/16.+.72, 0, 1); y = (T*np.sin(fi)[:, None]*.20+N*np.sin(fi)[:, None]*.10)*W_[:, None]; A, B = Q+N*(W_*c/2)[:, None]+y, Q-N*(W_*c/2)[:, None]+y
    pay = int(w*.4)+12; x0, y0 = np.maximum(0, (np.minimum(A, B).min(0)-pay)*S).astype(int); x1, y1 = np.minimum((W, H), (np.maximum(A, B).max(0)+pay)*S).astype(int)
    if x1-x0 < 4 or y1-y0 < 4: return F
    k = 2 if S > .8 else 4; C = np.zeros(((y1-y0)*k, (x1-x0)*k, 4), np.uint8); q = lambda V: np.round((np.asarray(V)*S-(x0, y0))*k*16).astype(np.int32); r8 = lambda v: tuple(int(255*min(1., x)) for x in v)+(255,); kal = max(2, int(round(9.*S*k)))
    sg_ = c > 0; ks = [0]+[i for i in range(1, n) if sg_[i] != sg_[i-1]]+[n]; bol = [(ks[i], min(n, ks[i+1]+1)) for i in range(len(ks)-1)]
    for i0, i1 in sorted(bol, key=lambda b: (sg_[b[0]], -b[0])):      # önce arka yüzler, sonra ön yüzler (uçtan ağza)
        if i1-i0 < 2: continue
        on = sg_[i0]; Z_ = np.vstack([A[i0:i1], B[i0:i1][::-1]]); cv2.polylines(C, [q(Z_)], True, r8(SIY), kal, cv2.LINE_AA, 4); cv2.fillPoly(C, [q(Z_)], r8(SIY), cv2.LINE_AA, 4)
        for i in range(i0, i1-1): is_ = (.74+.26*abs(c[i])**.8)*(1. if on else .82); cv2.fillPoly(C, [q([A[i], A[i+1], B[i+1], B[i]])], r8((BEY if on else ARK)*is_), cv2.LINE_8, 4)
        for u in (.10, .90): e = A[i0:i1]*(1-u)+B[i0:i1]*u; cv2.polylines(C, [q(e)], False, r8(KAH*(1. if on else .8)), max(1, int(round(w*.075*S*k*float(np.abs(c[i0:i1]).mean())**.5))), cv2.LINE_AA, 4)
        if on and yazi > 0:
            for i in range(i0, i1-1):
                j, j0 = int((uz-d[i])/(w*.40)), int((uz-d[i+1])/(w*.40))
                if j != j0 and abs(c[i]) > .35 and W_[i] > w*.8:
                    for u0, u1, e0, e1 in _iz(tohum)[j % 90]: p0, p1 = [Q[i]+y[i]-N[i]*W_[i]*c[i]*u_+T[i]*e_*w*.22 for u_, e_ in ((u0, e0), (u1, e1))]; cv2.line(C, tuple(int(v) for v in q(p0)), tuple(int(v) for v in q(p1)), r8(SIY), max(1, int(round(w*.060*S*k))), cv2.LINE_AA, 4)
    C = cv2.resize(C, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA).astype(f32)/255; al = C[..., 3:]*a; f = F[y0:y1, x0:x1]; go = cv2.GaussianBlur(np.roll(al[..., 0], (int(12*S), int(8*S)), (0, 1)), (0, 0), 10*S)[..., None]; f *= 1-go*.5; f *= 1-al; f += C[..., :3]*a; return F
