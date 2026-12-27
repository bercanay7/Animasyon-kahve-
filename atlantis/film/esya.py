"""Ortak parçalar: at, araba, kâğıt, plan çizimi, oturan kral, kıyı, yazı."""
from s_b import *
FONT = os.path.join(YER, '..', '..', 'don-kisot', 'film', 'font', 'EBGaramond_500Medium.ttf')
@functools.lru_cache(None)
def harf(boy): return skia.Font(skia.Typeface.MakeFromFile(FONT), boy)
def yazi(c, s, x, y, boy, dolgu, orta=True):
    f = harf(boy); p = dolgu if isinstance(dolgu, skia.Paint) else duz(dolgu); w = f.measureText(s); c.drawString(s, x-(w/2 if orta else 0), y, f, p); return w
def adim(t, a, b): return max(0., min(1., (t-a)/(b-a)))
def cik(u): u = max(0., min(1., u)); return 1-(1-u)**3
def yay(cx, cy, r, a0, a1, ry=1., n=None, titre=0., s=0.):
    """yay noktaları (derece); titre: el titremesi"""
    n = n or max(3, int(abs(a1-a0)/9)+2); return [(cx+(r+titre*math.sin(a*.21+s)+titre*.6*math.sin(a*.57+s*2))*math.cos(math.radians(a)), cy+(r+titre*math.sin(a*.21+s))*ry*math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
def isik_hale(c, x, y, r, renk, a=1., ek=True): c.drawPath(daire(x, y, r), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [ren(renk, a), ren(renk, a*.35), ren(renk, 0)], [0, .4, 1]), BlendMode=skia.BlendMode.kPlus if ek else skia.BlendMode.kSrcOver))
ALTIN = ('altin', 'zirnik', 'bal', 'isik', 'isik')
# ---- at ve araba (sağa koşar)
def at(c, x, y, k=1., t=0., s=0., renk='altin', kanat=0., koyu=None, hiz=1., yele='isik', desen=None):
    g = renk; ko = koyu or kar(g, 'toprak', .55); ac = kar(g, 'krem', .45); D = desen or duz(g); f = t*7.4*hiz+s; yy = 5*math.sin(f*1.0); yer(c, x, y-abs(yy), k); c.rotate(2.6*math.sin(f+.8))
    def bacak(hx, hy, faz, on, arka):
        a = .78*math.sin(f+faz); b = (.55+.75*max(0, math.cos(f+faz)))*(1 if on else -1)*(-1 if on else -1); L1, L2 = 37, 40; ax, ay = hx+L1*math.sin(a), hy+L1*math.cos(a); a2 = a-(.25+.9*max(0, math.sin(f+faz+1.2)))*(1 if not on else .9); bx, by = ax+L2*math.sin(a2), ay+L2*math.cos(a2); kk = duz(ko if arka else kar(g, 'toprak', .12))
        c.drawPath(serit([(hx, hy), (ax, ay)], (12, 8, 5.4), 8), kk); c.drawPath(serit([(ax, ay), (bx, by)], (5.6, 3.8, 3.4), 8), kk); c.drawPath(yol([(bx-4, by-2, 1), (bx+3, by-2, 1), (bx+9, by+6, 1), (bx-4, by+6, 1)]), duz(kar(ko, 'is_', .4)))
    bacak(-40, -66, 2.6, False, True); bacak(40, -64, .4, True, True)
    if kanat: _kanat(c, 12, -96, 1.0*kanat, .5+.5*math.sin(f*.5), kar(g, 'krem', .25), ko, True)
    c.drawPath(serit([(-62, -88), (-92, -92+6*math.sin(f)), (-124, -66+10*math.sin(f+.6)), (-146, -58+12*math.sin(f+1.4))], (5, 10, 7, .5), 20), duz(yele)); c.drawPath(serit([(-64, -84), (-98, -78+6*math.sin(f)), (-132, -48+8*math.sin(f+.6))], (3, 5, .4), 16), duz(ko, .55))
    B = yol([(-68, -84), (-52, -101), (-18, -96), (18, -98), (40, -104), (62, -92), (64, -70), (46, -54), (14, -50), (-20, -56), (-44, -50), (-64, -60)]); N = yol([(30, -100), (52, -128), (70, -156), (88, -168), (98, -160), (100, -150), (92, -132), (82, -106), (66, -76), (46, -70)]); K = yol([(74, -160), (84, -172), (90, -184, 1), (96, -170), (112, -160), (134, -140), (138, -131), (128, -126), (112, -134), (98, -138), (86, -140)])
    P = birlestir(B, N, K); koy(c, P, D, [(ac, 4.2), (kar(g, 'toprak', .12), 2.4)], (ko, 1.6))
    for i in range(6): u = i/5; X, Y = 82-42*u, -172+66*u; c.drawPath(serit([(X, Y), (X-20, Y+4+4*math.sin(f+i)), (X-40-6*math.sin(f+i*.7), Y+16+5*math.sin(f+i))], (4, 6, .4), 12), duz(yele if i % 2 else ac))
    c.drawPath(daire(104, -156, 2.8), duz('is_')); ince(c, [(124, -134), (130, -133), (134, -135)], ko, (.4, 1.4, .4)); ince(c, [(-30, -92), (-46, -74), (-42, -58)], ko, (.3, 1.6, .3)); ince(c, [(46, -92), (54, -76), (44, -62)], ko, (.3, 1.6, .3))
    bacak(-46, -64, .2, False, False); bacak(48, -64, 3.0, True, False)
    if kanat: _kanat(c, 4, -92, 1.15*kanat, .5+.5*math.sin(f*.5+.3), 'krem', ko, False)
    c.restore()
