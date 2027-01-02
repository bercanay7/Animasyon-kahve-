"""F: Ok. İki ışık; kâğıtta üç yol; eski sofra; sönen ışıklar."""
from ortak import *
from s_b import levha, yazar, rahle, golge_c, KISI, GIY
from s_a import sofra, ok_, yatay, tutulan, el_koy
from golge import *
from kisi import dirsek_alt
KISI['selim'] = dict(KISI['musg'], sac=rgb('7a4a28'), en=12, kk=1.1, burun=-2, cu=4, serpus='kavuk', renk=ZUMRUT, sakal='kisa', ten=rgb('f2cfae')); GIY['selim'] = (HARDAL, lambda: karanfil(NAR, ZUMRUT), KUM, None, NAR)
KISI['bay'] = dict(KISI['mus'], en=-9, burun=5, cu=1, kk=1.2, serpus='kavuk', renk=LAL, sac=rgb('3a2618')); GIY['bay'] = (GOK, lambda: lale(LACIVERT, AK, GOK), KUM, None, LACIVERT)
# ---- F01: kardeşler sırayla; son yer boş
def _yolk(b): b.boya(tum(), rgb('c9b98f'), ton=(0, 0, 0, 760, rgb('efe0b8'))); dag(b, 111, 430, 110, rgb('b0a48e'), rgb('e3d6b4'), 900, 1.6); dag(b, 112, 620, 90, rgb('c9a77c'), rgb('ead8ae'), 1000, 1.4, 20); [cadir(b, x, 760+y, s, c) for x, y, s, c in ((130, 0, .8, rgb('c8b48c')), (430, -30, .55, rgb('c98a6a')), (1790, 10, 1.05, LAL))]; q = dik(-100, 780, W+100, H+100); b.boya(q, rgb('c3ab78')); b.kontur(dik(-100, 778, W+100, H+200), 5, en=90)
def kardes(t, S):
    """İki oğul sırayla gelir, öper, babasının yanına geçer. El uzanmış kalır; önü boş."""
    a, e, k3 = s0('F01')-.8, s1('F01'), kel('F01', 'Sıra'); b = Tuval(S); pu = sm(t, k3-.6, e+1.4); BX, BY, hx, hy0 = 1330, 420, 905, 652; d = (k3-a-.15)/2; f = lambda X, Y: (-(X-BX)/1.28, (Y-BY)/1.28-128+150)
    b.save(); kamera(b, lerp(968, 826, pu), lerp(566, 578, pu), lerp(.935, 1.09, pu)); sakla(b, 'yolk', _yolk, 1.15); hy = hy0+30*sm(t, a+d-.15, a+d+.35)
    for j in (1, 0):
        q = (t-a)/d-j; g0, g1 = (-.55, .12) if j == 0 else (-.34, .14); gel = sm(q, g0, g1); op = sm(q, .12, .36)*(1-sm(q, .52, .72)); git = sm(q, .60, 1.22); yr = sal(q, g0, g1)+sal(q, .60, 1.22); el_ = sm(q, .02, .16)*(1-sm(q, .55, .66)); fz = t*8.5+j
        x = lerp(lerp((420, 130)[j], (806, 818)[j], gel), (1690, 1905)[j], git); y = lerp(lerp((470, 448)[j], (500, 534)[j], op), (452, 440)[j], git)-9*abs(math.sin(fz))*yr; s_ = lerp((1.2, 1.14)[j], 1.08, git); dn = sm(x, 1235, 1425); yn = math.cos(math.pi*dn); yn = math.copysign(max(.55, abs(yn)), yn)
        w = ((hx-52-x)/s_, (hy+44-y)/s_+22); kisi(b, x, y, s_*abs(1.), yn, ['bay', 'selim'][j], dict(bak=(lerp((.6, .8)[j], .85, dn), lerp((.55, -.1)[j]+.35*op, .05, git)), goz=lerp(1, (.10, .06)[j], op)*goz_kirp(t, j), gul=(.1, .5)[j]*(1-.6*pu)), egil=lerp((.2, -.1)[j], (1.45, 2.0)[j], op)+.10*math.sin(fz)*yr, alt='ayak', sag=dict(b=(lerp(96, w[0], el_), lerp(500, w[1], el_)), a=lerp(.1, -.42, el_), p='ver' if el_ > .4 else 'dur'))
    bo = sm(t, k3-.25, e+.5); kisi(b, BX, BY+nef(t, 1), 1.28, -1, 'babay', dict(bak=(lerp(.5, .9, bo), lerp(.7, -.02, bo)), goz=goz_kirp(t, 2), gul=-.05, huz=.25*bo), egil=.3-.2*bo, sol=dict(b=f(hx-14*bo, hy+9*math.sin(t*2.1)*bo), a=-.02, p='uzat'), sag=dict(b=(90, 500), a=.1), alt='ayak')
    [adi(b, m_, (850, 820)[j], (112, 190)[j], t, a+d*j+(.30, .22)[j], 1.15, boy=78) for j, m_ in enumerate(('Bayezid', 'Selim'))]; b.restore(); return b, dict(isik=900, doy=.62)
