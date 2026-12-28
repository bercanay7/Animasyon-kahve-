"""L: masa, üç yüz çentik, geri akan sayfalar ve onları çeviren; son: katlı kâğıt kendiliğinden açılır."""
from kara import *; from kara import _d, _pen; from saat import Z, kel, SON; from s_b import *; from s_b import _H, _uy, a_, b_; import s_k, s_d, s_b
from s_k import hkiz, SACS, USTS, ETS
def t_ger(): return b_('L04')+.55                                                            # sayfalar geri akmaya başlar
def t_perde(): return b_('L06')+.55
def t_acil(): return t_perde()+1.7
def son_res(c): s_k.acik_deniz(c, s_k.t_yap()+2.6)
def rakam(c, x, y, s, px, col, h=5, a=1.):
    G = [s_d.harf(q, px) for q in s]; w = sum(g[1] for g in G)+4*(len(G)-1); x -= w/2
    for g, gw in G: p = skia.Path(g); p.offset(x, y); kagit(c, p, col, h, a); x += gw+4
SX0, SX1, SY = 170, 1490, 1062
def kare_l1(c, t):
    """L01-L04: masanın başında çocuk; köşe kalkar; şerit; sonra desteye ineriz."""
    a, b = Z['L01']; to = kel('L01', 'Odadan')-.2; tb = kel('L01', 'çocuk bilmez')-.1; a2, b2 = Z['L02']; tg = kel('L02', 'gülümserlerse')-.3; ts = kel('L02', 'silinir')-.25; ty = kel('L02', 'Yaramazına')-.2; tg2 = kel('L02', 'gözyaşı')-.2; te = kel('L02', 'ekler')-.15; a3, b3 = Z['L03']; t1 = kel('L03', "1837'de")-.1; t2 = kel('L03', 'Üç yüz')-.1; t3 = kel('L03', "2137'de")-.1; tk = kel('L03', 'Belki')-.3; a4, b4 = Z['L04']; ts4 = kel('L04', 'Ama')-.1
    gx = sm(t, a-1.4, a+.6); cik = sm(t, a4-1.0, a4+.4); st = yay(ln(t, a2-1.0, a2+.2))*(1-sm(t, a4-1.3, a4-.1)); CX, CY, CZ = ara(t, [(a-1, (960, 540, 1.)), (b-1, (940, 560, 1.06)), (a2-.9, (960, 560, 1.06)), (a2+.6, (1238, 812, 1.42)), (te+1.0, (1244, 815, 1.45)), (a3+1.0, (880, 830, 1.16)), (b3+.2, (890, 830, 1.18)), (a4+.6, (980, 700, 1.26)), (t_ger()-.7, (990, 720, 1.34))])
    ru = math.exp(-((t-to-.7)/.55)**2); k = .62*math.sin(math.pi*ln(t, to-.1, to+1.9))**1.2 if to-.1 < t < to+1.9 else 0.; k4 = .80*sm(t, ts4+.3, ts4+1.6); u = ln(t, t_ger()-.7, t_ger()+.35)
    c.save(); (kam(c, CX*(1-u)+960*u, CY*(1-u)+540*u, CZ*(1-u)+u) if True else None); oda_b(c, t, u, son_res, max(k, k4*(1-u)), 0, 0, titre=ru, us_ad='son')
    gul = .35+.65*sm(t, tg-.4, tg)*(1-sm(t, ty-.1, ty+.2))-1.2*sm(t, ty-.1, ty+.2)*(1-sm(t, a3-.8, a3)); don_ = sm(t, tb, tb+.35)*(1-sm(t, tb+1.5, tb+2.0)); X = 1790+520*(1-gx)+620*cik; dil = sm(t, ty+.1, ty+.35)*(1-sm(t, tg2+.2, tg2+.5))
    if X < 2300 and u <= 0: cocuk(c, X, 600, 1.75, t, 0, -1, gul=gul, kas=.4-1.0*dil+.4*don_, basa=.18-.22*don_, bak=.4, goz=1. if (t % 3.7) < 3.57 else 0, ruz=-.8*ru, dil=dil)
    if 0 < t-to < 3.2: v = (t-to)/3.2; parca(c, 1700-1500*v, 700-240*math.sin(v*3)+40*math.sin(v*14), 12, v*17, .3+.7*abs(math.sin(v*21)), 9, AK, min(1, v*8, (1-v)*6))
    if st > .01 and u <= 0:                                                                # üç yüz çentikli şerit
        bu = .63; ky = 420*(1-st); y = SY+ky*.8; ek = yay(ln(t, te, te+.7)); kagit(c, _d(SX0-20, y-36, SX1, y+36, 4), AK, 13)
        gec = sm(t, t2+.2, t2+1.7); (c.drawRect(skia.Rect.MakeLTRB(SX0-20, y-36, SX0-20+(SX1-SX0+20)*bu*gec, y+36), duz(SEFT, .75)) if gec > 0 else None)
        r = skia.Path(); r2 = skia.Path(); kap = sm(t, ts, ts+.35)
        for i in range(100): x = SX0+(SX1-SX0-30)*(i+.5)/100; L = 34 if i % 10 == 9 else 18; (r.moveTo(x, y-36), r.lineTo(x, y-36+L)) if i != 92 else None
        c.drawPath(r, kalem(rgb('8d6f8f'), 3.4)); x = SX0+(SX1-SX0-30)*92.5/100
        if kap < 1: c.drawPath(yol([(x, y-36), (x, y-36+18+16*sm(t, tg, ts))]), kalem(MERCAN, 3.4+3*sm(t, tg, ts)))
        if 0 < kap: g = yay(ln(t, ts, ts+.6)); kagit(c, _d(x-11*g, y-38, x+11*g, y+4, 4), rgb('fff6df'), 5); parla(c, x, y-16, 110, ALTIN, .75*math.exp(-((t-ts-.35)/.5)**2)); [kagit(c, yaprak(x+math.cos(b_)*50*q, y-16+math.sin(b_)*50*q, b_, 20, 5), ALTIN, 5, 1-q) for q in [ln(t, ts+.1, ts+.9)] if 0 < q < 1 for b_ in np.arange(0, 6.2, .9)]
        v = t-tg2-.1                                                                        # gözyaşı düşer, uca ince bir parça ekler
        if 0 < v and t < te: q = ln(t, tg2+.1, te); parla(c, SX1+12, y-380*(1-q*q)-20, 80, rgb('ffe9a8'), .7); kagit(c, damla(SX1+12, y-380*(1-q*q)-20, 12), rgb('ffe08a'), 9)
        if ek > .02: kagit(c, _d(SX1+4, y-36, SX1+4+22*ek, y+36, 3), rgb('ffe9b0'), 9); parla(c, SX1+14, y, 120, rgb('ffe9a8'), .7*math.exp(-((t-te-.2)/.6)**2))
        for (s_, x, t0) in (('1837', SX0+70, t1), ('2137', SX1-70, t3)):
            o = yay(ln(t, t0, t0+.6)); (c.save(), c.translate(x, y+112), c.scale(o, o), rakam(c, 0, 0, s_, 74, MERCAN if s_ == '1837' else ALTIN, 8), c.restore()) if o > .02 else None
        if gec > 0: x = SX0-20+(SX1-SX0+20)*bu*gec; kagit(c, yol([(x-13, y-62), (x+13, y-62), (x, y-38)], True), MERCAN, 6); c.drawPath(yol([(x, y-38), (x, y+36)]), kalem(MERCAN, 4))
    if t > tk and u <= 0: v = t-tk; q = min(1, v/3.6); parca(c, 1240+150*math.cos(v*2.0), 480+150*q+46*math.sin(v*2.0), 15, v*3.2, .25+.75*abs(math.sin(v*3.7)), 14, AK, min(1, v*3)*(1-sm(t, a4+.2, a4+1.2)))
    if k4 > 0 and u < 1:                                                                    # köşeyi tutan saydam el
        M = _H(QM, zum(u)) if u > 0 else np.eye(3); x, y = _uy(M, *kose_uc(k4*(1-u))); o = sm(t, ts4+.6, ts4+1.7); el_say(c, x, y, 2.75, .80*(1+1.2*u), .85*o*(1-sm(u, .5, .95)))
    c.restore()
