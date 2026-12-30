"""E06-E07: üç sancak kumaştan sökülür, biri kalır; akşam; tepe, devrik davul, tek ip."""
from ortak import *
import s_c, s_d, s_e1
from s_e1 import gen, atlicik, ASK
TKS = kar(YAK, SAFRAN, .4)
def T0(): return s_d.SONU()
def T_in(): return T0()+1.30                                                             # sayfadan ovaya inildi
def T_sul(): return kel('E06', 'çekildi')-.55
def T_meh(): return kel('E06', 'İsa')-.45                                                  # v6 metni: önce İsa, sonra Mehmed
def T_isa(): return kel('E06', 'Mehmed')-.15
def T_bab(): return kel('E06', 'Babaları')-.55
def T_tep(): return z_('E07')-1.25                                                         # ovadan tepeye
def T_dav(): return kel('E07', 'Nedimin')-.40
def T_ip(): return kel('E07', 'Musa')-.55
def T_sch(): return kel('E07', 'Schilt')-.35
def T_mus(): return kel('E07', 'Mustafa')-.40
# ---- ova: bütün E06 tek yer; kamera içinde gezer. Dünya x: -900..2900
SX, MHX, ISX, BX, BY = 140, 1780, 1330, 930, 900
def _o_gok(b): gok(b, 1080, -460, rgb('d4602c'), rgb('f2ad4a'), 34, None, 17, tohum=2, ton=.07); b.parca(daire(1330, 572, 128), rgb('f7cf6c'), 'bez', 3, 60, 8, kal=.6); b.dikis(daire(1330, 572, 112), rgb('fff0c0'), 14, 12, 4)
def _o_uzak(b):
    for P, c1, c2, s, n in (([(-60, 250), (500, 190), (1200, 270), (1900, 200), (2500, 260), (3260, 210)], 'c26a3c', 'a8583c', 3, 12), ([(-60, 380), (700, 340), (1500, 385), (2200, 330), (3260, 370)], 'b9632f', '8f4a34', 5, 13)): q = tepe(b, P, rgb(c1), h=5+s, kabH=16); tarla(b, q, P, s, rgb(c1), rgb(c2), n, 150, .85, .25)
    r = _r(341); mizrak(b, np.linspace(1500, 3240, 78)+r.uniform(-6, 6, 78), 372, 250, rgb('5a2c26'), 4, rgb('f0cf95'), 11, .05, (rgb('1f4a56'), rgb('24605e')))
def _o_yer(b):
    P = [(-60, 110), (700, 70), (1500, 104), (2400, 66), (3860, 110)]; q = tepe(b, P, rgb('b4703a'), h=18, kabH=30); tarla(b, q, P, 81, rgb('c48a44'), rgb('96603a'), 20, 170, .9, .25); r = _r(342)
    [(b.save(), b.tasi(*p), b.don(a), b.parca(yol([(-60, 0), (60, 0)]) and dik(-70, -4, 70, 4, 3), rgb('6e4426'), 'iplik', 30, 5, 5), b.restore()) for p, a in (((r.uniform(200, 3600), r.uniform(330, 560)), r.uniform(-.5, .5)) for _ in range(13))]; ot(b, np.linspace(30, 3780, 34)+40*np.sin(np.arange(34)*1.7), lambda x: 560+30*math.sin(x*.01), 1.2, rgb('9a7a3a'), 14)
_SL = {}
def _sil(kim):
    """Atlının kendi çiziminden çıkarılmış dış çizgi: sökülünce kumaşta bu biçim kalır."""
    if kim not in _SL:
        q = Bez(.5, 900, 800, saydam=True); q.tasi(430, 740); atli(q, kim, 0, 0, 1., 1, at_=dict(boyun=.1)); a = (q.dizi()[0][..., 3] > 90).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); c = max(cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0, :].astype(float); n = len(c); w = np.ones(9)/9; c = np.stack([np.convolve(np.r_[c[-4:, k], c[:, k], c[:4, k]], w, 'valid') for k in (0, 1)], 1); _SL[kim] = egri([(x*2-430, y*2-740) for x, y in c[::14]])
    return _SL[kim]
def yer_izi(b, kim, x, y, s, u, col, yon=1, tohum=1):
    """u: dikişin atması 0→1. Önce kenar dikişi, sonra uçları kalkmış iplikler ve koyu iz."""
    if u <= 0: return
    p = _sil(kim); b.save(); b.tasi(x, y); b.olc(s*yon, s); b.kat(min(1, u*3)); b.parca(p, kar(rgb('2a5a8a'), rgb('1e5ac0'), .6) if kim == 'isa' else kar(rgb('7a4028'), col, .42), 'kece', 6, 16, -9); b.restore(); m = skia.PathMeasure(p, False); L = m.getLength(); n = int(L/30); T = skia.Path(); r = _r(351, tohum)
    for i in range(int(n*u)):
        q = m.getPosTan(L*i/n); X, Y, tx, ty = q[0].x(), q[0].y(), q[1].x(), q[1].y(); a = r.uniform(12, 30); z = r.choice((-1, 1)); T.moveTo(X, Y); T.quadTo(X-ty*a*.5*z+tx*8, Y+tx*a*.5*z+ty*8+3, X-ty*a*z+tx*r.uniform(-9, 9), Y+tx*a*z+ty*r.uniform(-9, 9))
    b.ip(T, kar(col, KEMIK, .35), 5, 1., 3.4, .6); b.restore()