# ---- F02: alacakaranlıkta iki ışık
def _ova2(b):
    d = dik(-200, -200, 2900, 760); b.boya(d, rgb('4a4a6a'), ton=(0, 0, 0, 700, rgb('c98a6a'))); b.yika(d, rgb('2e2b46'), .35, ton=(0, 0, 0, 420, AK)); dag(b, 121, 560, 70, rgb('5a5470'), rgb('7a6a74'), 900, 1.2, x0=-300, x1=2900); q = dik(-200, 690, 2900, 1400); b.boya(q, rgb('5a5058'), ton=(0, 690, 0, 1080, rgb('3a3644'))); b.kontur(dik(-200, 688, 2900, 1500), 4, en=90); r = rg(122); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), .7) for x, y, s in zip(r.uniform(-100, 2800, 60), r.uniform(0, 330, 60), r.uniform(1.2, 3.2, 60))]
    ordugah(b, 123, 700, 905, 40, .16, .44, [rgb('7a5a52'), rgb('6a5a5e'), rgb('5a5f74'), rgb('75604e')], .95, x0=-60, x1=1120); b.boya(serit(ornek([(1560, 925), (1420, 985), (1180, 962), (960, 905), (760, 890), (600, 842)], 60), np.linspace(70, 24, 60)), rgb('9a8582'), .50, blur=9); cadir(b, 560, 800, .92, rgb('8a2c2a'), None, .15, 1., buyuk=True); cadir(b, 1600, 915, .74, rgb('b9ab9a'), None, .3, 1.)
def ikiisik(t, S):
    a, e = s0('F02'), s1('F02'); k = kel('F02', 'Çadırını')-.5; i_ = kel('F02', 'Aralarında'); u = sm(t, k-.4, k+2.6); g = sm(t, i_-1.7, e-.3); b = Tuval(S); b.save(); z_ = lerp(lerp(1.05, 1.15, u), .90, g); kamera(b, min(2795-960/z_, lerp(lerp(820, 1390, u), 1070, g)), lerp(560, 615, g), z_, 960, 560); levha(b, 'ova2', _ova2, 2960, 1500, -150, -150, 1.); r = rg(5)
    for x in r.uniform(-40, 1120, 46): f = .5+.5*math.sin(t*(2+x % 3)+x); isik_(b, float(x), float(r.uniform(720, 900)), 30+18*f, a=.5)
    isik_(b, 560, 780, 300, a=.5+.05*math.sin(t*7)); isik_(b, 1600, 870, 210+10*math.sin(t*8), a=.85)
    q = ornek([(1560, 925), (1420, 985), (1180, 962), (960, 905), (760, 890), (640, 856)], 40)[2:30]; n = ln(t, i_-.15, e+.9)*len(q)                       # aradaki yol: ayak izleri, babasının çadırına varmadan biter
    for m_, (x, y) in enumerate(q):
        if m_ < n: k_ = min(1, n-m_); z = lerp(1., .62, m_/28); b.boya(egri([(x-15*z, y-4*z+7*z*(-1)**m_), (x, y-9*z+7*z*(-1)**m_), (x+14*z, y-3*z+7*z*(-1)**m_), (x, y+3*z+7*z*(-1)**m_)]), rgb('1d1826'), .85*k_)
    b.restore(); return b, dict(isik=700, doy=.8)
# ---- F03: ok kâğıdı deler
def _cadirb(b): b.boya(tum(), rgb('e0b878'), ton=('r', 900, 560, 1200, rgb('f6dca0'))); [b.yika(egri([(x-10, -100), (x+50, -100), (x+70, H+100), (x+4, H+100)]), rgb('8a5a36'), .38, 18) for x in (180, 620, 1180, 1660)]; [kivrim(b, [(x, -100), (x+12, 500), (x+26, H+100)], 4, rgb('8a5a36'), .6) for x in (180, 620, 1180, 1660)]; b.desen(tum(), nokta(rgb('c98f52'), 46), 0, 0, 1.5, a=.35)
def _dis(b):
    """Gece, onun çadırı dışarıdan. Uzakta babasının ordugâhı."""
    d = dik(-200, -200, 2200, 900); b.boya(d, rgb('2c2b48'), ton=(0, 0, 0, 760, rgb('6d5a70'))); r = rg(141); [b.boya(daire(float(x), float(y), float(s)), rgb('f3e6c4'), .8) for x, y, s in zip(r.uniform(-100, 2100, 80), r.uniform(-40, 430, 80), r.uniform(1.2, 3.2, 80))]; dag(b, 142, 620, 70, rgb('3c3854'), rgb('5a5068'), 900, 1.2, x0=-200, x1=2200); q = dik(-200, 740, 2200, 1400); b.boya(q, rgb('4a4250'), ton=(0, 740, 0, 1080, rgb('2f2b3c'))); b.kontur(dik(-200, 738, 2200, 1500), 4, en=90)
    ordugah(b, 143, 742, 800, 20, .12, .26, [rgb('6a5058'), rgb('5f5468'), rgb('70605a')], .95, x0=-60, x1=760); cadir(b, 200, 800, .46, rgb('8a2c2a'), None, .1, 1., buyuk=True); [ot_(b, float(x), float(y), 1.2, r) for x, y in zip(r.uniform(0, 1900, 26), r.uniform(900, 1060, 26))]; cadir(b, 1330, 1010, 2.05, rgb('cdb086'), None, .22, 1.)
