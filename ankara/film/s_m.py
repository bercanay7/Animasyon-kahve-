"""M: Tek taht. İlk göğün bezi katlanır, mektup olur; mektup tahta düşer; taht ortadan atar; yırtığın altından Timur'un kilimi çıkar."""
from ortak import *
import s_l, s_cd
from s_l import oturan
KAG = rgb('efe2c4'); MUR = rgb('3a2a2a')
def _brk(c, col, k=rgb('4a2c1c')): return lambda b: bork(b, True, col, k, 92, .74)
KIM.update(sahruh=dict(y=dict(sakal=rgb('4a2e22'), sakalt='sivri', sboy=.55, biyik=1., ten=rgb('d8a678'), en=1.04, burun=1.05, goz=.88, kas=.2, tohum=62), bas=lambda c: bork(c, True, rgb('f0e6d0'), rgb('2f5f68'), 94, .70), kaf=rgb('2f6f78'), kusak=SAFRAN, desen='cinte'))
_OG = (('24505a', dict(sakal=rgb('3a2418'), sakalt='kisa', sboy=.5, en=1.12, goz=.85, burun=.95, ten=rgb('cf9a6c'))), ('3c6a72', dict(sakal=rgb('5a3a26'), sakalt='sivri', sboy=.5, en=1.0, goz=.9, ten=rgb('d9a87c'))), ('557d80', dict(sakal=rgb('8a5232'), sakalt='kisa', sboy=.4, en=1.08, goz=.86, burun=1.1, ten=rgb('c98f64'))), ('2f5d58', dict(sakal=rgb('2e201c'), sakalt='yok', biyik=1.1, en=.96, goz=.95, ten=rgb('dcb08a'))))
_TR = (('86a09c', 0), ('6d8f92', 1), ('9aaca2', 2), ('5f8480', 3))
for i, (k, y) in enumerate(_OG): KIM[f'ogul{i}'] = dict(y=dict(y, tohum=70+i), bas=_brk(None, rgb('efe4cc')), kaf=rgb(k), kusak=ALTIN)
for k, i in _TR: KIM[f'torun{i}'] = dict(y=dict(sakal=rgb(('4a2e20', '2e1e18', '6a4028', '3a261c')[i]), sakalt='yok', biyik=0., en=(1.10, 1.04, 1.12, 1.08)[i], burun=.7, goz=1.18, kas=.2, ten=rgb(('e6bb92', 'd8a47c', 'e2b48c', 'cf9a70')[i]), tohum=80+i), bas=_brk(None, rgb(('e9d9b8', 'dfe6e0', 'efdcc0', 'e6dcc6')[i]), rgb(k)), kaf=rgb(k), kusak=SAFRAN)
def T0(): return z_('M01')-1.75
def T_in(): return z_('M01')+.10                                                            # ok ucu tahtın önünde
def T_ac(): return kel('M01', 'Timur')-.45
def T_cev(): return kel('M01', 'Kardeşlerini')-.55                                          # mektup döner, arkasından Mehmed
def T_at(): return z_('M02')-.35
def T_gol(): return kel('M02', 'Bir')-.15
def T_yir(): return kel('M02', 'sığmaz')-.05
def T_ac2(): return s_('M02')+.25                                                            # yırtığın altından ders odası: üç çocuk, bir kitap
def T_yir2(): return s_('M05')+.75                                                           # oda da kitabın ortasından yırtılır
def T_ac3(): return s_('M05')+1.45
def T_m3(): return T_ac3()+1.1                                                                # yırtık kapandı, yalnız kilim
def T_sch(): return kel('M03', 'Schiltberger')-.45
def T_yaz(): return kel('M03', 'Şöyle')-.35
def T_dag(): return s_('M03')+.20
SAL = isik_((-.42, -.74, .54), (1.22, 1.06, .82), (.30, .30, .34), (.14, .09, .05), [(960, 330, 420, 620, (.42, .34, .20)), (330, 300, 260, 380, (.30, .20, .10)), (1590, 300, 260, 380, (.30, .20, .10))], None, 1.06, ruz=.35)
KLM = isik_((-.46, -.72, .54), (1.24, 1.08, .84), (.32, .32, .36), (.12, .08, .05), [(960, 380, 500, 800, (.30, .22, .12))], None, 1.05, ruz=.3)
# ---- katlanan bez
UC = (1920., 540.); ACI = (45., 22.5, 11.25)
def _yari(k, z, dis):
    """k. katın çizgisinin üstünde (z=-1) ya da altında (z=1) kalan yarı düzlem; dis: katlanan taraf."""
    a = math.radians(ACI[k]); d = np.array([-math.cos(a), z*math.sin(a)]); n = np.array([-math.sin(a)*1., z*math.cos(a)*1.])*(1 if False else 1); n = np.array([d[1]*0, 0.]) if False else np.array([math.sin(a), z*math.cos(a)]); p = np.array(UC); s = 1 if dis else -1; A, B = p-d*400, p+d*3200; return yol([tuple(A), tuple(B), tuple(B+n*s*3200), tuple(A+n*s*3200)], True)
def _katM(k, z, c):
    a = math.radians(ACI[k]); d = np.array([-math.cos(a), z*math.sin(a)]); n = np.array([math.sin(a), z*math.cos(a)]); M = np.outer(d, d)+c*np.outer(n, n); p = np.array(UC); q = p-M@p; m = skia.Matrix(); m.setAll(M[0, 0], M[0, 1], q[0], M[1, 0], M[1, 1], q[1], 0, 0, 1); return m
