"""F2: kalabalığın oynayan yüzleri. Levhadan kesilmiş başların eski göz, kaş ve ağız çizgisi temizlenir (python s_F2_yuz.py -> parca/sF2_b*.png), yerine portrelerin mine fırçasıyla
(portre.goz_boya, agiz_boya) yenisi boyanır. e: 0 alay (kısık gülen göz, açık ağız) .. 1 acıma (ıslak göz, kalkık iç kaş, bükülen dudak)."""
from motor import *
import portre as P
from portre import B3, egri as eg, Yuzey, sur, tane, yum
SOL, YAN = dict(y=P.LAOKOON['yakin'], u=P.LAOKOON['uzak']), P.SINON['goz']          # şablonlar: üç çeyrek sola bakan yakın/uzak göz; yandan göz
# goz: [(x, y, en, 'y'|'u'|'p')]; ag: (x, y, en, eğim); kas: [(x0,y0),(xm,ym),(x1,y1)] içten dışa; yon: -1 sola, 1 sağa bakan yüz; parca: başın geldiği kesik
YUZ = {'02': dict(yon=-1, goz=[(1792, 1865.5, 15, 'u'), (1819, 1869, 19, 'y')], ag=(1800.5, 1904, 15, -.03), kas=[[(1798, 1857), (1791, 1854), (1785, 1857)], [(1809, 1859), (1819, 1855.5), (1829, 1861)]], parca='l_kisi_02'),
       '03': dict(yon=-1, goz=[(1894, 1848, 16, 'u'), (1930, 1848.5, 23, 'y')], ag=(1908, 1882, 19, -.02), kas=[[(1902, 1837), (1893, 1833), (1886, 1837)], [(1916, 1837), (1930, 1831.5), (1943, 1838)]], parca='l_kisi_03_bas'),
       '04': dict(yon=1, goz=[(2158.5, 1866, 17, 'u'), (2121, 1859, 22, 'y')], ag=(2135, 1898, 19, .10), kas=[[(2151, 1853), (2160, 1851), (2166, 1855)], [(2134, 1851), (2121, 1845), (2109, 1850)]], parca='l_kisi_04_bas'),
       '06': dict(yon=1, goz=[(2392, 1803, 15, 'u'), (2361, 1796, 19, 'y')], ag=(2371, 1834, 17, .06), kas=[[(2385, 1792), (2393, 1790), (2399, 1794)], [(2372, 1789), (2360, 1784), (2350, 1788)]], parca='l_kisi_06'),
       '01': dict(yon=-1, goz=[(1656, 1892, 20, 'p')], kas=[[(1643, 1880), (1655, 1876), (1667, 1882)]], parca='l_kisi_01_bas'), '05': dict(yon=-1, goz=[(2198, 1812, 20, 'p')], kas=[[(2186, 1802), (2196, 1798), (2208, 1804)]], parca='l_kisi_05_bas'),
       'bekci': dict(yon=-1, goz=[(1452, 1927.5, 17, 'p')], kas=[[(1441, 1918), (1451, 1914), (1461, 1919)]], parca='l_bekci')}
def tarif(x, y, en, tur, yon):
    T = YAN if tur == 'p' else SOL[tur]; w0 = T['ust'][-1][0]-T['ust'][0][0]; cx, cy = (T['ust'][0][0]+T['ust'][-1][0])/2, T['merkez'][1]; s = en/w0; ay = -1 if (yon > 0) else 1; f = lambda Q: [(x+(a-cx)*s*ay, y+(b-cy)*s) for a, b in Q][::ay]; kt, kw = T.get('kirpik', ((0, .12, .45, .75, 1), (.7, 1.25, 1.75, 1.35, .3)))
    R = dict(T.get('renk', {})); R['ak'] = B3(.80, .785, .80) if tur != 'u' else B3(.70, .68, .70); return dict(ust=f(T['ust']), alt=f(T['alt']), kapali=f(T['kapali']), kivrim=f(T['kivrim']), merkez=f([T['merkez']])[0], rx=T['rx']*s, ry=T['ry']*s*1.25, r=T['r']*s, yassi=T.get('yassi', 0.), kirpik=(kt if ay > 0 else tuple(1-q for q in kt[::-1]), tuple(q*s*1.15 for q in (kw if ay > 0 else kw[::-1]))), renk=R, altcizgi=tuple(q*s for q in T.get('altcizgi', (.5, .75, .62, .5, .15))[::ay]))