def okd(t, S):
    """Babasının çadırlarının yönünden bir ok gelir, onun çadırına saplanır."""
    o = kel('F03', 'bir ok')+.42; v = t-o; b = Tuval(S); ti = math.exp(-max(0, v)*2.8)*math.sin(v*44)*(v > 0); b.save(); kamera(b, lerp(930, 1060, sm(t, o-1., o+1.2)), 560, lerp(1.0, 1.24, sm(t, o-.4, o+1.5))+.03*math.exp(-max(0, v)*7)*(v > 0), a=.005*ti); sakla(b, 'dis', _dis, 1.3); r = rg(144); [isik_(b, float(x), float(y), 26+14*math.sin(t*(2+i % 3)+i), a=.5) for i, (x, y) in enumerate(zip(r.uniform(-20, 720, 16), r.uniform(752, 800, 16)))]; isik_(b, 1330, 800, 560, rgb('ffcf86'), .30+.03*math.sin(t*8)+.10*math.exp(-max(0, v)*4)*(v > 0))
    X, Y, an = 1196, 560, .20; u = ln(t, o-.34, o); g = (1-u); px, py = X-2100*g, Y-2100*math.tan(an)*g-170*g*u
    if u > 0: b.save(); b.tasi(px, py); b.don(an+.12*g+.05*ti); b.kirp(dik(-900, -200, 2, 200)) if u >= 1 else None; b.olc(-1, 1); ok_(b, -10 if u < 1 else 0, 0, .66, 1.); b.restore()
    if 0 < u < 1: b.hat(firca([(px-460, py-460*math.tan(an)-40), (px-250, py-250*math.tan(an)-14), (px-110, py-20)], 5, uc=(.05, .6)), rgb('f3e6c4'), .5)
    if v > 0: [b.yika(firca([(X+4, Y+4), (X+(20+70*min(1, v*4))*c_, Y+(20+70*min(1, v*4))*s_)], 6, uc=(.9, .05)), rgb('5a3a2c'), .55, 3) for c_, s_ in ((.3, -.95), (-.1, .99), (.8, .5))]
    b.restore(); return b, dict(isik=1330, doy=.82)
def okyak(t, S):
    """Bezin iç yüzü: ok hâlâ titriyor, gövdesine sarılı kâğıt da. Bir el uzanır, kâğıdı alır. Filmin ilk karesiyle aynı yer."""
    from s_k import OK1, yirtik, okk, rulo_, _mumlu
    o = kel('F03', 'bir ok')+.42; g = kel('F03', 'kâğıdı')-.35; v = t-o; b = Tuval(S); ti = math.exp(-v*1.5)*math.sin(v*40); b.save(); kamera(b, lerp(985, 930, sm(t, o, g)), lerp(345, 400, sm(t, o, g)), lerp(1.34, 1.20, sm(t, o, g+.3))+.02*ti); sakla(b, 'cadirb', _cadirb, 1.5); _mumlu(b, t, k=.58); X0, Y0, an, L0, s_, d0, d1 = OK1; yirtik(b, X0, Y0, an, s_, t); okk(b, X0, Y0, an, L0, s_, ti); rulo_(b, X0, Y0, an+.045*ti, d0, d1, s_, t, 1.5); u = sm(t, g-1.05, g-.10)
    if u > 0: el_koy(b, X0-560, Y0+34, u, *mk(), KISI['mus']['ten'], None, 2.5, a=-1.05, yon=-1)
    b.restore(); return b, dict(isik=800, doy=.90)
