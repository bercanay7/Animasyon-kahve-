"""O11, O06, son: güzel resim bir örtü gibi kalkar; altında o gece. İşlenen satır yarım kalır, son sözün yeri boş (teyel). Kamera açılır: o gece, bütün ülkenin içinde küçük bir resimdir."""
from ortak import *
from yardim import *
from s_h import kf
import s_j, s_o, ulke
from s_k import koy_resim
from ulke import TUM_KAM, TUM_L
K = lambda s, son=False: ykel('O11', s, son)
K6 = lambda s, son=False: ykel('O06', s, son)
def T0(): return y0('O11')-1.4
def TP(): return K('o geceye')-.30                                                         # örtü kalkar
def TPs(): return TP()+1.5
def TC(): return y1('O06')+2.6                                                             # kamera açılır
def TCs(): return TC()+6.4
GX_, GY_, GW = 2330, 1000, 640                                                             # gecenin ülke içindeki yeri (dünya)
def pano(t, S, k, bak=None):
    s_o.PK[:] = [k, bak or (.35*math.sin(t*.7), .05)]
    try: return s_o.pano_o(kel('O05', 'Taht')+.6+.2*math.sin(t*.8), S)
    finally: s_o.PK[:] = [None]
def pkam(t): u = sm(t, T0()+.6, TP()+.6); return (lerp(TUM_KAM[0], 2170, u), lerp(TUM_KAM[1], 930, u), math.exp(lerp(math.log(.5), math.log(.66), u)))
KUT = dik(1042, 108, 1600, 230, 10)
def gece(t, S):
    """O gecenin ışıklı karesi: iki kardeş, bekleyen tahtırevan; üstte yarım kalan satır."""
    q = kf(t, (TP()-.1, (548.42,)), (K('getirdiler')+.2, (548.98,)), (9e9, (548.98,)))[0]+.035*math.sin(t*1.3)*sm(t, K('getirdiler'), K('getirdiler')+1.); v = ln(t, TP(), TC()+4); s_j.KAM_[0] = (2120+40*v, 868+14*v, 1.25+.14*v)
    try: A, L, _ = s_j.sahne(q, S)
    finally: s_j.KAM_[0] = None
    U = Bez(S, saydam=True); u = ln(t, K('gece')-.28, K('onu', True)+.25) if False else ln(t, y0('O11')+(K('gece')-y0('O11'))-.30, y1('O11')+.15); yz = K('Musa')
    a = K('O gece')-.10; u = ln(t, a, y1('O11')+.10)
    if u > 0:
        yazi(U, 'O gece onu', 372, 206, 138, rgb('f6e7c0'), u, 'atlas', 60, orta=False, kont=rgb('fff8e0')); w = sm(t, y1('O11')+.05, y1('O11')+.7)
        if w > 0: U.kat(w); U.dikis(KUT, SIYAH, 26, 18, 10, .35, .8); U.dikis(KUT, rgb('fff0c4'), 26, 18, 6.5, 1., 2.6); U.restore()
        # iğne: satırla yürür, durur, boş yerin başına saplanır
        d = y1('O11')+.10; X = lerp(382, 1012, ln(t, a, d)) if t < d else 1012; Y = 190+(16*math.sin(t*17) if t < d else 0); g = sm(t, K6('Bu')-.35, K6('sen')); s1 = sm(t, d, d+.9)*(1-g); X = lerp(X, 1084, g); Y = lerp(Y, 166, g); X += 6*math.sin(t*1.7)*s1; an = lerp(-.62, -.95, g)+.10*math.sin(t*1.7)*s1; Le = 286; ex, ey = X-math.sin(an)*(Le-14), Y+math.cos(an)*(Le-14); r = 10*math.sin(t*1.5)
        U.ip(egri([(min(X, 962), 212), (min(X, 962)+26, 250+r*.5), (lerp(min(X, 962), ex, .62), ey-64), (ex-26, ey-26+r*.4), (ex, ey)], False), rgb('c8222e'), 11, min(1, u*4), 7., .5); igne(U, X, Y, Le, an, 17, (244, 238, 222), h=150)
        el = sm(t, K6('Bu')-1.0, K6('Bu')-.35)*(1-sm(t, K6('söyle', True)+.25, K6('söyle', True)+1.3))
        if el > 0: hx, hy = ex+6+1100*(1-el), ey+6-60*(1-el); cig_kol(U, [(hx+1250, hy-150), (hx+560, hy-20), (hx+24, hy+4)], 138, 88, h=150, els=2.4, a=3.3)          # iki kardeşin yüzünün üstünden geçer
    L = dict(L); w = sm(t, a-.1, a+.6); L['nok'] = list(L['nok'])+([(960, 170, 420, 1050, tuple(w*c for c in (.62, .54, .40)))] if w > 0 else []); return isikla(ustune(A, U), L, 0., S)
