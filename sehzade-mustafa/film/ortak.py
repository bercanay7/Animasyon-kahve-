"""Sahnelerin ortak aletleri: saat, kamera, saklanan zemin, mürekkep geçişi, altın yazı."""
from yer import *
from yer import _L
from yer import _p_
from saat import *
SAK = {}
def lerp(a, b, u): return a+(b-a)*u
def sakla(b, ad, ciz, pay=1.):
    """Durağan parçayı bir kez çizer (pay: yakın plan için fazladan çözünürlük), sonra resim olarak koyar."""
    k = (ad, b.S, pay)
    if k not in SAK:
        if len(SAK) > 7: SAK.pop(next(iter(SAK)))
        S = b.S*pay; y = Tuval(S, W+160, H+160, saydam=True); y.alt = True; y.tasi(80, 80); ciz(y); SAK[k] = [i.withDefaultMipmaps() for i in y.resim()]
    b.save(); b.tasi(-80, -80); b.koy(SAK[k], 0, 0, b.S*pay); b.restore()
LV = {}
def levha(b, ad, ciz, w, h, x=0., y=0., pay=1.):
    """Ekrandan geniş durağan resim: bir kez çizilir, (x,y)'ye konur."""
    k = (ad, b.S, pay)
    if k not in LV:
        if len(LV) > 3: LV.pop(next(iter(LV)))
        S = b.S*pay; q = Tuval(S, w, h, saydam=True); q.alt = True; q.tasi(-x, -y); ciz(q); LV[k] = [i.withDefaultMipmaps() for i in q.resim()]
    b.save(); b.tasi(x, y); b.koy(LV[k], 0, 0, b.S*pay); b.restore()
