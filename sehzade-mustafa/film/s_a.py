"""A: Kaşık. Sofra, üç kaşık, kırılan kaşık; rapor; at takımı; taht. Arkadaki perde ilk planda hâlâ sallanıyor, halıda devrik bir tahta at var (izin yeri)."""
from ortak import *
from esya import tahtaat
PS = s1('A24')+.62                                                                       # kanca biter, 1526 başlar; perde bu anda en çok sallanır
DB, DI = (lambda: GIY['baba'][1]()), (lambda: GIY['ibr'][1]())
def perde_sal(t): return .95*math.exp(-max(0., t-PS)/7.)+.10
def duvar_(b): oda(b, 0, 0, (800, 1140))
def zemin(b, t, sl, isik=.30):
    sakla(b, 'oda', duvar_, 1.15); ic = kemer(800, 1140, 150, 760, .5); b.save(); b.kirp(ic); b.boya(ic, rgb('2c2622')); perde(b, 790, 1150, 140, 742, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')), sl, 0, 7, t); b.restore(); b.kontur(ic, 5*_L(b), en=70); b.hat(firca([(770, 742), (1170, 742)], 1), MUREKKEP, 0)
    if isik: kafes_isik(b, 420, 120, 620, 560, .55, isik)
# ---- A01-A03: üç kaşık
def _yakin(b):
    b.boya(dik(-100, -100, W+100, 520), rgb('dfe4e0')); d = dik(-100, -100, W+100, 420); b.desen(d, altigen(GOK, rgb('eef0ea'), LAL), 40, -60, 1.7); b.yika(d, SEPYA, .34); k = dik(-100, 410, W+100, 452); b.boya(k, SAFRAN); b.kontur(k, 5, en=80); h = dik(-100, 452, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 430, 1.9); b.yika(h, SEPYA, .4)
def el_koy(b, x, y, u, c, D, ic, ten, e=None, s=1.5, a=1.9, yon=1):
    """Uzanan kol; (x,y) parmak ucunun yeri, a yönü (artı: yukarıdan, eksi: bizim yanımızdan). u: 0 yok, 1 sofrada."""
    Y = lerp(-620 if a > 0 else 760, 0, u); b.save(); b.tasi(x, y+Y); b.olc(s*yon, s); ca, sa = math.cos(a), math.sin(a); bx, by = -92*ca+10*sa, -92*sa-10*ca; yen(b, (bx-560*ca+150, by-560*sa), (bx-290*ca+30, by-290*sa), (bx, by), 175, 84, c, D, .95, tohum=4, kol_agzi=ic); el(b, bx-10*ca, by-10*sa, a, 1.05, 'kalem', 1, ten, elde=e); b.restore()
def tutulan(q, a, s): kasik(q, 90-120*s*math.cos(a), 17-120*s*math.sin(a), a, s)           # sapı iki parmağın arasında
KAS = [(640, 790, math.pi-.22), (1010, 905, math.pi+.05), (1400, 800, math.pi+.20)]      # saplar babaya dönük
def yatay(b, x, y, s, yon, c, D, ic, ten, poz='kalem', e=None, a=0., tohum=8):
    """Yandan uzanan kol; (x,y) parmak ucunun yeri."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); b.don(a); b.tasi(-90, -17); yen(b, (-760, 300), (-360, 130), (-4, 4), 176, 84, c, D, .95, tohum=tohum, kol_agzi=ic); el(b, -12, 2, 0., 1.05, poz, 1, ten, elde=e); b.restore()
def kasiklar(t, S):
    b = Tuval(S); a1, a2, a3 = s0('A01'), s0('A02'), s0('A03'); m3 = a3+1.9; yk = sm(t, a3-.8, m3); pz = 1-sm(t, PS+.35, kel('A01', 'Yirmi')+.5); z = lerp(1.0, 1.05, sm(t, a1, a2))+.20*yk; z = z*(3.3/z)**pz; b.save(); kamera(b, lerp(lerp(960, 1225, yk), 960, pz), lerp(lerp(540, 700, yk), 200, pz), z)
    sakla(b, 'yakin', _yakin, 1.3); kx0, kx1 = 660, 1260; kp = dik(kx0-70, -100, kx1+70, 470); b.boya(kp, LAL); b.desen(kp, nokta(None, 30), 0, 0, 1.6); b.kontur(kp, 6, en=60); ic = dik(kx0, -100, kx1, 452); b.boya(ic, rgb('2c2622')); b.save(); b.kirp(ic); perde(b, kx0-20, kx1+20, -140, 430, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')), 1.7*perde_sal(t), 0, 7, t, w=5); kz = 1-sm(t, PS+.05, PS+1.5)
    if kz > 0: b.kat(kz); perde(b, kx0-20, kx1+20, -140, 430, LAL, cintemani(LAL), 1.7*perde_sal(t), 0, 7, t, w=5); b.restore()         # kancanın kırmızı perdesi aynı kıvrımlarla yeşile döner
    b.restore(); b.kontur(ic, 6, en=60); tahtaat(b, 1352, 502, .64, a=1.38)
    sini(b, 960, 880, 1120, 330); kafes_isik(b, 300, 560, 1300, 520, .8, .22, 5); uk = sm(t, SOF_K-.80, SOF_K); gk = sm(t, SOF_K+.10, SOF_K+.70)*ln(t, SOF_K+.10, SOF_K+.75)
    if uk > 0: kase(b, 960, 690+760*(1-uk), 1.25); (buhar(b, 960, 640, t, .7*sm(t, SOF_K, SOF_K+1.2), 220) if t > SOF_K else None)
    if 0 < uk and gk < 1: [el_koy(b, 960+y_*(132+46*min(1, gk*5)), 668+10*min(1, gk*5), uk*(1-gk), HARDAL, lale(NAR, ZUMRUT, HARDAL), KUM, KISI['kapici']['ten'], None, a=-.92, yon=-y_) for y_ in (-1, 1)]   # kâseyi koyan iki el
    T = [(q-.45, q+.35) for q in SOF_U]; al = [kel('A02', 'ilk kaşığı')-.1, kel('A02', 'uzattı')+.5, 1e9]; G = sm(t, a3-.5, m3+.3)
    for i, (x, y, r) in enumerate(KAS):
        L_ = lerp(1, 2.5, G) if i == 2 else 1; gv = .55*sm(t, T[i][0]+.12, T[i][0]+.45)*(1-sm(t, al[i]+.35, al[i]+.62)); kd = sm(L_, 1., 1.25)     # gölge elden önce yavaşça belirir; üçüncününki yer değiştirirken iki biçim birbirine söner
        if gv > 0 and kd < 1: b.yika(firca([(x+8, y+16), (x-60, y+30+15*(L_-1)), (x-190, y+30*(r-math.pi)*-3+24)], 46, bas=(.6, 1., .5, .2)), SEPYA, gv*(1-kd), 9)
        if gv > 0 and kd > 0: b.yika(firca([(x-170, y-10), (x+20, y+26), (x+130*L_, y+40+46*(L_-1)), (x+250*L_, y+64+80*(L_-1))], 46, bas=(.6, 1., .5, .2)), SEPYA, gv*kd, 9)
        if T[i][0]+.45 <= t < al[i]+.35: kasik(b, x, y, r, 1.45)
    for i, (x, y, r) in enumerate(KAS):                                                    # getiren el: hizmetkâr
        u = min(1, ln(t, T[i][0]-.35, T[i][0]+.45)) if t < T[i][0]+.5 else 1-ln(t, T[i][0]+.55, T[i][0]+1.05); u = u*u*(3-2*u)
        if 0 < u and t < T[i][1]+.4: el_koy(b, x+174*math.cos(r)-5.7, y+174*math.sin(r)-15.3, u, HARDAL, lale(NAR, ZUMRUT, HARDAL), KUM, KISI['kapici']['ten'], (lambda q, r=r: tutulan(q, r+1.12, 1.45/1.5/1.05)) if t < T[i][0]+.45 else None, a=-1.12)
    sp = .92                                                                                # baba birini alır, Paşa'ya uzatır; sonra kendininkini alır
    m0, m1 = al[0]+.35, kel('A02', 'uzattı')+.05; gs = lambda x, y, r: (x+174*math.cos(r)+11.3, y+174*math.sin(r)-4.3); K0, K1 = gs(*KAS[0]), gs(*KAS[1]); ME = (1010, 560)
    if t < al[1]+.35: u = sm(t, al[0]-.55, al[0]+.1); v = sm(t, m0, m1); w = sm(t, m1+.35, al[1]+.1); x, y = lerp(-420, K0[0], u), lerp(900, K0[1], u); x, y = lerp(x, ME[0]-45, v), lerp(y, ME[1], v)-60*math.sin(v*math.pi); x, y = lerp(x, K1[0], w), lerp(y, K1[1], w)
    else: u = sm(t, al[1]+.35, al[1]+1.0); x, y = lerp(K1[0], -420, u), lerp(K1[1], 760, u)
    e_ = None
    if al[0]+.35 <= t < m1+.25: e_ = lambda q: tutulan(q, lerp(math.pi-.22, math.pi+.06, sm(t, m0, m1)), sp)
    elif t >= al[1]+.35: e_ = lambda q: tutulan(q, math.pi+.05, sp)
    p1 = m1+.25; u = sm(t, kel('A02', 'sadrazamı')-.2, m1+.05)*(1-sm(t, p1+.1, p1+.8))
    if p1 <= t < p1+.8:                                                                     # sap babanın parmakları arasından kayarak çıkar
        def e_(q, X=((lerp(2350, 1176, u)-48.6-x)/1.5+102)/1.05, Y=((lerp(700, 575, u)-.45-y)/1.5+15)/1.05): q.save(); q.kirp(dik(-400, -300, X-66, 300)); kasik(q, X, Y, math.pi+.06, sp); q.restore()
    if u > 0: yatay(b, lerp(2350, 1176, u), lerp(700, 575, u), 1.5, -1, LACIVERT, bulut(), SOMON, KISI['ibr']['ten'], 'kalem', (lambda q: (q.save(), q.tasi(128, 14), q.olc(-1, 1), kasik(q, 0, 0, math.pi+.06, sp), q.restore())) if t >= p1 else None)
    if t > al[0]-.6 and t < al[1]+1.1: yatay(b, x, y, 1.5, 1, LAL, DB(), rgb('d8c49a'), KISI['baba']['ten'], 'kalem', e_)
    b.restore(); adi(b, 'Süleyman', 330, 250, t, kel('A02', 'Kanuni')+.1, 2.3, boy=76); adi(b, 'İbrahim Paşa', 1600, 250, t, kel('A02', 'İbrahim')-.1, 2.1, boy=76, a=.02); adi(b, 'Mustafa', 1590, 560, t, kel('A03', 'Mustafa')+.15, 2.2, boy=76); return b, dict(isik=lerp(500, 1300, sm(t, PS, a3)))
# ---- sofra: geniş
def sofra(t, S, ver=0., z=1., cx=960, cy=540, **k):
    """ver: babanın uzattığı kaşık. ye: yemek yiyenler. ia: Paşa'nın varlığı (F10'da silinir)."""
    b = k.get('b') or Tuval(S); b.save(); kamera(b, cx, cy, z); zemin(b, t, perde_sal(t)*.9); ye, ia = k.get('ye', 0.), k.get('ia', 1.); e1 = (lambda q: tutulan(q, math.pi+.08, .95)) if 0 < ver else None
    def yiyen(f, x, y, s, yon, ad, yz, g, eg=0.):
        """Kaşık kâseye iner, ağza kalkar."""
        h = ye*(.5-.5*math.cos(t*1.9+f)); ag = max(0, h-.86)/.14; yz = dict(yz); yz['agiz'] = .28*ag; yz['bak'] = (yz['bak'][0], yz['bak'][1]+.5*ye*(1-h)); kisi(b, x, y, s, yon, ad, yz, sag=dict(b=(lerp(110, lerp(210, 150, h), ye), lerp(500, lerp(430, 232, h), ye)), a=lerp(.1, lerp(.25, -.85, h), ye), p='kalem' if ye > .05 else 'dur', e=(lambda q: tutulan(q, lerp(math.pi-.15, math.pi+.75, h), .74)) if ye > .05 else None), golge=g, egil=eg+.35*ye*(1-h), **({'sol': k['sol_']} if ad == kb and 'sol_' in k else {}))
    kb = k.get('kimb', 'baba'); v_ = dict(b=(lerp(210, 322, ver), lerp(510, 268, ver)), a=lerp(-.06, -.16, ver), p='kalem' if ver > 0 else 'dur', e=e1); k['sol_'] = v_ if ver <= 0 else None
    yiyen(0., 400, 410+nef(t), .92, 1, kb, {**dict(bak=(.7, .15), gul=.2, goz=goz_kirp(t, 2)), **k.get('by', {})}, (46, 26, .42, 24), k.get('be', 0.))
    if ia > 0: zemin_golgesi(b, 1540, 425+nef(t, 1), .88, -1, (-46, 26, .42, 24), ia); b.kat(ia) if ia < 1 else None; yiyen(2.2, 1540, 425+nef(t, 1), .88, -1, k.get('kim', 'ibr'), {**dict(bak=(.5, .25), gul=.5, goz=goz_kirp(t, 5)), **k.get('iy', {})}, None); b.restore() if ia < 1 else None
    if k.get('ca', 1): kisi(b, 985, 588+nef(t, 2), .76, k.get('cyon', -1), 'musc', {**dict(bak=(.2, .6), gul=-.15, goz=goz_kirp(t, 9)), **k.get('cyz', {})}, sag=dict(b=(60, 500), a=.3), golge=(-40, 20, .42, 20), alt='bagdas', egil=k.get('ce', 0.))
    (kol_(b, 400, 410+nef(t), .92, 1, kb, v_) if ver > 0 else None); tahtaat(b, 1238, 791, .68, a=1.38) if k.get('oy', 1) else None
    sini(b, 960, 975, 800, 130); kase(b, 930, 915, 1.05); buhar(b, 930, 870, t, .8); (b.yika(firca([(1060, 1002), (1180, 1030), (1290, 1030)], 34, uc=(.4, .2)), SEPYA, .5, 9), kasik(b, 1250, 1000, math.pi+.10, 1.1)) if not k.get('bos') and ver <= 0 else None
    for x_, al_ in k.get('kal', ()): b.yika(daire(x_, 1000, 120, 18), SEPYA, .5*al_, 9); b.kat(al_); kasik(b, x_-60, 992, .06, 1.1); b.restore()
    b.restore(); return b
def sofra1(t, S):
    """A03-A05: yemeyen çocuk; babası fark eder."""
    a = kel('A03', 'Çocuk'); f = kel('A05', 'fark'); g = sm(t, a-1.2, f); d = sm(t, f-.3, f+.3); b = sofra(t, S, ye=sm(t, a-3, a-2)*(1-sm(t, f, f+.6)), z=lerp(1.0, 1.10, g), cx=lerp(960, 940, g), cy=lerp(540, 560, g), by=dict(bak=(lerp(.95, .6, d), .1), kas=.5*d, gul=.2), cyz=dict(bak=(.1, .8), cat=.25, gul=-.35), ce=.5, be=.4*d); c0 = s0('A03')+2.55; [adi(b, m_, x_, y_, t, c0+.14*i_, 2.3, boy=62, a=a_) for i_, (m_, x_, y_, a_) in enumerate((('Süleyman', 340, 782, -.03), ('Mustafa', 1010, 796, .01), ('İbrahim Paşa', 1580, 782, .03)))]; return b, dict(isik=700)
def alk(t, S):
    """Babanın eli üçüncü kaşığı sofradan alır."""
    a = kel('A05', 'kaşığı'); b = Tuval(S); b.save(); kamera(b, 1270, 690, 1.32+.03*sm(t, a-1, a+1)); sakla(b, 'yakin', _yakin, 1.3); sini(b, 960, 880, 1120, 330); kase(b, 960, 690, 1.25); buhar(b, 960, 640, t, .7, 220); kafes_isik(b, 300, 560, 1300, 520, .8, .22, 5); x, y, r = KAS[2]; u = sm(t, a-.75, a+.12); w = sm(t, a+.24, a+.95); K_ = (x+176*math.cos(r), y+176*math.sin(r))
    g_ = 1-sm(w, 0., .5); dx = (1430-K_[0])*w; (b.yika(firca([(x-170+dx, y-10), (x+20+dx, y+26), (x+190+dx, y+50)], 46, bas=(.6, 1., .5, .2)), SEPYA, .55*g_, 9+26*w) if g_ > 0 else None)          # gölge kaşıkla birlikte kalkar, tek karede yok olmaz
    if w <= 0: kasik(b, x, y, r, 1.45)
    yatay(b, lerp(lerp(300, K_[0], u), 1430, w), lerp(lerp(980, K_[1], u), 430, w), 1.5, 1, LAL, DB(), rgb('d8c49a'), KISI['baba']['ten'], 'kalem', (lambda q: tutulan(q, lerp(r, math.pi+.02, w), .97)) if w > 0 else None); b.restore(); return b, dict(isik=1200)
def sofra2(t, S):
    a = kel('A05', 'kaşığı'); m = kel('A05', 'Ye'); v = sm(t, a+.5, a+1.5); ko = abs(math.sin(t*9))*(m < t < kel('A05', 'dedi')-.1); return sofra(t, S, ver=.35+.65*v, z=lerp(1.14, 1.20, sm(t, a, s1('A05')+1)), cx=905, cy=570, by=dict(bak=(.75, .25), kas=.3, gul=.45, agiz=.3*ko), cyz=dict(bak=(.55, lerp(.5, -.35, v)), cat=.25, gul=-.3), be=.5+.4*v, ce=lerp(.4, -.5, v)), dict(isik=700)
# ---- yakın planların arkası: herkes kendi yerinin önünde
def yakin_kemer(b, t, x, z):
    """Çocuğun arkası: yeşil perdeli kemer (sofradaki yeri). x: kemerin ortası, z: yakınlık."""
    b.save(); b.tasi(x, 560); b.olc(z); b.tasi(-970, -440); zemin(b, t, perde_sal(t)*.8, 0); b.restore(); b.yika(dik(-200, -200, W+200, H+200), SEPYA, .16)
def _duz(b):
    """Sofranın karşı duvarı: aynı çini, kemer yok."""
    b.save(); b.tasi(420, 560); b.olc(1.75); b.tasi(-970, -440); d = dik(-200, -20, W+200, 700); b.boya(d, rgb('dfe4e0')); b.desen(d, altigen(GOK, rgb('eef0ea'), LAL), 20, 60, 1.05); b.yika(d, SEPYA, .16); b.yika(d, SEPYA, .30, ton=(0, 200, 0, 720, AK)); L = _L(b); k = dik(-200, 150, W+200, 196); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 152, .52); b.kontur(k, 3.6*L, en=80); u = dik(-200, -20, W+200, 150); b.boya(u, rgb('f0dfc0')); h = dik(-200, 700, W+200, H+20); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 40, 700, 1.25); b.yika(h, SEPYA, .5, ton=(0, 700, 0, 900, AK)); k = dik(-200, 694, W+200, 724); b.boya(k, SAFRAN); b.kontur(k, 4*L, en=80); b.restore(); b.yika(dik(-200, -200, W+200, H+200), SEPYA, .16)
def _pencere_duvar(b):
    d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('e9d9b4')); b.desen(d, saz(rgb('d8a08c'), rgb('c9ae74')), 0, 20, 1.7, a=.7); k = dik(-100, 770, W+100, 812); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 772, .6); b.kontur(k, 5, en=80); h = dik(-100, 812, W+100, H+100); b.boya(h, NAR); b.desen(h, saz(rgb('d9a25a'), LACIVERT), 0, 800, 1.5)
    q = kemer(1330, 1800, 60, 700, .5); b.boya(q, ZUMRUT); b.desen(q, nokta(None, 30), 0, 0, 1.3); b.kontur(q, 6, en=80); i = kemer(1380, 1750, 120, 690, .5); b.boya(i, rgb('a9cbd8'), ton=(0, 120, 0, 690, rgb('f6e6bd'))); b.save(); b.kirp(i); dag(b, 6, 560, 40, rgb('9fb08a'), rgb('d9d8a6'), cizgi=.3); servi(b, 1470, 690, 330); servi(b, 1670, 700, 260); bulut_(b, 1560, 260, .7); b.restore()
    [b.hat(firca([(1380+74*j, 100), (1380+74*j, 700)], 7, uc=(1, 1), us=.1), rgb('8a5a36')) for j in range(1, 5)]; [b.hat(firca([(1380, 250+110*j), (1750, 250+110*j)], 7, uc=(1, 1), us=.1), rgb('8a5a36')) for j in range(4)]; b.kontur(i, 6, en=80); b.yika(d, SEPYA, .14)
# ---- A06: kırar, atar
def _saz_zemin(b): b.boya(tum(), rgb('7f9db3')); d = dik(-100, -100, W+100, H+100); b.desen(d, altigen(GOK, rgb('e6ebe6'), LAL), 40, 20, 1.9); b.yika(d, SEPYA, .30); b.yika(daire(1000, 560, 760, 620), SEPYA, .28, 90)
def kirma(t, S):
    """Kaşık iki yumruğun arasında kırılır; yarımlar elinde kalır, sonra yere çarpılır."""
    b = Tuval(S); a = s0('A06'); k = kel('A06', 'Kırdı')+.18; at_ = max(k+.42, kel('A06', 'attı')+.05); v = max(0., t-k); b.save(); kamera(b, 960, 520, 1.02+.05*sm(t, a-1, k)+.03*math.exp(-v*7)*(t > k), a=.006*math.sin(v*40)*math.exp(-v*9)); yakin_kemer(b, t, 960, 1.75)
    g = sm(t, a-.5, a+.35); kr = sm(t, k-.6, k); q = ln(t, k, k+.14); q = 1-(1-q)**2; ge = sm(t, at_-.20, at_); fi = ln(t, at_, at_+.17); fi = fi*fi*(3-2*fi); tr = math.sin(t*34)*(3*kr*(1-q)+2*q*(1-fi)); yu = sm(t, at_+.25, at_+.8)
    Y = lerp(520, 384, g)-20*kr+tr; L1 = np.array([lerp(-112-24*q-10*ge, -262, fi), lerp(Y+10-16*q-44*ge, 474, fi)]); R1 = np.array([lerp(160+24*q+10*ge, 292, fi), lerp(Y+10-12*q-44*ge, 470, fi)]); aL, aR = -.30*q-.25*ge+1.0*fi, .28*q+.25*ge-1.0*fi; bir = fi < .55
    def kaslar(c):
        if t < k: c.save(); c.tasi(18, Y+1); kasik(c, -72, 0, 0., 1.02); c.restore()
        elif bir:
            for (px, py), an, gx, i in ((L1, aL, -42, 1), (R1, aR, 130, 2)): c.save(); c.tasi(px+(46 if i == 1 else -30), py-9); c.don(an); kasik(c, -gx-(12 if i == 1 else 0), 0, 0., 1.02, kirik=i); c.restore()     # yarım, yumrukla döner
    kisi(b, 960, 360+nef(t)*1.5, 1.72, 1, 'musc', dict(bak=(lerp(.15, .55, yu), lerp(lerp(.75, .55, q), -.35, yu)), cat=.3+1.35*kr*(1-.85*yu), gul=-.95-1.0*kr, kas=-.25-.5*kr*(1-.2*yu), goz=(.95-.34*kr*(1-.7*yu))*goz_kirp(t, 9), huz=1.0*(1-kr)+2.3*yu), egil=.9*kr*(1-q)-.5*ge+1.1*fi*(1-yu), sol=dict(b=tuple(R1+(0, 0)), a=math.pi-.05+.30*q+.2*ge-1.1*fi, p='tut', y=-1, on=1, d=(232, lerp(430, 380, fi))), sag=dict(b=tuple(L1), a=-.05-.30*q-.2*ge+1.1*fi, p='tut', d=(-226, lerp(430, 380, fi))), ara=kaslar, alt='ayak', golge=(50, 34, .4, 30))
    if not bir:
        w = t-at_-.10; f = lambda p: (960+p[0]*1.72*.7, 360+(102+(p[1]-150)*.7)*1.72); (x1, y1), (x2, y2) = f((-200, 440)), f((240, 440)); kasik(b, x1-900*w, y1+1500*w+900*w*w, .6-9*w, 1.23, kirik=1); kasik(b, x2+700*w, y2+1500*w+900*w*w, -.6+8*w, 1.23, kirik=2)
    if t >= k:                                                                             # kopuş: sıçrayan kıymık
        r = rg(12, 1); al_ = max(0, 1-v/.9); ky = 360+(102+(Y-150)*.7)*1.72
        for i in range(22): an = r.uniform(0, 6.28); h = r.uniform(260, 1000); x, y = 985+h*v*math.cos(an)*(1-.25*v), ky+h*v*math.sin(an)*.7+700*v*v; b.hat(firca([(x, y), (x-22*math.cos(an), y-22*math.sin(an)*.7)], r.uniform(4, 11), uc=(1, .1)), MUREKKEP if i % 3 == 0 else rgb('c48a4e'), al_)
    b.restore(); return b, dict(isik=900)
def _hali(b): b.boya(tum(), NAR); d = dik(-100, -100, W+100, H+100); b.desen(d, saz(rgb('d9a25a'), LACIVERT), 60, 0, 2.6); k = dik(-100, -100, W+100, 190); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 20, 1.6); b.kontur(k, 7, en=80); b.yika(d, SEPYA, .25)
def yerde(t, S):
    """Kırık kaşık halıya düşer."""
    b = Tuval(S); k = kel('A06', 'attı')+.95; sakla(b, 'hali', _hali); v = t-k
    for i, (x, y, r, g, s) in enumerate(((740, 600, -.5, 0., 2.2), (1200, 760, .62, .16, 2.2))):        # (x,y): parçanın ortası
        w = t-k-g; u = ln(w, -.35, 0); h = 620*(1-u*u) if u < 1 else 46*abs(math.sin(min(math.pi, w*12)))*math.exp(-w*4); rr = r+(1-u)*4*(-1)**i+.10*math.sin(min(6, max(0, w)*14))*math.exp(-max(0, w)*5); m = (12 if i == 0 else 142)*s; X, Y = x-m*math.cos(rr), y-h-m*math.sin(rr)
        b.save(); b.tasi(x+10+h*.25, y+20+h*.1); b.don(rr); b.yika(daire(0, 0, (118 if i == 0 else 112)*(1+h*.001), (64 if i == 0 else 22)*(1+h*.002)), SEPYA, .62*max(.15, 1-h/500), 10+h*.05); b.restore(); kasik(b, X, Y, rr, s, kirik=i+1)
    c = sm(t, k+.5, k+1.6); b.yika(egri([(1500-500*c+900*(1-c), -200), (2200, -200), (2200, 1300), (1300-500*c+900*(1-c), 1300), (1180-450*c+900*(1-c), 620)]), SEPYA, .5*c, 50)   # sofradakilerin gölgesi eğilir
    return b, dict(isik=1000)
# ---- A07-A08
def _ikiz(b, kay): d = dik(-100, -100, W+100, H+100); b.boya(d, rgb('dfe4e0')); b.desen(d, altigen(GOK, rgb('eef0ea'), LAL), kay, 10, 1.7); b.yika(d, SEPYA, .30); k = dik(-100, 760, W+100, 800); b.boya(k, SAFRAN); b.kontur(k, 5, en=80); h = dik(-100, 800, W+100, H+100); b.boya(h, NAR)
def pasa(t, S):
    b = Tuval(S); a, e = s0('A07'), s1('A07'); so = sm(t, kel('A07', 'senin')-.1, e+.3); z = 1+.06*sm(t, a-1, e+1); b.save(); kamera(b, 1000, 480, z); sakla(b, 'duz', _duz, 1.1); kafes_isik(b, 760, 60, 900, 760, .5, .34, 4); zf = sm(t, a+.1, a+.5)*(1-sm(t, e-.45, e-.05)); kon = (.5+.5*math.sin(t*13))*zf
    kisi(b, 1120, 420+nef(t)*1.5, 1.48, -1, 'ibr', dict(bak=(lerp(.55, .15, so), .45), gul=lerp(.95, .05, so), kas=.45*(1-so)+.15, agiz=.34*kon*abs(math.sin(t*7.3)), goz=goz_kirp(t, 5)), sag=dict(b=(170+16*math.sin(t*1.7), 360-26*max(0, math.sin(t*2.3))), a=-.5-.15*math.sin(t*2.3), p='ver'), egil=.5+.35*math.sin(t*2.1)*zf, golge=(-60, 34, .42, 32)); b.restore()
    b.save(); b.tasi(-60*sm(t, a-1, e+1), 0); q = [(-40, 1120), (-60, 800), (60, 690), (240, 660), (420, 720), (500, 1120)]; b.tasi(40, 40); b.tasi(210, 640+nef(t)*1.5); b.save(); b.olc(1.14); b.save(); b.tasi(0, 118); b.olc(.66); b.tasi(0, -160); sirt(b, 0, 0, 1., AK, alt='yok', bas_yok=True); b.restore(); sirt_bas(b, -.5); b.restore(); b.restore(); return b, dict(isik=1150)
def kulmul(t, S):
    """A08: çene kalkık."""
    a, e = s0('A08'), s1('A08'); zf = sm(t, a+.05, a+.35)*(1-sm(t, kel('A08', 'Ben kul')-.3, kel('A08', 'Ben kul')))+sm(t, kel('A08', 'Sen her')-.1, kel('A08', 'Sen her')+.2)*(1-sm(t, e-.35, e-.05)); ko = abs(math.sin(t*7.9))*(.5+.5*math.sin(t*12.1))*zf; w = sm(t, kel('A08', 'bir de')-.2, kel('A08', 'kaşığı')+.3); b = Tuval(S); b.save(); kamera(b, 930, 500, 1+.08*sm(t, a-1, e+1)); yakin_kemer(b, t, 1010, 1.9)
    kisi(b, 900, 450+nef(t)*1.5, 1.95, 1, 'musc', dict(bak=(.75, -.55+.35*w), cat=1.5-1.0*w, kas=-.8+.1*w, gul=-2.1-.4*w, agiz=.34*ko, goz=(.86+.06*w)*goz_kirp(t, 9), huz=.3+1.9*w), egil=-.9-.25*w+.35*ko*math.sin(t*3.1), sag=dict(b=(lerp(60, 30, w), lerp(500, 330, w)), a=lerp(.3, -.5, w), p='dur'), golge=(60, 34, .42, 32)); b.restore(); return b, dict(isik=700)
# ---- A09: yeni kaşık
def yenikasik(t, S):
    """Yeni kaşık gelir; çocuk alır, çorbaya daldırır, yer."""
    a, e = s0('A09'), s1('A09'); c_ = kel('A09', 'Çocuk'); v = sm(t, a+.3, kel('A09', 'getirtti')+.2); al = sm(t, c_-.25, c_+.35); dl = sm(t, c_+.55, c_+1.05); ye = sm(t, c_+1.25, c_+1.95); don_ = sm(t, c_+2.6, c_+3.2); b = Tuval(S); b.save(); kamera(b, lerp(900, 980, al), 540, lerp(1.0, 1.07, ye)); yakin_kemer(b, t, 1180, 1.75); ver = t >= c_+.35
    P = [(70, 520), (262, 250), (236, 448), (88, 238)]; bx, by = P[0]
    for u, q in zip((al, dl, ye*(1-don_)), P[1:]): bx, by = lerp(bx, q[0], u), lerp(by, q[1], u)
    cig = .5+.5*math.sin(t*11); yz = dict(bak=(lerp(.5, .85, v), lerp(.55, -.75, sm(t, a+.5, a+1.2))*(1-al)+.45*al*(1-don_)-.5*don_), cat=.35*(1-al), gul=lerp(-.25, .45, al), kas=.3*al, goz=lerp(1.05, .8, ye*(1-don_))*goz_kirp(t, 9), agiz=.42*ye*(1-don_)+.10*don_*cig); ae = lerp(lerp(lerp(.3, -.1, al), .55, dl), -.75, ye*(1-don_)); ek = lerp(math.pi+.2, math.pi-.25, dl); ek = lerp(ek, 1.70, ye*(1-don_))
    kx, ky = lerp(-420, 658, v), 714-12*math.sin(t*1.3)*(1-al); ks = lambda q: kasik(q, 127, 13, -.085, 1.25/1.575); sk = lerp(1.175, .92, dl)   # sapı çocuğa dönük uzatır; el değiştirirken kaşık yerinde kalır
    kisi(b, 1240, 430+nef(t)*1.5, 1.62, -1, 'musc', yz, sag=dict(b=(bx, by), a=ae, p=pz('dur', 'kalem', al, .4), e=(lambda q: tutulan(q, ek, sk)) if ver else None), alt='ayak', golge=(-60, 34, .42, 32)); sini(b, 860, 1130, 1150, 190); kase(b, 800, 985, 1.5); buhar(b, 800, 930, t, .8, 230)
    g = sm(t, c_+.45, c_+1.1)
    if g < 1: b.save(); b.tasi(kx-760*g, ky+60*g); b.olc(1.5); yen(b, (-520, 210), (-330, 150), (-92, 2), 150, 76, LAL, DB(), .95, tohum=8, kol_agzi=rgb('d8c49a')); el(b, -100, 0, -.02, 1.05, 'kalem', 1, KISI['baba']['ten'], elde=None if ver else ks); b.restore()
    b.restore(); return b, dict(isik=800)
# ---- A10: rapor
def _masa(b): b.boya(tum(), rgb('6a4630')); d = dik(-100, -100, W+100, H+100); [kivrim(b, [(-100, 70+120*i+20*math.sin(i*2.)), (700, 90+120*i), (1400, 60+120*i), (W+100, 84+120*i)], 5, MUREKKEP, .35, uc=(.6, .6)) for i in range(10)]; b.yika(daire(960, 1180, 1500, 420), SEPYA, .5, 120)
def _latin(x0, x1, y, h, tohum, u=1.):
    """Soldan sağa akan batı el yazısı izi; okunmaz. Kemer, göbek, yukarı ve aşağı ilmek karışık. Kelimelerin yolu ve kalemin ucu."""
    r = rg(tohum, 22); x = x0; L = []; uc = (x0, y); X = lerp(x0, x1, u)
    while x < X:
        n = int(r.integers(2, 7)); Q = [(x, y-h*.1)]
        for i in range(n):
            k = r.random(); w = h*r.uniform(.50, .74)
            if k < .34: Q += [(x+w*.15, y-h*.55), (x+w*.45, y-h*.62), (x+w*.60, y-h*.10), (x+w, y-h*.06)]
            elif k < .62: Q += [(x+w*.75, y-h*.56), (x+w*.25, y-h*.50), (x+w*.20, y-h*.04), (x+w*.72, y-h*.05), (x+w, y-h*.22)]
            elif k < .82: Q += [(x+w*.60, y-h*.9), (x+w*.52, y-h*1.5), (x+w*.25, y-h*1.2), (x+w*.34, y-h*.12), (x+w, y-h*.08)]
            else: Q += [(x+w*.55, y-h*.5), (x+w*.52, y+h*.5), (x+w*.22, y+h*.86), (x+w*.14, y+h*.45), (x+w, y-h*.16)]
            x += w
        Q = [q for q in Q if q[0] <= X]
        if len(Q) > 2: L.append(Q); uc = Q[-1]
        x += h*.62
    return L, uc
def latin(b, x0, x1, y, h, tohum, u=1., c=MUREKKEP):
    L, uc = _latin(x0, x1, y, h, tohum, u); (b.hat(topla([firca(Q, h*.17, uc=(.6, .4), n=max(8, 8*len(Q)), us=.2) for Q in L]), c, .9) if L else None); return uc
RX, RY, RW, KT = 900, 84, 1180, 118                                                       # elçinin sayfası: orta, katlı üst kenar, en, kat payı
def rkat(b, kat, gizli=0., L=1.):
    """Sayfanın üst kenarı. kat 1: içe katlı; 0: açık, altından saklı satır çıkar. Film sonunda açılır."""
    c = math.cos(math.pi*(1-kat)); y2 = RY+KT*c; x0, x1 = RX-RW/2, RX+RW/2
    if c > 0: b.save(); b.tasi(0, 12*c); b.yika(dik(x0+4, RY, x1-4, y2+8), SEPYA, .5, 9); b.restore()
    p = egri([(x0, RY, 's'), (RX, RY-3), (x1, RY, 's'), (x1+10*(1-abs(c)), y2, 's'), (RX, y2+(5 if c > 0 else -5)), (x0-10*(1-abs(c)), y2, 's')]); b.boya(p, kar(rgb('efe2c6'), rgb('d8c49a') if c > 0 else rgb('fff2cf'), .75*max(0, c)+.25*(1-abs(c)))); b.save(); b.kirp(p)
    if c > .1: [b.yika(firca([(x0+110+190*q, RY+46*c), (x0+220+190*q, RY+42*c+5*math.sin(q*2.)), (x0+270+190*q, RY+48*c)], 15, uc=(.5, .3)), rgb('8a7a62'), .30, 5) for q in range(5)]           # arkadan seçilen mürekkep
    b.yika(dik(x0, RY-10*(c < 0), x1, RY+12), SEPYA, .35, 6); b.restore(); b.kontur(p, 4.4*L, SEPYA, en=100)
    if c < -.02 and gizli > 0: b.save(); b.tasi(0, RY); b.olc(1, -c); latin(b, x0+96, x1-170, -KT*.40, 34, 61, gizli, MUREKKEP); b.restore()                 # satır kâğıtla birlikte doğrulur
def rsayfa(b): kagit(b, RX, RY+740, RW, 1480, 0., rgb('efe2c6'), altin_=False)
RSY, RSZ, RMY = 226, .315, 640                                                            # küçük sofra resmi: üstü, ölçeği; ilk yazı satırı
def rapor(t, S):
    """A10: sofra, ıslak mürekkepli bir sayfanın resmi olur. Elçi yazar. Sayfanın üst kenarı katlıdır."""
    a, e = s0('A10'), s1('A10'); u = sm(t, a-1.7, a+.4); z = lerp(1, RSZ, u); b = Tuval(S); sakla(b, 'masa', _masa)
    if u > .02: b.kat(u); rsayfa(b); rkat(b, 1.); b.restore()
    k = (a, 'sofra_kucuk', S)
    if k not in SAK: q = donuk_saat(lambda: sofra(a-1.7, S, cyz=dict(bak=(.5, -.5), gul=.4), ye=1., bos=1), a-1.7); SAK[k] = [i.withDefaultMipmaps() for i in q.resim()[:1]]+[q.yu[1].makeImageSnapshot().withDefaultMipmaps()]
    x0, y0 = lerp(0, RX-RSZ*W/2, u), lerp(0, RSY, u); b.save(); b.tasi(x0, y0); b.olc(z); b.kirp(dik(0, 0, W, H)); b.koy(SAK[k], 0, 0, S); b.restore(); b.kontur(dik(x0, y0, x0+W*z, y0+H*z), 5*u+.1, SEPYA, en=80)
    ys = (kel('A10', 'yazmış', 1)-a-.2)/4; uc = yaz_el(b, t, [(a+.2+ys*i, a+.2+ys*(i+1), 430, 1370-60*(i == 3), RMY+78*i, 30, 31+i) for i in range(4)]+[(kel('A10', 'Babası'), e-.1, 560, 1240, RMY+78*4+46, 40, 77, dict(c=rgb('7c1a1c')))], .24, 34, latin, lambda *q: _latin(*q)[1])
    if u > .5: g = sm(u, .5, 1); b.save(); b.tasi(0, 700*(1-g)); el_yazan(b, uc[0]+4, uc[1]+2+4*math.sin(t*17), 1.5, rgb('6a2236'), karanfil(rgb('84364a'), rgb('84364a')), rgb('e9e0cf'), KISI['cih']['ten']); b.restore()
    return b, dict(isik=900)
# ---- A11-A12: boş taht ve çocuk
def taht_(b):
    """Filmin tek tahtı; x ortası 0, ayağı y=880."""
    L = _L(b); [(b.altin(dik(x-20, 330, x+20, 860)), b.kontur(dik(x-20, 330, x+20, 860), 5), b.altin(daire(x, 306, 32)), b.kontur(daire(x, 306, 32), 5), b.boya(daire(x, 306, 12), c_), b.tel(daire(x, 306, 12), MUREKKEP, 3)) for x, c_ in ((-292, ZUMRUT), (292, ZUMRUT))]; ar = egri([(-272, 760, 's'), (-272, 400, 's'), (-180, 348), (0, 322), (180, 348), (272, 400, 's'), (272, 760, 's')]); b.altin(ar); b.kontur(ar, 7); ic = egri([(-232, 760, 's'), (-232, 428, 's'), (-150, 388), (0, 368), (150, 388), (232, 428, 's'), (232, 760, 's')]); b.boya(ic, LAL); b.desen(ic, cintemani(LAL), 0, 340, 1.3); b.yika(ic, MUREKKEP, .35, ton=(0, 340, 0, 760, AK)); b.kontur(ic, 5)
    [(b.boya(daire(x, y, 11), [LACIVERT, LAL, ZUMRUT][i % 3]), b.tel(daire(x, y, 11), MUREKKEP, 3)) for i, (x, y) in enumerate([(-190, 366), (-96, 346), (0, 340), (96, 346), (190, 366)])]; [(b.altin(q_), b.kontur(q_, 5)) for q_ in (egri([(-340, 596), (-250, 584), (-236, 612), (-246, 660, 's'), (-334, 660, 's')]), egri([(340, 596), (250, 584), (236, 612), (246, 660, 's'), (334, 660, 's')]))]
    o = egri([(-330, 720, 's'), (330, 720, 's'), (344, 880, 's'), (-344, 880, 's')]); b.altin(o); b.kontur(o, 7); m = egri([(-310, 660), (0, 640), (310, 660), (326, 720), (0, 742), (-326, 720)]); b.boya(m, NAR); b.desen(m, nokta(None, 30), 0, 0, 1.4); b.kontur(m, 5.5); [b.hat(firca([(-300+40*i, 760), (-300+40*i, 850)], 5, uc=(1, 1), us=.1), MUREKKEP, .5) for i in range(16)]
def _taht(b):
    b.boya(tum(), rgb('3c2f45')); d = dik(-100, -100, W+100, H+100); b.desen(d, cintemani(rgb('3c2f45'), rgb('5a4766')), 30, 0, 1.7); b.yika(d, MUREKKEP, .25, ton=(0, 0, 0, H, AK)); k = dik(-100, 900, W+100, H+100); b.boya(k, NAR); b.desen(k, saz(rgb('d9a25a'), LACIVERT), 0, 880, 1.5); b.kontur(dik(-100, 890, W+100, 912), 5, en=80)
    b.save(); b.tasi(1330, 0); taht_(b); b.restore(); b.yika(daire(1330, 900, 420, 40), MUREKKEP, .6, 20)
def taht(t, S):
    """Herkesin baktığı yer: boş taht. Çocuk kenarda, küçücük."""
    b = Tuval(S); a, e = s0('A11')-1.2, kel('A11', 'Ama'); u = sm(t, a, e+.6); b.save(); kamera(b, lerp(1100, 1032, u), lerp(500, 540, u), lerp(1.16, 1.0, u)); sakla(b, 'taht', _taht, 1.1)
    tahtaat(b, 560, 838, .78, yon=1); kisi(b, 380, 452+nef(t), .70, 1, 'musc', dict(bak=(.3, .45), gul=-.12, huz=.25, goz=goz_kirp(t, 9)), sag=dict(b=(60, 500), a=.3), alt='ayak', egil=.2, golge=(40, 20, .5, 26)); b.restore(); return b, dict(isik=lerp(1700, 1330, u))
def gozhiza(t, S):
    """Çocuğun göz hizası: büyüklerin yüzü kadraja girmez, yalnız elleri. Kaşıklı el havada, kime gideceği belli değil. Sonra büyükler silinir; çocuk sofranın önünde kalır, filmin adı."""
    b = Tuval(S); a, e = kel('A11', 'Ama')-.3, s1('A11'); q = kel('A11', 'Önce kime'); son = s0('B01')-1.3; ad = sm(t, e+.9, e+2.4); git = sm(t, e+.25, e+1.7); b.save(); kamera(b, lerp(960, 930, sm(t, a, e+1)), 540, lerp(1.0, 1.06, sm(t, a, e+1))); sakla(b, 'duz', _duz, 1.1)
    x = anah(t, [(a, .1), (kel('A11', 'babasının')-.1, .95), (q-.25, .2), (q+.75, .78), (e+.1, .42)]); H_ = (lerp(lerp(232, 392, x), 90, git), lerp(lerp(402, 352, x), 300, git)+5*math.sin(t*1.7))
    if git < 1:
        zemin_golgesi(b, 1700, -380+nef(t, 1), 2.25, -1, (-40, 26, .42, 24), 1-git); zemin_golgesi(b, 250, -420+nef(t), 2.35, 1, (46, 26, .42, 24), 1-git)
        b.kat(1-git) if git > 0 else None; kisi(b, 1700, -380+nef(t, 1), 2.25, -1, 'ibr', dict(bak=(.5, .2)), sag=dict(b=(60, 480), a=.3), alt='bagdas')
        kisi(b, 250, -420+nef(t), 2.35, 1, 'baba', dict(bak=(.5, .2)), sag=dict(b=(-84, 512), a=.35), sol=dict(b=H_, a=-.10+.07*math.sin(t*1.1), p='kalem', on=1, e=lambda w: tutulan(w, math.pi+.10, .95)), alt='bagdas'); b.restore() if git > 0 else None
    sini(b, 1000, 925, 1150, 96); kase(b, 1130, 850, 1.95); buhar(b, 1130, 770, t, .7, 240); b.yika(firca([(1420, 942), (1540, 966), (1700, 964)], 40, uc=(.4, .2)), SEPYA, .5, 9); kasik(b, 1660, 930, math.pi+.05, 1.55)
    if git > 0: b.yika(dik(-200, -200, W+200, H+200), MUREKKEP, .50*git); b.yika(daire(960, 120, 1300, 420), MUREKKEP, .35*git, 120)
    dx = lerp(-10, 16, x); b.save(); b.tasi(620+dx*.4, 800+nef(t)*1.5); b.olc(1.38); b.save(); b.tasi(0, 118); b.olc(.66); b.tasi(0, -160); sirt(b, 0, 0, 1., AK, alt='yok', bas_yok=True); b.restore(); sirt_bas(b, lerp(-.5, .9, x)*(1-git)-.2*git); b.restore(); b.restore()
    if ad > 0: yazi(b, 'ŞEHZADE MUSTAFA', 960, 250, 148, ad, 1-sm(t, son, son+1.), ara=9)
    return b, dict(isik=lerp(1000, lerp(300, 1650, ln(t, e+.8, son+.6)), sm(t, e, e+.6)))
# ---- tam boy perdeler: çadırlarda kullanılır
PRC = [(ZUMRUT, lambda: karanfil(SAFRAN, rgb('9cc08a'))), (LACIVERT, lambda: bulut()), (MOR, lambda: karanfil(HARDAL, CAGLA)), (rgb('8a5a3a'), lambda: nokta(None, 40)), (LAL, lambda: cintemani(LAL))]
def perde_kapi(b, i, ac, t, sl=.1, k=0.):
    """Ortadan ikiye açılan tam boy perde. k: karanlık."""
    c, D = PRC[i]; w = 1060*(1-ac); D = D()
    for yn in (1, -1):
        b.save()
        if yn < 0: b.tasi(W, 0); b.olc(-1, 1)
        perde(b, -60, 1010, -60, H+40, c, D, sl, ac, 9, t+(0 if yn > 0 else 1.3), w=6, tohum=3+i); b.restore()
    if k: b.yika(dik(-100, -100, W+100, H+100), MUREKKEP, k)
IPLIK = rgb('5a4332')                                                                       # kâğıdı oka bağlayan kaba keten iplik (al iplik kan gibi okunuyordu)
def ok_(b, x, y, s=1., kagit_=0., boy=330):
    """Ok; ucu (x,y), gövdesi +x yönünde. kagit_: gövdesine sarılı kâğıt. boy: gövdenin uzunluğu; tüyler hep sonda."""
    b.save(); b.tasi(x, y); b.olc(s); L = _L(b); f = boy-330; b.hat(firca([(0, 0), (boy-8, 0)], 9, uc=(1, 1), us=.05), rgb('a8743c')); b.tel(dik(20, -4.5, boy-8, 4.5), MUREKKEP, 2.4*L)
    for yn in (-1, 1): p = egri([(236+f, 3*yn, 's'), (256+f, 11*yn), (288+f, 15.5*yn), (318+f, 16*yn, 's'), (326+f, 12*yn, 's'), (318+f, 3*yn, 's')]); b.boya(p, rgb('d6c6a6') if yn < 0 else rgb('b9a682')); b.save(); b.kirp(p); b.yika(dik(296+f, -20, 330+f, 20), rgb('5a4630'), .7, 5); [b.hat(firca([(240+f+9*i, 3*yn), (251+f+9*i, 16*yn)], 1.7), MUREKKEP, .55) for i in range(9)]; b.restore(); b.kontur(p, 2.6*L)
    b.hat(firca([(boy-6, 0), (boy+4, 0)], 10, uc=(1, 1), us=.05), rgb('7a5230')); b.tel(dik(boy-6, -5, boy+4, 5), MUREKKEP, 2.4*L)
    b.hat(egri([(-6, 0, 's'), (30, -11), (38, 0), (30, 11)]))
    if kagit_ > 0:
        p = egri([(84, -13, 's'), (150, -14), (214, -13, 's'), (218, 0), (214, 13, 's'), (150, 14), (84, 13, 's'), (80, 0)]); b.boya(p, rgb('efddb4'), kagit_); b.save(); b.kirp(p); b.yika(dik(76, 2, 222, 18), SEPYA, .5, 4); b.restore(); b.kontur(p, 3*L, MUREKKEP, kagit_)
        for u in (104, 190): [b.hat(firca([(u+5*i-2, -14.5), (u+5*i+1, 0), (u+5*i-2, 14.5)], 3.4, uc=(.8, .8)), IPLIK, kagit_) for i in range(3)]; [b.hat(firca([(u+5, 13), (u+5+d*.5, 20), (u+5+d, 32)], 2.4, uc=(.9, .3)), IPLIK, kagit_) for d in (-9, 10)]
    b.restore()
k_ = kel
PLAN = [('kasiklar', PS, kasiklar, None), ('sofra1', k_('A03', 'Çocuk')-.35, sofra1, None), ('alk', k_('A05', 'kaşığı')-.55, alk, None), ('sofra2', k_('A05', 'kaşığı')+.72, sofra2, None), ('kirma', s0('A06')-.75, kirma, None), ('yerde', k_('A06', 'attı')+.55, yerde, None), ('pasa', s0('A07')-.9, pasa, None), ('kulmul', s0('A08')-.5, kulmul, None), ('yenikasik', s0('A09')-.5, yenikasik, None),
 ('rapor', s0('A10')-1.7, rapor, None), ('taht', s0('A11')-1.2, taht, dict(sure=1.2, x=900, y=330)), ('gozhiza', k_('A11', 'Ama')-.45, gozhiza, dict(sure=.8, erit=True))]
