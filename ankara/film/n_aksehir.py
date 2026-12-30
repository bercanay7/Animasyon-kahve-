"""F02: aynı yer, aynı iki kişi; yedi ay üstlerinden geçer. "Öldü" sözünde omuzdaki el çekilir, yeri teyelli kalır. Musa kendi elini oraya koyar."""
from ortak import *
from yardim import *
from s_h import kf
from s_e1 import gen
from esya import tahtirevan
import s_f, s_l
K2 = lambda s, son=False: ykel('F02', s, son)
KY_ = s_f.KY_; FX, FY = s_f.FEN(); E_ = 275.04                                             # E_: eski saatte elin omuzda durduğu an
def T0(): return y0('F02')-1.2
def T_ol(): return K2('öldü')+.10
MX, MY, MS = -92, KY_-160, .50
OX, OY = MX+48, MY+58                                                                      # elin omuzdaki yeri
def kam(t): return kf(t, (T0(), (-97, 703.5, 2.60)), (T0()+.42, (-97, 703.5, 2.60)), (K2('yedi')-.02, (-130, 575, 1.42)), (K2('Martta'), (-126, 578, 1.44)), (K2('Bayezid')+.1, (-60, 690, 2.55)), (T_ol()+1.5, (-46, 700, 2.86)), (y1('F02')+1.4, (-46, 702, 3.02)))
def kis(t): return sm(t, K2('geçti')+.1, K2('Akşehir')+.1)
def aylar(b, t):
    """Yedi ay sırayla doğar, solar; her biri bir ay."""
    for i in range(7):
        a = K2('yedi')-.25+.20*i; k = yay(t, a, a+.4, 1.3)*(1-kis(t)); f = (.22, .5, .8, 1., .8, .5, .22)[i]; z = 1 if i < 3 else -1; R = 62
        if k <= .02: continue
        b.save(); b.tasi(330+210*i, 250-86*math.sin(math.pi*(i+.5)/7)); b.olc(max(.02, k)); g = daire(0, 0, R); b.isik(daire(0, 0, R*1.35), (150, 165, 240), .22, 26); b.parca(g, rgb('39457a'), 'bez', 9, 20, 8)
        p = g if f >= 1 else egri([(0, -R, 's')]+[(z*R*math.cos(q), R*math.sin(q)) for q in np.linspace(-1.35, 1.35, 9)]+[(0, R, 's')]+[(z*R*(1-2*f)*math.cos(q), R*math.sin(q)) for q in np.linspace(1.35, -1.35, 9)]); b.parca(p, rgb('f0ead2'), 'bez', 30, 26, 12, ton=('r', -18, -18, 100, rgb('fffaf0'))); b.isik(p, (255, 246, 222), .35, 3); b.kordon(p, rgb('e4e2dc'), 4, h=2); b.restore()
def arka(b, t, cx, cy, z):
    q = kis(t)
    if q < 1:
        b.save(); b.tasi(0, (s_f.KUT[1]+20-cy)*.10); bas(b, 'kngok', s_f._kn_gok, pay=90); b.restore(); aylar(b, t)
        b.save(); kamera(b, cx*.8, lerp(cy, 620, .25), 1+(z-1)*.72); gen(b, 'knyer', s_f._kn_yer, 2500, 1200, .8, -1250, 60); s_l.otag_(b, 560, KY_-120, .74, rgb('1f5a60'), rgb('7a2a34'), ic=.8*(1-q), t=t); b.restore()
    if q > 0:
        b.kat(q) if q < 1 else b.save(); b.save(); b.tasi(0, 10); bas(b, 'akgok', s_f._ak_gok, pay=60); b.restore(); b.save(); kamera(b, cx*.8, lerp(cy, 620, .25), 1+(z-1)*.72); gen(b, 'akyer', s_f._ak_yer, 2500, 1200, .8, -1250, 60); b.restore(); b.save(); kamera(b, cx, cy, z); s_f.badem(b, -470, KY_-40, 1.05, 0, t); b.restore(); b.restore()
