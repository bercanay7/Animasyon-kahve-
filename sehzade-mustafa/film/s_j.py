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
from s_b import levha
def _sayfa(b): b.save(); b.tasi(0, 420); _masa(b); b.restore(); _masa(b); kagit(b, 900, 600, 1180, 1500, -.018, rgb('efe2c6'), altin_=False); [latin(b, 430, 1370-60*(j % 3 == 2), 640+84*j, 30, 41+j, 1.) for j in range(6)]
def satirb(t, S):
    a, k1, k2, e = s0('J03')-1., kel('J03', 'Elçinin'), kel('J03', 'Kaşıklar'), s1('J03'); b = Tuval(S); u = sm(t, k1-.4, k2+.6); b.save(); kamera(b, lerp(960, 900, u), lerp(700, 420, u), lerp(1.0, 1.34, u)); levha(b, 'sayfa', _sayfa, 2100, 1500, -90, -90, 1.4); g = ln(t, k2-.4, e+.1); uc = None
    for j in range(2): v = min(1, max(0, g*2-j)); uc = latin(b, 430, 1370-240*j, 330+92*j, 32, 61+j, v, NAR) if v > 0 else uc
    isik_(b, 900, 380, 560, rgb('ffe7b0'), .30*sm(t, k2-.5, e)); b.restore(); return b, dict(isik=lerp(300, 1300, g), doy=lerp(.10, .95, sm(t, k2-.6, e+.2)))
