"""Sahnelerin ortak dili: kamera, yazı, sütun geçişi, düşen cam, biçim değiştirme."""
from dunya import *; from saat import *
_D = os.path.dirname(os.path.abspath(__file__))+'/../font/'; FR = skia.Typeface.MakeFromFile(_D+'unifraktur.ttf'); CZ = skia.Typeface.MakeFromFile(_D+'cinzel.ttf')
@bellek
def _yol(s, boy, ad):
    f = skia.Font(FR if ad == 'fr' else CZ, boy); q = skia.Path(); x = 0.
    for g, w in zip(f.textToGlyphs(s), f.getWidths(f.textToGlyphs(s))):
        p = f.getPath(g)
        if p: q.addPath(p, x, 0)
        x += w
    return q, x
def yazi(v, s, x, y, boy, r=None, ad='cz', orta=True, al=1.):
    """boya yazı (camın üstünde)"""
    q, w = _yol(s, boy, ad); p = skia.Path(q); p.offset(x-(w/2 if orta else 0), y); v.C.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(r or BOYA, int(255*al)))); return w
def kam(v, cx=960, cy=540, z=1.): return v.yer(960-cx*z, 540-cy*z, z)
def tasan(q, n=64):
    """kapalı yolu n noktaya böler (biçim değiştirme için)"""
    m = skia.PathMeasure(q, True); L = m.getLength(); P = np.array([[*(lambda o: (o.x(), o.y()))(m.getPosTan(L*i/n)[0])] for i in range(n)]); i = int(np.argmin(P[:, 0]-P[:, 1]*.2)); P = np.roll(P, -i, 0); A = np.sum(P[:, 0]*np.roll(P[:, 1], -1)-np.roll(P[:, 0], -1)*P[:, 1]); return P if A > 0 else np.roll(P[::-1], 1, 0)
def kemer(x, y, w, h, uc=1.):
    """sivri kemerli pencere: (x, y) sol alt, w en, h boy"""
    q = skia.Path(); s_ = y-h+w*.86*uc; q.moveTo(x, y); q.lineTo(x, s_); q.cubicTo(x, s_-w*.42*uc, x+w*.28, y-h+w*.10, x+w/2, y-h); q.cubicTo(x+w*.72, y-h+w*.10, x+w, s_-w*.42*uc, x+w, s_); q.lineTo(x+w, y); q.close(); return q
FARE_B = tasan(egri([(-172, -10), (-140, -12), (-104, 6), (-66, 4), (-58, -26), (-20, -44), (16, -42), (24, -58), (44, -58), (52, -36), (64, -20), (96, 6), (90, 14), (60, 22), (54, 42), (40, 42), (34, 26), (-6, 28), (-16, 42), (-32, 42), (-38, 26), (-62, 20), (-104, 18), (-142, 0)], True, .4), 144)
COCUK_B = tasan(cok([(-7, -4), (-36, -4), (-37, -60), (-34, -104), (-46, -106), (-46, -150), (-58, -112), (-76, -120), (-62, -176), (-46, -222), (-26, -236), (-16, -240), (-16, -250)]+[(54*math.sin(a), -298-54*math.cos(a)) for a in np.linspace(-2.82, 2.82, 26)]+[(16, -250), (16, -240), (26, -236), (46, -222), (62, -176), (76, -120), (58, -112), (46, -150), (46, -106), (34, -104), (37, -60), (36, -4), (7, -4), (4, -70), (0, -78), (-4, -70)]), 144)
def bicim(A, B, u): return egri((A*(1-u)+B*u)[::2], True, .45)
def duser(t, t0, tohum=0, g=2300.):
    """camdan kopan parça: (dx, dy, dönü) ; t0'dan önce yok"""
    u = max(0., t-t0); r = R_(tohum); s = min(u, .18)/.18; k = max(0., u-.18); return (60*r.uniform(.3, 1.6)*k+3*math.sin(u*60)*s*(k == 0), .5*g*k*k, (.05*s+k*r.uniform(-1.4, 1.8)))
@bellek
def _sutun(w=150):
    """iki pencere arasındaki taş sütun (RGB 0..1 değil, u8)"""
    n = np.random.default_rng(8); x = np.linspace(-1, 1, round(w*OLC)); pr = np.interp(x, [-1, -.82, -.7, -.55, -.35, 0, .35, .55, .7, .82, 1], [.02, .16, .05, .20, .10, .26, .12, .22, .06, .14, .02]); a = np.tile(pr[None], (PH, 1)); d = cv2.GaussianBlur(n.standard_normal((PH, len(x))).astype(f32), (0, 0), 1.4*OLC+.2); a = a*(1+.35*d/d.std()*.35)
    for y in range(0, PH, max(1, round(270*OLC))): a[y:y+max(1, round(5*OLC))] *= .35
    return np.clip(a[..., None]*np.array([.62, .66, .72])*255, 0, 255).astype(np.uint8)
def sutunla(a, b, s):
    """kamera sağa yürür: a sola çıkar, sütun geçer, b sağdan girer"""
    S = _sutun(); w = S.shape[1]; K = np.concatenate([a, S, b], 1); d = (PW+w); x = int(round(d*ss(s))); im = K[:, x:x+PW]; hz = abs(d*(ss(s+.02)-ss(s-.02))/.04/22); n = int(hz*.35)|1
    im = cv2.blur(im, (n, 1)) if n > 2 else im.copy(); return im
def sagdan(t, guc=.9, r=520): return (1930, 430, r, guc*nota(t))
