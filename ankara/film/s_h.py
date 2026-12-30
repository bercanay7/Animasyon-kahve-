"""H: İsa. Üç kez gelir, üç kez döner; kaftanı deniz olur. (Birinci örtü.)"""
from yardim import *
import s_a
def kf(t, *P):
    """Anahtar kareler: [(zaman, değer), ...], arası yumuşak."""
    if t <= P[0][0]: return P[0][1]
    for (a, x), (c, y) in zip(P[:-1], P[1:]):
        if t <= c: return lerp(x, y, sm(t, a, c)) if not isinstance(x, tuple) else tuple(lerp(p, q, sm(t, a, c)) for p, q in zip(x, y))
    return P[-1][1]
def kd(t, *P): return float(np.interp(t, [p[0] for p in P], [p[1] for p in P]))              # doğrusal: koşu
def donen(t, *P):
    """[(zaman, yön), ...]: yön değişirken kendi ekseninde döner; ince kaldığı anda değişir."""
    y = P[0][1]
    for a, v in P[1:]:
        if t >= a+.26: y = v
        elif t > a-.0: u = (t-a)/.26; c = math.cos(math.pi*u); return y*max(.34, c) if c > 0 else v*max(.34, -c)
    return y
def T0(): return z_('H01')-1.15
T_ = lambda w, i='H01', **k: kel(i, w, **k)
# ---- Bursa: dağın eteğinde kat kat damlar, önünde sur ve kapı. (0,0) kapının dibi
def bursa(b, gece=0., tohum=1, kat=None):
    """kat: 'dag' yalnız dağ, 'ev' yalnız damlar ve sur (arasına alev girebilsin)."""
    if kat == 'ev': b.save(); b.kirp(dik(-9000, -9000, -8990, -8990))
    r = _r(601, tohum); G = lambda c: kar(c, rgb('1a2148'), .62*gece)
    P = [(-900, 40), (-700, -260), (-470, -470), (-300, -600), (-140, -690), (30, -640), (200, -520), (420, -330), (700, 30)]; q = egri([(-900, 60, 's')]+[(x, y) for x, y in P]+[(700, 60, 's')]); b.parca(q, G(rgb('6f7fa6')), 'kece', 3, 90, 40, ton=(0, -650, 0, 0, G(rgb('7f9a72')))); b.save(); b.kirp(q); b.parca(egri([(-420, -480), (-300, -640), (-130, -760), (60, -690), (250, -470), (170, -500), (110, -420), (40, -520), (-40, -430), (-130, -530), (-220, -440), (-310, -520)]), G(rgb('f4f1ea')), 'kece', 5, 26, 14); [b.kivrim([(-140+30*k, -640), (-190+110*k, -330), (-260+200*k, 0)], 46, 16, q) for k in (-1.4, -.4, .6, 1.5)]; b.restore(); b.dikis(egri(P[1:-1], False), G(KEMIK), 14, 12, 3.4)
    if kat == 'ev': b.restore()
    if kat == 'dag': return
    for k in range(4):                                                                    # damlar basamak basamak
        y0 = -60-58*k; X = np.arange(-520+60*k, 470-70*k, 74)
        for x in X:
            x += r.uniform(-14, 14); w, h = r.uniform(58, 84), r.uniform(50, 84); c = (rgb('e6d3ac'), rgb('d9c09a'), rgb('cfa983'), rgb('ecdfc0'))[int(r.integers(4))]; b.parca(dik(x, y0-h, x+w, y0+70, 3), G(c), 'keten', 10-k, 14, 6, dokuH=.4); b.parca(yol([(x-7, y0-h+3), (x+w/2, y0-h-26), (x+w+7, y0-h+3)], True), G(rgb('a4482f')), 'kadife', 12-k, 10, 6); pn = dik(x+w*.35, y0-h+20, x+w*.58, y0-h+44, 3); b.parca(pn, rgb('4a3040'), 'bez', 12, 4, -2)
            if gece and r.random() > .45: b.isik(pn, (255, 178, 84), .75*gece, 2)
            if r.random() > .78: b.parca(egri([(x+w+14, y0-20, 's'), (x+w+2, y0-60), (x+w+14, y0-122, 's'), (x+w+26, y0-60)]), G(rgb('2f5a44')), 'kadife', 13, 9, 7)
    TS = G(rgb('d2bd96')); [s_a._duvar(b, x0, x1, -120, 60, TS, 18) for x0, x1 in ((-560, -96), (96, 540))]; [s_a._kule(b, x, 96, -168, 60, 26) for x in (-540, -330, 330, 520)] if not gece else [(b.parca(dik(x-48, -168, x+48, 60, 3), TS, 'keten', 26, 10, 6, dokuH=.45), [b.parca(p, TS, 'keten', 26, 6, 5, dokuH=.4) for p in s_a._dis(b, x-52, x+52, -168, 20, 22)]) for x in (-540, -330, 330, 520)]
    K = egri([(-58, 64, 's'), (-58, -80), (-40, -124), (0, -146), (40, -124), (58, -80), (58, 64, 's')]); p = skia.Op(dik(-112, -206, 112, 62, 3), K, skia.PathOp.kDifference_PathOp); b.parca(K, rgb('2a1c2c'), 'bez', 14, 10, -4); [b.parca(q, TS, 'keten', 34, 6, 5, dokuH=.4) for q in s_a._dis(b, -118, 118, -206, 24, 28)]; b.parca(p, TS, 'keten', 34, 16, 9, dokuH=.45); b.kordon(K, G(ALTIN), 6)
