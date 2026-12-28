"""Kâğıttan kişiler: yandan ve önden baş, deniz kızının gövdesi, saç şeritleri, kol, bacak. Ölçü: baş yarıçapı 50."""
from kagit import *; from kagit import _K
D2 = math.degrees
def don(P, a, x=0., y=0., s=1.): ca, sa = math.cos(a)*s, math.sin(a)*s; return [((q[0]*ca-q[1]*sa+x), (q[0]*sa+q[1]*ca+y), *q[2:]) for q in P]
def damla(x, y, r): p = skia.Path(); p.moveTo(x, y-r*1.7); p.cubicTo(x+r*.35, y-r*.75, x+r, y-r*.2, x+r, y+r*.35); p.cubicTo(x+r, y+r*1.3, x-r, y+r*1.3, x-r, y+r*.35); p.cubicTo(x-r, y-r*.2, x-r*.35, y-r*.75, x, y-r*1.7); p.close(); return p
# ---- saç
def sac(c, x, y, a0, L, n=9, t=0., genis=34., en=20., kiv=.9, dal=.34, hiz=1.5, col=(ALTIN, BAL), h=4., yay_=.55, faz=0., cek=0., uc=1., kes=1.):
    """(x,y) çevresinden a0 yönüne akan kâğıt şeritler. kiv: ortalama kıvrılış, dal: dalga, cek: hareketle geride kalma (rad), kes<1 kısa kesilmiş."""
    sira = sorted(range(n), key=lambda i: ((i*7) % n)); u = np.linspace(0, 1, 26)
    for j in sira:
        q = (j+.5)/n-.5; l = L*(1-.42*abs(q)**1.3)*(1+.07*math.sin(j*2.4))*kes; f = a0+q*yay_+(kiv*q*1.5+cek)*u+dal*u**1.1*np.sin(3.7*u-t*hiz+j*.55+faz)+.10*np.sin(8.5*u-t*hiz*1.4+j)*u
        px = x+q*genis*-math.sin(a0)*1.6+np.cumsum(np.cos(f))*l/26; py = y+q*genis*math.cos(a0)*1.6+np.cumsum(np.sin(f))*l/26; w = en*(1-.25*abs(q))*(1-u**2.4)**.8*(.55+.45*np.minimum(1, u*5))+(.6 if kes >= 1 else en*.5)
        p = serit(np.stack([px, py], 1), w); k = serit(np.stack([px, py], 1)[5:20], w[5:20]*.12); kagit(c, ekle(p, k), kar(col[0], col[1], .5+.5*math.sin(j*2.3)), h, uc)
TUTAM = [[(-20, -20), (-50, -30), (-58, 0), (-52, 34), (-40, 52, 's'), (-34, 26), (-24, 4)],
         [(20, -52), (-12, -64), (-46, -50), (-60, -14), (-56, 22), (-62, 44, 's'), (-40, 24), (-32, -4), (-14, -30), (12, -44)],
         [(39, -30, 's'), (24, -40), (2, -40), (-18, -22), (-26, 6), (-22, 34, 's'), (-12, 12), (-2, -10), (14, -24)],
         [(41, -27, 's'), (36, -44), (18, -58), (-10, -60), (-36, -46), (-50, -20), (-50, 6), (-58, 22, 's'), (-38, 8), (-26, -16), (-4, -34), (20, -39)]]
