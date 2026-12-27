"""Ad kartı, B01 mürekkep, B06 silinen kıyı, B07 yazı duvarı"""
from esya import *
from sehir import _rs
def kagit_zemin(c, S): h, w = int(round(H*S)), int(round(W*S)); K = gecis.bos_kagit(w, h, S); im = skia.Image.fromarray(np.ascontiguousarray(np.dstack([K, np.full((h, w), 255, np.uint8)])), colorType=skia.kRGBA_8888_ColorType); c.save(); c.scale(1/S, 1/S); c.drawImage(im, 0, 0); c.restore()
def kart(k, t):
    """ebru kâğıda geçti: yalnız altın şehir. Adı, öteki şehrin boş yerine yazılı"""
    c = k.c; kagit_zemin(c, k.S); c.save(); c.translate(1400, 540); c.scale(.98, .98); halkali(c, 40.); c.restore(); c.drawPath(daire(1400, 540, 420), skia.Paint(AntiAlias=True, Color=ren('#f4ead2', .22)))
    yazi(c, 'ATLANTİS', 500, 566, 176, boya('gelgit', ('civit', 'lacivert', 'mavi', 'civit', 'turkuaz'), .8, 0, 0, t*0)); ince(c, [(180, 632), (500, 640), (820, 630)], 'asi', (.6, 3.2, .6))
    a = Z['B01'][0]; u = ara(t, a-2.4, a-1.0)                                                                       # kalem gelir, mürekkebi damlatır
    if u > 0 and t < a+2: q = yumusak(u); kalem(c, 960+1450*(1-q), 500-420*(1-q)+4*math.sin(t*2), -42, 1.)
def murekkep(k, t):
    """damladan ada çıkar: tek kaynak bir kalemin ucudur; başka tomarlar boş; kitap yarım"""
    c = k.c; a, b = Z['B01']; kagit_zemin(c, k.S); q1, q2 = kel('B01', 'Platon'), kel('B01', 'Üstelik'); u = .06+.94*yumusak((t-a-.6)/(q2-a+.4)); on = kel('B01', 'Ondan'); X = 1290
    c.drawPath(daire(X, 540, 470), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((X, 540), 470, [ren('acik', .55), ren('acik', .18), ren('acik', 0)], [0, .6, 1])))
    c.save(); c.translate(X, 540); c.scale(.5, .5); f = ara(t, a-.6, a+1.6); koy(c, yol([(130*f*math.cos(z)*(1+.12*math.sin(3*z)), 100*f*math.sin(z)*(1+.1*math.cos(2*z))) for z in np.linspace(0, 6.283, 13)[:-1]]), boya('iri', ('fistik', 'zeytin', 'kum', 'bal', 'yesil'), .8), [('krem', 8), ('zeytin', 4)], ('yesil', 2)); c.restore()
    uc = plan(c, X, 540, 1.72, u, 'civit', True, 7., t) or (X, 540); kk = ara(t, q2+.4, q2+1.6); titr = 0 if u >= .999 else 2*math.sin(t*17); kalem(c, uc[0]+260*kk, uc[1]-300*kk+titr, -38, 1.)
    for i in range(4): v = adim(t, on+.1+i*.42, on+1.3+i*.42); v > 0 and tomar(c, 170+i*190, 150+(i % 2)*70, 150, 560-(i % 2)*90, v, 0, t, i)
YAPI = [('kiremit', 'krem'), ('turkuaz', 'kum'), ('gulbahar', 'beyaz')]
def _su_boyu(t):
    """kaç kez geldi geçti: (kuruluş, silinme) anları; son şehri çocuk eli kurar"""
    k = lambda s, n=0: kel('B06', s, n); return [(Z['B06'][0]-.6, k('Oysa')-.2), (k('Oysa')+.9, k('Her')+.9), (k('Her')+1.9, k('okuma')+1.1), (k('Siz', 1)+.1, Z['B07'][0]+1.2)]
