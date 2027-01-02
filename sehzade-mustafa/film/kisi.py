"""Gövde: kaftan, yen, kuşak. Baş birimiyle aynı ölçü: baş merkezi (0,0), omuz ~y=205, oturan gövde ~y=560'ta biter."""
from yuz import *
from yuz import _isikyeri
from kumas import *
from el import el, el_yine, pz, POZ, MANSET
GIY = {   # dış kaftan, desen, içlik, içlik deseni, kuşak
 'baba': (LAL, lambda: cintemani(LAL), rgb('d8c49a'), lambda: nokta(HARDAL), ZUMRUT), 'babay': (NAR, lambda: cintemani(NAR), rgb('8a7a5c'), lambda: nokta(KUM), MUREKKEP),
 'ibr': (LACIVERT, lambda: bulut(), SOMON, lambda: nokta(NAR), SAFRAN), 'rus': (ZUMRUT, lambda: karanfil(KUM, rgb('6f9a7f')), HARDAL, lambda: nokta(NAR), LACIVERT),
 'musc': (AK, None, rgb('fbf7ee'), None, rgb('f0e9da')),
 'anne': (MOR, lambda: karanfil(HARDAL, CAGLA), GUL, lambda: nokta(NAR), SAFRAN), 'annei': (MOR, None, KULRENGI, None, SEPYA), 'anney': (DUMAN, None, KULRENGI, None, SEPYA),
 'hur': (rgb('c8643c'), lambda: bulut(SAFRAN), KUM, lambda: nokta(NAR), ZUMRUT),
 'kapici': (HARDAL, lambda: lale(NAR, ZUMRUT, HARDAL), KUM, None, NAR), 'yahya': (rgb('8a5a3a'), None, KUM, None, LACIVERT), 'asker': (rgb('6d7f8f'), None, KUM, None, NAR), 'cih': (GOK, lambda: nokta(AK), KUM, None, LACIVERT)}
FIRUZE = rgb('2b868c')
def mk(): return (AK, cintemani(AK, rgb('efe8da')), rgb('fbf7ee')) if beyaz() else (FIRUZE, cintemani(FIRUZE, rgb('cfe3d6')), rgb('f0e2c0'))   # kaftan, desen, kol ağzı
def _mgiy(D): return lambda: (AK, cintemani(AK, rgb('efe8da')) if D else None, rgb('fbf7ee'), None, rgb('f0e9da')) if beyaz() else (FIRUZE, mk()[1], rgb('ead6a6'), nokta(NAR), LAL)
class _Giy(dict):
    def __getitem__(s, k): v = dict.__getitem__(s, k); return v() if callable(v) else v
