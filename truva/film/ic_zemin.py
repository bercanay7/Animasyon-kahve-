"""Atın içi: tahta karın. Neredeyse siyah minenin üstünde altın kahve tahta ve kaburga (gerçek gemi teknesinin boyanışına bakılarak: met_195300).
python ic_zemin.py -> ../parca/i_zemin.png (tam ışıkta görünen boya; 1.5x, 2880x1620) + i_zemin.json (kapağın köşeleri, bakış noktası)"""
import numpy as np, cv2, math, json
from motor import KLASOR
from at_firca import firca, gurultu
f32 = np.float32; k = 1.5; W, H = int(1920*k), int(1080*k); V = np.array((985., 385.)); R = lambda *q: np.array(q, f32)
KAPAK = [(812, 836), (1098, 828), (1200, 990), (716, 1002)]      # içeriden kapağın köşeleri (1080p birimi): uzak sol, uzak sağ, yakın sağ, yakın sol
def nokta(th, d):     # teknenin iç yüzü: açı (0 sağ, pi/2 alt), derinlik (1 yakın)
    c, s = math.cos(th), math.sin(th); p = 2.35; r = (abs(c)**p+abs(s)**p)**(-1/p); A, B = 1190, 800 if s < 0 else 760; bel = 1+.05*math.sin(3*th+.4); return (V+np.array((A*r*c*bel, B*r*s*bel))/d)*k
