"""A: kanca. Gece denizi, mercan güneş, beyaz kız. Çizgi filmin mutlu çifti esintiyle uçar."""
from dunya import *; from saat import Z, kel, SOZ, SON
G1, G2, G3 = rgb('1d3a63'), rgb('17305a'), rgb('122448')
def t_cift(): return kel('A01', 'Çizgi')-.1
def t_ucar(): return Z['A01'][1]+.15
def T_a(): return Z['A01'][1]+1.15                                                         # pilotta sayfanın döndüğü an
def cift(c, x, y, s, t, u):
    """Masal çifti: ayağa kalkan bir kâğıt katlama. Bilerek kitap süsü gibi."""
    if u <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s*yay(u)); 
    p = egri([(-190, 0, 's'), (-205, -150), (-110, -330), (0, -392), (110, -330), (205, -150), (190, 0, 's')], True); kagit(c, p, KREM, 10); q = egri([(-170, 0, 's'), (-184, -146), (-98, -312), (0, -368), (98, -312), (184, -146), (170, 0, 's')], True); kagit(c, q, rgb('9fd3c7'), 2)
    for i in range(11): b = math.pi*(1.0+i/10.); cicek(c, 0+math.cos(b)*196*(1 if i not in (0, 10) else .97), -168+math.sin(b)*(208 if 0 < i < 10 else 170), 25, i, GUL if i % 2 else KREM, SEFT, 6, 4)
    c.save(); c.scale(.62, .62); insan(c, -94, 0, 1., 1, t, **PRENS, gul=1., kb=(78, 104), ka=(30, 175)); insan(c, 100, 0, 1., -1, t, sacr=(ALTIN, BAL), ust=AK, etek=(AK, 215, 205, .05*math.sin(t*2)), sactur='uzun', sac_=dict(L=170, n=8), kolr=AK, kb=(78, 104), ka=(40, 150), gul=1.); c.restore()
    c.restore()
def kare_a(c, t):
    es = esin(t, (t_ucar(),)); zemin(c, GECE, ('r', 1240, 560, 1150, rgb('43305f'))); yildizlar(c, t, 46, 4, 520, .9)
    c.save(); c.translate(0, 26*(1-sm(t, 0, 4))); gunes(c, 1240, 640, 400, t*1.); c.restore(); bulut(c, 270+t*7, 300, 1.05, rgb('2a2f5c'), 9, 1); bulut(c, 1720+t*5, 190, .8, rgb('2a2f5c'), 9, 2)
    dalga_kati(c, 722, 17, 330, t*1.1, G1, 20)
    tc, tu = t_cift(), t_ucar(); u = ln(t, tc, tc+.75)
    if t > tc:
        v = max(0., t-tu); g = v*v; c.save(); c.translate(1240-760*g-120*v, 742-560*g-60*v); c.rotate(-46*g+5*math.sin(v*16)*min(1, v*3)); cift(c, 0, 0, 1.12*(1-.25*min(1, g)), t, u); c.restore()
        if t < tc+3: kirpinti(c, t, tc+.25, 26, 1240, 420, 40, 130, 5, (GUL, AK, LIM, SIG), 2.4, (210, 110), .75)
    ku = yay(ln(t, .25, 1.75)); bk = sm(t, tc-.1, tc+.4); y = 1010-430*ku+9*math.sin(t*1.5); bl = 0. if (t % 3.1) > 2.98 else 1.
    kiz_on(c, 600, y, 1.72, t, kolA=(-100, 128+6*math.sin(t*1.4)), kolB=(100+4*bk, 128-6*math.sin(t*1.4)), sacL=215, basa=-.02+.06*bk*(1-es*.5), bak=(1.*bk, -.25*bk), goz=bl, gul=.62-.55*sm(t, tu-.2, tu+.7), kas=.25*bk, agiz=0)
    dalga_kati(c, 836, 24, 390, -t*.95, G2, 24, 10); dalga_kati(c, 958, 27, 450, t*.8+1, G3, 28, 10); kirpinti(c, t, tu, 34, 1500, 800, -640, -260, 3)