_SATR = [s_a.satir(60, 1800, 110+74*i, 700+i, 1.1) for i in range(13)]
def kagit(b, h=20, yazi_=1.): b.parca(dik(-2, -2, 1922, 1082), KAG, 'keten', h, 26, 5, dokuH=.4); [[b.ip(yol(w), MUR, 5, .8*yazi_, 1.4, .5) for w in L] for L in _SATR] if yazi_ > 0 else None
def katli(b, im, S, u):
    """u 0→3: kare üç katta ok ucuna döner. im: katlanan karenin resmi."""
    def durum(k):
        if k == 0: b.save(); b.kirp(dik(0, 0, 1920, 1080)); (b.koy(im, 0, 0, S) if im else kagit(b)); b.restore(); return
        b.save(); [b.kirp(_yari(k-1, z, False)) for z in (-1, 1)]; durum(k-1); b.restore(); [kanat(k, z, -1.) for z in (-1, 1)]
    def kanat(k, z, c):
        b.save(); b.ekle(_katM(k-1, z, c if abs(c) > .03 else .03)); b.kirp(_yari(k-1, z, True))
        if c > 0: durum(k-1)
        else: P = {1: [(1380, 0), (1920, 0), (1920, 540)], 2: [(616, 0), (1380, 0), (1920, 540)], 3: [(0, 0), (616, 0), (1920, 540), (0, 158)]}[k]; P = [(x, y if z < 0 else 1080-y) for x, y in P]; q = yol(P, True); b.parca(q, KAG, 'keten', 18+8*k, 14, 6, dokuH=.4); b.save(); b.kirp(q); [[b.ip(yol(w), MUR, 5, .7, 1.2, .5) for w in L] for L in _SATR if (L[0][0][1] < 560) == (z < 0)]; b.restore(); b.kordon(q, kar(KAG, KAHVE, .35), 5, met=0)
        if abs(c) < .98: b.boya(tum(), (30, 14, 8), .34*(1-abs(c)), 1)
        b.restore()
    k = min(3, int(u)+1); f = sm(u-(k-1), 0, 1)
    if f <= 0 and k > 1: durum(k-1); return
    if f >= 1: durum(k); return
    b.save(); [b.kirp(_yari(k-1, z, False)) for z in (-1, 1)]; durum(k-1); b.restore(); [kanat(k, z, math.cos(math.pi*f)) for z in (-1, 1)]
_IM = {}
def son_gok(S):
    """L'nin son karesi: filmin ilk göğü, tepesi, atlısı."""
    if S not in _IM: b = Bez(S); s_l.l5(b, T0()); _IM[S] = b.resim()
    return _IM[S]
# ---- Mehmed'in divanı
def _divan(b):
    otag_ici(b, rgb('2f6a58'), rgb('7a2436'), 5, 800, renk2=rgb('24506a'), bos=(2,)); b.parca(egri([(690, 60, 's'), (1230, 60, 's'), (1290, 420), (1330, 806, 's'), (590, 806, 's'), (630, 420)]), rgb('8a2434'), 'kadife', 14, 40, 22, kal=1.2)
    for z in (-1, 1): [b.kivrim([(960+z*(40+50*i), 70), (960+z*(50+62*i), 420), (960+z*(54+72*i), 800)], 24, 12) for i in range(5)]; b.kordon(egri([(960+z*270, 60), (960+z*330, 420), (960+z*370, 806)], False), ALTIN, 10, h=5); fener(b, 960+z*630, 330, 1.05, 1.) if 'fener' in globals() else None
def fig_son(t): return kel('M01', 'ayıplayan')
NOB = ((300, 960, .98, 1, rgb('7a3a44'), dict(sakal=rgb('4a3024'), sakalt='top', sboy=.6, ten=rgb('d09a70'), en=1.06, tohum=91)), (1636, 960, 1.0, -1, rgb('35507a'), dict(sakal=rgb('b8aa98'), sakalt='sivri', sboy=.7, yas=.9, ten=rgb('d9a884'), en=.95, burun=1.2, tohum=92)))
def divan(b, t, golge=0., kac=0.):
    """Taht, üstünde yeşil kaftan; iki yanında iki vezir. golge 0-1: ikinci gölge oturur."""
    bas(b, 'm_divan', _divan, 1.3); tit = 5*math.sin(t*46)*sm(t, T_yir()-.5, T_yir()); b.save(); b.tasi(tit, 0); taht(b, 960, 900, 1.22, rgb('a3202c'), h=40)
    u, v = okur(t); kx = -92*golge; dn = konus(t, kel('M02', 'Bir'), s_('M02')); gb = sm(t, T_in()-.55, T_in())*(1-sm(t, T_ac(), T_ac()+.3))
    if golge > 0: golge_otur(b, lerp(1330, 1078, golge), 900, 1.2, t, yay(t, T_gol(), T_gol()+.9, .8))
    if t < T_ac()+.2 or t > T_at()+.1: oturan(b, 'mehmed', 960+kx, 900, 1.2, 1, dict(bak=(.25+.5*golge-.2*gb, .85*gb+.05), kas=.2+.5*gb+.2*golge, cat=.25+.55*golge, goz=1.05*kirp_goz(t, T0()+1.1, T_in()+.75, T_at()+.9, T_gol()+1.5), agiz=dn) | soru_(t), t=YT[0] or t, egil=-.05*golge, bas=.05*gb+.03*math.sin(t*1.2), h=84)
    b.restore()
    for i, (x, y, s, yo, kf, yk) in enumerate(NOB):
        o = dict(yk, bak=(lerp(.7, .8, gb), .75*gb+.1), kas=.3+.4*golge+.3*gb, goz=kirp_goz(t, T_in()+.5+i*.3, T_gol()+.9+i*.4)); adam(b, x, y, s, yo, kf, kusak=ALTIN, yuzk=o, baslik=lambda c, i=i: sarik(c, -2, -72, 128, 84, KEMIK, (rgb('7a3a44'), rgb('35507a'))[i], tepeh=54, n=4, tohum=91+i), kol1=((-30, 78), (44, 104)), kol2=((36, 76), (10, 112)), t=t, bas=.05*gb+.03*math.sin(t*1.1+i), tohum=91+i)
def golge_otur(b, x, y, s, t, g=1.):
    """İkinci gölge: bir kardeşin biçimi; yüzü, rengi yok."""
    f = Bez(b.S, saydam=True); f.save(); kamera(f, *dkam(t)); f.tasi(0, y); f.olc(1, max(.03, g)); f.tasi(0, -y); oturan(f, 'suleyman', x, y, s, -1, dict(goz=.02), t=t, h=96, egil=.04); f.restore(); f.pusla((34, 26, 58), 1.); b.save(); b.kat(.86*sm(g, .02, .42)); [c.resetMatrix() or c.scale(b.S, b.S) for c in b.k]; b.koy(f.resim(), 0, 0, b.S); b.restore(); b.restore()
def okur(t): u = sm(t, T_cev(), T_cev()+.55); return u, sm(t, kel('M01', 'sığmaz')-.15, kel('M01', 'sığmaz')+.2)
def dkam(t):
    A = _dkam(t); T = YT[0]
    if T is None: return A
    u = sm(T, y0('M02')-.7, ykel('M02', 'Cevabı')-.1)*(1-sm(T, ykel('M02', 'Bir')-.45, ykel('M02', 'iki')+.1)); q = ln(T, y0('M02')-.7, ykel('M02', 'Bir')); return lerp(A[0], 978, u), lerp(A[1], 420, u), lerp(A[2], 1.95+.18*q, u)       # soru sorulur: yüzüne yaklaşırız; cevapta geri açılır, gölge girer
