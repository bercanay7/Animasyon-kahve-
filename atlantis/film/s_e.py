"""E: aynı gün, aynı gece. F: hikâye elden ele"""
from s_d import *
from sehir import _rs
from s_b2 import kagit_zemin
from s_b import tekne
from s_a import L, Rr
from gecis import GEC
from su import _izgara
AKSAM = ('lacivert', 'mavi', 'civit', 'turkuaz', 'gece'); GECE = ('civit', 'gece', 'lacivert', 'gece', 'civit')
def _koyult(I, d, renk='gece'):
    """derine indikçe ışık azalır"""
    return karistir(I, np.full_like(I, 0)+np.array(rgb(renk)+(255,) if I.shape[2] == 4 else rgb(renk), np.uint8), d) if d > 0 else I
def _dibe(im, S, x, y, s, d, t):
    """saydam katmanı küçült, bulanıklaştır, karart: suyun içinde alçalır"""
    h, w = im.shape[:2]; M = np.array([[s, 0, (x-x*s)*S], [0, s, (y-y*s+46*d)*S]], f32); O = cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_LINEAR)
    if d > 0:
        O = cv2.GaussianBlur(O, (0, 0), max(.02, 9*d*S)); a = O[..., 3:].astype(f32)/255; r = np.array(rgb('civit'), f32); q = .66*d; c = O[..., :3].astype(f32)*(1-q)+r*a*q; O = np.dstack([c, O[..., 3:].astype(f32)*(1-.30*d)]); O = np.clip(O, 0, 255).astype(np.uint8)
    return O
def felaket(k, t):
    """aynı su, iki şehir; önce titrer, sonra yağar, sonra biri batar"""
    c = k.c; S = k.S; a2, b2 = Z['E02']; a3, b3 = Z['E03']; dp, sl, tg = kel('E02', 'depremler'), kel('E02', 'seller'), kel('E02', 'Tek'); gc = ara(t, tg-.4, b2+.6); bt = ara(t, a3-.4, a3+8.6); son = Z['E04'][0]
    c.drawPaint(boya('dalga', AKSAM, 1.3, 0, t*18)); c.saveLayerAlpha(None, int(255*gc)); c.drawPaint(boya('dalga', GECE, 1.3, 0, t*18)); c.restore(); A = k.al()
    sr = ara(t, dp-.25, dp+.5)*(1-ara(t, b2+.2, a3+.8)); q1 = ara(t, a3-1.4, a3+1.2); tit = sr*(math.sin(t*31)+.6*math.sin(t*47+1)); sx = 5*tit; sy = 4*sr*math.sin(t*39+2); kx = 460*q1
    m = Kat(S); d = m.c; d.save(); d.translate(L[0]-kx*1.35+sx, L[1]+sy+6*math.sin(t*.6)); d.scale(1.02, 1.02); sade(d, t) if kx < 700 else None; d.restore(); E1 = m.al()
    X2 = Rr[0]-kx; m = Kat(S); d = m.c; d.save(); d.translate(X2+sx*.8, Rr[1]-sy-6*math.sin(t*.6)); z = 1.02+.12*q1; d.scale(z, z); halkali(d, t, gemi_=1-ara(t, a3, a3+2)); d.restore(); E2 = m.al()
    if sr > 0 or bt > 0:                                                                                                                 # zelzele: iki şehrin boyası zikzak çekilir
        g = 34*sr*math.sin(t*9.5)+46*sr*ara(t, dp+1, b2); H1 = Harita(S).tarak(0, 62, 9*math.sin(t*3), g, 13).tarak(90, 88, 0, g*.45, 16); E1 = H1.bas(E1); E2 = Harita(S).tarak(0, 62, 20+9*math.sin(t*3+1), g*1.1, 13).tarak(90, 88, 0, -g*.5, 16).girdap(X2, Rr[1], -.55*ara(t, a3+.3, a3+5)-.9*bt, 420).bas(E2)
    O = ustune(A, E1)
    if bt > 0:                                                                                                                         # su kıyıdan içeri yürür
        s = 1-.40*bt; dd = bt**1.25; E2 = _dibe(E2, S, X2, Rr[1], s, dd, t)
    O = ustune(O, E2); u = Kat(S); d = u.c; r = _rs(7)
    if bt > 0:
        ye = 455*(1-ara(t, a3-.3, a3+5.2)); n = 7
        for i in range(n):                                                                                                             # kapanan halka dalgalar
            R_ = ye+i*78+10*math.sin(t*1.4+i)
            if R_ < 14: continue
            for j in range(3): a0 = j*120+i*37+t*(9 if i % 2 else -7); P = [((R_+15*math.sin(th*4+i+t*1.3))*math.cos(th)+X2, (R_+13*math.sin(th*3+i*2-t))*math.sin(th)+Rr[1]) for th in np.linspace(math.radians(a0), math.radians(a0+104), 18)]; d.drawPath(serit(P, (.5, 50-4.6*i, .5), 40), boya('dalga', AKSAM if i % 2 else GECE, .8, 20*i, t*20, 0)); d.drawPath(serit(P, (.3, 5-.4*i, .3), 40), duz('krem' if i % 2 else 'acik', .8-.4*bt))
        for i in range(46):                                                                                                            # batandan yükselen kabarcıklar, son ışıklar
            q = (t*.22+r.random()) % 1; an = r.uniform(0, 6.283); R2 = r.uniform(10, 300)*(1-.45*bt); X = X2+R2*math.cos(an)+12*math.sin(t*1.5+i); Y = Rr[1]+R2*math.sin(an)-70*q; ciz(d, daire(X, Y, 3+9*q), 'acik', 1.6, .8*math.sin(q*math.pi)*min(1, bt*5)*(1-.6*bt))
        for i in range(5): f = max(0, math.sin(t*1.3+i*2.4))**4*(1-bt)*min(1, bt*6); f > .03 and isik_hale(d, X2+110*math.cos(i*2.2), Rr[1]+90*math.sin(i*2.2)+40*bt, 90, 'isik', .8*f)
        q = ara(t, a3+.6, a3+2.); x = X2+430-560*ara(t, a3+1, a3+8); y = Rr[1]-90+190*ara(t, a3+1, a3+8)+9*math.sin(t*1.7); q > 0 and gemi(d, x, y, 2.0*q, 'krem', 'toprak', 'nar', t, 3, False, a=9*math.sin(t*1.5))             # geriye bir yelken kalır
    yg = ara(t, sl-.3, sl+.6)*(1-ara(t, a3+4.5, a3+7.5))
    if yg > 0:                                                                                                                           # yağmur: suda açılan ince halkalar ve eğik çizgiler
        for i in range(int(120*yg)):
            ph = (t*1.15+r.random()) % 1; cy_ = int(t*1.15+i*.37); rr = _rs(i*977+cy_*13); X, Y = rr.uniform(0, W), rr.uniform(0, H)
            if ph < .34: v = ph/.34; ince(d, [(X+90*(1-v), Y-260*(1-v)), (X+90*(1-v)-22, Y-260*(1-v)+64)], 'acik', (.3, 2.2, .3), .75)
            else: v = (ph-.34)/.66; ciz(d, daire(X, Y, 4+30*v, (4+30*v)*.8), 'krem', 2.2*(1-v)+.3, .8*(1-v))
    O = ustune(O, u.al()); return O[..., :3].copy()
