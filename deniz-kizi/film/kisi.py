"""Kâğıttan kişiler: yandan ve önden baş, deniz kızının gövdesi, saç şeritleri, kol, bacak. Ölçü: baş yarıçapı 50."""
from kagit import *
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
# ---- baş, yandan (sağa bakar; yon=-1 sola)
YUZ = [(4, -52), (24, -46), (37, -32), (41, -18), (40, -9), (47, 2), (52, 7, 's'), (46, 12), (44.5, 14.5), (47.5, 18), (44, 21, 's'), (46.5, 25), (43, 30), (42, 35), (39, 43), (28, 47), (12, 41), (0, 30), (-14, 26), (-34, 14), (-44, -8), (-38, -34), (-18, -49)]
def bas_yan(c, x, y, a=0., s=1., yon=1, ten=AK, sacr=(ALTIN, BAL), goz=1., bak=0., agiz=0., gul=0., kas=0., yanak=.55, onsac=True, damla_=0., h=5., kulak=True, dolgu=None):
    """goz 0 kapalı 1 açık; agiz 0 kapalı 1 şarkı; gul -1..1; kas kaşın kalkışı."""
    c.save(); c.translate(x, y); c.scale(yon*s, s); c.rotate(D2(a)); Y = [list(q) for q in YUZ]
    for i in (13, 14, 15): Y[i][1] += 7*agiz; Y[i][0] -= 3.5*agiz
    Y[11][1] += 5.5*agiz; Y[12][1] += 7*agiz; Y[9][0] += .8*gul; p = egri(Y, True, 1.); kagit(c, p, ten, h)
    # göz
    gx, gy = 25+bak*1.5, -8
    if goz > .08:
        e = 8.6*goz; q = skia.Path(); q.moveTo(gx-10, gy+1.5); q.cubicTo(gx-6, gy-e*1.25, gx+5, gy-e*1.35, gx+9.5, gy-1); q.cubicTo(gx+6, gy+e*.85, gx-5, gy+e*.95, gx-10, gy+1.5); q.close(); c.drawPath(q, duz((255, 255, 252))); c.save(); c.clipPath(q, True); c.drawCircle(gx+1.4+bak*2.4, gy-.6, 7.2, duz((28, 62, 84))); c.drawCircle(gx+1.9+bak*2.6, gy-.4, 3.9, duz((12, 18, 30))); c.drawCircle(gx+4.0+bak*2.2, gy-3.3, 1.9, duz((255, 255, 255))); c.restore()
        k = skia.Path(); k.moveTo(gx-12, gy+2); k.cubicTo(gx-7, gy-e*1.35, gx+5, gy-e*1.45, gx+10.5, gy-1.6); c.drawPath(k, kalem((26, 24, 36), 2.5)); c.drawPath(yol([(gx-9.5, gy-3.5*goz), (gx-15, gy-7.5*goz)]), kalem((26, 24, 36), 2.1)); c.drawPath(yol([(gx-6, gy-6.8*goz), (gx-10.5, gy-11.5*goz)]), kalem((26, 24, 36), 1.9))
    else:
        k = skia.Path(); k.moveTo(gx-12, gy); k.cubicTo(gx-6, gy+6, gx+4, gy+6, gx+9, gy+1); c.drawPath(k, kalem((26, 24, 36), 2.4)); [c.drawPath(yol([(gx+u, gy+4.2), (gx+u-3, gy+9)]), kalem((26, 24, 36), 1.8)) for u in (-7, -2, 3)]
    b = skia.Path(); ky = -22-5*max(0, kas); b.moveTo(gx-11, ky+3.5+5*min(0, kas)*-1*.2); b.cubicTo(gx-4, ky-3.5, gx+4, ky-3.5-3*kas, gx+11, ky+1.5-5*min(0, kas)*-1+4*max(0, -kas)-3*max(0, kas)*0); c.drawPath(b, kalem(kar(sacr[1], (40, 28, 26), .35), 3.0))
    if yanak > 0: c.drawCircle(12, 14, 8.5, duz(MERCAN, .30*yanak))
    # ağız
    if agiz > .08:
        q = skia.Path(); m = 7.5*agiz; q.moveTo(45.5, 16.5); q.cubicTo(38, 15, 33, 18, 32, 20.5+m*.45); q.cubicTo(34, 21+m*1.15, 41, 21+m*1.2, 45, 20.5+m*.8); q.close(); c.drawPath(q, duz((120, 34, 38)))
    else: q = skia.Path(); q.moveTo(46, 20); q.cubicTo(41, 21-1.0*gul, 37, 20.5-2.0*gul, 32.5, 20.5-5.2*gul); c.drawPath(q, kalem((168, 58, 52), 2.6))
    if damla_ > 0: d = damla(27, 14, 5.2*damla_); c.drawPath(d, duz((24, 60, 78) if dolgu is None else dolgu)); c.drawPath(d, kalem((214, 204, 184), 1.1))
    if onsac:                                                                            # alından geriye taranmış ön tutam
        q = egri([(39, -30, 's'), (30, -44), (8, -58), (-22, -56), (-46, -36), (-53, -6), (-44, 22), (-30, 30, 's'), (-24, 8), (-10, -8), (6, -20), (24, -26)], True, 1.); kagit(c, q, sacr[0], 4.5)
        for w_ in (((31, -35), (8, -40), (-20, -28), (-38, 2)), ((24, -31), (6, -31), (-14, -18), (-31, 12))): k = skia.Path(); k.moveTo(*w_[0]); k.cubicTo(*w_[1], *w_[2], *w_[3]); c.drawPath(k, kalem(sacr[1], 2.2, .9))
    c.restore()