GIY = _Giy(GIY); GIY['mus'] = _mgiy(1); GIY['musg'] = _mgiy(0)
SAAT = [0.]                                                                               # film.kare her karede yazar; duran kişi de soluk alır, başı oynar
def _can(k, t):
    f = (sum(map(ord, k))*1.713) % 6.283; i = int((t+f)//2.3); u = min(1., ((t+f) % 2.3)/.16); r = lambda j: (math.sin(j*12.9898+f*78.2)*43758.5453) % 1-.5; g = [r(i-1)+(r(i)-r(i-1))*u, r(i+70)+(r(i+71)-r(i+70))*u]
    return .15*math.sin(t*.83+f)+.09*math.sin(t*1.57+2*f), 2.6*math.sin(t*.61+f*3), (g[0]*.22, g[1]*.14)
def _L(b): z = b.olcek()*b.S; return min(2., max(.60, (.95/max(.05, z))**.6))
def kumas(b, p, c, D=None, ol=1., w=4.4, golge=.45, kay=(0., 0.), aci=0., kon=True, yan=-1):
    """Bir kumaş parçası: boya, desen, kenar gölgesi, kamış kontur. Mustafa'nın akında gölge yalnız soluk sepya."""
    ak = sum(c) > 735; b.boya(p, c); (b.desen(p, D, *kay, ol, aci) if D else None); r = p.getBounds(); b.save(); b.kirp(p); g = rgb('cbbfa8') if ak else kar(c, MUREKKEP, .55); a = golge*(.55 if ak else 1.); W_ = r.width(); H_ = r.height()
    x0 = r.left() if yan < 0 else r.right(); s_ = -yan; b.yika(egri([(x0-20*s_, r.top()-20), (x0+W_*.16*s_, r.top()-10), (x0+W_*.10*s_, r.top()+H_*.5), (x0+W_*.22*s_, r.bottom()+20), (x0-20*s_, r.bottom()+20)]), g, a, max(6, W_*.06)); b.restore(); b.kontur(p, w*_L(b), MUREKKEP, uc=.55, en=44) if kon else None
def kivrim(b, P, w=3.2, c=None, a=.75, **k): b.hat(firca(P, w*_L(b), **k), c or MUREKKEP, a)
def yen(b, O, D_, B, w0, w1, c, D=None, ol=1., n=5, tohum=1, kol_agzi=None, aci=None, gv=None, eri=False):
    """Yen: omuz O, dirsek D_, bilek B. Omuz başı gövdeye karışır; çizgi koltuktan başlar. Dirsekte toplanan kıvrımlar. eri: omuz başı altındaki gövdeye yumuşakça erir (yuvarlak kapak izi kalmaz); ön kol omza katlanmışsa erimez."""
    O, D_, B = (np.array(q, float) for q in (O, D_, B)); Q = ornek([O, O*.45+D_*.55+(D_-O)[::-1]*(.02, -.02), D_, D_*.5+B*.5+(0, 4), B], 30); u = np.linspace(0, 1, 30); w = w0+(w1-w0)*u**.9; w = w*(1+.10*np.exp(-((u-.5)/.12)**2)); p = serit(Q, w); p = skia.Op(p, daire(*Q[1], w0*.5), skia.kUnion_PathOp) or p; d = turev(Q); d /= np.hypot(d[:, 0], d[:, 1])[:, None]+1e-6; N_ = np.stack([-d[:, 1], d[:, 0]], 1); er_ = 0.
    if eri: u_ = float(min(np.hypot(*(Q[13:]-Q[1]).T)-w[13:]*.5)); u_ = max(0., min(1., (u_-58)/46)); er_ = u_*u_*(3-2*u_)
    if er_ > .01: R_y = p.getBounds(); [q.saveLayer(skia.Rect.MakeLTRB(R_y.left()-24, R_y.top()-24, R_y.right()+24, R_y.bottom()+24), None) for q in b.k]
    kumas(b, p, c, D, ol, kay=tuple(O), aci=math.atan2(*(D_-O)[::-1])-math.pi/2 if aci is None else aci, kon=False); L = _L(b)
    ak = sum(c) > 735; b.save(); b.kirp(p); r = rg(tohum, 3); s_ = 1 if (D_[0]-O[0])*(B[1]-O[1])-(D_[1]-O[1])*(B[0]-O[0]) < 0 else -1
    alt_ = [tuple(q) for q in Q[3:]+N_[3:]*(w[3:]*(.5 if d[14][0]*N_[14][1] > 0 else -.5))[:, None]]; b.yika(serit(np.array(alt_), np.full(27, w0*.5)), rgb('cbbfa8') if ak else kar(c, MUREKKEP, .55), .30 if ak else .5, 10)
    for i in range(n): j = int(9+15*i/max(1, n-1)); e = Q[j]+N_[j]*w[j]*.5*s_; m = Q[j]+N_[j]*w[j]*r.uniform(-.05, .2)*s_+d[j]*w[j]*.10; kivrim(b, [e, m, Q[j]-N_[j]*w[j]*r.uniform(.1, .4)*s_+d[j]*w[j]*r.uniform(.15, .4)], 3.2, a=.7 if not ak else .5, uc=(.5, .05))
    b.restore()
    om = daire(*Q[1], w0*.60); om = (skia.Op(om, gv, skia.kIntersect_PathOp) or om) if gv is not None else om; sp = skia.Simplify(p) or p; b.C.save(); b.C.clipPath(om, skia.ClipOp.kDifference, True); b.kontur(sp, 4.6, MUREKKEP, uc=.6, en=70) if 0 else b.hat(kontur(sp, 4.4*L, uc=.6, en=70, tohum=tohum)); b.C.restore()
    if er_ > .01:
        d0 = Q[6]-Q[0]; d0 = d0/(np.hypot(*d0)+1e-6); m_ = Q[1]; a0, a1 = m_-d0*(w0*.5+3), m_+d0*50; q = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut, Shader=skia.GradientShader.MakeLinear([tuple(map(float, a0)), tuple(map(float, a1))], [skia.ColorSetARGB(int(255*er_*v), 0, 0, 0) for v in (1., .92, .50, .12, 0.)], [0., .30, .60, .85, 1.] if not D else [0., .45, .49, .53, .57]));          # desenli kumaşta geçiş kısa: iki desen üst üste binip hayalet olmaz, yen dikişi gibi durur
        [k_.drawPath(daire(*m_, w0*.5+46), q) for k_ in b.k]; b.restore()
    MANSET[0] = None
    if kol_agzi:
        i = 26 if np.hypot(*(O-B)) < 900 else 28; q = serit(Q[i:], w[i:]*1.04); wu = float(w[-1]*1.04); M_ = b.C.getTotalMatrix(); u_ = d[-1]; U_ = Q[-1]; ko = kar(kol_agzi, SEPYA if not ak else rgb('8d7f68'), .55)
        def ust(): b.save(); [k_.setMatrix(M_) for k_ in b.k]; b.boya(q, kol_agzi); b.save(); b.kirp(q); b.yika(serit(np.array([U_-u_*9, U_+u_*3]), np.full(2, wu)), ko, .30, 5); b.restore(); b.kontur(q, 3.2*L, en=20); b.restore()
        def agiz(): a_ = math.atan2(u_[1], u_[0]); b.save(); [k_.setMatrix(M_) for k_ in b.k]; b.tasi(*U_); b.don(a_); e_ = daire(0, 0, wu*.17, wu*.49); b.boya(e_, kar(ko, MUREKKEP, .35)); b.kontur(e_, 3.0*L, en=24); b.restore()
        ust(); MANSET[0] = dict(b=b, M=M_, uc=tuple(float(v) for v in U_), w=wu, ust=ust, agiz=agiz)
    return Q[-1], math.atan2(*(Q[-1]-Q[-4])[::-1])
