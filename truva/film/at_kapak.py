"""Atın karnındaki kapak: açılır, içerisi görünür. Ayrıca mızrağı ucundan yerleştirme.
  from at_kapak import kapak, mizrak
  kapak(K, kam, ac)                 ac 0 kapalı .. 1 açık (üstteki halkalardan menteşeli; yukarı doğru, bize doğru kalkar)
  kapak(K, kam, ac, x, y, sc, rot)  l_at'ı koy(K,'l_at',x,y,kam,sc,rot) ile başka yere koyduysan aynı değerleri ver
  gozler: 0..1 karanlıkta parlayan gözler (içerideki adamlar), bakis: onların bakışı
  mizrak(K, kam, ux, uy, rot)       l_mizrak'ın UCU (ux,uy)'ye gelir; verilmezse levhadaki saplanmış yeri. rot: ucun çevresinde dönme (saplanınca titreme)"""
import numpy as np, cv2, math, functools
import motor as M
from motor import f32, kis
AYAK = (1800., 3870.); H0, H1, B1, B0 = [np.array(p, np.float64) for p in ((1908, 2964), (2102, 2916), (2097, 3088), (1844, 3171))]; DIS = np.array((150., 34.))      # menteşe uçları, alt köşeler, kapağın dışa doğru yönü
DELIK = [(1911,2963),(1960,2953.6),(2020,2934.6),(2080,2914),(2096,2915),(2104,2934),(2106,2962),(2101,3026),(2096,3086),(2030,3110.6),(1964,3135.6),(1886,3157.6),(1848,3168),(1874.6,3132),(1891.4,3084),(1900.4,3040),(1904.6,2978)]
SERBEST = np.array([(2094,2912),(2100,2922),(2104,2932),(2107,2946),(2108.4,2962),(2107.6,2980),(2104.4,3002),(2102,3026),(2100,3050),(2099,3074),(2096.4,3087.6),(2076,3094),(2054,3102.6),(2030,3112.6),(2006,3122),(1982,3131.6),(1964,3137.6),(1940,3144.6),(1914,3151.6),(1886,3159.6),(1860,3167.6),(1843.6,3171.6),(1854,3159),(1866,3146.4),(1874.6,3134),(1881.4,3116),(1886.4,3102),(1891.4,3086),(1894.4,3076),(1897.4,3062),(1900.4,3042),(1902,3030),(1902.6,3010),(1903.6,2994),(1904.6,2978),(1907,2968)])      # kapağın menteşesiz üç kenarı
_n = np.array([-(H1-H0)[1], (H1-H0)[0]])/np.linalg.norm(H1-H0); SER_V = np.clip(((SERBEST-H0) @ _n)/150, 0, 1)**.7
def _yer(P, x, y, sc, rot):      # l_at'ın yerine göre dünya noktası
    c, s = math.cos(rot)*sc, math.sin(rot)*sc; P = np.asarray(P, np.float64)-AYAK; return np.stack([P[..., 0]*c-P[..., 1]*s+x, P[..., 0]*s+P[..., 1]*c+y], -1)
def _ekran(P, kam): X, Y, z = kam; return (np.asarray(P, np.float64)-(X, Y))*z*M.S+(M.W/2, M.H/2)
def acik(ac):
    """açık kapağın dört köşesi (dünya) ve hangi yüzün göründüğü"""
    a = math.radians(136)*ac; c, s = math.cos(a), math.sin(a); q = np.array([H0, H1, H1+(B1-H1)*c+DIS*s*.92, H0+(B0-H0)*c+DIS*s*1.12]); e, f = q[1]-q[0], q[3]-q[0]; return q, (e[0]*f[1]-e[1]*f[0]) > 0
def _warp(K, ad, H, isik=1., golge=0.):      # H: dünya -> ekran homografisi
    p = M.parca(ad); F, E = K; k, R, Ek = p.d[0]; C = cv2.perspectiveTransform(np.array([[(p.x0, p.y0), (p.x0+p.en, p.y0), (p.x0+p.en, p.y0+p.boy), (p.x0, p.y0+p.boy)]], np.float64), H)[0]; g = max(1e-6, np.abs(C.max(0)-C.min(0)).max()/max(p.en, p.boy))
    for c in p.d:
        if c[0] >= g*.98: k, R, Ek = c
    x0, y0, x1, y1 = max(0, int(C[:, 0].min())-3), max(0, int(C[:, 1].min())-3), min(M.W, int(C[:, 0].max())+4), min(M.H, int(C[:, 1].max())+4)
    if x1-x0 < 2 or y1-y0 < 2: return
    m = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]], np.float64) @ H @ np.array([[1/k, 0, p.x0], [0, 1/k, p.y0], [0, 0, 1]], np.float64); r = np.clip(cv2.warpPerspective(R, m, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR).astype(f32)/255, 0, 1); e = cv2.warpPerspective(Ek, m, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR).astype(f32)/255; al = r[..., 3:]; f = F[y0:y1, x0:x1]; f *= 1-al; f += r[..., :3]*isik; E[y0:y1, x0:x1] = E[y0:y1, x0:x1]*(1-al)+e
