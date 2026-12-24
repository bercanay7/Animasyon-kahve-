"""Kara gemi (K02-K03): 8x gövde (sK_gemi) + canlı çizilen kara yelken, flama, ateş sepeti, tayfa. Aynı gemi adanın arkasında direk ucu, burnu dönerken siluet, ateş yanınca tahtası ve yüzleri görünen gemi olur.
Gemi birimi: s_gemi'ninki (x 18..356, su çizgisi y=345, ana direk x=151, ön direk x=233, kıç x=18, burun x=355). Dünya: ayna=True iken burun SOLA bakar."""
from motor import *
import oyun as O
from s_K_gece import alevli
MILX, MILY = 176., 345.; KARA = (.050, .034, .026); GUM = np.array((.93, .84, .76), f32)
SEREN = {1: ((80., 113.), (220., 99.), (88., 112.), (212., 100.), 124., 24.), 2: ((186., 141.), (282., 129.), (192., 140.), (276., 130.), 92., 18.)}      # seren uçları, yelkenin üst köşeleri, boyu, şişkinliği
class Yer:
    """gemi biriminden dünyaya ve ekrana"""
    def __init__(s, kam, x, y, sc, rot=0., ayna=True): s.kam, s.x, s.y, s.sc, s.rot, s.yon = kam, x, y, sc, rot, (-1. if ayna else 1.); s.g = kam[2]*S*sc; s.c, s.n = math.cos(rot), math.sin(rot)
    def dunya(s, P): P = np.asarray(P, np.float64); u, v = (P[..., 0]-MILX)*s.sc*s.yon, (P[..., 1]-MILY)*s.sc; return np.stack([s.x+u*s.c-v*s.n, s.y+u*s.n+v*s.c], -1)
    def ek(s, P): X, Y, z = s.kam; return (s.dunya(P)-(X, Y))*z*S+(W/2, H/2)
def _doldur(F, P, renk, a=1., maske=None, E=None):
    p = 3; x0, y0, x1, y1 = max(0, int(P[:, 0].min())-p), max(0, int(P[:, 1].min())-p), min(W, int(P[:, 0].max())+p+1), min(H, int(P[:, 1].max())+p+1)
    if x1-x0 < 2 or y1-y0 < 2: return None
    m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); al = m.astype(f32)[..., None]*f32(a/255)
    if maske is not None: al = al*maske[y0:y1, x0:x1, None]
    f = F[y0:y1, x0:x1]; f *= 1-al; f += al*(renk if isinstance(renk, np.ndarray) and renk.ndim == 3 else np.asarray(renk, f32))
    if E is not None: E[y0:y1, x0:x1, 0] *= 1-al[..., 0]
    return (slice(y0, y1), slice(x0, x1)), al
def lp(a, b, u): u = np.asarray(u, np.float64)[..., None]; return np.asarray(a, np.float64)*(1-u)+np.asarray(b, np.float64)*u
def seren_(i, eg=0., kalk=0.):
    """serenin uçları, yelkenin üst köşeleri. eg: direk çevresinde ek eğim (radyan, burun ucu yukarı); kalk: çanaklığa doğru kayma (çıplak direk + yatay seren küçük boyda haç okunuyordu)"""
    p0, q0, p, q = [np.array(v) for v in SEREN[i][:4]]; mx = 151. if i == 1 else 233.; my = p0[1]+(q0[1]-p0[1])*(mx-p0[0])/(q0[0]-p0[0]); c, n = math.cos(eg), math.sin(eg); D = lambda v: np.array((mx+(v[0]-mx)*c+(v[1]-my)*n, my-(v[0]-mx)*n+(v[1]-my)*c-kalk)); return [D(v) for v in (p0, q0, p, q)]+list(SEREN[i][4:])