def el_izi(b, u):
    """Elin ve kolun teyelli boş yeri."""
    if u <= .01: return
    P = egri([(62, -166, 's'), (16, -128), (OX-MX-MX*0+MX+22, OY-12), (OX+2, OY-16), (OX-24, OY-2), (OX-33, OY+14), (OX-20, OY+22), (OX+2, OY+17), (OX+26, OY+10), (60, -112, 's')] if False else [(OX+74, OY-50, 's'), (OX+38, OY-22), (OX+12, OY-15), (OX-10, OY-8), (OX-31, OY+4), (OX-34, OY+17), (OX-16, OY+22), (OX+8, OY+17), (OX+30, OY+9), (OX+60, OY-6), (OX+88, OY-26, 's')], False); b.kat(min(1, u)); b.dikis(P, SIYAH, 8.5, 6, 5.5, .4, .6); b.dikis(P, rgb('fff3d0'), 8.5, 6, 3.7, 1., 1.6); b.restore()
def iki(b, t):
    """Tahtırevan, önünde oturan Musa, omzunda babasının eli."""
    o, so, q = T_ol(), 1.6*math.sin(t*1.5), kis(t); K = KIM['musa']; ten = K['y']['ten']; cek = sm(t, o+.10, o+1.15); dus = math.sin(math.pi*ln(t, o-.02, o+.45)); kn = .34*(1-.55*sm(t, o+1.0, o+2.2)); ka = sm(t, o, o+.35)
    b.tasi(0, KY_); s_f._ayak_sehpa(b); b.tasi(0, -KY_); b.save(); kp = skia.Path(); kp.addRect(skia.Rect.MakeLTRB(-196, 0, 196, KY_-352)); kp.addRect(skia.Rect.MakeLTRB(-166, KY_-353, 166, KY_+60)); kp.setFillType(skia.PathFillType.kWinding); b.kirp(kp); tahtirevan(b, 0, KY_, 1., 1, 0, 0, t, .55*(1-ka), perde=.30+.25*q, kalkik=kn); b.restore()
    if q > 0: [b.parca(egri([(-178, KY_-398, 's'), (-150, KY_-424-14*q), (-80, KY_-446-16*q), (0, KY_-460-18*q), (80, KY_-446-16*q), (150, KY_-424-14*q), (178, KY_-398, 's'), (96, KY_-424), (0, KY_-436), (-96, KY_-424)]), rgb('f4f6f8'), 'kece', 90, 16, 12, a=q)]
    b.save(); b.tasi(FX, FY); fener(b, 0, 26, 1.15, 1.-ka); b.restore()
    u = (t-o-.15)/1.7
    if 0 < u < 1: X = FX+16*math.sin(u*5); b.ip(egri([(X, FY+18-150*u), (X+13, FY-6-150*u), (X-9, FY-32-160*u), (X+8, FY-60-170*u)], False), rgb('dfe2ea'), 5, .7*math.sin(math.pi*u), 1.5, .2)
    et = egri([(MX-128, KY_+52, 's'), (MX-122, KY_+8), (MX-78, KY_-22), (MX, KY_-34), (MX+78, KY_-22), (MX+122, KY_+8), (MX+128, KY_+52, 's'), (MX, KY_+66)]); b.C.drawPath(egri([(MX-140, KY_+56), (MX, KY_+44), (MX+144, KY_+56), (MX, KY_+72)]), _p(Color=renk((0, 0, 0), .32), MaskFilter=bul(9)))
    don = sm(t, o+.25, o+.60); dk = sm(t, K2('kimi canına')+.05, K2('kimi canına')+.75); as_ = sm(t, K2('Kimi has')+.2, K2('Kimi has')+.8)
    yarim(b, 'musa', MX, MY+so*(1-.7*ka)+5*dk, MS, -1, .08-.05*don+.07*dk, uz=330, bak=(lerp(lerp(.35, -.95, don), .10, dk), lerp(lerp(.15, .10, don), 1., dk)), kas=lerp(.45, .75, don), cat=lerp(-.3, -.55, don), goz=lerp(lerp(.30, 1.12, don), .52, dk)*kirp_goz(t, o+1.35), gul=lerp(.7, -.7, sm(t, o+.3, o+1.2)))
    b.parca(et, kar(K['kaf'], SIYAH, .06), 'kadife', 74, 30, 20); [b.kivrim([(MX+k*30, KY_-26), (MX+k*62, KY_+4), (MX+k*92, KY_+44)], 14, 9, et) for k in (-1, 0, 1)]; b.kordon(egri([(MX-128, KY_+50), (MX, KY_+64), (MX+128, KY_+50)], False), ALTIN, 6)
    if q > 0: [b.parca(P, rgb('f4f6f8'), 'kece', 98, 10, 8, a=q) for P in (egri([(MX-98, MY+92, 's'), (MX-80, MY+66), (MX-52, MY+50), (MX-40, MY+54, 's'), (MX-66, MY+76)]), egri([(MX-118, KY_+10, 's'), (MX-88, KY_-12), (MX-44, KY_-24), (MX-50, KY_-10, 's'), (MX-90, KY_+8)]), egri([(MX+50, KY_-24, 's'), (MX+90, KY_-12), (MX+118, KY_+12, 's'), (MX+84, KY_+4)]))]
    e8 = 1-cek; X, Y = lerp(112, OX, e8)+2*dus, lerp(KY_-196, OY+so*(1-.7*ka), e8)+7*dus          # perdenin arkasına kayar: kopuk el görünmez
    if e8 > .02:
        b.save(); b.kirp(yol([(-400, KY_-292), (1, KY_-292), (30, KY_-120), (30, KY_), (-400, KY_)], True)); kol(b, [(70, KY_-226), (44, KY_-lerp(206, 196, e8)), (X, Y)], 34, 25, rgb('5e1626'), 'kadife', 120, ten=KIM['bayezid']['y'].get('ten', TEN), manset=ALTIN, els=1.02, a=math.pi-.35-.25*dus); b.restore()
    el_izi(b, sm(t, o+.45, o+1.1))
    ko = sm(t, K2('kimi canına')-.10, K2('kimi canına')+.95); hx, hy = lerp(MX-10, OX-2, ko), lerp(KY_-26, OY+30, ko)-10*math.sin(math.pi*ko); kol(b, [(MX-46, MY+62+so), (lerp(MX-76, MX-62, ko), lerp(MY+118, MY+142, ko)), (hx, hy)], 40, 27, K['kaf'], 'kadife', 126, ten=ten, els=.95, a=lerp(.3, -.55, ko), tut=ko < .35)