def kapak(K, kam, ac=0., x=None, y=None, sc=1., rot=0., gozler=0., bakis=(0., .1), kirp=0., t=0.):
    F, E = K; x = AYAK[0] if x is None else x; y = AYAK[1] if y is None else y; T = lambda P: _yer(P, x, y, sc, rot); zs = kam[2]*M.S*sc; mil = T(np.array(M.parca('l_kapak').mil))
    if ac <= .002: M.koy(K, 'l_kapak', *mil, kam, sc, rot); return K
    M.koy(K, 'l_at_delik', *mil, kam, sc, rot)
    if gozler > 0:      # karanlıkta gözler
        from ic import boya_goz
        m = np.zeros((M.H, M.W), np.uint8); cv2.fillPoly(m, [np.round(_ekran(T(DELIK), kam)*8).astype(np.int32)], 255, cv2.LINE_AA, 3); m = m.astype(f32)[..., None]/255
        for i, (gx, gy, en, r_, ar) in enumerate(((1962, 3020, 21, .10, 25), (2046, 2992, 19, -.12, 22), (1998, 3074, 17, .02, 20), (1916, 3086, 15, .16, 18))):
            g = kis(gozler*1.5-i*.16)
            if g <= 0: continue
            kp = max(kirp, math.exp(-(((t*.9+i*1.7) % (3.4+.5*i)-.1)/.05)**2) if t else 0.)
            for yon in (-1, 1):
                p = _ekran(T((gx+yon*ar*.62*math.cos(r_), gy+yon*ar*.62*math.sin(r_))), kam); e = en*(1.05 if yon < 0 else .92)*zs; ss = 3 if e < 60 else 2 if e < 160 else 1; rr = int(e)+3; X0, Y0 = int(p[0])-rr, int(p[1])-rr; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(M.W, X0+2*rr), min(M.H, Y0+2*rr)
                if a1 <= a0 or b1 <= b0: continue
                q = np.zeros((2*rr*ss, 2*rr*ss, 4), f32); boya_goz(q, (p[0]-X0)*ss, (p[1]-Y0)*ss, e*ss, r_+rot, bakis[0], bakis[1], kp, 1., -.2, -yon); q = (cv2.resize(q, (2*rr, 2*rr), interpolation=cv2.INTER_AREA) if ss > 1 else q)[b0-Y0:b1-Y0, a0-X0:a1-X0]; par = np.clip((q[..., :3].mean(2)/np.maximum(q[..., 3], .02)-.55)*3, 0, 1)[..., None]; w = m[b0:b1, a0:a1]*g; f = F[b0:b1, a0:a1]; f *= 1-q[..., 3:]*w; f += q[..., :3]*w*(par*.88+(1-par)*.16)
    q, dis = acik(ac); P = _ekran(T(q), kam); a = math.radians(136)*ac      # kapağın karna düşen gölgesi
    g = np.zeros((M.H//2, M.W//2), np.uint8); cv2.fillPoly(g, [np.round((P*[1, 1]+(np.array([[0, 0], [0, 0], [-26, 34], [-26, 34]])*math.sin(a)*zs))*4).astype(np.int32)], 255, cv2.LINE_AA, 3); g = cv2.resize(cv2.GaussianBlur(g.astype(f32)/255, (0, 0), max(.8, 5*zs/2)), (M.W, M.H))[..., None]; F *= 1-.42*math.sin(min(a, 1.9))*g
    H = cv2.getPerspectiveTransform(np.array([H0, H1, B1, B0], f32), P.astype(f32)); kal = 9.*zs*(np.array((-.60, .80)) if dis else np.array((.12, -1.)))*math.sin(min(a, math.pi/2))**.6      # tahtanın kalınlığı: serbest kenarı izleyen ince yan yüz
    U = cv2.perspectiveTransform(SERBEST[None].astype(np.float64), H)[0]; V = U+kal*SER_V[:, None]; m = np.zeros((M.H, M.W), np.uint8)
    for i in range(len(U)-1): cv2.fillPoly(m, [np.round(np.array([U[i], U[i+1], V[i+1], V[i]])*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    b_ = cv2.boundingRect(m)
    if b_[2]: sl = (slice(b_[1], b_[1]+b_[3]), slice(b_[0], b_[0]+b_[2])); w = m[sl].astype(f32)[..., None]/255; F[sl] = F[sl]*(1-w)+np.array((.070, .185, .34), f32)*w; e_ = E[sl]; e_ *= 1-w; e_ += w*np.array((.25, .5, .5), f32); M.cizgi(F, V, max(.8, 1.4*zs), (.09, .07, .08), .92); M.cizgi(F, (U+V)/2, max(.5, .5*zs), (.12, .30, .48), .45)
    _warp(K, 'l_kapi' if dis else 'l_kapak_ic', H, (1-.24*math.sin(a) if dis else np.array((.92, .82, .66), f32)*(.66+.30*kis((ac-.75)/.25)))); M.koy(K, 'l_halka', *mil, kam, sc, rot); return K
def mizrak(K, kam, ux=None, uy=None, rot=0., sc=1., **kw):
    p = M.parca('l_mizrak'); u = np.array(p.j.get('uc', p.mil), np.float64); d = (np.array(p.mil)-u)*sc; c, s = math.cos(rot), math.sin(rot); ux = u[0] if ux is None else ux; uy = u[1] if uy is None else uy      # mil nerede olursa olsun uç sabit
    return M.koy(K, 'l_mizrak', ux+c*d[0]-s*d[1], uy+s*d[0]+c*d[1], kam, sc, rot, **kw)
if __name__ == '__main__':
    import sys
    T = []; kam = (2010, 3030, 3.6)
    for ac, g in ((0, 0), (.25, .3), (.5, .7), (.72, 1), (.88, 1), (1., 1)): K = M.levha('levha').ciz(kam); kapak(K, kam, ac, gozler=g, bakis=(-.6, .2)); T.append(cv2.resize(M.bitir(K[0], 0, 0), (960, 540), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i+2]) for i in (0, 2, 4)]), [1, 92])