def okkagit(t, S):
    """Omzunun üstünden: kâğıt elinde açılır."""
    from esya import notk
    a = kel('F03', 'kâğıdı')-.35; c = kel('F03', 'gitme'); e = s1('F03'); b = Tuval(S); ac = yay_(ln(t, a+.15, c-.75), .6) if t > a+.15 else 0.; f = 1+.04*math.sin(t*9)+.03*math.sin(t*23); pu = sm(t, c-.5, e+.8); b.save(); kamera(b, lerp(960, 1040, pu), lerp(540, 520, pu), lerp(1.0, 1.22, pu)); sakla(b, 'cadiri', _cadiri, 1.2); mumlu(b, 1690, 690, 1500*f); isikver(b, 1690, 690, 1750*f); mum(b, 1730, 900, 2.0, .7, t); isik_(b, 1730, 690, 430*f, rgb('ffc983'), .38); nx, ny = 1130, 520+5*math.sin(t*1.3); isikta(b, lambda: notk(b, nx, ny, 900, 590, .02, 1., ln(t, c-.75, c+.10), False, max(.06, ac)))
    rk = 1-sm(min(1., ac), .80, .99)                                                         # kıvrık kenar açıldıkça incelir, kâğıdın alt kenarına karışır
    if rk > .01: yy = ny-295+590*min(1, ac); q = dik(nx-466, yy-22*rk, nx+466, yy+26*rk, 20*rk); b.boya(q, rgb('e2cfa4')); b.yika(dik(nx-466, yy+4*rk, nx+466, yy+30*rk), SEPYA, .45*rk, 7); b.kontur(q, 4*rk, en=80)
    yy = ny-295+590*min(1, max(.06, ac)); hy = (max(yy+44, 480)-560)/1.95; b.save(); b.tasi(430, 560); sirt(b, 0, nef(t)*1.4, 1.95, alt='yok', egil=.5+.35*sm(t, c, e), kol=(300, hy-nef(t)*.7, 'kis', -.75, (262+.10*(hy-150), 400+.35*(hy-150)))); b.restore(); b.restore(); return b, dict(isik=1560, doy=.95)
# ---- F12: boş kalan yere Rüstem oturur
def yenisofra(t, S):
    a, e = s0('F12')-.9, kel('F12', 'Mustafa')-.3; k = kel('F12', 'Rüstem'); b = Tuval(S); al = sm(t, k-.75, k+.55); u = 1-sm(t, a+.5, k+.9); gr = .78; sofra(t*.5, S, b=b, kim='rus', kimb='babay', ca=0, oy=0, ia=al, bos=1, kal=[(1370, 1-sm(t, k-.1, k+.5)), (1040, 1.)], z=lerp(1.02, 1.30, u)+.03*ln(t, a, e), cx=lerp(1000, 1170, u), cy=lerp(548, 640, u), by=dict(bak=(.6, .55), gul=-.25, huz=.3), iy=dict(bak=(.55, .3), gul=.3*sm(t, k+.9, k+1.8), cat=.15))
    b.yika(dik(-200, -200, W+200, H+200), rgb('241c30'), .44); isik_(b, lerp(1250, 1380, u), 900, 620, rgb('ffd89a'), .26); adi(b, 'Rüstem Paşa', 1530, 772, t, k-.05, 2.2, boy=80); return b, dict(isik=1300, doy=.45)
def oyun(t, S):
    """Kâğıdı Rüstem'in oyunu sanır. Duvarda kendi gölgesi, karşısında babasınınki; gitmezse araları açılır."""
    a, r, g, e = kel('F12', 'Mustafa')-.35, kel('F12', 'oyunu'), kel('F12', 'Gitmesin'), s1('F12'); b = Tuval(S); f = 1+.04*math.sin(t*9)+.03*math.sin(t*23); X, Y = 1180, 740; b.save(); ac = sm(t, kel('F12', 'arası')-.25, e+.9); gb = sm(t, g-.45, g+.5); kamera(b, lerp(930, 1016, gb), 532, lerp(1.20, 1.02, gb)); sakla(b, 'cadiri', _cadiri, 1.2); mumlu(b, X, Y-120*gb, lerp(1600, 2150, gb)*f*(1-.16*ac)); bs = math.sin((t-r)*5.0)*sal_(t, r-.2, r+1.0)
    if gb > 0: golge_b(b, lerp(1610, 1960, ac)+4*math.sin(t*4.3), 330+14*(1-gb), 1.02, -1, t, lerp(.45, 0., ac), .80*gb*(1-.55*ac), 0., 'yasli', 7.)
    isikver(b, X, Y, 1550*f); mum(b, X, Y+205, 2.0, .9, t, eg=26*ac); w = sm(t, g-.3, g+.5)
    kisi(b, 660, 400+nef(t)*1.2, 1.30, 1, 'mus', dict(bak=(lerp(.6, .9, w)+.3*bs, lerp(.75, -.05, w)), cat=.30*(1-sm(t, r, r+.8)), gul=lerp(-.05, .30, sm(t, r-.1, r+.6))*(1-.9*w), huz=.25+.35*w, goz=lerp(.85, 1., w)*goz_kirp(t, 4)), egil=lerp(.35, .05, w)+.14*bs, alt='bagdas', golge=(-50, 28, .45, 28), sag=dict(b=(lerp(214, 190, w), lerp(352, 440, w)), a=-.35, p='kalem', e=lambda q: kagit(q, 128, 10, 190, 130, .12, rgb('f2dfb4'), 3, 1., 141, 8, altin_=False, golge=False)), sol=dict(b=(110, 490), a=.1)); isik_(b, X, Y, 420*f, rgb('ffc983'), .34); b.restore(); return b, dict(isik=1100, doy=.95)