CIZG = [((-38, -22), (-50, -2), (-46, 20), (-42, 36)), ((0, -54), (-32, -50), (-50, -22), (-50, 8)), ((28, -33), (4, -32), (-14, -12), (-20, 16)), ((33, -37), (8, -52), (-26, -42), (-42, -8))]
# ---- baş, yandan (sağa bakar; yon=-1 sola)
YUZ = [(4, -52), (24, -46), (37, -32), (41, -18), (40, -9), (47, 2), (52, 7, 's'), (46, 12), (44.5, 14.5), (47.5, 18), (44, 21, 's'), (46.5, 25), (43, 30), (42, 35), (39, 43), (28, 47), (12, 41), (0, 30), (-14, 26), (-34, 14), (-44, -8), (-38, -34), (-18, -49)]
def bas_yan(c, x, y, a=0., s=1., yon=1, ten=AK, sacr=(ALTIN, BAL), goz=1., bak=0., agiz=0., gul=0., kas=0., yanak=.55, onsac=True, damla_=0., h=5., kirpik=1, dolgu=None):
    """goz 0 kapalı 1 açık; agiz 0 kapalı 1 şarkı; gul -1..1; kas kaşın kalkışı."""
    c.save(); c.translate(x, y); c.scale(yon*s, s); c.rotate(D2(a)); Y = [list(q) for q in YUZ]
    for i in (13, 14, 15): Y[i][1] += 7*agiz; Y[i][0] -= 3.5*agiz
    Y[11][1] += 5.5*agiz; Y[12][1] += 7*agiz; Y[9][0] += .8*gul; p = egri(Y, True, 1.); kagit(c, p, ten, h)
    # göz
    gx, gy = 25+bak*1.5, -8
    if goz > .08:
        e = 8.6*goz; q = skia.Path(); q.moveTo(gx-10, gy+1.5); q.cubicTo(gx-6, gy-e*1.25, gx+5, gy-e*1.35, gx+9.5, gy-1); q.cubicTo(gx+6, gy+e*.85, gx-5, gy+e*.95, gx-10, gy+1.5); q.close(); c.drawPath(q, duz((255, 255, 252))); c.save(); c.clipPath(q, True); c.drawCircle(gx+1.4+bak*2.4, gy-.6, 7.2, duz((28, 62, 84))); c.drawCircle(gx+1.9+bak*2.6, gy-.4, 3.9, duz((12, 18, 30))); c.drawCircle(gx+4.0+bak*2.2, gy-3.3, 1.9, duz((255, 255, 255))); c.restore()
        k = skia.Path(); k.moveTo(gx-12, gy+2); k.cubicTo(gx-7, gy-e*1.35, gx+5, gy-e*1.45, gx+10.5, gy-1.6); c.drawPath(k, kalem((26, 24, 36), 2.5)); [c.drawPath(yol(q_), kalem((26, 24, 36), 2.)) for q_ in ([(gx-9.5, gy-3.5*goz), (gx-14.5, gy-7*goz)], [(gx-6, gy-6.8*goz), (gx-10, gy-11*goz)])[:2*kirpik]]
    else:
        k = skia.Path(); k.moveTo(gx-12, gy); k.cubicTo(gx-6, gy+6, gx+4, gy+6, gx+9, gy+1); c.drawPath(k, kalem((26, 24, 36), 2.4)); [c.drawPath(yol([(gx+u, gy+4.2), (gx+u-3, gy+9)]), kalem((26, 24, 36), 1.8)) for u in (-7, -2, 3)]
    b = skia.Path(); ky = -22-5*max(0, kas); b.moveTo(gx-11, ky+3.5+5*min(0, kas)*-1*.2); b.cubicTo(gx-4, ky-3.5, gx+4, ky-3.5-3*kas, gx+11, ky+1.5-5*min(0, kas)*-1+4*max(0, -kas)-3*max(0, kas)*0); c.drawPath(b, kalem(kar(sacr[1], (40, 28, 26), .35), 3.0 if kirpik else 4.2))
    if yanak > 0: c.drawCircle(12, 14, 8.5, duz(MERCAN, .30*yanak))
    # ağız
    if agiz > .08:
        q = skia.Path(); m = 7.5*agiz; q.moveTo(45.5, 16.5); q.cubicTo(38, 15, 33, 18, 32, 20.5+m*.45); q.cubicTo(34, 21+m*1.15, 41, 21+m*1.2, 45, 20.5+m*.8); q.close(); c.drawPath(q, duz((120, 34, 38)))
    else: q = skia.Path(); q.moveTo(46, 20); q.cubicTo(41, 21-1.0*gul, 37, 20.5-2.0*gul, 32.5, 20.5-5.2*gul); c.drawPath(q, kalem((168, 58, 52), 2.6))
    if damla_ > 0 and dolgu is not None: d = damla(27, 14, 5.2*damla_); c.drawPath(d, duz(dolgu)); c.drawPath(d, kalem((214, 204, 184), 1.1))
    elif damla_ > 0:                                                                       # olmayan gözyaşı: yalnız kesik kesik çizgi
        d = damla(26, 13, 7.2*damla_); c.drawPath(d, duz((255, 255, 252), .55)); k = kalem(rgb('35506e'), 1.7, .95); k.setPathEffect(skia.DashPathEffect.Make([3.6, 2.5], 0)); c.drawPath(d, k)
    if onsac:                                                                            # tepeden geriye akan tutamlar
        for i, T in enumerate(TUTAM):
            q = egri([list(z) for z in T], True, 1.); kagit(c, q, kar(sacr[0], sacr[1], (.55, .10, .45, 0)[i]), 3.6)
            m = CIZG[i]; k = skia.Path(); k.moveTo(*m[0]); k.cubicTo(*m[1], *m[2], *m[3]); c.drawPath(k, kalem(kar(sacr[1], (90, 50, 20), .25), 1.7, .75))
    c.restore()