def dirsek(O, B, l1, l2, yon=1):
    dx, dy = B[0]-O[0], B[1]-O[1]; L = min(l1+l2-1, max(abs(l1-l2)+1, math.hypot(dx, dy))); a = math.acos(max(-1, min(1, (l1*l1+L*L-l2*l2)/(2*l1*L)))); t = math.atan2(dy, dx)+a*yon; return (O[0]+l1*math.cos(t), O[1]+l1*math.sin(t))
def dirsek_alt(O, B, l1=190, l2=185):
    """İki çözümden aşağıda kalan dirsek: kalkan kol kanat gibi yukarı kırılmaz."""
    return max((dirsek(O, B, l1, l2, i) for i in (1, -1)), key=lambda p: p[1])
def _dusen(b, yon, golge, guc=1.): q = egri([(-190, -40), (-120, -190), (40, -230), (150, -120), (130, 60), (230, 220), (250, 560), (-240, 560), (-240, 240), (-130, 80)]); b.save(); b.tasi(golge[0]*yon, golge[1]); b.yika(q, SEPYA, (golge[2] if len(golge) > 2 else .5)*guc, golge[3] if len(golge) > 3 else 26); b.restore()
def zemin_golgesi(b, x, y, s, yon, golge, guc=1.):
    """Figürün duvara düşen gölgesi, figürden ayrı. Çarpım gölgesi b.kat(alfa) içinde çizilirse katman açıldığı karede duvarın rengi değişiyor; silinen figürün gölgesi bu yüzden katmanın dışında, kendi gücüyle söner."""
    b.save(); b.tasi(x, y); b.olc(s*yon, s); _dusen(b, yon, golge, guc); b.restore()