def dikili(b, kim, x, y, s, u, col, yon=1):
    """Sökülmeden önce topluluğu yere tutan dikiş; u ile atar."""
    if u >= 1: return
    m = skia.PathMeasure(_sil(kim), False); q = skia.Path(); m.getSegment(m.getLength()*u, m.getLength(), q, True); b.save(); b.tasi(x, y); b.olc(s*yon, s); b.dikis(q, kar(col, KEMIK, .55), 17, 11, 6, 1.); b.restore()
def sancak(b, x, y, s, col, t, yon=1, boy=560, h=44, ruz=1.):
    """Uzun gönderde çatal uçlu sancak, tek sırma şemse."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); b.don(.02*math.sin(t*1.7+x)); b.parca(serit(np.linspace([0, 0], [0, -boy], 10), 12), rgb('7a4a26'), 'iplik', h, 5, 5, aci=1.57); b.parca(yaprak(0, -boy+6, -1.57, 52, 13), ALTIN, 'sirma', h+6, 8, 7); w = [12*ruz*math.sin(t*3.6+i*1.15) for i in range(6)]; f = egri([(6, -boy+34, 's'), (80, -boy+38+w[0]), (170, -boy+26+w[1]), (290, -boy+46+w[3], 's'), (216, -boy+104+w[2]), (300, -boy+166+w[4], 's'), (170, -boy+170+w[1]), (80, -boy+182+w[0]), (6, -boy+178, 's')]); b.parca(f, col, 'atlas', h+8, 22, 14); [b.kivrim([(60+62*i, -boy+36), (54+62*i, -boy+110+w[i]), (60+62*i, -boy+176)], 22, 10, f) for i in range(3)]; b.kordon(f, ALTIN, 6); [b.parca(daire(X_, -boy+Y_+w[1], 17), ALTIN, 'sirma', h+22, 9, 9, ol=.7) for X_, Y_ in ((92, 128), (146, 124), (118, 80))]; b.restore()
def takim(b, x, y, s, yon, t, hiz, n=4, ren='os', tohum=1, kon=None):
    """Arkadan gelen seçme atlılar."""
    for i in range(n): X = x-(yon if kon is None else kon)*(150+118*i)*s; Y_ = y+(-26 if i % 2 else 22)*s; f = int((t*hiz+i*1.3) % 4) if hiz > .2 else (i % 2)*2; hp = -8*abs(math.sin((t*hiz+i*1.3)*math.pi/2))*(hiz > .2); im = atlicik((i+tohum) % 3, b.S, ren, f); b.save(); b.tasi(X, Y_+hp); b.olc(1.75*s*yon, 1.75*s); b.koy(im, -112, -238, b.S*1.15); b.restore()
def _kopus(t, a): return ln(t, a, a+.55)
def ova_(b, t, baba=True):
    T, T1, Ts, Tm, Ti, Tb, Tt = T0(), T_in(), T_sul(), T_meh(), T_isa(), T_bab(), T_tep()
    # kamera: Süleyman yakın -> Mehmed -> İsa -> geniş, tek adam -> tepeye doğru
    k0 = (SX+230, 590, 1.42); k1 = (MHX-150, 600, 1.36); k2 = (ISX-260, 600, 1.24); k3 = (BX, 590, .80); k4 = (BX, 640, .98); a1, a2, a3, a4 = sm(t, Tm-.35, Tm+.35), sm(t, Ti-.75, Ti+.05), sm(t, Tb-.1, Tb+1.15), sm(t, Tb+1.3, Tt+.6)
    K = np.array(k0, float)
    for a, k in ((a2, k2), (a1, k1), (a3, k3), (a4, k4)): K = K*(1-a)+np.array(k, float)*a
    K[0] += 40*sm(t, T1, Ts)*(1-a2); cx, cy, z = K
    b.save(); b.tasi((960-cx)*.10, (560-cy)*.10-20); bas(b, 'ogok', _o_gok, pay=170); b.restore()
    b.save(); kamera(b, cx*.45+520, cy, lerp(1., z, .7)); gen(b, 'ouzak', _o_uzak, 3200, 900, .8, -640, 380); b.restore(); b.save(); kamera(b, cx, cy, z); gen(b, 'oyer', _o_yer, 3800, 900, .8, -1050, 640)
    # izler ve dikişler
    U = [('suleyman', SX, 924, 1.07, _kopus(t, Ts-.35), SUL, 1, 1), ('isa', ISX, 860, .77, _kopus(t, Ti+.05), ISA, 1, 3), ('mehmed', MHX, 908, .95, _kopus(t, Tm+.20), MEH, -1, 2)]
    for k_, x, y, s, u, c, yo, to in U: yer_izi(b, k_, x, y, s, u, c, yo, to); dikili(b, k_, x, y, s, u, c, yo)
    def git(a, hz): q = max(0, t-a); return hz*q*q*.5 if q < .9 else hz*(.405+.9*(q-.9))
    dn = lambda a, d=.30: s_d.donus(t, a, d)
    def toz(q):                                                                            # gidenin tozu
        a, X, yo, y, k = q
        for i in range(4):
            u = (t-a-.35-.16*i)/1.9
            if 0 < u < 1: bulut(b, X+yo*k*(-40+190*i+120*u), y-12*i, k*(.32+.34*sm(u, 0, .6)), rgb('e8ac62'), .7*sm(u, 0, .12)*(1-sm(u, .4, 1)), tohum=i+350, ic=rgb('f8dca0'), h=50)
    # İsa (arkada, batıya)
    g = git(Ti+.30, 620); X = ISX-g; yf = dn(Ti+.10); hz = 9 if g > 0 else 0
    if X > -1100: takim(b, X+20, 852, .60, yf, t, 7 if t > Ti+.10 else 0, 3, tohum=2, kon=1-2*sm(t, Ti+.10, Ti+.95)); sancak(b, X+70+20*min(1, g/90), 842, .74, ISA, t, 1, h=30, ruz=1+min(1., g/60)); atli(b, 'isa', X, 858, .74, yf, t*7.5 if g else 0, min(1, g/60), min(1, g/200)*.5, at_=dict(col=KIR, yele=rgb('6a5a50'), boyun=.1), ifade=dict(bak=(-.8 if g == 0 else .5, 0), kas=.4, goz=kirp_goz(t, Ti-.3)), bin=dict(pelerin=kar(ISA, SIYAH, .25), ruz=min(1., g/60)), t=t)
    toz((Ti+.2, ISX, -1, 846, .62))
    # ortada baba
    hu = math.sin(t*1.6); ba = lerp(-.9, .6, sm(t, Ti-.3, Ti+.1)); ba = lerp(ba, .9, sm(t, Tm-.1, Tm+.3)); ba = lerp(ba, -.7, sm(t, Tb+1.6, Tb+1.9)); ba = lerp(ba, .8, sm(t, Tb+2.7, Tb+3.))
    if baba: atli(b, 'bayezid', BX, BY, .92, 1, 0, 0, at_=dict(bas=.10+.05*hu+.12*sm(t, Tb+1.2, Tb+2.4), boyun=.10+.10*sm(t, Tb+1.2, Tb+2.6), kulak=.3*max(0, math.sin(t*2.7)), kuyruk=.3*hu), ifade=dict(bak=(ba, .05), kas=.45, cat=.2, goz=kirp_goz(t, Tb+.8, Tb+2.2, Tb+3.3)-.10*sm(t, Tb+1.5, Tb+3)), bin=dict(pelerin=KOYUY, ruz=.5), t=t)
    # Mehmed: genç; atının dizginini lalası çeker
    g = git(Tm+.55, 600); X = MHX+g
    if X < 3300: mk = sm(t, Tm+.18, Tm+1.10); takim(b, X+lerp(330, -60, mk), 906, .74, -s_d.donus(t, Tm+.30, .34), t, 7 if t > Tm+.18 else 0, 3, tohum=1, kon=2*mk-1); sancak(b, X-84, 900, .90, MEH, t, 1, h=34, ruz=1+min(1., g/60)); yf = s_d.donus(t, Tm+.18, .34)*-1; atli(b, 'mehmed', X, 906, .92, yf, t*7.5 if g else 0, min(1, g/60), min(1, g/200)*.5, at_=dict(col=AL, yele=SIYAH, boyun=.05), ifade=dict(bak=(.8 if g == 0 else -.4, .05), kas=.7, cat=-.4, goz=1.1*kirp_goz(t, Tm+.1)), bin=dict(pelerin=kar(MEH, SIYAH, .3), ruz=min(1., g/60)), t=t)
    # Süleyman: önde, en büyük sancak
    g = git(Ts+.12, 640); X = SX-g
    if X > -1500: takim(b, X+30, 930, .86, dn(Ts-.02), t, 7 if t > Ts-.12 else 0, 4, kon=1-2*sm(t, Ts-.12, Ts+.80)); sancak(b, X+110, 912, 1.0, SUL, t, 1, h=40, ruz=1+min(1., g/60)); atli(b, 'suleyman', X, 922, 1.04, dn(Ts-.12), t*7.5 if g else 0, min(1, g/60), min(1, g/200)*.5, at_=dict(col=YAGIZ, yele=rgb('14101a'), boyun=.06, ortu=rgb('6e2a1e')), ifade=dict(bak=(.8 if t < Ts-.8 else -.5, .1 if t < Ts-.8 else .4), cat=.3, kas=.1, goz=1.12*kirp_goz(t, T1+.6, Ts-.8)), bin=dict(pelerin=kar(SUL, SIYAH, .3), ruz=min(1., g/60)), t=t)
    toz((Ts, SX, -1, 915, 1.)); toz((Tm+.45, MHX, 1, 915, 1.))
    # Mustafa: herkesin önünde durur, üstünden toz geçer, yoktur; ötekiler gibi iz de bırakmaz
    a_ = ykel('E06', 'Mustafa')-.75; q = (YT[0] or 0)-a_; c_ = ykel('E06', 'kayboldu')-a_; MX_, MY_ = 1235, 1056
    if -.45 < q < c_+3.6:
        u = sm(q, 0, .75); hz = 1-sm(q, .6, .95)
        if q < c_+.25: atli(b, 'mustafa', MX_+lerp(1500, 0, 1-(1-ln(q, -.45, .95))**1.8), MY_, 1.02, -1, q*7, hz, .3*hz, at_=dict(col=DORU, yele=SIYAH, boyun=.05), ifade=dict(bak=(lerp(.7, -.6, sm(q, c_-.8, c_-.5)), 0), kas=.6, cat=-.3), bin=dict(pelerin=kar(MTF, SIYAH, .25), ruz=.8), t=t)
        for i in range(9): u = ln(q, c_-.95+.05*i, c_+2.2+.09*i); a = sm(u, .0, .16)*(1-sm(u, .50, .92)); (bulut(b, MX_+250-900*u+105*(i % 5)-130, MY_+20-118*(i % 4)-20*math.sin(i*2.2), 1.05+.16*(i % 3), rgb('e8ac62'), .97*a, tohum=i+370, ic=rgb('f8dca0'), h=70) if a > .02 else None)
    b.restore(); return cx, cy, z
IKINDI = isik_((-.40, -.72, .58), (1.34, 1.08, .72), (.34, .30, .30), (.16, .10, .05), [], (1330, 300, 1600, ((255, 236, 170), (252, 186, 100), (190, 100, 60)), (0, .42, 1), .85), 1.04, ruz=.55)
AKS = dict(AKSAM, arka=(1330, 400, 1500, ((255, 215, 120), (250, 120, 46), (120, 28, 26)), (0, .42, 1), 1.15), nok=[])
KOYU = isik_((.55, -.52, .55), (.95, .56, .42), (.27, .20, .30), (.14, .06, .06), [], (1330, 430, 1300, ((255, 176, 80), (206, 74, 40), (62, 22, 46)), (0, .42, 1), 1.0), 1.08, ruz=.5, parla=.7)
def ova_isik(t): Tb = T_bab(); return harman(harman(IKINDI, AKS, sm(t, T_isa(), Tb+1.)), KOYU, sm(t, Tb+1.1, T_tep()+.2))
# ---- E07: A01'in tepesi; etrafı sarılır
def tepe_(b, t, zemin=True, baba=True):
    T, a, c = T_tep(), kel('E07', 'etrafını')-.25, kel('E07', 'sardılar')+.35; v = sm(t, T, T+2.2); g = sm(t, a, T_dav()+.4); u = 1-(1-ln(t, T-.2, T+1.75))**2
    b.save(); kamera(b, lerp(800, 960, v), lerp(612, 552, v), lerp(1.26, 1.13, v)*(1-.06*g)); (bas(b, 'a1arka', s_a._a1_arka, 1.4), s_a._mizraklar(b, t, 0, a-.2, c), bas(b, 'a1tepe', s_a._a1_tepe)) if zemin else None; X = lerp(150, 905, u); Y_ = float(np.interp(X, [p[0] for p in s_a.TP], [p[1] for p in s_a.TP]))+46; eg = -.10*(1-sm(t, T+1.2, T+1.8)); yr = 1-sm(t, T+1.35, T+1.8); f = t*6.
    gz = lerp(-.7, .9, sm(t, a, a+.12)); gz = lerp(gz, -.9, sm(t, a+.55, a+.7)); gz = lerp(gz, .3, sm(t, c+.1, c+.3)); ur = sm(t, a, a+.5)
    if baba: b.save(); b.tasi(X, Y_); b.don(eg); atli(b, 'bayezid', 0, 0, .92, 1, f*yr, yr, at_=dict(bas=.06+.1*ur, boyun=.05-.08*ur, kulak=.7*ur, goz=1.+.12*ur, yele=SIYAH), ifade=dict(bak=(gz, .1), kas=.5, cat=.5*ur, goz=1.05*kirp_goz(t, T+1.3, c+.4)), bin=dict(pelerin=KOYUY, ruz=.6+.5*yr, elde=lambda q, p: igne(q, p[0]+60, p[1]-190, 330, .30, 12, h=60)), t=t); b.restore()
    if zemin: s_a._mizraklar(b, t, 1, a, c+.1)
    b.restore(); cz = lerp(1.26, 1.13, v)*(1-.06*g); return (X-lerp(800, 960, v))*cz+960, (Y_-lerp(612, 552, v))*cz+540, .92*cz
# ---- devrik davul: tepenin dibinde, ufuk boyu mızrak
NX, NY = 860, 620
def _d_arka(b):
    r = _r(361); P = [(-260, -40), (300, -86), (900, -46), (1500, -92), (2180, -50)]; q = tepe(b, P, rgb('ad642f'), h=26, kabH=30); tarla(b, q, P, 84, rgb('bd803c'), rgb('8f5030'), 13, 210, .9, .22)
    for i, x in enumerate(np.linspace(-60, 1980, 25)):                                    # halkanın dipleri ve bize uzanan gölgeleri
        x += r.uniform(-16, 16); y = 150+34*math.sin(i*1.9)+r.uniform(-10, 10); d = (x-1100)*.34; b.boya(yol([(x-7, y), (x+7, y), (x+d+26, y+560), (x+d-2, y+560)], True), (40, 10, 22), .34, 5); b.parca(egri([(x-26, y+9), (x-8, y-10), (x+14, y-8), (x+28, y+9), (x, y+16)]), rgb('8a4c2c'), 'kece', 30, 10, 8); b.parca(serit(np.linspace([x, y+2], [x+r.uniform(-34, 34), y-520], 10), 13), rgb('d8d2cc'), 'atlas', 34, 7, 7, aci=1.57, dokuH=0)
    ot(b, np.linspace(20, 1900, 22)+34*np.sin(np.arange(22)*2.1), lambda x: 860+110*math.sin(x*.008), 1.6, rgb('8a7036'), 17)
def T_nal(): return kel('E07', 'değildi')-.02
def davul_yer(b, t):
    T, N = T_dav(), T_nal(); e = t-N; v = sm(t, T, T_ip()+.6); on = math.exp(-e*6) if e >= 0 else 0; b.save(); kamera(b, lerp(930, 980, v), lerp(560, 580, v)+(9*math.exp(-e*5)*math.sin(e*46) if e >= 0 else 0), lerp(1.12, 1.24, v)); bas(b, 'darka', _d_arka, 1.2, pay=200)
    # nedimin külahı ve tokmağı yerde
    b.save(); b.tasi(420, 682); b.don(-1.35+.03*math.sin(t*2)); kulah(b, 0, 40, s_c.KUL, kurk=rgb('4a3222'), uc=.92, en=92); b.restore(); s_c.tokmak(b, 1210, 500, 1330, 440, 13)
    s_c.davul(b, NX, NY, 150, .34-.10*on, on); q = egri([(NX+96, NY+110), (1120, 730), (1300, 690), (1560, 760), (1800, 700), (2300, 720)], False); b.kordon(q, rgb('b98a4c'), 17, h=9, met=0)       # davulun askısı ipe karışır
    # nal: at karenin üstünden geçerken basar
    d = 1-ln(t, N-.34, N) if t < N else -ln(t, N+.30, N+.72); X = NX+40+560*(d if d > 0 else d*1.5); Y_ = NY-110-430*math.sin(math.pi*min(1, abs(d)*.62)); K = rgb('4a3020')
    if t > N-.6 and t < N+1.1: P = [(X+260-120*(d < 0), Y_-1000), (X+120, Y_-560), (X+46, Y_-250), (X, Y_-40)]; Q = ornek(P, 24); b.parca(serit(Q, np.interp(np.linspace(0, 1, 24), [0, .5, .85, 1], [330, 170, 96, 104])), K, 'kadife', 80, 50, 34); killar(b, np.array(ornek([(X-44, Y_-84), (X+46, Y_-90)], 12)), np.array(ornek([(X-74, Y_+4), (X+70, Y_+2)], 12)), ton4(rgb('d9cbb0')), 90, 9, 5, .03, (.7, 1.1), 6); b.parca(egri([(X-50, Y_-26, 's'), (X+44, Y_-30, 's'), (X+66, Y_+40, 's'), (X, Y_+52), (X-78, Y_+42, 's')]), rgb('241a20'), 'kece', 92, 20, 14); b.kordon(egri([(X-78, Y_+42), (X, Y_+54), (X+66, Y_+40)], False), rgb('b9b6b0'), 9, h=5)
    if 0 <= e < 1.1: [bulut(b, NX-150+130*i+(i-1.2)*90*e, NY+150, .26+.4*e, rgb('e8ac62'), .8*(1-e/1.1), tohum=i+360, ic=rgb('f8dca0'), h=90) for i in range(4)]
    b.restore()
# ---- tek ip: Musa, Schiltberger, boş ilmek
IP = [(-900, 860), (-400, 880), (330, 800), (620, 812), (1150, 860), (1720, 800), (1990, 808), (2500, 870), (3120, 806), (3420, 830)]
KIM['schiltg'] = dict(KIM['schilt'], y=dict(KIM['schilt']['y'], sakalt='yok', biyik=0, yas=0, kasr=rgb('7a4f22'), dudak=(200, 122, 96)), bas=lambda c: sac(c, KIM['schilt']['y']['sakal'], .62))
KIM['schiltg'].pop('arkasac', None)      # genç esir: börksüz
NOB = dict(sakal=rgb('3a241a'), sakalt='sivri', sboy=.5, biyik=1.3, ten=rgb('b98058'), en=1.12, burun=.9, goz=.8, cat=.4, tohum=71)
NOB2 = dict(sakal=rgb('6a4a30'), sakalt='yok', biyik=1.5, ten=rgb('c79068'), en=1.06, burun=1.1, goz=.85, yas=.5, tohum=72)
def _ip_arka(b):
    P = [(-60, 300), (700, 250), (1500, 310), (2300, 240), (3000, 300), (3760, 260)]; q = tepe(b, P, rgb('a85c30'), h=6, kabH=16); tarla(b, q, P, 86, rgb('b46a38'), rgb('864634'), 15, 160, .85, .25); r = _r(371); mizrak(b, np.linspace(0, 3700, 124)+r.uniform(-9, 9, 124), 340, 96, rgb('4a2428'), 6, rgb('f4d9a0'), 8, .05, (rgb('1f4a56'), rgb('24605e')))
    for i, (x, c, i_) in enumerate(((240, 'c0a070', .8), (900, '1f4a56', .6), (1500, 'c8b48e', .8), (2060, '24605e', .6), (2640, 'b98a58', .7), (3240, '1f4a56', .7))): cadir(b, x, 470+16*(i % 2), 1.15, rgb(c), i_, i+3)
    P = [(-60, 520), (800, 496), (1600, 524), (2400, 494), (3100, 520), (3760, 500)]; q = tepe(b, P, rgb('97532c'), h=22, kabH=28); tarla(b, q, P, 87, rgb('a8703a'), rgb('74432c'), 17, 180, .9, .28); ot(b, np.linspace(20, 3680, 36)+34*np.sin(np.arange(36)*2.1), 760, 1.9, rgb('7a6636'), 19)
def ilmek(b, x, y, s=1.):
    """Bilekte dolanmış ip."""
    [b.kordon(egri([(x-58*s, y-16*s+15*s*i), (x, y-2*s+15*s*i), (x+58*s, y-18*s+15*s*i)], False), rgb('c79a5a'), 15*s, h=8, met=0) for i in range(3)]
def esir(b, kim, x, t, bak, bas=0., ten=None, **k):
    """Belden yukarı; iki bilek önde, bağlı."""
    K = KIM[kim]; so = 5*math.sin(t*2.1+x); T = K['y']['ten']; yarim(b, kim, x, 400+so*.6, 1.12, 1, bas, uz=760, bak=bak, **k); [kol(b, [(x+z*236, 700+so), (x+z*262, 900), (x+z*44, 806)], 116, 70, K['kaf'], K.get('mat', 'kadife'), 60, ten=T, els=2.5, a=(math.pi if z > 0 else 0)+z*.5) for z in (1, -1)]; ilmek(b, x+4, 812, 1.12)
def nobetci(b, x, y, s, yon, t, Y, col, bs, i=0, bak=(.7, .2)):
    b.save(); b.tasi(x, y+4*math.sin(t*1.9+i)); b.olc(yon, 1); bust(b, 0, 0, s, 1, col, None, None, cap=rgb('d8c49a'), kusak=ALTIN, uz=800, tohum=70+i); yuz(b, 0, 0, s, a=.02*math.sin(t*1.3+i), **dict(Y, bak=bak, goz=Y.get('goz', 1.)*kirp_goz(t, T_ip()+.9+i, T_ip()+3.1+i*.6))); b.save(); b.olc(s); bs(b); b.restore(); b.restore()
def ip_sahne(b, t):
    """Kamera ipi izler: Musa, Schiltberger, sonra kimsesiz ilmek."""
    T, T2, T3 = T_ip(), T_sch(), T_mus(); a, c = sm(t, T2-.45, T2+.45), sm(t, T3-.35, T3+.65); w = t-T3; cx = lerp(-700, 470, sm(t, T-.1, T+.75))+30*sm(t, T+.6, T2)+1340*a+1240*c+90*sm(t, T3+.6, T3+4); z = 1.10-.07*math.sin(math.pi*a)+.10*c+.42*sm(t, T3+.4, T3+3.4); cy = lerp(560, 660, c)+110*sm(t, T3+.4, T3+3.4)
    b.save(); b.tasi((960-cx)*.05, 30); bas(b, 'ogok', _o_gok, pay=170); b.restore(); b.save(); kamera(b, cx*.45+628, cy, 1+(z-1)*.8); gen(b, 'iparka', _ip_arka, 3700, 1000, .8, -640, 250); b.restore(); b.save(); kamera(b, cx, cy, z); sl = 7*math.sin(t*3.1)
    Q = np.array(ornek([(x, y+sl*math.sin(i*2.1)) for i, (x, y) in enumerate(IP)], 240))
    kk = sm(t, T+.7, T+1.); esir(b, 'musa', 470, t, (lerp(-.7, .75, kk), .05), .02, cat=.75, kas=-.1, goz=1.05*kirp_goz(t, T+.68, T+1.9)); g = kel('E07', 'Timur'); bb = lerp(-.3, .8, sm(t, g-.2, g+.05)); bb = lerp(bb, .05, sm(t, g+.7, g+.95)); esir(b, 'schiltg', 1840, t, (bb, .0), .03, kas=.7, cat=-.7, gul=-1.9, goz=1.08*kirp_goz(t, T2+.5, g+.68, T3-.1))
    b.kordon(yol(Q[Q[:, 0] < 2640]), rgb('b98a4c'), 17, h=9, met=0)                       # ip esirlerin önünden, nöbetçilerin arkasından geçer
    nobetci(b, -10, 350, .98, 1, t, NOB, rgb('1f4a56'), lambda q: bork(q, False, rgb('dfe6e2'), rgb('4a2c1c')), 0, (.9, .3)); nobetci(b, 960, 330, .96, -1, t, NOB2, rgb('24605e'), lambda q: kulah(q, -4, -62, rgb('dfe6e2'), rgb('4a2c1c'), uc=.6, en=94), 1, (.9, .3)); nobetci(b, 2300, 340, .98, -1, t, dict(NOB, sakalt='kisa', tohum=73, ten=rgb('c08a62')), rgb('1d3a44'), lambda q: bork(q, False, rgb('dfe6e2'), rgb('4a2c1c')), 2, (.8, .2))
    # boş ilmek, mor kumaş
    b.kordon(yol(Q[(Q[:, 0] > 2560) & (Q[:, 0] < 3080)]), rgb('b98a4c'), 17, h=9, met=0); gx, gy = 3120, 800; sa = .10*math.sin(t*1.8); b.save(); b.tasi(gx, gy); b.don(sa); b.kordon(egri([(-60, 10), (20, 26), (110, 14), (196, 34+5*math.sin(t*2.4))], False), rgb('b98a4c'), 17, h=9, met=0); [b.ip(egri([(190, 34+5*math.sin(t*2.4)), (222+8*k, 30+13*k+6*math.sin(t*2.4+k)), (256+5*k*k, 34+22*k+9*math.sin(t*2.8+k))], False), (rgb('c79a5a'), rgb('a5763a'))[k % 2], 5, 1., 4., .4) for k in (-2, -1, 0, 1, 2)]                       # ip burada kopmuş; ilmek değil
    f = [16*math.sin(t*4.2+i*.9) for i in range(6)]; p = egri([(-36, 66, 's'), (10, 80), (30, 62, 's'), (90, 118+f[1]), (180, 128+f[2]), (300, 92+f[3], 's'), (262, 150+f[3]), (322, 206+f[4], 's'), (190, 214+f[2]), (80, 186+f[1])]); b.parca(p, MTF, 'atlas', 78, 26, 18); [b.kivrim([(20+60*i, 90), (60+70*i, 140+f[i]), (120+70*i, 180+f[i+1])], 20, 11, p) for i in range(3)]; b.dikis(egri([(40, 82), (180, 140+f[2]), (290, 104+f[3])], False), kar(MTF, KEMIK, .5), 12, 9, 3.4); b.restore()
    b.restore()
IPL = isik_((-.44, -.68, .55), (1.10, .78, .54), (.30, .24, .30), (.14, .08, .06), [], (1330, 420, 1500, ((255, 200, 110), (232, 100, 46), (92, 30, 40)), (0, .42, 1), 1.0), 1.06, ruz=.5)
# ---- geçişler
def sahne(t, S):
    T, T1, Tt, Td, Ti = T0(), T_in(), T_tep(), T_dav(), T_ip()
    if t < T1:                                                                              # sayfanın altından ova: kamera iner, son iki fil sayfadan ovaya atlar
        u = sm(t, T, T1-.1); b = Bez(S); b.save(); b.tasi(0, 1130*(1-u)); ova_(b, t); b.restore(); k = 1130*u; f = Bez(S, saydam=True); f.save(); f.tasi(0, -k); f.parca(dik(-60, -60, W+60, H+6, 10), rgb('eadcb8'), 'keten', 60, 14, 6); s_d.sayfa2(f, t); sacak(f, [(-40, H+4), (W+40, H+4)], ALTIN, 54, 190, 3); f.kordon(yol([(-40, H+4), (W+40, H+4)]), ALTIN, 14, h=8); f.restore()
        return ustune(b.dizi(), f), harman(s_d.SAYFA, ova_isik(t), sm(u, .2, .8)), None
    if t < Tt: b = Bez(S); ova_(b, t); return b, ova_isik(t), None
    if t < Tt+.75:                                                                          # ova tepeye yaslanır: toprak kabarır, tepe olur
        u = sm(t, Tt, Tt+.75); b = Bez(S); b.save(); kamera(b, 960+240*u, 540, 1+.10*u); cx, cy, z = ova_(b, t, u <= 0); b.restore(); A = _birles_yan(b, t, u, S) if u > 0 else b.dizi(); g = Bez(S, saydam=True); q0 = ((BX-cx)*z+960-240*u, (BY-cy)*z+540, .92*z); g.save(); Q1 = tepe_(Bez(.1), t, False, False); k = [lerp(p, q, sm(u)) for p, q in zip(q0, Q1)]; g.tasi(k[0], k[1]); g.olc(k[2]/Q1[2]); g.tasi(-Q1[0], -Q1[1]); tepe_(g, t, False); g.restore(); return ustune(A, g), harman(ova_isik(t), AKS, u), None
    if t < Td: b = Bez(S); tepe_(b, t); return b, AKS, None
    if t < Ti+.05:
        b = Bez(S); u = ln(t, Td, Td+.42); D_ = [halka(S, 960, 760, 50+1600*(t-T_nal()), 16*math.exp(-(t-T_nal())*3.4))] if 0 < t-T_nal() < .9 else []
        if u < 1: q = sm(u); b.save(); kamera(b, 960, 540+1130*q, 1); tepe_(b, t); b.restore(); f = Bez(S, saydam=True); f.save(); f.tasi(0, 1210*(1-q)); davul_yer(f, t); f.restore(); return ustune(b.dizi(), f), harman(AKS, IPL, u), None
        davul_yer(b, t); return b, IPL, topla(*D_) if D_ else None
    b = Bez(S)
    if t < Ti+.70:                                                                         # kamera ipin peşinden kayar; araya bir çadır kanadı girer
        u = sm(t, Ti+.05, Ti+.70); d = 2000; b.save(); b.tasi(-d*u, 0); davul_yer(b, Ti+.05); b.restore(); f = Bez(S, saydam=True); x = d*(1-u); f.save(); f.tasi(x, 0); f.kirp(dik(-40, -60, W+2200, H+60)); ip_sahne(f, t); f.restore(); kanat(f, x-40-270*sm(u, .84, 1.)); return ustune(b.dizi(), f), IPL, None
    ip_sahne(b, t); return b, IPL, None
def kanat(b, x, w=430):
    """Önden geçen çadır kanadı: direk, pileli bez, sırma şerit."""
    p = egri([(x-w*.5, -40, 's'), (x+w*.5, -40, 's'), (x+w*.46, 500), (x+w*.56, H+60, 's'), (x-w*.56, H+60, 's'), (x-w*.46, 500)]); b.parca(p, rgb('1f3f4e'), 'kadife', 120, 60, 40); [b.kivrim([(x+w*(-.4+.2*i), -30), (x+w*(-.37+.185*i), 500), (x+w*(-.45+.225*i), H+50)], 26, 18, p) for i in range(5)]; [b.kordon(egri([(x+z*w*.47, -40), (x+z*w*.43, 500), (x+z*w*.53, H+60)], False), ALTIN, 9, h=5) for z in (-1, 1)]; b.parca(dik(x-19, -40, x+19, H+60, 8), rgb('6a4024'), 'iplik', 160, 14, 14, aci=1.57)
def _birles_yan(b, t, u, S):
    """Tepe sağdan kayarak gelir; atlı aynı kalır: ovanın üstüne tepe sahnesi soldan sağa akan bir toprak kıvrımıyla biner."""
    g = Bez(S); tepe_(g, t, baba=False); A, B = b.dizi(), g.dizi(); X, Y = izgara(S); s0 = lerp(W+260, -260, u)+120*np.sin(Y*.004+1); m = cv2.GaussianBlur((X > s0).astype(np.float32), (0, 0), 1.2*S)[..., None]; o = [np.where(m > .5, q, p) if i == 1 else (p*(1-m)+q*m+.5).astype(np.uint8) for i, (p, q) in enumerate(zip(A, B))]; return o
kare = kareci(sahne)
def olay():
    Tb, a, c = T_bab(), kel('E07', 'etrafını')-.25, kel('E07', 'sardılar')+.35
    return [(T0(), 'kumaş iner', .5, 1.2), (T_sul()-.35, 'dikiş atar', .8, .5), (T_sul()+.1, 'at sürüsü uzaklaşır', .8, 2.6), (T_meh()+.2, 'dikiş atar', .7, .5), (T_meh()+.55, 'at sürüsü uzaklaşır', .6, 2.), (T_isa()+.05, 'dikiş atar', .7, .5), (T_isa()+.3, 'at sürüsü uzaklaşır', .5, 1.6), (Tb+.4, 'akşam esintisi', .5, 4.2), (T_tep(), 'at tırıs', .6, 1.8), (a, 'mızrak halkası dikilir', .8, 1.3), (T_nal(), 'nal davula basar', 1., .9), (T_ip(), 'ip gerilir', .5, .6), (T_sch(), 'ip gıcırtısı', .4, .6), (T_mus(), 'esinti', .5, 3.)]
__all__ = [n for n in globals() if not n.startswith('__')]
