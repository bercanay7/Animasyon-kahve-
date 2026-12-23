"""Kalabalık ve temiz zemin araçları (l_kisi_*, levha_z). Dünya birimi = Cleveland tam boyu.
al(x0,y0,x1,y1,k): levhadan k ölçeğinde BGR. tel(noktalar): noktalar arasını koyu dış çizgiye oturtur (canlı tel).
criminisi(...): örnekten doldurma; adımları kaydeder, 4x'te yeniden oynatılır."""
import os, sys, json, heapq, numpy as np, cv2
from motor import levha, VERI, KLASOR, egri
cv2.setNumThreads(1)
f32 = np.float32; CIK = f'{VERI}/kal'; os.makedirs(CIK, exist_ok=True)
def al(x0, y0, x1, y1, k, ad='levha'):
    """tam k ölçeğinde parça (gerekirse büyük düzeyden küçültür)"""
    L = levha(ad); u = [q for q in L.d if q[0] >= k-1e-6 and q[1] <= x0 and q[2] <= y0 and x1 <= q[1]+q[3].shape[1]/q[0]+1 and y1 <= q[2]+q[3].shape[0]/q[0]+1]
    q = min(u, key=lambda c: c[0]) if u else L.d[-1] if k < 1 else [c for c in L.d if c[0] == 1][0]; K, ox, oy, A, _ = q
    a = np.ascontiguousarray(A[int(round((y0-oy)*K)):int(round((y1-oy)*K)), int(round((x0-ox)*K)):int(round((x1-ox)*K))]); h, w = int(round((y1-y0)*k)), int(round((x1-x0)*k))
    return a if a.shape[:2] == (h, w) else cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA if K > k else cv2.INTER_CUBIC)
def izgara(a, x0, y0, z, adim=None, renk=(0, 230, 255), ince=True):
    x1, y1 = x0+a.shape[1]/z, y0+a.shape[0]/z; adim = adim or next(s for s in (5, 10, 20, 50, 100, 200, 500) if s*z >= 60)
    b = a.copy()
    for v in range(int(np.ceil(x0/adim))*adim, int(x1)+1, adim): X = int((v-x0)*z); cv2.line(b, (X, 0), (X, a.shape[0]), renk, 1)
    for v in range(int(np.ceil(y0/adim))*adim, int(y1)+1, adim): Y = int((v-y0)*z); cv2.line(b, (0, Y), (a.shape[1], Y), renk, 1)
    a = cv2.addWeighted(a, .62, b, .38, 0) if ince else b
    for v in range(int(np.ceil(x0/adim))*adim, int(x1)+1, adim):
        X = int((v-x0)*z)
        for Y in (12, a.shape[0]//2): cv2.putText(a, str(v), (X+2, Y), 0, .42, (0, 0, 0), 3); cv2.putText(a, str(v), (X+2, Y), 0, .42, (0, 255, 255), 1)
    for v in range(int(np.ceil(y0/adim))*adim, int(y1)+1, adim):
        Y = int((v-y0)*z)
        for X in (2, a.shape[1]//2): cv2.putText(a, str(v), (X, Y-3), 0, .42, (0, 0, 0), 3); cv2.putText(a, str(v), (X, Y-3), 0, .42, (0, 255, 255), 1)
    return a
def goster(o, x0, y0, x1, y1, w=1500, ad='levha', iz=True, yollar=(), aydin=1., im=None):
    """bak: o dosyasına yazar. yollar: [(noktalar, renk)] dünya biriminde. aydin: koyu yerleri açar (gama)"""
    z = w/(x1-x0); a = al(x0, y0, x1, y1, z, ad) if im is None else im.copy()
    if aydin != 1.: a = (np.power(a/255., 1/aydin)*255).astype(np.uint8)
    if iz: a = izgara(a, x0, y0, z)
    for P, r in yollar: cv2.polylines(a, [np.round((np.asarray(P, f32)-(x0, y0))*z*8).astype(np.int32)], True, r, 1, cv2.LINE_AA, 3)
    cv2.imwrite(o if '/' in o else f'{CIK}/{o}', a, [1, 88]); return a
# ---------- canlı tel: iki nokta arasını koyu çizgiden geçirir
def tel(N, k=2, guc=1., sapma=9., kapali=True, im=None, ad='levha', duz=()):
    """N: kaba noktalar. Aradaki yol, koyu vadiyi izler; düz çizgiden 'sapma' birimden çok uzaklaşması pahalı. duz: aynen bırakılan parça sıra numaraları"""
    N = [tuple(p) for p in N]; o = []; m = len(N)
    for i in range(m if kapali else m-1):
        a, b = np.array(N[i], f32), np.array(N[(i+1) % m], f32); d = float(np.linalg.norm(b-a))
        if i in duz or d < 3: o += [tuple(a)]; continue
        p = min(26., max(8., d*.45)); x0, y0 = np.floor(np.minimum(a, b)-p); x1, y1 = np.ceil(np.maximum(a, b)+p); x0, y0 = max(x0, 700), max(y0, 700); x1, y1 = min(x1, 3869), min(y1, 4074); g = al(x0, y0, x1, y1, k, ad) if im is None else im(x0, y0, x1, y1, k)
        L = cv2.GaussianBlur(g, (0, 0), .7*k).max(2).astype(f32); H, W = L.shape; Y, X = np.mgrid[0:H, 0:W].astype(f32); X = X/k+x0; Y = Y/k+y0; u = (b-a)/d; dik = np.abs((X-a[0])*-u[1]+(Y-a[1])*u[0]); boy = (X-a[0])*u[0]+(Y-a[1])*u[1]
        C = .25+guc*np.clip((L-18)/70, 0, 3)**1.3+(dik/sapma)**2*.35+np.clip(-boy, 0, None)*.2+np.clip(boy-d, 0, None)*.2
        s = (int(np.clip((a[1]-y0)*k, 0, H-1)), int(np.clip((a[0]-x0)*k, 0, W-1))); e = (int(np.clip((b[1]-y0)*k, 0, H-1)), int(np.clip((b[0]-x0)*k, 0, W-1)))
        from skimage.graph import route_through_array; r, _ = route_through_array(C, s, e, fully_connected=True, geometric=True); r = np.array(r, f32)[:, ::-1]/k+(x0, y0); o += [tuple(q) for q in r[:-1:2]]
    if not kapali: o.append(N[-1])
    P = np.array(o, f32)
    if len(P) > 12:                                  # tırtığı al
        for _ in range(2): P = (np.roll(P, 1, 0)+2*P+np.roll(P, -1, 0))/4 if kapali else np.vstack([P[:1], (P[:-2]+2*P[1:-1]+P[2:])/4, P[-1:]])
    return P
def maske(P, x0, y0, w, h, k):
    m = np.zeros((h, w), np.uint8)
    for q in ([P] if not isinstance(P, list) or not hasattr(P[0][0], '__len__') else P): cv2.fillPoly(m, [np.round((np.asarray(q, f32)-(x0, y0))*k*16).astype(np.int32)], 1, cv2.LINE_8, 4)
    return m
def alfa(m, k, ice=.45, tuy=1.1, yum=1.):
    """1/0 maskeden yumuşak kenarlı alfa. ice: içeri çekme (birim)"""
    sd = cv2.distanceTransform(m, cv2.DIST_L2, 5)-cv2.distanceTransform(1-m, cv2.DIST_L2, 5); sd = cv2.GaussianBlur(np.clip(sd, -6*k, 6*k), (0, 0), yum*k); return np.clip((sd-ice*k)/(tuy*k)+.5, 0, 1).astype(f32)