def kisi(b, x, y, s=1., yon=1, k='mus', yuz=None, sag=None, sol=None, egil=0., alt='yok', gs=None, bk=(0., 0.), nefes=0., giy=None, faz=0., yur=0., golge=None, kusak=True, ara=None):
    """Bir kişi. ara(b): gövde biriminde, iki kolun arasında çizilen nesne (elde tutulan). (x,y) baş merkezi. alt: 'yok' belden yukarı · 'bagdas' · 'ayak' ayakta. gs: gövdenin başa oranı (çocukta küçük).
    sag (yakın kol), sol (uzak kol): dict(b=(bilek), a=açı, p=poz, e=elde çizici, y=ayna, d=dirsek)."""
    c, D, ic, Di, ku = giy or GIY[k]; D = D() if callable(D) else D; Di = Di() if callable(Di) else Di; K_ = KISI[k]; ce_, cb_, cg_ = _can(k, SAAT[0]); egil += ce_; bk = (bk[0]+cb_, bk[1]); yuz = dict(yuz or {}); _b = yuz.get('bak', (0., 0.)); yuz['bak'] = (_b[0]+cg_[0], _b[1]+cg_[1]); coc = K_.get('cocuk', 0); gs = gs or (.70 if coc else .92 if K_.get('kadin') else 1.); b.save(); b.tasi(x, y); b.olc(s*yon, s); ((b.tasi(0, 1130), b.don(.013*yur*math.sin(faz)), b.tasi(0, -1130)) if yur and alt == 'ayak' else None)
    if golge: _dusen(b, yon, golge)
    isk = ISIK[0]; sgi = (1 if _isikyeri(b)[0] > 0 else -1) if isk else 0; ([q.saveLayer(None, None) for q in b.k] if isk else None)
    ort = K_.get('serpus') == 'ortu'; (b.save(), b.tasi(bk[0], bk[1]), b.don(egil*.05), ortu_sirt(b, K_, _L(b)), b.restore()) if ort else None
    ty = 128-26*coc; b.save(); b.tasi(0, ty); b.olc(gs); b.tasi(0, -150); L = _L(b); T = K_['ten']; n = nefes*3; ak = sum(c) > 735; Z = lambda q: (q[0]/1., q[1])
    if alt == 'bagdas': p = egri([(-120, 430), (-250, 500), (-350, 575), (-340, 640), (-180, 660), (0, 655), (200, 662), (350, 640), (360, 580), (260, 505), (120, 430)]); kumas(b, p, c, D, .95, kay=(0, 430)); [kivrim(b, P, 3.6) for P in ([(-60, 470), (-190, 540), (-310, 590)], [(60, 470), (190, 545), (320, 590)], [(-20, 500), (-120, 590), (-230, 640)], [(30, 500), (120, 595), (230, 645)])]
    if alt == 'ayak':
        sw = [(14+8*(i in (1, 2)))*yur*math.sin(faz+i*.9) for i in range(6)]; f1, f2 = (64*yur*math.sin(faz), 64*yur*math.sin(faz+math.pi)); u1, u2 = (20*yur*max(0., math.cos(faz)), 20*yur*max(0., -math.cos(faz)))
        for fx, f, u_ in ((60, f2, u2), (-52, f1, u1)): q = egri([(fx-40+f, 1060-u_), (fx+20+f, 1056-u_), (fx+62+f, 1100-u_), (fx+92+f, 1122-u_), (fx+84+f, 1138-u_), (fx-36+f, 1138-u_*1.5)]); b.boya(q, kar(NAR, SEPYA, .3) if not ak else rgb('e9dfcc')); b.kontur(q, 4*L)
        q = egri([(-190, 470), (186, 470), (214, 700), (252+sw[0], 1000), (258+sw[1], 1088), (130+sw[2], 1106), (0+sw[3], 1094), (-130+sw[4], 1108), (-262+sw[5], 1090), (-254+sw[0], 1000), (-214, 700)]); kumas(b, q, c, D, .95, kay=(0, 470)); b.save(); b.kirp(q); i_ = egri([(10, 470), (40, 470), (70+sw[1], 800), (104+sw[2], 1120), (-10+sw[3], 1120), (4, 800)]); b.boya(i_, ic); (b.desen(i_, Di, 10, 470, .8) if Di else None); b.yika(egri([(-20, 470), (16, 470), (24, 800), (40, 1120), (-30, 1120)]), SEPYA, .4 if not ak else .16, 7); b.restore(); kivrim(b, [(8, 470), (2, 800), (-10+sw[3], 1096)], 4.2, uc=(.5, .4)); kivrim(b, [(42, 470), (72+sw[1], 800), (104+sw[2], 1100)], 4.2, uc=(.5, .4))
        [kivrim(b, P, 3.4) for P in ([(-150, 500), (-176, 780), (-196+sw[4], 1086)], [(-84, 510), (-92, 760), (-104+sw[4], 1060)], [(128, 500), (150, 800), (178+sw[1], 1080)], [(-120, 700), (-136, 900), (-150+sw[4], 1096)], [(170, 640), (196, 860), (216+sw[1], 1084)])]
    O_u, O_y = (108, 240-n), (-130, 252-n)
    def kolu(O, v, yakin):
        v = dict(v); B = v['b']; D_ = v.get('d') or dirsek(O, B, 195, 185, v.get('yd', 1)); B, t = yen(b, O, D_, B, 116 if yakin else 112, 66, c, D, .95, tohum=7 if yakin else 11, kol_agzi=ic, gv=g if yakin else None, eri=yakin or bool(v.get('on'))); el(b, B[0]-10*math.cos(t), B[1]-10*math.sin(t), t if v.get('a') is None else v['a'], v.get('o', 1.)*(.94 if coc or K_.get('kadin') else 1.02), v.get('p', 'dur'), v.get('y', 1), T, K_['golge'], elde=v.get('e'))
    if sol and not sol.get('on'): kolu(O_u, sol, False)
    g = egri([(-50, 148-n), (-110, 172-n), (-176, 208-n), (-206, 300), (-212, 420), (-196, 520), (0, 540), (190, 520), (192, 420), (184, 300), (152, 208-n), (96, 172-n), (46, 148-n)]); kumas(b, g, c, D, .95, kay=(-20, 150))
    b.save(); b.kirp(g); i_ = egri([(-36, 130), (44, 130), (62, 190), (52, 300), (44, 420), (40, 560), (6, 560), (4, 420), (-4, 300), (-26, 190)]); b.boya(i_, ic); (b.desen(i_, Di, 10, 150, .8) if Di else None); b.yika(egri([(-40, 130), (-10, 130), (10, 300), (16, 560), (0, 560)]), SEPYA, .35 if not ak else .18, 6); b.restore()
    for j in range(5):
        yy = 216+62*j-n*(j < 2); xl, xr = -4-.4*j, 53-1.8*j
        if yy > 470: break
        for q in ([(xl-52, yy-3), (xl-26, yy+2), (xl+2, yy)], [(xr-2, yy), (xr+22, yy+2), (xr+44, yy-3)]): (b.altin(firca(q, 8, uc=(.7, .7), us=.2)) if not ak else b.hat(firca(q, 6, uc=(.7, .7), us=.2), rgb('b9ab92')))
        b.boya(daire((xl+xr)/2, yy, 5.5), ku); b.tel(daire((xl+xr)/2, yy, 5.5), MUREKKEP, 1.8*L)
    kivrim(b, [(-26, 150), (-10, 300), (0, 520)], 4.2, uc=(.5, .3)); kivrim(b, [(58, 150), (56, 300), (44, 520)], 4.2, uc=(.5, .3))
    [kivrim(b, P, 3.4) for P in ([(-150, 250), (-120, 330), (-128, 440)], [(-96, 220), (-70, 330), (-60, 470)], [(140, 260), (116, 350), (120, 450)], [(90, 250), (86, 340), (74, 470)])]
    if kusak: kq = egri([(-211, 440, 's'), (-100, 458), (0, 463), (100, 458), (193, 440, 's'), (192, 490, 's'), (100, 509), (0, 514), (-100, 509), (-205, 490, 's')]); kumas(b, kq, ku, None, w=3.8); [kivrim(b, [(-208, 452+13*i), (0, 475+11*i), (192, 452+13*i)], 2.4, a=.6, uc=(.6, .3)) for i in range(3)]
    if not coc or 1: bo = 40 if coc else 0; bn = egri([(-44, 70-bo), (40, 80-bo), (42, 140), (56, 168), (8, 196), (-34, 168), (-46, 140)]); b.boya(bn, T); b.yika(egri([(-50, 70-bo), (44, 88-bo), (44, 128), (-10, 140), (-50, 150)]), K_['golge'], .65, 9); kivrim(b, [(-45, 84), (-46, 140), (-36, 168)], 3.6); kivrim(b, [(42, 100), (43, 140), (56, 168)], 3.6)
    ya = egri([(-58, 146), (-40, 140), (-28, 166), (10, 200), (50, 170), (52, 142), (70, 148), (66, 184), (14, 226), (-46, 184)]); kumas(b, ya, c if not ak else AK, None, w=3.8)
    if not ak: b.altin(firca([(-50, 148), (-38, 176), (12, 214), (58, 178), (62, 150)], 6, uc=(.7, .7), us=.2))
    b.restore()
    if isk: yan_golge(b, sgi)
    bas(b, bk[0], bk[1]-n*.6+egil*18, 1., 1, egil*.16, k, **(yuz or {}))
    if sag or ara or (sol and sol.get('on')):
        ([q.saveLayer(None, None) for q in b.k] if isk else None); b.save(); b.tasi(0, ty); b.olc(gs); b.tasi(0, -150); (kolu(O_u, sol, False) if sol and sol.get('on') else None); (ara(b) if ara else None); (kolu(O_y, sag, True) if sag else None); b.restore(); ((yan_golge(b, sgi), b.restore()) if isk else None)          # kol da gövdeyle aynı ışığı alır; yoksa omuz başı açık bir leke gibi durur
    (b.save(), b.tasi(bk[0], bk[1]-n*.6+egil*18), b.don(egil*.16), ortu_omuz(b, K_, _L(b)), b.restore()) if ort else None
    if isk: uzak_golge(b); b.restore()
    b.restore()