# ---- kol
def kol(c, x, y, hx, hy, yon=1, u=72., l=66., w=17., ten=AK, h=4., el=1., ela=None, kolluk=None, om=0.):
    """Omuz (x,y), el (hx,hy); yon dirseğin tarafı. el: parmak açıklığı."""
    dx, dy = hx-x, hy-y; d = max(1e-3, min(u+l-.5, math.hypot(dx, dy))); a = math.atan2(dy, dx); q = math.acos(max(-1, min(1, (u*u+d*d-l*l)/(2*u*d)))); ex, ey = x+u*math.cos(a+yon*q), y+u*math.sin(a+yon*q); hx, hy = x+d*math.cos(a), y+d*math.sin(a); b = math.atan2(hy-ey, hx-ex)
    s = np.linspace(0, 1, 18)[:, None]; P = (1-s)**2*np.array([[x, y]])+2*s*(1-s)*np.array([[ex*1.45-.225*(x+hx), ey*1.45-.225*(y+hy)]])+s**2*np.array([[hx, hy]]); Sk = serit(P, w*(1-.42*s[:, 0])); Sk = (skia.Op(Sk, skia.Path().addCircle(x, y, om), skia.PathOp.kUnion_PathOp) or Sk) if om else Sk; kagit(c, Sk, ten, h)      # om: omuzdaki yuvarlak ek yeri
    if kolluk: m = int(18*kolluk[1]); kagit(c, serit(P[:m], w*(1.25+.5*np.linspace(0, 1, m)*kolluk[2])), kolluk[0], h)
    b = b if ela is None else ela; c.save(); c.translate(hx, hy); c.rotate(D2(b)); r = w*.42
    q = egri([(-4, -r), (6, -r*1.25), (13, -r*1.0), (24, -r*.75-3*el), (25, -r*.35-2.4*el), (16, -r*.1), (27, r*.05), (27, r*.5), (16, r*.45), (23, r*.95+1.6*el), (21, r*1.35+1.6*el), (11, r*1.15), (6, r*1.5+5*el), (2, r*1.4+4.5*el), (1, r*1.0), (-4, r)], True, .9); kagit(c, q, ten, h*.8); c.restore(); return (ex, ey), (hx, hy)
# ---- deniz kızı
class Omurga:
    """Boyun-kuyruk eğrisi. a0: boyundan aşağı yön (rad; pi/2 dik durur), kiv: (gövde, kalça, kuyruk) kıvrılması, vur: yüzüş vuruşu."""
    def __init__(o, x, y, s=1., a0=math.pi/2, kiv=(0., .2, .3), vur=.22, t=0., hiz=2.6, L=430.):
        o.s = s; n = 60; u = np.linspace(0, 1, n); o.u = u; f = a0+kiv[0]*np.clip(u/.3, 0, 1)+kiv[1]*np.clip((u-.25)/.35, 0, 1)+kiv[2]*np.clip((u-.55)/.45, 0, 1)**1.2+vur*np.clip((u-.12)/.88, 0, 1)**1.3*np.sin(4.6*u-t*hiz)*1.7
        o.f = f; o.X = x+np.concatenate([[0], np.cumsum(np.cos(f[:-1]))])*L*s/(n-1); o.Y = y+np.concatenate([[0], np.cumsum(np.sin(f[:-1]))])*L*s/(n-1)
        o.w = np.interp(u, [0, .035, .085, .145, .235, .33, .42, .58, .78, .93, 1], [20, 40, 55, 54, 38, 58, 65, 53, 30, 14, 11])*s
    def n(o, u, v=0.):
        """Eğri üstünde u, enine v (-1..1): dünya noktası ve açı."""
        x, y, a, w = (float(np.interp(u, o.u, q)) for q in (o.X, o.Y, o.f, o.w)); return x-math.sin(a)*v*w*.5, y+math.cos(a)*v*w*.5, a
    def dis(o, a, b, k=1.):
        m = (o.u >= a)&(o.u <= b); P = np.stack([o.X[m], o.Y[m]], 1); return serit(P, o.w[m]*k)
def dantel(o, a, b, sira=7, p=None):
    """Kuyruğa kesilmiş pul dizisi (delik)."""
    p = p or skia.Path(); s = o.s
    for i in range(sira):
        u = a+(b-a)*(i+.5)/sira; w = float(np.interp(u, o.u, o.w)); m = max(1, int(round(w/(13.5*s))))
        for j in range(m):
            v = ((j+.5)/m-.5)*1.62+(0 if i % 2 else 0); x, y, q = o.n(u, v); r = min(4.6*s, w/m*.34); ca, sa = math.cos(q), math.sin(q); f = lambda k, l: (x+k*ca-l*sa, y+k*sa+l*ca); p.moveTo(*f(-r*.7, -r)); p.cubicTo(*f(r*1.0, -r*.95), *f(r*1.0, r*.95), *f(-r*.7, r)); p.cubicTo(*f(r*.05, r*.45), *f(r*.05, -r*.45), *f(-r*.7, -r)); p.close()
    return p