# ---- H01: ova
def _h_gok(b):
    gok(b, 1180, -520, rgb('86b6bc'), rgb('f2e2b4'), 34, None, 16, tohum=21, ton=.07); [bulut(b, x, y, s, rgb('f8f3e2'), .85, tohum=i+130, ic=rgb('b4cfc8'), en=1.4, h=6) for i, (x, y, s) in enumerate(((330, 210, 1.1), (1050, 150, .8), (1640, 260, 1.3)))]
def _h_dag(b):
    for P, c, c2, s in (([(-1700, 560), (-1000, 480), (-300, 560), (400, 500), (1100, 560), (1900, 480), (2600, 560), (3400, 510), (4100, 560)], '8fa59a', '7f9a8a', 71), ([(-1700, 650), (-900, 620), (0, 650), (900, 610), (1800, 650), (2700, 600), (3500, 650), (4100, 630)], 'a8a468', '8a9a62', 72)): q = egri([(P[0][0], 1300, 's'), (*P[0], 's')]+P[1:-1]+[(*P[-1], 's'), (P[-1][0], 1300, 's')]); b.parca(q, rgb(c), 'kece', 5, 60, 16); tarla(b, q, P, s, rgb(c), rgb(c2), 16, 130, .8, .2)
YP = [(-1900, 800), (-1100, 772), (-300, 790), (500, 770), (1300, 790), (2100, 768), (3000, 790), (4100, 780)]
def _h_yer(b):
    q = egri([(YP[0][0], 1500, 's'), (*YP[0], 's')]+YP[1:-1]+[(*YP[-1], 's'), (YP[-1][0], 1500, 's')]); b.parca(q, rgb('c2a452'), 'kece', 16, 60, 24); tarla(b, q, YP, 73, rgb('ccb05c'), rgb('93a04e'), 20, 210, .85, .22); yolcuk(b, [(-620, 800), (0, 880), (900, 905), (2000, 890), (4000, 910)], (60, 110), rgb('e2cf98'), 24)
def _h_ot(b): ot(b, np.linspace(-1800, 4000, 80)+34*np.sin(np.arange(80)*2.7), 1070, 1.6, rgb('7d8a3a'), 9, 0., rgb('d8503c'))
BX = -640
def T5(w): return kel('H05', w)
def isa_faz(t):
    """Atın adımı: koşudan yorgun yürüyüşe, durmaya, yine koşuya."""
    a = s_('H01')+.85; return 10.07*min(t, a)+kd(t, (a, 0), (T5('Geri')-.15, 4.3*(T5('Geri')-.15-a)), (T5('Geri')+.9, 4.3*(T5('Geri')-.15-a)+6.5), (z_('H02')-.1, 4.3*(T5('Geri')-.15-a)+7.2), (z_('H02')+9, 4.3*(T5('Geri')-.15-a)+7.2+91))
def isa_x(t):
    c, w, g = T_('karşılaştı'), T_('kazandı'), T_('girdi'); k, to, ge, y, s = T_('kaçtı'), T_('topladı'), T_('geri'), T_('yenildi'), T_('Yine', son=False)
    y2 = z_('H01')+(T_('yenildi')-z_('H01')); s2 = s_('H01')-.75
    return kd(t, (T0(), 2300), (c, 1130), (c+.5, 1190), (w-.05, 1160), (w+.7, 1500), (k-.35, 2250), (k+.55, 2830), (to+.1, 2860), (ge+.25, 2300), (y-.12, 1120), (y+.55, 1650), (s2-.12, 1720), (s2+.62, 1130), (s2+1.0, 1160), (s2+1.6, 1500), (z_('H05')+.6, 1580), (T5('Bir')-.1, 1960), (T5('Geri')-.15, 2010), (T5('Geri')+.9, 1900), (s_('H05')+1.0, 1880), (z_('H02')-.1, 1880), (z_('H02')+1.2, 2360), (z_('H02')+3.6, 3000))
def meh_x(t):
    c, w, g = T_('karşılaştı'), T_('kazandı'), T_('girdi'); ge, y = T_('geri'), T_('yenildi'); s2 = s_('H01')-.75; return kd(t, (T0(), -420), (c, 880), (c+.5, 830), (w, 850), (w+.35, 780), (g+.15, BX), (ge-.4, BX+60), (y-.12, 870), (y+.4, 960), (s2, 940), (s2+.62, 890), (s2+1.2, 960), (s2+2.4, 940))
