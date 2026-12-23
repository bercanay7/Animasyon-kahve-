"""Atın içi, başlar: yüz çizgileri gerçek Limoges levhalarındaki yüzlerden (Met Open Access, CC0) elle izlendi; kabartma, miğfer, saç, sakal, sargı ve taç kendi çizimimiz.
Koordinat: levhadan alınan 4x kırpığın pikseli (ic_buyut.py, K sözlüğü). python ic2_yuz.py [AD..] -> ../parca/i2_AD*.png + json (mil: iki gözün ortası, goz: [x, y, en, dönme])"""
import sys, math, numpy as np, cv2
from scipy.spatial import cKDTree
from ic2_boya import *
TEN = R(.955, .940, .950)
def sn(u): return np.clip(np.sin(np.clip(u, 0, 1)*math.pi), 1e-6, 1)
def _don(P, dx=0., dy=0.): return [(p[0]+dx, p[1]+dy, *p[2:]) for p in P]
def rolyef(s, q):
    """yüzün kabartması (birim): burun, kaş kemeri, göz çukuru, elmacık, dudak, çene. Işık alttan gelince yüzü bu kurar."""
    X, Y = s.X[::2, ::2], s.Y[::2, ::2]; V = np.c_[X.ravel(), Y.ravel()]; z = np.zeros_like(X); b = q['b']
    def yak(P):
        Q = yol(P, False); d, i = cKDTree(Q).query(V, workers=1); t = np.gradient(Q, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]; e = V-Q[i]; L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; return d.reshape(X.shape).astype(f32), (e[:, 0]*-t[i, 1]+e[:, 1]*t[i, 0]).reshape(X.shape).astype(f32), (L[i]/L[-1]).reshape(X.shape).astype(f32)
    def g(x, y, rx, ry, a, rot=0.): c, n = math.cos(rot), math.sin(rot); dx, dy = X-x, Y-y; return a*np.exp(-((dx*c+dy*n)/rx)**2-((-dx*n+dy*c)/ry)**2)
    d, sg, u = yak(q['burun']); kx, ky = q['kanat']; j = np.argmin((X-kx)**2+(Y-ky)**2); yan = np.sign(sg.ravel()[j]); p = .22+.78*u**1.25; yakin = G((sg*yan > 0).astype(f32), 2.5*b*s.k/2); w = (11+9*u)*b*yakin+(4.5+3.5*u)*b*(1-yakin); w = np.where(u > .985, 7.5*b, w); z += q.get('burun_h', 19)*b*p*np.exp(-(d/w)**2); z += g(kx, ky, 7.5*b, 7*b, 8*b)
    for (x, y, en, r), k_ in zip(q['goz'], (1., .7)): z += g(x, y-en*.10, en*.66, en*.42, -7*b*k_, r)+g(x, y+en*.02, en*.44, en*.25, 5*b*k_, r)+g(x, y+en*.42, en*.45, en*.10, 1.6*b*k_, r)
    for P in q.get('kas_', []): d, _, u = yak(P); z += 5.5*b*np.exp(-(d/(8*b))**2)*sn(u*.9+.05)**.6
    if 'yanak' in q: x, y = q['yanak']; z += g(x, y, 25*b, 19*b, 8*b, q.get('yanak_r', -.3))
    if 'agiz' in q:
        A = q['agiz']; f = q.get('dudak', 1.); d, sg, u = yak(A); z -= 3.6*b*np.exp(-(d/(3.*b))**2)*(.5+.5*sn(u)**.5)
        for dy, a, w_ in ((-6.5, 3.4*f, 5.), (8, 5.*f, 5.5), (18, -4.5, 6.5)): d, _, u = yak(_don(A, 0, dy*b)); z += a*b*np.exp(-(d/(w_*b))**2)*sn(u)**.7
    for P in q.get('oluk', []): d, _, u = yak(P); z -= 3.2*b*np.exp(-(d/(4.5*b))**2)*sn(u*.9+.05)**.6
    if 'cene' in q: x, y = q['cene']; z += g(x, y, 17*b, 13*b, 9*b)
    if 'alin' in q: x, y = q['alin']; z += g(x, y, 34*b, 18*b, 5*b)
    z = G(z.astype(f32), .9*b*s.k/2); return z, G(cv2.resize(z, (s.w, s.h), interpolation=cv2.INTER_CUBIC), 1.4)