def kol_(b, x, y, s, yon, k, v, uzak=True, giy=None, gs=None):
    """kisi ile aynı yerde duran birinin tek kolu: araya başka biri girdiğinde kol onun önünden geçsin diye sonradan çizilir."""
    c, D, ic, _, _ = giy or GIY[k]; D = D() if callable(D) else D; K_ = KISI[k]; coc = K_.get('cocuk', 0); gs = gs or (.70 if coc else .92 if K_.get('kadin') else 1.); b.save(); b.tasi(x, y); b.olc(s*yon, s); b.tasi(0, 128-26*coc); b.olc(gs); b.tasi(0, -150); O = (108, 240) if uzak else (-130, 252); v = dict(v); B = v['b']
    D_ = v.get('d') or dirsek(O, B, 195, 185, v.get('yd', 1)); B, t = yen(b, O, D_, B, 112 if uzak else 116, 66, c, D, .95, tohum=11 if uzak else 7, kol_agzi=ic, eri=True); el(b, B[0]-10*math.cos(t), B[1]-10*math.sin(t), t if v.get('a') is None else v['a'], v.get('o', 1.)*(.94 if coc or K_.get('kadin') else 1.02), v.get('p', 'dur'), v.get('y', 1), K_['ten'], K_['golge'], elde=v.get('e')); b.restore()