def kamera(b, cx, cy, z, x=960., y=540., a=0.): b.tasi(x, y); b.don(a) if a else None; b.olc(z); b.tasi(-cx, -cy)
def goz_kirp(t, tohum=1, ara=3.7):
    """Göz kırpma çarpanı (1 açık)."""
    i = int((t+tohum*.77)//ara); q = (t+tohum*.77)-i*ara-.3-1.7*float(rg(tohum, i).random()); return 1-.94*max(0., 1-abs(q)/.085) if abs(q) < .085 else 1.
def nef(t, k=0.): return math.sin(t*1.55+k)
def sal(t, a, b, n=1.): return math.sin((t-a)/(b-a)*math.pi*n) if a < t < b else 0.
def anah(t, K):
    """Anahtar kareler: [(an, değer), …] arasında yumuşak geçer."""
    for (a, u), (b_, v) in zip(K, K[1:]):
        if t < b_: return lerp(u, v, sm(t, a, b_))
    return K[-1][1]
def yay_(u, k=1.7): u = max(0., min(1., u)); return 1+(k+1)*(u-1)**3+k*(u-1)**2
_YF = {}
def yazi(b, m, x, y, boy, u=1., a=1., orta=True, font='EBGaramond_500Medium.ttf', ara=0., renk_=None, cev=False):
    f = _YF.setdefault((font, boy), skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', font)), boy)); G = f.textToGlyphs(m); E_ = [w+ara for w in f.getWidths(G)]; X = x-(sum(E_)-ara)/2 if orta else x; n = len(G)
    for i, (g, w) in enumerate(zip(G, E_)):
        p = f.getPath(g); v = sm(u*(n*.30+1)-i*.30)
        if p is not None and v > 0 and m[i] != ' ':
            p.offset(X, y); (b.altin(p, a*v) if renk_ is None else b.boya(p, renk_, a*v)); (b.tel(p, MUREKKEP, 1.4, .7*a*v) if cev else None)
        X += w
def soz(b, m, x, y, boy, u=1., renk_=None, a=1., tohum=777):
    """Okunan söz: önce kendi yazısı görünür, bakarken Türkçeye döner."""
    w = boy*.27*len(m)+boy*.2; k = 1-sm(u, .25, .80); (yaziz(b, x-w, x+w, y-boy*.20, boy*.21, tohum, min(1., u*6+.001), renk_ or HARDAL, .92*a*k, boy*.062) if k > 0 and u > 0 else None); (yazi(b, m, x, y, boy, sm(u, .40, 1.), a, renk_=renk_, ara=boy*.02) if u > .4 else None)
def gen_(m, boy, font='EBGaramond_500Medium.ttf'): f = _YF.setdefault((font, boy), skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', font)), boy)); return sum(f.getWidths(f.textToGlyphs(m)))
def etiket(b, m, x, y, u=1., boy=58, a=-.02, al=1., w=None):
    """Resmin yanına yapıştırılmış ad kâğıdı; kişi ilk göründüğünde açılır. m boşsa kâğıt boş kalır."""
    if u <= 0 or al <= 0: return
    w = w or gen_(m, boy)+boy*1.25; h = boy*1.5; v = sm(min(1., u*1.5)); b.save(); b.tasi(x, y); b.don(a); b.olc(1, lerp(.86, 1., v)); (b.kat(al) if al < 1 else None); b.save(); b.kirp(dik(-w/2-40, -h, -w/2-40+(w+90)*v, h))
    p = egri([(-w/2, -h*.48, 's'), (-w*.18, -h*.51), (w*.24, -h*.47), (w/2, -h*.50, 's'), (w/2-5, -h*.14), (w/2+4, h*.20), (w/2-2, h*.50, 's'), (w*.20, h*.47), (-w*.22, h*.51), (-w/2+2, h*.48, 's'), (-w/2+6, h*.1), (-w/2-3, -h*.2)]); b.save(); b.tasi(7, 9); b.yika(p, SEPYA, .55, 9); b.restore(); b.boya(p, rgb('f7ebcf'), ton=(-w/2, -h/2, w/2, h/2, rgb('ecdcb6'))); b.kontur(p, 3.2*_L(b), SEPYA, en=60); b.restore(); (yazi(b, m, 0, boy*.29, boy, ln(u, .22, 1.), renk_=MUREKKEP) if m else None); (b.restore() if al < 1 else None); b.restore()
def adi(b, m, x, y, t, t0, sure=2.8, **k): etiket(b, m, x, y, ln(t, t0, t0+.75), al=1-sm(t, t0+sure, t0+sure+.5), **k) if t0 < t < t0+sure+.5 else None
# ---- uzaktaki asker, kar, gölge oyunu
def minik(b, x, y, s=1., c=MUREKKEP, faz=0., miz=True, a=1., bor=None):
    """Uzaktaki asker: birkaç fırça vuruşu."""
    k = 7*math.sin(faz); b.save(); b.tasi(x, y); b.olc(s); b.hat(egri([(-15, -72), (13, -72), (25, -8+k*.2), (-27, -8-k*.2)]), c, a); b.hat(firca([(-9, -10), (-10+k, 2)], 9, uc=(1, .6)), c, a); b.hat(firca([(9, -10), (10-k, 2)], 9, uc=(1, .6)), c, a); b.hat(daire(1, -82, 9.5), kar(c, rgb('caa27c'), .55), a); b.hat(egri([(11, -86, 's'), (8, -114), (-8, -118), (-24, -96), (-25, -66, 's'), (-15, -70), (-9, -90)]), bor or kar(c, rgb('cfc6b4'), .55), a)
    if miz: b.hat(firca([(18, -4), (22, -165)], 4.2, uc=(1, 1), us=.1), c, a); b.hat(egri([(18, -160), (22.5, -192, 's'), (28, -160)]), c, a)
    b.restore()
def kar_yag(b, t, n=90, tohum=1, hiz=80, boy=5., a=.95, ruz=40, c=AK):
    """Kar: boyanmamış benekler."""
    r = rg(tohum, 77); X, Y, V, B = r.uniform(0, W+200, n), r.uniform(0, H+80, n), r.uniform(.6, 1.5, n), r.uniform(.5, 1.5, n)
    L = [daire(float((X[i]-ruz*V[i]*t+30*math.sin(t*.9+i)) % (W+200))-100, float((Y[i]+hiz*V[i]*t) % (H+80))-40, float(boy*B[i])) for i in range(n)]; b.boya(topla(L), c, a)
def sil(b, x, y, s, tur, t=0., c=MUREKKEP, a=.92):
    """Gölge oyunu kişileri."""
    b.save(); b.tasi(x, y); b.olc(s)
    if tur == 'genc': p = egri([(-26, -250), (-32, -292), (4, -318), (40, -290), (36, -252), (46, -236, 's'), (32, -222), (20, -206), (14, -192), (62, -170), (70, -90), (92, 0, 's'), (-84, 0, 's'), (-60, -100), (-58, -168), (-16, -192), (-18, -214)]); b.hat(p, c, a); b.hat(firca([(30, -150), (86, -120), (104, -150)], 26, uc=(.9, .7)), c, a); b.hat(firca([(104, 0), (106, -400)], 8, uc=(1, 1), us=.1), c, a); b.hat(egri([(98, -396), (106, -430, 's'), (114, -396), (128, -340), (112, -300, 's'), (104, -350), (92, -310, 's'), (88, -350)]), c, a)
    elif tur == 'yasli': p = egri([(-4, -214), (-16, -256), (20, -284), (58, -258), (56, -220), (68, -206, 's'), (58, -190), (62, -150), (40, -136), (30, -168), (26, -130), (60, -80), (80, 0, 's'), (-80, 0, 's'), (-66, -100), (-44, -156), (4, -186)]); b.hat(p, c, a); b.hat(firca([(40, -120), (96, -96), (104, 0)], 10, uc=(1, 1)), c, a)
    b.restore()
# ---- mürekkep geçişi: yeni resim ıslak kâğıtta bir noktadan yayılır, önünde boya birikir
@njit(cache=True, fastmath=True, parallel=True)
def _yay(A, B, KK, S, mx, my, R, en, rk, rg_, rb, guc):
    h, w = A.shape[:2]; n = KK.shape[0]; o = np.empty_like(A)
    for y in prange(h):
        for x in range(w):
            X = x/S; Y = y/S; k1 = KK[int(Y*.55) % n, int(X*.55) % n, 1]; k2 = KK[int(Y*1.9+700) % n, int(X*1.9+300) % n, 1]; k3 = KK[int(Y) % n, int(X) % n, 0]
            d = math.sqrt((X-mx)**2+(Y-my)**2)+95*k1+34*k2+4*k3-R; q = -d/en; q = 0. if q < 0 else 1. if q > 1 else q; q = q*q*(3-2*q); e = math.exp(-(d/26.)**2)*guc+math.exp(-((d+30)/90.)**2)*.35*guc; e = e if e < 1 else 1.
            for c, r in ((0, rk), (1, rg_), (2, rb)): v = A[y, x, c]*(1-q)+B[y, x, c]*q; o[y, x, c] = int(v*(1-e*(1-r))+.5)
    return o
def yayil(A, B, u, S, x=960., y=540., c=MUREKKEP, en=46., guc=.85):
    """A, B: basılmış kareler (uint8). (x,y): ilk damlanın yeri."""
    if u <= 0: return A
    if u >= 1: return B
    R = max(math.hypot(a-x, b_-y) for a in (0, W) for b_ in (0, H))+260; u = u*u*(3-2*u)*.55+u*.45; return _yay(A, B, K, float(S), float(x), float(y), float(-230+(R+230)*u), float(en), c[0]/255., c[1]/255., c[2]/255., float(guc*min(1, (1-u)*6)))
def erit(A, B, u): return cv2.addWeighted(A, 1-sm(u), B, sm(u), 0)
__all__ = [n for n in globals() if not n.startswith('_')]+['_L', '_p_']
