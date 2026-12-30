"""F03-F05-F11: iki kafile ayrılır; açılıştaki yolun aynısı, artık ne olduğunu biliyoruz. Perdenin ucu Musa'nın eline değer, tutar."""
from ortak import *
from n_yol import kafile, dunya_, sis, SOGUK, ILIK, KY_
from s_e1 import atlicik
from s_h import kf
K5 = lambda s, son=False: ykel('F05', s, son); K11 = lambda s, son=False: ykel('F11', s, son)
def T0(): return y0('F03')-1.0
XM = -262
def kam(t):
    T = T0(); a, c, e = K5('oğullarından', True), K11('atların'), K11('karar')
    return kf(t, (T, (420, 590, .84)), (ykel('F03', 'Musa')-.5, (330, 590, .86)), (y0('F05')-.3, (-150, 560, .80)), (K5('Oğullarının'), (-120, 572, .86)), (K5('eve'), (-130, 588, 1.06)), (y1('F05')+1.2, (-200, 600, 1.30)), (y0('F11')-.1, (-262, 560, 2.15)), (K11('Bence')-.2, (-264, 556, 2.30)), (c-.25, (-264, 560, 2.32)), (c+.75, (-190, 842, 1.90)), (e-.3, (-196, 842, 1.94)), (e+.75, (-176, 720, 2.75)), (K11('onu')-.1, (-178, 716, 2.86)), (K11('onu')+1.0, (-238, 606, 2.30)), (y1('F11')+2.2, (-240, 600, 2.42)))
def ordu(b, t, d):
    """Timur'un ordusu doğuya akar."""
    T = T0(); q = t-T
    for sr, (y, s, n) in enumerate(((742, .74, 13), (792, .92, 12))):
        for i in range(n):
            x = 340+d+q*250*s+i*170*s+(sr*70); f = int((t*7+i*1.3+sr) % 4); hp = -7*abs(math.sin((t*7+i)*math.pi/2))
            if x-1200 < 2600: b.save(); b.tasi(x, y+hp+10*math.sin(i*2.1)); b.olc(1.6*s); b.koy(atlicik((i+sr) % 3, b.S, 'ti', f), -112, -238, b.S*1.15); b.restore()
    x = 640+d+q*235; atli(b, 'timur', x, 902, 1.02, 1, t*7.5, 1, .35, at_=dict(col=YAGIZ, yele=SIYAH, boyun=.06, ortu=rgb('17505a')), ifade=dict(bak=(.8, 0), kas=.1), bin=dict(pelerin=rgb('0f3540'), ruz=1.), t=t) if x < 2700 else None
    for i in range(7): u = ((t*.5+i/7.) % 1); (bulut(b, 300+d+q*240+i*190-120*u, 868-10*u, .34+.42*u, rgb('d8c6b0'), .6*(1-u)*sm(u, 0, .16), tohum=i+610, ic=rgb('efe2d0'), h=66) if q < 7 else None)
def uc(b, t):
    """Perdenin esen ucu: kutunun ön kenarından çıkar, Musa'nın eline dolanır."""
    a = K11('karar')-.9; u = sm(t, a, a+1.1); tt = sm(t, K11('karar')+.35, K11('karar')+.75)
    if u <= 0: return
    w = [(1-.8*tt)*math.sin(t*5.2+i*1.1) for i in range(5)]; X0, Y0 = -150, KY_-205; TP = (X0+30, Y0-96); Hx, Hy = lerp(X0-46*u, ELX-4, tt), lerp(Y0+30+20*w[2], ELY, tt); Ex, Ey = lerp(X0-26*u, ELX-30, tt), lerp(Y0+112+14*w[3], ELY+84+5*w[3], tt); O = [TP, ((TP[0]+Hx)/2-8*u, (TP[1]+Hy)/2-10+10*w[0]), (Hx, Hy), ((Hx+Ex)/2-6, (Hy+Ey)/2+4*w[1]), (Ex, Ey)]
    p = egri(O+[((Ex+X0)/2+16, (Ey+Y0+110)/2+4), (X0+30, Y0+104)]); b.parca(p, BORDO, 'kadife', 92, 24, 16); [b.kivrim([(X0+26, Y0-60+48*k), ((Hx+X0)/2+8, (Hy+Y0)/2-14+20*k+5*w[k]), (Hx+8, Hy+4*k)], 13, 11, p) for k in range(4)]; b.kordon(egri(O, False), ALTIN, 6)