def sirt(b, x, y, s=1., c=None, sarik_=AK, tepe=None, alt='ayak', faz=0., yur=0., kol=None, D=None, ten=None, w=1., egil=0., bas_yok=False, kol2=None):
    """Arkadan: sarık, sırt, kaftan. kol: (bilek x, y, poz, açı) sağ kol uzanıyorsa; kol2 sol kol. c verilmezse Mustafa'nın o günkü kaftanı."""
    tepe = tepe or (AK if c is not None or beyaz() else NAR); kus_ = None if c is not None or beyaz() else LAL; c, D = (c, D) if c is not None else mk()[:2]
    b.save(); b.tasi(x, y); b.olc(s); L = _L(b); ak = sum(c) > 735; T = ten or KISI['mus']['ten']; gk = rgb('b9ab92'); ce_, cb_, _ = _can('sirt', SAAT[0]); egil += ce_*1.2
    isk = ISIK[0]; kn = []; ([q.saveLayer(None, None) for q in b.k] if isk else None)
    if yur: b.tasi(0, 1100); b.don(.016*yur*math.sin(faz)); b.tasi(0, -1100)
    if alt == 'ayak':
        sw = [16*yur*math.sin(faz+i*.9) for i in range(6)]; f = 26*yur*math.sin(faz)
        for fx, q_ in ((-60, f), (60, -f)): q = egri([(fx-38, 1060+q_*.4), (fx+38, 1060+q_*.4), (fx+44, 1126+q_*.5), (fx, 1142+q_*.5), (fx-44, 1126+q_*.5)]); b.boya(q, rgb('e9dfcc') if ak else kar(NAR, SEPYA, .4)); b.kontur(q, 4*L)
        q = egri([(-190, 440), (190, 440), (222, 700), (262+sw[0], 1000), (268+sw[1], 1090), (130+sw[2], 1110), (0+sw[3], 1098), (-130+sw[4], 1110), (-268+sw[5], 1090), (-262+sw[0], 1000), (-222, 700)]); kumas(b, q, c, D, .95, kay=(0, 470)); [kivrim(b, P, 3.6, c=gk if ak else None) for P in ([(0, 500), (4, 800), (0+sw[3], 1096)], [(-110, 500), (-130, 800), (-150+sw[4], 1092)], [(110, 500), (134, 800), (150+sw[2], 1092)], [(-60, 620), (-64, 840), (-76+sw[4], 1080)], [(60, 620), (70, 840), (80+sw[2], 1080)], [(-176, 560), (-204, 800), (-226+sw[5], 1080)], [(176, 560), (204, 800), (226+sw[1], 1080)])]
    g = egri([(-50, 112), (-112, 160), (-184, 208), (-214, 320), (-214, 440), (-194, 530), (0, 545), (194, 530), (214, 440), (214, 320), (184, 208), (112, 160), (50, 112)])
    def yk(si, B=None, poz='dur', a=None, d_=None, ag=1.):                                  # ag < 1: verilen duruşla sarkan kol arasında
        O = (139*si, 262); sw_ = yur*math.sin(faz)*si; BR, dR = ((202+8*abs(sw_))*si, 622-46*max(0, sw_)+4*max(0, -sw_)), (O[0]+(30+10*max(0, sw_))*si, 438); d_ = dR if B is None else d_ or dirsek(O, B, 190, 185, 1 if si < 0 else -1); B = B or BR; m_ = lambda p, q: tuple(p[i]+(q[i]-p[i])*ag for i in (0, 1))
        if ag < 1: B, d_, a = m_(BR, B), m_(dR, d_), math.pi/2+((math.pi/2 if a is None else a)-math.pi/2)*ag
        yen(b, O, d_, B, 112, 74, c, D, tohum=3+si, kol_agzi=c, gv=g); a_ = math.pi/2 if a is None else a; el(b, B[0]-9*math.cos(a_), B[1]-9*math.sin(a_), a_, 1., poz, -si, T)
    if kol: yk(1, kol[:2], *kol[2:])
    else: yk(1, None, 'dur')
    yk(-1, kol2[:2], *kol2[2:]) if kol2 else yk(-1, None, 'dur'); kumas(b, g, c, D, .95, kay=(0, 150)); [kivrim(b, P, 3.4, c=gk if ak else None) for P in ([(0, 190), (4, 330), (0, 500)], [(-96, 210), (-80, 330), (-70, 470)], [(96, 210), (80, 330), (70, 470)], [(-160, 260), (-136, 360), (-140, 450)], [(160, 260), (136, 360), (140, 450)])]
    ku = kar(c, SEPYA, .12) if ak else kus_ or ZUMRUT; kq = egri([(-214, 436, 's'), (-100, 454), (0, 458), (100, 454), (214, 436, 's'), (209, 488, 's'), (100, 506), (0, 510), (-100, 506), (-209, 488, 's')]); kumas(b, kq, rgb('f0e9da') if ak else ku, None, w=3.8); [kivrim(b, [(-211, 448+13*i), (0, 471+12*i), (211, 448+13*i)], 2.4, a=.6, uc=(.6, .3)) for i in range(3)]
    bn = egri([(-46, 40), (46, 40), (48, 104), (58, 126), (0, 140), (-58, 126), (-48, 104)]); b.boya(bn, T); b.yika(bn, rgb('cf9468'), .5, 6); b.kontur(bn, 3.8*L); YAKA = egri([(-65, 104), (0, 128), (65, 104), (75, 136), (0, 168), (-75, 136)])
    if isk: lx = _isikyeri(b)[0]; sgi = 0 if abs(lx) < 190 else 1 if lx > 0 else -1; (yan_golge(b, 1, 900., 300., 1.) if not sgi else yan_golge(b, sgi, 210., -90., 1.)); [kenar_isigi(b, q_, sgi) for q_ in ([g, q] if alt == 'ayak' else [g])]
    (sirt_bas(b, egil, sarik_, tepe, T, isk=sgi if isk else None) if not bas_yok else None); kumas(b, YAKA, c, None, w=3.8)
    if isk: uzak_golge(b); b.restore()
    b.restore()