def _er(c, x, y, k, i, t):
    """uzaktan savaşçı: miğfer, kalkan, mızrak"""
    c.save(); c.translate(x, y); c.scale(k, k); s = 1.6*math.sin(t*1.7+i); c.drawPath(serit([(25+s, -196), (21, 10)], (2, 3, 3), 8), duz('toprak')); c.drawPath(yol([(25+s, -224, 1), (18+s, -198), (25+s, -188), (32+s, -198)]), duz('tunc')); koy(c, yol([(-30, 40, 1), (-27, -60), (-10, -84), (10, -84), (27, -60), (30, 40, 1)]), duz(('kiremit', 'bal', 'asi', 'zeytin')[i % 4]), [('krem', 3)], ('toprak', 1.4)); koy(c, daire(0, -104, 19, 23), duz(('ten', 'ten2')[i % 2])); koy(c, yol([(-23, -100, 1), (-24, -122), (-8, -138), (12, -136), (24, -120), (23, -106, 1), (6, -112), (-8, -108)]), duz('tunc'), [('bal', 3)], ('is_', 1.2)); c.drawPath(serit([(-20, -120), (-4, -152), (20, -150), (32, -116)], (3, 10, 10, 2), 18), duz('gulbahar')); kalkan(c, -4, -28, 38, i); c.restore()