def sal_(t, a, b): return sm(t, a, a+.25)*(1-sm(t, b-.35, b))
# ---- F04: yalvaranlar
def _cadiri(b): b.boya(tum(), rgb('8a5f48')); d = dik(-100, -100, W+100, H+100); b.desen(d, karanfil(rgb('b07a54'), rgb('6f7a5a')), 0, 0, 1.6, a=.8); [b.yika(egri([(x-10, -100), (x+60, -100), (x+80, H+100), (x+4, H+100)]), MUREKKEP, .4, 18) for x in (240, 760, 1300, 1760)]; k = dik(-100, 860, W+100, H+100); b.boya(k, NAR); b.desen(k, saz(rgb('d9a25a'), LACIVERT), 0, 850, 1.4); b.kontur(dik(-100, 856, W+100, 880), 5, en=80); b.hat(firca([(1010, -100), (1014, 880)], 34, uc=(1, 1), us=.05), rgb('6a4630')); b.kontur(dik(994, -100, 1030, 880), 4, en=90)
KISI['yaver'] = dict(KISI['kapici'], sac=rgb('cfc8ba'), tel=rgb('8f877a'), yas=1., burun=10, en=-6, zayif=.5, renk=rgb('4a5a6a')); GIY['yaver'] = (rgb('6a5a72'), lambda: nokta(rgb('b9a888')), KUM, None, rgb('8a6a3a'))
def _dilek(b, t):
    """Adamların önerdiği buluşma mumun arkasındaki bezde: açık ovada iki atlı, herkesin gözü önünde. O çadır deyince babanın yerini çadır alır; oğul tek başına kalır, sonunda ona doğru sürer."""
    from s_l import _asker_g
    k1, hr, ca, gv, e = kel('F04', 'Babanla'), kel('F04', 'herkesin'), kel('F04', 'O çadıra'), kel('F10', 'babama'), s1('F10')+1.1
    if not k1-.3 < t < e+.4: return
    gi, ka, cd, su = sm(t, k1-.2, k1+1.5), sm(t, hr-.15, hr+.75), sm(t, ca-.1, ca+1.0), sm(t, gv-.2, e-.1); sl = 4*math.sin(t*5); L = []; yu = lambda a, z: sm(t, a, a+.3)*(1-sm(t, z-.5, z))
    bx, mx, y = lerp(560, 940, gi), lerp(1660, 1236, gi)-250*su, 584
    if cd < 1: L.append((atli_g(b, bx+sl, y, .54, 1, t*6.2, 'babay', yu(k1-.2, k1+1.5)), (1-cd)*sm(gi, 0, .35)))
    if ka*(1-cd) > 0: L += [(koy_(_asker_g(), x+sl, y+70+150*(1-ka)+170*cd, .40), sm(ka, 0, .5)*(1-cd)) for x in (772, 1132)]
    if cd > 0: L.append((cadir_g(930+sl, y+20+30*(1-cd), 1.22*lerp(.86, 1, cd)), cd))
    if su < 1: L.append((atli_g(b, mx+sl, y+8*su, .54*lerp(1, .82, su), -1, t*6.2+1, 'mus', max(yu(k1-.2, k1+1.5), yu(gv-.2, e+.4))), sm(gi, 0, .35)*(1-sm(su, .72, 1))))
    kat_golge(b, .74, L, 4.)