def isa_yuz(t, o):
    """H05: yazılmamış gülüş bir an görünür, silinir. H04: bize bakar."""
    y = sm(t, z_('H05')-.4, z_('H05')+.5)*(1-sm(t, z_('H02')-.3, z_('H02')+.1)); g = sm(t, T5('Nasıl')+.15, T5('gülerdi')+.15)*(1-sm(t, T5('neyi')+.1, T5('neyi')+.75)); s = sm(t, T5('neyi')+.2, T5('neyi')+.6)*(1-sm(t, T5('kimse')-.1, T5('kimse')+.4)); r = sm(t, T5('Geri')-.25, T5('Geri')+.1); h = sm(t, z_('H04')-.5, z_('H04')-.15); nf = .5+.5*math.sin(t*5.2)
    w = dict(bak=(lerp(lerp(lerp(.55, .75, g), .35, s), lerp(.85, .02, h), r), lerp(lerp(.45, -.25, g), lerp(.75, lerp(-.10, .0, h), r), max(s, r))), cat=lerp(lerp(.15, -.6, g), .25, r*(1-h)), kas=lerp(lerp(.1, .65, g), .5, r), goz=lerp(lerp(.82, .74, g), 1.06, r)*kirp_goz(t, z_('H05')+1.3, T5('gülerdi')+.75, T5('kimse')+.5, T5('Bir')+.3, z_('H04')+.9, s_('H04')+.7), gul=3.2*g-.6*(1-g)*(1-r), agiz=(.055*g if g > .05 else .15*nf*(r+.4*(1-r))))
    return {k: (tuple(lerp(m, n, y) for m, n in zip(o[k], w[k])) if k == 'bak' else lerp(o.get(k, 0 if k in ('gul', 'agiz') else 1), w[k], y)) for k in w}