def ordu(k, t):
    """toprak dalga gibi yürür, sıra sıra kapanır"""
    c = k.c; a, b = Z['E04']; tp = kel('E04', 'Atina'); en = b+2.2; c.drawPaint(boya('sal', ('lacivert', 'civit', 'mor', 'mavi', 'gece'), 1.7, 0, t*9)); isik_hale(c, 960, 250, 700, 'gul', .30); z = 1.10-.08*ara(t, a-1, en); c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    TP = [('kum', 'bal', 'kiremit', 'toprak', 'zeytin'), ('kiremit', 'toprak', 'bal', 'asi', 'kum'), ('bal', 'kum', 'zeytin', 'kiremit', 'toprak'), ('toprak', 'kiremit', 'kum', 'bal', 'asi'), ('kum', 'kiremit', 'bal', 'toprak', 'zeytin')]
    for s in range(5):                                                                                                                 # arkadan öne: beş toprak sırtı, aralarında dört sıra
        y = 380+s*148; bz = 1+.22*s; kay = 26*math.sin(t*.8+s*1.4)*ara(t, a-.6, a+1); f = lambda x: y+(16+5*s)*math.sin(x*.0052+s*1.7+t*.55*(1 if s % 2 else -1))+7*math.sin(x*.013+s+t*.9)
        koy(c, yol([(x, f(x)) for x in range(-140, 2081, 90)]+[(2080, 1300, 1), (-140, 1300, 1)]), boya('iri', TP[s], .9*bz, 0, kay*3, y+s*77), [('krem', 6+s), (TP[s][0], 3)], ('toprak', 1.6))
        if s == 4: break
        n = 13-2*s; yy = y+148
        for i in range(n):
            x = 70+(i+.5*(s % 2))*1880/(n-.4); g = adim(t, tp-.35+.30*(3-s)+.13*((i*5) % n), tp+1.7+.30*(3-s)+.13*((i*5) % n)); q = yumusak(g)
            if q >= 1: continue
            ez = f(x)+2; c.save(); c.clipRect(skia.Rect.MakeLTRB(x-140, 0, x+140, yy+60)); c.translate(0, 0); _er(c, x, ez+82*bz*1.02+q*330*bz*.96, 1.02*bz, i+s*3, t); c.restore()
    c.restore(); u = Kat(k.S)
def dip(k, t):
    """denizin dibi: altınla toprak yan yana yatar, sonra ayırt edilmez"""
    S = k.S; a, b = Z['E05']; am = kel('E05', 'Ama'); hk = kel('E05', 'Haklıydılar'); kz = kel('E05', 'kazandılar'); sn = kel('E05', 'sonra'); v = ara(t, am-.4, b+1.4); z = 1.16-.16*ara(t, a-1, b)
    g1 = Kat(S); g1.c.drawPaint(boya('gelgit', ('altin', 'zirnik', 'bal', 'isik', 'tunc'), 1.5, 0, 0, 60)); A = g1.al(); g2 = Kat(S); g2.c.drawPaint(boya('tarakli', ('toprak', 'bal', 'kum', 'toprak', 'tunc'), 2.0, 0, 0, 0)); B = g2.al()
    m = Harita(S); m.kamera(960, 540, z); m.girdap(960, 560, 2.3*v, 620); m.girdap(430, 330, -1.3*v, 330); m.girdap(1500, 800, -1.5*v, 360); m.tarak(8, 150, 0, 120*v, 34)
    e = 1120-.33*m.y+15*np.sin(m.y*.046); M = np.clip((m.x-e)/3+.5, 0, 1).astype(f32); O = karistir(m.bas(A), m.bas(B), M); ed = np.exp(-((m.x-e)/9)**2)[..., None]; O = np.clip(O*(1-ed)+np.array((*rgb('krem'), 255), f32)*ed, 0, 255).astype(np.uint8)
    q = Kat(S); c = q.c; bt = ara(t, sn-.2, b+1.8); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540)
    def iner(t0, x, y, aci, ne):                                                                                                         # suda sallanarak iner, değince çamur kalkar
        u = adim(t, t0, t0+2.1); v = 1-(1-u)**1.8; p_ = adim(t, t0+1.75, t0+3.4)
        if u <= 0: return
        if p_ > 0: [koy(c, daire(x+f*(60+190*cik(p_))*(.6+.4*(j % 2)), y+88-46*math.sin(p_*2.6)*(.5+.25*j), (30+16*j)*(1+p_)*.8, (15+7*j)*(1+p_)*.7), duz(('bal', 'kum', 'toprak')[j % 3], .55*(1-p_))) for j in range(3) for f in (-1, 1)]
        c.save(); c.translate(x+58*math.sin(u*8.5)*(1-v), y-(y+320)*(1-v)); c.rotate(aci+46*math.sin(u*7.)*(1-v)); ne(); c.restore()
    def tac_(): koy(c, yol([(-150, 70, 1), (-176, -66, 1), (-92, -8), (-56, -118, 1), (0, -24), (56, -118, 1), (92, -8), (176, -66, 1), (150, 70, 1), (0, 96)]), boya('kumlu', ALTIN, .6), [('isik', 9), ('toprak', 3)], ('is_', 3)); [koy(c, daire(x, 34, 13), duz('nar'), [('gul', 3)], ('tunc', 1)) for x in (-92, 0, 92)]
    def kupa(): koy(c, yol([(-62, -70, 1), (-56, 10), (-14, 46), (-12, 84), (-44, 100, 1), (44, 100, 1), (12, 84), (14, 46), (56, 10), (62, -70, 1), (0, -58)]), boya('kumlu', ALTIN, .5), [('isik', 7), ('toprak', 3)], ('is_', 3)); c.drawPath(serit([(-58, -30), (0, -20), (58, -30)], (11, 12, 11), 14), duz('nar')); [ciz(c, cizgi([(f*56, -44), (f*98, -34), (f*84, 14), (f*46, 20)]), 'altin', 10) for f in (-1, 1)]
    def migfer_(kk=1.7): c.scale(kk, kk); koy(c, yol([(-37, -30), (-38, -52), (-14, -80), (18, -80), (44, -54), (50, -12), (60, 26), (38, 20), (28, 2), (4, -18), (-12, -28)]), boya('hafif', ('tunc', 'bal', 'altin', 'kiremit', 'tunc'), .3), [('isik', 4.6), ('tunc', 3), ('krem', 1)], ('is_', 1.4)); koy(c, yol([(-24, -72), (0, -104), (40, -96), (66, -56), (70, -14, 1), (52, -50), (24, -78)]), boya('sacak', ('nar', 'gulbahar', 'mercan', 'is_', 'nar'), .22, 40, 0, 0, goz=0), [('gulbahar', 3)], None)
    iner(a-1.1, 520, 640, -16, tac_); iner(a+.3, 300, 850, 62, kupa); isik_hale(c, 1290, 520, 190, 'isik', .65*(gecis_(t, hk, kz+1.4)))
    iner(am-.5, 1360, 560, 6, lambda: kalkan(c, 0, 0, 178, 3, .93)); [iner(am+.25+i*.55, x_, y_, ac_, lambda: migfer_(k_)) for i, (x_, y_, ac_, k_) in enumerate(((1050, 890, -38, 1.75), (1450, 985, 20, 1.8), (1785, 700, -64, 1.7)))]
    for i, (x0, y0, h_) in enumerate(((-120, 260, 95), (-420, 330, 82), (2100, 190, -74), (2350, 420, -88))):                            # balıklar geçer: dipte hayat sürer
        x_ = x0+h_*(t-a+1); f = -1 if h_ < 0 else 1; y_ = y0+16*math.sin(t*1.1+i); k2 = 1.5; koy(c, yol([(x_+44*f*k2, y_), (x_+8*f*k2, y_-16*k2), (x_-26*f*k2, y_-3), (x_-48*f*k2, y_-(16+4*math.sin(t*7+i))*k2, 1), (x_-42*f*k2, y_), (x_-48*f*k2, y_+(16+4*math.sin(t*7+i))*k2, 1), (x_-26*f*k2, y_+3), (x_+8*f*k2, y_+16*k2)]), duz('acik'), [('krem', 3)], ('civit', 1.4)); c.drawPath(daire(x_+26*f*k2, y_-3, 3.4), duz('is_'))
    c.restore(); O = ustune(O, q.al())
    if bt > 0: O = Harita(S).girdap(960, 600, 1.5*bt, 560).tarak(0, 92, 18*bt, 210*bt, 24).tarak(90, 116, 0, 70*bt, 22).bas(O)                       # taç da kalkan da aynı çamura taranır
    x, y = m.w, m.h; X, Y = np.meshgrid(np.linspace(0, W, x, dtype=f32), np.linspace(0, H, y, dtype=f32)); isik = .60+.36*np.exp(-((X-960-240*math.sin(t*.25))/620)**2)+.10*np.sin(X*.006+Y*.002+t*.8)*np.sin(X*.0023-t*.5); isik = isik*(1-.42*ara(t, sn, b+1.5)); C = np.array((*rgb('mavi'), 255), f32)*.62; O = O.astype(f32)*isik[..., None]+C*(.40+.16*(Y/H))[..., None]*(1-.2*ara(t, sn, b+1.5)); return np.clip(O[..., :3], 0, 255).astype(np.uint8)