def yalvar(t, S):
    a, e = s0('F04'), s1('F04'); h = s0('F10'); y_ = sm(t, h-.5, h+1.3); b = Tuval(S); f = 1+.04*math.sin(t*9.)+.03*math.sin(t*23); b.save(); kamera(b, lerp(940, 1330, y_), lerp(540, 490, y_), lerp(1.02+.06*sm(t, a-1, e+1), 1.50+.05*ln(t, h, s1('F10')+1), y_)); sakla(b, 'cadiri', _cadiri, 1.1); k1 = kel('F04', 'Babanla'); mumlu(b, 1090, 800, 1500*f); duvar(b, 1700, 330, 1.35, -1, .5, 18); isikver(b, 1090, 800, 1400*f); _dilek(b, t)
    ca_ = kel('F04', 'O çadıra'); yz = sm(t, ca_-.25, ca_+.35); uz_ = sm(t, k1-.35, k1+.45)*(1-.55*sm(t, e-.2, e+.9)); q = .5+.5*math.sin(t*2.2+2.1)
    asker_(b, 128, 455+nef(t, 0), .98, 1, rgb('7c5a44'), 61, bak=(lerp(-.95, .9, yz), lerp(-.05, .12, yz)), yuz=dict(huz=.55, cat=.35, gul=-.35, goz=goz_kirp(t, 7)), sag=dict(b=(lerp(92, 205, yz), lerp(486, 402, yz)), a=lerp(.25, -.35, yz), p='dur' if yz < .4 else 'ver'), egil=lerp(-.10, .55, yz), alt='bagdas', golge=(-46, 26, .4, 24))
    kisi(b, 712, 418+nef(t, 1), 1.02, 1, 'yaver', dict(bak=(.85, lerp(.05, .45, sm(t, k1+.6, e))), huz=.8, cat=.1, gul=-.4, goz=lerp(1., .72, sm(t, k1+.6, e))*goz_kirp(t, 3)), egil=.28+.14*math.sin(t*1.1+1.), sag=dict(b=(30+4*math.sin(t*1.1), 372), a=-.28, p='dur'), alt='bagdas', golge=(-46, 26, .4, 24))
    asker_(b, 420+16*uz_, 520+nef(t, 2), 1.16, 1, rgb('5f6b4e'), 63, bak=(.9, .05), yuz=dict(huz=.75, cat=.2, kas=.35*uz_, gul=-.4, agiz=.28*abs(math.sin(t*8+4))*(k1 < t < e), goz=goz_kirp(t, 2)), sag=dict(b=(lerp(150, 296, max(uz_, .30*q)), lerp(452, 318, max(uz_, .30*q))+6*math.sin(t*3.1)), a=lerp(-.2, -.42, uz_), p='ver'), egil=.42+.16*q+.75*uz_, alt='bagdas', golge=(-46, 26, .4, 24))
    kisi(b, 1500, 430+nef(t, 2), 1.28, -1, 'mus', dict(bak=(lerp(lerp(.6, .2, sm(t, k1, e)), .75, y_), lerp(lerp(.1, .6, sm(t, k1, e)), .12, y_)), huz=.3, gul=.12, goz=.9*goz_kirp(t, 4)), egil=.2+.22*math.sin((t-h)*3.1)*sal_(t, h+.2, h+1.9)*.5, alt='bagdas', golge=(46, 30, .45, 28)); mum(b, 1090, 960, 1.9, .55, t); isik_(b, 1090, 800, 400*f, rgb('ffc983'), .34); b.restore(); return b, dict(isik=1090, doy=.95)
# ---- F05-F08: üç yol. Islak mürekkep çadır bezinde açılır; ilk ikisini kendi koluyla siler
from s_d import sil
def _bez(b): b.boya(tum(), rgb('e4cfa0'), ton=('r', 960, 430, 1250, rgb('f6e6bd'))); [b.yika(egri([(x-12, -200), (x+36, -200), (x+52, H+200), (x+2, H+200)]), rgb('8a6a44'), .26, 20) for x in (60, 690, 1250, 1840)]; [kivrim(b, [(x, -200), (x+10, 500), (x+24, H+200)], 3.6, rgb('8a6a44'), .45) for x in (60, 690, 1250, 1840)]
def leke_(b, x, y, rx, ry, c, a, tohum, yum=22): th = np.linspace(0, 6.283, 34)[:-1]; f = tohum*1.7; b.yika(egri([(x+rx*(1+.13*math.sin(3*q+f)+.09*math.sin(7*q+2*f))*math.cos(q), y+ry*(1+.11*math.sin(4*q+f)+.08*math.sin(9*q))*math.sin(q)) for q in th]), c, a, yum)
def hayal1(b, t, v, e):
    """Gece, kaçan atlı; ardından sözler yetişir."""
    leke_(b, 400, 400, 470*(.4+.6*v), 350*(.4+.6*v), rgb('2b2a44'), .95*v, 1); r = rg(311); [b.boya(daire(float(x), float(y), float(z)), rgb('f6e6bd'), .9*v) for x, y, z in zip(r.uniform(90, 740, 26), r.uniform(120, 330, 26), r.uniform(2, 4.5, 26))]; b.hat(firca([(-60, 560), (200, 520), (430, 552), (640, 508), (860, 560)], 9, uc=(.1, .1)), MUREKKEP, v); atli(b, lerp(560, 330, sm(t, e-4.5, e+4)), 690, .66, -1, t*9, 'mus', rgb('17131a'), MUREKKEP, t=t, yuz=dict(bak=(.5, .2), goz=goz_kirp(t, 2)))
    for i in range(3): g = ln(t, e+.25*i, e+1.9+.25*i); (yaziz(b, 850-30*i-lerp(0, 300-40*i, g), 850-30*i, 330+84*i+10*math.sin(t*1.3+i), 24, 320+i, 1., rgb('e08a6c'), .95*min(1, g*3)) if g > .05 else None)
