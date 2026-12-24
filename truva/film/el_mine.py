"""Eklemli eli (el_model) levhanın diliyle boyar: siyah kontur, gri-beyaz mine, gölgede yüzeyi saran ince tarama, tırnak, boğum kırışığı.
  boya_el(P, G, ton=1., ...) -> maske.  P: portre_boya.Ressam ya da portre_el.Bos (8x tuval), G: El.bak(P.T, ...)"""
import math, numpy as np, cv2
from portre_boya import *
from el_model import El, TIP, V, birim, RAHAT
RAMPA = (np.array([0, .30, .62, 1.]), ((.885, .765, .585, .355), (.868, .738, .540, .306), (.880, .748, .560, .330)))      # portre_el.ten ile aynı: kalın mine kar beyazı, incelen yerde altındaki koyu cam
AK_ = (np.array([0, .30, .62, 1.]), ((.935, .835, .665, .430), (.922, .812, .628, .385), (.930, .822, .650, .415)))         # kadın eli: daha beyaz, daha yumuşak
KIZIL = R(.70, .70, .95)
def cevre(g, T, m=None, yum_=.9):
    """birleşik kontur (dünya noktaları), kapalı çokgenler"""
    k = g.k; M = (cv2.GaussianBlur(((g.m if m is None else m)*255).astype(np.uint8), (0, 0), .22*k) > 127).astype(np.uint8); M = cv2.copyMakeBorder(M, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0); C, _ = cv2.findContours(M, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); o = []
    for q in C:
        q = q[:, 0].astype(np.float64)-1
        if len(q) < 10*k: continue
        r = max(3, int(yum_*k)) | 1; pd = np.vstack([q[-2*r:], q, q[:2*r]]); q = np.column_stack([cv2.GaussianBlur(pd[:, j:j+1], (1, 4*r+1), r*.5)[2*r:-2*r] for j in (0, 1)]); o.append(q[::max(1, int(.35*k))]/k+(g.x0, g.y0))
    return o
def golge_y(g, amb=.30, dif=.86, kenar=.30, atma=.62, ao=1.):
    """0 (beyaz) .. 1 (koyu) mine inceliği"""
    is_ = g.isik*(1-atma+atma*g.gl); y = 1-(amb+dif*is_)*(1-ao+ao*g.ao); nz = np.clip(g.n[..., 2], 0, 1); y = y+kenar*(1-nz)**2.2; return np.clip(y, 0, 1)*g.m
def _dolgu(A, m, s):
    """maske dışına taşırarak yumuşatma (kenarda sızma olmaz)"""
    m = m.astype(f32); return cv2.GaussianBlur(A*m, (0, 0), s)/np.maximum(cv2.GaussianBlur(m, (0, 0), s), 1e-3)