def dag(k, t):
    """dağda kalan: aynı çoban, aynı üç koyun; kalkan artık yalaktır"""
    c = k.c; a, b = Z['E06']; ad = kel('E06', 'Kahramanların'); ne = kel('E06', 'Ne'); gokyuzu(c, t, ('krem', 'gul', 'acik', 'beyaz', 'gumus'), 1.8); isik_hale(c, 420, 330, 620, 'isik', .7); z = 1.12-.12*ara(t, a-1, b); c.save(); c.translate(960, 620); c.scale(z, z); c.translate(-960, -620)
    dalgalar(c, t, 610, n=3, dy=74, hiz=.6); [koy(c, yol([(x-w, 650, 1), (x-w*.5, 604), (x, 575-h), (x+w*.5, 606), (x+w, 650, 1)]), duz(kar('fistik', 'acik', .45)), [('krem', 5)]) for x, w, h in ((180, 170, 20), (520, 90, 0))]
    koy(c, yol([(330, 1300, 1), (420, 930), (640, 800), (930, 745), (1250, 720), (1560, 735), (1840, 700), (2060, 690), (2060, 1300, 1)]), boya('iri', ('fistik', 'zeytin', 'kum', 'bal', 'yesil'), 1.35, 10, 0, 0), [('krem', 11), ('zeytin', 5)], ('yesil', 2)); zeytin(c, 1690, 735, 6.4, s=4); r = _rs(3)
    for i in range(30): x = r.uniform(640, 1900); y = r.uniform(830, 1060); [koy(c, daire(x+7*math.cos(q*1.257), y+7*math.sin(q*1.257), 5), duz(('nar', 'beyaz', 'gul', 'zirnik')[i % 4])) for q in range(5)]; c.drawPath(daire(x, y, 3.6), duz('altin'))
    coban_(c, 1440, 800, 7.2, t); u = adim(t, ad-.6, ad+2.3); x = 2050-470*u; insan(c, x, 818, 4.7, 'nar', t*2.0 if u < 1 else t, 2, 1.1 if u < 1 else 0, True, sac='toprak')
    X, Y = 1010, 902; c.save(); c.translate(X, Y); koy(c, yol([(-206, -10), (-168, 52), (0, 84), (168, 52), (206, -10)]), boya('bulbul', ('bal', 'kum', 'kiremit', 'krem', 'asi'), 1.2, 120, 80, -60), [('tunc', 10), ('isik', 4)], ('is_', 2)); koy(c, daire(0, -12, 214, 62), duz('tunc'), [('isik', 6)], ('is_', 2)); koy(c, daire(0, -11, 188, 49), boya('bulbul', ('bal', 'kum', 'kiremit', 'krem', 'asi'), 1.2, 120, 80, -60), [('toprak', 4)]); p = daire(0, -2, 150, 33); c.save(); c.clipPath(daire(0, -11, 188, 49), True); koy(c, p, boya('dalga', DENIZ, .4, 0, t*20), [('krem', 3)]); c.restore(); c.drawPath(serit([(-62, -36), (-30, -70), (34, -72), (64, -38)], (7, 11, 11, 7), 24), duz('is_')); c.drawPath(serit([(-62, -37), (-30, -72), (34, -74), (64, -39)], (4, 7.5, 7.5, 4), 24), duz('asi')); iç = 3; [ciz(c, daire(-96+iç*8, -4, 14+30*((t*.7+i/3) % 1), (14+30*((t*.7+i/3) % 1))*.24), 'krem', 1.8, 1-((t*.7+i/3) % 1)) for i in range(3)]; c.restore()
    for i, (x, y, kk, tr) in enumerate(((742, 905, 7.4, False), (1300, 922, 7.8, True), (640, 990, 7.0, False))): dy = 5*math.sin(t*2.2+i)*(i < 2); koyun(c, x, y+dy*.4, kk, t, i, tr)
    c.restore()
