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
        P = yay(cx, cy, r*k, a0, a0+a*v, titre=1.3, s=i*2.1, n=max(4, int(a*v/7)+2)); c.drawPath(serit(P, (w*.4, w*.62, w*.5, w*.66, w*.34), max(16, len(P)*5)), duz(renk)); uc = P[-1]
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
def _yazan_el(c, P, Q, ten, kalem_):
    """kalemi başparmakla işaret parmağı arasında tutan el; P: tuttuğu yer, Q: bilek"""
    dx, dy = Q[0]-P[0], Q[1]-P[1]; k = math.hypot(dx, dy)/100; ko = kar(ten, 'asi', .55); ac = kar(ten, 'krem', .4); c.save(); c.translate(*P); c.rotate(math.degrees(math.atan2(dy, dx))); c.scale(k, k); B = [(ac, 3.2), (ten, 1.4)]; K = (ko, 1.7)
    koy(c, serit([(58, 6), (26, 20), (1, 8)], (12, 10.5, 6), 16), duz(ten), B, K); koy(c, daire(56, 30, 16, 11.5), duz(kar(ten, 'asi', .12)), B, K); koy(c, daire(39, 25, 15.5, 11.5), duz(kar(ten, 'asi', .06)), B, K)
    koy(c, yol([(34, -14), (50, -34), (80, -31), (118, -21), (118, 21), (84, 27), (58, 30), (40, 18)]), duz(ten), B, K); c.restore(); kalem_(); c.save(); c.translate(*P); c.rotate(math.degrees(math.atan2(dy, dx))); c.scale(k, k)
    koy(c, serit([(66, -22), (26, -29), (-5, -4)], (13, 12, 6.5), 18), duz(ten), B, K); ince(c, [(25, -38), (31, -30), (30, -20)], ko, (.4, 1.4, .4)); c.drawPath(daire(64, -20, 13, 12), duz(ten))
    koy(c, serit([(84, 9), (46, 7), (5, 4)], (14.5, 12, 7.5), 18), duz(ten), B, K); c.drawPath(daire(84, 6, 15, 14), duz(ten)); koy(c, daire(8, 1.6, 6.4, 4), duz(kar(ten, 'krem', .55)), (), (ko, .8)); c.restore()
def kalem(c, x, y, a=-38, k=1., kim='platon', t=0., omuz=None, er=False):
    """ucu (x,y)'de kamış kalem ve onu tutan el; kol sağ üstten gelir"""
    r = math.radians(a); r3 = math.radians(a-3); C, S_ = math.cos(r), math.sin(r); ux, uy = x+150*k*C, y+150*k*S_
    def ciz_():
        c.drawPath(serit([(x, y), (x+20*k*C, y+20*k*S_), (x+300*k*math.cos(r3), y+300*k*math.sin(r3))], (1.2*k, 8*k, 7*k), 20), duz('bal')); ince(c, [(x+24*k*C, y+24*k*S_), (x+290*k*math.cos(r3), y+290*k*math.sin(r3))], 'toprak', (.8, 2, .8)); c.drawPath(serit([(x, y), (x+26*k*C, y+26*k*S_)], (1.*k, 6*k), 8), duz('is_'))
    o = omuz or (max(2140, x+760*k), max(y+330*k, 620)); W_ = (ux+62*k, uy+74*k); _yazan_el(c, (x+84*k*C, y+84*k*S_), (W_[0]-4*k, W_[1]-4*k), KIM[kim]['ten'], ciz_)
    c.save(); c.translate(ux, uy); c.scale(2.3*k, 2.3*k); kol(c, kim, ((o[0]-ux)/2.3/k, (o[1]-uy)/2.3/k), (62/2.3, 74/2.3), -1, L=(250, 230), w=(46, 36, 21), elsiz=True, er=er); c.restore()
