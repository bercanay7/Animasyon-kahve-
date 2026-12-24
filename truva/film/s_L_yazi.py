"""L sahnesinin yazılı şeritleri: gerçek sözler okunur. Şerit boş çizilir, harfler tek tek üstüne oturur (dalgayla birlikte oynar, tek tek belirir, tek tek düşer).
  python s_L_yazi.py            -> ../parca/sL_ser_{rahip,kral,kass,sinon}, sL_h_*     (levhadaki adların fırçasıyla: portre_serit.py)
  serit(K, 'rahip', x, y, sc, u, t, ...)    x,y: şeridin bağlı ucunun ortası (1080p). u 0..1: açılma. harf(i, c) -> dict(a, dx, dy, rot, sc, dolu) tek harfin hâli
  yer('rahip', i)                           i. harfin şeritteki yeri (birim)"""
import sys
from motor import *
H0, TAB, KEN, ARA, BOS = 77., 58.6, 30., 7.4, 23.          # şeridin boyu, yazı çizgisi, uç boşluğu, harf arası, sözcük arası (birim)
_t = lambda x, a=1.: [([(x-7, .6), (x, .2), (x+8*a, -.5)], [2.2, 3.9, 2.3])]                # ayak tırnağı
_u = lambda x, a=1.: [([(x-7*a, -35.8), (x, -36.6), (x+7, -37)], [2.2, 4., 2.6])]           # baş tırnağı
ALF = dict(
 D=_u(0)+[([(0, -36.4), (.6, -18), (1, -.6)], [5, 4.7, 5]), ([(1, -36.6), (12, -35.4), (21.6, -27.6), (24.4, -17.6), (20.6, -7.6), (11.4, -1), (1, .2)], [3, 4.2, 5.2, 6, 5.4, 4.2, 3])]+_t(0),
 E=[([(-7, -35.6), (2, -36.8), (12, -36.6), (20.6, -37.6)], [2.2, 4, 3.4, 3.2]), ([(20.4, -37.4), (21.4, -33.6), (20.4, -30)], [3, 2.6, 1.2]), ([(0, -36.4), (.5, -18), (.9, -.8)], [5, 4.7, 5]), ([(1, -19.4), (9, -19.8), (16, -20.6)], [2.4, 3, 2.8]), ([(15.6, -23.6), (16.2, -20), (15.4, -16.6)], [1.4, 2.4, 1.2]), ([(-6.4, .6), (2, .2), (12, 0), (21.4, -1.2)], [2.4, 4, 3.4, 3.4]), ([(21.4, -1), (23.4, -5), (23.2, -9)], [3.2, 2.6, 1.2])],
 L=[([(-7, -35.6), (-1, -36.6), (6.6, -37.8)], [2.2, 4, 2.4]), ([(0, -36.6), (1, -19), (1.4, -1)], [4.8, 4.6, 5]), ([(-5.6, .6), (3, 0), (12, .2), (20.6, -1.6)], [2.4, 4, 3.8, 3.4]), ([(20.4, -1.4), (22.6, -5), (22.8, -9.6)], [3.6, 2.8, 1.4])],
 I=_u(0)+[([(0, -36.4), (.5, -18), (.9, -.6)], [5, 4.8, 5])]+_t(.6),
 R=_u(0)+[([(0, -36.4), (.6, -18), (1, -.6)], [5, 4.7, 5]), ([(1, -36.6), (11, -36.4), (19, -32), (19.8, -25.6), (13.6, -19.6), (2, -18.4)], [3, 4, 5, 5.2, 4, 2.4]), ([(10.6, -19), (18.4, -9), (27.4, -.6), (34, .8)], [3.4, 5.2, 4.8, 2])]+_t(0),
 N=[([(-6.6, -35.6), (-1, -36.6), (4.6, -36.4)], [2.2, 4, 3]), ([(0, -36.4), (.4, -18), (.4, -1)], [5, 5, 5]), ([(-7, .4), (0, 0), (7.4, -.8)], [2.2, 4, 2.2]), ([(1.6, -35.6), (13, -18), (25.4, -.6)], [2.8, 3.6, 3.4]), ([(19.4, -36.4), (25.4, -37), (32.4, -38)], [2.2, 4, 2.2]), ([(26, -36.8), (26.2, -18), (25.6, -.6)], [4.8, 4.8, 3.6])],
 Z=[([(1.4, -30.6), (1.8, -35), (4, -36.8), (14, -36.4), (24.4, -37)], [1.4, 2.6, 3.6, 3.4, 3]), ([(24, -36.4), (13, -18.6), (1.6, -1)], [3.6, 5.4, 4.4]), ([(1, -.4), (12, -.2), (23.4, -.8), (26.2, -4.6), (26.6, -8.6)], [3, 3.6, 3.8, 2.8, 1.2])],
 M=[([(-4.4, -.6), (.8, -18), (5.6, -36)], [2.6, 3.2, 4]), ([(5.8, -36.4), (12.6, -20), (19.6, -4.6)], [4.8, 6, 5]), ([(19.4, -5), (26.4, -20), (33, -36)], [2.8, 3.4, 4]), ([(33.2, -36.4), (35.8, -18), (38.2, -1)], [5, 6, 5.6]), ([(-10.6, .5), (-4.2, .1), (2.4, -.2)], [2, 3.6, 2]), ([(31.6, .3), (38.4, 0), (45.4, -.6)], [2.4, 3.8, 2])],
 A=[([(8.8, -37), (4.8, -20), (.4, -.4)], [3.4, 3.4, 2.8]), ([(7.8, -38), (13.4, -27), (20.4, -12.6), (27.2, -1.2)], [5.6, 5, 5.8, 5.6]), ([(20.6, .6), (27.6, .2), (35, -1)], [2.4, 3.8, 2]), ([(4.4, -12.4), (12, -12), (20, -13)], [2.4, 2.9, 2.6]), ([(-6, .6), (0, .2), (6.6, -.2)], [2, 3.4, 2])],
 T=[([(-.4, -30.4), (.2, -35), (2.6, -36.8)], [2.2, 3.4, 2]), ([(1, -36.4), (11, -36), (21, -36.6), (29.6, -37)], [4.2, 4, 4.2, 4.4]), ([(30, -38), (31, -34.6), (30, -30.6)], [2.4, 3.4, 1.8]), ([(14.6, -36), (15.2, -18), (15.6, -1)], [4.8, 4.6, 5]), ([(7.6, .6), (15.8, 0), (24, -.8)], [2.4, 4, 2.2])],
 K=[([(-7, -36), (0, -36.8), (6.4, -37.2)], [2.2, 4, 2.4]), ([(0, -36.6), (.4, -19), (.6, -1)], [5, 4.6, 5]), ([(-7.4, .4), (.6, 0), (8.4, -1)], [2.4, 4, 2.2]), ([(2.4, -16.4), (11.6, -25.6), (20.6, -36)], [2.2, 2.9, 3.8]), ([(15.4, -36.2), (21, -36.8), (27.4, -38)], [2, 3.8, 2.2]), ([(8.4, -21), (16.4, -10), (25, -.8)], [3.6, 5.8, 5.2]), ([(22, .4), (27, .6), (32, -1.4)], [3.4, 3.6, 1.6])],
 B=_u(0)+[([(0, -36.4), (.6, -18), (1, -.6)], [5, 4.7, 5]), ([(1, -36.6), (10, -36.2), (17.4, -32.4), (18, -26.4), (12.6, -21.2), (2, -20)], [3, 4, 4.8, 5, 4, 2.4]), ([(2, -20), (13.4, -19.2), (21.8, -14), (21.4, -6.4), (13, -.6), (1, .2)], [2.4, 4.2, 5.4, 5.6, 4.2, 3])]+_t(0),
 S=[([(20.6, -28.6), (16.4, -34.6), (10, -36.6), (4, -32), (4.8, -24), (12, -18), (18.6, -11.8), (18, -4), (10.6, -.2), (2.6, -1.8), (-1.2, -8.4)], [2.6, 4, 4, 5, 5.8, 6.2, 5.8, 4.8, 3.8, 3.4, 2.6])],
 U=[([(-6, -35.8), (0, -36.6), (6.4, -37)], [2.2, 4, 2.4]), ([(0, -36.4), (.4, -18), (2.8, -7), (9.4, -.4), (16.6, -1.4), (22.4, -8), (23.8, -18), (24, -36.4)], [5, 5, 5, 4.4, 3.8, 3.6, 3.8, 4.6]), ([(18, -36), (24, -36.8), (30, -37.6)], [2.2, 4, 2.2])],
 V=[([(-6.6, -35.6), (-.4, -36.4), (6, -36.4)], [2, 3.8, 2.2]), ([(0, -36), (7, -18), (13.6, -.8)], [5.6, 5.8, 3.4]), ([(26.4, -36), (20.4, -18), (14.2, -1)], [4.6, 3.6, 2.8]), ([(20.4, -36.4), (26.6, -37), (33, -37.6)], [2, 3.6, 2])],
 Y=[([(-6.6, -35.6), (-1, -36.6), (5, -36.6)], [2.2, 3.8, 2.4]), ([(-.4, -36.2), (6, -26), (12.4, -16.6)], [5.4, 5.2, 4.6]), ([(25.4, -36.6), (18.6, -26), (12.6, -16.8)], [3.6, 3.2, 3.4]), ([(20, -36), (25.6, -37), (31.4, -38)], [2, 3.6, 2]), ([(12.4, -17), (12.8, -8), (13, -.8)], [4.8, 4.8, 5]), ([(5.6, .6), (13, 0), (20.6, -.8)], [2.4, 4, 2.2])],
 C=[([(26.4, -30.4), (22, -35.4), (14.6, -37.4), (6.4, -34), (1, -25.6), (.4, -14.6), (5, -5), (13, -.4), (21.4, -2), (27.4, -8)], [2.2, 3.6, 4, 5, 6, 6.2, 5.4, 4.4, 3.6, 2]), ([(26.4, -36.6), (26.8, -32), (26, -28)], [1.6, 3, 1.4])],
 O=[([(18, -37), (27, -33.6), (33.2, -25), (32.6, -14), (27, -5), (18.6, -.4), (9.4, -3), (2.8, -10), (.4, -18.6), (3.6, -28), (9.8, -34.4), (18, -37)], [3.2, 5.2, 6.2, 6.2, 5.6, 3.8, 4.2, 5.6, 6.2, 5.6, 4, 3.2])])