def sirt_bas(b, egil=0., sarik_=AK, tepe=AK, T=None, sac=None, isk=None, yas=0.):
    """Arkadan baş: sarığın altında kısa kesilmiş saç, düz ense çizgisi, altında çıplak ense. Yüze benzememesi için saç çeneye doğru daralmaz."""
    L = _L(b); T = T or KISI['mus']['ten']; sc = sac or KISI['mus']['sac']; ([q.saveLayer(None, None) for q in b.k] if isk is not None else None); gt = rgb('b97a4e')
    b.save(); b.don(egil*.1); q = egri([(-76, -66), (76, -66), (77, -14), (70, 26), (60, 62), (56, 100), (60, 136), (0, 150), (-60, 136), (-56, 100), (-60, 62), (-70, 26), (-77, -14)]); b.boya(q, T)
    b.save(); b.kirp(q); b.yika(egri([(-90, 10), (-52, 30), (-42, 90), (-50, 150), (-100, 150)]), gt, .55, 11); b.yika(egri([(90, 10), (56, 30), (48, 90), (54, 150), (100, 150)]), gt, .34, 11); b.yika(egri([(-16, 52), (0, 44), (16, 52), (9, 128), (-9, 128)]), gt, .40, 8); b.yika(dik(-90, 120, 90, 160), gt, .5, 9)
    sa = egri([(-84, -70), (84, -70), (82, -14), (72, 14), (58, 33), (40, 40), (20, 43), (0, 45), (-20, 43), (-40, 40), (-58, 33), (-72, 14), (-82, -14)]); b.boya(sa, kar(sc, T, .10)); ac = kar(sc, rgb('a88a68') if not yas else AK, .34+.2*yas); ko = kar(sc, MUREKKEP, .45)
    r = rg(5, 8)
    for i in range(26): x = r.uniform(-76, 76); d = 1-(x/96)**2; y0 = r.uniform(-60, -18); y1 = y0+r.uniform(26, 52); y1 = min(y1, 22+22*d); b.hat(firca([(x, y0), (x+r.uniform(-3, 3), (y0+y1)/2), (x*.95, y1)], 2.3*L, uc=(.15, .1), us=.5), ac if i % 3 == 1 else ko, .42 if i % 3 == 1 else .7)
    for i in range(21): x = -60+6*i+r.uniform(-2, 2); d = 1-(x/92)**2; b.hat(firca([(x, 22+10*d), (x*.96, 31+14*d+r.uniform(-4, 5))], 3.1*L, uc=(.9, .1), us=.4), sc, .85)
    b.restore()
    for i in (-1, 1): kivrim(b, [(i*76, -40), (i*77, -14), (i*70, 26), (i*60, 62), (i*56, 100), (i*59, 134)], 3.6, a=.95, uc=(.5, .35)); kivrim(b, [(i*17, 60), (i*13, 92), (i*19, 126)], 2.2, a=.34, uc=(.2, .1))
    for i in (-1, 1): q_ = egri([(i*71, -30), (i*84, -38), (i*94, -26), (i*92, -4), (i*82, 15), (i*72, 17)]); b.boya(q_, T); b.save(); b.kirp(q_); b.yika(egri([(i*64, -40), (i*78, -36), (i*76, 20), (i*64, 20)]), gt, .6, 4); b.restore(); b.kontur(q_, 3.2*L, en=40); kivrim(b, [(i*85, -27), (i*87, -12), (i*79, 6)], 2.2, a=.5, uc=(.3, .1))
    _sarik_arka(b, L, sarik_, tepe)
    if isk is not None: (yan_golge(b, 1, 900., 300., 1.) if not isk else yan_golge(b, isk, 130., -60., 1.)); kenar_isigi(b, egri([(-136, -128), (-128, -196), (-70, -238), (0, -248), (70, -238), (128, -196), (136, -128), (96, -72), (0, -52), (-96, -72)]), isk, 13., .7)
    b.restore(); (b.restore() if isk is not None else None)