def yelken_egri(i, t, ac=1., ruz=1., faz=0., eg=0., kalk=0.):
    """yelkenin kenarları (gemi birimi): sol, sağ, alt; ac 0 serende sarılı .. 1 açık. Rüzgârla nefes alır; yarı açıkken torba gibi dolar (köşeleri toplanmış, alt kenarı U)."""
    p0, q0, p, q, boy, sis = seren_(i, eg, kalk); tb = kis((1-ac)/.42); Lx = q[0]-p[0]; n = 1+.16*math.sin(t*1.9+i*1.3+faz)+.07*math.sin(t*4.3+i+faz); s = sis*n*ruz*ac**.6*(1+.55*tb); b = boy*ac*(1+.012*math.sin(t*2.6+i+faz)); s1, s2 = p+(s*.34+.07*Lx*tb, b*(.99-.34*tb)), q+(s*.62-.10*Lx*tb, b*(.94-.26*tb)); tit = lambda f: 1.1*ruz*math.sin(t*6.2+f+faz)*ac
    sol = egri([p, p+(s*.42+tit(1), b*.30), p+(s*.62+tit(4), b*(.66-.14*tb)), s1], 30); sag = egri([q, q+(s*1.02+tit(2), b*.30), q+(s*1.18+tit(5), b*(.64-.08*tb)), s2], 30); O_ = lambda v, h: lp(s1, s2, v)+(s*.24*math.sin(math.pi*v), b*h); alt = egri([s1, O_(.24, .055+.24*tb), O_(.5, .075+.36*tb)+(0, tit(3)), O_(.76, .055+.27*tb), s2], 44); return p, q, s, b, sol, sag, alt
def yelken(K, Yr, i, t, ac=1., koyu=KARA, isik=.55, ay=1., maske=None, faz=0., ates=0., ates_yer=None, eg=0., kalk=0., onden=0.):
    """kara yelken: dolgu, gümüş dikişler, camadan ipleri, ay vuran kenar. ates: serenin altından vuran kızıl ışık 0..1. onden: 1 ise ay burun yanından vurur"""
    F, E = K; g = Yr.g; p0, q0 = seren_(i, eg, kalk)[:2]
    if ac > .02:
        p, q, s, b, sol, sag, alt = yelken_egri(i, t, ac, 1., faz, eg, kalk); P = Yr.ek(np.vstack([[p], [q], sag, alt[::-1], sol[::-1]])); r = _doldur(F, P, koyu, 1., maske, E)
        if r is not None and ates > 0:                                                         # ateşin yelkene vuran ışığı
            sl, al = r; o = Yr.ek(np.array(ates_yer)); d = np.hypot(xx[sl]-o[0], yy[sl]-o[1])/(g*120.); F[sl] += al*(np.exp(-d*d*1.5)*ates)[..., None]*np.array((.020, .085, .22), f32)
        if g > .30*S:
            G = GUM*isik; kal = max(.55*S, 1.25*g); M = lambda L, k, a: _ciz(F, Yr.ek(L), k, G, a, maske)
            for v in (.16, .33, .50, .67, .84) if g > .8*S else (.33, .67): a = lp(p, q, v); c = alt[int(v*(len(alt)-1))]; M(egri([a, lp(a, c, .33)+(s*(.36+.50*v), 0), lp(a, c, .68)+(s*(.44+.54*v), 0), c], 18), kal, .50)
            for y in (.30, .62) if ac > .85 else (): a, c = sol[int(y*(len(sol)-1))], sag[int(y*(len(sag)-1))]; L = egri([a, lp(a, c, .5)+(s*.25, b*.055), c], 18); M(L, kal*.9, .55); [M(np.array([w, w+(-1.5+1.2*math.sin(t*5+n), 7.)]), kal*.8, .5) for n, w in enumerate(L[1:-1:2])] if g > 1.1*S and ac > .7 else None
            if g > .9*S:
                for n in range(6): u = (n+.5)/6; a, c = sag[int((.10+.08*n)*(len(sag)-1))], sag[int((.62+.05*(n % 3))*(len(sag)-1))]; w = 3+14*u; M(egri([a-(w, 0), lp(a, c, .5)-(w-2.5, 0), c-(w, 0)], 12), kal*.62, .42)
        if ay > 0: _ciz(F, Yr.ek(sol), max(1.1*S, 1.9*g), GUM, .85*ay*(1-.65*onden), maske); _ciz(F, Yr.ek(sag), max(1.1*S, 1.9*g), GUM, .85*ay*onden, maske) if onden > 0 else None; _ciz(F, Yr.ek(alt), max(.6*S, 1.2*g), GUM, (.42+.25*(ac < .85))*ay, maske)
    p, q = np.array(p0), np.array(q0); P = Yr.ek(np.array([p, q])); r_ = max(1.*S, 4.4*g); _ciz(F, P, r_, (.030, .022, .020), 1., maske, (.5, .5)); _ciz(F, P+(0, -.25*r_), r_*.42, GUM*np.array((.72, .80, .95), f32), (.55*ay+.12)*(1. if ac > .85 or ac < .2 else .28), maske, (.5, .5))
    if ac <= .3:                                                                               # serene sarılı bez
        L = egri([lp(p, q, .06), lp(p, q, .5)+(0, 5.5), lp(p, q, .94)], 24); _ciz(F, Yr.ek(L), max(1.6*S, 7.5*g*(1-ac)), koyu, min(1., (1-ac)*4), maske, (.3, .3))