def soru_(t):
    """Yeni kurgu, soru anı: baktığı yer sola (sorana), sonra yere, sonra karşıya."""
    T = YT[0]
    if T is None: return {}
    a, c = ykel('M02', 'kardeşlerini'), ykel('M02', 'Cevabı')
    if T > ykel('M02', 'Bir')+.2: return {}
    k = sm(T, a-.1, a+.2)*(1-sm(T, a+.75, a+1.0)); y = sm(T, a+.75, a+1.05)*(1-sm(T, c-.05, c+.2)); return dict(bak=(.25-1.1*k, .05+.95*y), kas=.2+.35*y, cat=.25+.35*sm(T, c, c+.3), goz=1.05*kirp_goz(T, y0('M02')-.3, a+.8, c+.02), agiz=0)
def _dkam(t):
    K = [(T0(), (960, 600, 1.35)), (T_in()-.1, (960, 560, 1.0)), (T_ac()+.1, (960, 590, 1.10)), (T_cev()-.05, (960, 600, 1.12)), (T_cev()+.24, (960, 600, 1.12)), (T_cev()+.25, (960, 540, 1.0)), (T_at()+.20, (960, 520, 1.07)), (T_at()+.21, (960, 440, 1.7)), (T_at()+1.1, (960, 556, 1.06)), (T_gol(), (1000, 552, 1.08)), (T_yir(), (985, 520, 1.20)), (T_ac2()+.9, (960, 540, 1.24))]
    for (a, p), (c, q) in zip(K, K[1:]):
        if t < c: u = sm(t, a, c); return tuple(lerp(x, y, u) for x, y in zip(p, q))
    return K[-1][1]
def ucan(t):
    """Ok ucunun yeri: (x, y, ölçek, açı)."""
    a = T0()+.95; u = sm(t, a-.25, T_in()); w = ln(t, a-.25, T_in()); x = lerp(960, 960, w)+520*math.sin(w*math.pi)*(1-w*.2)*(1 if w < .5 else 1); y = lerp(540, 738, u)-240*math.sin(w*math.pi)*(1-w); z = math.exp(lerp(0, math.log(.17), sm(w, 0, .75))); an = lerp(0, math.pi*.5, sm(w, .1, .35))-lerp(0, 0, w)+math.pi*sm(w, .30, .95)*1.0; an = -.5*math.sin(w*math.pi*1.0)-.05*sm(w, .45, 1.)+.10*math.sin(max(0, t-T_in())*26)*math.exp(-6*max(0, t-T_in())); return x, y, z, an
def okucu(b, t, S):
    x, y, z, a = ucan(t); b.save(); b.tasi(x, y); b.don(a); b.olc(z); b.tasi(-1100 if z < .9 else lerp(-960, -1100, sm(z, .99, .7)), -540); katli(b, son_gok(S), S, 3*ln(t, T0(), T0()+1.0)); b.restore()
def sayfa(b, t, S):
    """Açılan mektup: solda yazan Şahruh, sağda iğneyle akan satırlar."""
    a = ln(t, T_ac(), T_ac()+.62); g = 1-(1-a)**2.4; x, y, z, an = ucan(T_ac()); c = T_cev(); fl = ln(t, c, c+.5); k = math.cos(math.pi*fl); s = lerp(z, .92, g); s = lerp(s, .45, sm(t, c, c+.5)); X, Y = lerp(960, 960, g), lerp(y-80, 540, g); Y = lerp(Y, 806, sm(t, c, c+.5)); at_ = ln(t, T_at()+.24, T_at()+.62); s = math.exp(lerp(math.log(s), math.log(1.35), sm(t, T_at()-.12, T_at()+.20))); Y = lerp(Y, 540, sm(t, T_at()-.12, T_at()+.20))+1500*at_**1.7
    e = 4*math.sin(t*1.7)*(fl >= 1)
    if k < 0 and t < T_at()+.24:
        for z_ in (-1, 1): hx, hy = X+z_*1920*s*.5*abs(k), Y+e; kol(b, [(960+z_*236, 560), (960+z_*(470 if s < .5 else 600), 720), (hx+z_*8, hy+60)], 128, 88, KIM['mehmed']['kaf'], h=30, ten=KIM['mehmed']['y'].get('ten', TEN), els=.6, a=math.pi if z_ > 0 else 0.)
    b.save(); b.tasi(X, Y+e); b.don(lerp(an, 0, g)+.05*math.sin(t*1.1)*(fl >= 1)*.4-.22*at_); b.olc(s*math.copysign(max(.03, abs(k)), 1), s); b.tasi(-960, -540)
    if k > 0:
        u = 3*(1-g)
        if u > .02: katli(b, None, S, u)
        else:
            al = sm(t, T_ac()+.54, T_ac()+.95); kagit(b, 60, 1.) if al < 1 else None; b.kat(al); _mektup_yuz(b, t); b.restore()
    else: b.parca(dik(-14, -14, 1934, 1094), KAG, 'keten', 60, 10, 4); b.save(); b.kirp(dik(0, 0, 1920, 1080)); b.koy(son_gok(S), 0, 0, S); b.restore(); [b.kivrim(P, 26, z_*14) for P, z_ in (([(1920, 540), (616, 0)], 1), ([(1920, 540), (616, 1080)], 1), ([(1920, 540), (0, 158)], -1), ([(1920, 540), (0, 922)], -1))]; b.kordon(dik(-2, -2, 1922, 1082), kar(KAG, SAFRAN, .4), 9, met=0)
    b.restore()
    if k < 0 and t < T_at()+.24:                                                           # kenarı tutan parmaklar
        for z_ in (-1, 1): el(b, X+z_*(1920*s*.5*abs(k)+6), Y+64+e, math.pi if z_ > 0 else 0., 2.3, KIM['mehmed']['y'].get('ten', TEN), True, 96, yon=-z_)
_YAZ = [s_a.satir(900, 1790, 250+92*i, 740+i, 1.35) for i in range(7)]
def _sayfa_z(b):
    kagit(b, 60, 0); b.kordon(dik(46, 46, 1874, 1034, 12), KIZIL, 6, met=0); b.kordon(dik(64, 64, 1856, 1016, 8), ALTIN, 8); [gunes_(b, x, y, 34, ALTIN, None, 12, 70) for x in (110, 1810) for y in (110, 970)]
    a = _kem(0); b.parca(_kem(26), ALTIN, 'sirma', 66, 12, 8, ol=.7); b.parca(a, rgb('24506a'), 'atlas', 62, 14, 4); b.save(); b.kirp(a); [gunes_(b, 180+120*i+60*(j % 2), 190+130*j, 26, rgb('5f96a0'), None, 12, 66) for i in range(6) for j in range(6)]; b.restore()
