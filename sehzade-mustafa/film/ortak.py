"""Sahnelerin ortak aletleri: saat, kamera, saklanan zemin, mürekkep geçişi, altın yazı."""
from yer import *
from yer import _L
from yer import _p_
from saat import *
SAK = {}
def lerp(a, b, u): return a+(b-a)*u
def donuk_saat(f, an=0.):
    """Saklanan resimde kişilerin soluğu sabit bir ana bağlanır. Yoksa resim ilk çizildiği ana göre değişir; film parça parça çizildiği için parça sınırında başlar yerinden oynuyordu."""
    z = SAAT[0]; SAAT[0] = an
    try: return f()
    finally: SAAT[0] = z
def sakla(b, ad, ciz, pay=1.):
    """Durağan parçayı bir kez çizer (pay: yakın plan için fazladan çözünürlük), sonra resim olarak koyar."""
    k = (ad, b.S, pay)
    if k not in SAK:
        if len(SAK) > 7: SAK.pop(next(iter(SAK)))
        S = b.S*pay; y = Tuval(S, W+160, H+160, saydam=True); y.alt = True; y.tasi(80, 80); donuk_saat(lambda: ciz(y)); SAK[k] = [i.withDefaultMipmaps() for i in y.resim()]
    b.save(); b.tasi(-80, -80); b.koy(SAK[k], 0, 0, b.S*pay); b.restore()