def kiyi(k, t):
    c = k.c; T = _su_boyu(t); u0 = ara(t, Z['B06'][0]-1, Z['B06'][1]); z = 1+.10*u0; cb = kel('B06', 'Dağdaki'); zz = ara(t, cb-.5, cb+.9)*(1-ara(t, T[3][0]-.1, T[3][0]+1.3)); c.save(); c.translate(960, 540); c.scale(z*(1+.55*zz), z*(1+.55*zz)); c.translate(-960-420*zz, -540+20*zz)
    G_ = [('acik', 'gul', 'mavi'), ('mavi', 'acik', 'turkuaz')]; w_ = sum(ara(t, b-.6, b+.6)*(1 if i % 2 == 0 else -1) for i, (_, b) in enumerate(T[:3])); g0, g1, g2 = [kar(p, q, w_) for p, q in zip(*G_)]; gokyuzu(c, t, (kar(g0, 'gumus', .25), kar(g0, 'krem', .35), kar(g0, g2, .35), kar(g0, g1, .4), kar(g0, 'krem', .5)), 1.7)
    koy(c, yol([(-40, 640), (200, 610), (520, 600), (900, 610), (1240, 590), (1960, 640), (1960, 1120, 1), (-40, 1120, 1)]), boya('kumlu', ('kum', 'bal', 'krem', 'kiremit', 'toprak'), .8), [('krem', 8), ('bal', 3)], ('toprak', 1.6)); kiyi_tepe(c, t, 1500, 520, 1.)
    su_ = 0.
    for i, (a, b) in enumerate(T):
        d = ara(t, b-.75, b+.05)*(1-ara(t, b+.25, b+1.25)) if i < 3 else 0; su_ = max(su_, d)
        if a <= t < b+.1:
            r = _rs(i+31); n = 9
            for j in range(n):
                x = 130+j*98+r.uniform(-14, 14); y = 700-34*math.sin(j*1.9+i)+(j % 2)*56; v = adim(t, a+j*.09, a+.5+j*.09) if i < 3 else adim(t, a+.35+(8-j)*.46, a+.6+(8-j)*.46)
                if i < 3: c.save(); c.translate(0, 0); bel(c, v, x, y, lambda: (tapinak(c, x, y, 1.25, 'krem', YAPI[i][0], 5, 90, 46) if j == 4 else ev(c, x, y, 2.6+.5*(j % 3 == 0), *YAPI[i], ters=j % 2 > 0))); c.restore()
                else: v > 0 and _oyuncak(c, x, y, 1., j)
    if t > T[3][0]-.2:                                                                                                                  # çocuk eli son evleri kurar; aşağıdan gelir, gökten gelen el tanrı eli gibi okunuyordu
        a = T[3][0]; q = max(0, min(8, (t-a-.35)/.46)); i0 = int(q); f = yumusak((q-i0)/.8); r = _rs(34); XY = [(130+m*98+r.uniform(-14, 14), 700-34*math.sin(m*1.9+3)+(m % 2)*56) for m in range(9)]; A, B = XY[8-i0], XY[max(0, 7-i0)]; g = ara(t, a+.35+8.3*.46, a+5.6); X = A[0]+(B[0]-A[0])*f-900*g-900*(1-ara(t, a-.35, a+.25)); Y = A[1]+(B[1]-A[1])*f-40*math.sin(math.pi*f)                # yandan uzanan çocuk eli evleri tek tek bırakır (aşağıdan kalkan kol boğulan birini andırıyordu)
        q < 8 and _oyuncak(c, X, Y-4, 1., 8-i0-(f > .5)); c.save(); c.translate(X-34, Y-66); c.scale(-2.1, 2.1); kol(c, 'cocuk', (500, 130+6*math.sin(t*1.3)), (0, 0), 1, er=False, L=(270, 250), w=(40, 30, 19), poz='tut', ela=16, elters=False); c.restore()
    y0 = 860-330*su_
    if su_ > .02:                                                                                                                       # köpüklü tepe
        for i, (x_, h_) in enumerate(((-260, 330), (330, 450), (960, 360), (1640, 430))): h = h_*su_*(1+.06*math.sin(t*2+i)); kivrik(c, x_+300*(1-su_)+40*math.sin(t*.9+i), y0+.30*h, h, 1, t, s=i, n=4, en=1.25, kal=1.5)
    dalgalar(c, t, y0, n=5, dy=70, hiz=1+su_*.5); c.restore()