ALF['G'] = [([(26.4, -30.4), (22, -35.4), (14.6, -37.4), (6.4, -34), (1, -25.6), (.4, -14.6), (5, -5), (13, -.4), (20.6, -1.2), (25.8, -4.4)], [2.2, 3.6, 4, 5, 6, 6.2, 5.4, 4.4, 3.6, 3]), ([(26.4, -36.6), (26.8, -32), (26, -28)], [1.6, 3, 1.4]), ([(25.8, -16.8), (26, -9), (25.6, -2.2)], [4.6, 4.6, 3.6]), ([(18.4, -16.6), (25.8, -17.2), (32.8, -17.7)], [2.2, 3.8, 2.2])]
ALF['Ğ'] = ALF['G']+[([(7.6, -48.4), (11.2, -44.8), (16.4, -43.6), (21.6, -45.2), (24.8, -49.2)], [1.8, 3.5, 3.9, 3.5, 1.8])]
ALF['İ'] = ALF['I']+[([(-1., -45.4), (1.5, -45.1)], [6., 6.])]
YAZI = dict(rahip='DELİRDİNİZ Mİ', kral='ARTIK BİZDENSİN', kass='TRUVA YANACAK', sinon='SINON', kayit='NE  OLDUYSA\nANLATACAĞIM')
SATIR = 55.; boy_ = lambda ad: H0+SATIR*YAZI[ad].count('\n')          # iki satırlı şerit: satır arası; şeridin boyu
KERN = {'KA': -5, 'YA': -8, 'VA': -9, 'UV': -3, 'AT': -6, 'RT': -3, 'AC': -3, 'NA': -3, 'AN': -2, 'TR': -2, 'TI': -1, 'RU': -2}
RENK = dict(rahip=((.13, .10, .60), (.40, .36, .78)), kral=((.66, .56, .16), (.80, .74, .56)), kass=((.56, .25, .40), (.76, .60, .68)), sinon=((.40, .60, .74), (.62, .72, .80)), kayit=((.30, .60, .82), (.62, .74, .84)))     # kenar fırçasının rengi (BGR): herkesin teli kendi renginde
def _uc(c): L = ALF[c]; return min(min(p[0] for p in q)-max(w)/2 for q, w in L), max(max(p[0] for p in q)+max(w)/2 for q, w in L)
@functools.lru_cache(None)
def dizgi(ad):
    """[(harf, ortasının x'i, y'si)], şeridin eni; satırlar ortalanır"""
    R_ = []
    for sat in YAZI[ad].split('\n'):
        x, o, on = KEN, [], ''
        for c in sat:
            if c == ' ': x += BOS-ARA; on = ''; continue
            a, b = _uc(c); x += KERN.get(on+c, 0); o.append((c, x+(b-a)/2)); x += b-a+ARA; on = c
        R_.append((o, x-ARA+KEN))
    en = max(e for _, e in R_); return tuple((c, x+(en-e)/2, TAB-18.5+SATIR*j) for j, (o, e) in enumerate(R_) for c, x in o), en