def yuzgec(c, o, t=0., col=AK, h=4., ac=1.):
    x, y, a = o.n(1.); s = o.s
    for z in (-1, 1):
        q = a+z*(.36+.10*math.sin(t*2.6-1.0))*ac; ca, sa = math.cos(q), math.sin(q); f = lambda u, v: (x-math.cos(a)*8*s+(u*ca-z*v*sa)*s, y-math.sin(a)*8*s+(u*sa+z*v*ca)*s); E = lambda P: [(*f(*w[:2]), *w[2:]) for w in P]
        p = egri(E([(0, 0, 's'), (34, -13), (78, -15), (118, 2), (150, 40, 's'), (122, 38), (108, 34), (112, 50, 's'), (88, 38), (76, 32), (74, 44, 's'), (50, 26), (22, 12)]), True, 1.)
        for u0, v0, u1, v1, e in ((26, -2, 66, 2, 5.), (52, 11, 92, 22, 4.6), (76, -6, 124, 16, 4.6)):
            P0, P1 = f(u0, v0), f(u1, v1); ekle(p, yaprak(*P0, math.atan2(P1[1]-P0[1], P1[0]-P0[0]), math.hypot(P1[0]-P0[0], P1[1]-P0[1]), e*s))
        kagit(c, p, col, h)
    kagit(c, yaprak(x-math.cos(a)*16*s, y-math.sin(a)*16*s, a, 58*s, 12*s), col, h)
def boyun(c, x0, y0, x1, y1, h=5., ten=AK, w=19., omz=30.):
    """Baştan omza inen boyun; omuzda yumuşakça açılır."""
    a = math.atan2(y1-y0, x1-x0); n = (-math.sin(a), math.cos(a)); f = lambda x, y, k: (x+n[0]*k, y+n[1]*k); d = (math.cos(a), math.sin(a)); kagit(c, egri([(*f(x0, y0, w*.5), 's'), f((x0+x1)/2, (y0+y1)/2, w*.46), f(x1, y1, w*.66), (*f(x1+d[0]*13, y1+d[1]*13, omz), ), f(x1+d[0]*26, y1+d[1]*26, omz*.8), f(x1+d[0]*26, y1+d[1]*26, -omz*.8), f(x1+d[0]*13, y1+d[1]*13, -omz), f(x1, y1, -w*.66), f((x0+x1)/2, (y0+y1)/2, -w*.46), (*f(x0, y0, -w*.5), 's')], True, 1.), ten, h*.6)
def ustluk(c, o, col=MERCAN, h=3.5):
    """Yosun yapraklarından kesilmiş üstlük."""
    kagit(c, o.dis(.092, .27, 1.04), col, h); s = o.s; [kagit(c, yaprak(*o.n(.105, v)[:2], o.n(.1)[2]+math.pi-v*.35, 21*s, 8.5*s), kar(col, (120, 24, 30), (.15 if min(col) < 215 else .03)*(i % 2)), 2) for i, v in enumerate((-.72, -.24, .24, .72))]
    for i in range(5): v = (i-2)/2*.86; x, y, a = o.n(.255, v); kagit(c, yaprak(x, y, a+v*-.10, (46-6*abs(i-2))*s, 9*s), kar(col, (120, 24, 30), (.28 if min(col) < 215 else .04) if i % 2 else 0), h*.7)
    for i in range(4): x, y, a = o.n(.11+.036*i, 0); w = float(np.interp(.11+.036*i, o.u, o.w)); c.drawPath(yol([(x+math.sin(a)*w*.30-math.cos(a)*4*s, y-math.cos(a)*w*.30-math.sin(a)*4*s), (x+math.cos(a)*3*s, y+math.sin(a)*3*s), (x-math.sin(a)*w*.30-math.cos(a)*4*s, y+math.cos(a)*w*.30-math.sin(a)*4*s)]), kalem(kar(col, MERK, .8) if tuple(col) == MERCAN else kar(col, (40, 26, 50), .34 if min(col) < 215 else .10), 2.*s, .8))
SUS = [0.]                                                                                 # kuyruğundaki istiridye sayısı (D01'den sonra 8)
def istiridye(c, x, y, a, r, ac=.75, h=4.):
    for z, q in ((-1, .82), (1, 1.)):
        p = skia.Path(); p.moveTo(x, y); n = 5
        for i in range(n+1): b = a+z*(.10+ac*.35)+(i/n-.5)*1.75; R = r*q*(1-.10*abs(i/n-.5)); X, Y = x+math.cos(b)*R, y+math.sin(b)*R; (p.lineTo(X, Y) if i == 0 else p.quadTo(x+math.cos(b-.175)*R*1.14, y+math.sin(b-.175)*R*1.14, X, Y))
        p.close(); kagit(c, p, rgb('8f7fae') if z < 0 else rgb('c9a6c4'), h)
        for i in range(1, n): b = a+z*(.10+ac*.35)+(i/n-.5)*1.75; c.drawPath(yol([(x+math.cos(b)*r*q*.25, y+math.sin(b)*r*q*.25), (x+math.cos(b)*r*q*.86, y+math.sin(b)*r*q*.86)]), kalem(rgb('f1dfe6') if z > 0 else rgb('c3b4d6'), 1.5))