def _kem(d): return egri([(130-d, 950+d, 's'), (130-d, 380), (250-d*.7, 200-d*.6), (470, 110-d), (690+d*.7, 200-d*.6), (810+d, 380), (810+d, 950+d, 's')])
def _mektup_yuz(b, t):
    bas(b, 'm_sayfa', _sayfa_z); b.save(); b.kirp(_kem(0)); y0 = kel('M01', 'Şahruh'); N = [w for L in _YAZ for w in L]; u = ln(t, y0-.15, T_cev()-.05)*len(N); i = min(len(N)-1, int(u)); f = min(1., u-i); W_ = N[i]; m = max(1, int(round(f*(len(W_)-1)))); ux, uy = W_[m] if u < len(N) else N[-1][-1]
    yarim(b, 'sahruh', 440, 410+4*math.sin(t*1.5), 1.05, 1, .05+.03*math.sin(t*1.6), uz=640, bak=(.8, lerp(.1, .6, ln(uy, 250, 800))), kas=.35, cat=.45, agiz=0, goz=kirp_goz(t, y0+.4, y0+1.4)); b.restore()
    for j, P in enumerate(N[:i+1]):
        q = P if j < i else P[:m+1]
        if len(q) > 1: b.ip(yol(q), MUR, 9, 1., 2.2, .5)
    q = 7*math.sin(t*15)*(u < len(N)); hx, hy = 800+q, 800+.5*q; kol(b, [(600, 700), (640, 880), (hx+6, hy+40)], 124, 84, KIM['sahruh']['kaf'], h=110, ten=KIM['sahruh']['y']['ten'], els=2.5, a=-.7, tut=True); px, py = hx+74, hy-46; b.parca(serit([(px, py), (hx-20, hy+90)], [5, 17]), rgb('8a5a30'), 'iplik', 128, 6, 5, aci=1.); b.parca(serit([(px, py), (px-13, py+19)], [3, 10]), MUR, 'atlas', 130, 4, 3)
    b.ip(yol(ornek([(px, py), (lerp(px, ux, .4), max(py, uy)+46+14*math.sin(t*6)), (lerp(px, ux, .85), lerp(py, uy, .8)+30), (ux, uy)], 40)), MUR, 6, 1., 3., .5) if u < len(N) else None
def okuyan(b, t):
    """Tahtta Mehmed, yakından; mektubun üstünden bakar."""
    bas(b, 'm_yak', _yakin, pay=60); u, v = okur(t); e = kel('M01', 'Kardeşlerini'); o = t-T_cev(); gz = .55*math.sin(o*5.2)*(1-v); yarim(b, 'mehmed', 960, 292+4*math.sin(t*1.4), 1.12, 1, .03*math.sin(t*1.1)+.03*(1-v), uz=800, bak=(gz*(1-v)+.05, lerp(.85, .02, v)), kas=.15+.25*sm(t, e, e+.3)-.25*v, cat=.35+.55*v, goz=(1.0+.06*v)*kirp_goz(t, e+.7, kel('M01', 'sığmaz')-.1, T_at()+.1), agiz=0)
def _yakin(b):
    b.parca(tum(), rgb('8a2434'), 'kadife', 4, 1, 0, kal=1.3); [b.kivrim([(60+150*i, -60), (50+152*i, 500), (60+150*i, 1140)], 34, 18) for i in range(13)]; b.save(); b.tasi(960, 1420); b.olc(2.75); taht(b, 0, 0, 1., rgb('a3202c'), h=30); b.restore()
def m12(b, t, S):
    c = T_cev()
    if c-.12 <= t < c+.40:                                                                  # mektup dönerken tahta yaklaşırız, arkasından Mehmed belirir
        u = ln(t, c-.12, c+.40)**1.6; b.save(); kamera(b, 960, lerp(600, 470, u), 1.12*(2.2/1.12)**u); divan(b, t, sm(t, T_gol()+.05, T_gol()+1.05)); b.restore(); al = sm(t, c+.12, c+.40)
        if al > 0: g = Bez(S); g.save(); kamera(g, 960, 540, 1.); okuyan(g, t); g.restore(); b.koy(g.resim(), 0, 0, S, al)
    elif c+.25 <= t < T_at()+.21: b.save(); kamera(b, *dkam(t)); okuyan(b, t); b.restore()
    else: b.save(); kamera(b, *dkam(t)); divan(b, t, sm(t, T_gol()+.05, T_gol()+1.05)); b.restore()
    if T0()+.9 <= t < T_ac(): okucu(b, t, S)
    elif T_ac() <= t < T_at()+.6: sayfa(b, t, S)
# ---- tahtın ortasından geçen yırtık
def _dis_cizgi():
    r = _r(361); Y = np.linspace(-120, 1200, 34); return [(962+(16 if i % 2 else -15)+r.uniform(-8, 8), y) for i, y in enumerate(Y)]
def yirtik(b, im, S, t, ty=None, ta=None):
    """Kare tahtın ortasından ikiye ayrılır; iplikler gerilir, kopar."""
    ty = T_yir() if ty is None else ty; ta = T_ac2() if ta is None else ta
    k_ = ln(t, ty, ty+.17); a = yay(t, ty+.15, ty+.42, 1.6)*.018+sm(t, ty+.35, ta)*.010; g = ln(t, ta, ta+1.05); g = g*g*(3-2*g); a += .10*g; dx = 1180*g**1.5; C = _dis_cizgi(); L = []; yk = sm(t, ty+.15, ty+.40)          # yırtık tepeden aşağı yürür, sonra kenarlar kalkar
    inen = lambda: (b.save(), b.kirp(dik(-2100, -500, 4100, lerp(-60, 1160, k_) if k_ < 1 else 3000)))
    for z in (-1, 1):
        b.save(); b.tasi(960+z*dx, 1260); b.don(z*a); b.tasi(-960, -1260); p = yol(C+[(960+z*2400, 1300), (960+z*2400, -400)], True); q = _p(Color=renk((0, 0, 0), .5*yk), MaskFilter=bul(26)); b.C.drawPath(yol([(x-z*16, y+10) for x, y in C]+[(960+z*200, 1300), (960+z*200, -400)], True), q); b.save(); b.kirp(p); b.koy(im, 0, 0, S); b.restore(); kaldir(b, p, 30*yk) if yk > 0 else None; r = _r(362, z+1); T = skia.Path()
        for (x0, y0), (x1, y1) in zip(C, C[1:]):
            for k in range(3): v = k/3; x, y = lerp(x0, x1, v), lerp(y0, y1, v); l = r.uniform(12, 44); T.moveTo(x, y); T.quadTo(x-z*l*.5, y+r.uniform(-6, 8), x-z*l, y+r.uniform(-4, 16))
        inen(); b.ip(T, KEMIK, 3., 1., 2., .5); b.kordon(yol(C), kar(KEMIK, KAHVE, .3), 5, met=0); b.restore(); m = skia.Matrix(); m.preTranslate(960+z*dx, 1260); m.preRotate(math.degrees(z*a)); m.preTranslate(-960, -1260); L.append([tuple(np.array([m.mapXY(x, y).x(), m.mapXY(x, y).y()])) for x, y in C]); b.restore()
    inen()
    for i in range(4, 30, 3):                                                              # hâlâ tutan iplikler
        (x0, y0), (x1, y1) = L[0][i], L[1][i]; d = x1-x0
        if d < 120+60*(i % 4): b.ip(yol([(x0-20, y0), ((x0+x1)/2, (y0+y1)/2+6), (x1+20, y1)]), KIZIL if i % 2 else KEMIK, 4.2, 1., 3., .5)
    b.restore()
