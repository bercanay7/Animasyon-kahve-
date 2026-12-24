"""Altın masalın denizi: eski gravürlerin dalgası gibi (van de Velde, Hollar) koşut akan çizgiler ve kıvrım kıvrım köpük. Hepsi çizilir, kaynak yok.
Sıra (t) çizginin akış yönüdür: önce çukur, sonra sırt, en son köpük; masal.akis() aynı haritayla suyu yürütür."""
from masal_arac import *
from scipy.ndimage import gaussian_filter1d
def lob(tv, x, y, r, yon, t, w=2.6, tohum=0, acik=.60, ic=True):
    """köpük kıvrımı: arkasını örten yumru, dışa bakan kalın kenar, gölge yanında kenarla koşut kısa tarama"""
    r_ = np.random.default_rng(tohum); f = r_.uniform(0, 6.28, 3); N = lambda u: 1+.09*np.sin(2*u+f[0])+.07*np.sin(3*u+f[1])+.03*np.sin(6*u+f[2]); u = np.linspace(0, 2*np.pi, 44); C = lambda a, k: np.stack([x+np.cos(a)*r*N(a)*k, y+np.sin(a)*r*N(a)*k], 1); tv.sil(C(u, 1.))
    s = r_.choice((-1, 1)); a = np.linspace(yon-s*np.pi*acik, yon+s*np.pi*acik, 40); P = C(a, 1.); q = np.linspace(0, 1, 26); g = a[-1]+s*q*2.4; P2 = np.stack([x+np.cos(g)*r*N(g)*(1-.62*q), y+np.sin(g)*r*N(g)*(1-.62*q)], 1); tv.cizgi(np.vstack([P, P2[1:]]) if r > 11 and r_.random() < .6 else P, w*(.7+.5*min(1.6, r/26)), (t, t+.025), uc=(.12, .12), pay=.3)
    if ic and r > 8:
        n = int(min(9, 2+r/6))
        for j in range(n): k = .86-.072*j*(26/max(r, 20)); b0, b1 = yon+s*np.pi*(.12+.05*j+r_.uniform(0, .05)), yon+s*np.pi*(acik-.02*j-r_.uniform(0, .06)); tv.cizgi(C(np.linspace(b0, b1, 18), k), w*.46, (t+.01, t+.035), uc=(.1, .1), pay=.4)
def kopuk(tv, E, r0, t0, t1, tohum=0, w=2.6, dis=-1, sira=3, yogun=1., bicim=None):
    """E eğrisi boyunca köpük kümeleri, arkadan öne. dis: eğrinin dışı (-1 sol, +1 sağ normal). bicim(u)->0..1 iri/ufak"""
    r_ = np.random.default_rng(tohum); E = ornekle(E, 4.); d = np.gradient(E, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); nr = np.stack([d[:, 1], -d[:, 0]], 1)*(-dis); L = len(E)*4.; bicim = bicim or (lambda u: np.sin(np.pi*min(1, u*.85+.12))); T = []
    for k in range(sira):
        s = r_.uniform(0, r0*.5)
        while s < L-4:
            i = min(len(E)-1, int(s/4)); u = i/len(E); r = r0*(.35+.85*bicim(u))*r_.choice((.45, .62, .85, 1.1, 1.45), p=(.2, .25, .25, .2, .1))*(1-.12*k); of = r0*(.85-.75*k)*(.4+.7*bicim(u))+r_.normal(0, r0*.20); p = E[i]+nr[i]*of; T.append((k, u+r_.normal(0, .04), p, r, math.atan2(nr[i][1], nr[i][0])+r_.normal(0, .55), t0+(t1-t0)*u)); s += r*r_.uniform(.8, 1.35)/yogun
    for k, _, p, r, a, t in sorted(T, key=lambda q: (q[0], q[1])): lob(tv, p[0], p[1], r, a, t, w, int(r_.integers(1e9)))
