"""J: Kapı. K: Kurye. Akan mürekkep geri döner; filmin başından bir dakika önce."""
from ortak import *
from s_a import zemin, PRC, latin, ok_, yatay, perde_sal, _masa, KISI, GIY, DB
from s_g import perdeg, PRG
from kisi import dirsek
# ---- J01-J02: kapalı perde, önünde kimse yok
def bosperde(t, S):
    a, e = s0('J01')-1., s0('J03')-.9; h2 = kel('J01', 'Dostları'); b = Tuval(S); b.boya(tum(), MUREKKEP); z = lerp(.58, .98, sm(t, s0('J02')-.5, e)); b.save(); kamera(b, 960, 1010, z, 960, 1010); perdeg(b, 3, 0, t, .05+.03*math.sin(t*.7)); b.boya(dik(-900, 930, W+900, H+900), NAR); b.kontur(dik(-62, -66, W+62, 932), 9, en=80); b.save(); b.tasi(1380, 985); b.don(-1.07); ok_(b, 0, 0, 1.5, kagit_=1.); b.restore(); b.restore()
    v = sm(t, s0('J01')-.5, s0('J01')+.4)*(1-sm(t, s1('J01')+.5, s1('J01')+2.)); w = sm(t, h2-.5, h2+.3)*(1-sm(t, s1('J01')+.7, s1('J01')+2.2))
    if v > 0: yatay(b, lerp(-340, 560, v), 700+120*(1-v)+5*math.sin(t*1.3), 1.75, 1, MOR, karanfil(HARDAL, CAGLA), KUM, KISI['annei']['ten'], 'dur', a=.25)
    if w > 0: [yatay(b, lerp(2260, x, w), y+60*(1-w)+5*math.sin(t*1.5+y), 1.7, -1, c, None, KUM, KISI['asker']['ten'], 'dur', a=.22, tohum=j) for j, (x, y, c) in enumerate(((1420, 640, rgb('6d7f8f')), (1480, 840, rgb('6b7a52'))))]
    return b, dict(isik=960, doy=.07)
# ---- J03: raporun başındaki satır
from s_b import levha, kivil, zarf
def _sayfa(b): b.save(); b.tasi(0, 420); _masa(b); b.restore(); _masa(b); kagit(b, 900, 600, 1180, 1500, -.018, rgb('efe2c6'), altin_=False); [latin(b, 430, 1370-60*(j % 3 == 2), 640+84*j, 30, 41+j, 1.) for j in range(6)]
def satirb(t, S):
    a, k1, k2, e = s0('J03')-1., kel('J03', 'Elçinin'), kel('J03', 'Kaşıklar'), s1('J03'); b = Tuval(S); u = sm(t, k1-.4, k2+.6); b.save(); kamera(b, lerp(960, 900, u), lerp(700, 420, u), lerp(1.0, 1.34, u)); levha(b, 'sayfa', _sayfa, 2100, 1500, -90, -90, 1.4); g = ln(t, k2-.4, e+.1); uc = None
    for j in range(2): v = min(1, max(0, g*2-j)); uc = latin(b, 430, 1370-240*j, 330+92*j, 32, 61+j, v, NAR) if v > 0 else uc
    isik_(b, 900, 380, 560, rgb('ffe7b0'), .30*sm(t, k2-.5, e)); b.restore(); return b, dict(isik=lerp(300, 1300, g), doy=lerp(.10, .95, sm(t, k2-.6, e+.2)))