def siir(k, t):
    """satırlar yazıldıkça dalga olur; sayfanın yarısında durur"""
    c = k.c; a, b = Z['F01']; bs = kel('F01', 'Başladı'); yr = kel('F01', 'yarım'); c.drawPaint(boya('hafif', ('krem', 'acik', 'mavi', 'acik', 'gumus'), 1.7, 15, 200, 80)); z = 1+.05*ara(t, a-1, b+1); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); c.save(); c.rotate(-1.4, 960, 540)
    koy(c, yol([(250, 60, 1), (1570, 60, 1), (1570, 1010, 1), (250, 1010, 1)]), boya('kumas', ('krem', 'su', 'kum', 'krem', 'su'), 1.2, 0, 0, 0, goz=0), [('kum', 8), ('krem', 3)], ('bal', 3)); [(koy(c, dik(210, y-26, 1400, 52, 26), boya('kumas', ('kum', 'bal', 'krem', 'toprak', 'kum'), .6, 90, 0, y, goz=0), [('krem', 6), ('bal', 3)], ('toprak', 2)), [koy(c, daire(q, y, 18), duz('toprak'), [('bal', 4)], ('is_', 1)) for q in (190, 1630)]) for y in (60, 1010)]
    T0 = a-.7; T1 = yr+.15; top = 3.45; g = top*max(0, min(1, (t-T0)/(T1-T0))); uc = (340, 200)
    for i in range(4):
        v = min(1, g-i)
        if v <= 0: break
        if i > 0:                                                                                                                        # kalem kalkar, öteki satırın başına yürür
            if v < .17: q = yumusak(v/.17); uc = (1470-1130*q, 68+i*128+128*q-46*math.sin(math.pi*q)); break
            v = (v-.17)/.83
        y = 200+i*128; X1 = 340+1130*v; dl = ara(t, T0+(i+.55)*(T1-T0)/top, T0+(i+1.7)*(T1-T0)/top) if i < 3 else 0; r = _rs(i+4); x = 340
        if dl > 0:                                                                                                                       # satır denize döner
            f = lambda q: y+dl*19*math.sin(q*.0105+t*1.3+i*1.8); P = [(q, f(q)) for q in np.linspace(330, max(360, X1), 26)]; c.saveLayerAlpha(None, int(255*dl)); c.drawPath(serit([(q, w+16) for q, w in P], (2, 34, 38, 34, 2), 60), boya('dalga', DENIZ, .6, 0, t*26, y)); c.drawPath(serit(P, (1, 5, 6, 5, 1), 60), duz('krem')); i == 1 and gemi(c, 900+30*math.sin(t*.4), f(900)+8, 2.6*dl, 'krem', 'toprak', 'nar', t, 2); c.restore()
        while x < X1:
            w = r.uniform(26, 74); n = max(2, int(w/15))
            for j in range(n):
                q = x+j*w/n
                if q > X1: break
                yy = y+dl*19*math.sin(q*.0105+t*1.3+i*1.8); h = r.uniform(12, 30); ince(c, [(q, yy+4), (q+4, yy-h), (q+9, yy-h*.3), (q+13, yy+3)], 'civit', (1.2, 3.6, 1.6), 1-.92*dl)
            x += w+22
        uc = (X1, y-4)
    c.restore(); bk = ara(t, yr+.35, yr+1.7); q = _rs(1); kalem(c, uc[0]+900*bk, uc[1]+(8*math.sin(t*17) if g < top else 0)-260*bk, -38, 1.15, 'solon', t); c.restore()
