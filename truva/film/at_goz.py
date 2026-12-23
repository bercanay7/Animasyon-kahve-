"""Atın yüzü ve gözleri. Göz çevresi ustanın çizgileri izlenerek yeniden boyandı: her yakınlıkta net, bebekler ve kapaklar oynar.
  from at_goz import at_yuz, at_gozler, SAG, SOL, BIZ
  K = levha('levha').ciz(kam); at_yuz(K, kam, bakis=SAG, kirp=0.)                       -> yerindeki başı (8x) ve gözleri çizer
  at_yuz(K, kam, bakis, kirp, x, y, sc, rot)                                             -> başı (mili ense) başka yere / dönerek koyar, gözler onunla gider
  at_gozler(K, kam, bakis, kirp, x, y, sc, rot)                                          -> yalnız gözler (l_at ya da l_at_bas zaten çizildiyse)
  bebek(bakis, goz='a', x, y, sc, rot)                                                   -> bebeğin ortası (dünya); gözün içine girerken kameranın hedefi. 'a' yakın (soldaki), 'b' uzak göz
bakis: (sağ+/sol-, aşağı+/yukarı-) -1..1; özgün levha = SAG. kirp: 0 açık, 1 kapalı (tek sayı ya da (yakın göz, uzak göz)). sasir: 0..1 göz büyür, kaş kalkar.
Yalnız bakmak için: python at_goz.py CIKTI.jpg"""
import numpy as np, cv2, math, json, os, functools
import motor as M
from motor import f32, kis
from at_firca import firca, egri
SAG, SOL, BIZ, ASAGI, YUKARI = (.6, .3), (-1., .15), (-.32, .12), (.1, 1.), (.2, -1.)
MIL = (1612., 2290.)      # l_at_bas'ın mili (ense)
YER = dict(a=(1640, 2322, 1762, 2408), b=(1782, 2342, 1842, 2410))      # iki göz yamasının dünya penceresi
MUR, KOYU, GRI, ORTA = (.105, .085, .098), (.20, .175, .19), (.46, .425, .445), (.63, .59, .61)
UST_A = np.array([(1671.5, 2351.5), (1677, 2348.6), (1684, 2351.6), (1692, 2355.2), (1700, 2357.4), (1708, 2360.2), (1715, 2364.4), (1721.4, 2371.4)]); ALT_A = np.array([(1671.5, 2352.5), (1672.6, 2361.5), (1677, 2368.6), (1683.6, 2374.4), (1692, 2377.8), (1701, 2379.2), (1711, 2377.4), (1721.4, 2371.4)])
UST_B = np.array([(1796, 2381), (1801, 2375.8), (1807.5, 2372.1), (1815, 2370.0), (1822.6, 2370.0), (1828.6, 2374)]); ALT_B = np.array([(1796, 2381), (1799.6, 2385.8), (1805.4, 2389.2), (1813.6, 2390.4), (1821.4, 2388), (1826.4, 2382.4), (1828.6, 2374)])
def _ay(P, n=40):      # eğriyi eşit sayıda noktaya örnekler
    Q = egri(P, .5); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; u = np.linspace(0, L[-1], n); return np.stack([np.interp(u, L, Q[:, 0]), np.interp(u, L, Q[:, 1])], 1)