# ---- J04: bir dakika öncesi; kaşıklar gelmemiş
SR = 800, 1140
def salon(b, t, ac, sl):
    from s_a import duvar_
    sakla(b, 'oda', duvar_, 1.15); ic = kemer(800, 1140, 150, 760, .5); b.save(); b.kirp(ic); b.boya(ic, rgb('e0a552'), ton=('r', 985, 470, 400, rgb('ffe9b4'))); isik_(b, 985, 470, 330, rgb('fff6d8'), .55); q = dik(780, 690, 1160, 800); b.boya(q, rgb('a8683a')); b.kontur(q, 4); yield
    perde(b, 790, 1150, 140, 742, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')), sl, ac, 7, t); b.restore(); b.kontur(ic, 5*_L(b), en=70); kafes_isik(b, 420, 120, 620, 560, .55, .30); yield
def girdi(t, S):
    a, e = s0('J04')-2.2, s0('J05')-.5; op = s0('J04')-.35; b = Tuval(S); u = sm(t, op, op+1.1); gr = sm(t, op+.7, op+2.2); q = max(0, t-op-1.1); b.save(); kamera(b, lerp(960, 965, gr), lerp(540, 520, gr), lerp(1.0, 1.18, sm(t, a, e+.5))); G = salon(b, t, .92*u, .10+.8*u*math.exp(-q*.5)); next(G)
    if u > .15: b.kat(sm(u, .15, .5)); s = lerp(.38, .46, gr); kisi(b, lerp(1016, 1010, gr), lerp(740, 765, gr)-1110*s*.985+3*abs(math.sin(t*7))*(0 < gr < 1), s, -1, 'musc', dict(bak=(.5, -.35), gul=.25, goz=1.05*goz_kirp(t, 9)), alt='ayak', yur=1. if 0 < gr < 1 else 0., faz=t*7, golge=None); b.restore()
    next(G); d = sm(t, op+.5, op+1.3)
    kisi(b, 400, 410+nef(t), .92, 1, 'baba', dict(bak=(lerp(.5, .9, d), lerp(.5, -.05, d)), gul=.1+.5*d, kas=.5*d, goz=lerp(1, 1.1, d)*goz_kirp(t, 2)), egil=-.2*d, sag=dict(b=(110, 500), a=.1), golge=(46, 26, .42, 24)); kisi(b, 1540, 425+nef(t, 1), .88, -1, 'ibr', dict(bak=(lerp(.4, .8, d), lerp(.5, .0, d)), gul=.3, goz=goz_kirp(t, 5)), sag=dict(b=(110, 500), a=.1), golge=(-46, 26, .42, 24)); sini(b, 960, 985, 800, 120); b.restore(); return b, dict(isik=lerp(500, 1000, u), doy=1.)
# ---- J05: çocuğun boyundan: bir dağ doğrulur
def _duvarj(b): d = dik(-200, -900, W+200, 1300); b.boya(d, rgb('dfe4e0')); b.desen(d, altigen(GOK, rgb('eef0ea'), LAL), 40, -60, 1.9); b.yika(d, SEPYA, .26); b.yika(daire(960, 500, 1000, 800), AK, .10, 120)
def kalkti(t, S):
    """Babası ayağa kalkar, kollarını açar; çocuk koşar. Sarılma: baba eğilir, yanağı sarığa değer, iki kol sırtta kapanır."""
    a = s0('J05')-.5; k = kel('J05', 'ayağa')-.5; e = s1('J05'); b = Tuval(S); r = ln(t, k, k+3.4); rr = r*r*(3-2*r); yu = sm(t, e+1.5, e+3.9); bu = sm(t, e+2.7, e+4.9); til = rr*300; ss = 1.5*math.sin(t*1.5)
    b.save(); ya = sm(t, e+2.9, e+10.5); kamera(b, lerp(960, 975, ya), lerp(540, 640, ya), 1.0+.05*rr+.25*ya); levhaj(b, til); s = lerp(1.14, 1.34, rr); on = .55*sal(t, k-.3, k+1.2); y = lerp(585, 318, rr)+118*bu; hx = lerp(1130, 1062, bu)
    b.yika(egri([(hx-420, 1200), (hx-330, y+200), (hx, y-60), (hx+360, y+200), (hx+460, 1200)]), rgb('3a2430'), .30, 60)
    el1 = sm(t, e+.7, e+2.0); sar = sm(t, e+3.5, e+5.0); yk_ = sm(t, k+1, e+2); eg = 1.1*on*(1-rr)+.25*rr+2.3*bu
    cs = lerp(1.10, .78, yu); cx, cy = lerp(520, 850, yu), lerp(720, 648, yu)+5*abs(math.sin(t*5.5))*(0 < yu < 1)+nef(t, 2)
    sag_, sol_ = KISI['baba']['ten'], KISI['baba']['golge']; yo = y+nef(t)*1.5; son_ = lambda q: (q[0], q[1])
    Lx, Ly = lerp(hx-235*s, cx-172, sar), lerp(yo+498*s, cy+268, sar)                       # uzak kolun bileği: açıkken solda; sarılınca çocuğun solunda dirsek olur
    kisi(b, hx, yo, s, -1, 'baba', dict(bak=(lerp(.5, 1.0, rr), lerp(-.1, .95, rr)), gul=lerp(lerp(.3, 1.15, yk_), 1.6, bu), huz=lerp(.55*yk_, 1.3, bu), kas=.35*(1-rr)+.15*bu, goz=lerp(lerp(1.05, .85, rr), .06, sm(t, e+4.4, e+5.6))*goz_kirp(t, 2, 4.6)), egil=eg, sag=None, sol=dict(b=((hx-Lx)/s, (Ly-yo)/s+22), a=lerp(.15, .5, sar), p='ver' if el1 > .4 else 'dur') if sar < .52 else None, alt='ayak', golge=None)
    def kolc():                                                                            # yakın kol: otururken minderin arkasında, sonra çocuğun sırtında
        O = (hx+134*s, yo+(244-22)*s); q0 = (hx-lerp(lerp(70, 110, on), 215, el1)*s, yo+(lerp(500, 455, el1)-22)*s); B = (lerp(q0[0], cx+28, sar), lerp(q0[1], cy+176+ss, sar)); D_ = dirsek(O, B, 195*s, 185*s, -1); B_, ta = yen(b, O, D_, B, 128*s, 66*s, LAL, DB(), .95*s, tohum=7, kol_agzi=rgb('d8c49a')); aci = lerp(lerp(math.pi-.2, math.pi-.30, el1), math.pi+.10, sar); el(b, B_[0]-10*s*math.cos(ta), B_[1]-10*s*math.sin(ta), aci, 1.02*s, 'dur' if el1 < .1 or sar > .35 else 'ver', -1, sag_, sol_)
    def kolu_():                                                                           # uzak kol: çocuğun solundan dolanıp sırtına gelen ön kol
        v = sm(sar, .52, 1.)
        if v <= 0: return
        D_ = (cx-150, cy+276); u_ = (lerp(cx-120, cx-50, v), lerp(cy+290, cy+262-ss, v)); Q = ornek([D_, (D_[0]*.5+u_[0]*.5, D_[1]+lerp(0, 10, v)), u_], 24); b.save(); b.kat(sm(v, 0., .22)); p = serit(Q, np.linspace(96*s*.86, 66*s*.9, 24)); q = daire(D_[0]+6, D_[1], 44*s*.86, 50*s*.86); p = skia.Op(p, q, skia.kUnion_PathOp) or p; kumas(b, p, LAL, DB(), .95*s, kay=D_); kivrim(b, [(D_[0]+10, D_[1]-34), (D_[0]+22, D_[1]), (D_[0]+14, D_[1]+30)], 3.2, a=.7); kq = serit(Q[20:], np.full(4, 66*s*.94)); b.boya(kq, rgb('d8c49a')); b.kontur(kq, 3.4, en=20); el(b, u_[0]-8, u_[1], -.06, 1.0*s, 'dur', 1, sag_, sol_); b.restore()
    if el1 <= 0: kolc()
    if sar >= .52: O_ = (hx-112*s, yo+226*s); D_ = (cx-150, cy+276); p = serit(ornek([O_, (lerp(O_[0], D_[0], .6)-26, lerp(O_[1], D_[1], .45)), D_], 24), np.linspace(124*s, 92*s, 24)); kumas(b, p, LAL, DB(), .95*s, kay=O_)      # üst kol çocuğun arkasından geçer
    mn = dik(-200, lerp(905, 1290, rr), W+200, 1700); b.boya(mn, NAR); b.desen(mn, saz(rgb('d9a25a'), LACIVERT), 0, lerp(905, 1290, rr), 1.7); b.kontur(mn, 6, en=90)     # minder
    b.save(); b.tasi(cx, cy); b.olc(cs); b.tasi(0, 118); b.olc(.66); b.tasi(0, -160); sirt(b, 0, 0, 1., alt='ayak', faz=t*5.5, yur=.9*(0 < yu < 1), bas_yok=True); b.restore()
    if sar > 0: kolu_(); kolc()
    b.save(); b.tasi(cx, cy); b.olc(cs); sirt_bas(b, -.5-.9*rr+.3*yu+2.2*bu); b.restore()
    if el1 > 0 and sar <= 0: kolc()
    b.restore(); return b, dict(isik=lerp(700, 1150, rr), doy=1.)
def levhaj(b, til): b.save(); b.tasi(0, til); sakla(b, 'duvarj', _duvarj, 1.05) if til < 60 and 0 else _duvarj(b); b.restore()
# ---- K: açık perde
def _yapraklar(t, a):
    """Perdenin ardından içeri süzülen çiçek yaprakları: (x, y, dönüş, boy, saydamlık)."""
    r = rg(907); D = []
    for i in range(16):
        t0 = a+2.2+1.35*i+r.uniform(-.4, .4); x0, x1, yy, sr, f, b_ = r.uniform(760, 1160), r.uniform(330, 1590), r.uniform(965, 1062), r.uniform(6., 8.5), r.uniform(0, 6), r.uniform(1.4, 2.0); u = (t-t0)/sr
        if u <= 0: continue
        v = min(u, 1.); q = v*v*(3-2*v); sl = (1-v)**.6; D.append((lerp(x0, x1, v**1.25)+46*math.sin(v*9+f)*sl, lerp(r.uniform(180, 420), yy, q)+18*math.sin(v*13+f)*sl, f+5*v+.9*math.sin(v*8)*sl, b_*lerp(.55, 1., v), min(1, u*5)))
    return D
def acikperde(t, S):
    """Son perde bu kez açık. Soru sorulurken kamera eşiğe kadar yürür ve orada durur; içeriden çiçek yaprakları gelir."""
    a, e = s0('K01')-2.2, SONU; b = Tuval(S); b.boya(tum(), MUREKKEP); yu = sm(t, a+1.6, s1('K01')+1.2); z = lerp(.58, 1.0, yu)+.035*sm(t, s1('K01')+1, e+6); b.save(); kamera(b, 960, 1010, z, 960, 1010); ac = .62*sm(t, a+.6, a+3.); so = .5+.5*math.sin(t*.7); oda_ = dik(-40, -60, W+40, 940)
    b.save(); b.kirp(oda_); b.boya(oda_, rgb('dfe4e0')); b.desen(oda_, altigen(GOK, rgb('eef0ea'), LAL), 40, -60, 1.35); b.yika(oda_, rgb('d9a25a'), .22); isik_(b, 960, 380, 760, rgb('fff3cf'), .80+.08*so); mn = dik(560, 690, 1360, 830, 46); b.yika(dik(560, 700, 1380, 850), MUREKKEP, .30, 24); b.boya(mn, NAR); b.desen(mn, saz(rgb('d9a25a'), LACIVERT), 560, 690, 1.1); b.kontur(mn, 5, en=90); zm = dik(-40, 812, W+40, 960); b.boya(zm, rgb('d9a25a')); b.desen(zm, saz(rgb('a8683a'), rgb('b87a44')), 0, 812, 1.0, a=.5); b.kontur(dik(-60, 810, W+60, 990), 4, en=90); isik_(b, 960, 850, 560, rgb('fff3cf'), .45); b.restore()     # o oda: minder boş, yer hazır
    perdeg(b, 3, ac, t, .20+.12*math.sin(t*.43)+.35*math.exp(-max(0, t-a-3)*.5)*sm(t, a+.6, a+2)); b.boya(dik(-900, 930, W+900, H+900), NAR); hx = 330*ac/.62; b.yika(egri([(960-hx, 934, 's'), (960+hx, 934, 's'), (960+hx*2.1, 1330, 's'), (960-hx*2.1, 1330, 's')]), rgb('ffd98a'), .40+.05*so, 14); b.kontur(dik(-62, -66, W+62, 932), 9, en=80)
    for x, y, r in ((700, 1006, .10), (930, 1040, -.04), (1160, 1004, .06)): b.yika(firca([(x-60, y+12), (x+150, y+22)], 20, uc=(.5, .3)), SEPYA, .5, 7); kasik(b, x, y, r, 1.0)
    for i, (x, y, d, bo, al) in enumerate(_yapraklar(t, a)):
        if y > 955: b.yika(daire(x+3, y+6, 12*bo, 4*bo), SEPYA, .35*al, 3)
        b.save(); b.tasi(x, y); b.don(d); b.olc(bo, bo*(.55+.35*math.sin(d*1.7)**2)); q = egri([(-13, 0, 's'), (-4, -9), (9, -7), (14, 0, 's'), (9, 7), (-4, 9)]); b.boya(q, kar(rgb('f3b3b8'), rgb('fbe1dd'), (i % 4)/4), al); b.tel(q, rgb('a85a62'), 1.8, .7*al); b.restore()
    b.restore(); sn = sm(t, s0('K02')-5.0, s0('K02')-2.2); b.yika(tum(), rgb('120c16'), .97*sn) if sn > 0 else None; return b, dict(isik=lerp(400, 1100, ac/.62), doy=1.)          # film burada biter; kart karanlıktan gelir
# ---- K02: film bitti; ayrı bir kart. Mektup bu kez izleyiciden gelir
def _kart(b):
    b.boya(tum(), rgb('23263d')); d = dik(-100, -100, W+100, H+100); b.desen(d, bulut(rgb('3b4163')), 0, 0, 2.2, a=.8); b.yika(d, MUREKKEP, .25); [b.kontur(dik(34+u, 34+u, W-34-u, H-34-u, 20), 3+3*(u == 0), renk=rgb('c9a04e'), en=90) if 0 else b.altin(skia.Op(dik(30+u, 30+u, W-30-u, H-30-u, 22), dik(38+u+(2 if u == 0 else -4), 38+u+(2 if u == 0 else -4), W-38-u-(2 if u == 0 else -4), H-38-u-(2 if u == 0 else -4), 18), skia.kDifference_PathOp), .8, 4) for u in (0, 22)]
def sonkart(t, S):
    a = s0('K02')-1.5; b = Tuval(S); b.save(); kamera(b, 960, 540, 1.0+.02*ln(t, a, SONU)); sakla(b, 'kart', _kart, 1.05); isik_(b, 960, 900, 700+10*math.sin(t*1.1), rgb('ffd99a'), .26)
    for x, y, r in ((690, 930, .10), (905, 972, -.05), (1120, 928, .06)): b.yika(firca([(x-60, y+14), (x+150, y+24)], 20, uc=(.5, .3)), rgb('0c0c16'), .6, 7); kasik(b, x, y, r, 1.05)
    v = sm(t, a+.9, s0('K02')+2.2); P = [(-120, 300), (240, 470), (560, 400), (900, 560), (1240, 620), (1440, 860)]; yum = 1-sm(t, s0('K02')+2.6, s0('K02')+5.); p, u = kivil(P, max(.02, v), t*.6, 9, kal=5.5, n=170); b.hat(p, rgb('d8b262'), .75*yum); zarf(b, u[0], u[1]+10*math.sin(math.pi*v), lerp(.5, .06, sm(v, .6, 1.))+.05*math.sin(t*2.)*(1-v), 1.35); b.restore(); return b, dict(isik=960, doy=1.)
k_ = kel
PLAN = [('bosperde', s0('J01')-1., bosperde, dict(sure=1.2, erit=1, x=960, y=540)), ('satirb', s0('J03')-.9, satirb, dict(sure=1.2, x=960, y=900)), ('girdi', s0('J04')-2.2, girdi, dict(sure=1.6, x=900, y=380)), ('kalkti', s0('J05')-.5, kalkti, None), ('acikperde', s0('K01')-2.2, acikperde, dict(sure=1.2, erit=1, x=960, y=540)), ('sonkart', s0('K02')-1.9, sonkart, dict(sure=1.8, erit=1, x=960, y=540))]