KIM['adam'] = dict(ten='ten2', sac=('is_', 'toprak', 'asi', 'mor', 'is_'), sakal=.7, sacb='kisa', bez=('turkuaz', 'yesim', 'krem', 'acik', 'turkuaz'), kenar='krem', yas=.3)
def canak(c, x, y, k, t, u=1., parla_=0.):
    """içinde küçük ada yüzen çanak"""
    c.save(); c.translate(x, y); c.scale(k, k); koy(c, yol([(-150, -4), (-128, 58), (-52, 92), (52, 92), (128, 58), (150, -4)]), boya('kumlu', ('kiremit', 'asi', 'bal', 'altin', 'toprak'), .5), [('bal', 7), ('krem', 3)], ('toprak', 2)); koy(c, daire(0, 0, 154, 46), duz('krem'), [('altin', 4)], ('toprak', 2)); p = daire(0, 0, 140, 37); c.save(); c.clipPath(p, True); c.drawPaint(boya('dalga', DENIZ, .42, 0, t*22)); c.restore(); parla_ > 0 and isik_hale(c, 0, -40, 210, 'isik', .7*parla_)
    if u > 0: c.save(); c.translate(0, -4+2*math.sin(t*1.6)); c.scale(.26*u, .10*u); halkali(c, t, saray_=0, evler=0, fil_=0, gemi_=0, sur=0); c.restore(); c.save(); c.translate(0, -8+2*math.sin(t*1.6)); c.scale(u, u); saray(c, -26, 2, .62, 2, 'krem', 'gulbahar'); saray(c, 28, 2, .62, 2, 'krem', 'gulbahar'); tapinak(c, 0, 4, .9, 'krem', 'altin'); c.restore()
    c.restore()
def el_ele(k, t):
    """hikâye elden ele: çanak soldan sağa yürür"""
    c = k.c; a = Z['F02'][0]; dk = kel('F02', 'Doksanına'); cam = 1500*yumusak((t-a+.9)/(dk-a+.5)); c.drawPaint(boya('kumas', ('bal', 'kum', 'krem', 'kiremit', 'bal'), 2.0, 90, -cam*.4, 0)); isik_hale(c, 960, 430, 760, 'isik', .55)
    X = [380, 1040, 1700, 2360, 3020]; KM = ['solon', 'adam', 'kadinz', 'k0', 'k3']; cx = 640+cam*1.14; y = 640; h = lambda q: y-46*abs(math.sin((q-640)/330*math.pi/2))
    for i in range(5):
        x = 640+i*660-330-cam*1.0; yk = 1 if i % 2 else -1
        for sd, yn in ((0, -1), (1, 1)): pass
    s = cx-cam; Y = h(cx)+6*math.sin(t*1.5)
    for i, q in enumerate(np.arange(-1, 6)):                                                                                           # sırayla uzanan eller
        xh = 640+q*560-cam*(1.14-1.14*0); d = (xh-(s))/300; g = max(0, 1-abs(d)*.60)
        kim = ('k5', 'solon', 'k1', 'k3', 'k0', 'k5', 'k2')[i]; alt = i % 2; g = yumusak(min(1, g*1.7))
        if g <= 0: continue
        yo = -1 if xh < s else 1; uz = max(0, abs(d)-.55); tx = s+yo*(150+230*uz); ty = Y+50-40*uz; ox = xh+(-500 if yo < 0 else 500); oy = 1220 if alt else 1180; X_ = ox+(tx-ox)*g; Y_ = oy+(ty-oy)*g; c.save(); c.translate(X_, Y_); c.scale(-2.2*yo, 2.2) if yo < 0 else c.scale(2.2, 2.2); c.scale(1, 1); kol(c, kim, (300, 330), (0, 0), -1, L=(230, 215), w=(48, 36, 25), poz='tut', elk=1.25); c.restore()
    canak(c, s, Y, 1.5, t)