# ---- Timur'un kilimi
def KP(u, v): w = v*.62+v*v*.38; return 960+(u-.5)*lerp(1330, 1880, w), lerp(424, 1030, w)
def dortgen(u0, u1, v0, v1, n=6): return [KP(lerp(u0, u1, k/n), v0) for k in range(n)]+[KP(u1, lerp(v0, v1, k/n)) for k in range(n)]+[KP(lerp(u1, u0, k/n), v1) for k in range(n)]+[KP(u0, lerp(v1, v0, k/n)) for k in range(n)]
US = (0, .25, .5, .75, 1.); VS = (0, .47, 1.)
def _klm_yer(b):
    otag_ici(b, rgb('1f4a56'), rgb('5a2a3a'), 6, 400, renk2=rgb('2a3a5e')); b.parca(dik(-400, 398, 2400, 1500, 0), rgb('3a2a30'), 'kece', 6, 20, 6); b.kordon(yol([(-400, 400), (2400, 400)]), ALTIN, 9, h=4)
def _kilim(b):
    q = lambda a, c, d, e: yol(dortgen(a, c, d, e), True); b.parca(q(0, 1, 0, 1), rgb('8a2f26'), 'kece', 20, 16, 8); b.parca(q(.025, .975, .045, .965), rgb('1f5a62'), 'kece', 24, 10, 6); b.parca(q(.065, .935, .115, .905), rgb('b0563a'), 'kece', 28, 10, 6)
    for i in range(24):
        for v in (.08, .935): u = .045+.0396*i; x, y = KP(u, v); s = 13+9*v; p = yol([(x-s*1.3, y), (x, y-s*.8), (x+s*1.3, y), (x, y+s*.8)], True); b.parca(p, (SAFRAN, KEMIK, rgb('c8553a'))[i % 3], 'kece', 30, 5, 4)
    for j in range(9):
        for u in (.045, .955): v = .17+.082*j; x, y = KP(u, v); s = 11+10*v; b.parca(yol([(x-s, y), (x, y-s), (x+s, y), (x, y+s)], True), (SAFRAN, KEMIK)[j % 2], 'kece', 30, 5, 4)
    for c in range(4):                                                                     # her hanenin göbeği
        for k in range(2):
            for d, col, h_ in ((1., '6a1f2a', 31), (.82, 'd9a441', 33), (.72, '24406e', 35)): cu, cv = (US[c]+US[c+1])/2*.94+.03, lerp(VS[k], VS[k+1], .53 if k else .56); P = [KP(cu+.088*d*q, cv+.150*d*w) for q, w in ((-1, -.38), (-.62, -.62), (-.38, -1), (.38, -1), (.62, -.62), (1, -.38), (1, .38), (.62, .62), (.38, 1), (-.38, 1), (-.62, .62), (-1, .38))]; b.parca(yol(P, True), rgb(col), 'kece', h_, 7, 4)
            cx, cy = KP(cu, cv); b.save(); b.tasi(cx, cy); b.olc(1, .62); gunes_(b, 0, 0, 46+20*k, SAFRAN, None, 16, 40); b.restore(); [b.parca(yol([KP(cu+q*.088*.52-.010, cv), KP(cu+q*.088*.52, cv-.022), KP(cu+q*.088*.52+.010, cv), KP(cu+q*.088*.52, cv+.022)], True), rgb('e6d6b4'), 'kece', 38, 4, 3) for q in (-1, 1)]
    for j, v in enumerate((.18, .30, .42, .56, .70, .84)):                                    # tarlanın baklavaları
        for i in range(17): u = .10+.05*i+(.025 if j % 2 else 0); (x, y), (x1, _), (_, y1) = KP(u, v), KP(u+.021, v), KP(u, v+.050); a, c = x1-x, y1-y; b.parca(yol([(x-a, y), (x, y-c), (x+a, y), (x, y+c)], True), (rgb('24406e'), rgb('d9a441'), rgb('2f7a70'), rgb('e6d6b4'))[(i+2*j) % 4], 'kece', 33, 6, 5) if u < .91 and min(abs(u-(US[c]+US[c+1])/2*.94-.03) for c in range(4)) > .088 else None
    r = _r(371); [sacak(b, [KP(-.0+0, v), KP(0, v+.04)], KEMIK, 10, 3, int(v*50)) for v in ()]; [b.ip(yol([KP(u, 1.), (KP(u, 1.)[0]+r.uniform(-5, 5), KP(u, 1.)[1]+34)]), KEMIK, 5, 1., 3., .4) for u in np.linspace(.004, .996, 80)]
def T_kes(i): return kel('M03', 'Timur')-.45+(0., .42, .84, 1.28)[i]                            # üç dik, bir yatay
def T_tht(i): return (kel('M03', 'oğullarına')-.20+.14*i) if i < 4 else (kel('M03', 'torunlarına')-.25+.13*(i-4))
def ayrik(t): return sm(t, kel('M03', 'bölüştürmüştü')-.15, kel('M03', 'bölüştürmüştü')+.55)
A_, B_ = 5, 6                                                                              # çağıran torun, gelmeyen kardeşi
def parca_yer(i, t):
    """i. parçanın kayması: (dx, dy, açı, yükseklik)."""
    c, r = i % 4, i//4; a = ayrik(t); dx = (c-1.5)*26*a; dy = (r-.5)*30*a; an = ((-.012, .008, -.007, .012)[c])*a*(1 if r else -1); h = 12*a; n = kel('M03', '"Zindana')
    k = sm(t, n-.05, kel('M03', 'attı')+.25); e = sm(t, kel('M03', 'ülkesini')-.2, kel('M03', 'aldı')+.1)
    if i == A_: dx += 330*k+20*e; dy += -18*k; an += .02*k*(1-e); h += 60*k*(1-.7*e)
    if i == B_: dy += 10*k
    g = T_dag()+.10+.10*((i*3) % 8)
    if t > g: q = ln(t, g, g+1.7); q = 1-(1-q)**2; dx += (240, -260, 300, -330, 210, 330, -300, -250)[i]*q*(.8 if i != A_ else .25); dy += (150, 210, 130, 170, -150, -60, -140, -190)[i]*q; an += (.10, -.13, .08, -.12, -.09, .06, .12, .10)[i]*q; h += 46*math.sin(math.pi*min(1, q))+8*i*q
    return dx, dy, an, h