def sahne(t, S):
    b = Bez(S); cx, cy, z = kam(t); q = kis(t); arka(b, t, cx, cy, z); b.save(); kamera(b, cx, cy, z); iki(b, t); b.restore(); a = sm(t, K2('yedi')+.5, K2('Akşehir')); r = _r(383)
    for i in range(80 if a > .01 else 0): v = r.uniform(60, 130); x0, y0_, s = r.uniform(-80, 2000), r.uniform(0, 1160), r.uniform(4, 10); b.parca(daire(x0+30*math.sin(t*.9+i)+18*math.sin(t*1.7+i*2), (y0_+v*(t-T0()+5)) % 1160-40, s), rgb('fbfbf8'), 'kece', 150, s, s*.8, a=a)
    ka = 1-sm(t, T_ol(), T_ol()+.3); ti = (1+.05*math.sin(t*11)*math.sin(t*3.7))*ka; f = lambda x, y: ((x-cx)*z+960, (y-cy)*z+540); L = harman(s_f.KONAK_L, s_f.AKSEHIR, q); g = lerp(1., .62, q)
    return b, dict(L, nok=[(*f(FX, FY+50), 170*z/1.7, 560*z/1.7, (.92*ti*g, .54*ti*g, .22*ti*g)), (*f(0, KY_-336), 120*z/1.7, 330*z/1.7, (.42*ka*g, .24*ka*g, .10*ka*g))]), None
kare = kareci(sahne)