def yuz(s, q):
    b = q['b']; z, Z = rolyef(s, q)
    if 'boyun' in q: s.sek(q['boyun'], TEN*.90, 26*b, us=.6, q=0., par=0., kont=1.5*b, koyu=.30, genis=20*b, golge=.3, gr=8*b, bulut=.02, dz=.6)
    if 'kulak' in q:
        s.sek(q['kulak'], TEN*.97, 7*b, us=.5, q=0., par=0., kont=1.3*b, koyu=.35, genis=7*b, golge=.35, gr=5*b, bulut=.02)
        for P, w, h in q.get('kulak_r', []): s.oluk(P, w*b, h*b)
        for P, w, a in q.get('kulak_c', []): s.cizgi(P, np.array(w)*b, a)
    sl, m, h = s.sek(q['yuz'], TEN, q.get('kab', 44)*b, us=.52, q=0., par=0., kont=q.get('kont', 1.5)*b, agir=q.get('agir', (.2, .5)), koyu=.30, genis=16*b, golge=.75, gr=10*b, gy=5*b, bulut=.02, rol=Z)
    cu = np.clip((G(z, 4.5*b*s.k)-z)/(6*b), 0, 1); s.O[sl] *= 1-.55*cv2.resize(cu, (s.w, s.h), interpolation=cv2.INTER_LINEAR)[sl]*m      # çukurda ışık azalır
    for x, y, rx, ry, a in q.get('al', []): s.leke(x, y, rx*b, ry*b, (.74, .78, 1.0), a, carp=True)
    for x, y, rx, ry, a in q.get('gri', []): s.leke(x, y, rx*b, ry*b, (.70, .62, .64), a, carp=True)
    if 'acikagiz' in q: P = q['acikagiz']; s.sek(P, R(.10, .06, .13), 0, yar=1, q=0., par=0., kont=1.4*b, golge=0, koyu=.2, bulut=0)
    for P, w, a, *k_ in q['cizgi']: s.cizgi(P, np.array(w)*b, a, soluk=a < .6, uc=k_[0] if k_ else (.22, .22), yum=.30)
    return s
# ---------- miğfer: kendi ekseninde (sağa bakan) çizilir, üç noktayla başa oturur
class Cerceve:
    """kendi ekseninden (askerin başı) hedef başa afin dönüşüm: üç nokta (burun kökü, çene, şakak)"""
    ESAS = ((508, 243), (528, 412), (362, 262))
    def __init__(s, N=None, C=None, E=None, buyut=1.): s.M = cv2.getAffineTransform(f32(s.ESAS), f32((N, C, E) if N else s.ESAS)).astype(np.float64); s.M[:, 2] += s.M[:, :2] @ ((1-buyut)*np.array((430, 240))); s.M[:, :2] *= buyut; s.b = math.sqrt(abs(np.linalg.det(s.M[:, :2]))); s.f = 1 if np.linalg.det(s.M[:, :2]) > 0 else -1
    def __call__(s, P): return [(*(s.M[:, :2] @ p[:2]+s.M[:, 2]), *p[2:]) for p in P]
    def aci(s, a): v = s.M[:, :2] @ (math.cos(math.radians(a)), math.sin(math.radians(a))); return math.degrees(math.atan2(v[1], v[0]))