def _kanat(c, x, y, k, u, renk, ko, arka):
    """geriye taranmış üç sıra tüy"""
    c.save(); c.translate(x, y); c.rotate(-16+26*u); c.scale(k, k)
    for sr, (n, L0, dL, g, a0, da) in enumerate(((8, 126, 9, 8, -172, 11), (7, 84, 6, 7.5, -168, 12), (6, 50, 4, 7, -160, 13))):
        for i in range(n):
            a = math.radians(a0+i*da); L_ = L0-i*dL; f = kar(renk, 'altin' if sr else ko, (.10+.12*(i % 2))*(1 if not arka else 2.)+.12*(2-sr)*.5); P = [(-6+i*2.2, 4-i*3), (L_*.55*math.cos(a)-4, L_*.55*math.sin(a)-6), (L_*math.cos(a), L_*math.sin(a)+5)]; p = serit(P, (g*.7, g, g*.72, .8), 14); koy(c, p, duz(f), (), (ko, .9)); ince(c, [(.9*x_, .9*y_) for x_, y_ in P], kar(ko, 'krem', .35), (.3, .9, .3))
    c.drawPath(serit([(-10, 6), (4, -10), (16, -26), (14, -40)], (4, 8, 6, 1.5), 14), duz(kar(renk, 'altin', .25))); c.restore()
def araba(c, x, y, k, t, s, renk='altin', kisi='civit', atr='bal'):
    """iki atlı savaş arabası; tekerin çubukları eşit aralıklı yedi"""
    yer(c, x, y, k); at(c, 92, -6, .92, t, s+.9, kar(atr, 'toprak', .35)); at(c, 78, 0, .92, t, s, atr); ciz(c, cizgi([(-60, -44), (60, -66)]), 'toprak', 5); z = 2*math.sin(t*9+s)
    insan(c, -96, -40+z, 2.0, kisi, 0, s, 0, True, sac='is_'); koy(c, yol([(-136, -72+z, 1), (-128, -32+z), (-60, -28+z), (-52, -76+z, 1), (-66, -60+z), (-112, -56+z)]), duz(renk), [('isik', 5), (renk, 2.4)], ('toprak', 1.6)); c.save(); c.translate(-92, -24); c.rotate(math.degrees(t*6+s)); koy(c, halka(0, 0, 26, 20), duz('toprak'), [(renk, 1.6)], ('is_', 1)); [ciz(c, cizgi([(0, 0), (21*math.cos(i*6.283/7), 21*math.sin(i*6.283/7))]), 'toprak', 3) for i in range(7)]; c.drawPath(daire(0, 0, 5), duz(renk)); c.restore()
    ince(c, [(-84, -86+z), (0, -104), (150, -126)], 'is_', (.8, 1.2, .8)); c.restore()