def hayal2(b, t, v, k):
    """Kalkan mızraklar; duvardaki gölge oyununun iki kişisi."""
    leke_(b, 1530, 410, 470*(.4+.6*v), 380*(.4+.6*v), rgb('a88f6c'), .55*v, 4)
    if k > 0: b.kat(k*v); sil(b, 1400, 392, .80, 'genc', t); sil(b, 1650+70*k, 392, .82, 'yasli', t); b.restore()
    b.kat(v); b.yika(daire(1560, 742, 470, 44), SEPYA, .45, 14)
    for j in range(3):
        for i in range(12): i_ = i*5+j*3; minik(b, 1190+66*i+30*(j % 2)+9*math.sin(i_*2.1), 600+70*j+4*math.sin(t*3+i*2+j), 1.42+.24*j, kar(MINIK[(i_*7+3) % 6], rgb('b9a888'), (.42, .22, 0.)[j]), 0, i_ % 4 != 0, tohum=i_)
    b.restore()
def hayal3(b, t, v, g):
    """Çocukken uzatılan kaşık, babasının elinde, ışığın içinde. g: dokununca dağılır."""
    BX_, BY_ = 1306, 596; isik_(b, BX_, BY_, 560*v*(1+.35*g), rgb('ffe7a8'), .95*v*(1-g)); b.kat(v*(1-g)); X = BX_+221+lerp(190, 0, v)+70*g; yatay(b, X, BY_+6*math.sin(t*1.6)-26*g, 1.75, -1, LAL, cintemani(LAL), rgb('d8c49a'), KISI['baba']['ten'], 'kalem', lambda q: tutulan(q, math.pi+.05, 1.05), a=.10); b.restore()
    if g > 0: r = rg(77); [b.boya(daire(BX_+float(x)*(1+1.2*g), BY_+float(y)*(1+1.1*g)-120*g*float(z), 2.5+3*float(z)), rgb('c98a2c'), .85*(1-g)*min(1, g*5)) for x, y, z in zip(r.normal(0, 110, 60), r.normal(0, 42, 60), r.uniform(0, 1, 60))]
def siler(b, al, yn, v, hx, ciz):
    """Silinen hayal: kolun geçtiği yer bulanır, ileride kalan durur."""
    if v <= 0: ciz(); return
    ön = egri([(hx, -300, 's'), (hx+yn*70, 200), (hx-yn*40, 520), (hx+yn*60, 1300, 's'), (hx+yn*2200, 1300, 's'), (hx+yn*2200, -300, 's')]); b.save(); b.kirp(ön); ciz(); b.restore(); x0 = 960+yn*120
    b.save(); b.kirp(skia.Op(dik(-200, -200, W+200, H+200), ön, skia.kDifference_PathOp)); b.kat(.16*(1-.5*al)); ciz(); b.restore()
    r = rg(330+yn)
    for i in range(13):
        y = float(r.uniform(150, 690)); u0, u1 = float(r.uniform(0, .35)), float(r.uniform(.7, 1.)); x1 = hx+yn*20; L_ = yn*(x1-x0); xa, xb = lerp(x0, x1, u0), lerp(x0, x1, u1); ku_ = float(r.uniform(-34, 10)); g_, g2 = float(r.uniform(38, 84)), float(r.uniform(2, 6)) if i % 3 == 0 else 0.; gs = sm(L_, 8, 170)
        if L_ > 8: b.yika(firca([(xa, y+30), ((xa+xb)/2, y+ku_), (xb, y+24)], g_, uc=(.2, .7), bas=(.3, 1., .9)), rgb('4a4454'), .28*(1-.55*al)*gs, 16); (b.hat(firca([(xa, y+44), ((xa+xb)/2, y+16+ku_), (xb, y+40)], g2, uc=(.05, .2)), MUREKKEP, .22*(1-.5*al)*gs) if g2 else None)
    b.restore()