def _carpis(): return [T_('karşılaştı'), T_('yenildi')-.10, s_('H01')-.75+.64]
def h1(b, t, ustsuz=False, gokb=1.):
    c, w, g, k, to, ge, y = [T_(q) for q in ('karşılaştı', 'kazandı', 'girdi', 'kaçtı', 'topladı', 'geri', 'yenildi')]; s2 = s_('H01')-.75; C = _carpis()
    cx, cy, cz = kf(t, (T0(), (1000, 600, 1.12)), (c-.25, (1010, 660, 1.62)), (w-.15, (1000, 655, 1.55)), (g-.1, (BX+190, 560, 1.12)), (g+.55, (BX+170, 545, 1.18)), (k+.02, (2500, 640, 1.30)), (k+.55, (2790, 640, 1.55)), (to+.35, (2720, 640, 1.52)), (y-.25, (1150, 600, 1.05)), (y+.55, (1300, 600, 1.05)), (s2, (1290, 600, 1.08)), (s2+.7, (1130, 655, 1.62)), (s2+1.7, (1500, 640, 1.35)), (z_('H05')+1.5, (isa_x(z_('H05')+1.5)+40, 600, 2.35)), (T5('neyi'), (isa_x(T5('neyi'))+40, 590, 2.62)), (T5('Bir'), (isa_x(T5('Bir'))+10, 590, 2.62)), (T5('Geri')+.8, (1890, 600, 2.3)), (z_('H04')-.2, (1862, 588, 2.7)), (s_('H04')+.6, (1860, 584, 2.95)), (z_('H02')+1.4, (2500, 620, 1.08)), (z_('H02')+3.6, (3010, 600, 1.0)))
    b.save(); b.tasi(960, 540); b.olc(gokb); b.tasi(-960, -540); bas(b, 'hgok', _h_gok, 1.); b.restore(); e = [t-q for q in C if 0 <= t-q < .7]; sr = 12*math.exp(-e[-1]*6)*math.sin(e[-1]*46) if e else 0; b.save(); kamera(b, cx, cy+sr, cz)
    b.save(); b.tasi(cx*.55, 0); bolge(b, 'hdag', _h_dag, -1700, 380, 4100, 1300, .6, dx=-cx*.55*.0-960*.0); b.restore()
    b.save(); b.tasi(BX, 806); (bolge(b, 'bursa', lambda q: bursa(q), -920, -780, 720, 80, 1.) if cx-960/cz < BX+760 else None); u = yay(t, g-.05, g+.35, 1.4)                                   # kapıya yeşil sancak
    if u > 0 and cx-960/cz < BX+760: x_ = 8*math.sin(t*5); b.kordon(yol([(0, -210), (0, -210-150*u)]), KAHVE, 7, met=0); b.parca(egri([(0, -210-148*u, 's'), (50, -216-140*u+x_*.4), (112, -200-140*u+x_, 's'), (60, -170-120*u-x_*.3), (0, -160-110*u, 's')]), MEH, 'atlas', 40, 10, 6)
    b.restore(); bolge(b, 'hyer', _h_yer, -1900, 740, 4100, 1300, .75)
    # yeşiller
    mx = meh_x(t); my = donen(t, (0, 1), (w+.12, -1), (ge-.55, 1), (s2+30, 1)); ic = sm(t, g+.05, g+.35)*(1-sm(t, ge-.5, ge-.3)); kos = abs(meh_x(t+.05)-meh_x(t-.05))/.1/700.; f = t*9.5; kosm = min(1., kos)
    sh = max([.42*math.sin(math.pi*ln(t, q-.05, q+.55)) for q in C]+[0]); Y0 = 900
    if ic < 1:
        b.kat(1-ic) if ic > 0 else None
        for i in (2, 0, 1): X = mx-(1 if my > 0 else -1)*(190+150*i)+20*math.sin(i*2.1); er(b, X, Y0-34+34*i, .74+.03*i, my, f+i*1.7, kosm, MEH, i, t, max(.2, kosm), sah=.6*sh*(i == 1))
        atli(b, 'mehmed', mx, Y0+18, .84, my, f, max(.15, kosm), kosm, sah=sh, at_=dict(col=KIR, yele=rgb('5a5058'), ortu=rgb('24583a')), ifade=dict(bak=(.8, 0), cat=.35, kas=.2), t=t, bin=dict(kol_=((30, 40), (96, 20)), pelerin=rgb('2b6238'), ruz=.7*kosm)); b.restore() if ic > 0 else None
    # maviler: her dönüşte biraz daha az
    ix = isa_x(t); iy = donen(t, (0, -1), (w+.05, 1), (to-.15, -1), (y+.02, 1), (s2-.38, -1), (s2+1.05, 1), (T5('Geri')-.12, -1), (z_('H02')-.45, 1)); v = (isa_x(t+.05)-isa_x(t-.05))/.1; kk = min(1., abs(v)/700.); yn = 1 if iy > 0 else -1
    say = 5 if t < k+.3 else 3
    for i in range(5):
        if t < w+.2: gor, dx = 1, 0                                                       # ilk ordu
        elif t < to: gor = 1-sm(t, w+.5+.12*i, w+.9+.12*i); dx = 500*ln(t, w+.3, w+1.2)*(1 if i % 2 else -.4)
        elif t < y+.1: gor = float(i < 3); dx = 700*(1-sm(t, to-.25+.16*i, to+.30+.16*i))  # toplananlar koşup katılır
        elif t < s2+.62: gor = float(i < 1)+(float(1 <= i < 3))*(1-sm(t, y+.1, y+.55)); dx = 0
        else: gor = float(i < 1)*(1-sm(t, s2+.7, s2+1.1)); dx = -260*ln(t, s2+.62, s2+1.1)
        if gor <= .02: continue
        b.kat(gor) if gor < 1 else None; X = ix-yn*(180+140*i)*(1 if t > to else 1)+dx+16*math.sin(i*1.7); er(b, X, Y0-40+22*(i % 3), .70+.03*(i % 3), iy, f*1.03+i*1.9, max(kk, .0), ISA, i+4, t, max(.2, kk), sah=.7*sh*(i == 0)); b.restore() if gor < 1 else None
    a_ = donen(t, (0, 0), (9e9, 0)); yor = sm(t, y, s2+1.5); atli(b, 'isa', ix, Y0+34, .84, iy, isa_faz(t), max(.15, kk, .55*sm(t, z_('H05')-.6, z_('H05'))*(1-sm(t, T5('Geri')+.7, T5('Geri')+1.))), kk, sah=sh+.26*math.sin(math.pi*ln(t, to-.2, to+.35)), at_=dict(col=AL, ortu=rgb('24406e')), ifade=isa_yuz(t, dict(bak=(.8-1.5*sm(t, k+.1, k+.35)*(1-sm(t, to-.3, to-.1)), 0), cat=.5+.4*yor, kas=.4*yor, goz=1.05-.15*yor)), t=t, bin=dict(kol_=((30, 40), (96, 16)), pelerin=rgb('234a8a'), ruz=.4+.8*kk) if not T5('neyi') < t < T5('kimse')+.5 else dict(kol_=((30, 40), (lerp(96, 132+12*math.sin(t*3.4), sm(t, T5('neyi'), T5('neyi')+.5)*(1-sm(t, T5('kimse')-.1, T5('kimse')+.45))), lerp(16, -6+7*math.sin(t*3.4), sm(t, T5('neyi'), T5('neyi')+.5)*(1-sm(t, T5('kimse')-.1, T5('kimse')+.45))))), pelerin=rgb('234a8a'), ruz=.4+.8*kk))
    for q in C:                                                                           # çarpışma tozu
        z = t-q
        if -.02 < z < 1.5: [bulut(b, 1010+(i-2)*150*(1+.5*z), 960-60*(i % 2)-50*z, (.35+.7*sm(z, 0, .5)), rgb('ead7a0'), .85*sm(z, -.02, .16)*(1-sm(z, .6, 1.5)), tohum=i+90, ic=rgb('fff2cc'), h=40) for i in range(5)]
    if kk > .3: [bulut(b, ix-yn*(230+90*i+60*((t*3+i*.3) % 1)), 958, .20+.10*i, rgb('ead7a0'), .5*(1-((t*3+i*.3) % 1))*sm((t*3+i*.3) % 1, 0, .22), tohum=i+96, h=22, n=5) for i in range(3)]
    bolge(b, 'hot', _h_ot, -1850, 1000, 4100, 1110, .7); b.restore(); return cx, cy, cz