def kare(t, S):
    if t < TP(): return isikla(pano(t, S, pkam(t)), TUM_L, 0., S)
    if t < TPs():                                                                          # güzel resim kalkar
        u = ln(t, TP(), TPs()); z_ = sm(t, TP()-.02, TP()+.13); e = 4*sm(t, TP(), TP()+.3); G = gece(t, S); R = pano(t, S, pkam(t)); B = Bez(S); B.parca(tum(), KEMIK, 'bez', 0, 1, 0); T_ = B.dizi(); A = koy_resim(T_, R, S, -e, -e, W+2*e, H+2*e, max(.001, u), golge=0.); P = np.asarray(isikla(A, TUM_L, 0., S)).astype(np.float32)
        K0 = koy_resim([np.zeros_like(p) for p in T_], [np.full_like(p, 255) if i != 1 else p*0 for i, p in enumerate(R)], S, -e, -e, W+2*e, H+2*e, max(.001, u), golge=0.)[0][..., :3].max(-1, keepdims=True).astype(np.float32)/255.
        m = np.clip(K0*2.2, 0, 1); go = cv2.GaussianBlur(m[..., 0], (0, 0), 34*S)[..., None]; return np.clip(np.asarray(G, np.float32)*(1-.55*go)*(1-m)+P*m, 0, 255).astype(np.uint8) if z_ >= 1 else np.clip((np.asarray(G, np.float32)*(1-.55*go)*(1-m)+P*m)*z_+np.asarray(isikla(R, TUM_L, 0., S), np.float32)*(1-z_), 0, 255).astype(np.uint8)
    G = gece(t, S)
    if t < TC(): return G
    v = sm(t, TC(), TCs()); z0, z1 = W/GW, .5; z = math.exp(lerp(math.log(z0), math.log(z1), v)); f = (1/z-1/z0)/(1/z1-1/z0); k = (lerp(GX_, TUM_KAM[0], f), lerp(GY_, TUM_KAM[1], f), z)
    A = pano(t, S, k, (.95, .12)); w, h = GW*z, GW*z*9/16; x, y = W/2+(GX_-k[0])*z-w/2, H/2+(GY_-k[1])*z-h/2; so = sm(t, YSON-3.4, YSON-1.5); s2 = sm(t, YSON-1.7, YSON-.25); L = dict(TUM_L)
    if w < W*.995: U = Bez(S, saydam=True); d = 26*z; U.parca(skia.Op(dik(x-d, y-d, x+w+d, y+h+d, 8), dik(x, y, x+w, y+h, 0), skia.PathOp.kDifference_PathOp), rgb('7c1a28'), 'kadife', 30, 9, 7); U.dikis(dik(x-d*.5, y-d*.5, x+w+d*.5, y+h+d*.5, 4), SAFRAN, 12, 9, 3.4, 1.); A = ustune(A, U)
    if so > 0: L = harman(L, isik_((-.42, -.72, .56), (0., 0., 0.), (0., 0., 0.), (0., 0., 0.), [], None, 1.0, ruz=.1), so)
    o = np.asarray(isikla(A, L, 0., S)).astype(np.float32); hh, ww = o.shape[:2]; M = np.float32([[w/W, 0, x*S], [0, h/H, y*S]]); G = np.asarray(G, np.float32); sc = w/W
    if sc < .7: n = max(1, int(1/sc)); G2 = cv2.resize(G, (int(ww/n), int(hh/n)), interpolation=cv2.INTER_AREA); M = np.float32([[w/W*ww/G2.shape[1], 0, x*S], [0, h/H*hh/G2.shape[0], y*S]]); G = G2
    r = cv2.warpAffine(G, M, (ww, hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); m = cv2.warpAffine(np.ones(G.shape[:2], np.float32), M, (ww, hh), flags=cv2.INTER_LINEAR)[..., None]; return np.clip(o*(1-m)+r*m*(1-s2)/np.maximum(m, 1e-3)*m, 0, 255).astype(np.uint8)
def olay(): return [(TP(), 'bez_kaldir', 1., 1.5)]