def kivrim(tv, p, yon, boy, don=1, w=2.6, n=4, ara=None, t=(.8, .95), siki=1.5, on=.25, ort=True, tohum=0):
    """sarmal biten su parmağı: n koşut iplik yan yana çıkar, uçta içe sarılır (köpük yerine). don: +1 saat yönü; siki: sarılma; on: baştaki hafif eğim"""
    r_ = np.random.default_rng(tohum); ara = ara or boy*.050; s = np.linspace(0, 1, max(26, int(boy/2.6))); nr = np.array([-math.sin(yon), math.cos(yon)])*don; E = []
    for j in range(n):
        b = boy*(1-.13*j); h = yon+don*(on*s-siki*np.log((1.055-s)/1.055)*(1+.05*j)); d = np.stack([np.cos(h), np.sin(h)], 1)*b/len(s); P = np.asarray(p, float)+nr*ara*j*1.25+np.vstack([[0, 0], np.cumsum(d, 0)[:-1]]); E.append(P)
    if ort: m = int(len(E[0])*.80); tv.sil(np.vstack([E[0][:m], E[-1][:int(len(E[-1])*.62)][::-1]]))
    for j, P in enumerate(E): tv.cizgi(P, w*(1.12-.62*j/max(1, n-1)*.9)*np.linspace(1, .55, 12), (t[0], t[1]), uc=(.25, .5), pay=.18)
    return E[0]
def yele(tv, E, n, boy, t, tohum=0, w=2.4, don=-1, aci=0., sac=.35, dis=1, bicim=None, siki=(1.1, 1.9), ip=(3, 5), ort=True):
    """E boyunca dizilen su parmakları (yele). aci: teğetten sapma; dis: +1 sağ normal yanı"""
    r_ = np.random.default_rng(tohum); E = ornekle(E, 3.); d = np.gradient(E, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); bicim = bicim or (lambda u: 1.)
    for i in range(n):
        u = np.clip((i+.5+r_.normal(0, .25))/n, 0, 1); q = min(len(E)-1, int(u*len(E))); a = math.atan2(d[q][1], d[q][0])+aci*dis+r_.normal(0, sac); b = boy*bicim(u)*r_.choice((.55, .75, 1., 1.3), p=(.25, .3, .3, .15)); tt = t[0]+(t[1]-t[0])*u*.6; kivrim(tv, E[q], a, b, don if r_.random() < .88 else -don, w*(.6+.4*min(1.5, b/boy)), int(r_.integers(*ip)), None, (tt, tt+(t[1]-t[0])*.4), r_.uniform(*siki), r_.uniform(.0, .5), ort, int(r_.integers(1e9)))
def serpinti(tv, E, n, uzak, t0, t1, tohum=0, dis=-1, w=(1.6, 4.2), yel=(0, 0)):
    """sırttan kopan damlalar"""
    r_ = np.random.default_rng(tohum); E = ornekle(E, 4.); d = np.gradient(E, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); nr = np.stack([d[:, 1], -d[:, 0]], 1)*(-dis)
    for _ in range(n): i = int(r_.uniform(0, len(E)-1)); q = r_.exponential(.45)*uzak; p = E[i]+nr[i]*q+np.asarray(yel)*q/uzak+r_.normal(0, 7, 2); b = r_.uniform(*w)*(1-.5*min(1, q/uzak/1.5)); y = nr[i]*b*r_.uniform(.4, 1.5)+np.asarray(yel)*.02; tv.cizgi([p, p+y*.5, p+y], b, (t0+(t1-t0)*r_.random(), t1), uc=(.7, .4))