# ---- kâğıt üstünde mürekkep plan
def plan(c, cx, cy, k, u, renk='civit', yarim_=True, w=4., t=0.):
    """Platon'un çizdiği ada: halkalar içten dışa, köprü, kanal, ölçü çentikleri; en dış halka yarım kalır. Kalemin ucunu döndürür."""
    H_ = [(54, 0, 360), (92, 20, 360), (136, 60, 360), (182, 100, 360), (236, 140, 205 if yarim_ else 360)]; bas_ = lambda i: yay(cx, cy, H_[i][0]*k, H_[i][1], H_[i][1]+1, titre=1.3, s=i*2.1, n=2)[0]; ATLA = 2600.; top = sum(r*a for r, _, a in H_)+ATLA*(len(H_)-1); g = u*top; uc = None      # ATLA: kalem kalkıp öteki halkaya geçer
    for i, (r, a0, a) in enumerate(H_):
        v = min(1, max(0, g/(r*a))); g -= r*a
        if v <= 0: break
        P = yay(cx, cy, r*k, a0, a0+a*v, titre=1.3, s=i*2.1, n=max(4, int(a*v/7)+2)); c.drawPath(serit(P, (w*.4, w*.62, w*.5, w*.66, w*.34), max(12, len(P)*2)), duz(renk)); uc = P[-1]
        if g > 0 and i < len(H_)-1: q = yumusak(g/ATLA); n_ = bas_(i+1); uc = (P[-1][0]*(1-q)+n_[0]*q+16*k*math.sin(math.pi*min(1, q)), P[-1][1]*(1-q)+n_[1]*q-26*k*math.sin(math.pi*min(1, q))); g -= ATLA
    q = ara(u, .30, .42)
    if q > 0: [c.drawPath(yol([(cx+x*k, cy+20*k, 1), (cx+x*k, cy-14*k*q, 1), (cx+(x+17)*k, cy-(34)*k*q, 1), (cx+(x+34)*k, cy-14*k*q, 1), (cx+(x+34)*k, cy+20*k, 1)]), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w*.8, Color=ren(renk))) for x in (-17,)]
    q = ara(u, .55, .72)
    if q > 0: a = math.radians(-34); n_ = (-math.sin(a)*9*k, math.cos(a)*9*k); r0, r1 = 54*k, (54+128*q)*k; [ince(c, [(cx+r0*math.cos(a)+z*n_[0], cy+r0*math.sin(a)+z*n_[1]), (cx+r1*math.cos(a)+z*n_[0], cy+r1*math.sin(a)+z*n_[1])], renk, (w*.4, w*.5, w*.4)) for z in (-1, 1)]
    q = ara(u, .72, .86)
    if q > 0: [ince(c, [(cx+z*12*k, cy+54*k), (cx+z*14*k, cy+(54+128*q)*k)], 'mavi', (w*.4, w*.5, w*.4)) for z in (-1, 1)]
    for i, (r, n) in enumerate(((73, 9), (159, 20))):                                                                # suyun mürekkep dalgacıkları, karanın evleri
        q = adim(u, .34+.26*i, .56+.26*i)
        for j in range(int(n*q)): a = math.radians(j/n*360+12); X, Y = cx+r*k*math.cos(a), cy+r*k*math.sin(a); ince(c, [(X-9*k, Y), (X-3*k, Y-4*k), (X+2*k, Y+1*k), (X+9*k, Y-3*k)], 'mavi', (.8, w*.32, .8))
    q = adim(u, .48, .74)
    for j in range(int(15*q)):
        a = math.radians(j/15*360+20); X, Y = cx+114*k*math.cos(a), cy+114*k*math.sin(a)+7*k
        if abs(j/15*360+20-326) < 16 or abs(j/15*360+20-90) < 14: continue
        ciz(c, cizgi([(X-7*k, Y), (X-7*k, Y-8*k), (X, Y-15*k), (X+7*k, Y-8*k), (X+7*k, Y), (X-7*k, Y)], ger=0), renk, w*.42)
    q = adim(u, .60, .98)
    for i in range(int(26*q)): a = math.radians(-120-i*5); r = 200*k; z = 9*k if i % 5 else 18*k; ince(c, [(cx+r*math.cos(a), cy+r*math.sin(a)), (cx+(r+z)*math.cos(a), cy+(r+z)*math.sin(a))], 'asi', (.8, 1.3, .6))
    return uc