def tac(s, F, on=True, renk=ALTIN*1.1):
    """yapraklı altın taç: yaprak ve top uç sırayla (haç biçimi yok). on=False: arkada kalan yapraklar (miğferden önce çizilir)"""
    b = F.b*1.7; f = F; n = 7; ta = np.linspace(math.radians(6), math.radians(174), n) if on else np.linspace(math.radians(200), math.radians(340), 5); O = np.array((436., 168.)); rx, ry, eg = 121., 30., .13
    def nok(t, y=0., a=0.): x = rx*(1+a*.0016)*math.cos(t); return O+(x, ry*math.sin(t)*(1 if on else .9)-y+eg*x)
    def yaprak(t, boy, en):      # dibinden geniş, ortası damarlı badem
        p = nok(t, 2); e = nok(t, boy, boy)-p; e = e+np.array((math.cos(t)*boy*.30, 0)); L = np.hypot(*e); e /= L; nn = np.array((-e[1], e[0])); P = [p-nn*en*.42, p+e*L*.30-nn*en*.62, p+e*L*.62-nn*en*.52, p+e*L*.86-nn*en*.22, (*(p+e*L*1.02), 1), p+e*L*.86+nn*en*.22, p+e*L*.62+nn*en*.52, p+e*L*.30+nn*en*.62, p+nn*en*.42]
        s.sek(F(P), renk*(1 if on else .62), 6*b, us=.7, yon=F.aci(math.degrees(math.atan2(e[1], e[0]))+(28 if math.cos(t) > 0 else -28)), ara=4.2, buk=.3, q=1., par=.9, kont=1.5*b, golge=.6 if on else .3, gr=4*b); s.cizgi(F([p+e*L*.10, p+e*L*.5, p+e*L*.84]), [1.*b, 1.1*b, .4*b], .85, uc=(.1, .5))
    def top(t, boy):
        p, u = nok(t, 2), nok(t, boy*.62, boy); u = u+np.array((math.cos(t)*boy*.16, 0)); s.serit(F([p, (p+u)/2, u]), [7*b, 4.6*b, 4*b], renk*(1 if on else .62), kont=1.2*b, ara=3.6); x, y = F([u-(0, 3)])[0]; s.percin(x, y, 6.6*b, renk*(1 if on else .62), kab=5.5*b)
    for i in sorted(range(len(ta)), key=lambda i: math.sin(ta[i])): (yaprak(ta[i], 50 if on else 44, 25*max(.55, abs(math.sin(ta[i]))**.5)) if i % 2 == 0 else top(ta[i], 46))
    if on:
        K = [nok(t) for t in np.linspace(math.radians(-3), math.radians(183), 15)]; s.serit(F(K), [12*b, 15*b, 17*b, 17*b, 15*b, 12*b], renk, kab=5*b, kont=1.7*b, ara=4.4, golge=.8, gr=6*b)
        for t in np.linspace(math.radians(12), math.radians(168), 9): x, y = F([nok(t)])[0]; s.percin(x, y, 3.4*b*max(.7, math.sin(t)**.4), R(.60, .30, .10) if int(round(t*10)) % 2 else R(.14, .10, .55))