def demet(tv, A, B, n, tohum=0, w=(1.1, 2.4), t=(0, .8), us=1., bas=(0, .25), son=(.75, 1.), kopar=.25, gol=None, a=1., ara=None):
    """iki eğri arasında akan koşut çizgiler; ara: ortadan geçen üçüncü eğri. gol(u,s)->kalınlık çarpanı (ışık)"""
    r_ = np.random.default_rng(tohum); O = lambda P: ornekle(P, np.hypot(*np.diff(np.asarray(P, float), axis=0).T).sum()/299.)[:300]; A, B = O(A), O(B); m = min(len(A), len(B)); K = None if ara is None else O(ara); m = m if K is None else min(m, len(K)); A, B = A[:m], B[:m]; u = np.linspace(0, 1, m)
    for i in range(n):
        s = min(1, max(0, (i+.5+r_.normal(0, .16))/n))**us; P = A*(1-s)+B*s if K is None else A*(1-s)*(1-2*s)+4*K[:m]*s*(1-s)+B*s*(2*s-1); u0, u1 = r_.uniform(*bas), r_.uniform(*son); par = [(u0, u1)]
        if r_.random() < kopar: c = r_.uniform(u0+.2*(u1-u0), u1-.2*(u1-u0)); g = r_.uniform(.008, .035); par = [(u0, c-g), (c+g, u1)]
        k0 = r_.uniform(*w)
        for a0, a1 in par:
            j = (u >= a0) & (u <= a1)
            if j.sum() < 4: continue
            k = np.full(j.sum(), k0) if gol is None else k0*np.array([gol(q, s) for q in u[j]]); tv.cizgi(P[j], k, (t[0]+(t[1]-t[0])*a0, t[0]+(t[1]-t[0])*a1), uc=(.1, .1), pay=.2, titre=.5, tohum=int(r_.integers(1e9)), a=a)
def tepe(tv, X, Y, derin, n, tohum=0, w=(1.0, 2.2), t=(0, .8), kalin=3., yum=26., alt=None, yan=1., kopar=.5, dolu=1.):
    """deniz tepesi: X,Y sırt çizgisi; altındaki çizgiler aşağı indikçe yumuşar. Arkasını örter. yan: hangi yüzü gölgeli (+1 sağ yamaç)"""
    r_ = np.random.default_rng(tohum); X = np.asarray(X, float); Y = np.asarray(Y, float); alt = np.full(len(X), Y.max()+derin) if alt is None else alt; tv.sil(np.vstack([np.stack([X, Y], 1), [(X[-1], alt.max()+20), (X[0], alt.max()+20)]])); tv.dolu(np.vstack([np.stack([X, Y], 1), [(X[-1], tv.boy+50), (X[0], tv.boy+50)]])); dx = X[1]-X[0]; eg = np.gradient(gaussian_filter1d(Y, 6), dx); u = (X-X[0])/(X[-1]-X[0]); T = lambda v: t[0]+(t[1]-t[0])*v
    for i in range(n):
        s = (i+.6)/n; Yi = gaussian_filter1d(Y, yum*(.25+2.2*s)/dx*2, mode='nearest')*(1-s**1.3)+(Y.mean()*.35+gaussian_filter1d(Y, 120/dx, mode='nearest')*.65)*s**1.3+derin*s**1.15; x = 0.
        while x < 1:
            L = r_.uniform(.05, .34)*(1.1-.35*s); b = x+L; j = (u >= x) & (u <= b); x = b+(r_.uniform(.006, .05) if r_.random() < kopar else .004)
            if j.sum() < 5: continue
            g = np.clip(.55+1.5*yan*eg[j]*(1-s*.5), .18, 1.7)
            if g.mean() < .32 and r_.random() < .55: continue
            tv.cizgi(np.stack([X[j], Yi[j]], 1), r_.uniform(*w)*g*(1-.25*s), (T(u[j][0]), T(u[j][-1])), uc=(.08, .08), pay=.25, titre=.5, tohum=int(r_.integers(1e9)))
    tv.cizgi(np.stack([X, Y], 1), kalin*np.clip(.62+.9*yan*eg, .4, 1.35), (T(0), T(1)), uc=(.3, .3), titre=.4)