def _oyuncak(c, x, y, k, j):
    """çocuğun yaptığı ev: eğri büğrü, tek çizgi"""
    yer(c, x, y, k*2.4, (-7, 5, -4, 8, -6, 3, 7, -5, 4)[j]); r_ = ('mercan', 'zirnik', 'yesim', 'gul', 'acik')[j % 5]; koy(c, yol([(-15, 0, 1), (-16, -20, 1), (14, -22, 1), (15, 1, 1)]), duz('krem'), (), (r_, 3)); koy(c, yol([(-20, -19, 1), (0, -38, 1), (19, -21, 1)]), duz(r_), (), (kar(r_, 'toprak', .4), 2)); ciz(c, dik(-5, -11, 8, 11), kar(r_, 'toprak', .4), 2); c.restore()
def yazi_duvar(k, t):
    """duvardaki yazılar kıpırdar, suya döner"""
    c = k.c; a, b = Z['B07']; r_ = kel('B07', 'Rahip'); u = ara(t, r_-.3, b+1.4); z = 1.06-.06*ara(t, a-1, b); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540)
    c.drawPaint(boya('tarakli', (kar('bal', 'krem', .35), kar('bal', 'krem', .15), 'kum', 'bal', kar('bal', 'kiremit', .4)), 2.2, 0, 100, 40)); n = 7; dy = 158
    for i in range(n):
        v = yumusak((u*1.7-i*.10)); y = 70+i*dy; f = lambda x: y+v*(30+7*i)*math.sin(x*.0052+t*(1.1+.12*i)*(1 if i % 2 else -1)+i*1.7)
        if v > 0: P = [(x, f(x)-62+44*(1-v)) for x in range(-120, 2061, 90)]; p = yol(P+[(2060, 1200, 1), (-120, 1200, 1)]); koy(c, p, boya('dalga', [DENIZ, ('civit', 'lacivert', 'mavi', 'turkuaz', 'gece'), ('turkuaz', 'mavi', 'acik', 'lacivert', 'yesim')][i % 3], .9, 0, t*30*(1 if i % 2 else -1), y), [('krem', 8), ('acik', 4)], None, a=min(1, v*1.6))
        ciz(c, cizgi([(x, f(x)+66) for x in range(-60, 2000, 120)]), kar('toprak', 'krem', v), 4, 1-.5*v)
        yz = adim(t, a-1.2+i*.12, a+.6+i*.12)
        for j in range(16):
            if j/16 > yz: break
            x = 74+j*120+v*46*math.sin(t*.8+i+j*.4); im_(c, YAZI[(i*5+j*3) % 8], x, f(x)+4, 2.35, ('asi', 'civit', 'toprak')[(i+j) % 3] if v < .5 else kar('civit', 'krem', yumusak((v-.5)*2)))
    s = ara(t, a-1.2, a-.2)*(1-ara(t, r_+.4, r_+1.8))                                                                    # rahibin eli satırı izler
    if s > 0: hx = 420+900*ara(t, a-.2, r_+.9); hy = 560+18*math.sin(t*1.3); c.save(); c.translate(hx, hy+(1-s)*700); c.scale(2.7, 2.7); kol(c, 'rahip', (430, 470), (0, 0), 1, L=(345, 330), w=(52, 40, 25), poz='isaret', ela=0, er=False); c.restore()
    c.restore()