KIM['genc'] = dict(KIM['cocuk'], sac=('toprak', 'is_', 'asi', 'bal', 'toprak'), sakal=.55, sacb='kisa', genc=0, yas=.35)
def torun(k, t):
    """doksanlık adam ile on yaşındaki çocuk: tekrar, tekrar. Sonra çocuk büyür, adam gider, resim kalır."""
    yl = kel('F02', 'Yıllar'); u = adim(t, yl-.1, yl+1.9); A = None
    if u < 1: m = Kat(k.S); _torun(m.c, t, 0); A = m.al()[..., :3].copy()
    if u <= 0: return A
    m = Kat(k.S); _torun(m.c, t, 1); B = m.al()[..., :3].copy()
    if u >= 1: return B
    x, y = _izgara(m.w, m.h, k.S); e = 1190-1400*u+22*np.sin(x*.006+t*1.6)+11*np.sin(x*.017-t*2.2); z_, X_, Y_ = _torun_kam(t); e0 = (1190-1400*u-540)/z_+Y_; bs = max(0, min(1, (650-e0)/34)); M = np.clip((y-e)/3+.5, 0, 1)
    if bs > 0: g = Kat(k.S); c = g.c; c.translate(960, 540); c.scale(z_, z_); c.translate(-X_, -Y_); _genc(c, t); A = ustune(np.dstack([A, np.full(A.shape[:2], 255, np.uint8)]), (g.al()*bs).astype(np.uint8))[..., :3].copy()      # su boyuna varınca baş bir kerede değişir: yarım yüz kalmaz
    O = karistir(A, B, M.astype(f32)); q = np.exp(-((y-e-6)/6)**2)[..., None]*.9; return np.clip(O*(1-q)+np.array(rgb('krem'), f32)*q, 0, 255).astype(np.uint8)                       # yıllar su gibi yükselir: çocuk ayaktan başa adam olur
def _genc(c, t): yarim(c, 'genc', 1430, 382, 2.3, False, t, 1, egik=-7, kas=.35, bak=-.75)
def _torun_kam(t): yl, b = kel('F02', 'Yıllar'), Z['F02'][1]; g = ara(t, yl-.3, b+1.4); return 1.02+.30*g, 960+130*g, 540+50*g
def _torun(c, t, son):
    b = Z['F02'][1]; dk = kel('F02', 'Doksanına'); on = kel('F02', 'on yaşındaki'); tk = kel('F02', 'Çocuk'); yl = kel('F02', 'Yıllar'); z, X, Y = _torun_kam(t); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-X, -Y); c.drawPaint(boya('kumas', ('gul', 'krem', 'mercan', 'krem', 'gul') if not son else ('acik', 'krem', 'mavi', 'gumus', 'acik'), 2.0, 90, 0, 0)); isik_hale(c, 930, 560, 820, 'isik', .6)
    koy(c, yol([(-60, 950), (960, 930), (1980, 950), (1980, 1300, 1), (-60, 1300, 1)]), boya('tas', ('kum', 'bal', 'krem', 'kiremit', 'kum'), .9), [('krem', 7)]); n = [tk+.1, tk+.95, tk+1.75]; pul = sum(math.exp(-((t-q-.15)/.22)**2) for q in n) if not son else 0; can = ara(t, on-.9, on+1.) if not son else 1.; g = ara(t, yl, b+1) if son else 0
    if not son: yarim(c, 'dede', 470, 330, 2.35, True, t, 0, egik=5+2*math.sin(t*.6), kas=.3, bak=-.4, agiz=.4*max(0, math.sin(t*9))*max(ara(t, on-.8, on)*(1-ara(t, tk-.3, tk)), ara(t, tk+2.1, tk+2.4)*(1-ara(t, yl-.4, yl))))
    if son: _genc(c, t)
    else: yarim(c, 'cocuk', 1430, 452, 2.15, False, t, 1, egik=-8-4*pul, kas=.5+.4*pul, goz_=1.1, bak=-.75, agiz=.5*pul)
    canak(c, 955, 800, 1.7, t, can*(1-.55*pul)+.10*pul, .4+.5*can+.3*g)
    if not son:
        c.save(); c.translate(470, 330); c.scale(-2.35, 2.35); kol(c, 'dede', (-46, 206), (-116-14*can, 236-26*can*math.sin(t*1.1)), -1, L=(66, 64), w=(34, 25, 17.5), poz='acik', ela=-20, elters=True, er=.34); c.restore()
        c.save(); c.translate(1430, 452); c.scale(2.15, 2.15); kol(c, 'cocuk', (-34, 196), (-88-34*pul, 214-20*pul), -1, L=(58, 54), w=(29, 21, 15), poz='acik', ela=-30-14*pul, er=.34); c.restore()
    if son: c.save(); c.translate(1430, 382); c.scale(2.3, 2.3); kol(c, 'genc', (-40, 204), (-98, 212+3*math.sin(t*1.2)), -1, L=(58, 54), w=(33, 24, 17), poz='acik', ela=-26, er=.34); c.restore()
    c.restore()