def kalem(c, x, y, a=-38, k=1., kim='platon', t=0., omuz=None):
    """ucu (x,y)'de kamış kalem ve onu tutan el; kol sağ üstten gelir"""
    ux, uy = x+150*k*math.cos(math.radians(a)), y+150*k*math.sin(math.radians(a)); c.drawPath(serit([(x, y), (x+20*k*math.cos(math.radians(a)), y+20*k*math.sin(math.radians(a))), (x+300*k*math.cos(math.radians(a-3)), y+300*k*math.sin(math.radians(a-3)))], (1.2*k, 8*k, 7*k), 20), duz('bal')); ince(c, [(x+24*k*math.cos(math.radians(a)), y+24*k*math.sin(math.radians(a))), (x+290*k*math.cos(math.radians(a-3)), y+290*k*math.sin(math.radians(a-3)))], 'toprak', (.8, 2, .8)); c.drawPath(serit([(x, y), (x+26*k*math.cos(math.radians(a)), y+26*k*math.sin(math.radians(a)))], (1.*k, 6*k), 8), duz('is_'))
    o = omuz or (max(2140, x+760*k), max(y+330*k, 620)); c.save(); c.translate(ux, uy); c.scale(2.3*k, 2.3*k); kol(c, kim, ((o[0]-ux)/2.3/k, (o[1]-uy)/2.3/k), (18, 14), -1, L=(250, 230), w=(46, 36, 25), poz='tut', ela=6); c.restore()