OVA_L = isik_((-.46, -.72, .55), (1.26, 1.10, .84), (.32, .35, .40), (.14, .11, .06), [], (1180, 200, 1600, ((255, 246, 200), (220, 214, 170), (110, 150, 150)), (0, .4, 1), .6), 1.0, ruz=.7)
# ---- H02: tüller, açılan kaftan, deniz
def T_or(): return kel('H02', 'görünmez')-.10
def T_uf(): return s_('H02')-.55                                                        # bez yatar, ufuk çıkar
def T_i(): return z_('I01')-2.0                                                          # yelken gölgelik olur (s_i alır)
IC = (925, 590)                                                                         # mavi atlının o andaki yeri
def tul_(b, i, t, u, a, renk_=rgb('dfe6ee')):
    """Tepeden inen tül perde; eteği dalgalı, dikişli."""
    if u <= 0 or a <= .01: return
    r = _r(610, i); y = lerp(-260, 1240, u); P = [(x, y+46*math.sin(x*.006+i*1.7+t*.7)+20*math.sin(x*.017+i+t*1.1)) for x in np.linspace(-120, 2040, 14)]; p = egri([(-120, -320, 's'), (2040, -320, 's')]+[(x, q, 's') if j in (0, 13) else (x, q) for j, (x, q) in enumerate(P[::-1])]); b.parca(p, renk_, 'tul', 60+10*i, 60, 14, a=a); [b.kivrim([(x+60*math.sin(i+x), -300), (x+30*math.sin(t*.8+x*.01+i), y*.5), (x+50*math.sin(t*.6+x*.02), y)], 70, 17, p) for x in np.linspace(-40+60*(i % 3), 1960, 9)]; b.dikis(egri([(x, q-22) for x, q in P], False), KEMIK, 13, 10, 3.4, .8*a)
def h2(b, t):
    """Mavi atlı tek başına, tüllerin içine."""
    T = z_('H02')-.35; h1x = h1(b, t) if t < T+1.6 else None
    if t >= T+1.6: h1(b, t)
def _d_gok(b):
    gok(b, GX2, GY2, rgb('f0a067'), rgb('ffe6a8'), 40, None, 15, tohum=22, ton=.06); b.parca(daire(GX2, GY2, 104), rgb('fff0b8'), 'atlas', 4, 54, 12); b.dikis(daire(GX2, GY2, 90), rgb('fffbe6'), 13, 11, 3.6)
    for i, (x, y, s, c) in enumerate(((250, 170, 1.4, 'ffd0a4'), (760, 90, .9, 'ffe0b4'), (1760, 150, 1.3, 'ffc79c'), (560, 330, .6, 'ffe6c0'), (1690, 350, .55, 'ffe6c0'))): bulut(b, x, y, s, rgb(c), .9, 'kadife', tohum=i+140, ic=rgb('fff0d0'), en=1.5, h=6+2*i)
    for x0, x1, h, c in ((-60, 520, 60, 'a8788e'), (1430, 1990, 84, 'b27f8c')): P = [(x0, 424), (lerp(x0, x1, .3), 424-h), (lerp(x0, x1, .62), 424-h*.6), (x1, 424)]; b.parca(egri([(x0, 470, 's')]+P+[(x1, 470, 's')]), rgb(c), 'kece', 12, 30, 12)
GX2, GY2, UFK = 1230, 300, 424
def marti(b, t, n=6, tohum=4, y0=120, y1=330):
    r = _r(620, tohum)
    for i in range(n): x = (r.uniform(0, 2300)+t*(38+20*r.random())) % 2300-190; y = r.uniform(y0, y1)+12*math.sin(t*1.1+i); s = r.uniform(16, 30); k = .55+.45*math.sin(t*6.5+i*1.9); b.parca(egri([(x-s, y-s*.5*k, 's'), (x-s*.45, y-s*.42*k), (x, y+2), (x+s*.45, y-s*.42*k), (x+s, y-s*.5*k, 's'), (x+s*.4, y-s*.16*k), (x, y+s*.24), (x-s*.4, y-s*.16*k)]), rgb('fdf6e4'), 'atlas', 24, 4, 3)
def savruk(X, Y, t):
    """Rüzgârda savrulan kumaşın katları: uzak bir noktadan yelpaze gibi açılır."""
    dx, dy = X-2500, (Y+900); R = np.hypot(dx, dy)+1; th = np.arctan2(dy, dx); q = th*26+.0016*R*np.sin(th*5+t*.6)+t*1.5; return 24*(np.sin(q+.9*np.sin(R*.0042-t*2.1))+.55*np.sin(q*1.73+1.1+.7*np.sin(R*.006+t*1.6))+.25*np.sin(R*.011-t*3.+th*9))
