"""D: yukarı. Yapraklar üstten iner, her biri daha aydınlık; son yaprak göktür. Sonra gemi, fenerler."""
from dunya import *; from saat import Z, kel, SOZ, SON; import s_c
a_ = lambda i: Z[i][0]
KAT = [rgb('123f4c'), rgb('17525e'), rgb('1f6a72'), rgb('2c8488'), rgb('46a39f'), rgb('74c2b3'), rgb('aadfca'), rgb('f3e2b4')]
def T_d2(): return a_('D02')-1.0
def t_su(): return Z['D02'][1]+5.2                                                         # başının suyu deldiği an
def T_gece(): return kel('D03', 'yüzlerce')-1.05
ONCE = [lambda c, t: s_c.kare_c6(c, t)]                                                     # yükselişten önceki sahne (filmde büyükanne)
def _inis(t):
    """Her yaprağın inişi: (başlangıç, süre)."""
    a = T_d2()+.42; b = t_su()-.95; n = len(KAT)-1; return [(a+(b-a)*(k/n)**.92, 1.75-.75*k/n) for k in range(n)]+[(t_su()-.55, .75)]
SUY = 742
def serpinti(c, t):
    ts = t_su(); v = ln(t, ts-.05, ts+.72)
    if 0 < v < 1:                                                                          # suyu deler: kâğıt damlalar
        for i in range(22): b = -math.pi/2+(i/21-.5)*2.3; q = 260+90*math.sin(i*3.1); kagit(c, damla(960+math.cos(b)*q*v*1.4, SUY+math.sin(b)*q*v*1.9+620*v*v, 9+5*math.sin(i*1.7)), KOPUK, 8, 1-v**3)
def yukselis(c, t):
    T0 = T_d2(); K = _inis(t); en = 0
    for k, (a, s) in enumerate(K[:-1]):
        if t > a+s: en = k+1
    if t < K[0][0]+K[0][1]: ONCE[0](c, t)
    else: k = max(0, en-1); a, s = K[k]; e = -150+(H+330)*((t-a)/s)**1.25; zemin(c, KAT[k], (0, e-900, 0, e, kar(KAT[k], KAT[max(0, k-1)], .35)))
    hiz = 1.
    for k, (a, s) in enumerate(K[:-1]):
        if t < a or t > a+s+1.9: continue
        u = ln(t, a, a+s); e = -150+(H+330)*(u**1.25); yy = -150+(H+330)*((t-a)/s)**1.25
        if u < 1: su_kati(c, e, 40+6*k, 60+k, KAT[k], 30, t*2, alt=False, isik=(0, e-900, 0, e, kar(KAT[k], KAT[max(0, k-1)], .35)), sal=2.2)
        c.save(); r = np.random.default_rng(k+3)                                           # yaprağa bağlı canlılar
        if k in (0, 1, 2): [yosun(c, q, yy-60, 380, t, kar(KAT[k], DERIN, .30), k*5+i, en=46, tur=i % 2, h=14, eg=.1) for i, q in enumerate((150+60*k, 330, 1610, 1790-50*k))]
        if k == 1: [deniz_anasi(c, q, yy-330-90*i, .9+.2*i, t+i, (SEFT, GUL, LILA)[i]) for i, q in enumerate((480, 1420, 250))]
        if k == 3: balik_surusu(c, 1360-120*(t-a), yy-420, 11, t, 1.15, -1, 2, GUL, 180)
        if k == 4: balik_surusu(c, 520+130*(t-a), yy-380, 12, t, 1.0, 1, 5, LIM, 190)
        if k == 5: [deniz_anasi(c, q, yy-260-120*i, .7+.15*i, t+i, AK) for i, q in enumerate((1500, 380))]
        c.restore()
    if t > K[4][0]: isinlar(c, 960, -60, t, 11, AK, .20*sm(t, K[4][0], K[6][0])*(1-sm(t, t_su()-.7, t_su())), 1500, 2.2)
    (t < K[-1][0] and kabarciklar(c, t, 20, 6, 300, W-300, 330, ac=sm(t, T0, T0+.7)))
    a, s = K[-1]                                                                          # son yaprak: gök
    if t > a: e = -80+(SUY+80)*(1-(1-ln(t, a, a+s))**2.4); c.save(); p = skia.Path(); x = np.linspace(-60, W+60, 60); yk = e+14*np.sin(x/130.+t*1.6)+8*np.sin(x/61.-t); p = yol([(-60, -80)]+list(zip(x, yk))+[(W+60, -80)], True); h_ = 30*(1-sm(t, t_su()-.25, t_su()+.18)); (h_ > .5 and golge(c, p, h_)); c.clipPath(p, True); c.translate(0, e-SUY); gok_aksam(c, t); c.restore(); c.drawPath(yol(list(zip(x, yk))), kalem(KOPUK, 9))
    u = ln(t, T0+.5, t_su()+.1); y = 1500-900*sm(t, T0+.75, T0+2.3)-60*u-(560-SUY+150)*0; q = sm(t, t_su()-.7, t_su()+.15); x = 960+70*math.sin((t-T0)*1.25)*(1-q); y = y+(SUY+20-y)*q; a0 = math.pi/2+.28*math.cos((t-T0)*1.25)*(1-q)
    serpinti(c, t)
    denizkizi(c, x, y, 1.22, 1, t, a0=a0, kiv=(.05, -.1+.3*math.sin((t-T0)*2.5), .25), vur=.36*(1-.5*q), hiz=8.5, basa=-.42, ka=(96, -88), kb=(-34+10*math.sin(t*4), 104), sac_=dict(L=300, n=12, a0=1.85, hiz=3.), gul=.75, bak=.2, goz=1.)
    for i in range(12): v = (t*1.6+i/12.) % 1.; kabarcik(c, x-24+90*math.sin(i*2.4)*v, y+470+560*v, 5+9*math.sin(i*1.7)**2, .8*(1-v)*sm(t, T0+.1, T0+.8))
