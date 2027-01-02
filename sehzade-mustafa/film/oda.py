"""Saray odası: çini duvar, perde, pencere, sofra."""
from kisi import *
_PD = {}
def perde(b, x0, x1, y0, y1, c=ZUMRUT, D=None, sal=0., ac=0., n=9, t=0., w=4.2, tohum=3, alt=None):
    """Kumaş perde: bir kez çizilir, sonra ince bir ağın üstünde gerçekten dalgalanır; ışık kıvrımların üstünde gezinir. sal: sallanma, ac: 0 kapalı, 1 yana toplanmış (sola)."""
    W_, H_, P_ = x1-x0, y1-y0, 40; z = math.ceil(b.olcek()*b.S*1.04*2)/2 if b.olcek()*b.S > .5 else math.ceil(b.olcek()*b.S*1.04*10)/10; z = min(z, 2.5); k = (round(W_), round(H_), tuple(c), id(D), n, w, tohum, z)
    if k not in _PD:
        while len(_PD) >= 7: _PD.pop(next(i for i in _PD if i != 'ag'))
        q = Tuval(z, W_+2*P_, H_+2*P_, saydam=True); q.tasi(P_, P_); _perde(q, 0, W_, 0, H_, c, D, 0., 0., n, 0., w, tohum); _PD[k] = [i.withDefaultMipmaps() for i in q.resim()]
    else: _PD[k] = _PD.pop(k)
    M, N = 36, 16; u = np.linspace(-P_/W_, 1+P_/W_, M+1)[None, :].repeat(N+1, 0); v = np.linspace(-P_/H_, 1+P_/H_, N+1)[:, None].repeat(M+1, 1); vv = np.clip(v, 0, 1.1); f1, f2 = t*2.1+(1-u)*3.2-vv*1.5, t*3.3+(1-u)*5-vv*2.3; pr_ = vv**1.35
    d = sal*(16*np.sin(f1)+9*np.sin(f2))*pr_; en = 1-.72*ac; X = x0+u*W_*en+d; Y = y0+v*H_-vv**3*(40*ac*np.sin(np.pi*np.clip(u, 0, 1))+np.abs(d)*.25); g = np.clip(1-min(.30, .42*sal)*(.5+.5*np.sin(f1*1.0+u*7+1.1))*(.35+.65*pr_), 0, 1); g = (g*255).astype(int).ravel()
    pz = [skia.Point(float(a_), float(b_)) for a_, b_ in zip(X.ravel(), Y.ravel())]; tx = [skia.Point(float(a_), float(b_)) for a_, b_ in zip(((u*W_+P_)*z).ravel(), ((v*H_+P_)*z).ravel())]; rk = [skia.ColorSetRGB(i, i, i) for i in map(int, g)]; m = M+1
    if ('ag', M, N) not in _PD.get('ag', {}): _PD.setdefault('ag', {})[('ag', M, N)] = [q for j in range(N) for i in range(M) for q in (j*m+i, j*m+i+1, (j+1)*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i)]
    V = skia.Vertices(skia.Vertices.VertexMode.kTriangles_VertexMode, pz, tx, rk, _PD['ag'][('ag', M, N)])
    for C_, im in zip(b.k, _PD[k]):
        if im is not None: C_.drawVertices(V, skia.Paint(Shader=im.makeShader(skia.TileMode.kDecal, skia.TileMode.kDecal, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))), skia.BlendMode.kModulate)
    if D is not None: b.alt = True
def _perde(b, x0, x1, y0, y1, c=ZUMRUT, D=None, sal=0., ac=0., n=9, t=0., w=4.2, tohum=3, alt=None):
    """Kumaş perde; sal: sallanma, ac: 0 kapalı, 1 yana toplanmış (sola)."""
    W_ = (x1-x0)*(1-.72*ac); r = rg(tohum, 1); L = [(x0, y0), (x0+W_, y0)]; E_ = []; m = 2*n
    for i in range(m+1): u = 1-i/m; f = math.sin(u*n*math.pi*2+.6)*(7+8*ac); s_ = sal*(16*math.sin(t*2.1+u*3.2)+9*math.sin(t*3.3+u*5)); E_.append((x0+W_*u+s_*1.0, y1+f*.5-abs(s_)*.25-(40*ac*math.sin(u*math.pi) if ac else 0)))
    p = egri([(x0, y0, 's'), ((x0+x0+W_)/2, y0+2), (x0+W_, y0, 's'), (x0+W_+sal*4*math.sin(t*2.1+2), (y0+y1)/2)]+E_+[(x0+sal*4*math.sin(t*2.1), (y0+y1)/2)]); b.boya(p, c); (b.desen(p, D, x0, y0, 1.25) if D else None); b.save(); b.kirp(p)
    for i in range(n):
        u = (i+.5)/n; xa = x0+W_*u; s_ = sal*(16*math.sin(t*2.1+u*3.2)+9*math.sin(t*3.3+u*5)); xb = xa+s_+r.uniform(-4, 4); g = W_/n; b.yika(egri([(xa+g*.10, y0-9), (xa+g*.5, y0-9), (xb+g*.62, y1+20), (xb+g*.05, y1+20)]), kar(c, MUREKKEP, .7), .55, g*.16); kivrim(b, [(xa, y0), ((xa+xb)/2+r.uniform(-3, 3), (y0+y1)/2), (xb, y1)], 3.6, a=.75, uc=(.6, .2))
    b.restore(); b.kontur(p, w*_L(b), en=80)