def ucyol(t, S):
    """Arkasından. Karşısındaki bez, ıslak kâğıt gibi."""
    a = s0('F05'); K1, K2 = kel('F05', 'kaçmayı'), s0('F06'); c1, c2, e = kel('F08', 'Ama')-.45, kel('F08', 'babasının')+.5, s1('F08'); K3 = c2+.7; r0, r1 = K3+1.3, K3+2.35; b = Tuval(S); b.save(); kamera(b, lerp(960, 1078, sm(t, K3-.2, K3+1.8)), 540, 1.0+.06*sm(t, a, e+1)); sakla(b, 'bez', _bez, 1.1); f = 1+.012*math.sin(t*9)
    v1, v2, v3 = sm(t, K1-.3, K1+1.2), sm(t, K2-.3, K2+1.2), sm(t, K3-.1, K3+1.5); w1, w2 = ln(t, c1, c1+1.25), ln(t, c2, c2+1.25); q1, q2 = sm(w1), sm(w2); so1, so2 = sm(t, c1+1.3, c1+3.2), sm(t, c2+1.3, c2+3.2)
    g3 = sm(t, r1-.12, r1+1.1)
    if 0 < v3 and g3 < 1: hayal3(b, t, v3, g3)
    if v1 > 0: b.kat(min(1, v1*1.3)); siler(b, so1, -1, w1, lerp(1000, -160, q1), lambda: hayal1(b, t, v1, kel('F05', 'Ama'))); b.restore()
    if v2 > 0: b.kat(min(1, v2*1.3)); siler(b, so2, 1, w2, lerp(920, 2080, q2), lambda: hayal2(b, t, v2, sm(t, kel('F06', 'Yavuz')-.2, kel('F06', 'Yavuz')+1.2))); b.restore()
    b.yika(egri([(620, 1300), (645, 850), (785, 640), (960, 560), (1140, 640), (1285, 850), (1300, 1300)]), rgb('8a6a44'), .26, 34)
    k1, k2 = sm(t, c1-.5, c1+.1)*(1-sm(t, c1+1.2, c1+1.8)), sm(t, c2-.5, c2+.1)*(1-sm(t, c2+1.3, c2+2.1)); u3 = sm(t, r0, r1)*(1-sm(t, r1+.55, r1+2.0)); HP = math.pi/2
    def kolu(k, q, u, si):                                                                 # iki kol ayrı ayrı uzanır; gövde hiç dönmez. k: silme, u: yukarı uzanma
        x_ = 202+k*(lerp(274, 496, q)-202)-2*u+110*(math.sin(math.pi*k)+math.sin(math.pi*u)); y_ = 622+k*(lerp(276, 206, q)-50*math.sin(q*math.pi)-622)+u*(81-622); a_ = HP+k*(lerp(-.95, -.30, q)-HP)+u*(-.72-HP); kb = min(1., k+u); D_ = dirsek_alt((139, 262), (x_, y_)) if kb > 0 else (169, 438)
        return (si*x_, y_, 'ver' if u > .3 else 'dur', a_ if si > 0 else math.pi-a_, (si*lerp(169, D_[0], kb), lerp(438, D_[1], kb)))
    sag, solk = kolu(k2, q2, u3, 1), kolu(k1, q1, 0., -1); b.save(); b.tasi(960, 640); sirt(b, 0, nef(t)*1.5, 1., kol=sag, kol2=solk, alt='yok')
    for kl, cr in ((sag, min(1., q2*1.2)*lerp(1., .5, sm(t, c2+1.3, c2+2.1))), (solk, min(1., q1*1.2)*lerp(1., .5, sm(t, c1+1.2, c1+1.8)))): b.yika(daire(kl[0]+74*math.cos(kl[3]), kl[1]+74*math.sin(kl[3]), 40, 32), MUREKKEP, .8*cr, 7) if cr > 0 else None
    b.restore(); b.restore(); return b, dict(isik=960, doy=.85)
# ---- B13: karanlıkta eski sofra; Paşa silinir, kaşığı kalır
def eskisofra(t, S):
    a, e = s0('B13'), s1('B13'); k = kel('B13', 'öldürttü'); al = 1-sm(t, k-.5, k+.9); b = Tuval(S); gr = sm(t, a-.5, a+1.2); u = sm(t, kel('B13', 'İlk')-.3, kel('B13', 'Nedenini')+.8); sofra(.0+t*.5, S, b=b, ye=1-sm(t, a+1.6, a+2.6), ia=al, bos=1, kal=[(1370, 1-al)] if al < 1 else (), z=lerp(1.02, 1.30, u)+.06*ln(t, a-1.1, e+2.1), cx=lerp(960, 1170, u), cy=lerp(540, 640, u), cyz=dict(bak=(-.5, .1), gul=.1), cyon=1 if 0 else -1, by=dict(bak=(.7, 0), gul=.3*(1-sm(t, kel('B13', 'padişah'), k))))
    if 0 < al < 1: cx = 1540; b.yika(daire(1540, 660, 330*(1-al)+80, 420), MUREKKEP, .55*math.sin(al*math.pi), 46)
    b.yika(dik(-200, -200, W+200, H+200), rgb('1c1620'), lerp(1., .46, gr)); isik_(b, lerp(900, 1380, u), lerp(900, 960, u), lerp(900, 420, u), rgb('ffd89a'), .30*gr); return b, dict(isik=900, doy=.55)
k_ = kel
PLAN = [('kardes', s0('F01')-.8, kardes, dict(sure=1., x=1760, y=420)), ('ikiisik', s0('F02')-.8, ikiisik, None), ('okd', s0('F03')-.9, okd, None), ('okyak', k_('F03', 'bir ok')+.42+.36, okyak, None), ('okkagit', k_('F03', 'kâğıdı')-.35, okkagit, None), ('yenisofra', s0('F12')-.9, yenisofra, dict(sure=.9, erit=True)), ('oyun', k_('F12', 'Mustafa')-.35, oyun, None),
 ('yalvar', s0('F04')-.9, yalvar, dict(sure=1.1, erit=True)), ('ucyol', s0('F05')-.9, ucyol, None), ('eskisofra', s0('B13')-1.1, eskisofra, dict(sure=1.2, x=1750, y=60))]