def sirt(X, T, y0=0., dalga=(5, 90), tohum=0):
    """T: [(x, yükseklik, sol genişlik, sağ genişlik)] sivri uçlu, bir yana yatık tepeler"""
    r_ = np.random.default_rng(tohum); Y = np.zeros(len(X))
    for x, h, a, b in T: d = X-x; q = np.where(d < 0, np.exp(-np.abs(d/a)**1.25), np.exp(-np.abs(d/b)**1.25)); Y = np.maximum(Y, h*q)*.75+.25*(Y+h*q)
    return y0-Y+dalga[0]*np.sin(X*2*np.pi/dalga[1]+r_.uniform(0, 6))*.6+dalga[0]*np.sin(X*2*np.pi/dalga[1]/2.7+r_.uniform(0, 6))
def dev(k=1.5):
    """dev dalga: sağdan yükselir, tepesi gemilerin üstüne kıvrılır. 2400 x 1240 birim"""
    tv = Tuval(2400, 1240, k); K = lambda P: np.array(P, float)+(20, 60)
    A = egri(K([(-60, 900), (260, 905), (560, 898), (860, 846), (1130, 738), (1330, 588), (1462, 410), (1512, 282), (1500, 196), (1440, 158), (1366, 172), (1306, 222), (1262, 300)]), 300)        # içte: çukurun kıyısı ve kovanın içi
    B = egri(K([(-60, 1190), (400, 1180), (840, 1150), (1210, 1052), (1480, 885), (1670, 675), (1762, 450), (1742, 236), (1642, 82), (1490, 4), (1326, 16), (1190, 104), (1110, 240)]), 300)         # dışta: dalganın sırtı ve dudağın üstü
    G = egri(K([(1520, 8), (1660, 56), (1800, 150), (1960, 262), (2140, 356), (2420, 420)]), 200); Z = egri(K([(1000, 1190), (1400, 1120), (1720, 1060), (2040, 1060), (2420, 1100)]), 200)
    demet(tv, G, Z, 74, 5, (1.0, 2.5), (.30, .92), .82, (0, .22), (.55, 1.), .5, lambda u, s: .30+1.15*abs(math.sin(2.2+u*3.1+s*2.4))**1.6)          # arka yamaç
    tv.dolu(np.vstack([A, B[::-1]])); tv.dolu(np.vstack([G, [(2420, 1240), (1000, 1240)], B[60:240]])); tv.dolu([(-60, 960), (900, 900), (1300, 700), (1300, 1240), (-60, 1240)]); tv.sil(np.vstack([A, [(1100, -20), (-20, -20), (-20, 900)]])); tv.sil(np.vstack([A, B[::-1]])); demet(tv, A, B, 62, 1, (1.0, 2.3), (.0, .86), .95, (0, .30), (.95, 1.), .30, lambda u, s: max(.34+1.25*abs(math.sin(.5+u*2.7-s*3.4))**1.4, 1.05*float(sg(u, .78, .93))))
    tv.cizgi(A, np.linspace(1.4, 4.4, 60), (0., .84), uc=(.2, .5)); tv.cizgi(B[60:], np.r_[np.linspace(1.0, 4.2, 40), np.full(20, 4.2)], (.2, .84), uc=(.2, 1.)); tv.cizgi(G, np.linspace(4.2, 1.6, 40), (.74, .92), uc=(1, .3))
    ust = B[196:296]; yele(tv, ust, 17, 104, (.82, .96), 4, 2.7, -1, .50, .20, 1, lambda u: .45+.75*u, (1.0, 1.7), (3, 5)); r_ = np.random.default_rng(8); uc = np.linspace(K([(1112, 238)])[0], K([(1266, 292)])[0], 9)
    for j, bo, sk, dn in ((8, 120, 1.5, -1), (6, 235, 1.35, -1), (7, 150, 1.8, -1), (4, 165, 1.9, -1), (5, 290, 1.2, -1), (2, 190, 1.7, -1), (3, 330, 1.25, -1), (1, 250, 1.45, -1), (0, 170, 1.6, 1)): kivrim(tv, uc[j]-(0, 34), math.radians(120+(4-j)*3.5+(24 if dn > 0 else 0)), bo, dn, 3.2, 5, 9., (.86+.01*j, .98), sk, .32, True, j)
    serpinti(tv, np.vstack([ust, uc]), 170, 120, .93, 1., 6, 1, yel=(-110, 60)); return tv