# ---- yüzey
def gok_aksam(c, t): zemin(c, rgb('f4a77c'), (0, 0, 0, 760, rgb('fbe0a6'))); gunes(c, 745, 720, 215, t, (MERCAN, rgb('f3865c'), rgb('fbd7a4')), 22); [bulut(c, x+6*t, y, s, k, 9, i) for i, (x, y, s, k) in enumerate(((270, 250, 1.2, rgb('ef8f7c')), (700, 130, .8, rgb('f7c09a')), (1640, 230, 1.25, rgb('ef8f7c')), (1180, 160, .7, rgb('f7c09a'))))]
def gok_gece(c, t): zemin(c, GECE, (0, 0, 0, 800, rgb('2f3568'))); yildizlar(c, t, 90, 8, 660)
AD = [1]                                                                                   # pilotta ad burada yükselir; filmde 0
def T_ad(): return Z['D03'][1]+1.5
def yuzey(c, t, ge):
    """ge 0 akşam, 1 gece. Aynı kadraj; sayfa dönünce aynı gemi ışıklarıyla görünür."""
    ts = t_su(); ta = T_ad(); up = sm(t, ta, ta+1.9)*ge*AD[0]; (gok_gece if ge else gok_aksam)(c, t); yn = sm(t, T_gece()+.35, T_gece()+2.4) if ge else 0.; g = [kar(a, b, ge) for a, b in ((rgb('4fa7ab'), rgb('24427a')), (rgb('2f8790'), rgb('1b3365')), (rgb('226f7b'), rgb('142850')))]
    c.save(); c.translate(0, 700*up)
    if ge: FS = [(480, 230, 170, SIG, AK), (1660, 210, 190, ALTIN, GUL), (1000, 150, 150, GUL, LIM), (1390, 130, 130, LIM, AK), (250, 330, 130, ALTIN, AK), (760, 270, 160, SEFT, GUL)]; t1 = kel('D03', 'Prensin')-.35; [fisek(c, x, y-250*up, r, (t-t1-.42*i)/1.15, k, k2, tohum=i) for i, (x, y, r, k, k2) in enumerate(FS)]; [fisek(c, x, y-250*up, r*.9, (t-t1-2.2-.4*i)/1.15, k2, k, tohum=i+9) for i, (x, y, r, k, k2) in enumerate(FS[::-1])]
    ku = 1-sm(t, ts-.02, ts+1.0) if not ge else 0.
    if ku > 0: x = np.linspace(-60, W+60, 60); yk = SUY+14*np.sin(x/130.+t*1.6)+8*np.sin(x/61.-t); kagit(c, yol([(-60, H+80)]+list(zip(x, yk))+[(W+60, H+80)], True), KAT[-2], 0, kenar=0); c.drawPath(yol(list(zip(x, yk))), kalem(KOPUK, 9))
    gir = sm(t, ts+.55, ts+2.1) if not ge else 1.; dalga_kati(c, 748+420*ku, 10, 330, t*.9, g[0], 16, 8); gemi(c, 1270, 800+1030*(1-gir)+7*math.sin(t*1.2), 1.18, t, 1.3*math.sin(t*1.0), ge*1., 20, yn if ge else 0, .10*ge); dalga_kati(c, 822+420*ku, 13, 370, -t, g[1], 22, 9); (yansima(c, 1270, 836, 1.2, t, yn) if ge else None)
    y = 792+10*math.sin(t*1.4)
    if not ge: serpinti(c, t)
    x = 960-430*sm(t, ts+.35, ts+2.0); w = sm(t, ts+.3, ts+.9)
    y = (SUY+20-40)*ku+y*(1-ku)
    denizkizi(c, x, y+40, 1.22+.36*w, 1, t, a0=1.5, kiv=(0, .1, .2), basa=-.42+.26*w-.10*sm(t, T_gece()+1.2, T_gece()+2.2)*ge, ka=(96-12*w, -88+160*w), kb=(-34+134*w, 104-24*w), sac_=dict(L=300-70*w, n=12, a0=1.85+.4*w), gul=.55+.4*ge, bak=.35, kas=.6*w, goz=1.08 if (t % 3.3) < 3.17 else 0, agiz=.35*sm(t, T_gece()+1.3, T_gece()+1.7)*(1-sm(t, T_gece()+2.6, T_gece()+3.1))*ge)
    dalga_kati(c, 930+420*ku, 17, 430, t*1.05+2, g[2], 28, 10); c.restore()
    if up > 0: ad(c, t, ta+.75)