def deniz_(S, t, y0, sakin=0., kabarti=0., kat=0., ust=None, ton2=rgb('7aa6cf'), par=1., gokf=None, kay=0.):
    """Tam kare deniz (beş dizi). y0: ufkun yeri (-1500: tepeden bakılan bez). kabarti: ortada kalan şişkinlik 0-1. kat: kaftan kıvrımları 0-1."""
    A = Bez(S); hz = max(-40, y0)
    if y0 > -30: (gokf or (lambda b: bas(b, 'dgok', _d_gok, y=min(0, y0-UFK)*1.0+kay)))(A)
    r = [(x, y0+7*math.sin(x*.012+t*.9)+4*math.sin(x*.027-t*1.4)) for x in np.linspace(-60, 1980, 30)] if y0 > -30 else [(-60, -60), (1980, -60)]; p = yol([(-60, 1200)]+r+[(1980, 1200)], True); c1 = rgb('2c5ca8'); A.parca(p, c1, 'atlas', 8, 1, 0, ton=(0, 1080, 0, max(0, y0), kar(c1, ton2, .75*sm(y0, -500, 300))), dokuH=.4)
    if y0 > 0 and par > 0:                                                                 # güneşin suda bıraktığı yol
        q = _r(630)
        for i in range(120): v = q.random()**1.4; y = y0+6+(1080-y0)*v; w = 30+300*v; x = GX2+q.normal(0, .5)*w*1.3; g = max(0, math.sin(t*(2.2+q.random()*3)+i*2.4)); A.isik(yaprak(x-16-60*v, y, 0, 32+120*v, 2.2+7*v), (255, 206, 120), .85*g*par*(1-.45*v), 1.2+2*v)
        A.isik(egri([(GX2-60, y0), (GX2+60, y0), (GX2+430, 1100), (GX2-430, 1100)]), (255, 150, 80), .16*par, 60)
    denizci_iz(A, t, max(y0, -40), a=sm(y0, -200, 300))
    m = alan(S, lambda X, Y: np.clip((Y-y0+4)/10., 0, 1), 2) if y0 > -30 else None; d = dalga_alani(S, t, y0, 1., sakin)
    if kat > 0:
        f = lambda X, Y: savruk(X, Y, t)
        d = d*(1-kat)+alan(S, f)*kat
    if kabarti > 0: cy = IC[1]+70; g = alan(S, lambda X, Y: np.exp(-(((X-IC[0]+.25*(Y-cy))/235.)**2+((Y-cy)/136.)**2)**1.25)*64*(1+.09*np.sin(X*.032+Y*.02+1.4*np.sin(Y*.02)))); d = d*(1-.6*np.clip(kabarti*g/66, 0, 1))+g*kabarti
    return yuk_ekle(A, d, m, .16)
GEMI = ((-.0, 60, .30, 26), (1.3, 128, .52, 44), (2.6, 268, .92, 74))
def gemiler(b, t, y0, t0):
    for i, (dt, dy, s, v) in enumerate(GEMI): x = -260*s+(t-t0-dt*.4)*v*3.1+(560, 250, -60)[i]; gemi(b, x, y0+dy, s, 1, t, (rgb('7a4426'), rgb('5a3a34'), rgb('8a4a2a'))[i], (FIL, rgb('f0dcae'), FIL)[i], (KIZIL, rgb('a8502c'), LACI)[i])
DENIZ_L = isik_((.22, -.62, .60), (1.24, .98, .72), (.34, .36, .46), (.12, .10, .10), [], (GX2, GY2, 1500, ((255, 240, 190), (250, 170, 110), (120, 90, 130)), (0, .4, 1), .8), 1.02, ruz=.25, parla=.6)
ACIK = isik_((-.40, -.70, .56), (1.22, 1.10, .92), (.34, .38, .48), (.10, .09, .08), [], (960, 300, 1600, ((210, 226, 250), (150, 176, 220), (90, 110, 160)), (0, .4, 1), .4), 1.02, ruz=.5)
def ortu1(b, t, u):
    """Rüzgârda açılıp kareyi kaplayan mavi kaftan (saydam Bez'e)."""
    g = u**1.9; n = 44; P = []
    for j in range(n): th = j*2*math.pi/n; R = 74*sm(u, 0, .12)+1900*g; w = 1+.62*math.cos(th-3.75)*(1-g)-.25*math.cos(th-.6)*(1-g); R *= w*(1+.10*(1-g)*math.sin(th*5+t*6)+.07*math.sin(th*9-t*8)*(1-g*.6)+.035*math.sin(th*17+t*5)); P.append((IC[0]+R*math.cos(th), IC[1]-30+R*.86*math.sin(th)))
    p = egri(P); b.parca(p, rgb('2c5ca8'), 'atlas', 60, 40+80*g, 24, dokuH=.4); b.kordon(p, ALTIN, 9*(1-.4*g), h=5)