def isyeri(o, i): u = .40+.066*i; z = -1 if i % 2 else 1; x, y, a = o.n(u, .82*z); return x, y, a+z*math.pi/2*.92
def istiridyeler(c, o, k, h=4.):
    for i in range(8):
        if k > i: x, y, a = isyeri(o, i); istiridye(c, x, y, a, 31*o.s, .15, h*.8)
def denizkizi(c, x, y, s=1., yon=1, t=0., a0=math.pi/2, kiv=(0., .2, .3), vur=.22, hiz=2.6, basa=0., ka=None, kb=None, sac_=None, ust=MERCAN, sacr=(ALTIN, BAL), h=5., omg=None, sus=None, onde=None, **yz):
    """(x,y) boyun. yon -1 ise ayna. ka/kb: arka ve ön kolun el noktası (boyuna göre, s=1 ölçüsünde)."""
    c.save(); c.translate(x, y); c.scale(yon*s, s); o = omg or Omurga(0, 0, 1., a0, kiv, vur, t, hiz); so = o.n(.095, 0); S = dict(a0=2.35, L=250, n=11, genis=34, en=24, t=t); S.update(sac_ or {}); bx, by = 9+30*math.sin(basa), -38+10*abs(basa)
    if ka is not None: kol(c, so[0]-7, so[1]+3, *ka, yon=1, h=h*.7)
    sac(c, bx-24, by-6, col=sacr, h=h*.8, **S)
    boyun(c, bx-8, by+14, o.X[2], o.Y[2]+6, h); yuzgec(c, o, t, h=h*.8); kagit(c, ekle(o.dis(.05, 1.), dantel(o, .36, .95, 11)), AK, h); istiridyeler(c, o, (SUS[0] if ust == MERCAN else 0) if sus is None else sus, h); (onde(c, o) if onde else None); ustluk(c, o, ust); bas_yan(c, bx, by, basa, 1., 1, sacr=sacr, h=h, **yz)
    if kb is not None: kol(c, so[0]+3, so[1]+4, *kb, yon=1, h=h)
    c.restore(); return o

# ---- önden baş ve kâğıt bebek
ONYUZ = [(0, -52), (26, -46), (42, -24), (42, 4), (33, 28), (15, 43), (0, 48), (-15, 43), (-33, 28), (-42, 4), (-42, -24), (-26, -46)]
def goz_on(c, x, y, z, goz=1., bak=(0, 0), k=1.):
    c.save(); c.translate(x, y); c.scale(z*k, k)
    if goz > .08:
        e = 8*goz; q = skia.Path(); q.moveTo(-9.5, 1.5); q.cubicTo(-5, -e*1.2, 5, -e*1.35, 10, -1.5); q.cubicTo(6, e*.9, -5, e*.9, -9.5, 1.5); q.close(); c.drawPath(q, duz((255, 255, 252))); c.save(); c.clipPath(q, True); X, Y = bak[0]*4*z, bak[1]*3; c.drawCircle(X, Y-.4, 6.9, duz((28, 62, 84))); c.drawCircle(X, Y-.4, 3.7, duz((12, 18, 30))); c.drawCircle(X+2.2*z, Y-3.0, 1.8, duz((255, 255, 255))); c.restore(); k_ = skia.Path(); k_.moveTo(-10, 2); k_.cubicTo(-5, -e*1.3, 5, -e*1.45, 11.5, -2.5); c.drawPath(k_, kalem((26, 24, 36), 2.4)); c.drawPath(yol([(10, -3*goz), (15, -7*goz)]), kalem((26, 24, 36), 1.9))
    else: k_ = skia.Path(); k_.moveTo(-10, 0); k_.cubicTo(-4, 6, 5, 6, 11, 0); c.drawPath(k_, kalem((26, 24, 36), 2.3))
    c.restore()