def migfer(s, F, renk=CAM, sorguc=None, yanaklik=True, ense=True, bant='halat', kenar=ALTIN, ara=5.6, q=.5, tacli=False, yiv=True, sakak=True):
    b = F.b*1.7
    if sorguc is not None:      # at kılı sorguç: tepeden enseye fırça
        D = [(521, 190), (533, 158), (528, 118), (505, 84), (468, 58), (420, 46), (368, 52), (318, 78), (282, 120), (262, 172), (256, 232), (262, 282), (270, 300)]; I = [(300, 262), (294, 222), (300, 180), (322, 140), (356, 112), (400, 98), (444, 100), (478, 120), (499, 150), (509, 186)]
        mx, my = F([(405, 215)])[0]; s.sek(F([(*D[0], 1), *D[1:-1], (*D[-1], 1), (*I[0], 1), *I[1:-1], (*I[-1], 1)]), sorguc, 15*b, 8*b, ara=3.3, q=.5, par=.25, kont=1.7*b, golge=.4, gr=7*b, faz=lambda X, Y: np.arctan2(Y-my, X-mx)*118*F.b, buk=0, sert=.35, titre=.25); Q = yol(D, False); n = 46
        for i in range(n): p = Q[int((i+.5)/n*(len(Q)-1))]; c = np.array((405, 205)); v = (p-c)/np.linalg.norm(p-c); r_ = np.random.default_rng(i+5); s.cizgi(F([p-v*r_.uniform(2, 6), p-v*r_.uniform(18, 26), p-v*r_.uniform(36, 44)]), [.5*b, 1.0*b, .5*b], .75, uc=(.3, .5))
    if tacli: tac(s, F, False)
    K = [(556, 226), (555, 196), (541, 163), (516, 133), (482, 110), (441, 99), (396, 101), (353, 118), (319, 149), (300, 190), (296, 234), (303, 272), (318, 300), (345, 292), (358, 262), (374, 238), (400, 223), (432, 211), (468, 204), (505, 203), (535, 208)]
    s.sek(F(K), renk, 92*F.b, us=.5, yon=F.aci(64), ara=ara, buk=.42, q=q, par=1., kont=1.8*b, koyu=.35, genis=14*b, golge=.6, gr=12*b, gy=6*b)
    # ortadaki sırt: alından tepeye
    s.oluk(F([(512, 200), (512, 170), (500, 142), (478, 120), (448, 105)]), 5*b, 6.5*b, uc=(.05, .1)); s.cizgi(F([(505, 201), (504, 172), (491, 146), (468, 125), (440, 110)]), [1.*b, 1.7*b, 1.4*b, .8*b], .95, uc=(.02, .5)); s.boya(F([(513, 198), (513, 170), (501, 141), (479, 119), (452, 105)]), [3.6*b, 4.4*b, 4*b, 2.6*b], ALTIN*1.15, .95, q=1., t=.15, uc=(.02, .3))
    if yiv: V = F([(352, 246), (346, 206), (362, 168), (398, 142), (438, 134)]); s.oluk(V, 4*b, -3.4*b, uc=(.2, .4)); s.cizgi(V, [1.1*b, 1.5*b, 1.2*b, .6*b], .9, uc=(.1, .5))
    if ense: s.sek(F([(*(303, 262), 1), (292, 300), (272, 332), (250, 350, 1), (262, 364), (296, 368), (328, 356), (350, 334), (356, 306), (346, 280, 1)]), renk, 20*b, us=.6, yon=F.aci(30), ara=ara, buk=.4, q=q, par=.8, kont=1.7*b, golge=.6, gr=7*b); s.serit(F([(252, 352), (276, 364), (308, 360), (336, 344), (352, 322)]), [4*b, 6*b, 6*b, 5*b], kenar, kont=1.*b, ara=4.5)
    if yanaklik: s.sek(F([(*(345, 268), 1), (362, 262), (382, 268), (393, 292), (399, 322), (398, 352), (388, 374), (374, 366), (358, 346), (347, 318), (341, 290)]), renk*1.05, 15*b, us=.6, yon=F.aci(74), ara=ara, buk=.4, q=q, par=.9, kont=1.7*b, golge=.75, gr=8*b); s.oluk(F([(357, 286), (362, 316), (374, 344), (384, 358)]), 4*b, 4*b); s.serit(F([(383, 272), (394, 296), (399, 326), (397, 352), (387, 371), (373, 364), (358, 346)]), [3*b, 4.6*b, 5*b, 4.6*b, 3*b], kenar, kont=.9*b, ara=4.2)
    # alın kuşağı
    Bn = [(557, 219), (538, 203), (506, 197), (468, 198), (430, 206), (398, 218), (372, 234), (354, 254)]; s.serit(F(Bn), [14*b, 16*b, 17*b, 17*b, 15*b], kenar, kab=5.5*b, kont=1.7*b, ara=4.6, golge=.75, gr=6*b); Q = yol(F(Bn), False, 12); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; t = np.gradient(Q, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None]; n = int(L[-1]/(9.5*b))
    for i in range(n):
        j = int(np.interp((i+.5)/n*L[-1], L, np.arange(len(Q)))); p, e = Q[j], t[j]; nn = np.array((-e[1], e[0]))*F.f
        if bant == 'halat': s.cizgi([p-nn*5.6*b-e*3*b, p-nn*1*b-e*1.5*b, p+nn*1*b+e*1.5*b, p+nn*5.6*b+e*3*b], [.8*b, 1.3*b, 1.3*b, .8*b], .9, uc=(.2, .2))
        elif bant == 'inci': s.percin(*p, 2.9*b)
        elif i % 2 == 0: s.percin(*p, 3.6*b)
        else: s.cizgi([p-nn*4.6*b, p, p+nn*4.6*b], 1.1*b, .85)
    if tacli: tac(s, F, True)
    if sakak: x, y = F([(358, 262)])[0]; s.rozet(x, y, 17*b, kenar, kab=.36, ara=4.6)
    return s