ELX, ELY = -148, KY_-208                                                                   # perdeyi tutan elin yeri
def yol_(b, t):
    T = T0(); d = 118*(t-T)-300; cx, cy, z = kam(t); dunya_(b, t, d-680, cx, cy, z, 220.); b.save(); kamera(b, cx, cy, z); ka = K11('karar')
    if t < T+8: ordu(b, t, d+300)
    el = sm(t, ka-.1, ka+.55); bk = kf(t, (T, (.55, .1)), (y0('F05'), (.75, .3)), (K5('Oğullarının')-.1, (.75, .3)), (K5('Oğullarının')+.3, (-.75, .15)), (K5('oğullarından')+.2, (-.75, .15)), (K5('eve'), (.8, .0)), (K11('Bence')-.1, (.6, .35)), (ka-.3, (.6, .35)), (ka+.1, (-.6, .8)), (K11('kimse')-.1, (-.6, .8)), (K11('kimse')+.35, (.8, .0)))
    s = sm(t, K11('kimse')-.1, K11('kimse')+.4)
    kafile(b, t, d, 0., .30, ruz=.5, mk=dict(ifade=dict(bak=bk, kas=-.05+.1*s, cat=.5+.35*s, goz=(.95+.08*s)*kirp_goz(t, T+2., T+5.2, K5('tepede')+.4, y1('F05')+.6, K11('ne')+.5, K11('Bence')+.5, ka+.9, y1('F11')+.9)), kol1=((-34, 74), (22, 128)) if el < .10 else None))
    uc(b, t)
    if el >= .02:                                                                           # perdeyi tutan kol, kumaşın önünde
        C = KIM['musa']; b.kat(min(1, (el-.02)/.08)); sx_, sy_ = -262+.07*0+66*1.02*1.02, KY_+44-396*1.02; o = lambda p, q: (lerp(p[0], q[0], el), lerp(p[1], q[1], el)); kol(b, [(sx_, sy_), o((sx_+34*1.02, sy_+66*1.02), (sx_+44, sy_+100)), o((sx_-22*1.02, sy_+120*1.02), (ELX-16, ELY-4))], 56, 38, C['kaf'], h=104, ten=C['y']['ten'], els=1.3, a=None if el < .5 else 1.1); b.restore()
    a_ = .55+.45*sm(t, T+4, y0('F05')); y_ = 1-sm(t, K5('eve'), K11('Bence')-.3); sis(b, t, KY_+8, 1.0, .42*a_*y_, 8, 26., 440, h=150, x0=-1900, ad=470); sis(b, t+9, KY_+120, 1.5, .46*a_*y_, 7, 34., 470, h=156, x0=-1900, ad=560); b.restore()
    b.boya(dik(-60, 600, 1980, 1140), (226, 224, 230), .42*a_*y_, 70)
def isik_y(t):
    """'Yol uzundu': bir gün bir gece geçer, sonra açılışın sabahı."""
    a = y1('F03')-.2; K = [(a, SOGUK), (a+1.0, OGLE), (a+2.0, AKSAM), (a+3.0, GECE_), (a+3.7, GECE_), (a+5.0, SOGUK)]
    for (p, A), (q, B) in zip(K, K[1:]):
        if p <= t < q: return harman(A, B, sm(t, p, q))
    return harman(SOGUK, ILIK, sm(t, K5('oğullarından'), K11('Bence')))
def sahne(t, S): b = Bez(S); yol_(b, t); return b, isik_y(t), None
kare = kareci(sahne)
