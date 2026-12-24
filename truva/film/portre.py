"""Oynayan portreler: genç esir (sinon), kral (priamos), rahip (laokoon); sürgüyü çeken el (surgu, uzanan); küçük figürlerde oynayan göz (bas).
Parçalar: parca/p_*.png (portre_kur.py boyar), l_el_*, l_surgu* (portre_el.py), l_*_bas (portre_kes.py).

K=(kare, ek) motor.py'deki gibi; bütün konumlar 1080p ekran pikseli. x,y: yüzün ortası. boy: saç tepesinden omuza ekran boyu (px).
kam verilirse x,y,boy yok sayılır, portre gerçek levhadaki KENDİ yerine oturur (levhayla aynı dünya birimi): portreden levhaya geçiş için a ile erit.
Ortak anahtarlar: bakis=(bx,by) -1..1 · kirp 0 açık 1 kapalı · agiz 0..1 · bas başın eğilmesi 0..1 · nefes 0..1 · rot · ayna · donus=(ayna,sx) oyun.donus() çıktısı (başı çevirir)
· a, ton, golge, bul, maske, dolu koy()'a gider.
  sinon(K,x,y,boy, bakis, kirp, agiz, yas, gulus, bas, omuz)     sola bakar. krala (-1,0) · bize (0,0) · yere (-.35,1). yas: altın damla. omuz: silkme
  priamos(K,x,y,boy, bakis, kirp, agiz, yas, bas, yansi)         sağa bakar. esire (1,0) · bize (0,0) · yere (.35,1). yas: 0-.28 göz dolar, sonra saydam damla. yansi: göz bebeğinde beyaz at 0..1
  laokoon(K,x,y,boy, bakis, kirp, agiz, kas, bas, kol, mizrak)   sola bakar. kalabalığa (-1,0) · bize (0,0). agiz .4 aralık, 1 haykırış. kol: kaldırılmış kolun dönmesi (radyan, None=yok)
  yeri('sinon','dudak',x,y,boy,...) -> (ekran x, ekran y, px/birim)   nokta: 'dudak','goz','yanak','cene','tepe' ya da dünya (x,y)
  soz_agzi(t,'F12') ya da soz_agzi(t,['K06','L02'])  -> 0..1   seslendirmenin sözcük zamanlarından ağız açıklığı
  bas(K,'sinon',x,y,kam,sc,rot,bakis,kirp)            gerçek levha kesiğinin başını (l_sinon_bas) oynayan gözle koyar; x,y: boynun dünya yeri
  surgu(K,x,y,sc,acik,el,...) · uzanan(K,kam,acik,...)"""