def kivrik(c, x, y, h, yon=1, t=0., s=0, n=4, pal=None, kenar=('krem', 'acik'), a=1., en=1., kal=1., kopuk=1.):
    """kıvrılıp devrilen dalga; ucu (x,y) tarafında, yüksekliği h. yon=1: sola bakar"""
    if h < 6: return
    P0 = [(.98, .06), (.90, -.36), (.70, -.84), (.40, -1.0), (.13, -.90), (.0, -.64), (.045, -.45)]; w0 = (.22, .23, .17, .108, .066, .030, .003); pal = pal or (DENIZ, ('turkuaz', 'mavi', 'acik', 'lacivert', 'yesim')); so = .02*math.sin(t*1.7+s)
    for i in range(n):
        q = 1-i*.13; P = [(x+yon*h*en*(px*(1-.10*i)+.17*i+so*py), y+h*py*q) for px, py in P0]; c.drawPath(serit(P, [g*h*q*(1+(kal-1)*(j < 3))*((0, .55, 1.05, 1.2, 1.1, 1, 1)[j] if i else 1) for j, g in enumerate(w0)], 50), boya('dalga', pal[i % len(pal)], max(.45, .9*h/700), -40*yon, t*60, i*90+s*37)); c.drawPath(serit([(X-yon*.006*h, Y-.006*h) for X, Y in P], [z*max(.5, h/600)*q for z in (3, 5, 6, 7, 6, 5, 1)], 50), duz(kenar[i % 2], a))
    for i in range(7): f = t*2.6+i*1.9+s; q = (f*.35) % 1; koy(c, daire(x+yon*h*(.02+.05*math.sin(i*2.2))-yon*q*.14*h, y-h*(.52-.10*i/7)+q*q*.34*h, (.017+.010*(i % 3))*h*kopuk*(1-q*.6)), duz(kenar[0], min(1, 3*(1-q))))