def _merkez(i): c, r = i % 4, i//4; return KP((US[c]+US[c+1])/2, lerp(VS[r], VS[r+1], .62))
SIRA_P = (0, 3, 1, 2, 4, 7, 6, 5)
def sira(t): return (0, 3, 1, 2, 4, 7, 6, 5) if t < T_dag()+.6 else (2, 0, 7, 1, 4, 6, 3, 5)
def ortulu(i, t):
    """Üstünü başka parça örten taht görünmez olur."""
    if i == B_: return sm(t, kel('M03', '"Zindana')+.25, kel('M03', 'attı')+.2)
    if i in (0, 2, 7, 1, 4): g = T_dag()+.6+.16*(0, 2, 7, 1, 4).index(i); return sm(t, g, g+.4)
    return 0.
def varis(b, i, t):
    a = yay(t, T_tht(i), T_tht(i)+.42, 1.1)*(1-ortulu(i, t))
    if a <= .02: return
    x, y = _merkez(i); r = i//4; s = (.40, .44)[r]; k = f'ogul{i}' if r == 0 else f'torun{i-4}'; tt = t+i*.7; ko = 0.; kl = dict(); o = dict(bak=(.3*math.sin(tt*.8), .1), goz=kirp_goz(t, *[T_tht(i)+.9+.5*(i % 3)+2.3*j for j in range(6)]))
    if i == A_:
        c0, c1 = kel('M03', 'Bir')-.1, kel('M03', 'kardeşi', True)+.1; w = sm(t, c0, c0+.3)*(1-sm(t, c1+.3, c1+.7)); ko = konus(t, kel('M03', 'çağırdı')-.25, kel('M03', 'çağırdı')+.55); kl = dict(kol2=((lerp(40, 66, w), lerp(96, 20, w)), (lerp(22, 118, w), lerp(166, -30+26*math.sin(t*9), w)))); o.update(bak=(lerp(.2, .9, w), .05), kas=.5*w, agiz=ko, cat=.7*sm(t, kel('M03', 'gelmedi'), kel('M03', 'gelmedi')+.3))
    if i == B_: w = sm(t, kel('M03', 'gelmedi')-.55, kel('M03', 'gelmedi')-.05); c0 = kel('M03', 'çağırdı'); v = sm(t, c0-.1, c0+.2); o.update(bak=(lerp(lerp(.1, -.95, v), .9, w), .05-.3*w*0), kas=.3*v-.1*w, cat=.5*w, don=.0+.8*w); kl = dict(kol1=((-44, 96), (lerp(6, 44, w), lerp(168, 112, w))), kol2=((40, 96), (lerp(22, -40, w), lerp(166, 120, w))))
    b.save(); b.tasi(x, y); b.olc(a if a > 0 else .01); taht(b, 0, 0, s, (rgb('7a2436'), rgb('24506a'), rgb('8a5a1e'), rgb('2f5a3a'))[i % 4], h=46); oturan(b, k, 0, 0, s*(1. if r == 0 else .92), 1, o, t=tt, h=70, bas=.05*math.sin(tt*1.1), **kl); b.restore()
def _parcala(b, t, hangi=None):
    C = ln(t, T_kes(3), T_kes(3)+.45)
    if t < T_kes(0): bas(b, 'm_kilim', _kilim, 1.25); return
    if C < 1:                                                                             # kesik çizgileri ilerler
        bas(b, 'm_kilim', _kilim, 1.25)
        for j in range(3):
            u = ln(t, T_kes(j), T_kes(j)+.40)
            if u > 0: P = [KP((.5, .25, .75)[j], v) for v in np.linspace(0, u, 12)]; b.boya(serit(P, np.linspace(9, 5, 12)), (20, 8, 10), .95, 1); b.kordon(yol([(x-7, y) for x, y in P]), SAFRAN, 4); b.kordon(yol([(x+7, y) for x, y in P]), SAFRAN, 4)
        if C > 0: P = [KP(u, VS[1]) for u in np.linspace(0, C, 12)]; b.boya(serit(P, 9), (20, 8, 10), .95, 1); [b.kordon(yol([(x, y+z*7) for x, y in P]), SAFRAN, 4) for z in (-1, 1)]
        return
    for i in (sira(t) if hangi is None else hangi):
        dx, dy, an, h = parca_yer(i, t); c, r = i % 4, i//4; x, y = _merkez(i); ya = sm(t, kel('M04', 'yetmedi')-.15+.05*i, kel('M04', 'yetmedi')+.45+.05*i)
        if ya > 0:
            for z in (-1, 1):
                cu = (US[c]+US[c+1])/2; q = yol(dortgen(*((US[c], cu) if z < 0 else (cu, US[c+1])), VS[r], VS[r+1], 4), True); w = ya*(1+.5*(t-kel('M04', 'yetmedi'))); b.save(); b.tasi(x+dx+z*34*w, y+dy-h*.4+12*w*((i % 3)-1)); b.don(an+z*.045*w*(1 if i % 2 else -.6)); b.tasi(-x, -y); k = _p(Color=renk((0, 0, 0), .45), MaskFilter=bul(12)); b.C.save(); b.C.translate(12, 20); b.C.drawPath(q, k); b.C.restore(); b.save(); b.kirp(q); bas(b, 'm_kilim', _kilim, 1.25); b.restore(); kaldir(b, q, 14+h); b.kordon(q, kar(SAFRAN, KEMIK, .3), 5)
                if z > 0 and i == A_: du = sm(t, kel('M04', 'yetmedi')+.05, kel('M04', 'yetmedi')+.75); b.tasi(-60*du, 90*du*du); b.kat(1-sm(du, .55, 1.)); b.tasi(x, y); b.don(-.5*du); b.tasi(-x, -y); varis(b, i, t); b.restore()
                b.restore()
            continue
        q = yol(dortgen(US[c]+.0012, US[c+1]-.0012, VS[r]+.002, VS[r+1]-.002, 4), True); b.save(); b.tasi(x+dx, y+dy-h*.4); b.don(an); b.tasi(-x, -y)
        k = _p(Color=renk((0, 0, 0), .45), MaskFilter=bul(8+h*.3)); b.C.save(); b.C.translate(6+h*.25, 10+h*.5); b.C.drawPath(q, k); b.C.restore(); b.save(); b.kirp(q); bas(b, 'm_kilim', _kilim, 1.25)
        if i == A_:                                                                       # kardeşinin üstüne oturan parçada bir an onun kabartısı
            w = sm(t, kel('M03', 'attı')-.1, kel('M03', 'attı')+.35)*(1-sm(t, kel('M03', 'ülkesini')-.1, kel('M03', 'aldı')+.2)); (b.kabart(daire(x+138, y-52, 74, 96), 46*w*(1+.10*math.sin(t*15)*(t < kel('M03', 'boğdu')+.3)), 26) if w > 0 else None)
        b.restore(); kaldir(b, q, 14+h); b.kordon(q, kar(SAFRAN, KEMIK, .3), 5); varis(b, i, t)
        b.restore()