def platon(k, t):
    """köprüler, kanallar, duvarlar; ölçüsüyle. Sonra kalem durur."""
    c = k.c; a, b = Z['F03']; kp = kel('F03', 'Köprüleri'); tm = kel('F03', 'Tam'); ks = kel('F03', 'kesiliyor'); ne = kel('F03', 'Nerede'); u = .02+.98*max(0, min(1, (t-a-1.0)/(tm+.6-a-1.0))); g = ara(t, ne-.4, b+1.6); z = 1+.40*g; c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960+330*g, -540-60*g)
    c.drawPaint(boya('kumas', ('bal', 'kum', 'kiremit', 'toprak', 'bal'), 2.0, 90, 0, 0)); isik_hale(c, 760, 480, 900, 'isik', .55); n = 1.6*math.sin(t*1.35+2.1)
    yarim(c, 'platon', 1580, 268, 2.5, False, t, 1, egik=5-3*ara(t, ks-.2, ks+.8), kas=.2-.3*ara(t, ks, ks+1), bak=-.8*(1-ara(t, ks, ks+.8)))
    c.save(); koy(c, yol([(80, 90, 1), (1270, 130, 1), (1330, 1130, 1), (-60, 1130, 1)]), boya('kumas', ('krem', 'su', 'kum', 'krem', 'su'), 1.3, 0, 0, 0, goz=0), [('kum', 9), ('krem', 4)], ('bal', 3)); r = _rs(6)
    X, Y, K_ = 740, 610, 1.62; uc = plan(c, X, Y, K_, u, 'civit', True, 7., t) or (X+54*K_, Y); q = ara(t, tm-.3, tm+1.2)*1.
    for i in range(6):                                                                                                                   # savaş başlayacaktır: gemilerin yalnız çizgisi
        v = adim(t, tm-.1+i*.18, tm+.6+i*.18)
        if v <= 0: continue
        x, y = 190+(i % 2)*92, 250+(i//2)*104; [ciz(c, cizgi(P[:max(2, int(len(P)*(v-v0)/v1+.99))]), 'civit', 3.4) for P, v0, v1 in (([(x-34, y, 1), (x-22, y+15), (x+20, y+15), (x+36, y-4, 1)], 0, .4), ([(x-18, y-6), (x-11, y-22), (x-20, y-38), (x+18, y-38), (x+27, y-22), (x+20, y-6), (x-18, y-6)], .4, .5), ([(x+1, y-6), (x+1, y+12)], .9, .1)) if v > v0 and (i < 5 or v0 == 0)]      # gövde, yelken, direk: yarım çizim hiçbir anda haç gibi durmaz
    c.restore(); bs = ara(t, ks+.1, ks+1.2); w = ara(t, tm-.4, tm+.2); f_ = min(5, max(0, (t-tm+.1)/.18)); i = min(4, int(f_)); f_ = yumusak(f_-i); gx, gy = [p*(1-f_)+q_*f_ for p, q_ in zip((190+(i % 2)*92, 250+(i//2)*104), (190+((i+1) % 2)*92, 250+((i+1)//2)*104))]; hx, hy = uc[0]*(1-w)+gx*w, uc[1]*(1-w)+gy*w
    kalem(c, hx+(1090-hx)*bs, hy+(930-hy)*bs+3*math.sin(t*14)*(1-bs), -34, 1.05, 'platon', t, omuz=(1505, 850), er=.42); c.restore()
def ekle(ek):
    z, k = Z, kel
    ek('felaket', felaket, z['E01'][0]-1.0, 'kap', 2.4, x=1034, y=975, rx=467, ry=112, ters=True, par=.10); ek('batis', s_h.batis, k('E02', 'seller')+.1, 'erit', 1.0, par=.05); ek('ordu', s_h.ordu, z['E04'][0]-1.0, 'bat', 1.8, par=.06); ek('dip', dip, z['E05'][0]-.7, 'bat', 1.9, par=.05); ek('dag', dag, z['E06'][0]-1.5, 'bat', 2.6)
    ek('siir', siir, z['F01'][0]-1.2, 'kap', 2.2, x=1010, y=900, rx=150, ry=33, ters=True); ek('el_ele', el_ele, z['F02'][0]-.6, 'tarak', 2.0, aci=0); ek('torun', torun, k('F02', 'Doksanına')-.5, 'damla', 1.7, x=960, y=700, esnek=.2); ek('platon', platon, z['F03'][0]-.8, 'kap', 2.2, x=782, y=817, rx=314, ry=83, ters=True)