UA, AA, UB, AB = map(_ay, (UST_A, ALT_A, UST_B, ALT_B))
@functools.lru_cache(None)
def _zemin(g): p = f'{M.KLASOR}/l_goz_{g}.png'; return cv2.imread(p).astype(f32)/255 if os.path.exists(p) else None
@functools.lru_cache(24)
def yama(g, bx, by, kp, sas, k):
    """tek göz yaması: k px/birim; döner BGR float (h,w,3)"""
    x0, y0, x1, y1 = YER[g]; w, h = int((x1-x0)*k), int((y1-y0)*k); Z = _zemin(g); C = cv2.resize(Z, (w, h), interpolation=cv2.INTER_CUBIC).copy(); p = lambda P: (np.asarray(P, np.float64)-(x0, y0))*k; n = [0]
    def bl(m, r):      # büyük bulanıklık küçük boyda
        sg_ = max(.3, r*k); q = int(sg_/2.5)
        if q < 2: return cv2.GaussianBlur(m, (0, 0), sg_)
        return cv2.resize(cv2.GaussianBlur(cv2.resize(m, (max(2, w//q), max(2, h//q)), interpolation=cv2.INTER_AREA), (0, 0), sg_/q), (w, h), interpolation=cv2.INTER_LINEAR)
    def c(P, w_, renk=MUR, a=.9, uc=(.2, .3), kuru=.10, yum=.32): n[0] += 1; firca(C, p(P), (np.array(w_, float) if np.ndim(w_) else w_)*k, renk, a, kuru, uc, n[0]*13, max(1., yum*k), .10, soluk=True, tane=max(1., k/8))
    def yik(P, w_, renk, a, r=1.6):      # yumuşak gri yıkama
        kat(golgelik(P, w_, (.15, .15), 3, .8, r, .05), renk, a)
    def golgelik(P, w_, uc, tohum, yum, r, titre=.10):      # yumuşak geniş iz: en çok 4 px/birimde hesaplanır
        kk = min(k, 4.); m = np.zeros((int((y1-y0)*kk), int((x1-x0)*kk), 1), f32); firca(m, (np.asarray(P, np.float64)-(x0, y0))*kk, (np.array(w_, float) if np.ndim(w_) else w_)*kk, (1.,), 1., 0, uc, tohum, max(1., yum*kk), titre); m = cv2.GaussianBlur(m[..., 0], (0, 0), max(.3, r*kk)); return m if m.shape == (h, w) else cv2.resize(m, (w, h), interpolation=cv2.INTER_CUBIC)
    def dol(P): m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(p(P)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(f32)/255
    def kat(m, renk, a=1.):      # yalnız dolu dikdörtgende karıştırır
        b = cv2.boundingRect((m > .003).astype(np.uint8))
        if not b[2]: return
        s_ = (slice(b[1], b[1]+b[3]), slice(b[0], b[0]+b[2])); q = C[s_]; m = np.clip(m[s_], 0, 1)[..., None]*f32(a); q *= 1-m; q += m*np.array(renk, f32)
    U, A = (UA, AA) if g == 'a' else (UB, AB); ac = 1+.20*sas; or_ = (U+A)/2
    if sas: U = U+(U-A)*.22*sas*np.sin(np.linspace(0, math.pi, len(U)))[:, None]
    asagi = max(0., by); u_ = kis(kp+.10*asagi); Uk = U+(A-U)*(u_*np.sin(np.linspace(0, math.pi, len(U)))[:, None]**.25)      # kapak iner; aşağı bakarken biraz iner
    if g == 'a':
        cx = 1696+np.interp(bx, [-1, 0, .6, 1], [-12.5, .4, 6., 11.5]); cy = 2363.2+(cx-1696)*.24+(by-.3)*(4.2 if by > .3 else 3.4); rx, ry = 9.4, 10.0
    else: cx = 1813.4+np.interp(bx, [-1, 0, .6, 1], [-9., -.6, 7.4, 9.]); cy = 2380-(cx-1813.4)*.06+(by-.3)*3.4; rx, ry = 6.7, 8.8
    # çukur: gözün oturduğu yumuşak gri
    if g == 'a': yik([(1664, 2353), (1682, 2347), (1704, 2353), (1724, 2363)], [6, 9, 12, 9], ORTA, .40, 3.); yik([(1672, 2366), (1684, 2379), (1702, 2384), (1720, 2377)], [3, 6, 7, 6], ORTA, .40, 2.6); yik([(1716, 2363), (1723, 2372), (1722, 2384)], [5, 7, 6], ORTA, .35, 3.)
    else: yik([(1795, 2374), (1808, 2367), (1822, 2366), (1832, 2370)], [5, 9, 9, 6], ORTA, .42, 2.2); yik([(1797, 2388), (1808, 2394), (1822, 2391)], [4, 6, 5], ORTA, .36, 2.)
    if u_ < .97:
        ak = dol(np.vstack([Uk, A[::-1]])); kat(ak, (.915, .895, .905)); ken = np.clip(bl(1-ak, 2.0)*1.5-.10, 0, 1)*ak; kat(ken, ORTA, .62)
        kat(golgelik([(cx+rx*.9, cy-9), (cx+rx*1.5, cy-1), (cx+rx*1.4, cy+8)] if g == 'a' else [(cx+rx, cy-6), (cx+rx*1.2, cy), (cx+rx, cy+6)], 9, (.1, .1), 1, 1., 2.2)*ak, ORTA, .38)      # iç köşe grileşir
        gl = golgelik(Uk+(0, 1.6), np.array([2.5, 5, 6.5, 6.5, 5, 2.5])*(1. if g == 'a' else .8), (.1, .1), 1, 1., 1.2); kat(gl*ak, GRI, .66)
        # akın içindeki gri kıvrım (özgünde var): bebeğin gerisinde durur
        lx = (cx-(17.5 if g == 'a' else 14.6)) if bx > -.35 else cx+(16.5 if g == 'a' else 12.6); tm = C.copy(); c([(lx+1.8, cy-11), (lx-.3, cy-1.6), (lx-.4, cy+9.4)], [1.6, 2.3, 1.8] if g == 'a' else [1.2, 1.9, 1.3], GRI, .52, (.25, .25), .04, .7); mm = ak[..., None]; C[:] = tm*(1-mm)+C*mm
        el_ = np.array([(cx+rx*math.cos(a), cy+ry*math.sin(a)*(1+.03*math.sin(3*a))) for a in np.linspace(0, 2*math.pi, 60)]); ir = bl(dol(el_), .42)*ak; kat(ir, (.150, .118, .134), .97); ic = bl(dol((el_-(cx, cy))*.60+(cx+.3, cy-.5)), 1.5)*ak; kat(ic, (.062, .05, .06), .85); hal = np.clip(bl(dol((el_-(cx, cy))*.90+(cx, cy)), .8)-bl(dol((el_-(cx, cy))*.70+(cx-1.4, cy-1.8)), 1.4), 0, 1)*ak; kat(hal, (.33, .285, .305), .42); kat(np.clip(gl, 0, 1)*ir, (.05, .04, .05), .80)
        hp = np.array([(-1.3, -.5), (-.1, -1.0), (1.2, -.5), (1.0, .5), (-.4, .7), (-1.3, .3)])*(1. if g == 'a' else .8)+(cx-3.1*(rx/9.4), cy-2.8); kat(bl(dol(_ay(np.vstack([hp, hp[:1]]), 24)), .30)*ak, (.86, .84, .85), .80)
    # alt kapak: ince
    if g == 'a':
        c(A[2:], [1.1, 1.7, 1.6, 1.3, 1.2, 1.5, 1.3], MUR, .90, (.12, .02), .05)
        if u_ < .9: c([(1683.6, 2373.6), (1691, 2375.6), (1700, 2375.4), (1709, 2374.4)], [.6, 1.3, 1.2, .7], KOYU, .62*(1-u_), (.2, .4), .05)
    else: c(A, [1.1, 1.6, 1.8, 1.7, 1.4, 1.0, .8], MUR, .88, (.08, .20), .05)
    # üst kapak: çizgi + inerken kapağın kendisi ve kıvrımı
    if u_ > .02:
        kapak = dol(np.vstack([U+(0, -.6), Uk[::-1]])); kat(kapak, (.79, .765, .775)); kat(golgelik(U*.45+Uk*.55, np.array([2, 7, 9, 7, 2])*u_, (.1, .1), 2, 1., 2.)*kapak, (.885, .865, .873), .8); kat(golgelik(Uk+(0, -1.2), [2, 3.6, 4.4, 3.6, 2], (.1, .1), 2, 1., 1.1)*kapak, GRI, .45)
        for q, a in ((.10, .70), (.34, .34), (.60, .18)):
            if q < u_-.05: P = U+(A-U)*(q*np.sin(np.linspace(0, math.pi, len(U)))[:, None]**.5); c(P[4:-5], [.5, 1.0, 1.0, .5], KOYU, a*min(1, u_*1.4), (.3, .4), .05)
    if g == 'a': c(Uk[1:], [1.5, 1.9, 2.3, 2.6, 2.6, 2.2, 1.7, 1.2], MUR, .95, (.05, .02), .05); c([(1680.5, 2349.7), (1676, 2348.3), (1672.4, 2349.6), (1671., 2354.2), (1672.4, 2361.6), (1676.4, 2367.6)], [1.4, 2.4, 3.1, 2.8, 1.8, 1.1], (.135, .11, .125), .93, (.14, .2), .05)
    else: c(Uk, [1.1, 2.0, 2.6, 2.7, 2.5, 1.8], MUR, .92, (.08, .06), .05)
    if u_ > .75:      # kapalı gözün kirpikleri
        a = (u_-.75)/.25
        for i in range(7, len(Uk)-6, 5 if g == 'a' else 7): q = Uk[i]; c([q, q+(-.6-.05*(20-i), 2.2), q+(-1.6-.10*(20-i), 4.)], [1.0, .9, .5], MUR, .62*a, (.05, .6), .05)
    # kaş ve kırışıklar: durağan, kapanınca hafif iner, şaşınca kalkar
    dy = 1.8*kp-4.5*sas
    if g == 'a':
        o = lambda P: [(x, y+dy*(.6 if x > 1700 else 1.)) for x, y in P]
        yik(o([(1696, 2350.5), (1707, 2356.4), (1717, 2359), (1726, 2358)]), [3, 7.5, 9, 5], KOYU, .62*(1-sas*.7), 1.5); yik(o([(1676, 2336), (1692, 2346), (1708, 2354), (1724, 2356), (1735, 2348)]), [4, 7, 9, 8, 4], GRI, .55, 1.6)
        c(o([(1672.6, 2333), (1680, 2338.6), (1688, 2344), (1698, 2349), (1707, 2354), (1717, 2356.4), (1727, 2354.8), (1733.6, 2348.6), (1738.6, 2340)]), [2.0, 2.8, 3.0, 3.8, 5.4, 5.6, 4.6, 3.4, 1.7], KOYU, .80, (.12, .12), .14, .7)
        c(o([(1699, 2351.4), (1708, 2356.6), (1717, 2358.8), (1727, 2356.6)]), [1.2, 2.8, 3.2, 1.6], MUR, .62, (.3, .35), .06, .8); c(o([(1676, 2335), (1688, 2343), (1700, 2348.6), (1709, 2353)]), [.8, 1.1, 1.2, .8], MUR, .42, (.3, .4), .05); c(o([(1719, 2356), (1728, 2353.4), (1735, 2345.6)]), [1.0, 1.6, .9], MUR, .55, (.3, .4), .05)
        c(o([(1657.6, 2336.4), (1664, 2342), (1673, 2345.6), (1686, 2347.2), (1697, 2350)]), [.9, 1.6, 2.0, 2.2, 1.2], GRI, .78, (.25, .35), .06, .5); c(o([(1653, 2345.4), (1662, 2347.8), (1671, 2350)]), [.6, 1.1, 1.3], GRI, .50, (.4, .1), .05)
        c([(1650.6, 2352.4), (1660, 2350.6), (1670.4, 2350.4)], [.7, 1.4, 1.7], KOYU, .66, (.45, .02), .05, .5); c([(1659.6, 2357.6), (1666, 2356.6), (1671.4, 2356)], [.6, 1.2, 1.4], KOYU, .62, (.4, .02), .05); c([(1661, 2363.6), (1668, 2361.8), (1672.6, 2361)], [.5, .8, .9], GRI, .50, (.5, .02), .05)
        c([(1734, 2356.4), (1739, 2356.8), (1742.4, 2355), (1745.6, 2347.6)], [1.1, 1.3, 1.1, .8], KOYU, .72, (.15, .4), .05); c([(1741, 2352), (1744.6, 2344.4), (1749.6, 2339.6)], [1.4, 1.9, 1.1], ORTA, .75, (.3, .4), .05)
        c([(1713, 2362.6), (1718.4, 2365.4), (1723.6, 2363)], [.8, 1.8, 1.2], GRI, .72, (.25, .35), .05)
        c([(1689, 2391), (1698, 2388.4), (1708, 2384.6), (1714, 2380.8), (1717.4, 2376.8)], [.5, .9, 1.4, 1.7, 1.4], KOYU, .80, (.45, .10), .05); c([(1690, 2397.4), (1698, 2396.6), (1704, 2394.2), (1707.6, 2391.6)], [.5, 1.0, 1.7, 1.4], KOYU, .80, (.5, .10), .05); c([(1719.6, 2378), (1719.4, 2385.6), (1717, 2392), (1713.4, 2397.6)], [.8, 1.3, 1.2, .6], GRI, .75, (.2, .4), .05)
    else:
        yik([(1801, 2361+dy*.5), (1812, 2357.6+dy*.6), (1823, 2359+dy*.6), (1832, 2365+dy*.4)], [3.6, 5.6, 6.4, 5.2], GRI, .74, 1.1); yik([(1822, 2360), (1829, 2363), (1835, 2370)], [4, 5, 3.4], KOYU, .42, 1.3); c([(1803, 2361.4+dy*.5), (1812, 2357.4+dy*.6), (1822, 2358.4+dy*.6), (1830, 2362.4+dy*.4)], [.7, 1.4, 1.7, 1.1], KOYU, .45, (.3, .3), .08, .5)
        c([(1791.6, 2372.6), (1798.4, 2367.2), (1808, 2364.8), (1818.6, 2365.4)], [1.3, 1.6, 1.4, .7], MUR, .82, (.10, .35), .05); c([(1801, 2355.4), (1796.4, 2361.6), (1793.8, 2368.6), (1791.4, 2375.4)], [.8, 1.8, 1.8, 1.0], KOYU, .82, (.3, .3), .05)
        c([(1828.4, 2373.6), (1832.4, 2375.6), (1836, 2378)], [1.6, 1.5, .8], KOYU, .80, (.02, .5), .05); c([(1790, 2354), (1788.6, 2362), (1789.6, 2371), (1792.6, 2382), (1797.6, 2391.6), (1804.6, 2398), (1814, 2401.4), (1822.6, 2402.6)], [.8, 1.6, 1.7, 1.7, 1.9, 2.0, 1.8, 1.2], MUR, .90, (.22, .18), .05)
        c([(1792.4, 2352), (1796.6, 2346.8), (1804, 2343.8)], [1.4, 1.6, .8], ORTA, .65, (.2, .5), .05); c([(1801.6, 2354.8), (1806.6, 2349.6), (1812.6, 2347)], [1.1, 1.3, .7], ORTA, .60, (.2, .5), .05)
    return np.clip(C, 0, 1)
@functools.lru_cache(8)
def _pay(g, w, h, k):      # yamanın yumuşak kenarı
    x0, y0, x1, y1 = YER[g]; yy, xx = np.mgrid[0:h, 0:w].astype(f32)/k; d = np.minimum(np.minimum(xx, x1-x0-xx), np.minimum(yy, y1-y0-yy)); a = np.clip((d-.6)/4.5, 0, 1); a = a*a*(3-2*a)
    if g == 'b': u = xx+x0; v = yy+y0; kn = np.interp(v[:, 0], KEN_B[:, 1], KEN_B[:, 0])[:, None]; a = a*np.clip((kn-u)/.9+.5, 0, 1)      # uzak gözde yama atın dış kenarını aşmaz
    return a.astype(f32)
KEN_B = np.array([(1833.6, 2342), (1832.4, 2352), (1833.4, 2358), (1837.6, 2363), (1839.4, 2369), (1838, 2376), (1834, 2382), (1830, 2390), (1826.6, 2397), (1824, 2404), (1822.6, 2411)], f32)
def bebek(bakis=SAG, goz='a', x=None, y=None, sc=1., rot=0.):
    bx, by = bakis
    if goz == 'a': cx = 1696+float(np.interp(bx, [-1, 0, .6, 1], [-12.5, .4, 6., 11.5])); cy = 2363.2+(cx-1696)*.24+(by-.3)*(4.2 if by > .3 else 3.4)
    else: cx = 1813.4+float(np.interp(bx, [-1, 0, .6, 1], [-9., -.6, 7.4, 9.])); cy = 2380-(cx-1813.4)*.06+(by-.3)*3.4
    x = MIL[0] if x is None else x; y = MIL[1] if y is None else y; c, s = math.cos(rot)*sc, math.sin(rot)*sc; dx, dy = cx-MIL[0], cy-MIL[1]; return x+c*dx-s*dy, y+s*dx+c*dy
def at_gozler(K, kam, bakis=SAG, kirp=0., x=None, y=None, sc=1., rot=0., sasir=0., a=1.):
    F, E = K; X, Y, z = kam; zs = z*M.S; g_ = zs*sc; x = MIL[0] if x is None else x; y = MIL[1] if y is None else y; k = float(min(16., max(1.5, 2**(math.ceil(math.log2(max(g_, .1))*3-.01)/3))));      # ölçek basamaklı: zoomda yama yeniden kullanılır
    kp = kirp if np.ndim(kirp) else (kirp, kirp); c, s = math.cos(rot)*g_/k, math.sin(rot)*g_/k
    for g, kq in zip('ab', kp):
        x0, y0, x1, y1 = YER[g]; m = np.array([[c, -s, 0], [s, c, 0]], np.float64); m[:, 2] = np.array(((x-X)*zs+M.W/2, (y-Y)*zs+M.H/2))-m[:, :2] @ ((MIL[0]-x0)*k, (MIL[1]-y0)*k); w, h = int((x1-x0)*k), int((y1-y0)*k); C = m[:, :2] @ np.array([[0, w, 0, w], [0, 0, h, h]], np.float64)+m[:, 2:]; a0, b0, a1, b1 = max(0, int(C[0].min())-1), max(0, int(C[1].min())-1), min(M.W, int(C[0].max())+2), min(M.H, int(C[1].max())+2)
        if a1-a0 < 2 or b1-b0 < 2: continue
        q = yama(g, round(float(bakis[0]), 3), round(float(bakis[1]), 3), round(float(kq), 3), round(float(sasir), 2), k); al = _pay(g, w, h, k); m[:, 2] -= (a0, b0); r = cv2.warpAffine(np.dstack([q*al[..., None], al]), m, (a1-a0, b1-b0), flags=cv2.INTER_AREA if g_/k < .7 else cv2.INTER_LINEAR)*a; f = F[b0:b1, a0:a1]; f *= 1-r[..., 3:]; f += r[..., :3]; e = E[b0:b1, a0:a1]; L = cv2.GaussianBlur(r[..., :3].mean(2), (0, 0), 1.2); nx, ny = cv2.Sobel(L, cv2.CV_32F, 1, 0)*.55, cv2.Sobel(L, cv2.CV_32F, 0, 1)*.55; e *= 1-r[..., 3:]; e += r[..., 3:]*np.dstack([np.zeros_like(nx), np.clip(.5+nx, 0, 1), np.clip(.5+ny, 0, 1)])
    return K
def at_yuz(K, kam, bakis=SAG, kirp=0., x=None, y=None, sc=1., rot=0., sasir=0., a=1., golge=0.):
    """başı (l_at_bas, 8x) ve gözleri çizer. x,y verilmezse levhadaki yerinde."""
    M.koy(K, 'l_at_bas', x, y, kam, sc, rot, a=a, golge=golge); return at_gozler(K, kam, bakis, kirp, x, y, sc, rot, sasir, a)
if __name__ == '__main__':
    import sys
    T = []
    for ad, b, kp in (('saga (ozgun)', SAG, 0), ('sola', SOL, 0), ('bize', BIZ, 0), ('yari kapali', SAG, .5), ('kapali', SAG, 1.)):
        K = M.levha('levha').ciz((1742, 2368, 5.2)); at_yuz(K, (1742, 2368, 5.2), b, kp); q = M.bitir(K[0], 0, 0); cv2.putText(q, ad, (30, 1040), 0, 1.4, (40, 30, 200), 3); T.append(cv2.resize(q, (960, 540), interpolation=cv2.INTER_AREA))
    T.append(np.zeros_like(T[0])); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i+2]) for i in (0, 2, 4)]), [1, 92])