def agiz_tarif(x, y, en, eg_, kiv):
    """kiv: + gülüş (uçlar yukarı), - bükülme"""
    T = P.LAOKOON['agiz']; w0 = 28.6; cx, cy = 3003.7, 2229.; s = en/w0; g = lambda a, b: (x+(a-cx)*s, y+(b-cy)*s+(a-cx)*s*eg_-kiv*en*.30*((a-cx)/(w0/2))**2+kiv*en*.10); return dict(ust=[g(a, cy+(b-cy)*.45) for a, b in T['ust']], alt=[g(a, cy+(b-cy)*.45) for a, b in T['alt']], dudak=T['dudak']*s*.9, renk=(.46, .44, .60), ark=tuple(q*s*1.2 for q in T['ark']))
def boya(kim, e=0., bakis=(-.7, .3), kirp=0., yas=0., gulme=1., tit=0.):
    """portre._koy'a verilecek yüz işlevi f(R,E,p,k)"""
    D = YUZ[kim]; yon = D['yon']; bx, by = bakis; a = float(yum(e, .15, .85))
    def f(R, E, p, k):
        for i, q in enumerate(D['kas']):              # kaş: iç uç acımada kalkar, alayda bütün kaş yay olur
            q = np.array(q, float); u = eg(q, 26); w = np.linspace(0, 1, 26); en = abs(q[-1, 0]-q[0, 0]); u[:, 1] += (1-a)*(-.12*en)+a*(-.26*en*(1-w)**1.6+.12*en*w)+tit; S = Yuzey(p, k, (u[:, 0].min()-3, u[:, 1].min()-3, u[:, 0].max()+3, u[:, 1].max()+3), 3); m = cv2.GaussianBlur(S.kucult(S.cizgi(u, en*.085*np.interp(w, (0, .3, .7, 1), (.75, 1.15, .9, .25)))), (0, 0), max(.5, .22*k)); g = tane(S.h, S.w, round(k, 3), 4+i); sur(R, E, S, np.clip(m*(1+.25*g), 0, 1), B3(.20, .20, .245), .86)
            y0 = u[:, 1].mean()+en*.20; S = Yuzey(p, k, (u[:, 0].min()-6, y0-6, u[:, 0].max()+6, y0+10), 2); X, Y = S.xy(); sur(R, E, S, (np.exp(-((X-u[:, 0].mean())/(en*.62))**2-((Y-y0-1)/(en*.16))**2)*.42).astype(f32), B3(.50, .44, .49))        # göz çukurunun gölgesi
        for x, y, en, tur in D['goz']:
            G = tarif(x, y, en, tur, yon); s = en/24.; kp = max(kirp, (1-a)*.80); P.goz_boya(R, E, p, k, G, (bx, by), 1-(1-kp)*(1-.10*a), .95*a, (1-a)*2.6*s+.5*a*s, .9, 4+int(x) % 7)
            if a < 1:                                 # gülen gözün dış köşesinde iki kırışık
                o = G['ust'][-1] if yon < 0 else G['ust'][0]; S = Yuzey(p, k, (o[0]-8, o[1]-8, o[0]+8, o[1]+8), 3); m = S.bos(); [S.cizgi(eg([(o[0]-yon*(1+0*j), o[1]+j*1.2*s), (o[0]-yon*(3.2*s+.8), o[1]+(j*2.4-.4)*s), (o[0]-yon*(6*s+.8), o[1]+(j*3.6-1.2)*s)], 14), .55*s, m) for j in (-1, 0, 1)]; sur(R, E, S, cv2.GaussianBlur(S.kucult(m), (0, 0), max(.4, .12*k)), B3(.30, .25, .30), .62*(1-a))
        if 'ag' in D:
            x, y, en, eg_ = D['ag']; G = agiz_tarif(x, y, en, eg_, 1.05*(1-a)-.62*a); ac = gulme*(1-a); P.agiz_boya(R, E, p, k, G, en*(.42*ac+.02*a), .85*ac, 9); S = Yuzey(p, k, (x-en, y-4, x+en, y+en*1.2), 3)
            if a > .3: q = [(x-en*.30, y+en*.44+en*.05), (x, y+en*.40), (x+en*.30, y+en*.44+en*.05)]; sur(R, E, S, cv2.GaussianBlur(S.kucult(S.cizgi(eg(q, 20), .8*np.sin(np.linspace(.2, 2.9, 20)))), (0, 0), max(.5, .25*k)), B3(.36, .30, .36), .6*a)
            if a < .7: [sur(R, E, S, cv2.GaussianBlur(S.kucult(S.cizgi(eg([(x+j*en*.66, y-en*.42), (x+j*en*.80, y-en*.10), (x+j*en*.70, y+en*.24)], 18), .9*np.sin(np.linspace(.2, 2.9, 18)))), (0, 0), max(.5, .22*k)), B3(.33, .27, .32), .60*(1-a)) for j in (-1, 1)]                  # gülüş çizgisi
        if yas > 0:
            x, y, en, tur = D['goz'][-1]; G = tarif(x, y, en, tur, yon); o = -.5*yon; x0, y0 = x+o, G['merkez'][1]+G['r']*1.05; P.damla(R, E, p, k, [(x0, y0), (x0-.4*yon, y0+en*.35), (x0+.6*yon, y0+en*.8), (x0+.4*yon, y0+en*1.25), (x0-1.2*yon, y0+en*1.75)], kis(yas), en*.135, False)
    return f