def _ciz(F, P, kal, renk, a=1., maske=None, uc=(.35, .35)):
    if maske is None: return cizgi(F, P, kal, renk, a, uc=uc)
    x0, y0, x1, y1 = max(0, int(P[:, 0].min()-kal-3)), max(0, int(P[:, 1].min()-kal-3)), min(W, int(P[:, 0].max()+kal+4)), min(H, int(P[:, 1].max()+kal+4))
    if x1-x0 < 2 or y1-y0 < 2: return
    f = F[y0:y1, x0:x1]; o = f.copy(); cizgi(F, P, kal, renk, a, uc=uc); m = maske[y0:y1, x0:x1, None]; f *= m; f += o*(1-m)
def flama(K, Yr, x, y, L, h, t, koyu=KARA, maske=None, ay=1., faz=0.):
    """direk ucunda burna doğru dalgalanan ince flama"""
    F = K[0]; u = np.linspace(0, 1, 22); w = np.sin(u*6.2-t*7.5+faz)*h*.55*u**.7; ust = np.stack([x+L*u, y+w-h*.16*u], 1); al_ = np.stack([x+L*u*.95, y+w+h*(1-u*.72)], 1); _doldur(F, Yr.ek(np.vstack([ust, al_[::-1]])), koyu, 1., maske)
    if Yr.g > .35*S: _ciz(F, Yr.ek(ust), max(.6*S, 1.1*Yr.g), GUM, .55*ay, maske); _ciz(F, Yr.ek(al_), max(.5*S, .7*Yr.g), GUM, .30*ay, maske)
def sepet(K, Yr, t, yuk=0., p=0.):
    """kıçtaki ateş sepeti: sap, tel sepet; yuk: gemi birimi kadar yukarı. Döner: ateşin dibi (dünya)"""
    F = K[0]; g = Yr.g; kr, ac = (.030, .022, .020), np.array((.30, .30, .32), f32)*(1-p)+np.array((.12, .46, .86), f32)*p; o = np.array((12., 178.-yuk)); L = egri([(24, 262), (20, 214-yuk*.5), o], 20); _ciz(F, Yr.ek(L), max(1.4*S, 4.*g), kr); _ciz(F, Yr.ek(L), max(.6*S, 1.7*g), ac, .9)
    P = np.array([(-9, -18), (9, -18), (5.6, 0), (-5.6, 0)])+o; _doldur(F, Yr.ek(P), kr, 1.); q = lambda a, b, k: _ciz(F, Yr.ek(np.array([a, b])), max(.6*S, k*g), ac, .95)
    q(P[0], P[1], 2.); q(P[0], P[3], 1.6); q(P[1], P[2], 1.6); q(P[3], P[2], 1.8); [q(o+(v, -18), o+(v*.62, 0), 1.2) for v in (-4.6, 0, 4.6)]; q(o+(-7.4, -9.5), o+(7.4, -9.5), 1.1); return Yr.dunya(o+(0, -15.))