_H = {}
def harf(ch, px, yol_=None):
    """Makasla kesilmiş harf: yazı tipinin çizgisi birkaç düz kesime iner."""
    k = (ch, px)
    if k not in _H:
        f = skia.Font(skia.Typeface.MakeFromFile(yol_ or YAZI), px); g = f.textToGlyphs(ch); p = f.getPath(g[0]) or skia.Path(); w = f.getWidths(g)[0]; q = skia.Path(); m = skia.PathMeasure(p, False); r = np.random.default_rng(ord(ch[0]))
        while True:
            L = m.getLength()
            if L <= 0: break
            n = max(6, int(L/(px*.085))); P = [m.getPosTan(L*i/n)[0] for i in range(n)]; q.addPath(yol([(a.x()+r.normal(0, px*.004), a.y()+r.normal(0, px*.004)) for a in P], True))
            if not m.nextContour(): break
        q.setFillType(skia.PathFillType.kWinding if False else p.getFillType()); _H[k] = (q, w)
    return _H[k]
YAZI = YER+'/font/Fraunces-Black.ttf'
def ad(c, t, t0):
    for j, (s, px, y, col) in enumerate((('KÜÇÜK', 150, 330, AK), ('DENİZ KIZI', 236, 575, MERCAN))):
        G = [harf(h, px)[1] if h != ' ' else px*.34 for h in s]; x = W/2-sum(G)/2-px*.02*(len(s)-1); i0 = j*4
        for i, (h, w) in enumerate(zip(s, G)):
            u = yay(ln(t, t0+.07*(i+i0), t0+.07*(i+i0)+.8))
            if h != ' ' and u > 0: c.save(); c.translate(x+w/2, y-520*(1-u)); c.rotate((3.*math.sin(i*2.7+j))+30*(1-u)+.7*math.sin(t*1.1+i)); c.translate(-w/2, 0); kagit(c, harf(h, px)[0], col if j or i % 1 == 0 else KREM, 13); c.restore()
            x += w+px*.04