def el_say(c, x, y, a, s, o):
    """Saydam el; parmak uçları (x,y)."""
    if o <= .01: return
    c.save(); c.saveLayerAlpha(None, int(255*min(1, o)*.80)); el_b(c, x-math.cos(a)*150*s, y-math.sin(a)*150*s, a, s, -1, .22, 620, 14, USTS); c.restore(); c.restore()
from s_j import parca
# ---- L04 sonu: sayfalar geri akar
SURE = [1.55, 1.10, .85, .72, .62, .56, .52, .50, .50, 1.70]
def ger_bas(): T = [t_ger()+.35]; [T.append(T[-1]+q*.90) for q in SURE]; return T
def kose_yer(u, r=150., dal=26., aci=.46):
    ca, sa = math.cos(aci), math.sin(aci); d1 = W*ca+H*sa; v = -W*sa+H*ca; e = d1-(d1+math.pi*r+dal*2)*u; ek = e+dal*min(1, u*4)*min(1, (1-u)*4+.3)*math.sin(v/260.); th = (d1-ek)/r; q = 2*ek+r*math.pi-d1 if th > math.pi else ek+r*math.sin(max(0, th)); return q*ca-v*sa, q*sa+v*ca
def ustune(im, f, t, S):
    """Hazır karenin üstüne kanvasla çizer."""
    y = skia.Surface.MakeRaster(skia.ImageInfo.Make(im.shape[1], im.shape[0], skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)); c = y.getCanvas(); c.drawImage(skia.Image.fromarray(np.ascontiguousarray(np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])), colorType=skia.kRGBA_8888_ColorType), 0, 0); c.scale(S, S); f(c, t); return oku(y)[..., :3].copy()