def bas_on(c, x, y, a=0., s=1., ten=AK, sacr=(ALTIN, BAL), goz=1., bak=(0, 0), agiz=0., gul=.5, h=5., renkli=1., kas=0., sactur=0, kasc=None, t=0., yanak=.5):
    """sactur 0: ortadan ayrık uzun, 1: topuz, 2: kısa (erkek), 3: örgü taç."""
    c.save(); c.translate(x, y); c.rotate(D2(a)); c.scale(s, s); kagit(c, egri(ONYUZ, True, 1.), ten, h)
    if renkli > .5:
        for z in (-1, 1): goz_on(c, 17.5*z, -3, z, goz, bak); k = skia.Path(); k.moveTo(9*z, -19-2*kas+4*max(0, -kas)); k.cubicTo(14*z, -24-4*kas, 21*z, -24-3*kas, 28*z, -18-1*kas); c.drawPath(k, kalem(kasc or kar(sacr[1], (40, 28, 26), .35), 2.9)); (c.drawCircle(25*z, 14, 7.5, duz(MERCAN, .3*yanak)) if yanak > 0 else None)
        c.drawPath(yol([(-1, 6), (3.5, 12), (-2.5, 13)]), kalem((206, 178, 156), 2.0))
        if agiz > .08: c.drawPath(skia.Path().addOval(skia.Rect.MakeLTRB(-8-1*agiz, 21, 8+1*agiz, 23+13*agiz)), duz((120, 34, 38)))
        else: k = skia.Path(); k.moveTo(-9, 25-3*gul); k.cubicTo(-4, 25+4*gul, 4, 25+4*gul, 9, 25-3*gul); c.drawPath(k, kalem((168, 58, 52), 2.6))
    else: [c.drawPath(yaprak(17.5*z-7*z, 0, (0 if z > 0 else math.pi)+.0, 15, 2.6, .10*z), duz((40, 74, 86), .9)) for z in (-1, 1)]; c.drawPath(yaprak(-8, 23, 0, 16, 1.4, .0), duz((40, 74, 86), .9))
    col = [kar(AK, q, renkli) for q in sacr]
    if sactur in (0, 1, 3):
        for z in (-1, 1): kagit(c, egri([(0, -46, 's'), (16*z, -40), (32*z, -20), (38*z, 6), (44*z, 28, 's'), (56*z, 4), (54*z, -30), (34*z, -58), (8*z, -64), (-4*z, -60)], True, 1.), col[0], 4); k = skia.Path(); k.moveTo(6*z, -54); k.cubicTo(26*z, -52, 44*z, -30, 47*z, 8); c.drawPath(k, kalem(kar(col[1], (90, 50, 20), .25*renkli), 1.8, .8))
    if sactur == 1: kagit(c, skia.Path().addCircle(0, -72, 21), col[0], 4); c.drawPath(skia.Path().addCircle(0, -72, 11), kalem(col[1], 2))
    if sactur == 2: kagit(c, egri([(-42, -6, 's'), (-50, -30), (-34, -60), (4, -66), (38, -56), (48, -28), (43, -4, 's'), (34, -26), (10, -34), (-8, -44), (-26, -30)], True, 1.), col[0], 4)
    if sactur == 3:
        for i in range(9): b = math.pi*(1.08-1.16*i/8+0); kagit(c, yaprak(-math.cos(b)*-50-0, -18-math.sin(b)*44, b+math.pi/2, 27, 9), col[i % 2], 3)
    c.restore()
def sac_on(c, x, y, s=1., L=230, t=0., col=(ALTIN, BAL), renkli=1., h=3., kes=1.): [sac(c, x+z*24*s, y-8*s, math.pi/2-z*.42, L*s, 6, t+z, 26*s, 24*s, .5, .22, 1.3, tuple(kar(AK, q, renkli) for q in col), h, faz=z, yay_=.5, kes=kes) for z in (-1, 1)]
def kiz_on(c, x, y, s=1., t=0., sacr=(ALTIN, BAL), ust=MERCAN, renkli=1., kolA=None, kolB=None, h=4., basa=0., L=400., sal=0., kes=1., sacL=230, **yz):
    """Önden deniz kızı; (x,y) boyun. kolA sol el, kolB sağ el (boyuna göre)."""
    c.save(); c.translate(x, y); c.scale(s, s); o = Omurga(0, 0, 1., math.pi/2, (0, sal*.4, sal), .05+.05*abs(sal), t, 2.2, L); sac_on(c, 0, -38, 1., sacL, t, sacr, renkli, kes=kes)
    for q, z in ((kolA, -1), (kolB, 1)):
        if q is not None: kol(c, z*24, 34, *q, yon=z, h=h*.7)
    boyun(c, 0, -10, 0, 16, h); yuzgec(c, o, t, h=h); kagit(c, ekle(o.dis(.05, 1.), dantel(o, .36, .95, 11)), AK, h); istiridyeler(c, o, SUS[0] if ust == MERCAN else 0, h); ustluk(c, o, kar(AK, ust, renkli), h=h*.8); bas_on(c, 0, -38, basa, sacr=sacr, h=h, renkli=renkli, t=t, **yz); c.restore()