YM = (960, 830)
def yama_say(b, x, y, n, U, w=170, h=86, tohum=3, ip_=rgb('b3202a'), a=-.05, h0=20, soz=True):
    """Küçük yama ve n ilmek: U = [her ilmeğin 0-1 ilerleyişi]; iğnenin yerini döndürür."""
    k = sm(U[0], 0, .35); b.save(); b.tasi(x, y-30*(1-k)); b.don(a); r = _r(640, tohum); P = [(-w/2+r.uniform(-6, 6), -h/2+r.uniform(-4, 4), 's'), (0, -h/2+r.uniform(-5, 4)), (w/2+r.uniform(-6, 6), -h/2+r.uniform(-4, 4), 's'), (w/2+4, 0), (w/2+r.uniform(-6, 6), h/2+r.uniform(-4, 4), 's'), (0, h/2+r.uniform(-4, 5)), (-w/2+r.uniform(-6, 6), h/2+r.uniform(-4, 4), 's'), (-w/2-4, 0)]; p = egri(P); b.kat(min(1, k*2))
    if YT[0] is not None and soz:                                                          # örtülen söz: harf uçları yamanın iki yanından taşar, son ilmekle altına çekilir
        g = 1-sm(U[-1], .35, 1.) if U[-1] < 1 else 0
        if g > .02: b.save(); b.olc(w/170., h/86.); [b.ip(yol([(z*(80+(q[0]-80)*g), q[1]) for q in Q_]), rgb('4a1218'), 7.5, 1., 6., .5) for z, L_ in ((-1, ([(74, 14), (96, 12), (103, -14), (110, 14)], [(110, 14), (118, -10), (124, 14)])), (1, ([(74, 16), (98, 14), (102, -26)], [(98, 14), (114, 14), (119, -4), (126, 14)]))) for Q_ in L_]; b.restore()
    b.parca(p, rgb('f3e7cd'), 'keten', h0+20*(1-k), 14, 8, dokuH=.7); b.dikis(egri([(q[0]*.86, q[1]*.78) for q in P]), rgb('b9a67c'), 9, 8, 2.4, .8); uc = None
    for i in range(n):
        v = sm(U[i], .3, 1.) if i == 0 else sm(U[i]); X = (i-(n-1)/2)*w/(n+.6)
        if v > 0: q = [(X-9, -h*.72), (X+3, -h*.1), (X+11, h*.72)]; Q = ornek(q, 20)[:max(2, int(20*v))]; b.ip(yol(Q), ip_, 9, 1., 5., .55); uc = (Q[-1][0], Q[-1][1]) if v < 1 or uc is None or i == n-1 else uc
    b.restore(); b.restore(); return (x+(uc[0] if uc else -w*.6), y+(uc[1] if uc else -h)) 
def yama_uc(x, y, n, U, w, h):
    """yama_say'ın iğne yeri, çizmeden."""
    uc = None
    for i in range(n):
        v = sm(U[i], .3, 1.) if i == 0 else sm(U[i]); X = (i-(n-1)/2)*w/(n+.6)
        if v > 0: Q = ornek([(X-9, -h*.72), (X+3, -h*.1), (X+11, h*.72)], 20)[:max(2, int(20*v))]; uc = (Q[-1][0], Q[-1][1]) if v < 1 or uc is None or i == n-1 else uc
    return x+(uc[0] if uc else -w*.6), y+(uc[1] if uc else -h)
def _kiyi(b):
    P = [(-80, 1010), (300, 960), (760, 925), (1200, 930), (1650, 975), (2000, 1020)]; q = tepe(b, P, rgb('e3bf82'), h=26, kabH=30, kab=60); r = _r(650); [b.parca(daire(r.uniform(0, 1920), r.uniform(1010, 1090), r.uniform(5, 13), r.uniform(4, 9)), (rgb('c99a6a'), FIL, rgb('a9785a'))[i % 3], 'kece', 40, 6, 5) for i in range(26)]; [b.dikis(egri([(x, y+26+20*i) for x, y in P], False), rgb('c79a5e'), 16, 14, 3, .8, faz=9*i) for i in range(4)]; b.kordon(egri([(x, y-2) for x, y in P], False), rgb('f6f4ea'), 10, met=0, h=4)