# ---- J04: bir dakika öncesi; kaşıklar gelmemiş
SR = 800, 1140
def salon(b, t, ac, sl):
    from s_a import duvar_
    sakla(b, 'oda', duvar_, 1.15); ic = kemer(800, 1140, 150, 760, .5); b.save(); b.kirp(ic); b.boya(ic, rgb('c98a3c'), ton=('r', 970, 560, 420, rgb('e9b45c'))); b.altin(ic, .45); q = dik(780, 690, 1160, 800); b.boya(q, rgb('a8683a')); b.kontur(q, 4); yield
    perde(b, 790, 1150, 140, 742, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')), sl, ac, 7, t); b.restore(); b.kontur(ic, 5*_L(b), en=70); kafes_isik(b, 420, 120, 620, 560, .55, .30); yield
def girdi(t, S):
    a, e = s0('J04')-2.2, s0('J05')-.5; op = s0('J04')-.35; b = Tuval(S); u = sm(t, op, op+1.1); gr = sm(t, op+.7, op+2.2); q = max(0, t-op-1.1); b.save(); kamera(b, lerp(960, 965, gr), lerp(540, 520, gr), lerp(1.0, 1.18, sm(t, a, e+.5))); G = salon(b, t, .92*u, .10+.8*u*math.exp(-q*.5)); next(G)
    if u > .15: b.kat(sm(u, .15, .5)); s = lerp(.38, .46, gr); kisi(b, lerp(1016, 1010, gr), lerp(740, 765, gr)-1110*s*.985+3*abs(math.sin(t*7))*(0 < gr < 1), s, -1, 'musc', dict(bak=(.5, -.35), gul=.25, goz=1.05*goz_kirp(t, 9)), alt='ayak', yur=1. if 0 < gr < 1 else 0., faz=t*7, golge=None); b.restore()
    next(G); d = sm(t, op+.5, op+1.3)
    kisi(b, 400, 410+nef(t), .92, 1, 'baba', dict(bak=(lerp(.5, .9, d), lerp(.5, -.05, d)), gul=.1+.5*d, kas=.5*d, goz=lerp(1, 1.1, d)*goz_kirp(t, 2)), egil=-.2*d, sag=dict(b=(110, 500), a=.1), golge=(46, 26, .42, 24)); kisi(b, 1540, 425+nef(t, 1), .88, -1, 'ibr', dict(bak=(lerp(.4, .8, d), lerp(.5, .0, d)), gul=.3, goz=goz_kirp(t, 5)), sag=dict(b=(110, 500), a=.1), golge=(-46, 26, .42, 24)); sini(b, 960, 985, 800, 120); b.restore(); return b, dict(isik=lerp(500, 1000, u), doy=1.)
# ---- J05: çocuğun boyundan: bir dağ doğrulur
def _duvarj(b): d = dik(-200, -900, W+200, 1300); b.boya(d, rgb('dfe4e0')); b.desen(d, altigen(GOK, rgb('eef0ea'), LAL), 40, -60, 1.9); b.yika(d, SEPYA, .26); b.yika(daire(960, 500, 1000, 800), AK, .10, 120)
def kalkti(t, S):
    a = s0('J05')-.5; k = kel('J05', 'ayağa')-.5; e = s1('J05'); b = Tuval(S); r = ln(t, k, k+3.4); rr = r*r*(3-2*r); yu = sm(t, e+3.2, e+7.6); bu = sm(t, e+4.4, e+7.4); til = rr*300
    b.save(); kamera(b, 960, 540, 1.0+.05*rr); levhaj(b, til); s = lerp(1.14, 1.34, rr); on = .55*sal(t, k-.3, k+1.2); y = lerp(585, 318, rr)+46*bu; hx = 1130
    b.yika(egri([(hx-420, 1200), (hx-330, y+200), (hx, y-60), (hx+360, y+200), (hx+460, 1200)]), rgb('3a2430'), .30, 60)
    el1 = sm(t, e+1.6, e+3.4); sar = sm(t, e+6.6, e+8.6); yk_ = sm(t, k+1, e+2); eg = 1.1*on*(1-rr)+.25*rr+1.5*bu
    kisi(b, hx, y+nef(t)*1.5, s, -1, 'baba', dict(bak=(lerp(.5, 1.0, rr), lerp(-.1, .95, rr)), gul=lerp(lerp(.3, 1.15, yk_), 1.5, bu), huz=.55*yk_, kas=.35*(1-rr)+.15*bu, goz=lerp(lerp(1.05, .85, rr), .70, bu)*goz_kirp(t, 2, 4.6)), egil=eg, sag=None, sol=dict(b=(lerp(210, 235, el1), lerp(510, 520+10*bu, el1)), a=.15, p='ver' if el1 > .4 else 'dur'), alt='ayak', golge=None)
    def kolc():                                                                            # yakın kol: otururken minderin arkasında, sonra çocuğun sırtında
        b.save(); b.tasi(hx, y+nef(t)*1.5); b.olc(-s, s); b.tasi(0, -22); O = (-134, 244); BX = lerp(lerp(lerp(70, 110, on), 215, el1), 262, sar); BY = lerp(lerp(500, 455, el1), 372+3*math.sin(t*1.5), sar); D_ = dirsek(O, (BX, BY), 195, 185, 1); B_, ta = yen(b, O, D_, (BX, BY), 128, 66, LAL, DB(), .95, tohum=7, kol_agzi=rgb('d8c49a')); el(b, B_[0]-10*math.cos(ta), B_[1]-10*math.sin(ta), lerp(lerp(.2, .30, el1), .42, sar), 1.02, 'dur' if el1 < .1 or sar > .35 else 'ver', 1, KISI['baba']['ten'], KISI['baba']['golge']); b.restore()
    if el1 <= 0: kolc()
    mn = dik(-200, lerp(905, 1290, rr), W+200, 1700); b.boya(mn, NAR); b.desen(mn, saz(rgb('d9a25a'), LACIVERT), 0, lerp(905, 1290, rr), 1.7); b.kontur(mn, 6, en=90)     # minder
    cs = lerp(1.10, .76, yu); cx, cy = lerp(520, 800, yu), lerp(720, 690, yu)+5*abs(math.sin(t*5.5))*(0 < yu < 1)+nef(t, 2); b.save(); b.tasi(cx, cy); b.olc(cs); b.save(); b.tasi(0, 118); b.olc(.66); b.tasi(0, -160); sirt(b, 0, 0, 1., alt='ayak', faz=t*5.5, yur=.9*(0 < yu < 1), bas_yok=True, kol=(lerp(196, 268, bu), lerp(606, 420, bu), 'uzat' if bu > .3 else 'tut', lerp(1.5, -.1, bu)) if bu > 0 else None); b.restore(); sirt_bas(b, -.5-.9*rr+.3*yu); b.restore()
    if el1 > 0: kolc()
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
    a, e = s0('K01')-2.2, SONU; b = Tuval(S); b.boya(tum(), MUREKKEP); yu = sm(t, a+1.6, s1('K01')+1.2); z = lerp(.58, 1.0, yu); b.save(); kamera(b, 960, 1010, z, 960, 1010); ac = .62*sm(t, a+.6, a+3.); so = .5+.5*math.sin(t*.7); oda_ = dik(-40, -60, W+40, 940)
    b.save(); b.kirp(oda_); b.boya(oda_, rgb('dfe4e0')); b.desen(oda_, altigen(GOK, rgb('eef0ea'), LAL), 40, -60, 1.35); b.yika(oda_, rgb('d9a25a'), .22); isik_(b, 960, 380, 760, rgb('fff3cf'), .80+.08*so); mn = dik(560, 690, 1360, 830, 46); b.yika(dik(560, 700, 1380, 850), MUREKKEP, .30, 24); b.boya(mn, NAR); b.desen(mn, saz(rgb('d9a25a'), LACIVERT), 560, 690, 1.1); b.kontur(mn, 5, en=90); zm = dik(-40, 812, W+40, 960); b.boya(zm, rgb('d9a25a')); b.desen(zm, saz(rgb('a8683a'), rgb('b87a44')), 0, 812, 1.0, a=.5); b.kontur(dik(-60, 810, W+60, 990), 4, en=90); isik_(b, 960, 850, 560, rgb('fff3cf'), .45); b.restore()     # o oda: minder boş, yer hazır
    perdeg(b, 3, ac, t, .20+.12*math.sin(t*.43)+.35*math.exp(-max(0, t-a-3)*.5)*sm(t, a+.6, a+2)); b.boya(dik(-900, 930, W+900, H+900), NAR); hx = 330*ac/.62; b.yika(egri([(960-hx, 934, 's'), (960+hx, 934, 's'), (960+hx*2.1, 1330, 's'), (960-hx*2.1, 1330, 's')]), rgb('ffd98a'), .40+.05*so, 14); b.kontur(dik(-62, -66, W+62, 932), 9, en=80)
    for x, y, r in ((700, 1006, .10), (930, 1040, -.04), (1160, 1004, .06)): b.yika(firca([(x-60, y+12), (x+150, y+22)], 20, uc=(.5, .3)), SEPYA, .5, 7); kasik(b, x, y, r, 1.0)
    for i, (x, y, d, bo, al) in enumerate(_yapraklar(t, a)):
        if y > 955: b.yika(daire(x+3, y+6, 12*bo, 4*bo), SEPYA, .35*al, 3)
        b.save(); b.tasi(x, y); b.don(d); b.olc(bo, bo*(.55+.35*math.sin(d*1.7)**2)); q = egri([(-13, 0, 's'), (-4, -9), (9, -7), (14, 0, 's'), (9, 7), (-4, 9)]); b.boya(q, kar(rgb('f3b3b8'), rgb('fbe1dd'), (i % 4)/4), al); b.tel(q, rgb('a85a62'), 1.8, .7*al); b.restore()
    b.restore(); return b, dict(isik=lerp(400, 1100, ac/.62), doy=1.)
k_ = kel
PLAN = [('bosperde', s0('J01')-1., bosperde, dict(sure=1.2, erit=1, x=960, y=540)), ('satirb', s0('J03')-.9, satirb, dict(sure=1.2, x=960, y=900)), ('girdi', s0('J04')-2.2, girdi, dict(sure=1.6, x=900, y=380)), ('kalkti', s0('J05')-.5, kalkti, None), ('acikperde', s0('K01')-2.2, acikperde, dict(sure=1.2, erit=1, x=960, y=540))]
