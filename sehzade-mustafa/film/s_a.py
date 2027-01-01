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
    """Yukarıdan inen kol; (x,y) parmak ucunun yeri. u: 0 yok, 1 sofrada."""
    Y = lerp(-620, 0, u); b.save(); b.tasi(x, y+Y); b.olc(s*yon, s); ca, sa = math.cos(a), math.sin(a); bx, by = -92*ca+10*sa, -92*sa-10*ca; yen(b, (bx-560*ca+150, by-560*sa), (bx-290*ca+30, by-290*sa), (bx, by), 175, 84, c, D, .95, tohum=4, kol_agzi=ic); el(b, bx-10*ca, by-10*sa, a, 1.05, 'kalem', 1, ten, elde=e); b.restore()
def tutulan(q, a, s): kasik(q, 90-120*s*math.cos(a), 17-120*s*math.sin(a), a, s)           # sapı iki parmağın arasında
KAS = [(640, 790, math.pi-.22), (1010, 905, math.pi+.05), (1400, 800, math.pi+.20)]      # saplar babaya dönük
def yatay(b, x, y, s, yon, c, D, ic, ten, poz='kalem', e=None, a=0., tohum=8):
    """Yandan uzanan kol; (x,y) parmak ucunun yeri."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); b.don(a); b.tasi(-90, -17); yen(b, (-760, 300), (-360, 130), (-4, 4), 176, 84, c, D, .95, tohum=tohum, kol_agzi=ic); el(b, -12, 2, 0., 1.05, poz, 1, ten, elde=e); b.restore()
def kasiklar(t, S):
    b = Tuval(S); a1, a2, a3 = s0('A01'), s0('A02'), s0('A03'); m3 = kel('A03', 'Mustafa')-.2; yk = sm(t, a3-.6, m3); pz = 1-sm(t, PS+.35, kel('A01', 'Babasının')+.3); z = lerp(1.0, 1.05, sm(t, a1, a2))+.20*yk; z = z*(3.3/z)**pz; b.save(); kamera(b, lerp(lerp(960, 1225, yk), 960, pz), lerp(lerp(540, 700, yk), 200, pz), z)
    sakla(b, 'yakin', _yakin, 1.3); kx0, kx1 = 660, 1260; kp = dik(kx0-70, -100, kx1+70, 470); b.boya(kp, LAL); b.desen(kp, nokta(None, 30), 0, 0, 1.6); b.kontur(kp, 6, en=60); ic = dik(kx0, -100, kx1, 452); b.boya(ic, rgb('2c2622')); b.save(); b.kirp(ic); perde(b, kx0-20, kx1+20, -140, 430, ZUMRUT, karanfil(SAFRAN, rgb('9cc08a')), 1.7*perde_sal(t), 0, 7, t, w=5); kz = 1-sm(t, PS+.05, PS+1.5)
    if kz > 0: b.kat(kz); perde(b, kx0-20, kx1+20, -140, 430, LAL, cintemani(LAL), 1.7*perde_sal(t), 0, 7, t, w=5); b.restore()         # kancanın kırmızı perdesi aynı kıvrımlarla yeşile döner
    b.restore(); b.kontur(ic, 6, en=60); tahtaat(b, 1338, 513, .50, a=1.72)
    sini(b, 960, 880, 1120, 330); kase(b, 960, 690, 1.25); buhar(b, 960, 640, t, .7, 220); kafes_isik(b, 300, 560, 1300, 520, .8, .22, 5)
    u3 = kel('A01', 'üç')-.85; T = [(u3, u3+.8), (u3+.62, u3+1.42), (u3+1.24, u3+2.1)]; al = [kel('A02', 'birini aldı')-.1, kel('A02', 'uzattı')+.5, 1e9]; G = sm(t, a3-.5, m3+.3)
    for i, (x, y, r) in enumerate(KAS):
        if t > T[i][0]+.45 and t < al[i]+.35:
            L_ = lerp(1, 2.5, G) if i == 2 else 1; d = np.array([math.cos(r), math.sin(r)]); b.yika(firca([(x+8, y+16), (x-60, y+30+30*(L_-1)*.5), (x-190, y+30*(r-math.pi)*-3+24)] if L_ < 1.02 else [(x-170, y-10), (x+20, y+26), (x+130*L_, y+40+46*(L_-1)), (x+250*L_, y+64+80*(L_-1))], 46, bas=(.6, 1., .5, .2)), SEPYA, .55, 9); kasik(b, x, y, r, 1.45)
    for i, (x, y, r) in enumerate(KAS):                                                    # getiren el: hizmetkâr
        u = min(1, ln(t, T[i][0]-.35, T[i][0]+.45)) if t < T[i][0]+.5 else 1-ln(t, T[i][0]+.55, T[i][0]+1.05); u = u*u*(3-2*u)
        if 0 < u and t < T[i][1]+.4: el_koy(b, x+174*math.cos(r), y+174*math.sin(r), u, HARDAL, lale(NAR, ZUMRUT, HARDAL), KUM, KISI['kapici']['ten'], (lambda q, r=r: tutulan(q, r-1.9, 1.45/1.5/1.05)) if t < T[i][0]+.45 else None)
    sp = .92                                                                                # baba birini alır, Paşa'ya uzatır; sonra kendininkini alır
    m0, m1 = al[0]+.35, kel('A02', 'uzattı')+.05; gs = lambda x, y, r: (x+176*math.cos(r), y+176*math.sin(r)); K0, K1 = gs(*KAS[0]), gs(*KAS[1]); ME = (1010, 560)
    if t < al[1]+.35: u = sm(t, al[0]-.55, al[0]+.1); v = sm(t, m0, m1); w = sm(t, m1+.35, al[1]+.1); x, y = lerp(-420, K0[0], u), lerp(900, K0[1], u); x, y = lerp(x, ME[0]-90, v), lerp(y, ME[1], v)-60*math.sin(v*math.pi); x, y = lerp(x, K1[0], w), lerp(y, K1[1], w)
    else: u = sm(t, al[1]+.35, al[1]+1.0); x, y = lerp(K1[0], -420, u), lerp(K1[1], 760, u)
    e_ = None
    if al[0]+.35 <= t < m1+.25: e_ = lambda q: tutulan(q, lerp(math.pi-.22, math.pi+.06, sm(t, m0, m1)), sp)
    elif t >= al[1]+.35: e_ = lambda q: tutulan(q, math.pi+.05, sp)
    p1 = m1+.25; u = sm(t, kel('A02', 'sadrazamı')-.2, m1+.05)*(1-sm(t, p1+.1, p1+.8))
    if u > 0: yatay(b, lerp(2350, 1330, u), lerp(700, 566, u), 1.5, -1, LACIVERT, bulut(), SOMON, KISI['ibr']['ten'], 'kalem', (lambda q: kasik(q, 128, 14, -.06, sp)) if t >= p1 else None)
    if t > al[0]-.6 and t < al[1]+1.1: yatay(b, x, y, 1.5, 1, LAL, DB(), rgb('d8c49a'), KISI['baba']['ten'], 'kalem', e_)
    b.restore(); return b, dict(isik=lerp(500, 1300, sm(t, PS, a3)))
# ---- sofra: geniş
def sofra(t, S, ver=0., z=1., cx=960, cy=540, **k):
    """ver: babanın uzattığı kaşık. ye: yemek yiyenler. ia: Paşa'nın varlığı (F10'da silinir)."""
    b = k.get('b') or Tuval(S); b.save(); kamera(b, cx, cy, z); zemin(b, t, perde_sal(t)*.9); ye, ia = k.get('ye', 0.), k.get('ia', 1.); e1 = (lambda q: tutulan(q, math.pi+.08, .95)) if 0 < ver else None
    def yiyen(f, x, y, s, yon, ad, yz, g, eg=0.):
        """Kaşık kâseye iner, ağza kalkar."""
        h = ye*(.5-.5*math.cos(t*1.9+f)); ag = max(0, h-.86)/.14; yz = dict(yz); yz['agiz'] = .28*ag; yz['bak'] = (yz['bak'][0], yz['bak'][1]+.5*ye*(1-h)); kisi(b, x, y, s, yon, ad, yz, sag=dict(b=(lerp(110, lerp(210, 150, h), ye), lerp(500, lerp(430, 232, h), ye)), a=lerp(.1, lerp(.25, -.85, h), ye), p='kalem' if ye > .05 else 'dur', e=(lambda q: tutulan(q, lerp(math.pi-.15, math.pi+.75, h), .74)) if ye > .05 else None), golge=g, egil=eg+.35*ye*(1-h), **({'sol': k['sol_']} if ad == 'baba' and 'sol_' in k else {}))
    k['sol_'] = dict(b=(lerp(210, 330, ver), lerp(510, 352, ver)), a=-.06, p='kalem' if ver > 0 else 'dur', e=e1)
    yiyen(0., 400, 410+nef(t), .92, 1, 'baba', {**dict(bak=(.7, .15), gul=.2, goz=goz_kirp(t, 2)), **k.get('by', {})}, (46, 26, .42, 24), k.get('be', 0.))
    if ia > 0: b.kat(ia) if ia < 1 else None; yiyen(2.2, 1540, 425+nef(t, 1), .88, -1, 'ibr', {**dict(bak=(.5, .25), gul=.5, goz=goz_kirp(t, 5)), **k.get('iy', {})}, (-46, 26, .42, 24)); b.restore() if ia < 1 else None
    kisi(b, 985, 588+nef(t, 2), .76, k.get('cyon', -1), 'musc', {**dict(bak=(.2, .6), gul=-.15, goz=goz_kirp(t, 9)), **k.get('cyz', {})}, sag=dict(b=(60, 500), a=.3), golge=(-40, 20, .42, 20), alt='bagdas', egil=k.get('ce', 0.))
    tahtaat(b, 1250, 802, .58, a=1.78) if k.get('oy', 1) else None
    sini(b, 960, 975, 800, 130); kase(b, 930, 915, 1.05); buhar(b, 930, 870, t, .8); (b.yika(firca([(1060, 1002), (1180, 1030), (1290, 1030)], 34, uc=(.4, .2)), SEPYA, .5, 9), kasik(b, 1250, 1000, math.pi+.10, 1.1)) if not k.get('bos') and ver <= 0 else None
    for x_, al_ in k.get('kal', ()): b.yika(daire(x_, 1000, 120, 18), SEPYA, .5*al_, 9); b.kat(al_); kasik(b, x_-60, 992, .06, 1.1); b.restore()
    b.restore(); return b
def sofra1(t, S):
    """A03-A05: yemeyen çocuk; babası fark eder."""
    a = kel('A03', 'Mustafa'); f = kel('A05', 'fark'); g = sm(t, a-1.2, f); d = sm(t, f-.3, f+.3); return sofra(t, S, ye=sm(t, a-3, a-2)*(1-sm(t, f, f+.6)), z=lerp(1.0, 1.10, g), cx=lerp(960, 940, g), cy=lerp(540, 560, g), by=dict(bak=(lerp(.95, .6, d), .1), kas=.5*d, gul=.2), cyz=dict(bak=(.1, .8), cat=.25, gul=-.35), ce=.5, be=.4*d), dict(isik=700)
def alk(t, S):
    """Babanın eli üçüncü kaşığı sofradan alır."""
    a = kel('A05', 'Kaşığı'); b = Tuval(S); b.save(); kamera(b, 1270, 690, 1.32+.03*sm(t, a-1, a+1)); sakla(b, 'yakin', _yakin, 1.3); sini(b, 960, 880, 1120, 330); kase(b, 960, 690, 1.25); buhar(b, 960, 640, t, .7, 220); kafes_isik(b, 300, 560, 1300, 520, .8, .22, 5); x, y, r = KAS[2]; u = sm(t, a-.75, a+.12); w = sm(t, a+.24, a+.95); K_ = (x+176*math.cos(r), y+176*math.sin(r))
    if w <= 0: b.yika(firca([(x-170, y-10), (x+20, y+26), (x+190, y+50)], 46, bas=(.6, 1., .5, .2)), SEPYA, .55, 9); kasik(b, x, y, r, 1.45)
    yatay(b, lerp(lerp(300, K_[0], u), 1430, w), lerp(lerp(980, K_[1], u), 430, w), 1.5, 1, LAL, DB(), rgb('d8c49a'), KISI['baba']['ten'], 'kalem', (lambda q: tutulan(q, lerp(r, math.pi+.02, w), .97)) if w > 0 else None); b.restore(); return b, dict(isik=1200)
def sofra2(t, S):
    a = kel('A05', 'Kaşığı'); m = kel('A05', 'Mustafa'); v = sm(t, a+.4, a+1.3); ko = abs(math.sin(t*9))*(m-.05 < t < m+.45 or kel('A05', ' ye.') < t < kel('A05', ' ye.')+.35); return sofra(t, S, ver=.35+.65*v, z=lerp(1.14, 1.22, sm(t, a, s1('A05')+1)), cx=820, cy=570, by=dict(bak=(.75, .25), kas=.3, gul=.45, agiz=.3*ko), cyz=dict(bak=(.55, lerp(.5, -.35, v)), cat=.25, gul=-.3), be=.5+.4*v, ce=lerp(.4, -.5, v)), dict(isik=700)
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
    kisi(b, 960, 360+nef(t)*1.5, 1.72, 1, 'musc', dict(bak=(lerp(.15, .55, yu), lerp(lerp(.75, .55, q), -.35, yu)), cat=.4+1.8*kr*(1-.85*yu), gul=-1.2-1.4*kr, kas=-.3-.7*kr*(1-.2*yu), goz=(.95-.34*kr*(1-.7*yu))*goz_kirp(t, 9), huz=1.0*(1-kr)+2.3*yu), egil=.9*kr*(1-q)-.5*ge+1.1*fi*(1-yu), sol=dict(b=tuple(R1+(0, 0)), a=math.pi-.05+.30*q+.2*ge-1.1*fi, p='tut', y=-1, on=1, d=(232, lerp(430, 380, fi))), sag=dict(b=tuple(L1), a=-.05-.30*q-.2*ge+1.1*fi, p='tut', d=(-226, lerp(430, 380, fi))), ara=kaslar, alt='ayak', golge=(50, 34, .4, 30))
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
    b = Tuval(S); a, e = s0('A07'), s1('A07'); so = sm(t, kel('A07', 'senin')-.1, e+.3); z = 1+.06*sm(t, a-1, e+1); b.save(); kamera(b, 1000, 480, z); sakla(b, 'duz', _duz, 1.1); kafes_isik(b, 760, 60, 900, 760, .5, .34, 4); kon = .5+.5*math.sin(t*13) if a+.2 < t < e-.1 else 0
    kisi(b, 1120, 420+nef(t)*1.5, 1.48, -1, 'ibr', dict(bak=(lerp(.55, .15, so), .45), gul=lerp(.95, .05, so), kas=.45*(1-so)+.15, agiz=.34*kon*abs(math.sin(t*7.3)), goz=goz_kirp(t, 5)), sag=dict(b=(170+16*math.sin(t*1.7), 360-26*max(0, math.sin(t*2.3))), a=-.5-.15*math.sin(t*2.3), p='ver'), egil=.5+.35*math.sin(t*2.1)*(kon > 0), golge=(-60, 34, .42, 32)); b.restore()
    b.save(); b.tasi(-60*sm(t, a-1, e+1), 0); q = [(-40, 1120), (-60, 800), (60, 690), (240, 660), (420, 720), (500, 1120)]; b.tasi(40, 40); b.tasi(210, 640+nef(t)*1.5); b.save(); b.olc(1.14); b.save(); b.tasi(0, 118); b.olc(.66); b.tasi(0, -160); sirt(b, 0, 0, 1., alt='yok', bas_yok=True); b.restore(); sirt_bas(b, -.5); b.restore(); b.restore(); return b, dict(isik=1150)
def kulmul(t, S):
    """A08: çene kalkık."""
    a, e = s0('A08'), s1('A08'); ko = abs(math.sin(t*7.9))*(.5+.5*math.sin(t*12.1)) if (a+.1 < t < kel('A08', 'Ben kul')) or (kel('A08', 'Sen her') < t < e-.1) else 0; w = sm(t, kel('A08', 'bir de')-.2, kel('A08', 'kaşığı')+.3); b = Tuval(S); b.save(); kamera(b, 930, 500, 1+.08*sm(t, a-1, e+1)); yakin_kemer(b, t, 1010, 1.9)
    kisi(b, 900, 450+nef(t)*1.5, 1.95, 1, 'musc', dict(bak=(.75, -.55+.35*w), cat=1.5-1.0*w, kas=-.8+.1*w, gul=-2.1-.4*w, agiz=.34*ko, goz=(.86+.06*w)*goz_kirp(t, 9), huz=.3+1.9*w), egil=-.9-.25*w+.35*ko*math.sin(t*3.1), sag=dict(b=(lerp(60, 30, w), lerp(500, 330, w)), a=lerp(.3, -.5, w), p='dur'), golge=(60, 34, .42, 32)); b.restore(); return b, dict(isik=700)
# ---- A09: yeni kaşık
def yenikasik(t, S):
    """Yeni kaşık gelir; çocuk alır, çorbaya daldırır, yer."""
    a, e = s0('A09'), s1('A09'); c_ = kel('A09', 'Çocuk'); v = sm(t, a+.3, kel('A09', 'getirtti')+.2); al = sm(t, c_-.25, c_+.35); dl = sm(t, c_+.55, c_+1.05); ye = sm(t, c_+1.25, c_+1.95); don_ = sm(t, c_+2.6, c_+3.2); b = Tuval(S); b.save(); kamera(b, lerp(900, 980, al), 540, lerp(1.0, 1.07, ye)); yakin_kemer(b, t, 1180, 1.75); ver = al > .97
    P = [(70, 520), (245, 350), (236, 448), (88, 238)]; bx, by = P[0]
    for u, q in zip((al, dl, ye*(1-don_)), P[1:]): bx, by = lerp(bx, q[0], u), lerp(by, q[1], u)
    cig = .5+.5*math.sin(t*11); yz = dict(bak=(lerp(.5, .85, v), lerp(.55, -.75, sm(t, a+.5, a+1.2))*(1-al)+.45*al*(1-don_)-.5*don_), cat=.35*(1-al), gul=lerp(-.25, .45, al), kas=.3*al, goz=lerp(1.05, .8, ye*(1-don_))*goz_kirp(t, 9), agiz=.42*ye*(1-don_)+.10*don_*cig); ae = lerp(lerp(lerp(.3, -.1, al), .55, dl), -.75, ye*(1-don_)); ek = lerp(math.pi+.2, math.pi-.25, dl); ek = lerp(ek, 1.70, ye*(1-don_))
    kx, ky = lerp(-420, 672, v), 690-12*math.sin(t*1.3); ks = lambda q: kasik(q, 250, -6, math.pi+.05, .96)
    kisi(b, 1240, 430+nef(t)*1.5, 1.62, -1, 'musc', yz, sag=dict(b=(bx, by), a=ae, p='kalem' if al > .4 else 'dur', e=(lambda q: tutulan(q, ek, .92)) if ver else None), alt='ayak', golge=(-60, 34, .42, 32)); sini(b, 860, 1130, 1150, 190); kase(b, 800, 985, 1.5); buhar(b, 800, 930, t, .8, 230)
    g = sm(t, c_+.45, c_+1.1)
    if g < 1: b.save(); b.tasi(kx-760*g, ky+60*g); b.olc(1.5); yen(b, (-520, 210), (-330, 150), (-92, 2), 150, 76, LAL, DB(), .95, tohum=8, kol_agzi=rgb('d8c49a')); el(b, -100, 0, -.02, 1.05, 'kalem', 1, KISI['baba']['ten'], elde=None if ver else ks); b.restore()
    b.restore(); return b, dict(isik=800)
# ---- A10: rapor
def _masa(b): b.boya(tum(), rgb('6a4630')); d = dik(-100, -100, W+100, H+100); [kivrim(b, [(-100, 70+120*i+20*math.sin(i*2.)), (700, 90+120*i), (1400, 60+120*i), (W+100, 84+120*i)], 5, MUREKKEP, .35, uc=(.6, .6)) for i in range(10)]; b.yika(daire(960, 1180, 1500, 420), SEPYA, .5, 120)
def latin(b, x0, x1, y, h, tohum, u=1., c=MUREKKEP):
    """Soldan sağa akan batı el yazısı izi; okunmaz. Kemer, göbek, yukarı ve aşağı ilmek karışık."""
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
        if len(Q) > 2: L.append(firca(Q, h*.17, uc=(.6, .4), n=max(8, 8*len(Q)), us=.2)); uc = Q[-1]
        x += h*.62
    (b.hat(topla(L), c, .9) if L else None); return uc
RX, RY, RW, KT = 900, 84, 1180, 118                                                       # elçinin sayfası: orta, katlı üst kenar, en, kat payı
def rkat(b, kat, gizli=0., L=1.):
    """Sayfanın üst kenarı. kat 1: içe katlı; 0: açık, altından saklı satır çıkar. Film sonunda açılır."""
    c = math.cos(math.pi*(1-kat)); y2 = RY+KT*c; x0, x1 = RX-RW/2, RX+RW/2
    if c > 0: b.save(); b.tasi(0, 12*c); b.yika(dik(x0+4, RY, x1-4, y2+8), SEPYA, .5, 9); b.restore()
    p = egri([(x0, RY, 's'), (RX, RY-3), (x1, RY, 's'), (x1+10*(1-abs(c)), y2, 's'), (RX, y2+(5 if c > 0 else -5)), (x0-10*(1-abs(c)), y2, 's')]); b.boya(p, kar(rgb('efe2c6'), rgb('d8c49a') if c > 0 else rgb('fff2cf'), .75*max(0, c)+.25*(1-abs(c)))); b.save(); b.kirp(p)
    if c > .1: [b.yika(firca([(x0+110+190*q, RY+46*c), (x0+220+190*q, RY+42*c+5*math.sin(q*2.)), (x0+270+190*q, RY+48*c)], 15, uc=(.5, .3)), rgb('8a7a62'), .30, 5) for q in range(5)]           # arkadan seçilen mürekkep
    b.yika(dik(x0, RY-10*(c < 0), x1, RY+12), SEPYA, .35, 6); b.restore(); b.kontur(p, 4.4*L, SEPYA, en=100)
    if c < -.9 and gizli > 0: return latin(b, x0+96, x1-170, RY-KT*.40, 34, 61, gizli, MUREKKEP)
def rsayfa(b): kagit(b, RX, RY+740, RW, 1480, 0., rgb('efe2c6'), altin_=False)
RSY, RSZ, RMY = 226, .315, 640                                                            # küçük sofra resmi: üstü, ölçeği; ilk yazı satırı
def rapor(t, S):
    """A10: sofra, ıslak mürekkepli bir sayfanın resmi olur. Elçi yazar. Sayfanın üst kenarı katlıdır."""
    a, e = s0('A10'), s1('A10'); u = sm(t, a-1.7, a+.4); z = lerp(1, RSZ, u); b = Tuval(S); sakla(b, 'masa', _masa)
    if u > .02: b.kat(u); rsayfa(b); rkat(b, 1.); b.restore()
    k = (a, 'sofra_kucuk', S)
    if k not in SAK: q = sofra(a-1.7, S, cyz=dict(bak=(.5, -.5), gul=.4), ye=1., bos=1); SAK[k] = [i.withDefaultMipmaps() for i in q.resim()[:1]]+[q.yu[1].makeImageSnapshot().withDefaultMipmaps()]
    x0, y0 = lerp(0, RX-RSZ*W/2, u), lerp(0, RSY, u); b.save(); b.tasi(x0, y0); b.olc(z); b.kirp(dik(0, 0, W, H)); b.koy(SAK[k], 0, 0, S); b.restore(); b.kontur(dik(x0, y0, x0+W*z, y0+H*z), 5*u+.1, SEPYA, en=80)
    yaz_ = ln(t, a+.2, kel('A10', 'yazmış', 1)); uc = (420, RMY)
    for i in range(4): v = max(0, min(1, yaz_*4-i)); uc = latin(b, 430, 1370-60*(i == 3), RMY+78*i, 30, 31+i, v) if v > 0 else uc
    w2 = ln(t, kel('A10', 'Babası'), e-.1); uc = latin(b, 560, 1240, RMY+78*4+46, 40, 77, w2, rgb('7c1a1c')) if w2 > 0 else uc
    if u > .5: g = sm(u, .5, 1); b.save(); b.tasi(0, 700*(1-g)); el_yazan(b, uc[0]+4, uc[1]+2+4*math.sin(t*17), 1.5, rgb('3a3844'), None, rgb('e9e0cf'), KISI['cih']['ten']); b.restore()
    return b, dict(isik=900)
# ---- A12: at takımı. Büyük ata gelen, küçük ata da istenir
def _avlua(b):
    b.boya(tum(), rgb('cfe0dd'), ton=(0, 0, 0, 640, rgb('f4e6bd'))); dag(b, 41, 420, 70, rgb('a9bb9a'), rgb('dfe0ae'), 900, 1.4, 40); [servi(b, x, 700, h) for x, h in ((90, 420), (250, 330), (1830, 440))]; bulut_(b, 520, 150, .9)
    d = dik(-100, 560, W+100, 800); b.boya(d, rgb('ead9b0')); [(b.boya(q, rgb('8a6a52')), b.kontur(q, 5, en=50)) for q in (kemer(x, x+170, 590, 800, .5) for x in range(360, 1750, 250))]; b.kontur(dik(-120, 556, W+120, 802), 5, en=120); k = dik(-120, 536, W+120, 566); b.boya(k, LACIVERT); b.desen(k, bulut(), 0, 530, .4); b.kontur(k, 4, en=90)
    z = dik(-100, 800, W+100, H+100); b.boya(z, rgb('d9b982'), ton=(0, 800, 0, H, rgb('c79a62'))); b.kontur(dik(-120, 796, W+120, H+200), 5, en=120); r = rg(43); [b.tel(firca([(float(x), float(y)), (float(x)+float(w), float(y)+3)], 3), SEPYA, 1.6, .3) for x, y, w in zip(r.uniform(-40, 1900, 40), r.uniform(820, 1070, 40), r.uniform(40, 130, 40))]
def takim(t, S):
    """İbrahim Paşa'nın gözü atta; çocuğunki takımda."""
    a, c = s0('A12')-.9, kel('A12', 'Çocuk hemen'); b = Tuval(S); z = lerp(1.0, 1.08, sm(t, a, c)); b.save(); kamera(b, lerp(1010, 930, sm(t, a+1., c)), lerp(530, 560, sm(t, a+1., c)), z); sakla(b, 'avlua', _avlua, 1.12); g = .5+.5*math.sin(t*1.7)
    at(b, 930, 1050, 2.0, 1, 0., KIR, rgb('6a5f55'), 0., 0., bas=.05*math.sin(t*1.3)-.03, boyun=.03*math.sin(t*.9), t=t, ortu=LACIVERT, ortud=bulut(), dizgin=LAL, kulak=.3*math.sin(t*2.1), goz=goz_kirp(t, 7), eyer=True)
    for i, (x, y, rr, tc) in enumerate(()): yy = y+6*math.sin(t*1.3+i*.4); b.altin(daire(x, yy, rr)); b.boya(daire(x, yy, rr*.56), tc); b.kontur(daire(x, yy, rr), 3.4, en=20); (b.altin(daire(x-4, yy-4, 3+3*g)) if (int(t*1.5)+i) % 5 == 0 else None)
    kisi(b, 1712, 384+nef(t, 1), 1.14, -1, 'ibr', dict(bak=(.8, -.1+.25*math.sin(t*.8)), gul=1.0, kas=.35, goz=goz_kirp(t, 5)), egil=.25, sag=dict(b=(lerp(210, 226, g), lerp(330, 318, g)), a=-.35, p='ver'), alt='ayak', golge=(50, 24, .4, 24))
    tahtaat(b, 560, 920, .92, yon=1, a=-.06); kisi(b, 392, 566+nef(t, 2), .86, 1, 'musc', dict(bak=(.85, -.62), kas=.65, goz=1.12*goz_kirp(t, 9), gul=.05, agiz=.16*sm(t, a+1.2, a+2.)), sag=dict(b=(176, 430), a=.35, p='tut'), alt='ayak', egil=-.3, golge=(-30, 18, .4, 20)); b.restore(); return b, dict(isik=1250)