# ---- kol
def kol(c, x, y, hx, hy, yon=1, u=54., l=50., w=13., ten=AK, h=4., el=1., ela=None, kolluk=None):
    """Omuz (x,y), el (hx,hy); yon dirseğin tarafı. el: parmak açıklığı."""
    dx, dy = hx-x, hy-y; d = max(1e-3, min(u+l-.5, math.hypot(dx, dy))); a = math.atan2(dy, dx); q = math.acos(max(-1, min(1, (u*u+d*d-l*l)/(2*u*d)))); ex, ey = x+u*math.cos(a+yon*q), y+u*math.sin(a+yon*q); hx, hy = x+d*math.cos(a), y+d*math.sin(a); b = math.atan2(hy-ey, hx-ex)
    s = np.linspace(0, 1, 18)[:, None]; P = (1-s)**2*np.array([[x, y]])+2*s*(1-s)*np.array([[ex*1.45-.225*(x+hx), ey*1.45-.225*(y+hy)]])+s**2*np.array([[hx, hy]]); kagit(c, serit(P, w*(1-.42*s[:, 0])), ten, h)
    if kolluk: m = int(18*kolluk[1]); kagit(c, serit(P[:m], w*(1.25+.5*np.linspace(0, 1, m)*kolluk[2])), kolluk[0], h)
    b = b if ela is None else ela; c.save(); c.translate(hx, hy); c.rotate(D2(b)); r = w*.42
    q = egri([(-4, -r), (6, -r*1.25), (13, -r*1.0), (24, -r*.75-3*el), (25, -r*.35-2.4*el), (16, -r*.1), (27, r*.05), (27, r*.5), (16, r*.45), (23, r*.95+1.6*el), (21, r*1.35+1.6*el), (11, r*1.15), (6, r*1.5+5*el), (2, r*1.4+4.5*el), (1, r*1.0), (-4, r)], True, .9); kagit(c, q, ten, h*.8); c.restore(); return (ex, ey), (hx, hy)