# ---- insan (yandan)
def insan(c, x, y, s=1., yon=1, t=0., ust=PETROL, alt=KREM, ten=AK, basa=0., gov=0., ka=(30, 175), kb=(45, 170), ay=((-14, 0), (16, 0)), etek=None, cizme=MUR, sac_=None, sactur='kisa', sacr=((38, 34, 44), (22, 20, 28)), h=5., kusak=None, yaka=None, ton=None, dirsek=(1, 1), kolr=None, tac=False, **yz):
    """(x,y) ayakların ortası. Boyun -395, kalça -205. etek: (renk, en, boy, sallanma) olursa elbise. ton: tek renk (heykel)."""
    F = (lambda q: ton) if ton else (lambda q: q); c.save(); c.translate(x, y); c.scale(yon*s, s); kx, ky = 0, -205; ca, sa = math.cos(gov), math.sin(gov); f = lambda u, v: (kx+u*ca-v*sa, ky+u*sa+v*ca); nx, ny = f(4, -178); ox, oy = f(2, -152); bx, by = nx+8+30*math.sin(basa), ny-42
    kc = F(kolr or ust); kol(c, ox-7, oy+3, nx+ka[0], ny+ka[1], yon=dirsek[0], ten=F(ten), h=h*.6, w=19, kolluk=(kc, .86, .15))
    if sac_ is not None: sac(c, bx-24, by-6, col=tuple(F(q) for q in sacr), h=h*.7, **{**dict(a0=1.95, L=230, n=11, genis=34, en=24, t=t, dal=.12), **sac_})
    if etek is None:
        for i, (ax, ay_) in enumerate(ay):
            kr = F(kar(alt, (40, 40, 60), .16 if i == 0 else 0)); K = _bacak(kx-9+20*i*.6, ky-6, ax, ay_-16, 1); kagit(c, serit(K, np.linspace(42, 25, len(K))), kr, h*.7); kagit(c, serit(K[len(K)//2+2:], np.linspace(32, 28, len(K)-len(K)//2-2)), F(cizme), h*.5); kagit(c, egri([(ax-15, ay_-26, 's'), (ax+14, ay_-26), (ax+21, ay_-12), (ax+40, ay_-6), (ax+39, ay_, 's'), (ax-16, ay_, 's')], True, 1.), F(cizme), h*.6)
    boyun(c, bx-6, by+16, nx, ny+2, h, F(ten), 21, 27)
    G = [f(-27, -158), f(-2, -170), f(23, -156), f(35, -126), f(29, -78), f(23, -42), f(31, 2), (*f(35, 30 if etek is None else 8), 's'), (*f(-34, 30 if etek is None else 8), 's'), f(-31, 0), f(-24, -44), f(-33, -100), f(-35, -134)] if etek is None else [f(-23, -160), f(-2, -168), f(19, -157), f(27, -128), f(21, -74), f(17, -42), f(24, -8), (*f(26, 8), 's'), (*f(-27, 8), 's'), f(-24, -8), f(-18, -44), f(-23, -100), f(-28, -134)]
    if etek is not None:
        er, en, eb, es = etek; q = [f(-19, -44), f(17, -44)]; n = 9; R = [(en*(i/(n-1)-.5)*-1+es*30+0*i, ky+eb+(7 if i % 2 else 0)) for i in range(n)]; p = skia.Path(); p.moveTo(*q[1]); p.cubicTo(q[1][0]+26, ky+20, R[0][0]-en*.10+es*-12, ky+eb*.55, *R[0]); [p.quadTo((R[i][0]+R[i+1][0])/2, R[i][1]+12, *R[i+1]) for i in range(n-1)]; p.cubicTo(R[-1][0]+en*.10+es*-12, ky+eb*.55, q[0][0]-26, ky+20, *q[0]); p.close(); kagit(c, p, F(er), h)
        for i in range(1, 5): u = i/5-.5; k = skia.Path(); k.moveTo(q[0][0]+(i/5)*(q[1][0]-q[0][0]), ky-30); k.cubicTo(-u*-30, ky+eb*.3, u*en*.7+es*8, ky+eb*.6, u*en+es*30, ky+eb-4); c.drawPath(k, kalem(kar(F(er), (30, 26, 40), .30), 2.0, .7))
    kagit(c, egri(G, True, 1.), F(ust), h)
    if yaka: kagit(c, egri([(*f(-20, -163), 's'), f(2, -150), (*f(20, -160), 's'), f(16, -128), (*f(4, -112), 's'), f(-10, -132)], True, 1.), F(yaka), 2.5)
    if kusak: kagit(c, yol([f(-27, -48), f(25, -46), f(26, -31), f(-28, -33)], True), F(kusak), 2.5)
    b_ = {**dict(sacr=sacr), **yz}
    if ton: _bas_heykel(c, bx, by, basa, ton, h, sactur)
    else:
        bas_yan(c, bx, by, basa, 1., 1, ten=ten, h=h, onsac=sactur == 'uzun', **b_)
        if sactur != 'uzun': c.save(); c.translate(bx, by); c.rotate(D2(basa)); erkek_sac(c, sacr, sactur); c.restore()
    if tac: c.save(); c.translate(bx, by); c.rotate(D2(basa)); kagit(c, yol([(-40, -46), (-44, -78), (-26, -62), (-14, -88), (-2, -64), (14, -84), (18, -60), (30, -70), (28, -44)], True), ALTIN, 4); c.restore()
    kol(c, ox+2, oy+4, nx+kb[0], ny+kb[1], yon=dirsek[1], ten=F(ten), h=h, w=19, kolluk=(kc, .86, .15)); c.restore(); return bx, by
def _bacak(x, y, ax, ay, yon=1, u=100., l=96.):
    dx, dy = ax-x, ay-y; d = max(1., min(u+l-.5, math.hypot(dx, dy))); a = math.atan2(dy, dx); q = math.acos(max(-1, min(1, (u*u+d*d-l*l)/(2*u*d)))); ex, ey = x+u*math.cos(a-yon*q), y+u*math.sin(a-yon*q); s = np.linspace(0, 1, 16)[:, None]; return (1-s)**2*np.array([[x, y]])+2*s*(1-s)*np.array([[ex*1.5-.25*(x+ax), ey*1.5-.25*(y+ay)]])+s**2*np.array([[ax, ay]])
ESAC = {'kisa': [(47, -34, 's'), (44, -52), (22, -66), (-8, -66), (-36, -54), (-52, -28), (-52, -4), (-46, 14), (-50, 26, 's'), (-32, 22), (-26, 8), (-14, 0), (-12, 13, 's'), (-3, -4), (0, -18), (12, -30), (26, -32), (33, -24, 's'), (36, -34)],
        'topuz': [(39, -30, 's'), (36, -46), (16, -58), (-14, -60), (-44, -42), (-56, -10), (-44, 18, 's'), (-24, 6), (-8, -12), (10, -28)]}
def erkek_sac(c, sacr, tur='kisa'):
    if tur == 'topuz': kagit(c, skia.Path().addCircle(-54, -30, 25), sacr[1], 4); c.drawPath(skia.Path().addCircle(-54, -30, 13), kalem(sacr[0], 2.2))
    kagit(c, egri(ESAC[tur], True, 1.), sacr[0], 4)
    for w_ in (((34, -40), (6, -52), (-30, -40), (-42, 0)), ((26, -34), (4, -38), (-20, -22), (-30, 4))): k = skia.Path(); k.moveTo(*w_[0]); k.cubicTo(*w_[1], *w_[2], *w_[3]); c.drawPath(k, kalem(kar(sacr[0], (150, 140, 160), .28), 1.8, .8))
def _bas_heykel(c, x, y, a, ton, h, tur='kisa'):
    c.save(); c.translate(x, y); c.rotate(D2(a)); kagit(c, egri([list(q) for q in YUZ], True, 1.), ton, h); g = kar(ton, (70, 90, 110), .5); k = skia.Path(); k.moveTo(13, -8); k.cubicTo(19, -14, 29, -14, 34, -9); k.moveTo(14, -7); k.cubicTo(20, -3, 28, -3, 33, -8); c.drawPath(k, kalem(g, 2.)); c.drawPath(yol([(33, 20), (45, 20)]), kalem(g, 2.)); kagit(c, egri(ESAC['kisa'], True, 1.), kar(ton, (120, 140, 160), .16), 4); [(k := skia.Path(), k.moveTo(*w_[0]), k.cubicTo(*w_[1], *w_[2], *w_[3]), c.drawPath(k, kalem(kar(ton, (90, 110, 130), .42), 2.2))) for w_ in (((36, -40), (6, -54), (-32, -44), (-46, 6)), ((30, -34), (6, -40), (-22, -28), (-38, 14)), ((14, -32), (-2, -26), (-16, -14), (-22, 2)), ((20, -58), (-10, -66), (-42, -50), (-52, -14)))]; c.restore()
PRENS = dict(ust=rgb('31537a'), alt=rgb('9d9593'), yaka=AK, kusak=ALTIN, cizme=MUR, kirpik=0, yanak=.3)
def sapka(c, bx, by, a, col, h=4): c.save(); c.translate(bx, by); c.rotate(D2(a)); kagit(c, egri([(-54, -44, 's'), (-40, -78), (-4, -90), (34, -80), (46, -46, 's')], True), col, h); kagit(c, egri([(-68, -36, 's'), (-20, -48), (24, -46), (70, -30, 's'), (20, -38), (-20, -38)], True), kar(col, (0, 0, 0), .25), h); c.restore()