# ---- yazı şeridi, tomar
def tomar(c, x, y, w, h, u, dolu=0., t=0., s=0):
    """aşağı açılan papirüs; dolu=0 boş"""
    hh = 26+h*cik(u); koy(c, yol([(x-w/2, y, 1), (x+w/2, y, 1), (x+w/2, y+hh, 1), (x-w/2, y+hh, 1)]), boya('kumas', ('krem', 'su', 'kum', 'krem', 'su'), .8, 0, x, y, goz=0), [('kum', 5), ('krem', 2)], ('bal', 2))
    for i in range(int(dolu*(h//30))): X = x-w/2+20; ince(c, [(X, y+44+i*30), (X+(w-40)*.5, y+41+i*30+3*math.sin(i)), (X+(w-40)*(.8+.2*math.sin(i*3.1)), y+44+i*30)], 'civit', (1, 2, 1.2, 1))
    for yy, r in ((y, 15), (y+hh, 19)): koy(c, dik(x-w/2-14, yy-r, w+28, 2*r, r), boya('kumas', ('kum', 'bal', 'krem', 'toprak', 'kum'), .5, 90, x, yy, goz=0), [('krem', 5), ('bal', 2)], ('toprak', 2)); [koy(c, daire(x+q*(w/2+20), yy, r*.62), duz('toprak'), [('bal', 3)], ('is_', 1)) for q in (-1, 1)]
def coban_(c, x, y, k, t, renk='toprak', ters=False):
    """aynı çoban: geniş kenarlı hasır şapka, diz boyu tunik, düz değnek. (Külah ile kıvrık asa piskopos okunuyordu.)"""
    n = .35*math.sin(t*1.2); yer(c, x, y, k, 0, ters); [(ciz(c, cizgi([(q, -14), (q+z*.8, -6), (q+z*.3, 0)]), 'ten2', 3.), ciz(c, cizgi([(q+z*.3, 0), (q-3, .3)]), 'toprak', 2.2)) for q, z in ((-2.7, -1), (2.9, 1))]; ciz(c, cizgi([(-13.5, .5), (-12.6, -24)]), 'toprak', 1.5)
    koy(c, yol([(-1, -29.4-n), (-6, -26-n), (-7.6, -18), (-8.6, -10.5, 1), (8.8, -10.5, 1), (7.8, -18), (6, -26-n), (2, -29.4-n)]), boya('kumas', ('bal', 'kum', 'krem', 'kiremit', 'bal'), .12, 0, 0, 0, goz=0), [('kum', 1.4), ('krem', .6)], ('toprak', .5)); ciz(c, cizgi([(-7.9, -18.4), (0, -17.4), (8, -18.4)]), 'asi', 1.2)
    c.save(); c.translate(-.3, -35.6-n); c.scale(.112, .112); c.rotate(2*math.sin(t*.7), 0, 40); bogaz(c, 'coban'); bas(c, 'coban', goz_=1.); c.restore(); koy(c, yol([(-1, -28.6-n), (-6, -26.4-n), (-2, -25.2-n), (4, -25.4-n), (6.4, -26.6-n), (3, -28.6-n)]), duz('kum'), [('krem', .5)]); c.drawPath(serit([(-4.6, -25.6-n), (-8.6, -21), (-12.4, -19.4)], (1.9, 1.5, 1.2), 10), duz('ten2')); koy(c, daire(-12.6, -19.3, 1.7), duz('ten2')); c.restore()
for i_, (sc_, sb_) in enumerate(((('is_', 'is_', 'toprak', 'kalay', 'is_'), .7), (('kalay', 'toprak', 'gumus', 'krem', 'is_'), 1.05), (('toprak', 'asi', 'bal', 'kum', 'toprak'), .8), (('is_', 'toprak', 'kalay', 'gumus', 'is_'), .45), (('kum', 'toprak', 'krem', 'bal', 'gumus'), 1.1))): KIM[f'mk{i_}'] = dict(KIM['kral'], tac=False, sac=sc_, sakal=sb_, ten=('ten', 'ten2', 'ten', 'ten', 'ten2')[i_], yas=(.2, .9, .4, .2, 1.)[i_])
def oturan(c, x, y, k, renk, isikr, yon=1, altin=0., t=0., s=0, tac=0., el_=0.):
    """yerde bağdaş kurmuş kral; ortaya bakan yanı közle aydınlanır. Her birinin yüzü ve oturuşu ayrı."""
    n = 1.1*math.sin(t*.9+s); yer(c, x, y, k, 0, yon < 0); r2 = kar(renk, 'altin', altin); kim = f'mk{s % 5}'; ten = kar(KIM[kim]['ten'], isikr, .16); g_ = altin >= .5; kz = kar(r2, 'mavi' if not g_ else 'isik', .35); ko = kar(r2, 'gece' if not g_ else 'toprak', .55); ku = lambda a_=0: duz(r2) if not g_ else boya('kumlu', ALTIN, .4, a_)
    c.save(); c.translate(0, -114-n); c.scale(-.40, .40); bogaz(c, kim); c.restore()
    D = 8*(s % 3); koy(c, yol([(-52, 4), (-58, -14), (-36, -28), (10, -30), (60, -20), (84, -8), (88, 4), (30, 8)]), ku(20), [(kz, 4), (r2, 2.4)], ('gece' if not g_ else 'tunc', 1.4)); koy(c, daire(92, 1, 11, 5.5), duz(kar(ten, 'is_', .62)), (), ('is_', 1))
    koy(c, yol([(-33, -20), (-43, -56-n), (-37, -80-n), (-17, -92-n), (10, -93-n), (31, -84-n), (40, -60-n), (36, -22), (4, -12)]), ku(80), [(kz, 4.5), (r2, 2.8)], ('gece' if not g_ else 'tunc', 1.5)); [ince(c, [(-22+i*13, -84-n), (-28+i*15, -50), (-24+i*14, -18)], ko, (.3, 1.7, .5)) for i in range(4)]
    koy(c, yol([(-20, 4), (-18, -22), (16, -44), (44, -64-D), (58, -66-D), (67, -56-D), (68, -30), (74, 0), (66, 6), (46, 6), (40, -20), (20, -8), (4, 6)]), ku(50), [(kz, 4.5), (r2, 2.8)], ('gece' if not g_ else 'tunc', 1.5)); [ince(c, [(52-i*13, -60-D+i*11), (40-i*14, -34+i*6), (52-i*20, 2)], ko, (.3, 1.8, .5)) for i in range(3)]; koy(c, daire(72, 3, 12, 5.5), duz(kar(ten, 'is_', .62)), (), ('is_', 1))
    c.drawPath(serit([(12, -92-n), (32, -83-n), (40, -66)], (1, 4.4, 1), 18), duz(isikr, .8)); c.drawPath(serit([(58, -65-D), (67, -55-D), (68, -28), (73, -2)], (.4, 2., 1.8, .4), 14), duz(isikr, .55)); ciz(c, cizgi([(-12, -92-n), (0, -86-n), (10, -92-n)]), 'altin', 3)
    c.save(); c.translate(0, -114-n); c.scale(-.40, .40); c.rotate(3*math.sin(t*.6+s*1.7)-3, 10, 60); bas(c, kim, goz_=1.)
    if tac > 0: koy(c, yol([(-39, -34, 1), (-41, -34-26*tac, 1), (-26, -36-16*tac), (-14, -38-40*tac, 1), (0, -38-22*tac), (16, -38-42*tac, 1), (28, -36-22*tac), (46, -30-34*tac, 1), (44, -24, 1), (6, -40)]), boya('kumlu', ALTIN, .3), [('isik', 3), ('altin', 1.6)], ('tunc', 1.4))
    c.restore(); p = 2 if s == 0 else s % 4; e = el_; K_ = lambda P, G: koy(c, serit(P, G, 14), ku(50), [(kz, 2)], ('gece' if not g_ else 'tunc', 1.1)); A_ = lambda P, d=0: el(c, P[-1][0], P[-1][1], math.degrees(math.atan2(P[-1][1]-P[-2][1], P[-1][0]-P[-2][0]))+180+d, ten, 'koy', .40)                 # duruşlar: eller dizde / kollar kavuşuk / el göğüste / el yerde; altın gelince her biri ayrı davranır
    def kol_(P, G, d=0): A_(P, d); K_(P, G)
    if p == 0: X, Y = 56+22*e, -66-D+6*e; kol_([(24, -78-n), (38, -60), (X-8, Y)], (10, 8.6, 6), 20)
    elif p == 1: e > 0 and koy(c, daire(22, -44, 13*e, 9*e), boya('kumlu', ALTIN, .3), [('isik', 2)], ('tunc', 1)); kol_([(-22, -74-n), (-14, -48), (18, -50)], (9, 8.4, 6.4)); kol_([(27, -76-n), (40, -50), (6, -45)], (10, 9, 7))
    elif p == 2: kol_([(27, -76-n), (44, -56), (17, -63-n)], (10, 8.6, 6), 10)
    else: X, Y = -46+62*e, 0-54*e; kol_([(-26, -78-n), (-52+80*e, -40-10*e), (X-3, Y-8)], (10, 8.6, 6))
    c.restore()
def kiyi_tepe(c, t, x=1560, y=560, k=1.):
    """hep aynı tepe, aynı çoban, aynı üç koyun"""
    koy(c, yol([(x-640*k, y+520, 1), (x-520*k, y+250), (x-330*k, y+70), (x-120*k, y-40), (x+90*k, y-60), (x+330*k, y+10), (x+520*k, y+60), (x+560*k, y+520, 1)]), boya('iri', ('fistik', 'zeytin', 'kum', 'bal', 'yesil'), .8, 10, x, y), [('krem', 8), ('zeytin', 4)], ('yesil', 1.6)); zeytin(c, x+190*k, y-34, 3.*k, s=4); [koyun(c, x+q*k, y+z, 3.1*k, t, i, i == 1) for i, (q, z) in enumerate(((-190, 8), (-92, -26), (96, -28)))]; coban_(c, x+6*k, y-46, 3.5*k, t)
