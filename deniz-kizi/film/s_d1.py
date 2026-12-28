"""D01: büyükanne sekiz istiridyeyi kuyruğa takar; her kapanışta kuyruk irkilir. Kız silkinip yukarı fırlar."""
from dunya import *; from dunya import _pen, _d; from kisi import istiridye, isyeri, SUS; from saat import Z, kel; import s_d
a_ = lambda i: Z[i][0]
NINE = dict(sacr=((206, 208, 214), (150, 154, 168)), ust=rgb('6b4a78'))
def T_d1(): return a_('D01')-1.35
def t_ist(i): return kel('D01', 'büyükannesi')+.15+.26*i
def oda(c, t, T=0.):
    zemin(c, rgb('3d3357'), ('r', 960, 430, 1150, rgb('6d5480')))
    for x, w, hh in ((960, 330, 640), (330, 190, 470), (1590, 190, 470)):
        p = _pen(x, 800, w*1.16, hh*1.10); kagit(c, p, rgb('8d6f8f'), 9); p = _pen(x, 800, w, hh); kagit(c, p, rgb('1f6a72'), 1); c.save(); c.clipPath(p, True); parla(c, x, 330, 380, KOPUK, .32); kabarciklar(c, t+x, 6, int(x), x-w/2, x+w/2, 50); (balik_surusu(c, (760+46*(t-T)-200) % 900+500, 470, 6, t, .5, 1, 4, GUL, 80) if x == 960 else None); c.restore(); golge(c, p, 0)
    kagit(c, yol([(-60, 860), (W+60, 846), (W+60, 1200), (-60, 1200)], True), rgb('5a4472'), 14); [c.drawPath(yol([(960+(q-960)*.72, 856), (960+(q-960)*1.7, 1100)]), kalem(rgb('4a3862'), 4)) for q in range(-300, 2300, 190)]
def kare_d1(c, t):
    T0 = T_d1(); aci, sus_ = kel('D01', '"Acıyor')-.15, kel('D01', '"Süs')-.15; b = Z['D01'][1]; oda(c, t, T_d1()); K = [t_ist(i) for i in range(8)]; n = sum(t > k+.42 for k in K); ir = sum(math.exp(-(t-k-.42)*7)*math.sin((t-k-.42)*38) for k in K if t > k+.42); yuz = max([math.exp(-(t-k-.42)*3.2) for k in K if t > k+.42]+[0]); sz = sm(t, aci, aci+.4)*(1-sm(t, b+.1, b+.5))
    kk = 0. if s_c_KALK() is None else max(0., t-s_c_KALK()); sil = math.sin(kk*24)*max(0, 1-kk/.50)*sm(kk, 0, .16) if kk > 0 else 0; cek = 60*sm(kk, .05, .40)-2500*max(0., kk-.40)**2
    # sandık
    kagit(c, egri([(1120, 838, 's'), (1140, 768), (1390, 768), (1410, 838, 's'), (1392, 912, 's'), (1138, 912, 's')], True), rgb('b98399'), 12); kagit(c, skia.Path().addOval(skia.Rect.MakeLTRB(1118, 744, 1412, 800)), rgb('35263f'), 3); [istiridye(c, 1160+62*j, 792+6*(j % 2), -1.4+.2*j, 40, .5) for j in range(4) if j*2+1 >= n or True]
    gx, gy = 610, 352+cek+8*math.sin(t*1.3); O = []
    def onde(cc, o): O.append(o)
    denizkizi(c, gx, gy, 1.62, 1, t, a0=1.62+.05*sil, kiv=(0, -.42, -.86+.10*ir+.35*sil), vur=.05, hiz=1.7, basa=(.26*sz+.16*yuz)*(1-min(1, kk*4))-.4*min(1, kk*2.4), ka=(58, 92-20*yuz), kb=(74-20*sz, 84-30*sz+(-160*min(1, kk*3))), sac_=dict(L=225, n=11, a0=2.4+.3*sil), sus=n, onde=onde, gul=.35-.55*yuz-.75*sz+.6*min(1, kk*3), kas=.7*yuz+.7*sz, goz=1.-.55*min(1, yuz*1.2)*(yuz > .35), bak=.2, agiz=.3*sz*(.5+.5*math.sin(t*9))*(t < sus_), h=6)
    o = O[0]
    for i, k in enumerate(K):
        if k < t <= k+.42: v = (t-k)/.42; v = v*v*(3-2*v); x, y, a = isyeri(o, i); X, Y = gx+1.62*x, gy+1.62*y; x0, y0 = 1180+30*(i % 5), 790; istiridye(c, x0+(X-x0)*v, y0+(Y-y0)*v-190*math.sin(math.pi*v), -1.3+(a+1.3)*v, 50, 1.1-.95*v, 9)
    if kk > .1: [kabarcik(c, 700+30*i+20*math.sin(i*2), 900-460*(kk-.1)*(1+.3*(i % 3))+30*math.sin(i*5), 8+5*(i % 3), max(0, 1-kk*.7)) for i in range(9)]
    el = sm(t, sus_, sus_+.4); ver = max([math.sin(math.pi*ln(t, k-.18, k+.30)) for k in K]+[0]); nx = 1500; s_ = math.sin(t*5)*.03*(t > sus_)*(t < b)
    denizkizi(c, nx, 392+6*math.sin(t*1.1+2), 1.56, -1, t+3, a0=1.56, kiv=(0, .25, .55), vur=.05, hiz=1.5, basa=.10+.10*ver-.10*el+s_, ka=(70+30*ver, 120-20*ver), kb=(96-8*el, 86-78*el+9*math.sin(t*5)*el-20*ver), sac_=dict(L=120, n=9, a0=2.3, hiz=1.), gul=.35, kas=.35*el, agiz=.35*el*(.5+.5*math.sin(t*10))*(t < b), bak=.1, h=6, sus=0, **NINE)
    c.save(); c.translate(nx, 392+6*math.sin(t*1.1+2)); c.scale(-1.56, 1.56); q = .10+.10*ver-.10*el+s_; c.translate(9+30*math.sin(q), -38+10*abs(q)); c.rotate(D2(q)); kagit(c, yol([(-34, -52), (-40, -84), (-22, -66), (-10, -96), (2, -68), (18, -90), (22, -62), (34, -74), (30, -46)], True), ALTIN, 5); [kagit(c, skia.Path().addCircle(x_, y_, 5), AK, 2) for x_, y_ in ((-40, -86), (-10, -98), (18, -92))]; c.restore()
def s_c_KALK(): import s_c; return s_c.KALK[0]