def kemer(x0, x1, y0, y1, t=.55):
    """Kaş kemerli açıklık."""
    w = x1-x0; xm = (x0+x1)/2; h = w*t; return egri([(x0, y1, 's'), (x0, y0+h, 's'), (x0+w*.10, y0+h*.45), (x0+w*.34, y0+h*.16), (xm, y0, 's'), (x1-w*.34, y0+h*.16), (x1-w*.10, y0+h*.45), (x1, y0+h, 's'), (x1, y1, 's')])
def kasik(b, x, y, a=0., s=1., c=rgb('c48a4e'), kirik=0., dolu=0.):
    """Tahta kaşık: sap +x yönünde 190, kepçe baş tarafta. kirik>0: yalnız o parça (1 kepçe, 2 sap)."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); L = _L(b)
    if kirik in (0, 2): p = egri([(40, -7), (110, -6), (178, -7), (192, 0), (178, 7), (110, 6), (40, 7)]) if kirik == 0 else egri([(96, -7, 's'), (104, 0, 's'), (92, 3, 's'), (100, 7, 's'), (178, 7), (192, 0), (178, -7)]); b.boya(p, c); b.yika(egri([(40, 2), (190, 2), (190, 12), (40, 12)]), SEPYA, .35, 2.5); b.kontur(p, 3.8*L, en=40); b.altin(firca([(150, -3), (176, 0)], 4, uc=(.5, .5)))
    if kirik == 1: p = egri([(40, -7), (88, -6, 's'), (94, -1, 's'), (84, 2, 's'), (90, 7, 's'), (40, 7)]); b.boya(p, c); b.kontur(p, 3.8*L)
    if kirik in (0, 1): p = egri([(52, -8), (30, -25), (-8, -31), (-44, -20), (-56, 0), (-44, 20), (-8, 31), (30, 25), (52, 8)]); b.boya(p, c); b.boya(egri([(28, -15), (-8, -21), (-36, -13), (-45, 0), (-36, 13), (-8, 21), (28, 15), (38, 0)]), kar(c, SEPYA, .45), ton=('r', 4, 8, 50, c)); b.kontur(p, 4.2*L, en=44); b.kontur(egri([(28, -15), (-8, -21), (-36, -13), (-45, 0), (-36, 13), (-8, 21), (28, 15), (38, 0)]), 2.2*L, SEPYA); (b.boya(egri([(22, -12), (-8, -17), (-32, -10), (-39, 0), (-32, 10), (-8, 17), (22, 12), (30, 0)]), SAFRAN, dolu) if dolu else None)
    b.restore()
def kase(b, x, y, s=1., c=BUZ, c2=LACIVERT, ic=SAFRAN):
    b.save(); b.tasi(x, y); b.olc(s); L = _L(b); b.yika(egri([(-90, 40), (100, 36), (150, 58), (0, 76), (-90, 62)]), SEPYA, .5, 9); p = egri([(-110, -18, 's'), (-96, 20), (-54, 52), (-30, 60), (30, 60), (54, 52), (96, 20), (110, -18, 's')]); b.boya(p, c); b.save(); b.kirp(p); [b.boya(egri([(x_, 46, 's'), (x_-13, 22), (x_, -6, 's'), (x_+13, 22)]), c2) for x_ in range(-88, 100, 29)]; b.yika(egri([(-120, -20), (-60, 0), (-50, 70), (-120, 70)]), SEPYA, .4, 10); b.restore(); b.kontur(p, 4.2*L, en=44); e = daire(0, -18, 110, 24); b.boya(e, kar(c, AK, .3)); b.boya(daire(0, -14, 96, 18), ic); b.kontur(e, 4.2*L, en=44); b.restore()
def buhar(b, x, y, t, a=.5, h=170, n=3, c=AK):
    for i in range(n): f = t*.9+i*2.1; P = [(x+(i-1)*26+10*math.sin(f+v*3)*v*2, y-h*v) for v in np.linspace(0, 1, 7)]; b.boya(firca(P, 26, bas=(.2, .8, 1., .7, .1)), c, a*.35, blur=7)
def sini(b, x, y, rx=620, ry=150, ayak=True):
    """Bakır sini: kenar dilimleri ve yaprak kazıma (eş merkezli halka yok)."""
    L = _L(b); c = rgb('c9793f'); b.yika(daire(x+10, y+ry*.62, rx*1.02, ry*.75), SEPYA, .6, 22); alt = egri([(x-rx, y, 's'), (x-rx*.97, y+34), (x-rx*.5, y+ry*.9+28), (x, y+ry+34), (x+rx*.5, y+ry*.9+28), (x+rx*.97, y+34), (x+rx, y, 's')]); b.boya(alt, kar(c, SEPYA, .5)); b.kontur(alt, 4.6*L, en=60); e = daire(x, y, rx, ry); b.boya(e, c, ton=(x-rx, y-ry, x+rx, y+ry, rgb('e2a667'))); b.save(); b.kirp(e)
    for i in range(44): a = i*2*math.pi/44; q = [(x+rx*.97*math.cos(a-.05), y+ry*.97*math.sin(a-.05)), (x+rx*.87*math.cos(a), y+ry*.86*math.sin(a)), (x+rx*.97*math.cos(a+.05), y+ry*.97*math.sin(a+.05))]; b.hat(firca(q, 3.*L, uc=(.6, .6)), SEPYA, .7)
    b.yika(egri([(x-rx, y-ry), (x+rx, y-ry), (x+rx*.9, y-ry*.55), (x, y-ry*.72), (x-rx*.9, y-ry*.55)]), SEPYA, .35, 14); b.restore(); b.kontur(e, 5.*L, en=90)
def oda(b, t=0., sal=0., perdex=(840, 1180), ac=0., hali=True):
    L = _L(b); D = altigen(GOK, rgb('eef0ea'), LAL); d = dik(-20, -20, W+20, 700); b.boya(d, rgb('dfe4e0')); b.desen(d, D, 20, 60, 1.05); b.yika(dik(-20, -20, W+20, 720), SEPYA, .16); b.yika(d, SEPYA, .30, ton=(0, 200, 0, 720, AK))
    k = dik(-20, 150, W+20, 196); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 152, .52); b.kontur(k, 3.6*L, en=80); u = dik(-20, -20, W+20, 150); b.boya(u, rgb('f0dfc0')); b.desen(u, saz(rgb('c98a7a'), rgb('d9b27a')), 0, 20, .9, a=.5)
    # pencere (solda) ve kapı perdesi
    x0, x1 = perdex; kp = kemer(x0-46, x1+46, 96, 760, .5); b.boya(kp, LAL); b.desen(kp, nokta(None, 30), 0, 0, 1.); b.kontur(kp, 5*L, en=70); ic = kemer(x0, x1, 150, 760, .5); b.boya(ic, rgb('2c2622')); b.save(); b.kirp(ic); perde(b, x0-10, x1+10, 140, 742, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')), sal, ac, 7, t); b.restore(); b.kontur(ic, 5*L, en=70)
    if hali: h = dik(-20, 700, W+20, H+20); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 40, 700, 1.25); b.yika(h, SEPYA, .5, ton=(0, 700, 0, 900, AK)); k = dik(-20, 694, W+20, 724); b.boya(k, SAFRAN); b.kontur(k, 4*L, en=80)
def kafes_isik(b, x, y, w=420, h=380, kay=.5, a=.5, n=4):
    """Kafesli pencereden düşen ışık: gölge her yere iner, kareler açık kalır."""
    p = skia.Path(); p.addPath(dik(-60, -60, W+60, H+60)); bw, bh = w/n, h/n
    for i in range(n):
        for j in range(n): u = lambda q, r: (x+q+kay*r, y+r); q = yol([u(bw*i+5, bh*j+5), u(bw*(i+1)-5, bh*j+5), u(bw*(i+1)-5, bh*(j+1)-5), u(bw*i+5, bh*(j+1)-5)], True); p.addPath(q)
    p.setFillType(skia.PathFillType.kEvenOdd); b.yika(p, rgb('6a5068'), a, 5)
__all__ = [n for n in globals() if not n.startswith('_')]+['_L']