def _halka(h, psi, T0=-1.45, T1=1.45, fi=.30, n=15, R=(137., 98.), cy=-150.):
    """Sarığın bir sarımı: kürenin h yüksekliğindeki çember, alttan bakışla (fi) yukarı kabarır, psi kadar yana yatar. Görünen yarısı."""
    u = np.linspace(T0, T1, n); r = math.sqrt(max(0., 1-h*h)); X = r*np.sin(u); Y = h*math.cos(fi)+r*np.cos(u)*math.sin(fi); return [(float(R[0]*(x*math.cos(psi)-y*math.sin(psi))), float(cy-R[1]*(x*math.sin(psi)+y*math.cos(psi)))) for x, y in zip(X, Y)]
def _sarik_arka(b, L, c, tepe):
    """Arkadan sarık: tülbent küreyi dolanır. Altta sağa yatık sarımlar, üstünde ters yöne geçen geniş bir sarım; ucu arkada içeri sokulu."""
    ak = sum(c) > 735; t = egri([(-40, -222), (-34, -286), (0, -296), (34, -286), (40, -222)]); kumas(b, t, tepe, None, w=4.); [kivrim(b, [(x*.9, -288), (x, -240)], 2.2, a=.35) for x in (-20, 2, 22)]
    p = egri([(-136, -128), (-128, -196), (-70, -238), (0, -248), (70, -238), (128, -196), (136, -128), (96, -72), (0, -52), (-96, -72)]); kumas(b, p, c, None, w=4.6, golge=.5); g = rgb('b5a78c') if ak else kar(c, MUREKKEP, .55); gz = .62 if ak else .7
    b.save(); b.kirp(p); b.yika(egri([(-150, -96), (-60, -70), (40, -66), (150, -100), (150, -30), (-150, -30)]), g, .55 if ak else .6, 15)
    for i, h in enumerate((-.66, -.44, -.22, .02, .26, .50, .72)): kivrim(b, _halka(h, .24, -1.5, 1.5), 2.7+(i % 3 == 0)*.8, a=gz*(.62 if i % 2 else .9), uc=(.35, .25))
    K_ = [_halka(h, -.50, -1.57, 1.57) for h in (-.34, .20)]; sr = egri(K_[1]+K_[0][::-1]); b.save(); b.tasi(3, 9); b.yika(sr, g, .55, 7); b.restore(); b.boya(sr, c); b.save(); b.kirp(sr); b.yika(serit(np.array(K_[0]), np.full(15, 26.)), g, .38, 7); b.restore()
    [kivrim(b, q, 3.4, a=.9, uc=(.5, .4)) for q in K_]; [kivrim(b, _halka(h, -.50, a0, a1), 2.3, a=gz*.72, uc=(.3, .1)) for h, a0, a1 in ((-.21, -1.3, .9), (-.08, -.6, 1.4), (.05, -1.4, .5))]
    b.restore(); b.kontur(p, 4.6*L, MUREKKEP, uc=.55, en=44); b.altin(firca([(-37, -237), (0, -230), (37, -237)], 9, uc=(.7, .7), us=.2)) if ak else None
__all__ = [n for n in globals() if not n.startswith('_')]+['_L']
