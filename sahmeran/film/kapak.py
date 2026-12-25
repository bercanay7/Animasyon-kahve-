"""Kapaklar: python kapak.py KLASOR"""
import sys; from s_hij import *
BEB = os.path.dirname(os.path.abspath(__file__))+'/../../thor/font/bebas.ttf'
def yazi_(c, s, x, y, boy, r=R('F3EAD7'), golge=True):
    f = skia.Font(skia.Typeface.MakeFromFile(BEB), boy); p = metin_yolu(s, f); q = skia.Path(); p.offset(x, y, q)
    if golge: o = skia.Path(); skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=boy*.09, StrokeJoin=skia.Paint.kRound_Join).getFillPath(q, o); c.B.drawPath(o, skia.Paint(AntiAlias=True, Color=R('07060C', 235))); c.Y.drawPath(o, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut))
    c.dol(q, r); return q
def cizgiler(im, P, guc=1.):
    for Q, w in P:
        A = np.zeros((PH, PW), f32); E_ = A.copy(); Q = Q*OLC
        for a, b in zip(Q, Q[1:]): cv2.line(A, tuple(int(k*16) for k in a), tuple(int(k*16) for k in b), 1., w, cv2.LINE_AA, 4); cv2.line(E_, tuple(int((k+4)*16) for k in a), tuple(int((k+4)*16) for k in b), 1., w+2, cv2.LINE_AA, 4)
        h = cv2.GaussianBlur(A, (0, 0), 7); im = im*(1-.7*E_)[..., None]+(A*1.1+h*.8)[..., None]*np.array([.98, 1., 1.], f32)*guc
    return im
def k1():
    """yarısı duvaklı yüz, camda çatlak: DÜĞÜNE GİTTİ."""
    a, c, y = Cam(), Cam(), Cam(); zemin(a, '081533', '0B3440'); g = np.random.default_rng(8); [yildiz(a, g.uniform(0, 1100), g.uniform(0, H), float(g.choice([7, 10, 15])), i) for i in range(34)]
    yuz(c, 1370, 640, 2.05, 0., bak=(-.35, .1), kirp=.12, tac=True, kas=.3, gul=-.2); d = Cam()
    with d.icinde(cok([(1392, -20), (1960, -20), (1960, 1100), (1340, 1100)])): duvak(d, 1370, 640, 2.05, 1., 0., r=(200, 16, 26), a=165)
    yazi_(y, 'DÜĞÜNE', 70, 470, 400, R('E8242B')); yazi_(y, 'GİTTİ.', 70, 850, 400)
    im = isle(ust(y.diz(), ust(d.diz(), ust(c.diz(), a.diz(), .6, 16, 20, 26)), .5, 8, 10, 12), (.15, -.25), 0., 0, 0, 1.45, .10, vin=.7, cam=.6)
    g = np.random.default_rng(12); X, Y_ = 1404, 372; L = []; A_ = [-.62, -1.35, -2.25, -2.9, 2.45, 1.92, 1.30, .62, .05]; U = [900, 480, 420, 330, 420, 860, 860, 620, 560]; K_ = []
    for i, (a, u) in enumerate(zip(A_, U)): P = _catla([(X, Y_)]+[(X+u*r*math.cos(a+g.normal(0, .05)), Y_+u*r*math.sin(a+g.normal(0, .05))) for r in (.3, .62, 1.)], 30+i, 5, 3); L.append((P, 4 if i in (0, 5, 6) else 3)); K_.append(P)
    return cizgiler(im, L, .95)
def k2():
    """dev altın göz, bebeğinde bir adam: SÖYLEME."""
    c, y = Cam(), Cam(); zemin(c, '0C2438', '0B3A44'); z = 7.4; ox, oy = 1330-56*z, 600+15*z
    with c.yer(ox, oy, z): yuz(c, 0, 0, 1., 0., kirp=.03, bak=(0, 0))
    X, Y_ = 1330, 600; q = oval(X, Y_, 62, 142); c.dol(q, R('07060A'))
    with c.icinde(q): c.allik(X, Y_+40, 150, 'E9AE2B', 90); insan(c, X, Y_+150, .36, 1, 'camsab', 'camsab', kafa_=dict(sakal=.42, kas=1.), kollar=[dict(P=[(-92, -420), (-150, -300), (-80, -210)], el_poz='tut'), dict(P=[(92, -420), (150, -300), (80, -210)], el_poz='tut')])
    c.cz(q, 11); c.dol(daire(X-66, Y_-76, 22), AK); yazi_(y, 'YERİMİ', 70, 330, 300); yazi_(y, 'SÖYLEME.', 70, 1010, 300, R('F2B632')); return isle(ust(y.diz(), c.diz(), .5, 8, 10, 12), (.1, -.2), 0., 0, 0, 1.5, .06, vin=.6, cam=.5)
from ortak import _catla
if __name__ == '__main__':
    for a, f in (('A', k1), ('B', k2)): im = (np.clip(f(), 0, 1)*255).astype(np.uint8); cv2.imwrite(f'{sys.argv[1]}/kapak_{a}.jpg', cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA), [1, 95])