LV = {}
def levha(b, ad, ciz, w, h, x=0., y=0., pay=1.):
    """Ekrandan geniş durağan resim: bir kez çizilir, (x,y)'ye konur."""
    k = (ad, b.S, pay)
    if k not in LV:
        if len(LV) > 3: LV.pop(next(iter(LV)))
        S = b.S*pay; q = Tuval(S, w, h, saydam=True); q.alt = True; q.tasi(-x, -y); donuk_saat(lambda: ciz(q)); LV[k] = [i.withDefaultMipmaps() for i in q.resim()]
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
MINIK = [rgb('94433a'), rgb('3f5a7c'), rgb('4c6d54'), rgb('93703c'), rgb('6d4c66'), rgb('7c8a92')]
def minik(b, x, y, s=1., c=None, faz=0., miz=True, a=1., bor=None, k=1., tohum=0, yon=1, huz=0.):
    """Uzaktaki yeniçeri: börkü, yüzü, kuşağı, mızrağı tutan kolu seçilir. k: 1 ayakta, 0 bağdaş kurmuş. faz: 0 duruyor."""
    t_ = int(tohum); c = c or MINIK[(t_*7+3) % 6]; kk = rgb('3a2f28'); ko = kar(c, MUREKKEP, .45); d = 46*(1-k); q = 8*math.sin(faz); ten = [rgb('d9b48e'), rgb('cfa27a'), rgb('dfbf9c')][t_ % 3]; b.save(); b.tasi(x, y); b.olc(s*yon, s); b.don(.02*((t_*5) % 5-2)); (b.kat(a) if a < 1 else None)
    ay, ot, miz = ln(k, .28, .56), 1-ln(k, .44, .72), float(miz)                          # kalkarken bağdaş çözülür, bacaklar belirir: biçim tek karede değişmez. miz: mızrağın doğrulması (0-1)
    if ot > 0: p = egri([(-36, -8), (-22, -24), (20, -24), (37, -8), (22, 2), (-20, 2)]); b.boya(p, ko, ot); b.kontur(p, 2.6, a=ot, en=30); b.hat(firca([(-24, -4), (2, -13), (28, -3)], 2.4), kk, .7*ot)
    if ay > 0:
        for i in (-1, 1): f = i*7+i*q; b.hat(firca([(i*7, -32), (i*7+(f-i*7)*.6, -18), (f, -5)], 13, uc=(1, .8), us=.2), kk, ay); b.hat(firca([(f-4, -3), (f+9, -2)], 8, uc=(.9, .7), us=.2), rgb('8a6430'), ay)
    g = egri([(-12, -80+d), (10, -80+d), (18, -67+d), (16, -47+d), (21, -24+d*.35, 's'), (-21, -24+d*.35, 's'), (-16, -47+d), (-18, -67+d)]); b.boya(g, c); b.save(); b.kirp(g); b.hat(firca([(-15, -84+d), (-15, -18+d*.3)], 11, uc=(.9, .9)), ko, .7); b.hat(firca([(3, -47+d), (5, -20+d*.3)], 2.4), kk, .7); b.hat(firca([(-20, -49+d), (20, -47+d)], 7.5, uc=(1, 1), us=.1), [rgb('b9893c'), rgb('a8453a'), rgb('d9c69a')][t_ % 3]); b.restore(); b.kontur(g, 2.6, en=34)
    if miz > 0: ma = min(1., miz*2.5); b.save(); b.tasi(20, 3); b.don(1.15*(1-miz)); b.tasi(-20, -3); b.hat(firca([(20, 3), (24, -166)], 4.2, uc=(1, 1), us=.05), rgb('4a3526'), ma); b.hat(egri([(18.5, -162), (24.5, -196, 's'), (30, -162), (24.5, -152)]), rgb('56606a'), ma); b.hat(firca([(24, -150), (20, -138), (23, -130)], 5, uc=(.8, .2)), rgb('a8453a'), ma); b.restore()
    el_ = (lerp(11, 21, miz), lerp(-45, -64, miz)+d); A = [(-8, -71+d), (lerp(-6, 4, miz), -54+d), el_]; b.hat(firca(A, 13.5, uc=(.9, .75), us=.15), kk); b.hat(firca(A, 9.6, uc=(.9, .75), us=.15), kar(c, AK, .14)); b.boya(daire(el_[0]+1, el_[1], 4.6), ten); b.tel(daire(el_[0]+1, el_[1], 4.6), kk, 1.5)
    y0 = -90+d+5*huz; b.boya(daire(3+2*huz, y0, 9.4, 10.8), ten); b.tel(daire(3+2*huz, y0, 9.4, 10.8), kk, 1.9); b.boya(daire(8.2+2*huz, y0-1+2*huz, 1.35), kk)
    b.hat(egri([(-5, y0-2), (-3, y0+8), (5, y0+14), (12, y0+8), (11, y0+3), (5, y0+5), (0, y0+2)]) if t_ % 3 else firca([(4, y0+4), (11, y0+4)], 3.2), [rgb('3a2a20'), rgb('5a4330'), rgb('8f867a')][(t_//3) % 3])
    bk = egri([(13, y0-5, 's'), (13, y0-23), (7, y0-37), (-6, y0-39), (-18, y0-27), (-25, y0-7), (-26, y0+15, 's'), (-14, y0+13, 's'), (-10, y0-1), (-4, y0-8)]); b.boya(bk, bor or rgb('ece3cf')); b.hat(firca([(-6, y0-32), (-15, y0-12), (-18, y0+10)], 2.), rgb('a39a86'), .8); b.kontur(bk, 2.5, en=34); b.hat(firca([(13, y0-7), (3, y0-11), (-8, y0-7)], 5.2, uc=(.8, .7), us=.2), rgb('c2933c')); (b.restore() if a < 1 else None); b.restore()
def kar_yag(b, t, n=90, tohum=1, hiz=80, boy=5., a=.95, ruz=40, c=AK):
    """Kar: boyanmamış benekler."""
    r = rg(tohum, 77); X, Y, V, B = r.uniform(0, W+200, n), r.uniform(0, H+80, n), r.uniform(.6, 1.5, n), r.uniform(.5, 1.5, n)
    L = [daire(float((X[i]-ruz*V[i]*t+30*math.sin(t*.9+i)) % (W+200))-100, float((Y[i]+hiz*V[i]*t) % (H+80))-40, float(boy*B[i])) for i in range(n)]; b.boya(topla(L), c, a)
def _birl(L):
    p = L[0]
    for q in L[1:]: p = skia.Op(p, q, skia.kUnion_PathOp) or p
    return p
def sil(b, x, y, s, tur, t=0., c=MUREKKEP, a=.92):
    """Gölge oyunu kişileri: ikisi de sarıklı; biri dik ve elinde mızrak, öbürü beli bükük, bastonuna dayanmış."""
    b.save(); b.tasi(x, y); b.olc(s)
    if tur == 'genc': b.hat(_birl([egri([(-26, -262), (-22, -232), (-16, -206), (-60, -176), (-72, -100), (-88, 0, 's'), (96, 0, 's'), (74, -100), (60, -176), (20, -204), (24, -214), (36, -222), (42, -236), (52, -246), (44, -262, 's')]), egri([(-52, -268), (-60, -306), (-34, -338), (4, -346), (44, -336), (62, -304), (50, -262), (0, -252)]), egri([(-14, -334, 's'), (-10, -378), (16, -378), (20, -334, 's')]), firca([(40, -318), (64, -356), (52, -392)], 11, uc=(.7, .1)), firca([(30, -158), (88, -124), (112, -156)], 30, uc=(.9, .7))]), c, a); b.hat(firca([(112, 0), (114, -420)], 8, uc=(1, 1), us=.1), c, a); b.hat(egri([(104, -416), (115, -462, 's'), (125, -416), (115, -402)]), c, a)
    elif tur == 'yasli': b.hat(_birl([egri([(6, -196), (14, -176), (6, -160), (-40, -140), (-66, -92), (-80, 0, 's'), (78, 0, 's'), (58, -76), (40, -118), (56, -132), (66, -150), (76, -172), (82, -188), (74, -204, 's')]), egri([(-18, -196), (-30, -230), (-8, -262), (30, -272), (68, -262), (86, -234), (76, -200), (28, -188)]), egri([(16, -262, 's'), (22, -300), (46, -300), (48, -262, 's')]), egri([(54, -166), (84, -170), (80, -128), (58, -104), (46, -130)]), firca([(20, -110), (66, -86), (104, -104)], 24, uc=(.9, .7))]), c, a); b.hat(firca([(100, -116), (108, 0)], 9, uc=(1, 1)), c, a)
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