def ceviren(c, t, k, u, n, kal=1.):
    """Köşeyi tutan: önce yalnız el, sonra kol ve yüz, en son bütün kız."""
    x, y = kose_yer(u); g = sm(u, 0, .42); dx, dy = -250+640*g, -330+560*g; gor = sm(.62-u, 0, .14)*kal; o = min(1., .25+.22*k) if k > 0 else 0.
    if o > 0:                                                                              # sola bakar, eli köşede
        s = 1.75; kb = (-dx/s if False else dx/s*1., -dy/s); hx, hy = x+dx, y+dy; c.save(); c.saveLayerAlpha(None, int(255*.78*o*gor)); c.translate(hx, hy); c.rotate(-24*g); insan(c, 0, 383*s, s, -1, t, ust=USTS, etek=(ETS, 176, 270, -.7-.2*math.sin(t*3)), sactur='uzun', sac_=dict(L=235, n=11, a0=2.4, dal=.18, hiz=3), sacr=SACS, kolr=USTS, h=10, gul=.7, yanak=.4, kas=.4, basa=.05, kb=_el_yeri(dx, dy, -24*g, s), ka=(60, 60)); c.restore(); c.restore()
    if k < 3: el_say(c, x, y, 2.75-.9*(1-g), 1.25, gor*(1-sm(k, 1.5, 3)*0)*(1 if k == 0 else .85 if k == 1 else .0))
def _el_yeri(dx, dy, rot, s):
    """Köşenin, dönmüş figürün boynuna göre yeri (yon=-1)."""
    a = math.radians(-rot); X, Y = -dx, -dy; Xr, Yr = X*math.cos(a)-Y*math.sin(a), X*math.sin(a)+Y*math.cos(a); q = [-Xr/s, Yr/s]; m = math.hypot(*q); f = min(1, 134/m) if m else 1; return q[0]*f, q[1]*f
def kare_son(c, t):
    """L05-L06 ve bitiş: masanın başında saydam kız; söner; perde; kâğıt açılır."""
    a, b = Z['L05']; a6, b6 = Z['L06']; ts = kel('L05', 'sana söyleyemiyordu')-.1; tb = kel('L05', 'Sormuştum')-.1; tg = a-.85; gel = sm(t, tg, tg+1.0); git = sm(t, a6+.5, kel('L06', 'Bu gece')+.6); tp = t_perde(); ta = t_acil(); v = t-tp; es = math.exp(-((v-.75)/.55)**2)*1.0 if v > -1 else 0; z = 1.0+.16*sm(t, a-.4, b+1)-.16*sm(t, tp-2.6, tp-.4); ko = sm(t, SON['t']-1.6, SON['t']-.15)
    def arka():
        o = .74*gel*(1-git)
        if o > .01:
            ag = .5*(.5+.5*math.sin(t*9))*sm(t, ts, ts+.2)*(1-sm(t, ts+1.2, ts+1.5)); c_ = ARKA[0]; c_.save(); c_.saveLayerAlpha(None, int(255*o)); kiz_on(c_, 1070, 418+5*math.sin(t*1.2)-26*git, 1.95, t, sacr=SACS, ust=USTS, kolA=(-74, 118+3*math.sin(t*1.3)), kolB=(74, 118-3*math.sin(t*1.3)), sacL=240, basa=.03*math.sin(t*.9)+.05*sm(t, tb, tb+.5), bak=(-.12, .15), goz=1.06 if (t % 3.6) < 3.47 else 0, gul=.45-.5*sm(t, ts, ts+.5)+.45*sm(t, tb+.3, tb+1.2), kas=.7, agiz=ag, h=8); c_.restore(); c_.restore()
    z2 = .13*sm(t, ta+3.0, SON['t']-.6); c.save(); kam(c, 960, 700, 1+z2); kam(c, 960+90*(z-1)/.16, 540-40*(z-1)/.16, z); ARKA[0] = c; ac = sm(t, ta, ta+2.6); kal = sm(t, ta-.6, ta+.5)
    oda_b(c, t, 0, None, 0, es, 0, ac <= 0 and kal < .05, None, True, arka)
    if kal > 0:                                                                            # katlı kâğıt kalkar, açılır
        x = 330+(960-330)*sm(t, ta-.2, ta+2.3); y = 880+(1010-880)*sm(t, ta-.2, ta+1.6)-60*math.sin(math.pi*kal); n = 9; q = .04+.96*ac; ruz = .30*math.exp(-((t-ta-2.9)/.8)**2)+.10+.04*math.sin(t*.8)+.26*math.exp(-((t-ta-7.2)/1.0)**2); kabar = 1.42; bebekler(c, x, y, kabar*(.55+.45*kal), n, q if ac < 1 else 1, t, ruz, 1, 14, orta=yay(ln(t, ta+2.4, ta+3.4))); 
        for i in range(9): w = (t-ta-1.0-.22*i)/3.4; (parca(c, 330+230*i-420*w, 760-420*w+50*math.sin(w*7+i), 9, w*13+i, .3+.7*abs(math.sin(w*17+i)), 8, AK, min(1, w*6, (1-w)*4)) if 0 < w < 1 else None)
    c.restore(); (c.drawRect(skia.Rect.MakeWH(W, H), duz((0, 0, 0), ko)) if ko > 0 else None)
ARKA = [None]