def yer(ad, i): L, _ = dizgi(ad); return L[i][1:]
DOSYA = {'İ': 'II', 'Ğ': 'GG'}
def harf_ad(c): return 'sL_h_'+DOSYA.get(c, c)
# ---------------------------------------------------------------- parçalar
def _kaydet(ad, C, A, k, x0, y0, mil, cik=4.):
    im = np.dstack([C*A[..., None], A]); im = cv2.resize(im, None, fx=cik/k, fy=cik/k, interpolation=cv2.INTER_AREA); al = im[..., 3:]; c = np.where(al > .004, im[..., :3]/np.maximum(al, .004), 0); im = (np.clip(np.dstack([c, al]), 0, 1)*255+.5).astype(np.uint8); cv2.imwrite(f'{KLASOR}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=cik, x0=x0, y0=y0, mil=list(mil)), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape, flush=True)
def _bos(ad, t):
    import portre_serit as PS
    from portre_serit import R, puruz, bula, yon as yn, akan, gurultu
    en = dizgi(ad)[1]; hb = boy_(ad); r = np.random.default_rng(t); xs = np.arange(12, en-11, 46.); us = [(float(x), 2.4+1.3*math.sin(x/37.+t)) for x in xs]; al = [(float(x), hb-2.2+1.2*math.sin(x/43.+t*2)) for x in xs[::-1]]
    sinir = [(5, 3.4)]+us+[(en-4, 3.6), (en-7, hb*.24), (en-13, hb*.5), (en-8, hb*.76), (en-4.4, hb-3)]+al+[(5.4, hb-2.4), (3.6, hb*.7), (4.4, hb*.4)]
    P = PS.Bos(-4, -4, en+4, hb+4); T = P.T; m = T.maske(sinir); d = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/8; P.taban((.115, .070, .085)); C = R(.905, .890, .897)*(1-.115*np.exp(-d/2.4)-.055*np.exp(-d/8)+.022*gurultu(P.h, P.w, 60, t)+.014*gurultu(P.h, P.w, 18, t+1))[..., None]; T.sur(puruz(m, t, .10), C); n = gurultu(P.h, P.w, 22, t+2); c1, c2 = RENK[ad]
    for j, y in enumerate((6.4, hb-6.2)):
        X = np.linspace(9, en-10, 11); q = [(float(x), y+.9*math.sin(x/31.+j*2+t)) for x in X]; w = [2.2]+[5.8+.6*math.sin(i*2.1+j) for i in range(9)]+[2.2]; g = puruz(T.firca([(q, w, (.2, .2))], tohum=t+j, titre=.12), t+j, .22, 3.2, 1.2); ux, uy = yn(bula(g, 6), 3., 30.); lf = akan(P.h, P.w, ux, uy, 1.6, 14, 2., t+j); g = g*np.clip(.86+.10*lf+.08*n, .35, 1)*.92*m; T.sur(g, np.clip(R(*c1)*(1+.07*lf+.06*n)[..., None], 0, 1)); T.sur(np.clip(bula(g, 5)-g, 0, 1)*m, R(*c2), .35)
    P.A = P.genis(m, 1.25); C, A = P.dokusu(t+3, .55); _kaydet('sL_ser_'+ad, C, A, 8, -4, -4, (0., hb/2))
def _harf(c, t):
    import portre_serit as PS
    a, b = _uc(c); L = ALF[c]; y0 = min(min(p[1] for p in q) for q, _ in L)-8; P = PS.Bos(math.floor(a-6), math.floor(y0), math.ceil(b+6), 8); P.taban((.90, .885, .892)); PS.harfler(P, [L], t); g = P.T.firca([(p, np.array(w)+1.5, (.8, .8)) for p, w in L], titre=0).astype(f32)/255; P.A = np.clip(PS.bula(g, .8)*1.3-.15, 0, 1); C, A = P.dokusu(t+5, .4); _kaydet(harf_ad(c), C, A, 8, P.T.x0, P.T.y0, ((a+b)/2, -18.5), 5.)
def kur(ad=None):
    if ad == 'kayit': _bos('kayit', 27); [_harf(c, 171+i) for i, c in enumerate('Ğ')]; return
    for i, a in enumerate(YAZI): _bos(a, 11+i*4)
    for i, c in enumerate(sorted(set(''.join(YAZI.values())+'V')-{' '})): _harf(c, 60+i*3)
# ---------------------------------------------------------------- sahnede
KAM1 = (960., 540., 1.)
def serit(K, ad, x, y, sc, u, t, rot=0., dal=1., hiz=3.2, faz=0., a=1., ton=None, harf=None, golge=.45, kiv=1.):
    """x,y: şeridin SOL ucunun ortası (1080p). u: soldan sağa sökülür, ucunda rulo. dal: dalga. harf(i,c): None (görünmez) ya da dict(a=1, dx=0, dy=0 (1080p px), rot=0, sc=1, dolu=(BGR,oran)). Döner: harf(i)'nin ekran yeri"""
    if u <= 0 or a <= 0: return None
    F, E = K; p = parca('sL_ser_'+ad); L_, en = dizgi(ad); hb = boy_(ad); q = sc*S; d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    k, R = d[0], d[1]; w, h = en*q, hb*q; c, n = math.cos(rot), math.sin(rot); L = w*u; ru = max(3., H0*q*.17*(1-.45*u)); pay = int(h*.6); P = np.array([(0, -h/2), (w+2*ru, -h/2), (0, h/2), (w+2*ru, h/2)]); ex, ey = x*S+P[:, 0]*c-P[:, 1]*n, y*S+P[:, 0]*n+P[:, 1]*c; x0, y0, x1, y1 = max(0, int(ex.min())-pay), max(0, int(ey.min())-pay), min(W, int(ex.max())+pay), min(H, int(ey.max())+pay)
    egim = lambda X: np.clip(X/(h*2.2), 0, 1)
    def dalga(X): f1, f2 = X/h*.62-t*hiz+faz, X/h*1.45-t*hiz*1.6+faz; z = egim(X); return dal*h*(.115*np.sin(f1)+.030*np.sin(f2))*z, dal*(np.cos(f1)+.35*np.cos(f2))*z
    if x1-x0 > 2 and y1-y0 > 2:
        gx, gy = xx[y0:y1, x0:x1]-x*S, yy[y0:y1, x0:x1]-y*S; X, Y = gx*c+gy*n, -gx*n+gy*c; dg, eg = dalga(X); mx, my = (X/q-p.x0)*k-.5, ((Y-dg)/q+hb/2-p.y0)*k-.5; o = cv2.remap(R, mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(f32)/255
        if u < .999: o = o*np.clip(L-X, 0, 1)[..., None]
        f = F[y0:y1, x0:x1]; al = o[..., 3:]*a; g = cv2.GaussianBlur(np.roll(al[..., 0], (int(11*S), int(7*S)), (0, 1)), (0, 0), 9*S)[..., None]; f *= 1-g*golge; f *= 1-al; tn = np.ones(3, f32) if ton is None else np.asarray(ton, f32); f += o[..., :3]*(1+.15*eg*kiv)[..., None]*tn*a; e = E[y0:y1, x0:x1]; e *= 1-al; e += al*np.array((0, .5, .5), f32)
        if u < .999:
            v = (X-L)/ru; e_ = np.clip((h*.485-np.abs(Y-dg+v*v*h*.012))+.5, 0, 1); w_ = np.clip((1-np.abs(v))*ru+.5, 0, 1)*e_; go = (.44+.52*np.sqrt(np.clip(1-(v+.38)**2/1.9, 0, 1)))[..., None]*np.array((.935, .93, .95), f32); cz = np.clip(1.4*max(1., q*.8)-(1-np.abs(v))*ru, 0, 1)+np.clip(np.abs(Y-dg)-h*.485+1.4*max(1., q*.8), 0, 1); go = go*(1-np.clip(cz, 0, 1)[..., None]*.88)*tn; f *= 1-w_[..., None]*a; f += go*w_[..., None]*a
    def nokta(Xu, Yu=TAB-18.5): X = Xu*q; dg, _ = dalga(np.float64(X)); d2, _ = dalga(np.float64(X+2.)); Y = (Yu-hb/2)*q+float(dg); return (x*S+X*c-Y*n)/S, (y*S+X*n+Y*c)/S, rot+math.atan2(float(d2-dg), 2.)
    for i, (ch, X, Yu) in enumerate(L_):
        a_, b_ = _uc(ch)
        if X*q > L-((b_-a_)/2+3)*q: continue
        v = dict(a=1., dx=0., dy=0., rot=0., sc=1., dolu=None); g = harf(i, ch) if harf else {}
        if g is None: continue
        v.update(g); hx, hy, hr = nokta(X, Yu)
        if v['a'] > 0: koy(K, harf_ad(ch), hx+v['dx'], hy+v['dy'], KAM1, sc=sc*v['sc'], rot=hr+v['rot'], a=a*v['a'], dolu=v['dolu'], ton=ton)
    return nokta
if __name__ == '__main__': kur(*sys.argv[1:2])