def makas_kol(b, t):
    """Timur'un keskisi kilimin üstünde düzgün yürür."""
    j = max([i for i in range(4) if t >= T_kes(i)-.22] or [0]); u = ln(t, T_kes(j), T_kes(j)+(.40 if j < 3 else .45)); X = lambda i, v: KP((.5, .25, .75)[i], v) if i < 3 else KP(v, VS[1]); p = X(j, u); w = ln(t, T_kes(j)-.22, T_kes(j)); q = X(j-1, 1.) if j else (1290, 455); x, y = (lerp(q[0], p[0], sm(w, 0, 1)), lerp(q[1], p[1], sm(w, 0, 1))-90*math.sin(math.pi*w)) if w < 1 else p
    e = sm(t, T_kes(3)+.5, T_kes(3)+.95); x, y = lerp(x, 1290, e), lerp(y, 440, e); s = -1 if x < 960 else 1; kol(b, [(960+s*150, 330), ((960+s*150+x)/2+s*70, (330+y)/2-70), (x+16, y-74)], 92, 58, KIM['timur']['kaf'], h=90, ten=KIM['timur']['y']['ten'], els=1.9, a=1.9)
    b.save(); b.tasi(x, y); b.don(.22); b.parca(egri([(0, 0, 's'), (-16, -34), (-13, -78, 's'), (13, -78, 's'), (19, -40)]), rgb('dfe3ea'), 'atlas', 104, 8, 6, ton=(-14, 0, 16, 0, (255, 255, 255))); b.parca(dik(-14, -128, 14, -74, 9), rgb('7a4a26'), 'iplik', 106, 10, 8, aci=1.57); b.kordon(yol([(-15, -78), (15, -78)]), ALTIN, 6); b.restore()
def kkam(t):
    T = T_ac3(); K = [(T, (960, 540, 1.10)), (T_m3()+.2, (960, 500, 1.06)), (kel('M03', 'bölüştürmüştü')+.3, (960, 548, 1.0)), (T_sch(), (960, 556, 1.02)), (T_sch()+.9, (1150, 800, 1.62)), (kel('M03', 'Bir')-.35, (1156, 798, 1.66)), (kel('M03', 'Bir')+.45, (980, 762, 2.12)), (kel('M03', 'gelmedi')+.35, (1000, 758, 2.24)), (T_yaz()+.8, (1210, 806, 1.62)), (T_dag()-.05, (1215, 806, 1.66)), (T_dag()+.9, (960, 600, 1.04)), (s_('M04')+.9, (960, 660, 1.22))]
    for (a, p), (c, q) in zip(K, K[1:]):
        if t < c: u = sm(t, a, c); return tuple(lerp(x, y, u) for x, y in zip(p, q))
    return K[-1][1]
KS_ = [s_a.satir(-150, 165, -96, 761, .82), s_a.satir(-176, 190, -46, 762, .82)]; KZ = [(180, 40), (168, -4), (150, 44), (112, 52), (96, 18), (76, 22), (74, 50), (30, 54), (14, 26), (-4, 30), (-6, 54), (-50, 56), (-62, -14), (-76, 54), (-108, 58), (-126, 30), (-150, 36), (-148, 66), (-176, 92), (-120, 112), (-40, 96)]
def yaz_u(t):
    """İğnenin yeri 0-3; duraksamaz: hızı sabittir."""
    a, c, d = kel('M03', '"Zindana')-.55, kel('M03', 'boğdu')-.10, kel('M03', 'aldı')+.35; return 2*ln(t, a, c)+ln(t, c, d)
def _uc_yeri(u, N):
    if u > 2: return np.array(ornek(KZ, 90)[max(2, int((u-2)*90))-1], float)
    v = min(u, 2)/2*len(N); j = min(int(v), len(N)-1); P = N[j]; return np.array(P[max(2, int(math.ceil((v-j)*len(P))))-1], float)
