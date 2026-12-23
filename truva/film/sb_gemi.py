"""s_gemi (yelkeni toplu, 170r limanındaki gemi gibi) ve s_gemi_yelken (yelken açmış). Baskıdaki gemi çerçevede kesik; aynı parçalarla (kıvrık kıç, kiremitli kamara, çanaklık, ip merdiven, çapa) tamamı çizildi.
Birim = baskı pikseli. Gemi sağa bakar; mil su çizgisinin ortası."""
import sys, numpy as np, cv2
from sb_tuval import Tuval, f32
from sb_parca import parca_yap, mor
from motor import egri
lp = lambda a, b, u: np.asarray(a, f32)*(1-u)+np.asarray(b, f32)*u
def gemi(ad, yelken):
    T = Tuval(boy=(372, 420)); T.r = np.random.default_rng(21); B = []; r = T.r
    def b(n, s, P, **k): B.append(dict(ad=n, sinif=s, cokgen=[[float(x), float(y)] for x, y in P], figur='s_gemi', **k))
    def ip(n, P, w=1.5, **k): Q = egri(P, 24) if len(P) > 2 else np.asarray(P, f32); d = np.gradient(Q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); q = np.stack([-d[:, 1], d[:, 0]], 1)*w/2; b(n, 'altin', np.vstack([Q+q, (Q-q)[::-1]]), kati=True, **k)
    ust = egri([(26, 262), (66, 277), (130, 289), (200, 290), (262, 278), (308, 250)], 120); alt = egri([(26, 262), (31, 300), (50, 338), (92, 366), (150, 376), (216, 371), (264, 348), (294, 306), (308, 250)], 160); a_ = alt[np.linspace(0, len(alt)-1, 120).astype(int)]
    ark = []                                               # direk ve iplerin arkada kalanı önce
    def merdiven(p0, p1, q0, q1, n, ad_):                  # çarmık: iki halat, basamaklar
        for i in range(n): u = (i+.7)/n; ip(f'{ad_}b{i}', [lp(p0, p1, u), lp(q0, q1, u)+(0, float(r.uniform(-.5, .5)))], 1.05, ton=[.74, .76, .78])
        ip(f'{ad_}a', [p0, lp(p0, p1, .5)+(1.2, 0), p1], 1.7); ip(f'{ad_}c', [q0, lp(q0, q1, .5)-(1.2, 0), q1], 1.7)
    merdiven((142, 88), (100, 286), (146, 88), (124, 289), 17, 'm1'); merdiven((160, 88), (204, 291), (156, 88), (180, 291), 17, 'm2'); merdiven((226, 124), (208, 290), (229, 124), (222, 289), 13, 'm3'); merdiven((240, 124), (266, 278), (237, 124), (252, 281), 13, 'm4'); ip('ist1', [(150, 58), (196, 84), (232, 106)], 1.4); ip('ist2', [(238, 100), (290, 170), (346, 206)], 1.4); ip('ist3', [(148, 64), (90, 130), (40, 196)], 1.4)
    # bayraklar
    def flama(x, y, L, h, s, n): P1 = egri([(x, y), (x-L*.35, y-h*.42), (x-L*.7, y+h*.20), (x-L, y-h*.25)], 40); P2 = egri([(x, y+h), (x-L*.35, y+h*.62), (x-L*.66, y+h*1.10), (x-L*.92, y+h*.92)], 40); u = [(x-L*.72, y+h*.42)]; b(n, s, np.vstack([P1, u, P2[::-1]])); T.sil(np.vstack([P1, u, P2[::-1]]), .1); T.cizgi(P1, 1.9, (.8, .7), duz=True); T.cizgi(P2, 1.9, (.8, .7), duz=True); T.cizgi([P1[-1], u[0], P2[-1]], 1.7, (.8, .8), duz=True); [T.cizgi(P1[4:28]*(1-v)+P2[4:28]*v, 1., (.3, .1), duz=True) for v in (.34, .66)]
    flama(152, 14, 66, 15, 'bordo', 'flama1'); flama(233, 70, 44, 11, 'lacivert', 'flama2')
    # direkler
    def direk(x, y0, y1, w0, w1, n, eg=0.): P = [(x-w0/2+eg, y0), (x+w0/2+eg, y0), (x+w1/2, y1), (x-w1/2, y1)]; b(n, 'altin', P, ton=[.80, .82, .86]); T.sil(P, .1); T.cizgi([P[3], P[0]], 1.9, (1, .8)); T.cizgi([P[2], P[1]], 2.5, (1, .8)); [T.cizgi([(x-w1*.2, y), (x+w1*.45, y+1.4)], 1.1, (.4, .3)) for y in np.arange(y0+6, y1, 7.)]
    direk(151, 12, 292, 4., 8.4, 'direk1'); direk(233, 68, 286, 3.6, 7., 'direk2')
    # çanaklık + mızraklar
    def canak(x, y, w, h, n):
        for a in (-.62, -.36, -.12, .14, .40, .64): p0 = (x+a*w*.55, y+1); p1 = (x+a*w*1.15, y-h*(.95+.25*np.cos(a*7))); ip(f'{n}m{a}', [p0, p1], 1.9)
        P = [(x-w/2, y), (x+w/2, y), (x+w*.33, y+h), (x-w*.33, y+h)]; T.sil(P, .1); b(n, 'altin', P); T.cizgi([P[0], (x, y+2.6), P[1]], 2.4, (1, 1)); T.cizgi([P[0], P[3]], 2., (1, 1)); T.cizgi([P[1], P[2]], 2.4, (1, 1)); T.cizgi([P[3], (x, y+h+2), P[2]], 2.2, (1, 1)); T.cizgi([(x-w*.45, y+h*.42), (x, y+h*.52), (x+w*.45, y+h*.42)], 1.3, (.8, .8))
        for v in (-.55, -.2, .18, .52): T.cizgi([(x+v*w*.48, y+2), (x+v*w*.34, y+h)], 1.2, (.8, .8))
    canak(151, 66, 38, 23, 'canak1'); canak(233, 106, 28, 18, 'canak2')
    # tekne
    b('tekne', 'cati', np.vstack([ust, alt[::-1]])); T.sil(np.vstack([ust, alt[::-1]]), .1); T.cizgi(alt, 3.2, (1, 1), pur=.14, duz=True); T.cizgi(ust, 3., (1, 1), pur=.14, duz=True)
    for v, k_ in ((.10, 1.5), (.22, 2.6), (.30, 1.4), (.44, 2.6), (.54, 1.4), (.68, 2.4), (.80, 1.4), (.90, 1.3)): q = ust*(1-v)+a_*v; T.cizgi(q[2:-2], k_, (.7, .7), pur=.12, duz=True)
    for i in range(11):                                    # tahta ekleri
        v = float(r.choice([.16, .26, .37, .49, .61, .74, .85])); j = int(r.integers(8, 112)); p, q = ust[j]*(1-v+.05)+a_[j]*(v-.05), ust[j]*(1-v-.05)+a_[j]*(v+.05); T.cizgi([p, q], 1., (.8, .8))
    T.tarama([(30, 276), (44, 318), (80, 352), (140, 369)], [(38, 274), (54, 312), (92, 342), (146, 356)], 5, (1., 1.6), .4, (0, .15, .7, 1)); T.tarama([(300, 270), (284, 308), (250, 346), (206, 364)], [(292, 272), (274, 306), (240, 338), (200, 352)], 5, (1., 1.6), .4, (0, .15, .7, 1))
    # baş ve kıç kasarası
    K = [(20, 262), (18, 224), (96, 240), (98, 284), (66, 278)]; T.sil(K, .1); b('kic', 'altin', K, ton=[.86, .88, .92]); T.cizgi([K[0], K[1]], 2.6, (1, 1)); T.cizgi([K[1], K[2]], 2.8, (1, 1)); T.cizgi([K[2], K[3]], 2.4, (1, 1)); T.cizgi([(20, 236), (96, 251)], 1.6, (1, 1)); [T.cizgi([(x, 238+(x-20)*.197), (x+.6, 262+(x-20)*.27)], 1.7, (.9, .9)) for x in np.arange(27, 95, 8.4)]
    O = [(258, 282), (257, 240), (330, 214), (328, 236), (308, 252)]; T.sil(O, .1); b('bas', 'altin', O, ton=[.86, .88, .92]); T.cizgi([O[0], O[1]], 2.4, (1, 1)); T.cizgi([O[1], O[2]], 2.8, (1, 1)); T.cizgi([O[2], O[3], O[4]], 2.6, (1, 1), duz=True); T.cizgi([(258, 252), (329, 226)], 1.6, (1, 1)); [T.cizgi([(x, 251-(x-258)*.36), (x, 279-(x-258)*.52)], 1.7, (.9, .9)) for x in np.arange(265, 318, 8.2)]
    b('civadra', 'altin', [(318, 224), (322, 218), (354, 200), (355, 204)], ton=[.8, .82, .86]); T.cizgi([(320, 219), (354, 200)], 1.8, (.8, .6)); T.cizgi([(320, 225), (355, 204)], 2.2, (.8, .6))
    # kamara (kiremit damlı küçük ev) + ateş sepeti
    D = [(36, 198), (84, 206), (84, 238), (36, 228)]; T.sil(D, .1); b('kamara', 'tas', D); T.cizgi(D+[D[0]], 2.1, (1, 1), duz=True); [b(f'pen{i}', 'kara', [(x, 209+i*1.4), (x+6, 210+i*1.4), (x+6, 221+i*1.4), (x, 220+i*1.4)], kati=True) for i, x in enumerate((44, 57, 70))]
    C = [(29, 200), (43, 176), (80, 182), (92, 210)]; T.sil(C, .1); b('dam', 'bordo', C, ton=[1.05, 1.0, 1.15]); T.cizgi(C+[C[0]], 2.4, (1, 1), duz=True); [T.cizgi([lp(C[1], C[2], v), lp(C[0], C[3], v)], 1.4, (.8, .8)) for v in np.linspace(.09, .92, 9)]; T.cizgi([lp(C[1], C[0], .5), lp(C[2], C[3], .5)], 1.2, (.8, .8))
    ip('sepet_sap', [(22, 226), (15, 200), (12, 178)], 2.4); S_ = [(4, 160), (20, 160), (17, 177), (7, 177)]; b('sepet', 'altin', S_, ton=[.7, .74, .8]); T.cizgi(S_+[S_[0]], 1.9, (1, 1), duz=True); [T.cizgi([(x, 160), (12+(x-12)*.6, 177)], 1.3, (1, 1)) for x in (8, 12, 16)]
    # çapa
    ip('capa_ip', [(286, 268), (287, 284)], 1.6); t = np.linspace(.35, 2.79, 24); Q = np.stack([288+15*np.cos(t), 300+14*np.sin(t)], 1); ip('capa_kol', Q, 3.); ip('capa_govde', [(287, 284), (288, 314)], 3.); [b(f'capa_u{i}', 'altin', P, kati=True) for i, P in enumerate(([(269, 309), (272, 299), (279, 306)], [(307, 309), (304, 299), (297, 306)]))]; ip('capa_h', np.stack([287+4*np.cos(np.linspace(0, 6.3, 16)), 281+4*np.sin(np.linspace(0, 6.3, 16))], 1), 1.6)
    # yelken
    def seren(p, q, n): d = (np.array(q)-p)/np.linalg.norm(np.array(q)-p); u = np.array([-d[1], d[0]]); P = [p-u*1.2, lp(p, q, .5)-u*2.6, q-u*1.2, q+u*1.2, lp(p, q, .5)+u*2.6, p+u*1.2]; T.sil(P, .1); b(n, 'altin', P, ton=[.82, .84, .88]); T.cizgi(P[:3], 1.9, (.8, .8)); T.cizgi(P[3:], 2.4, (.8, .8))
    def acik(p, q, asagi, siskin, n):                      # rüzgârla dolu yelken
        p, q = np.array(p, f32), np.array(q, f32); L = np.linalg.norm(q-p); s1, s2 = p+(siskin*.10, asagi*.98), q+(siskin*.55, asagi*.96); sol = egri([p, p+(-siskin*.10, asagi*.45), s1], 40); sag = egri([q, q+(siskin*1.05, asagi*.46), s2], 40); alt_ = egri([s1, lp(s1, s2, .5)+(siskin*.18, asagi*.13), s2], 60); P = np.vstack([[p], [q], sag, alt_[::-1], sol[::-1]]); T.sil(P, .1); b(n, 'beyaz', P); T.cizgi(sol, 2.2, (1, 1), duz=True); T.cizgi(sag, 2.7, (1, 1), duz=True); T.cizgi(alt_, 2.7, (1, 1), duz=True)
        for v in (.16, .33, .50, .67, .84): a = lp(p, q, v); c = alt_[int(v*(len(alt_)-1))]; T.cizgi([a, lp(a, c, .5)+(siskin*(.05+.80*v), 0), c], 1.3, (.7, .5))
        for y in (.30, .62): a, c = sol[int(y*39)], sag[int(y*39)]; T.cizgi([a, lp(a, c, .5)+(siskin*.25, asagi*.055), c], 1.2, (.8, .8)); [T.cizgi([lp(a, c, v)+(0, asagi*.05*np.sin(v*3.1)), lp(a, c, v)+(-1.5, asagi*.05*np.sin(v*3.1)+7)], 1.1, (.8, .3)) for v in np.linspace(.08, .92, 11)]
        T.tarama([sag[4]-(3, 0), sag[20]-(4, 0), sag[36]-(4, 0)], [sag[4]-(L*.13, 0), sag[20]-(L*.17, 0), sag[36]-(L*.14, 0)], 6, (.7, 1.1), .3, (0, .2, .7, 1)); T.tarama([alt_[4]-(0, 3), alt_[30]-(0, 3), alt_[56]-(0, 3)], [alt_[4]-(0, asagi*.10), alt_[30]-(0, asagi*.13), alt_[56]-(0, asagi*.10)], 4, (.9, 1.3), .4, (0, .3, .6, 1))
    def toplu(p, q, kl, n):                                # serene sarılı yelken: sıra sıra torbalar
        p, q = np.array(p, f32), np.array(q, f32); m_ = 6; Al = [p]; Cz = []
        for i in range(m_): a, c = lp(p, q, .03+i*.94/m_), lp(p, q, .03+(i+1)*.94/m_); h = kl*(.75+.45*np.sin((i+.5)/m_*np.pi)); y = egri([a, lp(a, c, .22)+(0, h*.85), lp(a, c, .55)+(0, h), lp(a, c, .85)+(0, h*.7), c], 24); Al += list(y); Cz.append((a, c, h, y))
        b(n, 'beyaz', Al+[q]); T.sil(Al+[q], .1)
        for a, c, h, y in Cz: T.cizgi(y, 2.3, (.9, .9), duz=True); [T.cizgi([lp(a, c, .08+.1*j), lp(a, c, .35+.1*j)+(0, h*(.30+.17*j)), lp(a, c, .92)+(0, h*.12*j)], 1.2, (.3, .3)) for j in range(1, 4)]; ip(f'{n}ip{a[0]:.0f}', [a-(0, 2.6), a+(1.4, kl*.34)], 1.7, ton=[.7, .7, .7])
    if yelken: acik((88, 112), (212, 100), 124, 22, 'yelken1'); seren((80, 113), (220, 99), 'seren1'); acik((192, 140), (276, 130), 92, 17, 'yelken2'); seren((186, 141), (282, 129), 'seren2')
    else: toplu((84, 158), (216, 112), 27, 'yelken1'); seren((74, 161), (226, 108), 'seren1'); toplu((198, 168), (274, 142), 19, 'yelken2'); seren((190, 171), (282, 139), 'seren2')
    # su: gövdenin önünde köpüklü dalga, altı erir
    s = np.linspace(0, 1, 90); tp = 344+4.5*np.sin(s*17)+2.5*np.sin(s*41+1)-10*np.exp(-((s-.86)/.05)**2)-5*np.exp(-((s-.10)/.05)**2); D = np.stack([2+s*350, tp], 1); T.sil(np.vstack([D, [(352, 412), (2, 412)]]), .1); b('su', 'deniz', np.vstack([D, [(352, 412), (2, 412)]])); T.cizgi(D, 2.4, (.3, .3), duz=True)
    for i, y in enumerate((9, 17, 25, 34, 43, 52)): q = D+(0, y); q[:, 1] = q[:, 1]*.72+(tp.mean()+y)*.28; x0 = r.integers(0, 14); w = 0; [T.cizgi(q[a:a+int(r.integers(16, 30))], 1.5-.1*i, (.2, .2), duz=True) for a in range(int(x0), 78, 27)]
    def er(o, al, s_): h, w = al.shape; Y = np.arange(h, dtype=f32)[:, None]/4; X = np.arange(w, dtype=f32)[None]/4; k = np.clip((400-Y)/40, 0, 1); k = np.where(Y > 338, k*np.clip((X-1)/26, 0, 1)*np.clip((354-X)/26, 0, 1), 1.); ic = np.zeros_like(al); return o, al*np.maximum(k, np.where(Y > 338, 0, 1))
    parca_yap(ad, np.clip(T.L, 0, 255).astype(np.uint8), B, 0, 0, (176, 350), dis=3., tohum=4, ek=er, yum=1.5); mor(ad, f'p_{ad}.jpg', 1300)
if __name__ == '__main__': gemi('s_gemi', False); gemi('s_gemi_yelken', True)