# ---- deniz kızı
class Omurga:
    """Boyun-kuyruk eğrisi. a0: boyundan aşağı yön (rad; pi/2 dik durur), kiv: (gövde, kalça, kuyruk) kıvrılması, vur: yüzüş vuruşu."""
    def __init__(o, x, y, s=1., a0=math.pi/2, kiv=(0., .2, .3), vur=.22, t=0., hiz=2.6, L=330.):
        o.s = s; n = 60; u = np.linspace(0, 1, n); o.u = u; f = a0+kiv[0]*np.clip(u/.3, 0, 1)+kiv[1]*np.clip((u-.25)/.35, 0, 1)+kiv[2]*np.clip((u-.55)/.45, 0, 1)**1.2+vur*np.clip((u-.12)/.88, 0, 1)**1.3*np.sin(4.6*u-t*hiz)*1.7
        o.f = f; o.X = x+np.concatenate([[0], np.cumsum(np.cos(f[:-1]))])*L*s/(n-1); o.Y = y+np.concatenate([[0], np.cumsum(np.sin(f[:-1]))])*L*s/(n-1)
        o.w = np.interp(u, [0, .035, .075, .15, .24, .33, .42, .58, .78, .93, 1], [13, 14, 36, 42, 31, 44, 48, 38, 21, 10.5, 8.5])*s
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
        q = a+z*(.42+.10*math.sin(t*2.6-1.0))*ac; L = 92*s; p = yaprak(x-math.cos(a)*6*s, y-math.sin(a)*6*s, q, L, 25*s, .16*z)
        for k in range(3): u = .30+.19*k; p2 = yaprak(x+math.cos(q)*L*u*.98-math.sin(q)*z*L*.035*k, y+math.sin(q)*L*u*.98+math.cos(q)*z*L*.035*k, q+z*.10, 21*s, 3.6*s); ekle(p, p2)
        kagit(c, p, col, h)
    kagit(c, yaprak(x-math.cos(a)*10*s, y-math.sin(a)*10*s, a, 46*s, 9*s), col, h)
def ustluk(c, o, col=MERCAN, h=3.5):
    """Yosun yapraklarından kesilmiş üstlük."""
    kagit(c, o.dis(.075, .27, 1.05), col, h); s = o.s
    for i in range(5): v = (i-2)/2*.86; x, y, a = o.n(.255, v); kagit(c, yaprak(x, y, a+v*-.10, (34-5*abs(i-2))*s, 6.5*s), kar(col, MERK, .28 if i % 2 else 0), h*.7)
    for i in range(4): x, y, a = o.n(.11+.036*i, 0); w = float(np.interp(.11+.036*i, o.u, o.w)); c.drawPath(yol([(x+math.sin(a)*w*.30-math.cos(a)*4*s, y-math.cos(a)*w*.30-math.sin(a)*4*s), (x+math.cos(a)*3*s, y+math.sin(a)*3*s), (x-math.sin(a)*w*.30-math.cos(a)*4*s, y+math.cos(a)*w*.30-math.sin(a)*4*s)]), kalem(MERK, 2.*s, .8))
def denizkizi(c, x, y, s=1., yon=1, t=0., a0=math.pi/2, kiv=(0., .2, .3), vur=.22, hiz=2.6, basa=0., ka=None, kb=None, sac_=None, ust=MERCAN, sacr=(ALTIN, BAL), h=5., omg=None, **yz):
    """(x,y) boyun. yon -1 ise ayna. ka/kb: arka ve ön kolun el noktası (boyuna göre, s=1 ölçüsünde)."""
    c.save(); c.translate(x, y); c.scale(yon*s, s); o = omg or Omurga(0, 0, 1., a0, kiv, vur, t, hiz); so = o.n(.095, 0); S = dict(a0=2.55, L=190, n=9, genis=30, en=21, t=t); S.update(sac_ or {}); bx, by = 5+30*math.sin(basa), -40+0*basa
    if ka is not None: kol(c, so[0]-5, so[1], *ka, yon=1, h=h*.7)
    sac(c, bx-24, by-6, col=sacr, h=h*.8, **S)
    yuzgec(c, o, t, h=h*.8); kagit(c, ekle(o.dis(.0, 1.), dantel(o, .36, .95, 11)), AK, h); ustluk(c, o, ust); bas_yan(c, bx, by, basa, 1., 1, sacr=sacr, h=h, **yz)
    if kb is not None: kol(c, so[0]+3, so[1]+4, *kb, yon=1, h=h)
    c.restore(); return o