def boya_el(P, g, rampa=RAMPA, ton=(1, 1, 1), kontur=2.1, ic_kontur=1.0, tarama=.55, sik=1.25, kiris=1., tirnak=1., pembe=1., t=0, koyu=0., amb=.30, dif=.86, kenar=.30, atma=.62, golge=None, gol_tar=.5, kir_a=.8, on=None, kuvvet=1., tar_esik=.34, on_isik=None, ten=None):
    """golge: tuval boyunda ek karartma 0..1 (yenin, ipin attığı gölge). on: elin önüne geçen katman maskesi (oraya boya sürülmez)"""
    T, k = P.T, P.k; gm = g.m & (g.kim < 6); y = golge_y(g, amb, dif, kenar, atma)*gm; ys = _dolgu(y, gm, .30*g.k); C_ = cevre(g, T, gm); r_ = np.random.default_rng(t+5); mk = np.zeros((T.h, T.w), np.uint8)
    for q in C_: cv2.fillPoly(mk, [np.round(T._p(q)*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    mk = mk.astype(f32)/255; yer = 1. if on is None else 1-on; eski = T.C.copy() if on is not None else None; isk = birim(g.L[:2])
    if ten is not None: ten.append((mk, C_))
    def kalin(Q, w0):                                    # ışığın vurduğu yanda ince, gölge yanında kalın çizgi
        d = np.gradient(np.vstack([Q[-1:], Q, Q[:1]]), axis=0)[1:-1]; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); n = np.stack([d[:, 1], -d[:, 0]], 1); al = .5*np.sum(Q[:, 0]*np.roll(Q[:, 1], -1)-np.roll(Q[:, 0], -1)*Q[:, 1]); n = n*(1 if al > 0 else -1); return w0*(1-.30*(n @ isk))
    for q in C_: P.ic([(np.vstack([q, q[:1]])[::2], np.r_[kalin(q, kontur), kalin(q, kontur)[:1]][::2], (1, 1))], .96, t=t+1, p=.10)
    d_ = lambda A: g.tuvale(T, _dolgu(A, gm, .22*g.k)); Y = d_(ys*gm+0.); Y = np.clip(Y+.030*gurultu(T.h, T.w, 60, t+3)+.018*gurultu(T.h, T.w, 14, t+4)+koyu, 0, 1)
    if golge is not None: Y = np.clip(Y+golge*.72, 0, 1)
    if on_isik is not None: Y = np.clip(Y-on_isik, 0, 1)
    C = np.dstack([np.interp(Y, rampa[0], c).astype(f32) for c in rampa[1]])*R(*ton); T.sur(mk, C)
    if pembe > 0:                                       # boğumlarda ve parmak uçlarında ılık renk
        PM = np.zeros((T.h, T.w), f32)
        for i, q in enumerate(g.E.hepsi):
            for p_, r0, a_ in ((q['P'][1]+q['S'][0]*q['r'][1]*.6, 1.15, .75), (q['P'][3]+q['S'][2]*q['r'][3]*.2, 1.05, 1.), (q['P'][0]+q['S'][0]*q['r'][0]*.8, 1.4, .55)):
                X, v = g.gorunur(p_[None], .9)
                if v[0]: PM = np.maximum(PM, a_*np.exp(-((P.X-X[0, 0])**2+(P.Y-X[0, 1])**2)/(r0*g.o)**2))
        T.C *= 1-(PM*mk*.24*pembe)[..., None]*(1-R(.80, .80, .99))
    # ---- tarama: yüzeyi saran ince çizgiler, koyuldukça kalınlaşır
    yo = lambda X: g.ornek(ys, X)
    if tarama > 0:
        L = []; adim = sik/g.o
        kimf = g.kim.astype(f32)
        def serit(p, w0=1., no=None):
            for X, _ in g.parcala(p, .14, 4):
                q = yo(X)
                if no is not None: J = ((X-(g.x0, g.y0))*g.k).astype(f32); q = np.where(np.abs(cv2.remap(kimf, J[None, :, 0], J[None, :, 1], cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=-1)[0]-no) < .5, q, 0)
                if golge is not None: j = np.round(T._p(X)).astype(int); q = q+gol_tar*golge[np.clip(j[:, 1], 0, T.h-1), np.clip(j[:, 0], 0, T.w-1)]
                w = np.clip((q-tar_esik)/.50, 0, 1)**.8*(1-.45*yum(q, .72, 1.))*w0*tarama*(1+.16*r_.normal(size=len(q)).cumsum()/max(3, len(q)**.5)*.6); w = np.convolve(np.pad(w, 2, 'edge'), np.ones(5)/5, 'valid'); v = w > .10*tarama; b = None
                for i_, z in enumerate(np.r_[v, False]):
                    if z and b is None: b = i_
                    if not z and b is not None:
                        if i_-b >= 4: L.append((X[b:i_], w[b:i_]*np.sin(np.linspace(.12, math.pi-.12, i_-b))**.35, (.2, .2)))
                        b = None
        for i, q in enumerate(g.E.hepsi):
            for j in range(3):
                n_ = max(2, int(np.linalg.norm(((q['P'][j+1]-q['P'][j]) @ g.R.T)[:2])/adim)); b0 = .30 if j == 0 and i < 4 else .06
                for u in np.linspace(b0, .97, n_): serit(g.halka(i, j, u+r_.normal(0, .10)/n_, -118, 118, 40, .10), 1., i+1)
        for y0 in np.arange(-7.5, 8.6*(g.E.o['tarak']*.5+.5), adim*1.1):
            f = np.radians(np.linspace(-104, 104, 56)); c = np.tile(V(0, y0+r_.normal(0, .02), 0), (56, 1)) if y0 > 0 else np.tile(-g.E.ky*y0*-1*(-1), (56, 1)); c = np.tile(V(0, y0, 0), (56, 1)) if y0 > 0 else np.tile(g.E.ky*(-y0), (56, 1)); u = np.linspace(-1, 1, 56); c = c+np.outer(.35*(1-u*u), V(0, 1, 0)); Y_ = np.outer(np.sin(f), V(1, 0, 0))+np.outer(np.cos(f), V(0, 0, 1)); serit(g.yuzey(c, Y_, 5.2), .95, 0)
        P.ic(L, .62*kuvvet, R(.150, .120, .160), t+11, .10, .03)
    # ---- iç konturlar
    K_ = []
    for Q, a, c, n in g.konturlar([q for q in range(6) if (g.kim == q).any()]):
        i = np.nonzero(a > .06)[0]
        if not len(i): continue
        dis = g.ornek(g.m.astype(f32), Q+n*.5) < .5; ka = np.where(dis, 0, a)*ic_kontur*(1.55+.35*(n @ -isk)); b = None; N = len(Q); s0 = int(np.argmin(ka)); idx = (np.arange(N)+s0) % N; ka = ka[idx]; Q = Q[idx]
        for i_, z in enumerate(np.r_[ka > .10, False]):
            if z and b is None: b = max(0, i_-1)
            if not z and b is not None:
                if i_-b >= 4 and ka[b:i_+1].max() > .45*ic_kontur and np.linalg.norm(np.diff(Q[b:i_+1], axis=0), axis=1).sum() > 1.9: K_.append((Q[b:i_+1], np.maximum(np.convolve(np.pad(ka[b:i_+1], 1, 'edge'), np.ones(3)/3, 'valid'), .05), (.15, .15)))
                b = None
    if K_:
        ks = bula(T.firca([(q, np.asarray(w)*2.3, u) for q, w, u in K_], titre=0).astype(f32)/255, 1.5*k)*mk; T.C *= 1-(ks*.42)[..., None]*(1-R(.62, .56, .60)); P.ic(K_, .95, t=t+21, p=.10)
    # ---- boğum kırışıkları, tırnak
    I1, I2 = [], []
    for i, q in enumerate(g.E.hepsi):
        for j in (1, 2):
            bk = math.degrees(math.acos(np.clip(q['D'][j-1] @ q['D'][j], -1, 1))); g_ = max(.30, 1-bk/60)*kiris*(1. if j == 1 else .72)
            for o_, a0, a1, w in ((-.055, -46, 40, .55), (.0, -60, 56, .85), (.05, -40, 48, .55)):
                if g_*w < .27: continue
                for X, _ in g.parcala(g.halka(i, j, max(0., o_)+.015, a0+r_.normal()*7, a1+r_.normal()*7, 18, .10*(1 if o_ >= 0 else -1)) if o_ >= 0 else g.halka(i, j-1, 1+o_*1.4, a0+r_.normal()*7, a1+r_.normal()*7, 18, -.10), .14, 5): I1.append((X, [.05, w*g_*.62, w*g_*.50, .05], (.1, .1)))
    if I1: P.ic(I1, kir_a, R(.17, .135, .17), t+31, .10, .05)
    if tirnak > 0:
        for i, q in enumerate(g.E.hepsi):
            u = np.linspace(0, 1, 34); b_ = 46 if i < 4 else 50; f = np.radians(np.interp(u, [0, .30, .42, .58, .70, 1], [-b_, -b_*.98, -b_*.62, b_*.62, b_*.98, b_])); t_ = np.interp(u, [0, .30, .42, .5, .58, .70, 1], [1.10, .62, .46, .43, .46, .62, 1.10]); t2 = 1.12+.10*np.cos(np.linspace(-1.2, 1.2, 20)); f2 = np.radians(np.linspace(-b_*.98, b_*.98, 20))
            def yz(tt, ff): d, S = q['D'][2], q['S'][2]; yan = np.cross(d, S); C0 = q['P'][2]+np.outer(np.minimum(tt, 1.02), q['P'][3]-q['P'][2])+np.outer(np.maximum(tt-1.02, 0)*1.2, q['P'][3]-q['P'][2]); return g.yuzey(C0, np.outer(np.cos(ff), S)+np.outer(np.sin(ff), yan), 1.3)
            A, B_ = yz(t_, f), yz(t2, f2); XA, va = g.gorunur(A, .20); XB, vb = g.gorunur(B_, .22)
            if va.mean() < .45: continue
            pol = np.vstack([XA, XB[::-1]]); nm = np.zeros((T.h, T.w), np.uint8); cv2.fillPoly(nm, [np.round(T._p(pol)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); nm = bula(nm.astype(f32)/255, .10*k)*mk; T.sur(nm, T.C*R(1.03, 1.03, 1.05)+R(.012, .012, .02), .8*tirnak); isp = [(XA[(u > .10) & (u < .34)]+(.16, .1), [.1, .5, .1], (.2, .2))]; P.ic(isp, .55*tirnak, R(.95, .95, .96), t+35, .08, .06)
            for X, _ in g.parcala(A, .2, 5): I2.append((X, [.30, .52, .62, .52, .30], (.3, .3)))
            for X, _ in g.parcala(B_, .22, 5): I2.append((X, [.15, .42, .15], (.2, .2)))
    if I2: P.ic(I2, .72*min(1., tirnak), R(.20, .155, .19), t+37, .10, .04)
    if on is not None: T.C[:] = eski*(1-yer[..., None])+T.C*yer[..., None]
    return mk

ALTIN_R = (np.array([0, .22, .45, .70, 1.]), ((.62, .44, .26, .10, .045), (.88, .73, .50, .23, .085), (.99, .93, .73, .40, .17)))      # askerlerin altın levhası (g_kral_*)
TUNC_R = (np.array([0, .20, .45, .70, 1.]), ((.56, .30, .16, .085, .05), (.80, .52, .33, .17, .08), (.95, .74, .54, .31, .15)))          # tunç
def boya_halka(P, g, no, rampa=ALTIN_R, desen=None, kontur=2., tarama=.6, sik=1.3, t=0, amb=.16, dif=.95, kenar=.42, atma=.5, golge=None, parlak=.35, esik=.40, renk_tar=R(.045, .075, .13), a_tar=.82, ao=1.):
    """bileğe geçen halkayı boyar. no: 0.. (El.ekler sırası). desen(P, X, Yk, F): X hedef pikselin bilekten uzaklığı (cm), Yk gölge, F açı (derece) -> çizim işi kendinde"""
    T, k = P.T, P.k; gm = g.kim == 6+no; y = golge_y(g, amb, dif, kenar, atma, ao)*gm; ys = _dolgu(y, gm, .25*g.k); C_ = cevre(g, T, gm, .6); mk = np.zeros((T.h, T.w), np.uint8); isk = birim(g.L[:2]); r_ = np.random.default_rng(t+9)
    for q in C_: cv2.fillPoly(mk, [np.round(T._p(q)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); P.ic([(np.vstack([q, q[:1]])[::2], kontur, (1, 1))], .96, t=t+1, p=.10)
    mk = mk.astype(f32)/255; d_ = lambda A, s_=.2: g.tuvale(T, _dolgu(A, gm, s_*g.k)); Y = np.clip(d_(ys)+.035*gurultu(T.h, T.w, 30, t+3)+.03*gurultu(T.h, T.w, 7, t+4), 0, 1); Y = np.clip(Y+golge*.7, 0, 1) if golge is not None else Y; C = np.dstack([np.interp(Y, rampa[0], c).astype(f32) for c in rampa[1]])
    n = np.dstack([d_(g.n[..., j]) for j in range(3)]); h_ = birim(V(*g.L)+V(0, 0, 1.2)); sp = np.clip(n @ h_.astype(f32), 0, 1)**26; C = C+(sp*parlak)[..., None]*R(.62, .88, 1.); T.sur(mk, np.clip(C, 0, 1)); L = []
    pr = g.E.ekler[no][0]; y0, y1 = pr[0][0], pr[-1][0]; adim = sik/g.o; bx, bz = g.E.o['bilek']; KM = g.E.KM
    def cember(yy_, f0=-179, f1=179, n_=90): f = np.radians(np.linspace(f0, f1, n_)); Yn = np.outer(np.sin(f)*bx, KM[:, 0])+np.outer(np.cos(f)*bz, KM[:, 2]); u = np.linalg.norm(Yn, axis=1, keepdims=True); return g.yuzey(np.tile(g.E.ky*yy_, (n_, 1)), Yn/u, max(bx, bz)*2.2)
    if tarama > 0:
        for yy_ in np.arange(y0+adim*.6, y1-adim*.3, adim):
            for X, _ in g.parcala(cember(yy_+r_.normal(0, .06)*adim), .16, 4):
                q = g.ornek(ys, X); q = q+(.5*golge[tuple(np.clip(np.round(T._p(X)).astype(int), 0, (T.w-1, T.h-1))[:, ::-1].T)] if golge is not None else 0); w = np.clip((q-esik)/.45, 0, 1)**.8*tarama; w = np.convolve(np.pad(w, 2, 'edge'), np.ones(5)/5, 'valid'); b = None
                for i_, z in enumerate(np.r_[w > .10*tarama, False]):
                    if z and b is None: b = i_
                    if not z and b is not None:
                        if i_-b >= 4: L.append((X[b:i_], w[b:i_], (.15, .15)))
                        b = None
        P.ic(L, a_tar, renk_tar, t+11, .10, .02)
    if desen is not None: desen(P, g, cember, mk, C_)
    for Q, a, c, n_ in g.konturlar([6+no]):
        i = np.nonzero(a > .06)[0]
        if len(i): P.ic([(np.vstack([Q, Q[:1]]), np.maximum(np.r_[a, a[:1]]*kontur*.62*np.r_[1+.35*(n_ @ -isk), 1], .03), (1, 1))], .95, t=t+21, p=.10)
    return mk