import math, functools, numpy as np, cv2
import motor
from motor import parca, koy, f32
B3 = lambda *q: np.array(q, f32)
def yum(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
# ---------- küçük çizim yüzeyi: dünya birimi -> düzeyin pikseli, us kat örnekleme
class Yuzey:
    def __init__(s, p, k, kutu, us=3):
        X0, Y0, X1, Y1 = kutu; s.a, s.b = max(0, int((X0-p.x0)*k)), max(0, int((Y0-p.y0)*k)); s.c, s.d = max(s.a+1, min(int(p.w/p.k*k), int((X1-p.x0)*k)+1)), max(s.b+1, min(int(p.h/p.k*k), int((Y1-p.y0)*k)+1)); s.p, s.k, s.us = p, k, us; s.w, s.h = s.c-s.a, s.d-s.b
    def px(s, P): return ((np.asarray(P, np.float64)-(s.p.x0, s.p.y0))*s.k-(s.a, s.b))*s.us-.5
    def bos(s): return np.zeros((s.h*s.us, s.w*s.us), np.uint8)
    def kucult(s, m): return cv2.resize(m, (s.w, s.h), interpolation=cv2.INTER_AREA).astype(f32)*f32(1/255)
    def xy(s): yy, xx = np.mgrid[0:s.h, 0:s.w].astype(f32); return (xx+.5)/s.k+s.a/s.k+s.p.x0, (yy+.5)/s.k+s.b/s.k+s.p.y0
    def alan(s, P, m=None): m = s.bos() if m is None else m; cv2.fillPoly(m, [np.round(s.px(P)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
    def daire(s, x, y, r, m=None, deg=255): m = s.bos() if m is None else m; q = s.px([(x, y)])[0]; cv2.circle(m, (int(q[0]*16), int(q[1]*16)), max(1, int(r*s.k*s.us*16)), int(deg), -1, cv2.LINE_AA, 4); return m
    def elips(s, x, y, rx, ry, aci=0, m=None): m = s.bos() if m is None else m; q = s.px([(x, y)])[0]; cv2.ellipse(m, (int(q[0]*16), int(q[1]*16)), (max(1, int(rx*s.k*s.us*16)), max(1, int(ry*s.k*s.us*16))), aci, 0, 360, 255, -1, cv2.LINE_AA, 4); return m
    def cizgi(s, P, W, m=None):
        """W: nokta başına kalınlık (dünya birimi)"""
        m = s.bos() if m is None else m; X = s.px(P); W = np.broadcast_to(np.asarray(W, np.float64), (len(X),))*s.k*s.us; d = np.gradient(X, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); N = np.stack([-d[:, 1], d[:, 0]], 1)*(np.maximum(W, .6)/2)[:, None]; cv2.fillPoly(m, [np.round(np.vstack([X+N, (X-N)[::-1]])*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
def egri(P, n=48):
    P = np.asarray(P, np.float64); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        u = np.linspace(0, 1, 13)[:, None]; a, b, c, d = Q[i-1:i+3]; o.append((.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))[(1 if i > 1 else 0):])
    Q = np.vstack(o); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; t = np.linspace(0, L[-1], n); return np.column_stack([np.interp(t, L, Q[:, c]) for c in range(Q.shape[1])])
@functools.lru_cache(96)
def tane(h, w, k, tohum=0):
    """yüzeyin taneleri (kare kare aynı kalır)"""
    r = np.random.default_rng(tohum); g = 0
    for s, a in ((1.25, .55), (2.7, .55), (7, .35)):
        s = max(.45, s*k/8); n = r.normal(size=(int(h/max(1, s))+4, int(w/max(1, s))+4)).astype(f32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), .8), (w, h), interpolation=cv2.INTER_CUBIC); g = g+a*n/max(1e-6, n.std())
    return g.astype(f32)
class Gecici:
    """parça gibi davranan, tek düzeyi değiştirilmiş kopya (koy() bunu kabul eder)"""
    def __init__(s, p, d): s.__dict__.update({q: getattr(p, q) for q in ('ad', 'k', 'x0', 'y0', 'h', 'w', 'mil', 'en', 'boy')}); s.d = [d]
def duzey(p, q):
    """koy() ile aynı seçim: gereken ölçeği karşılayan en küçük düzey"""
    d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    return d
def sur(R, E, S, m, renk, a=1., altin=0., nx=None, ny=None, ort=False):
    """S yüzeyinin yerine m maskesiyle renk sürer (R: önçarpımlı BGRA 0..255). ort: maskenin altını önce örter (saydam yerde de görünsün)"""
    m = (S.kucult(m) if m.dtype == np.uint8 else m)*a; q = m[..., None]; f = R[S.b:S.d, S.a:S.c]
    if ort: f[..., 3:4] = np.maximum(f[..., 3:4], q*255)
    al = f[..., 3:4]/255; f[..., :3] = f[..., :3]*(1-q)+np.asarray(renk, f32)*255*q*al; e = E[S.b:S.d, S.a:S.c]; e *= 1-q; e[..., 0] += q[..., 0]*altin*255; e[..., 1] += q[..., 0]*(127.5 if nx is None else np.clip(127.5+nx, 0, 255)); e[..., 2] += q[..., 0]*(127.5 if ny is None else np.clip(127.5+ny, 0, 255))
# ---------- göz
def goz_boya(R, E, p, k, G, bakis=(0, 0), kirp=0., dolu=0., alt_=0., parilti=1., tohum=3, yansi=0., dolu_renk=(.985, .955, .935)):
    """G: göz tarifi (dünya birimi). Üst kapak derisi, göz akı, bebek, ıslak kenar, kirpik çizgisi. dolu: yaşla dolma 0..1, alt_: alt kapağın kalkması (birim), yansi: bebekte beyaz at"""
    bx, by = bakis; ust, alt, kap, kiv = [egri(G[q]) for q in ('ust', 'alt', 'kapali', 'kivrim')]; n = len(ust); t = np.linspace(0, 1, n); b = np.sin(math.pi*t); alt = alt-np.column_stack([np.zeros(n), alt_*b]); kap = kap-np.column_stack([np.zeros(n), alt_*b*.8]); ke = float(np.clip(1-(1-kirp)*(1-.40*max(0., by))*(1+.10*max(0., -by)), -.12, 1)); u = ust*(1-ke)+kap*ke; x0, y0 = np.min([kiv.min(0), u.min(0)], 0)-3; x1, y1 = np.max([alt.max(0), kap.max(0), kiv.max(0)], 0)+3
    S = Yuzey(p, k, (x0, y0, x1, y1), max(2, min(5, int(round(26/k))))); kc = S.kucult; h, w = S.h, S.w; g = tane(h, w, round(k, 3), tohum); X, Y = S.xy(); T = G.get('renk', {}); sb = lambda q, s: cv2.GaussianBlur(q, (0, 0), max(.4, s*k)); ara = lambda q: np.interp(X.ravel(), q[:, 0], q[:, 1]).reshape(h, w).astype(f32)
    # kapak derisi: kıvrımdan üst kenara
    uy, ky = ara(u), ara(kiv); v = np.clip((Y-ky)/np.maximum(uy-ky, .6), 0, 1); tx = np.clip((X-ust[0, 0])/(ust[-1, 0]-ust[0, 0]), 0, 1); a_, b_, c_, d_ = T.get('kapak', (B3(.58, .53, .56), B3(.885, .865, .875), B3(.76, .725, .745), B3(.50, .45, .49))); C = np.where((v < .42)[..., None], a_+(b_-a_)*yum(v, .0, .42)[..., None], np.where((v < .80)[..., None], b_+(c_-b_)*yum(v, .42, .80)[..., None], c_+(d_-c_)*yum(v, .80, 1.)[..., None])); kn = T.get('kenar', (.16, .30)); C = C*(1-kn[0]*yum(.18-tx, 0, .18)-kn[1]*yum(tx, .62, 1.))[..., None]; L = C @ B3(.114, .587, .299); C = C*(1+(g*.026/np.maximum(L, .15)*np.exp(-((L-.5)/.3)**2)+g*.010)[..., None]); sur(R, E, S, np.clip(sb(kc(S.alan(np.vstack([kiv, u[::-1]]))), .10), 0, 1)*T.get('kapak_a', .95), C)
    if ke < .985:                                    # göz akı: üst kapağın gölgesi, köşelerde koyulma
        O = S.alan(np.vstack([u, alt[::-1]])); ay = ara(alt); gl = np.exp(-np.clip(Y-uy, 0, None)/(1.55*G['r']/4.3)); ks = np.exp(-np.clip(X-u[0, 0], 0, None)/2.2)+np.exp(-np.clip(u[-1, 0]-X, 0, None)/2.6); ak = T.get('ak', B3(.835, .815, .830))*(1-.52*gl-.50*np.clip(ks, 0, 1.15)-.10*yum(Y, ay-2.6, ay))[..., None]; ak = ak*(1+g*.030)[..., None]*(1-dolu*.10*yum(Y, ay-3.2, ay-.4))[..., None]+B3(.02, .015, .05)*np.clip(ks, 0, 1)[..., None]; sur(R, E, S, O, ak)
        cx, cy, r = G['merkez'][0]+bx*G['rx'], G['merkez'][1]+by*G['ry'], G['r']; ys = G.get('yassi', 0.)*abs(bx); ir = cv2.bitwise_and(S.elips(cx, cy, r*(1-ys), r), O); d = np.sqrt(((X-cx)/(1-ys))**2+(Y-cy)**2)/r; ac = np.arctan2(Y-cy, X-cx); lif = .5+.5*np.sin(ac*23+np.sin(ac*7)*2.); I0, I1 = T.get('iris', (B3(.066, .050, .064), B3(.125, .125, .195))); IC = I0+(I1-I0)*(yum(d, .42, .66)*yum(1.0-d, .02, .26)*(.55+.45*lif)*(.45+.55*yum((Y-cy)/r, -.5, .8)))[..., None]; IC = IC*(1-.55*gl)[..., None]*(1+.05*g)[..., None]; im = sb(kc(ir), .16); sur(R, E, S, im, IC, .98)
        if yansi > 0:                                # bebekte küçücük beyaz at
            q = parca('l_at'); sc = 1.62*r/q.boy; kk, QR, _ = duzey(q, sc*k); m = sc*k/kk; hx, hy = (cx+.04*r-p.x0)*k-S.a, (cy+.02*r-p.y0)*k-S.b; M = np.float32([[-m, 0, hx+m*QR.shape[1]/2], [0, m, hy-m*QR.shape[0]/2]]); H_ = cv2.warpAffine(QR, M, (w, h), flags=cv2.INTER_AREA if m < 1 else cv2.INTER_CUBIC).astype(f32)/255; al = H_[..., 3]*im*yum(1.02-d, 0, .22); sur(R, E, S, al, np.clip(H_[..., :3]/np.maximum(H_[..., 3:4], 1e-3)*B3(1.02, .98, .96), 0, 1), .96*yansi)
        if parilti > 0: pr = S.elips(cx-.32*r+bx*.3, cy-.40*r, .235*r, .145*r, -32); S.daire(cx+.40*r, cy+.42*r, .09*r, pr, 90); sur(R, E, S, sb(kc(cv2.bitwise_and(pr, O)), .09), B3(.93, .93, .94), .90*parilti*(1-.6*yansi))
        alt_yas = dolu_renk[0] < .7; kl = .30+(1.05 if alt_yas else 1.9)*dolu; yk = kc(cv2.bitwise_and(S.cizgi(alt-np.column_stack([np.zeros(n), kl*.42*b]), kl*np.clip(b*1.5, .05, 1)), O)); sur(R, E, S, yk, B3(*dolu_renk), .30+.45*dolu)      # ıslak kenar ve dolan yaş
        if dolu > .05: pk = S.bos(); [S.daire(*(alt[int(n*f)]-(0, kl*.55)), .30+.42*dolu*z, pk) for f, z in (((.40, .8),) if alt_yas else ((.34, 1.), (.58, .6), (.72, .8)))]; sur(R, E, S, kc(cv2.bitwise_and(pk, O)), B3(1, 1, 1), (.6 if alt_yas else .85)*dolu)
    W = np.interp(t, *G.get('kirpik', ((0, .12, .45, .75, 1), (.7, 1.25, 1.75, 1.35, .3))))*(1+.13*np.sin(t*31+tohum)*np.sin(t*13+1.3)); sur(R, E, S, sb(kc(S.cizgi(u-np.column_stack([np.zeros(n), W*.18]), W)), .10)*np.clip(1.+.13*g, 0, 1.), T.get('cizgi', B3(.095, .070, .085)), .93); W2 = np.interp(t, (0, .2, .55, .85, 1), G.get('altcizgi', (.5, .75, .62, .5, .15))); sur(R, E, S, sb(kc(S.cizgi(alt+np.column_stack([np.zeros(n), W2*.25]), W2)), .17)*np.clip(.92+.22*g, 0, 1), T.get('altrenk', B3(.20, .15, .19)), .66)
# ---------- yaş damlası
def damla(R, E, p, k, yol, u, boy=1.7, altin=True, iz=1., tohum=9):
    """yol boyunca süzülen damla (u 0..1) ve ardında ince iz. altin: sahte yaş (altın), değilse saydam beyaz"""
    if u <= 0: return
    P = egri(yol, 90); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L /= L[-1]; q = np.array([np.interp(u, L, P[:, c]) for c in (0, 1)]); Q = np.vstack([P[L <= u], q]); d = Q[-1]-Q[max(0, len(Q)-4)]; aci = math.atan2(d[1], d[0]) if np.hypot(*d) > 1e-6 else math.pi/2; S = Yuzey(p, k, (Q[:, 0].min()-4, Q[:, 1].min()-4, Q[:, 0].max()+4, Q[:, 1].max()+5), max(2, min(5, int(round(24/k))))); kc = S.kucult; b = min(1., .35+u*4)*boy
    c, s = math.cos(aci), math.sin(aci); a = np.linspace(0, 2*math.pi, 60); X, Y = .5*b*np.cos(a), .5*b*np.sin(a); X = np.where(X < 0, X*2.3, X); Y = np.where(X < 0, Y*(1-np.clip(-X/(1.15*b), 0, 1)**1.3), Y); m = kc(S.alan(np.column_stack([q[0]+X*c-Y*s, q[1]+X*s+Y*c]))); gb = cv2.GaussianBlur(m, (0, 0), max(.5, .22*b*k)); f = max(1., .34*b*k)*150; nx, ny = cv2.Sobel(gb, cv2.CV_32F, 1, 0)*f, cv2.Sobel(gb, cv2.CV_32F, 0, 1)*f; il = -(nx*.6+ny*.8)/90; nx, ny = nx*.5, ny*.5; h, w = m.shape; g = tane(h, w, round(k, 3), tohum)
    if len(Q) > 3 and iz > 0:
        n = len(Q); t = kc(S.cizgi(Q, np.linspace(.22, .62, n)*boy/1.7*(1+.16*np.sin(np.arange(n)*1.7)))); go = cv2.GaussianBlur(np.roll(t, (max(1, int(.10*k)), max(0, int(.05*k))), (0, 1)), (0, 0), max(.5, .10*k))
        if altin: sur(R, E, S, go, B3(.10, .13, .20), .45*iz); sur(R, E, S, t, B3(.30, .60, .80)*(1+.10*g)[..., None], .95*iz, .6)
        else: sur(R, E, S, go, B3(.40, .35, .40), .30*iz); sur(R, E, S, t, B3(.99, .97, .96), .62*iz)
    go = cv2.GaussianBlur(cv2.warpAffine(m, np.float32([[1, 0, .16*b*k], [0, 1, .28*b*k]]), (w, h)), (0, 0), max(.6, .20*b*k))
    if altin: sur(R, E, S, go, B3(.08, .10, .17), .55); sur(R, E, S, m, np.clip(B3(.27, .58, .80)*(1+.95*np.clip(il, -.55, .9)+.05*g)[..., None], 0, 1), 1., .55, nx, ny); sur(R, E, S, cv2.GaussianBlur(kc(S.daire(q[0]-.13*b, q[1]-.16*b, .11*b)), (0, 0), max(.4, .03*k)), B3(.86, .97, 1.), .95, .4)
    else: sur(R, E, S, go, B3(.30, .25, .30), .62); sur(R, E, S, m, np.clip(B3(.90, .885, .89)*(1-.42*np.clip(il, -.2, 1.))[..., None], 0, 1), .92); kn = np.clip(m-cv2.erode(m, np.ones((3, 3), np.uint8), iterations=max(1, int(.10*k))), 0, 1); sur(R, E, S, kn, B3(.36, .31, .36), .66); pr = S.daire(q[0]-.15*b, q[1]-.18*b, .15*b); S.daire(q[0]+.16*b, q[1]+.16*b, .09*b, pr, 190); sur(R, E, S, pr, B3(1, 1, 1))
# ---------- yerel bükme
def buk(R, E, p, k, kutu, alan):
    """kutu içinde (dünya birimi) alan(X,Y)->(dx,dy) kadar iter; kenarda sönmeli"""
    a, b, c, d = max(0, int((kutu[0]-p.x0)*k)), max(0, int((kutu[1]-p.y0)*k)), min(R.shape[1], int((kutu[2]-p.x0)*k)), min(R.shape[0], int((kutu[3]-p.y0)*k))
    if c-a < 3 or d-b < 3: return
    yy, xx = np.mgrid[b:d, a:c].astype(f32); dx, dy = alan((xx+.5)/k+p.x0, (yy+.5)/k+p.y0); mx, my = xx-dx*f32(k)-a, yy-dy*f32(k)-b
    for Q in (R, E): Q[b:d, a:c] = cv2.remap(Q[b:d, a:c].copy(), mx.astype(f32), my.astype(f32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
# ---------- önden görünen ağız
def agiz_boya(R, E, p, k, G, D, ag, tohum=12):
    """D: alt dudağın inişi (birim), ag: 0..1 açıklık (diş, dil görünür)"""
    U, L = egri(G['ust'], 40), egri(G['alt'], 40); t = np.linspace(0, 1, 40); b = np.clip(np.sin(math.pi*t), 0, 1)**.55; sf = np.zeros(40); U = U-np.column_stack([sf, 1.6*ag*b]); L = L+np.column_stack([-(t-.5)*2.2*ag, D*b]); ox = (U[0, 0]+U[-1, 0])/2; en = U[-1, 0]-U[0, 0]; S = Yuzey(p, k, (U[:, 0].min()-6, U[:, 1].min()-7, U[:, 0].max()+6, L[:, 1].max()+13), 3); kc = S.kucult; g = tane(S.h, S.w, round(k, 3), tohum); X, Y = S.xy(); sb = lambda q, s: cv2.GaussianBlur(kc(q), (0, 0), max(.4, s*k)); dud = np.column_stack([sf, G['dudak']*(1-.24*ag)*np.clip(np.sin(math.pi*np.clip(t*1.12-.06, 0, 1)), 0, 1)**.8]); sur(R, E, S, sb(S.alan(np.vstack([L, (L+dud)[::-1]])), .22), B3(*G['renk'])*(1+.06*g)[..., None], .88); sur(R, E, S, sb(S.cizgi((L+dud*1.3)[9:-9], .9*np.sin(np.linspace(.1, 3, 22))), .25), B3(.27, .22, .27), .5)
    if float(np.max(L[:, 1]-U[:, 1])) > 1.:
        O = S.alan(np.vstack([U, L[::-1]])); o = sb(O, .10); v = np.clip((Y-U[:, 1].min())/max(2., L[:, 1].max()-U[:, 1].min()), 0, 1); sur(R, E, S, o, (B3(.050, .036, .060)+(B3(.115, .085, .235)-B3(.050, .036, .060))*(yum(v, .45, 1.)*min(1., .35+ag))[..., None])*(1+.10*g)[..., None])
        if ag > .05:
            yb = L[:, 1].max(); a = np.linspace(-1, 1, 30); dil = S.alan(np.vstack([np.column_stack([ox+a*en*.33, yb-(.5+4.6*ag)*np.clip(1-a*a, 0, 1)**.35]), [(ox+en*.33, yb+3), (ox-en*.33, yb+3)]])); sur(R, E, S, sb(cv2.bitwise_and(dil, O), .30), B3(.27, .235, .50)*(1+.07*g)[..., None], .85*min(1, ag*1.6)); di = S.alan(np.vstack([U[5:-5], (U[5:-5]+(0, .9+1.7*ag))[::-1]])); sur(R, E, S, sb(cv2.bitwise_and(di, O), .10), B3(.60, .615, .645)*(1+.05*g)[..., None], .80*min(1, ag*2)); ar = S.bos()
            for i in range(8, 33, 4): S.cizgi([U[i], U[i]+((U[i][0]-ox)*-.03, .9+1.7*ag)], [.24, .24], ar)
            sur(R, E, S, cv2.bitwise_and(ar, O), B3(.25, .24, .30), .55*min(1, ag*2))
    W = np.interp(t, (0, .2, .5, .8, 1), G['ark']); sur(R, E, S, sb(S.cizgi(U-np.column_stack([sf, W*G.get('ust_kay', 0.)]), W), .07), B3(.095, .07, .085), .94); sur(R, E, S, sb(S.cizgi(L, np.interp(t, (0, .2, .5, .8, 1), (.3, .7, .8, .7, .3))), .10), B3(.16, .12, .17), .72)
# ---------- portre tarifleri (levhadaki dünya birimi)
SINON = dict(kutu=(1140, 1870, 1400, 2070), orta=(1225, 1955), boyun=(1256, 2008), egim=(-.24, -1.5, 4.5), dudak=(1187, 1981), goze=(1214.9, 1937.7), yanak=(1222, 1966), cene=(1194, 2006), tepe=(1273, 1872),
    goz=dict(ust=[(1204.4, 1935.4), (1206.6, 1933.6), (1210, 1932.3), (1214, 1932.6), (1218, 1934.6), (1221.6, 1937.8), (1226.4, 1941.8)], alt=[(1204.4, 1935.4), (1206.2, 1938.4), (1208.8, 1941.4), (1212.6, 1943.2), (1217, 1943.7), (1221, 1943.1), (1226.4, 1941.8)], kapali=[(1204.4, 1935.6), (1206.2, 1938), (1208.8, 1940.6), (1212.6, 1942.3), (1217, 1942.8), (1221, 1942.5), (1226.4, 1941.8)], kivrim=[(1204.2, 1932.4), (1205.4, 1927.6), (1208, 1924.4), (1212, 1922.6), (1216, 1923.6), (1220.4, 1928.4), (1226.2, 1938.4)],
             merkez=(1214.9, 1937.7), rx=4.5, ry=3.2, r=4.75, yassi=.10, kirpik=((0, .12, .42, .75, 1), (.8, 1.25, 1.75, 1.35, .35))),
    yol=[(1212.6, 1943.6), (1212.4, 1950), (1213.4, 1958), (1214.8, 1967), (1214.6, 1977), (1212.4, 1987), (1209.6, 1996), (1207.6, 2004.6)], hat=[(1191.5, 1980.7), (1194.8, 1981.8), (1198.6, 1982.6), (1202.4, 1983.6), (1205, 1985.2)])
PRIAMOS = dict(kutu=(770, 1766, 1050, 2050), orta=(912, 1905), boyun=(893, 1992), egim=(.20, 1.5, 5.), dudak=(931, 1950), goze=(928, 1898), yanak=(908, 1922), cene=(925, 1972), tepe=(910, 1784),
    yakin=dict(ust=[(914.6, 1896), (917.4, 1894.2), (921, 1893.1), (926, 1892.7), (931, 1893.1), (936, 1894.5), (941, 1896.8)], alt=[(914.6, 1896), (917, 1899), (920.6, 1901.6), (925.4, 1903.6), (930.6, 1904.1), (936, 1902.3), (941, 1896.8)], kapali=[(914.6, 1896.2), (917, 1898.6), (920.6, 1900.9), (925.4, 1902.7), (930.6, 1903.2), (936, 1901.6), (941, 1896.9)], kivrim=[(915.6, 1892.8), (918.8, 1889.4), (923, 1887), (928, 1886), (933, 1886.8), (937.6, 1889.2), (941.6, 1894.2)],
               merkez=(927.8, 1897.7), rx=5.1, ry=2.9, r=4.7, yassi=.08, kirpik=((0, .12, .45, .75, 1), (.7, 1.4, 1.9, 1.7, .6)), renk=dict(kapak=(B3(.50, .445, .48), B3(.80, .775, .79), B3(.70, .66, .685), B3(.46, .41, .45)), iris=(B3(.080, .060, .072), B3(.175, .150, .180)))),
    uzak=dict(ust=[(950.6, 1900), (953, 1898.2), (956, 1897.4), (959.4, 1897.6), (962.2, 1898.8), (964.6, 1900.6)], alt=[(950.6, 1900), (952.8, 1902.2), (955.8, 1903.6), (959.2, 1904), (962.2, 1903), (964.6, 1900.6)], kapali=[(950.6, 1900.1), (952.8, 1901.9), (955.8, 1903.1), (959.2, 1903.4), (962.2, 1902.6), (964.6, 1900.7)], kivrim=[(950.8, 1897), (953, 1894.9), (956.2, 1893.9), (959.6, 1894.1), (962.6, 1895.6), (965, 1898.6)],
              merkez=(956.6, 1900.2), rx=3., ry=1.7, r=3.05, yassi=.22, kirpik=((0, .12, .45, .75, 1), (.5, 1., 1.3, 1.1, .4)), altcizgi=(.3, .5, .5, .4, .1), renk=dict(kapak=(B3(.34, .30, .33), B3(.53, .50, .525), B3(.46, .425, .45), B3(.30, .26, .29)), ak=B3(.54, .51, .535), iris=(B3(.065, .05, .06), B3(.13, .11, .13)), altrenk=B3(.12, .09, .11))),
    yol=[(926.6, 1904.6), (924.4, 1911), (921, 1919), (917, 1928), (913.4, 1937), (910.8, 1944), (909.4, 1950)],
    agiz=dict(ust=[(916.6, 1953.4), (919.6, 1951), (924.2, 1949.2), (930, 1948.4), (935.8, 1948.9), (940.8, 1950.8), (945, 1954.4)], alt=[(916.6, 1953.4), (919.6, 1951.2), (924.2, 1949.5), (930, 1948.7), (935.8, 1949.2), (940.8, 1951), (945, 1954.4)], dudak=8.2, renk=(.455, .435, .645), ark=(.6, 3.4, 4.5, 3.8, .7), ust_kay=.40))
LAOKOON = dict(kutu=(2905, 2020, 3245, 2330), orta=(3014, 2180), boyun=(3040, 2262), egim=(-.14, -1., 3.), dudak=(3003, 2228), goze=(3008, 2171), yanak=(3024, 2190), cene=(3004, 2246), tepe=(3036, 2024), omuz=(2946, 2300),
    yakin=dict(ust=[(2996.2, 2171), (2998.8, 2168), (3002.6, 2166.2), (3007, 2165.6), (3012, 2166.6), (3017.6, 2168), (3023.6, 2168.8)], alt=[(2996.2, 2171), (2998.6, 2174.2), (3002.4, 2175.9), (3007, 2176.3), (3012.4, 2175.5), (3018, 2173.2), (3023.6, 2168.8)], kapali=[(2996.2, 2171.1), (2998.6, 2173.6), (3002.4, 2175), (3007, 2175.4), (3012.4, 2174.7), (3018, 2172.7), (3023.6, 2168.9)], kivrim=[(2994.6, 2168), (2996.8, 2163.4), (3001, 2160.2), (3006, 2158.4), (3011, 2158.4), (3016, 2160.6), (3022, 2165.6)],
               merkez=(3008.4, 2170.3), rx=6.3, ry=2.4, r=4.45, yassi=.08, kirpik=((0, .12, .45, .75, 1), (.8, 1.5, 1.75, 1.7, .8)), renk=dict(kapak=(B3(.56, .51, .535), B3(.80, .775, .79), B3(.71, .67, .695), B3(.48, .43, .47)))),
    uzak=dict(ust=[(2962.4, 2180.6), (2964.6, 2178.4), (2968, 2177), (2972, 2176.6), (2976, 2177.4), (2979.6, 2179.6)], alt=[(2962.4, 2180.6), (2964.4, 2183.6), (2968, 2185.3), (2972.2, 2185.5), (2976.2, 2184), (2979.6, 2179.6)], kapali=[(2962.4, 2180.7), (2964.4, 2183), (2968, 2184.5), (2972.2, 2184.7), (2976.2, 2183.4), (2979.6, 2179.7)], kivrim=[(2962.2, 2178.6), (2964.4, 2175.6), (2968, 2174), (2972.2, 2173.6), (2976.4, 2174.8), (2980, 2178)],
              merkez=(2971.4, 2181), rx=3.5, ry=1.9, r=3.45, yassi=.16, kirpik=((0, .12, .45, .75, 1), (.6, 1.2, 1.4, 1.2, .5)), altcizgi=(.3, .6, .55, .4, .1), renk=dict(kapak=(B3(.46, .415, .44), B3(.68, .655, .67), B3(.60, .56, .585), B3(.40, .36, .39)), ak=B3(.70, .675, .695))),
    agiz=dict(ust=[(2989.4, 2230.4), (2992, 2226.6), (2996.4, 2223.8), (3002, 2222.6), (3008, 2222.6), (3013, 2224.2), (3016.6, 2227.2), (3018, 2230.4)], alt=[(2989.4, 2230.4), (2992.6, 2231.5), (2997, 2232.6), (3002.6, 2233.2), (3008.4, 2232.6), (3013.2, 2231.4), (3016.4, 2230.7), (3018, 2230.4)], dudak=4.9, renk=(.44, .42, .615), ark=(.5, 1.6, 1.9, 1.6, .5)))
TARIF = dict(sinon=SINON, priamos=PRIAMOS, laokoon=LAOKOON)
# ---------- yüz işlevleri: f(R,E,p,k)
def yuz_sinon(bakis=(-1., 0.), kirp=0., agiz=0., yas=0., gulus=0., parilti=1.):
    P = SINON; dl = float(yum(yas, 0, .10))*(1-.55*float(yum(yas, .2, .5)))
    def f(R, E, p, k):
        if agiz:                                     # yandan ağız: çene menteşesinden döner
            M = egri(P['hat'], 40); th = .125*agiz; H = (1243., 1974.); ym = lambda X: np.where(X < 1205, np.interp(X.ravel(), M[:, 0], M[:, 1]).reshape(X.shape), 1985.2-(X-1205)*.30).astype(f32)
            def alan(X, Y):
                ince = np.clip(H[0]-X, 0, None)*th; y0 = ym(X); a = .25+np.clip(X-1205, 0, None)*.46; q = yum(X, 1199, 1213); w = (np.clip((Y-y0)*.96/np.maximum(ince, .05), 0, 1)*(1-q)+yum(Y, y0-a, y0+a+ince*np.clip(1-(X-1205)/14, 0, 1))*q)*yum(1262-X, 0, 16); return w*(Y-H[1])*th, w*ince
            buk(R, E, p, k, (1174, 1974, 1264, 2030), alan); D = np.column_stack([(M[:, 1]-H[1])*th*.4, np.clip(H[0]-M[:, 0], 0, None)*th])*np.clip((1205.2-M[:, 0])/5., 0, 1)[:, None]**.7; L = M+D; S = Yuzey(p, k, (1182, 1974, 1214, 1998), 3); g = tane(S.h, S.w, round(k, 3), 12); X, Y = S.xy(); on = egri([L[0]+(-.2, .2), (M[0]+L[0])/2+(.75, 0), M[0]+(-.2, -.2)], 10); O = S.alan(np.vstack([M-(0, .5), L[::-1]+(0, .3), on])); v = np.clip((Y-1981)/max(2., 7.5*agiz), 0, 1); sur(R, E, S, cv2.GaussianBlur(S.kucult(O), (0, 0), max(.4, .12*k)), (B3(.058, .042, .062)+(B3(.13, .10, .30)-B3(.058, .042, .062))*(yum(v, .50, 1.1)*yum(X, 1193, 1199))[..., None])*(1+.10*g)[..., None])
            sur(R, E, S, cv2.GaussianBlur(S.kucult(S.cizgi(on, 1.3)), (0, 0), max(.4, .10*k)), B3(.095, .07, .085)); sur(R, E, S, cv2.GaussianBlur(S.kucult(S.cizgi(L, np.linspace(1.1, .4, 40))), (0, 0), max(.4, .12*k)), B3(.12, .09, .12), .85)
        if gulus > 0:
            def alan(X, Y): a = np.exp(-((X-1206)/6.2)**2-((Y-1986)/5.4)**2); b = np.exp(-((X-1217)/11)**2-((Y-1970)/10)**2); return gulus*(2.1*a+.5*b), gulus*(-2.5*a-1.15*b)
            buk(R, E, p, k, (1180, 1948, 1245, 2006), alan); S = Yuzey(p, k, (1200, 1972, 1222, 1994), 3); C = egri([(1208.4, 1984.4), (1210.6, 1981.6), (1211.8, 1978.2), (1211.6, 1974.8)], 24); sur(R, E, S, cv2.GaussianBlur(S.kucult(S.cizgi(C, np.interp(np.linspace(0, 1, 24), (0, .4, 1), (.9, .7, .1)))), (0, 0), max(.5, .32*k)), B3(.20, .17, .27), .62*gulus)
        goz_boya(R, E, p, k, P['goz'], bakis, 1-(1-kirp)*(1-.10*gulus), dl*.85, .95*gulus+.5*dl, parilti, dolu_renk=(.42, .74, .92))
        if yas > .10: damla(R, E, p, k, P['yol'], (yas-.10)/.90, 2.6)
    return f
def yuz_priamos(bakis=(1., 0.), kirp=0., agiz=0., yas=0., parilti=1., yansi=0.):
    P = PRIAMOS; dl = float(yum(yas, 0, .28))*(1-.45*float(yum(yas, .4, .8))); D = 9.5*agiz if agiz is not None else 0.
    def f(R, E, p, k):
        if agiz is not None:
            if D > .05:
                def alan(X, Y): d = D*np.exp(-((X-931)/(21+20*yum(Y, 1962, 1995)))**2)*yum(Y, 1946.5, 1958+D*1.1)*(1-yum(Y, 1994, 2036)); return d*0, d
                buk(R, E, p, k, (880, 1940, 964, 2040), alan)
            agiz_boya(R, E, p, k, P['agiz'], D, float(np.clip(agiz*1.1-.08, 0, 1)))
        ki = 1-(1-kirp)*(1-.10*dl); goz_boya(R, E, p, k, P['uzak'], bakis, ki, dl*.7, .25*dl, parilti*.45, 6, yansi*.6); goz_boya(R, E, p, k, P['yakin'], bakis, ki, dl, .35*dl, parilti, 5, yansi)
        if yas > .28: damla(R, E, p, k, P['yol'], (yas-.28)/.72, 3.9, False)
    return f
def yuz_laokoon(bakis=(-1., 0.), kirp=0., agiz=.4, kas=.6, parilti=1.):
    P = LAOKOON; D = float(np.interp(agiz, [0, .4, 1], [-8.4, 0, 14.])) if agiz is not None else 0.; ag = float(np.clip((agiz-.4)/.6, 0, 1)) if agiz is not None else 0.
    def f(R, E, p, k):
        if abs(D) > .05:
            def alan(X, Y): d = D*(1-.85*yum(X, 3030, 3062)*(1-yum(Y, 2262, 2310)))*yum(Y, 2208, 2258+max(0, D)*1.2)*(1-.5*yum(Y, 2300, 2344)); return d*0, d
            buk(R, E, p, k, (2972, 2200, 3078, 2350), alan)
        if kas > 0:
            def alan(X, Y): a = np.exp(-((X-2995)/7.5)**2-((Y-2159)/6.5)**2); b = np.exp(-((X-2975)/5.5)**2-((Y-2168)/5)**2); c = np.exp(-((X-3017)/7)**2-((Y-2155)/6)**2); return kas*(-1.5*a+1.1*b), kas*(3.6*a+2.8*b-1.*c)
            buk(R, E, p, k, (2958, 2138, 3034, 2182), alan); S = Yuzey(p, k, (2976, 2146, 2998, 2176), 3)
            for q, w_, al in (([(2991.4, 2152), (2989.6, 2157), (2989.8, 2162), (2991, 2166)], .95, .80), ([(2982.6, 2155), (2984.2, 2160), (2983.8, 2165), (2982.6, 2169)], .85, .72), ([(2986.6, 2153), (2986.8, 2158), (2986.6, 2163)], .5, .5)): sur(R, E, S, cv2.GaussianBlur(S.kucult(S.cizgi(egri(q, 24), w_*np.sin(np.linspace(.25, 2.9, 24)))), (0, 0), max(.4, .12*k)), B3(.17, .13, .17), al*kas)
        ki = 1-(1-kirp)*(1-.05*kas+.10*ag); goz_boya(R, E, p, k, P['uzak'], bakis, ki, 0, .3*kas, parilti*.7, 6); goz_boya(R, E, p, k, P['yakin'], bakis, ki, 0, .35*kas, parilti, 5)
        if agiz is not None: agiz_boya(R, E, p, k, P['agiz'], D, ag)
    return f
YUZ = dict(sinon=yuz_sinon, priamos=yuz_priamos, laokoon=yuz_laokoon)
# ---------- katları koyma
def _koy(K, ad, f, X, Y, kam, sc, rot, kw):
    p = parca(ad)
    if f is None: return koy(K, p, X, Y, kam, sc=sc, rot=rot, **kw)
    k, R, E = duzey(p, kam[2]*motor.S*sc); R, E = R.astype(f32), E.astype(f32); f(R, E, p, k); return koy(K, Gecici(p, (k, np.clip(R+.5, 0, 255).astype(np.uint8), np.clip(E+.5, 0, 255).astype(np.uint8))), X, Y, kam, sc=sc, rot=rot, **kw)
def _donus(kim, bas):
    """başın eğilmesi: (dönme, dx, dy)"""
    a, dx, dy = TARIF[kim]['egim']; return a*bas, dx*bas, dy*bas
def _kur(K, kim, katlar, x, y, boy, kam, rot, ayna, kw):
    """katlar: [(parça, yüz işlevi|None, mil'in dünyadaki yeri, yerel dönme, ek anahtarlar)] alttan üste"""
    a = kw.pop('a', 1.)
    if a <= 0: return K
    if a < 1:                                        # yarı saydamken katlar birbirinin içinden görünmesin: önce bütün çizilir, sonra karışır
        F0, E0 = K[0].copy(), K[1].copy(); _kur(K, kim, katlar, x, y, boy, kam, rot, ayna, kw)
        for q, o in ((K[0], F0), (K[1], E0)): q *= a; o *= 1-a; q += o
        return K
    P = TARIF[kim]; sc = 1. if kam is not None else boy/(P['kutu'][3]-P['kutu'][1]); kam_ = kam or (960., 540., 1.); mx, my = P['orta']; fx = -1 if ayna else 1; c, s = math.cos(rot), math.sin(rot)
    for ad, f, (X, Y), dr, ek in katlar:
        if kam is not None: gx, gy, r = X, Y, dr
        else: u, v = (X-mx)*sc*fx, (Y-my)*sc; gx, gy, r = x+u*c-v*s, y+u*s+v*c, rot+dr*fx
        q = {**kw, **ek}; q['ayna'] = bool(ayna) != bool(ek.get('ayna', False)); _koy(K, ad, f, gx, gy, kam_, sc, r, q)
    return K
def _bas(kim, ad, f, bas, nefes, donus):
    r, dx, dy = _donus(kim, bas); m = TARIF[kim]['boyun']; ek = dict(ayna=donus[0], sx=donus[1]) if donus else {}; return ad, f, (m[0]+dx, m[1]+dy-1.1*nefes), r+.006*nefes*(1 if r >= 0 else -1), ek
def yeri(kim, nokta, x=960, y=540, boy=720, kam=None, rot=0., ayna=False, bas=0., nefes=0.):
    """yüzdeki bir noktanın ekran yeri (1080p px) ve px/birim: altın iplik dudaktan, damla gözden buradan başlar"""
    P = TARIF[kim]; q = P['goze'] if nokta == 'goz' else P[nokta] if isinstance(nokta, str) else nokta; r, dx, dy = _donus(kim, bas); bx, by = P['boyun']; c, s = math.cos(r), math.sin(r); u, v = q[0]-bx, q[1]-by; X, Y = bx+dx+u*c-v*s, by+dy-1.1*nefes+u*s+v*c
    if kam is not None: return (X-kam[0])*kam[2]+960, (Y-kam[1])*kam[2]+540, kam[2]
    sc = boy/(P['kutu'][3]-P['kutu'][1]); c, s = math.cos(rot), math.sin(rot); u, v = (X-P['orta'][0])*sc*(-1 if ayna else 1), (Y-P['orta'][1])*sc; return x+u*c-v*s, y+u*s+v*c, sc
def sinon(K, x=960, y=540, boy=720, bakis=(-1., 0.), kirp=0., agiz=0., yas=0., gulus=0., bas=0., omuz=0., nefes=0., rot=0., kam=None, ayna=False, donus=None, parilti=1., **kw):
    return _kur(K, 'sinon', [('p_sinon_govde', None, (1256, 2008-6*omuz-1.7*nefes), 0., {}), _bas('sinon', 'p_sinon_bas', yuz_sinon(bakis, kirp, agiz, yas, gulus, parilti), bas+.10*omuz, nefes, donus)], x, y, boy, kam, rot, ayna, kw)
def priamos(K, x=960, y=540, boy=720, bakis=(1., 0.), kirp=0., agiz=0., yas=0., bas=0., nefes=0., yansi=0., rot=0., kam=None, ayna=False, donus=None, parilti=1., **kw):
    return _kur(K, 'priamos', [('p_priamos_govde', None, (893, 1992-1.7*nefes), 0., {}), _bas('priamos', 'p_priamos_bas', yuz_priamos(bakis, kirp, agiz, yas, parilti, yansi), bas, nefes, donus)], x, y, boy, kam, rot, ayna, kw)
def laokoon(K, x=960, y=540, boy=720, bakis=(-1., 0.), kirp=0., agiz=.4, kas=.6, bas=0., kol=0., mizrak=True, nefes=0., rot=0., kam=None, ayna=False, donus=None, parilti=1., **kw):
    """kol: + geriye (yukarı) gerilir, - ileri iner; mil omuzda. None: kol yok"""
    L = []; S0 = LAOKOON['omuz']; dy = -1.7*nefes
    if kol is not None:
        c, s = math.cos(kol), math.sin(kol); dn = lambda q: (S0[0]+(q[0]-S0[0])*c-(q[1]-S0[1])*s, S0[1]+dy+(q[0]-S0[0])*s+(q[1]-S0[1])*c)
        if mizrak: L.append(('l_mizrak', None, dn(parca('l_mizrak').mil), kol, {}))
        L.append(('p_laokoon_kol', None, dn(S0), kol, {}))
    return _kur(K, 'laokoon', L+[('p_laokoon_govde', None, (3040, 2262+dy), 0., {}), _bas('laokoon', 'p_laokoon_bas', yuz_laokoon(bakis, kirp, agiz, kas, parilti), bas, nefes, donus)], x, y, boy, kam, rot, ayna, kw)
def bas(K, kim, x=None, y=None, kam=None, sc=1., rot=0., bakis=(0., 0.), kirp=0., agiz=None, boyali=False, **kw):
    """orta plan: gerçek levhadan kesilmiş başı (l_KIM_bas) oynayan gözle koyar. x,y: boyun milinin dünya yeri (verilmezse levhadaki yeri). oyun.kisi ile: kisi(K,'l_sinon_govde',kam,t,goz_=lambda K,hx,hy,sc,r: bas(K,'sinon',hx,hy,kam,sc,r,bakis,kirp))
    agiz None: ağıza dokunmaz (gerçek levhanın ağzı). boyali: levha kesiği yerine portrenin boyalı başı"""
    m = TARIF[kim]['boyun']; f = yuz_sinon(bakis, kirp, agiz or 0.) if kim == 'sinon' else YUZ[kim](bakis, kirp, agiz); return _koy(K, f'p_{kim}_bas' if boyali else f'l_{kim}_bas', f, m[0] if x is None else x, m[1] if y is None else y, kam, sc, rot, kw)
# ---------- sözden ağız
SES = dict(a=1., e=.78, o=.74, ö=.58, ı=.50, i=.42, u=.44, ü=.40, â=1., î=.42, û=.44)
def _soz(t, L):
    import zaman
    for q in ([L] if isinstance(L, str) else L):
        c = zaman.C.get(q)
        if not c or not c['s'] <= t <= c['e']: continue
        for w, s, e in [tuple(v[:3]) for v in c['w']]:
            if s <= t < e:
                w = w.replace('İ', 'i').replace('I', 'ı').lower(); H = [(i, ch) for i, ch in enumerate(w) if ch in SES]
                if not H: return .15
                u = (t-s)/max(.04, e-s)*len(H); i = min(len(H)-1, int(u)); f_ = u-i; j, ch = H[i]; on = w[max(0, j-1):j]; son_ = w[j+1:j+2]; tb = 0. if on and on in 'bmp' else .20; ts = 0. if son_ and son_ in 'bmp' else .20; return (tb+(SES[ch]-tb)*float(yum(f_, 0, .34))) if f_ < .5 else (ts+(SES[ch]-ts)*float(1-yum(f_, .62, 1.)))
    return 0.
def soz_agzi(t, L):
    """seslendirmenin sözcük zamanlarından ağız açıklığı 0..1 (hece hece; b,m,p'de dudak kapanır). L: cümle anahtarı ya da listesi"""
    return float(sum(a*_soz(t+d, L) for d, a in ((-.035, .25), (0, .5), (.035, .25))))
# ---------- sürgü: tahta, çubuk, köprü, el
def surgu(K, x=760, y=540, sc=3., acik=0., el=1., tahta=True, kam=(960., 540., 1.), kac=74., **kw):
    """x,y: kolun kavranan yeri (kapalıyken). acik 0..1: sürgü sağa çekilir. el: 0 yok, 0..1 sağdan uzanır, 1 kavramış. tahta=False: yalnız demir (beyaz atın üstüne)"""
    d = kac*acik*sc
    if tahta: koy(K, 'l_surgu_tahta', x, y, kam, sc=sc, **kw)
    koy(K, 'l_surgu', x+d, y, kam, sc=sc, golge=.45, gx=5, gy=8, gb=6, **kw); koy(K, 'l_surgu_kopru', x, y, kam, sc=sc, golge=.4, gx=4, gy=7, gb=5, **kw)
    if el > 0: u = 1-motor.cik(el); koy(K, 'l_el_surgu', x+d+u*330*sc, y+u*100*sc, kam, sc=sc, rot=.10*u, golge=.5, gx=8, gy=14, gb=10, **kw)
    return K
YUZ_YERI = (340., -80.)      # uzanan() dünyasında yüzün ortası; tutma noktası (0,0)
def uzanan(K, kam, acik=0., demir=True, bakis=(-1., 0.), kirp=0., agiz=0., gulus=0., nefes=0., kac=74., tahta=False, **kw):
    """tek dünya: (0,0)'da sürgüyü çeken el, kolun ucunda genç adamın yüzü (340,-80). kam=(x,y,z) ile elden yüze tırmanılır (z 5-7)."""
    d = kac*acik
    if demir: surgu(K, 0, 0, 1., acik, 0, tahta, kam, kac)
    koy(K, 'l_el_surgu', d, 0, kam, golge=.5, gx=8, gy=14, gb=10, **kw); kx = .35*d; return sinon(K, bakis=bakis, kirp=kirp, agiz=agiz, gulus=gulus, nefes=nefes, kam=(kam[0]+SINON['orta'][0]-YUZ_YERI[0]-kx, kam[1]+SINON['orta'][1]-YUZ_YERI[1], kam[2]), golge=.35, gx=6, gy=10, gb=10, **kw)