def boya():
    C = np.zeros((H, W, 3), f32)+R(.020, .016, .022); yy, xx = np.mgrid[0:H, 0:W].astype(f32); n1, n2 = gurultu(H, W, 90*k, 1), gurultu(H, W, 5*k, 2); r = np.random.default_rng(4)
    ALT = R(.17, .44, .66); KAH = R(.045, .125, .27); SIY = R(.012, .010, .014)
    DE = [.70, .86, 1.06, 1.32, 1.68, 2.16, 2.8, 3.7, 5.0]; N = 34; T = [2*math.pi*(j+.5+.16*r.normal())/N for j in range(N)]
    # tahtaların kendisi: ince ton farkı
    for j in range(N):
        a, b = T[j], T[(j+1) % N]+(2*math.pi if j == N-1 else 0); P = [nokta(a, d) for d in DE]+[nokta(b, d) for d in DE[::-1]]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array(P)*8).astype(np.int32)], 255, cv2.LINE_AA, 3); x0, y0 = np.clip(np.min(P, 0).astype(int), 0, (W, H)); x1, y1 = np.clip(np.max(P, 0).astype(int)+1, 0, (W, H))
        if x1 <= x0 or y1 <= y0: continue
        sl = (slice(y0, y1), slice(x0, x1)); q = m[sl].astype(f32)[..., None]/255; t = KAH*(.55+.5*r.random())*(1+.16*n1[sl][..., None]+.10*n2[sl][..., None]); C[sl] = C[sl]*(1-q)+t*q
    # tahta lifleri ve taraması
    for j in range(N):
        a, b = T[j], T[(j+1) % N]+(2*math.pi if j == N-1 else 0)
        for i in range(len(DE)-1):
            d0, d1 = DE[i], DE[i+1]
            for g in range(3): u = r.uniform(.15, .9); e = r.uniform(.05, .5); th = a+(b-a)*u; P = [nokta(th+.004*r.normal(), d0+(d1-d0)*v) for v in (e, e+.2, e+.42)]; firca(C, P, 2.2*k/d0, ALT*.62, .42, .5, (.3, .5), int(r.integers(999)))
            nh = int(13+4*r.random())      # tahtanın üst kenarından inen tarak taraması
            for g in range(nh):
                v = (g+.5)/nh+r.normal()*.008; d = d0*(d1/d0)**v; w0, w1 = .06, r.uniform(.32, .62)*(.6+.8*abs(v-.5)); firca(C, [nokta(a+(b-a)*w0, d), nokta(a+(b-a)*(w0+w1)*.55, d*1.003), nokta(a+(b-a)*(w0+w1), d*1.008)], 1.7*k/d**.8, ALT*.75, .50*min(1, 1.5/d), .35, (.05, .6), int(r.integers(999)))
    # tahta araları: siyah yarık + altın kenar
    for j in range(N):
        th = T[j]; P = [nokta(th, d) for d in DE]; firca(C, P, [9*k, 6*k, 4*k, 2.6*k, 1.6*k, 1*k], SIY, .95, 0, (0, 0), j); P2 = [nokta(th+.011, d) for d in DE]; firca(C, P2, [4.6*k, 3.2*k, 2.2*k, 1.5*k, 1*k, .7*k], ALT, .80, .55, (0, .1), j+50)
    # kaburgalar: altın kuşak, siyah kontur, tarama, çivi
    tt = np.linspace(0, 2*math.pi, 61)
    for i, d in enumerate(DE[:-1]):
        w = 54*k/d; P = np.array([nokta(t, d) for t in tt]); sol = lambda o: np.array([nokta(t, d*(1+o)) for t in tt]); firca(C, P, w*1.30, SIY, .97, 0, (0, 0), i, 2., .035); firca(C, P, w, KAH*1.55, 1., .30, (0, 0), i+10, 1.6, .04); firca(C, sol(-.018), w*.42, ALT*.92, .85, .62, (0, 0), i+20); firca(C, sol(-.034), w*.10, ALT*1.35, .80, .5, (0, 0), i+30); firca(C, sol(.030), w*.20, SIY*1.5, .72, .4, (0, 0), i+40)
        for t in np.arange(0, 2*math.pi, .030/(1 if d < 2 else .5)): t = t+r.normal()*.003; firca(C, [nokta(t, d*1.036), nokta(t+.006, d*1.012), nokta(t+.008, d*(.998-.012*r.random()))], 2.0*k/d**.7, SIY, .62, .2, (.0, .6), int(r.integers(999)))
        for j in range(0, N): t = (T[j]+T[(j+1) % N]+(2*math.pi if j == N-1 else 0))/2; p = nokta(t, d*.992); cv2.circle(C, tuple(int(v) for v in p+(1.5*k, 2*k)), max(1, int(5.4*k/d)), tuple(float(v) for v in SIY), -1, cv2.LINE_AA); cv2.circle(C, tuple(int(v) for v in p), max(1, int(4.*k/d)), tuple(float(v) for v in ALT*.9), -1, cv2.LINE_AA)
    # derinlik: uzağa doğru siyaha iner
    dd = np.hypot((xx/k-V[0])/1190, (yy/k-V[1])/780); C *= (np.clip((dd-.10)/.62, 0, 1)**1.1)[..., None]; C = C+R(.020, .015, .020)*(1-np.clip((dd-.10)/.62, 0, 1)[..., None])
    # kapak: üç tahta, iki kuşak
    Q = np.array(KAPAK, f32)*k; M = cv2.getPerspectiveTransform(np.array([(0, 0), (1, 0), (1, 1), (0, 1)], f32), Q); pt = lambda u, v: cv2.perspectiveTransform(np.array([[(u, v)]], f32), M)[0, 0]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(Q*8).astype(np.int32)], 255, cv2.LINE_AA, 3); q = m.astype(f32)[..., None]/255; C = C*(1-q)+(KAH*1.05*(1+.14*n1[..., None]+.10*n2[..., None]))*q
    for g in range(4): firca(C, [pt((g+.0)/4+.004, .01), pt(g/4+.002, .5), pt(g/4, .99)], [3*k, 5*k], SIY, .95, 0, (0, 0), g); firca(C, [pt(g/4+.018, .02), pt(g/4+.018, .5), pt(g/4+.018, .98)], [2*k, 3*k], ALT, .75, .5, (.05, .1), g+3)
    for g in range(4):
        for v in np.arange(.05, .97, .043): v = v+r.normal()*.006; firca(C, [pt(g/4+.03, v), pt(g/4+.09, v+.004), pt(g/4+.09+.09*r.random(), v+.008)], 1.7*k, ALT*.75, .5, .35, (.05, .6), int(r.integers(999)))
    for v in (.24, .76): firca(C, [pt(.03, v), pt(.5, v+.004), pt(.97, v)], (24+9*v)*k, SIY, .96, 0, (0, 0), 8, 1.6, .04); firca(C, [pt(.035, v), pt(.5, v+.004), pt(.965, v)], (17+7*v)*k, KAH*1.7, 1, .3, (0, 0), 9, 1.4, .04); firca(C, [pt(.035, v-.022), pt(.5, v-.02), pt(.965, v-.022)], (6+2*v)*k, ALT, .85, .55, (0, 0), 10)
    # mızraklar: altın sap, siyah kontur, demir uç
    for n, (a, b) in enumerate((((700, 700), (742, 64)), ((1008, 640), (962, 118)), ((1296, 620), (1252, 40)), ((1560, 760), (1660, 92)), ((330, 700), (236, 118)))):
        a, b = np.array(a, f32)*k, np.array(b, f32)*k; e = (b-a)/np.linalg.norm(b-a); nn = np.array((-e[1], e[0])); o = lambda u, v=0.: a+(b-a)*u+nn*v*k; w = 9.5*k; P = [o(0), o(.33, 1.5), o(.66, -.5), o(1)]; firca(C, P, w*1.75, SIY, .97, 0, (0, 0), n, 1.6, .03); firca(C, P, w, KAH*1.9, 1., .35, (0, 0), n+3, 1.4, .05); firca(C, [q+nn*w*.18 for q in P], w*.36, ALT*1.1, .9, .5, (0, 0), n+6)
        u = [b+e*(-14*k)+nn*7*k, b+e*(6*k)+nn*13*k, b+e*(34*k)+nn*9*k, b+e*(70*k), b+e*(34*k)-nn*9*k, b+e*(6*k)-nn*13*k, b+e*(-14*k)-nn*7*k]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array(u)*8).astype(np.int32)], 255, cv2.LINE_AA, 3); m = m.astype(f32)[..., None]/255; g = cv2.dilate(m, np.ones((7, 7), np.uint8)); g = g[..., None] if g.ndim == 2 else g; C = C*(1-g)+SIY*g; C = C*(1-m)+R(.52, .47, .44)*m; firca(C, [b+e*(-10*k)+nn*4*k, b+e*(28*k)+nn*4*k, b+e*(62*k)], 4*k, R(.86, .82, .80), .9, .2, (.1, .5), n); firca(C, [b+e*(-12*k), b+e*(62*k)], 1.6*k, SIY, .9, 0, (0, .3), n)
    return np.clip(C, 0, 1)
if __name__ == '__main__':
    C = boya(); cv2.imwrite(f'{KLASOR}/i_zemin.png', (C*255+.5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump(dict(olcek=k, kapak=KAPAK, kacis=list(V)), open(f'{KLASOR}/i_zemin.json', 'w')); print(C.shape, float(C.mean()))