def on(k=1.5, en=2400):
    """öndeki kabarma: gemilerin karnını örter. 2400 x 560 birim"""
    tv = Tuval(en, 560, k); X = np.arange(0, en+1, 5.)
    S = [(sirt(X, [(260, 120, 210, 110), (900, 150, 260, 120), (1560, 110, 220, 130), (2200, 140, 240, 110)], 235, (4, 150), 1), 230, 26, 2.8), (sirt(X, [(-40, 120, 200, 160), (560, 160, 280, 130), (1240, 130, 260, 150), (1900, 175, 300, 120), (2440, 110, 200, 100)], 350, (5, 190), 2), 260, 30, 3.4)]
    for i, (Y, d, n, kal) in enumerate(S): kabar(tv, X, Y, d, n, kal, 10+i, 58 if i else 44)
    return tv
def kabar(tv, X, Y, d, n, kal, tohum, boy, t=(0, 1), pay=22, yan=1):
    """bir sıra dalga + tepelerinde sola kırılan parmaklar"""
    tepe(tv, X, Y, d, n, tohum, (1.1, 2.5), (t[0], t[0]+(t[1]-t[0])*.86), kal, 30., yan=yan); m = (Y[1:-1] < Y[:-2]) & (Y[1:-1] < Y[2:]) & (Y[1:-1] < np.percentile(Y, 24)); en = X[-1]-X[0]
    for j in np.where(m)[0]+1:
        E = np.stack([X[max(0, j-pay):j+int(pay*1.2)], Y[max(0, j-pay):j+int(pay*1.2)]], 1)[::-1]; u = (X[j]-X[0])/en; yele(tv, E, max(5, int(len(E)/5.5)), boy, (t[0]+(t[1]-t[0])*(.84+.10*u), t[0]+(t[1]-t[0])*(.92+.08*u)), tohum*7+int(j), kal*.78, -1, .42, .22, 1, lambda v: .45+.75*math.sin(math.pi*min(1, max(0, v*.8+.1))), (1.1, 1.8), (2, 4)); serpinti(tv, E, 22, boy*1.3, .93, 1., tohum+int(j), 1, (1.3, 3.2), (-24, 0))
def orta(k=1.5, en=2500):
    """gemilerin arasındaki deniz: dört sıra. 2500 x 520 birim"""
    tv = Tuval(en, 520, k); X = np.arange(0, en+1, 5.)
    for i, (y0, h, d, n, kal, b) in enumerate(((70, 34, 90, 12, 1.8, 22), (120, 58, 110, 14, 2.1, 28), (185, 78, 130, 16, 2.4, 34), (270, 96, 190, 22, 2.8, 42))):
        r = np.random.default_rng(60+i); x = r.uniform(-60, 120); T = []
        while x < en+100: T.append((x, h*r.uniform(.45, 1.1), r.uniform(1.6, 2.6)*h, r.uniform(.9, 1.5)*h)); x += h*r.uniform(3.4, 6.2)
        kabar(tv, X, sirt(X, T, y0+h*.6, (h*.05, h*2.2), i), d, n, kal, 70+i, b, (i*.10, .62+i*.12), 14)
    return tv

if __name__ == '__main__':
    import time, sys
    for ad, f in (('dev', dev), ('on', on), ('orta', orta)):
        t = time.time(); tv = f(1.5); a = tv.al(); print(a.shape, time.time()-t); bak(a, MASAL+f'dalga_{ad}.jpg', en=1800)

