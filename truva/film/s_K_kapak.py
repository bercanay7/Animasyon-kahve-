"""K'nin kapağı: beyaz boyalı tahta, iki altın kayış menteşe, altın sürgü; atın beyaz karnının içinde. Donanım kapak_donanim.py'deki biçimdir (yuvarlak başlı, iki çivili menteşe; iki köprülü sürgü), burada yakın plan için büyük çizilir.
python s_K_kapak.py [at karin surgu] ->
  ../parca/sK_at       g_at_kapali'nin eşi, kapağı bu kapak (166r birimi; ölçü, yer ve mil aynı: g_at_acik ile değişince kaymaz)
  ../parca/sK_karin    sürgü planının zemini: beyaz karın, tarama, kapak tahtaları, menteşeler (birim portre.uzanan dünyası; (0,0) kavrama)
  ../parca/sK_kapi     yalnız kapak (açılırken kayan parça)      ../parca/sK_surgu, sK_kopru, sK_yuva: altın çubuk + halka kulp, kapaktaki iki köprü, karındaki yuva"""
import sys, time, json, math, numpy as np, cv2
from motor import KLASOR, egri
import kapak_donanim as KD
f32 = np.float32; MUR = np.array((25, 20, 22), f32)
def oku(ad): return cv2.imread(f'{KLASOR}/{ad}.png', -1), json.load(open(f'{KLASOR}/{ad}.json'))
def yaz(ad, C, A, k, x0, y0, mil, **ek):
    q = np.dstack([np.clip(C, 0, 255), np.clip(A, 0, 1)*255]).round().astype(np.uint8); cv2.imwrite(f'{KLASOR}/{ad}.png', q, [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump(dict(olcek=k, x0=float(x0), y0=float(y0), mil=[float(v) for v in mil], **ek), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, q.shape, flush=True)
def gurultu(h, w, o, tohum): r = np.random.default_rng(tohum); g = cv2.resize(cv2.GaussianBlur(r.normal(size=(int(h/o)+4, int(w/o)+4)).astype(f32), (0, 0), 1.), (w, h), interpolation=cv2.INTER_CUBIC); return g/g.std()
class Oyma:
    """beyaz mine üstüne kara oyma çizgisi: çizgi maskesi + çizginin dibine çöken gölge. Birim: dünya; k: px/birim"""
    def __init__(s, x0, y0, x1, y1, k, tohum=5): s.x0, s.y0, s.k = x0, y0, k; s.w, s.h = int(round((x1-x0)*k)), int(round((y1-y0)*k)); s.m = np.zeros((s.h, s.w), np.uint8); s.r = np.random.default_rng(tohum)
    def T(s, P): return (np.asarray(P, np.float64)-(s.x0, s.y0))*s.k
    def dolu(s, P, m=None): m = np.zeros((s.h, s.w), np.uint8) if m is None else m; cv2.fillPoly(m, [np.round(s.T(P)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
    def ciz(s, P, kal, uc=(.25, .25), pur=.10, duz=False):
        Q = np.asarray(P, np.float64) if duz else egri(P, max(14, int(np.linalg.norm(np.diff(np.asarray(P, np.float64), axis=0), axis=1).sum()/3))); n = len(Q); u = np.linspace(0, 1, n); kl = np.interp(u, np.linspace(0, 1, len(kal)), kal) if np.ndim(kal) else np.full(n, float(kal)); kl = kl*np.minimum(1, uc[0]+(1-uc[0])*np.clip(u*6, 0, 1)**.7)*np.minimum(1, uc[1]+(1-uc[1])*np.clip((1-u)*5, 0, 1)**.7); kl = kl*(1+pur*cv2.GaussianBlur(s.r.normal(size=(1, n+8)).astype(f32), (0, 0), 1.8)[0, 4:n+4]*2.4); t = np.gradient(Q, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-6); nn = np.stack([-t[:, 1], t[:, 0]], 1)*(kl/2)[:, None]; s.dolu(np.vstack([Q+nn, (Q-nn)[::-1]]), s.m); return s
    def mine(s, ak=(232, 229, 232), golge=.30, tohum=3, leke=.030):
        """-> BGR float: beyaz mine, kabarık gölge, çizgi"""
        d = s.m.astype(f32)/255; k = s.k; y = sum(a*cv2.GaussianBlur(d, (0, 0), g*k) for g, a in ((1.2, .45), (3.4, .55), (8., .60))); n = gurultu(s.h, s.w, 34*k, tohum)*leke+gurultu(s.h, s.w, 9*k, tohum+1)*leke*.6+gurultu(s.h, s.w, 1.2*k, tohum+2)*.007; T = np.array(ak, f32)*(1-golge*np.clip(y*1.5, 0, 1)+n)[..., None]; T = T*np.array((1.0, .985, .99), f32); a = d[..., None]; return T*(1-a)+MUR*a
def donanim(x0, y0, x1, y1, k, ciz):
    """kapak_donanim'in altınını istenen pencerede ve ölçekte çizer -> (renk, alfa), k px/birim"""
    esk = KD.X0, KD.Y0, KD.X1, KD.Y1, KD.K, KD.W, KD.H
    try: KD.X0, KD.Y0, KD.X1, KD.Y1, KD.K = x0, y0, x1, y1, k*2; KD.W, KD.H = int(round((x1-x0)*k*2)), int(round((y1-y0)*k*2)); kat = KD.Kat(); ciz(kat); return kat.C, kat.A
    finally: KD.X0, KD.Y0, KD.X1, KD.Y1, KD.K, KD.W, KD.H = esk
# ---------- 166r'deki at
SOLU, SAGU, SAGA, SOLA = (538.6, 884.), (576.4, 857.5), (579.6, 938.), (543., 958.)      # kapağın köşeleri (g_at_acik'teki açıklığın içinde): menteşe sağda (sağrı yanı), sürgü solda (göğüs yanı)
def at():
    im, j = oku('g_at_kapali'); k, X0, Y0 = j['olcek'], j['x0'], j['y0']; h, w = im.shape[:2]; F = im[..., :3].astype(f32); x0, y0, x1, y1 = 514, 846, 592, 966; a, b, c, d = [int(round(v)) for v in ((y0-Y0)*k, (y1-Y0)*k, (x0-X0)*k, (x1-X0)*k)]; R = F[a:b, c:d].copy()
    ic = [(538.4, 884.2), (577.2, 854.2), (577.6, 862), (574.6, 880), (573., 900), (573.4, 918), (576., 934), (579.4, 950.5), (560, 950.6), (541.2, 951.4), (541.4, 940), (541., 920), (539.4, 900)]; m = np.zeros((b-a, d-c), np.uint8); cv2.fillPoly(m, [np.round((np.array(ic)-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 1.5).astype(f32)[..., None]/255
    O_ = Oyma(x0, y0, x1, y1, k, 9); P = lambda u, v: (np.array(SOLU)*(1-u)+np.array(SAGU)*u)*(1-v)+(np.array(SOLA)*(1-u)+np.array(SAGA)*u)*v      # kapak yüzeyi: u sağa, v aşağı
    kn = lambda *q: np.array([P(*v) for v in q]); O_.ciz(kn((0, 0), (1, 0), (1, 1), (0, 1), (0, 0)), 2.5, (1, 1), .10, True); [O_.ciz([P(u, .02), P(u+.01, .5), P(u-.005, .98)], 1.25, (.8, .8)) for u in (.27, .52, .77)]
    r = np.random.default_rng(4)
    for i in range(19): u = (i+.5)/19; v0 = r.uniform(.60, .78); O_.ciz([P(u, v0), P(u+.004, (v0+.97)/2), P(u, r.uniform(.93, .985))], .62, (.1, .4))
    for y_ in (842, 850): pass
    N = O_.mine(golge=.26, leke=.018); ms = np.clip(m*1.0, 0, 1); K = O_.dolu([P(-.03, -.02), P(1.03, -.02), P(1.03, 1.02), P(-.03, 1.02)]).astype(f32)[..., None]/255; ms = np.maximum(ms, K); R = R*(1-ms)+N*ms
    e1, e2 = P(1., 0)-P(0, 0), P(0, 1)-P(0, 0); b_ = lambda v: np.arctan2(*(P(0, v)-P(1, v))[::-1])
    def ciz(kat):
        for v in (.17, .80): o = P(1.0, v); d_ = P(.0, v)-o; KD_mentese(kat, o, d_, .40)
        o, d_ = P(.13, .50), P(-1, .50)-P(0, .50); KD_surgu(kat, o, -d_, .40)
    C, A = donanim(x0, y0, x1, y1, k, ciz); A = A[:b-a, :d-c, None]; C = C[:b-a, :d-c]; g = cv2.GaussianBlur(np.roll(A[..., 0], (5, -4), (0, 1)), (0, 0), 4)[..., None]; R = R*(1-.40*g*(1-A)); R = R*(1-A)+C; F[a:b, c:d] = R; yaz('sK_at', F, im[..., 3]/255., k, X0, Y0, j['mil'], kaynak='166r', kapak=[SOLU, SAGU, SAGA, SOLA])
def _olcekli(kat, o, d, s):
    """KD işlevleri kendi biriminde (menteşe başı 11.5 birim) çizer; s ile küçültmek için pencereyi o noktası çevresinde büyütür"""
    e = KD.X0, KD.Y0, KD.K; KD.X0, KD.Y0, KD.K = o[0]-(o[0]-e[0])/s, o[1]-(o[1]-e[1])/s, e[2]*s; return e
def KD_mentese(kat, o, d, s):
    e = _olcekli(kat, o, d, s)
    try: KD.mentese(kat, tuple(o), tuple(d))
    finally: KD.X0, KD.Y0, KD.K = e
def KD_surgu(kat, o, d, s, **kw):
    e = _olcekli(kat, o, d, s); SUR = KD.SUR; KD.SUR = (tuple(o), tuple(np.asarray(d)/np.hypot(*d)))
    try: KD.surgu(kat, **kw)
    finally: KD.X0, KD.Y0, KD.K = e; KD.SUR = SUR
# ---------- sürgü planı (portre.uzanan dünyası)
KX0, KX1, KY0, KY1 = -186., 216., -128., 162.; MENT = (-84., 130.); YUVA, KOP = -232., (-143., -74.)      # kapak; menteşelerin y'si; karındaki yuva ve kapaktaki köprülerin x'i
def karin():
    """kapağın çevresi: atın beyaz karnı (166r'deki oyma: göğüs kavisi, kaburga taraması, sağrı)"""
    x0, y0, x1, y1, k = -540, -310, 540, 310, 4; O_ = Oyma(x0, y0, x1, y1, k, 11); r = O_.r; gx = lambda y: np.interp(y, (-310, -180, -60, 60, 180, 310), (-250, -226, -218, -224, -246, -292)); Y = np.linspace(-310, 310, 40); O_.ciz(np.stack([gx(Y), Y], 1), [6, 8.5, 9, 8, 7], (1, 1), .08, True)
    for y in np.arange(-300, 316, 12.5): y = y+r.normal(0, 1.2); L = r.uniform(26, 78)*(1. if int(y) % 3 else 1.5); O_.ciz([(gx(y)-5, y), (gx(y)-5-L*.45, y+L*.10), (gx(y)-5-L, y+L*.34)], [3.4, 2.4, 1.2], (.9, .1))
    for i, y in enumerate(np.arange(-330, 330, 24.)): y = y+r.normal(0, 3); a = r.uniform(-352, -322); L = r.uniform(120, 190); O_.ciz([(a, y+r.normal(0, 2)), (a-L*.5, y+9), (a-L, y+34)], [1.4, 3.2, 3.8], (.1, .8))
    for y, a, b in ((-146, -166, 60), (-146, 96, 206), (-163, -120, 168), (-181, -176, -30), (-181, 4, 214), (-200, -90, 190), (-220, -170, 150), (-242, -60, 220), (-265, -150, 180), (-290, -40, 220)): O_.ciz([(a, y+5), ((a+b)/2, y+r.normal(0, 2)), (b, y+4)], [1.6, 3., 2.], (.15, .3))
    for y, a, b in ((182, -170, 190), (199, -96, 214), (217, -190, 90), (217, 122, 222), (236, -120, 200), (256, -200, 160), (277, -80, 220), (298, -190, 120)): O_.ciz([(a, y), ((a+b)/2, y+5+r.normal(0, 2)), (b, y+1)], [1.8, 3.2, 2.], (.15, .3))
    Y = np.linspace(-310, 310, 30); sx = lambda y: np.interp(y, (-310, -120, 60, 200, 310), (300, 262, 256, 274, 300)); O_.ciz(np.stack([sx(Y), Y], 1), [2, 5, 6, 7, 8], (.3, 1), .10, True)
    for i in range(46): x = r.uniform(278, 520); y = r.uniform(-300, 250); L = r.uniform(34, 96); O_.ciz([(x, y), (x-6-L*.06, y+L*.5), (x-2, y+L)], [1.2, 3.4, 2.], (.1, .2))
    O_.dolu([(KX0-7, KY0-7), (KX1+7, KY0-7), (KX1+7, KY1+7), (KX0-7, KY1+7)], O_.m); C = O_.mine(ak=(233, 229, 232), golge=.34, tohum=21); yaz('sK_karin', C, np.ones(C.shape[:2], f32), k, x0, y0, (0, 0))
def kapi():
    """kapak: beş beyaz boyalı tahta, çivi başları, dipte damar; sağ kenarda iki altın kayış menteşe, solda iki köprü. Zemin saydam"""
    x0, y0, x1, y1, k = -200, -142, 250, 176, 8; O_ = Oyma(x0, y0, x1, y1, k, 13); r = O_.r; X = [KX0+(KX1-KX0)*q for q in (0, .205, .40, .605, .80, 1.)]
    for a in X[1:-1]: O_.ciz([(a, KY0), (a+r.normal(0, 1), -40), (a+r.normal(0, 1.2), 60), (a, KY1)], [3.2, 3.8, 3.4, 3.8], (1, 1)); O_.ciz([(a+4.4, KY0+6), (a+4.8, 10), (a+4., KY1-10)], .9, (.1, .1))
    for a, b in zip(X, X[1:]):
        for i in range(6): x = a+(b-a)*(i+.5+r.uniform(-.25, .25))/6; v = r.uniform(30, 96); O_.ciz([(x, v), (x+r.normal(0, 1.6), (v+KY1)/2), (x+r.normal(0, 1), KY1-r.uniform(3, 12))], [.5, 1.5, 2.], (.05, .5))
        for i in range(4): x = a+(b-a)*(i+.6+r.uniform(-.2, .2))/4.2; v = r.uniform(-112, -60); O_.ciz([(x, KY0+r.uniform(3, 9)), (x+r.normal(0, 1.2), (KY0+v)/2), (x+r.normal(0, 1), v)], [1.7, 1.2, .4], (.5, .05))
        if r.random() < .8: cx, cy = (a+b)/2+r.uniform(-10, 10), r.uniform(-30, 10); [O_.ciz([(cx-3-q*4, cy-22-q*7), (cx-5-q*5, cy), (cx-3-q*4, cy+22+q*7)], .9, (.1, .1)) for q in range(2)]; [O_.ciz([(cx+3+q*4, cy-20-q*7), (cx+5+q*5, cy), (cx+3+q*4, cy+20+q*7)], .9, (.1, .1)) for q in range(2)]
    C = O_.mine(ak=(222, 216, 219), golge=.36, tohum=31, leke=.036); e = Oyma(x0, y0, x1, y1, k); A = e.dolu([(KX0, KY0), (KX1, KY0), (KX1, KY1), (KX0, KY1)]).astype(f32)/255; ce = Oyma(x0, y0, x1, y1, k, 3); [ce.ciz([p_, q_], 5.4, (1, 1), .06, True) for p_, q_ in (((KX0-2.6, KY0), (KX1+2.6, KY0)), ((KX1, KY0-2.6), (KX1, KY1+2.6)), ((KX1+2.6, KY1), (KX0-2.6, KY1)), ((KX0, KY1+2.6), (KX0, KY0-2.6)))]; c = ce.m.astype(f32)[..., None]/255; C = C*(1-c)+MUR*c; A = np.maximum(A, c[..., 0])
    W2 = 1.9
    def ciz(kat):
        for a, b in zip(X, X[1:]):
            for y in (KY0+13, KY1-13):
                if abs(y-MENT[0]) > 20 and abs(y-MENT[1]) > 14: x = (a+b)/2; KD.daire(kat, (x, y), 4.4, KD.KOYU); KD.daire(kat, (x, y), 3.1, KD.ORT*.95); KD.daire(kat, (x-.8, y-.9), 1.2, KD.ACK)
        for y, e in zip(MENT, (.02, -.03)): KD_mentese(kat, (KX1-4, y), (-1., e), 2.1)
        for x in KOP: _kopru(kat, x)
    D, B = donanim(x0, y0, x1, y1, k, ciz); g = cv2.GaussianBlur(np.roll(B, (int(4*k), int(2.5*k)), (0, 1)), (0, 0), 3.2*k)[..., None]; C = C*(1-.42*g*(1-B[..., None])); C = C*(1-B[..., None])+D; A = np.maximum(A, B); yaz('sK_kapi', C, A, k, x0, y0, (KX1, 0), kose=[(KX0, KY0), (KX1, KY0), (KX1, KY1), (KX0, KY1)])
def _alt(kat, sekil): KD.altin(kat, lambda m, s: sekil(m, s*1.75), None, None)
def _kopru(kat, x, en=15., boy=28.):
    dik = lambda m, s: cv2.fillPoly(m, [KD.q([(x-en-s, -boy-s), (x+en+s, -boy-s), (x+en+s, boy+s), (x-en-s, boy+s)])], 255, cv2.LINE_AA); _alt(kat, dik); KD.cizgi(kat, (x-en+4.5, -13.5), (x+en-4.5, -13.5), 1.1, KD.KOYU, .6); KD.cizgi(kat, (x-en+4.5, 13.5), (x+en-4.5, 13.5), 1.1, KD.KOYU, .6)
    for y in (-20.5, 20.5): KD.daire(kat, (x, y), 4.6, KD.KOYU); KD.daire(kat, (x, y), 3.3, KD.ORT); KD.daire(kat, (x-.9, y-1.), 1.3, KD.ACK*1.03)
HAL = (-31., 0., 34., 53., 5.6)                       # halka kulp: orta, yarıçaplar, yarı kalınlık. sağ yanı yumruğun içinde
def surgu():
    k = 8; x0, y0, x1, y1 = -262, -72, 30, 72
    def cubuk(kat):
        cx, cy, rx, ry, kl = HAL
        def hal(m, s): cv2.ellipse(m, tuple(map(int, KD.q((cx, cy)))), (int((rx+kl+s)*KD.K), int((ry+kl+s)*KD.K)), 0, 0, 360, 255, -1, cv2.LINE_AA); cv2.ellipse(m, tuple(map(int, KD.q((cx, cy)))), (int((rx-kl-s)*KD.K), int((ry-kl-s)*KD.K)), 0, 0, 360, 0, -1, cv2.LINE_AA)
        _alt(kat, hal); [KD.cizgi(kat, (cx+math.cos(a)*(rx-3.4), cy+math.sin(a)*(ry-3.4)), (cx+math.cos(a)*(rx+3.2), cy+math.sin(a)*(ry+3.2)), 1., KD.KOYU, .5) for a in np.radians((126, 134, 142, 218, 226, 234))]
        _alt(kat, lambda m, s: cv2.fillPoly(m, [KD.q([(-240-s, -5-s*.6), (-234-s*.4, -9.5-s), (-70+s, -9.5-s), (-70+s, 9.5+s), (-234-s*.4, 9.5+s), (-240-s, 5+s*.6)])], 255, cv2.LINE_AA)); KD.cizgi(kat, (-230, -5.6), (-76, -5.6), .9, KD.KOYU, .5); KD.cizgi(kat, (-230, 5.6), (-76, 5.6), .9, KD.KOYU, .5)
        [KD.cizgi(kat, (x, -2.8), (x+2.6, 2.8), 1., KD.KOYU, .55) for x in np.arange(-224, -78, 6.4)]
        _alt(kat, lambda m, s: cv2.circle(m, tuple(map(int, KD.q((-66, 0)))), int((14.+s)*KD.K), 255, -1, cv2.LINE_AA)); KD.daire(kat, (-66, 0), 6.6, KD.KOYU); KD.daire(kat, (-66, 0), 4.8, KD.ORT); KD.daire(kat, (-67.6, -1.8), 1.8, KD.ACK*1.03)
    C, A = donanim(x0, y0, x1, y1, k, cubuk); yaz('sK_surgu', C/np.maximum(A, 1e-3)[..., None], A, k, x0, y0, (0, 0), uc=[-240, 0], tutma=[0, 0])
    C, A = donanim(-272, -52, -30, 52, k, lambda kat: [_kopru(kat, x) for x in KOP]); yaz('sK_kopru', C/np.maximum(A, 1e-3)[..., None], A, k, -272, -52, (0, 0)); C, A = donanim(-272, -52, -30, 52, k, lambda kat: _kopru(kat, YUVA)); yaz('sK_yuva', C/np.maximum(A, 1e-3)[..., None], A, k, -272, -52, (0, 0))
if __name__ == '__main__': t = time.time(); [globals()[a]() for a in (sys.argv[1:] or ('at', 'karin', 'kapi', 'surgu'))]; print(f'{time.time()-t:.0f} sn')