def bas(K, kim, X=None, Y=None, kam=None, sc=1., rot=0., **k):
    """yüzü boyanmış başı koyar; X, Y: milin dünya yeri. k: boya() anahtarları + koy() anahtarları"""
    q = {a: k.pop(a) for a in ('e', 'bakis', 'kirp', 'yas', 'gulme', 'tit') if a in k}; ad = 'sF2_b'+kim; m = parca(ad).mil; return P._koy(K, ad, boya(kim, **q), m[0] if X is None else X, m[1] if Y is None else Y, kam, sc, rot, k)
# ---------- üretim: eski çizgileri sil
def temizle():
    T = []
    for kim, D in YUZ.items():
        im = cv2.imread(f"{KLASOR}/{D['parca']}.png", -1); j = json.load(open(f"{KLASOR}/{D['parca']}.json")); k, x0, y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]; m = np.zeros((h, w), np.uint8); el_ = lambda x, y, a, b, r=0: cv2.ellipse(m, (int((x-x0)*k), int((y-y0)*k)), (max(1, int(a*k)), max(1, int(b*k))), r, 0, 360, 255, -1)
        for x, y, en, tur in D['goz']: el_(x, y, en*.60, en*.46)
        for q in D['kas']: q = np.array(q); el_(q[:, 0].mean(), q[:, 1].mean()+1.5, abs(q[-1, 0]-q[0, 0])*.62, 7.)
        if 'ag' in D: x, y, en, eg_ = D['ag']; el_(x, y, en*.66, en*.40, math.degrees(eg_))
        al = im[..., 3]; ys, xs = np.nonzero(m); a, b, c, d = max(0, ys.min()-60), min(h, ys.max()+60), max(0, xs.min()-60), min(w, xs.max()+60); q = im[a:b, c:d, :3]; M = m[a:b, c:d]; A_ = al[a:b, c:d]; dis = (A_ < 200).astype(np.uint8)*255; s = 4; kq, kM = cv2.resize(q, None, fx=1/s, fy=1/s, interpolation=cv2.INTER_AREA), cv2.dilate(cv2.resize(M, None, fx=1/s, fy=1/s, interpolation=cv2.INTER_AREA), np.ones((3, 3)))
        koyu = (kq.max(2) < 105).astype(np.uint8)*255; kM2 = np.where((kM > 8) | (cv2.dilate(koyu, np.ones((3, 3))) > 0) & (cv2.dilate(kM, np.ones((9, 9))) > 8), 255, 0).astype(np.uint8); L = cv2.inpaint(kq, kM2, 9, cv2.INPAINT_TELEA); L = cv2.GaussianBlur(L, (0, 0), 1.6); L = np.where((kM2 > 0)[..., None], L, kq); L = cv2.resize(L, (q.shape[1], q.shape[0]), interpolation=cv2.INTER_CUBIC).astype(f32)
        ten_ = L.max(2) > 95; g = cv2.GaussianBlur(np.random.default_rng(3).normal(size=q.shape[:2]).astype(f32), (0, 0), 1.1)*9+cv2.GaussianBlur(np.random.default_rng(4).normal(size=q.shape[:2]).astype(f32), (0, 0), 5)*22; y = cv2.GaussianBlur((cv2.resize(kM2, (q.shape[1], q.shape[0])) > 0).astype(f32), (0, 0), 5)[..., None]*(A_ > 0)[..., None]; im[a:b, c:d, :3] = np.clip(q*(1-y)+np.clip(L*(1+.0*ten_[..., None])+g[..., None]*.35, 0, 255)*y, 0, 255).astype(np.uint8)
        cv2.imwrite(f'{KLASOR}/sF2_b{kim}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump({q: j[q] for q in ('olcek', 'x0', 'y0', 'mil')}, open(f'{KLASOR}/sF2_b{kim}.json', 'w'), default=float); q = im[a:b, c:d]; q = (q[..., :3]*(q[..., 3:]/255.)+np.array((90, 30, 90))*(1-q[..., 3:]/255.)).astype(np.uint8); T.append(cv2.resize(q, (420, int(q.shape[0]*420/q.shape[1]))))
    h = max(q.shape[0] for q in T); cv2.imwrite(f'{VERI}/sahne_F2/temiz_bas.jpg', np.hstack([cv2.copyMakeBorder(q, 0, h-q.shape[0], 0, 6, cv2.BORDER_CONSTANT) for q in T]), [1, 90])
if __name__ == '__main__': temizle()