def schilt_(b, t):
    """Schiltberger, ön planda; kasnağına bakarak işler."""
    a = yay(t, T_sch()+.15, T_sch()+.85, .6); o = sm(t, T_dag(), T_dag()+.6); w = sm(t, T_yaz(), T_yaz()+.75); o += sm(t, kel('M03', 'Bir')-.35, kel('M03', 'Bir')+.35)*(1-w)*(1-sm(t, T_yaz()-.1, T_yaz()+.5))
    if a <= 0 or o >= 1: return
    X, Y = 1560+60*(1-w)+900*o, lerp(1300, 392, a)-40*w; g = sm(t, kel('M03', 'Bir', True)-.1, kel('M03', 'Bir', True)+.2)*(1-w); u = yaz_u(t); b.save(); yarim(b, 'schilt', X, Y+4*math.sin(t*1.5), 1.0, -1, .05+.05*w+.02*math.sin(t*1.1), uz=760, bak=(lerp(.15+.6*g, .30, w), lerp(.75-.55*g, .95, w)), kas=.25+.25*g, cat=.15+.2*w, goz=.98*kirp_goz(t, T_sch()+1.5, T_yaz()-.3), agiz=0)
    hx, hy = lerp(1430, 1400, w)+900*o, lerp(980, 742, w)+908*(1-a); r = lerp(200, 250, w); dy_ = 908*(1-a); kol(b, [(X-150, 720+dy_), (hx-r*.72, hy+r*1.35), (hx-r*.80, hy+r*.72)], 112, 80, KIM['schilt']['kaf'], 'kece', h=88, ten=KIM['schilt']['y']['ten'], els=2.2, a=-1.3, manset=KEMIK)
    q = _p(Color=renk((0, 0, 0), .45), MaskFilter=bul(26)); b.C.drawPath(daire(hx-12, hy+24, r+14), q); b.parca(daire(hx, hy, r), rgb('efe4cc'), 'keten', 104, 20, 8, dokuH=.8); b.save(); b.kirp(daire(hx, hy, r-6)); b.save(); b.tasi(hx, hy); b.olc(r/250*1.12); N = [p for L in KS_ for p in L]; n = len(N); v = min(u, 2)/2*n; tip = N[0][0]
    for j, P in enumerate(N):
        f = min(1., v-j)
        if f <= 0: break
        m = max(2, int(math.ceil(f*len(P)))); b.ip(yol(P[:m]), MUR, 6, 1., 2.4, .5); tip = P[m-1]
    if u > 2: Q = ornek(KZ, 90); m = max(2, int((u-2)*90)); b.kordon(yol(Q[:m]), KIZIL, 15, met=0, h=8); tip = tuple(Q[m-1])
    b.restore(); b.restore(); p = skia.Op(daire(hx, hy, r+18), daire(hx, hy, r-4), skia.PathOp.kDifference_PathOp); b.parca(p, rgb('a8703a'), 'iplik', 118, 14, 12); b.parca(dik(hx-22, hy-r-40, hx+22, hy-r-8, 6), ALTIN, 'sirma', 122, 10, 8, ol=.6)
    tip = np.mean([_uc_yeri(yaz_u(t+q_), N) for q_ in np.linspace(-.13, .13, 11)], 0)          # satırdan satıra ışınlanmaz, kayar
    tx, ty = hx+tip[0]*r/250*1.12, hy+tip[1]*r/250*1.12; sv = 1-ln(t, T_yaz()+.5, T_yaz()+.9); d = 12*abs(math.sin(t*9.5))*(0 < u < 3)+90*sv; igne(b, tx+d*.6, ty-d, 150, -.95, 9, (238, 232, 216), h=134); L_ = [(tx, ty), (tx+40, ty-34-d*.3), (tx+96+d*.6, ty-20-d), (tx+124+d*.6, ty+88-d)]; b.ip(yol(ornek(L_, 14)), KIZIL if u > 2 else MUR, 5, 1., 6., .5)
    kol(b, [(X+196, 700+dy_), (X+206, 960+dy_), (lerp(X+100, tx+70+d*.6, min(1, w*1.0)), lerp(900+dy_, ty+44-d, w))], 108, 62, KIM['schilt']['kaf'], 'kece', h=138, ten=KIM['schilt']['y']['ten'], els=2.1, a=-2.7, manset=KEMIK); b.restore()
def m3(b, t):
    b.save(); kamera(b, *kkam(t)); bas(b, 'm_kyer', _klm_yer, pay=400)
    if t < T_sch()+1.2:
        a = sm(t, kel('M03', 'Haklı')-.1, kel('M03', 'Haklı')+.2)*(1-sm(t, T_kes(0)-.4, T_kes(0)-.1)); yarim(b, 'timur', 960, 236+4*math.sin(t*1.3), .80, 1, .03*math.sin(t*1.1), uz=330, bak=(lerp(.0, .1, a)+.5*math.sin(t*1.2)*(1-a)*.6, lerp(.85, 0, a)), kas=.6*a, cat=.4, goz=.86*kirp_goz(t, T_ac3()+.9, T_kes(1), T_kes(3)+.8, T_tht(6)))
    if T_kes(3)+.95 <= t < T_sch()+1.2: makas_kol(b, t)
    _parcala(b, t); makas_kol(b, t) if t < T_kes(3)+.95 else None; b.restore(); schilt_(b, t)
def ani_(b, t):
    if YT[0] is not None: import n_oda5; return n_oda5.ciz(b, YT[0])
    u = t-T_yir(); s_cd.ani(b, u, (960, 612, 1.92+.035*u))
def sahne(t, S):
    b = Bez(S); T = T0()
    if t < T+1.0:                                                                          # göğün bezi katlanır, altından divan çıkar
        b.save(); kamera(b, *dkam(t)); divan(b, t); b.restore(); x, y, z, a = ucan(t); b.boya(tum(), (10, 4, 8), .45*(1-ln(t, T+.3, T+1.0)), 1); okucu(b, t, S); return b, harman(s_l.TURUN, SAL, sm(t, T, T+.75)), None
    if t < T_yir(): m12(b, t, S); return b, SAL, None
    if t < T_ac2()+1.05: ani_(b, t); f = Bez(S); m12(f, min(t, T_ac2()+.2), S); yirtik(b, f.resim(), S, t); return b, harman(SAL, s_cd.SICAK, sm(t, T_ac2(), T_ac2()+.9)), None
    if t < T_yir2(): ani_(b, t); return b, s_cd.SICAK, None
    if t < T_ac3()+1.05: m3(b, t); f = Bez(S); ani_(f, t); yirtik(b, f.resim(), S, t, T_yir2(), T_ac3()); return b, harman(s_cd.SICAK, KLM, sm(t, T_ac3(), T_ac3()+.9)), None
    m3(b, t); return b, KLM, None
kare = kareci(sahne)
def olay():
    T = T0(); return [(T+.05, 'bez katlanır', .6, .3), (T+.38, 'bez katlanır', .6, .3), (T+.71, 'bez katlanır', .6, .3), (T+.95, 'ok uçar', .5, .7), (T_in(), 'ok saplanır', .6, .3), (T_ac(), 'kâğıt açılır', .5, .5), (kel('M01', 'Şahruh'), 'kamış yazar', .4, 1.6), (T_cev(), 'kâğıt döner', .4, .5), (T_at(), 'kâğıt atılır', .4, .5), (T_gol(), 'ağır adım', .4, 1.), (T_gol()+1.0, 'taht gıcırdar', .5, .8), (T_yir(), 'bez yırtılır', .9, .5), (T_ac2(), 'bez yırtılır', .8, 1.), (T_yir2(), 'bez yırtılır', .8, .5), (T_ac3(), 'bez yırtılır', .8, 1.)]+[(T_kes(i), 'keski yürür', .5, .4) for i in range(4)]+[(T_tht(i), 'küçük taht oturur', .35, .15) for i in range(8)]+[(kel('M03', 'bölüştürmüştü'), 'parçalar ayrılır', .5, .5), (T_yaz()+.8, 'iğne hiç durmaz', .5, kel('M03', 'aldı')-T_yaz()-.4), (kel('M03', '"Zindana'), 'kilim kayar', .6, 1.), (kel('M03', 'boğdu'), 'bez boğuk oturur', .6, .4), (T_dag(), 'kilimler kayar', .7, 2.)]