def tayfa(K, Yr, t, p=0., a=1.):
    """kıçın korkuluğu ardında başkomutan ve iki adam; ateş yanınca kenarları tutuşur, yüzleri karanlıkta kalır. Gövdeden sonra çizilir (istralya yüzlerinin önünden geçmesin); korkuluğun üst kenarında kesilir"""
    kam = Yr.kam; sc = Yr.sc; tn = np.array((.16, .13, .115), f32)*(1-p)+np.array((.035, .042, .055), f32)*p; kr = np.array((.42, .36, .30), f32)*(1-p)+np.array((.16, .56, 1.16), f32)*p; n = math.sin(t*1.9); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(Yr.ek(np.array([(4, 60), (112, 60), (104, 240), (97, 238.6), (18, 222.6), (4, 221)]))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)*f32(a/255)
    def siluet(ad, x, y, s_, r, ay):                   # yüzleri okunmaz: karanlık gövde, ateşe bakan kenarında ışık çizgisi
        for q, g in ((3.4, 1.), (1.7, .8)): koy(K, ad, x+q/kam[2], y-.75*q/kam[2], kam, s_, rot=r, ayna=ay, dolu=(tuple(kr*g), 1.), maske=m)
        koy(K, ad, x, y, kam, s_, rot=r, ayna=ay, ton=tn, maske=m)
    for ad, xs, ys, b, ay_, eg in (('sK_tayfa_1', 84., 238., .68, True, .03), ('sK_tayfa_2', 63., 228., .68, True, -.02)): x, y = Yr.dunya((xs, ys+.6*math.sin(t*1.6+xs))); siluet(ad, x, y, sc*b, Yr.rot+eg*n, ay_)
    x, y = Yr.dunya((46., 302.)); siluet('g_asker_4', x, y, sc*.62, Yr.rot+.012*n, False)
def gemi(K, kam, x, y, sc, t, yel=(1., 1.), koyu=.80, ay=1., rot=None, ayna=True, maske=None, faz=0., p=0., tayfali=False, yuk=0., a=1., ton=(.95, .76, .64), sal=1., eg=(0., 0.), kalk=0., onden=0.):
    """bütün gemi. (x,y): su çizgisinin ortası (dünya). yel: ana ve ön yelkenin açıklığı. koyu: gece karası (1 siluet). ay: kenara vuran ay (sağdan, arkadan). p: kendi ateşinin gücü. Döner: (Yer, ateşin dibi)"""
    r = (.013*math.sin(t*1.15+faz) if rot is None else rot)*sal; y = y+1.3*sc*math.sin(t*1.5+faz)*sal; Yr = Yer(kam, x, y, sc, r, ayna); g = Yr.g; F, E = K; yo = Yr.yon
    if ay > 0 and g > .12*S: koy(K, 'sK_gemi', x+1.35/kam[2] if g < 1.2*S else x+1.1*sc, y-.5/kam[2] if g < 1.2*S else y-.35*sc, kam, sc, rot=r, ayna=ayna, dolu=((1.12, .99, .88), 1.), a=.72*ay*a, maske=maske)
    if g > .9*S: sepet(K, Yr, t, yuk, min(1., p))
    koy(K, 'sK_gemi', x, y, kam, sc, rot=r, ayna=ayna, dolu=(KARA, koyu), ton=ton, maske=maske, a=a)
    if tayfali: tayfa(K, Yr, t, min(1., p), min(1., float(tayfali)))
    o = Yr.dunya((12., 165.-yuk)) if p > 0 else None
    for i in (1, 2): yelken(K, Yr, i, t, yel[i-1], ay=ay, maske=maske, faz=faz, ates=p, ates_yer=(12., 165.-yuk), eg=eg[i-1], kalk=kalk*(1. if i == 1 else .55), onden=onden)
    flama(K, Yr, 151., 14., 58., 13., t, maske=maske, ay=ay, faz=faz); flama(K, Yr, 233., 70., 40., 10., t, maske=maske, ay=ay, faz=faz+1.)
    return Yr