def deniz(t, S, sade=False):
    """Birinci örtünün ardındaki resim. K06, K08 de bunu çağırır (sade: gemi ve yama donmuş hâlde)."""
    Tu = T_uf(); y0 = lerp(-1500, UFK, sm(t, Tu, Tu+2.3)**.9); kb = sm(t, T_or()+.7, T_or()+1.4)*(1-sm(t, Tu-.35, Tu+1.0)); kt = 1-sm(t, T_or()+1.2, Tu+.4); A = deniz_(S, t, y0, .15, kb, kt)
    if y0 > 60:
        U = Bez(S, saydam=True); marti(U, t); gemiler(U, t, y0, Tu+.2); k = sm(t, z_('H03')-1.5, z_('H03')-.35)
        if k > 0:
            bas(U, 'kiyi', _kiyi, y=330*(1-k)); n = [ln(t, z_('H03')-.45+.40*i, z_('H03')-.02+.40*i) for i in range(3)]
            if n[0] > 0:
                x, y = yama_say(U, *YM, 3, n)
                if t < z_('H03')+2.: g = sm(t, z_('H03')+1.0, z_('H03')+1.5); igne(U, x+500*g, y-360*g+6*math.sin(t*20)*(n[2] < 1), 330, .75+.1*math.sin(t*9)*(n[2] < 1), 12, (238, 232, 216), h=60, ip_=KIZIL)
        A = ustune(A, U)
    return A, harman(ACIK, DENIZ_L, sm(t, Tu, Tu+2.))
def sahne(t, S):
    T = T0(); To = T_or(); t2 = z_('H02')
    if t < To+1.35:
        b = Bez(S); h1(b, t); L = harman(OVA_L, isik_((-.46, -.72, .55), (.98, .98, 1.0), (.36, .40, .48), (.12, .10, .08), [], (1180, 200, 1600, ((230, 234, 240), (180, 190, 210), (120, 140, 170)), (0, .4, 1), .5), 1.02, ruz=.9), sm(t, t2+.4, t2+2.4))
        for i in range(5): tul_(b, i, t, sm(t, t2+.55+.42*i, t2+1.95+.42*i), .17+.03*i, (rgb('dfe6ee'), rgb('c9d6e8'), rgb('eef0ea'), rgb('b9cbe4'), rgb('d5e0ee'))[i])
        if t < T+1.0: d = giris(b, t, S); return (b, L, None) if d is None else (d, L, None)
        if t < To: return b, L, None
        u = ln(t, To, To+1.35); U = Bez(S, saydam=True); ortu1(U, t, u); A = b.dizi(); V = U.dizi(); m = V[0][..., 3].astype(np.float32)/255.; X = deniz_(S, t, -1500, .15, sm(t, To+.7, To+1.4), 1.); V[1] = V[1].astype(np.float32)
        f = lambda X_, Y_: savruk(X_, Y_, t)
        d = alan(S, f); kb = sm(t, To+.7, To+1.4)
        if kb > 0: cy = IC[1]+70; g = alan(S, lambda X, Y: np.exp(-(((X-IC[0]+.25*(Y-cy))/235.)**2+((Y-cy)/136.)**2)**1.25)*64*(1+.09*np.sin(X*.032+Y*.02+1.4*np.sin(Y*.02)))); d = d*(1-.6*np.clip(kb*g/66, 0, 1))+g*kb
        V = yuk_ekle(V, d, m, .16); return ustune(A, V), harman(L, ACIK, sm(u)), None
    A, L = deniz(t, S); return A, L, None
def giris(b, t, S):
    """G'den: inen kefenin içi ova olur."""
    try: import s_g
    except Exception: return None
    T = T0(); u = ln(t, T, T+1.0); f = Bez(S); s_g.son_kefe(f, t); x, y, r = s_g.KEFE(); k = sm(u)**1.6; X, Y, R = lerp(x, 960, k), lerp(y, 540, k), lerp(r, 1500, k); U = Bez(S, saydam=True); U.save(); p = daire(X, Y, R, R*lerp(.34, 1., k)); U.kirp(p); U.tasi(X, Y); q = lerp(r/960., 1, k); U.olc(max(.12, q)); U.tasi(-960, -540); U.parca(dik(-6000, -6000, 8000, 620, 0), rgb('d6e2cf'), 'atlas', 0, 1, 0); U.parca(dik(-6000, 610, 8000, 8000, 0), rgb('9aa25c'), 'kece', 2, 1, 0); h1(U, t, gokb=1/max(.12, q)); U.restore(); U.kordon(p, ALTIN, 12*(1-k)+1, h=6); (f.koy(U.resim(), 0, 0, S, sm(u, 0, .30)) if u < .30 else None); return ustune(f.dizi(), U) if u >= .30 else f.dizi()                         # ova kefenin içinde yavaşça belirir
kare = kareci(sahne)
def olay():
    C = _carpis(); O = [(q, 'carpisma', .9, 1.2) for q in C]+[(T0()+.4, 'at_kos', .7, 1.6), (T_('kazandı')+.1, 'at_kos', .7, 1.4), (T_('kaçtı')-.3, 'at_kos', .6, 1.1), (T_('geri')-.2, 'at_kos', .8, 1.3), (s_('H01')-.9, 'at_kos', .8, .9), (z_('H02')-.6, 'at_kos_uzak', .5, 3.2), (T_('girdi')-.05, 'sancak', .6, .5), (T_or()-.2, 'ruzgar_bez', 1., 2.2), (T_uf()-.3, 'deniz', .9, 10.)]; return O+[(z_('H03')-.30+.40*i, 'igne', .7, .25) for i in range(3)]
__all__ = [n for n in globals() if not n.startswith('__')]