def banada(t, S):
    """Aynı takım, tahta ata: fazla büyük."""
    a, e = kel('A12', 'Çocuk hemen')-.25, s1('A12'); k = kel('A12', 'Bana da')-.25; b = Tuval(S); b.save(); kamera(b, lerp(960, 930, sm(t, a, e+1)), 540, lerp(1.0, 1.08, sm(t, a, e+1.2))); sakla(b, 'avlua', _avlua, 1.12); b.yika(tum(), rgb('7a5a3a'), .20); ko = .34*abs(math.sin(t*9))*(k+.15 < t < e+.1); q = sm(t, a+.1, k+.1); ku = ln(t, a+.35, k+.35)
    kisi(b, 560, 440+nef(t)*1.2, 1.66, 1, 'musc', dict(bak=(lerp(.85, .35, sm(t, k-.1, k+.3)), lerp(.75, -.35, sm(t, k-.1, k+.3))), kas=.3+.3*sm(t, k, k+.3), gul=.10+.75*sm(t, k+.3, e+.5), agiz=ko, goz=goz_kirp(t, 9)), sag=dict(b=(lerp(250, 300, q), lerp(330, 352, q)+6*math.sin(t*3)*(1-q)), a=lerp(-.5, .15, q), p='ver'), sol=dict(b=(lerp(230, 330, q), lerp(290, 322, q)), a=-.2, p='ver', on=1), alt='ayak', egil=.5*(1-sm(t, k-.1, k+.3)), golge=(-50, 30, .4, 28))
    ms = dik(820, 905, 1800, 1300, 16); b.boya(ms, rgb('a8743c')); b.kontur(ms, 6, en=90); b.yika(dik(820, 905, 1800, 940), SEPYA, .35, 8); tahtaat(b, 1290, 712, 2.02, kosum=yay_(ku, 1.3) if ku > 0 else 0.); b.restore(); return b, dict(isik=1290)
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
    """Boş taht, çocuk, yandan uzanan el. El çekilir; çocuk ardından bakar, filmin adı tahtın üstünde."""
    b = Tuval(S); a, e = s0('A11')-1.2, s1('A11'); oy, el_ = kel('A11', 'Oysa'), kel('A11', 'babasının'); ad = sm(t, e+.45, e+1.9); son = s0('B01')-1.3; b.save(); z = lerp(1.0, 1.05, sm(t, a, e)); kamera(b, lerp(1010, 950, sm(t, a, e+1.)), 540, z); sakla(b, 'taht', _taht, 1.1); d = sm(t, oy-.2, el_+.3); so = sm(t, kel('A11', 'O el')-.2, e+.3); gt = sm(t, e+.15, e+2.4)
    tahtaat(b, 1010, 838, .78, yon=-1); kisi(b, 800, 452+nef(t), .70, -1, 'musc', dict(bak=(lerp(-.4, .85, d), lerp(-.1, -.45, d)+.25*gt), gul=.10*d*(1-gt)-.12*gt, kas=.5*d, huz=.35*gt, goz=goz_kirp(t, 9)), sag=dict(b=(lerp(60, 246, d), lerp(500, 352, d)), a=lerp(.3, -.35, d), p='ver' if d > .05 else 'dur'), alt='ayak', egil=-.5*d+.35*gt, golge=(40, 20, .5, 26))
    if d > 0: x = lerp(-300, 440, d)+26*math.sin(t*.9)-760*gt; y = 420+lerp(0, 150, .5-.5*math.cos(so*6.0))*(so > 0)+10*math.sin(t*1.6); yatay(b, x, y, 1.9, 1, LAL, DB(), rgb('d8c49a'), KISI['baba']['ten'], 'uzat', a=.10*math.sin(t*1.1))      # kime gideceği belli değil
    b.restore()
    if ad > 0: b.yika(daire(960, 150, 900, 150), MUREKKEP, .42*ad, 70); yazi(b, 'ŞEHZADE MUSTAFA', 960, 196, 148, ad, 1-sm(t, son, son+1.), ara=9)
    return b, dict(isik=lerp(1330, lerp(300, 1650, ln(t, e+.4, son+.6)), sm(t, e, e+.6)))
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
def ok_(b, x, y, s=1., kagit_=0.):
    """Ok; ucu (x,y), gövdesi +x yönünde."""
    b.save(); b.tasi(x, y); b.olc(s); L = _L(b); b.hat(firca([(0, 0), (330, 0)], 9, uc=(1, 1), us=.05), rgb('a8743c')); b.tel(dik(20, -4.5, 330, 4.5), MUREKKEP, 2.4*L)
    for yn in (-1, 1): p = egri([(262, 0, 's'), (282, 26*yn), (330, 30*yn, 's'), (322, 0, 's')]); b.boya(p, LAL if yn < 0 else rgb('efe6d4')); b.kontur(p, 3*L); [kivrim(b, [(282+13*i, 2*yn), (292+13*i, 24*yn)], 1.8, a=.6) for i in range(3)]
    b.hat(egri([(-6, 0, 's'), (30, -11), (38, 0), (30, 11)]))
    if kagit_ > 0: p = egri([(120, -16), (176, -18), (182, 0), (176, 18), (120, 16), (114, 0)]); b.boya(p, rgb('f2e6cc'), kagit_); b.kontur(p, 3*L, MUREKKEP, kagit_); [b.hat(firca([(132+14*i, -16), (134+14*i, 16)], 3), NAR, kagit_) for i in range(3)]
    b.restore()
k_ = kel
PLAN = [('kasiklar', PS, kasiklar, None), ('sofra1', k_('A03', 'Mustafa')-.35, sofra1, None), ('alk', k_('A05', 'Kaşığı')-.55, alk, None), ('sofra2', k_('A05', 'Kaşığı')+.72, sofra2, None), ('kirma', s0('A06')-.75, kirma, None), ('yerde', k_('A06', 'attı')+.55, yerde, None), ('pasa', s0('A07')-.9, pasa, None), ('kulmul', s0('A08')-.5, kulmul, None), ('yenikasik', s0('A09')-.5, yenikasik, None),
 ('rapor', s0('A10')-1.7, rapor, None), ('takim', s0('A12')-1.0, takim, dict(sure=1.1, x=900, y=520)), ('banada', k_('A12', 'Çocuk hemen')-.25, banada, None), ('taht', s0('A11')-1.2, taht, dict(sure=1.2, x=900, y=330))]