# ---- yazı şeridi, tomar
def tomar(c, x, y, w, h, u, dolu=0., t=0., s=0):
    """aşağı açılan papirüs; dolu=0 boş"""
    hh = 26+h*cik(u); koy(c, yol([(x-w/2, y, 1), (x+w/2, y, 1), (x+w/2, y+hh, 1), (x-w/2, y+hh, 1)]), boya('kumas', ('krem', 'su', 'kum', 'krem', 'su'), .8, 0, x, y, goz=0), [('kum', 5), ('krem', 2)], ('bal', 2))
    for i in range(int(dolu*(h//30))): X = x-w/2+20; ince(c, [(X, y+44+i*30), (X+(w-40)*.5, y+41+i*30+3*math.sin(i)), (X+(w-40)*(.8+.2*math.sin(i*3.1)), y+44+i*30)], 'civit', (1, 2, 1.2, 1))
    for yy, r in ((y, 15), (y+hh, 19)): koy(c, dik(x-w/2-14, yy-r, w+28, 2*r, r), boya('kumas', ('kum', 'bal', 'krem', 'toprak', 'kum'), .5, 90, x, yy, goz=0), [('krem', 5), ('bal', 2)], ('toprak', 2)); [koy(c, daire(x+q*(w/2+20), yy, r*.62), duz('toprak'), [('bal', 3)], ('is_', 1)) for q in (-1, 1)]
def coban_(c, x, y, k, t, renk='toprak', ters=False):
    """aynı çoban: kum külah, kıvrık asa"""
    yer(c, x, y, k, 0, ters); insan(c, 0, 0, 1., renk, t, 0, 0, sac='kum'); c.drawPath(yol([(-6, -36), (-1, -45), (6, -37), (3, -34)]), duz('kum')); ciz(c, cizgi([(-13, 0), (-12, -30), (-11, -43), (-16, -48), (-20, -43)]), 'toprak', 1.7); koy(c, daire(-11.6, -20, 2), duz('ten')); c.restore()
def oturan(c, x, y, k, renk, isikr, yon=1, altin=0., t=0., s=0, tac=0., el_=0.):
    """yerde oturan kral: tek damla lacivert; ortaya bakan yanı közle aydınlanır"""
    n = 1.2*math.sin(t*.9+s); yer(c, x, y, k, 0, yon < 0); r2 = kar(renk, 'altin', altin); G = yol([(-58, 0), (-60, -24), (-47, -62-n), (-24, -90-n), (18, -92-n), (46, -64-n), (60, -26), (68, -2), (4, 8)]); koy(c, G, duz(r2) if altin < .5 else boya('kumlu', ALTIN, .4), [(kar(r2, 'mavi' if altin < .5 else 'isik', .35), 5), (r2, 3)], ('gece' if altin < .5 else 'tunc', 1.6))
    for i in range(4): ince(c, [(-10+i*10, -78-n), (-22+i*22, -40), (-34+i*30, -4)], kar(r2, 'gece' if altin < .5 else 'toprak', .5), (.3, 2, .6))
    c.drawPath(serit([(22, -90-n), (47, -62-n), (61, -26), (68, -4)], (1, 5, 5, 1), 18), duz(isikr, .85)); koy(c, daire(8, -112-n, 17, 20), duz(kar('ten2', isikr, .25)), (), ('is_', 1)); c.drawPath(yol([(-8, -118-n), (-6, -134-n), (12, -138-n), (24, -128-n), (12, -122-n), (4, -108-n), (6, -92-n), (-4, -92-n), (-11, -104-n)]), duz('is_')); c.drawPath(yol([(8, -104-n), (24, -106-n), (24, -92-n), (12, -84-n)]), duz(kar('is_', isikr, .18))); c.drawPath(serit([(24, -122-n), (26, -112-n), (24, -104-n)], (.5, 2.4, .5), 8), duz(isikr, .9))
    if tac > 0: koy(c, yol([(-10, -128-n, 1), (-14, -128-22*tac-n, 1), (-2, -138-8*tac-n), (6, -138-24*tac-n, 1), (14, -138-6*tac-n), (28, -132-20*tac-n, 1), (26, -124-n, 1)]), duz('altin'), [('isik', 2)], ('tunc', 1))
    if el_ > 0: c.drawPath(serit([(30, -58-n), (62, -62-n-20*el_), (62+48*el_, -66-n-26*el_)], (9, 8, 6), 14), duz(kar(r2, 'is_', .15))); koy(c, daire(66+48*el_, -67-n-27*el_, 7, 6), duz('ten2'))
    c.restore()
def kiyi_tepe(c, t, x=1560, y=560, k=1.):
    """hep aynı tepe, aynı çoban, aynı üç koyun"""
    koy(c, yol([(x-640*k, y+520, 1), (x-520*k, y+250), (x-330*k, y+70), (x-120*k, y-40), (x+90*k, y-60), (x+330*k, y+10), (x+520*k, y+60), (x+560*k, y+520, 1)]), boya('iri', ('fistik', 'zeytin', 'kum', 'bal', 'yesil'), .8, 10, x, y), [('krem', 8), ('zeytin', 4)], ('yesil', 1.6)); zeytin(c, x+190*k, y-34, 3.*k, s=4); [koyun(c, x+q*k, y+z, 3.1*k, t, i, i == 1) for i, (q, z) in enumerate(((-190, 8), (-92, -26), (96, -28)))]; coban_(c, x+6*k, y-46, 3.5*k, t)