def sargi(s, F, renk=R(.80, .86, .90)):
    """alın sargısı: üst üste üç bez şerit, yanda düğüm"""
    b = F.b*1.7; T_ = ([(560, 214), (534, 196), (496, 186), (452, 186), (408, 198), (372, 220), (338, 252), (312, 286)], [(562, 196), (532, 174), (490, 163), (446, 164), (400, 176), (360, 200), (322, 236), (302, 270)], [(560, 224), (532, 212), (496, 205), (456, 207), (414, 220), (380, 240), (350, 266), (322, 294)])
    for P, w in zip((T_[1], T_[0], T_[2]), (24, 26, 20)):
        s.serit(F(P), [w*.8*b, w*b, w*b, w*b, w*.8*b], renk, kab=6*b, q=0., par=0., kont=1.4*b, ara=60, golge=.7, gr=6*b); Q = yol(F(P), False, 8)
        for i in range(6, len(Q)-6, 7): r_ = np.random.default_rng(i*3+int(w)); e = Q[i+3]-Q[i-3]; e = e/np.hypot(*e); nn = np.array((-e[1], e[0])); o = r_.uniform(-.25, .25)*w*b; s.cizgi([Q[i]+nn*o-e*9*b, Q[i]+nn*(o+1.2*b), Q[i]+nn*o*.6+e*9*b], .8*b, .45, soluk=True)
    for P, w in (([(318, 288), (300, 310), (290, 342), (296, 372)], 15), ([(322, 292), (318, 320), (322, 350), (314, 384)], 13)): s.serit(F(P), [w*.6*b, w*b, w*1.1*b, w*.8*b], renk*.96, kab=4*b, q=0., par=0., kont=1.3*b, ara=60, golge=.6, gr=5*b)
    s.sek(F([(306, 276), (320, 268), (336, 276), (340, 292), (328, 304), (312, 302), (302, 290)]), renk, 8*b, q=0., par=0., kont=1.4*b, golge=.7, gr=5*b); s.cizgi(F([(312, 284), (322, 290), (332, 288)]), 1.*b, .7)
def bukle(s, x, y, a, r, w, renk, yon=1, tur=1.15, tel=3., b=1., **kw):
    """tek bukle: a açısında uzanıp içe kıvrılan tutam"""
    P = []; n = 7
    for i in range(n): u = i/(n-1); q = a+yon*u*tur*math.pi; rr = r*(1-.52*u); P.append((x+math.cos(a)*r*.2*u+rr*math.sin(q)*yon-rr*0, y-rr*math.cos(q)*yon*0+rr*(1-math.cos(q-a))*0+0)) if False else P.append((x+r*(math.cos(a)*u*1.0+math.cos(a+yon*1.57)*.62*(1-math.cos(u*tur*math.pi))*.5+math.cos(a)*-.42*max(0, u-.55)), y+r*(math.sin(a)*u*1.0+math.sin(a+yon*1.57)*.62*(1-math.cos(u*tur*math.pi))*.5+math.sin(a)*-.42*max(0, u-.55))))
    s.tutam(P, w, renk, tel=tel, uc=.55, kont=1.*b, **kw)
