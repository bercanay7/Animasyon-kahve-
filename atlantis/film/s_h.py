"""En ağır dört an: kalkan duvarı, şehrin içinden batış, ordunun yutulması, yarım kalan satır."""
from s_c import *
from s_c import _rs
ALTP = (('altin', 'zirnik', 'bal', 'isik', 'tunc'), ('zirnik', 'isik', 'altin', 'kum', 'bal'))
GECEP = (('civit', 'gece', 'lacivert', 'mavi', 'civit'), ('lacivert', 'mavi', 'civit', 'turkuaz', 'gece'))
def pch(t, K):
    """(t, değer) anahtarları arasında duraksamadan akan eğri"""
    from scipy.interpolate import PchipInterpolator as P
    T = [q[0] for q in K]; return float(P(T, [q[1] for q in K])(min(max(t, T[0]), T[-1])))
def mizrak(c, x0, y0, x1, y1, w=6.):
    """(x0,y0) dip, (x1,y1) uç"""
    a = math.atan2(y1-y0, x1-x0); c.drawPath(serit([(x0, y0), (x1, y1)], (w, w*1.15, w*.8), 10), duz('toprak')); c.save(); c.translate(x1, y1); c.rotate(math.degrees(a)); c.scale(w/6, w/6); koy(c, yol([(-6, 0, 1), (4, -13), (62, 0, 1), (4, 13)]), duz('tunc'), [('isik', 3)], ('is_', 1.2)); c.restore()
def direnis(k, t):
    """altın dalga üstlerine devrilir; omuz omuza kalkanlar onu tutar, sonra geri iter"""
    from s_d import kalkan
    c = k.c; w = Z['D04'][0]+.12; a = kel('D03', 'Tek')+1.2; it = ara(t, w-.10, w+.55); cek = adim(t, w+.05, w+2.3); cek = 1-(1-cek)**2.2; yk = ara(t, a-.4, w-.3); nab = math.sin(t*5.2)*.5+math.sin(t*8.3+1)*.3; bas_ = yk*(1-it)
    c.drawPaint(boya('sal', ('kum', 'bal', 'krem', 'gul', 'zirnik'), 1.7, 0, t*10, 0)); c.drawPaint(duz('asi', .30*(1-cek))); isik_hale(c, 1500, 260, 900, 'isik', .25+.55*cek); vr = math.exp(-max(0, t-w)*3.2)*(t > w-.05); zz = 1.03+.05*bas_-.02*cek; c.save(); c.translate(960+16*vr*math.sin(t*41)+2.4*nab*bas_, 540+10*vr*math.sin(t*53+1)); c.scale(zz, zz); c.translate(-960, -540)      # vuruşta kadraj sarsılır
    koy(c, yol([(x, 800+10*math.sin(x*.006+t*1.2)) for x in range(-80, 2041, 90)]+[(2040, 1200, 1), (-80, 1200, 1)]), boya('dalga', DENIZ, .9, 0, t*30), [('krem', 8), ('acik', 4)]); koy(c, yol([(760, 1110), (980, 930), (1300, 860), (1700, 830), (2060, 840), (2060, 1200, 1), (760, 1200, 1)]), boya('iri', ('kum', 'bal', 'zeytin', 'kiremit', 'fistik'), .9), [('krem', 8)])
    h = (800+36*nab*bas_+60*yk)*(1-.62*cek); X = 600+300*yk+14*nab*bas_-1700*cek; Y = 1130+60*cek
    def dalga_():
        for i, (q, z, kk) in enumerate(((1.0, 1.0, 1.9), (.63, 1.035, 2.5))): gemi(c, X-h*q, Y-h*z+22+8*math.sin(t*2+i), kk*(1-.3*cek), ('isik', 'zirnik')[i], 'toprak', 'nar', t, i, True, a=(4, 9)[i]-24*cek*(1 if i % 2 else -1))
        koy(c, yol([(X-h*2.6-300, Y+100, 1), (X-h*2.6-300, Y-h*.70), (X-h*1.9, Y-h*.84), (X-h*1.35, Y-h*.90), (X-h*.95, Y-h*.98), (X-h*.55, Y-h*.97), (X-h*.30, Y-h*.80), (X-h*.36, Y-h*.45), (X-h*.20, Y+100, 1)]), boya('dalga', ALTP[0], 1.5, -14, t*46, 0), [('krem', 9), ('isik', 5)], ('tunc', 2))
        for i in range(3): ss = i*.22+.18; c.drawPath(serit([(X-h*2.6, Y-h*(.62-ss)), (X-h*1.7, Y-h*(.78-ss)+10*math.sin(t*2+i)), (X-h*1.05, Y-h*(.86-ss*1.2)), (X-h*.62, Y-h*(.70-ss*1.3))], (3, 9, 7, .5), 40), duz(('krem', 'isik')[i % 2], .85))
        kivrik(c, X, Y, h, -1, t, s=2, n=4, pal=ALTP, kenar=('krem', 'isik'), en=.98, kal=1.35)
    def etek():
        n = 1-cek; n > .02 and [koy(c, yol([(-80, 1300, 1), (-80, 880+60*i+300*cek), (180, 868+60*i+12*math.sin(t*2.6+i)+300*cek), (430, 900+56*i+14*math.sin(t*2.2+i*2)+300*cek), (680, 950+50*i+12*math.sin(t*3+i)+300*cek), (900, 1022+40*i+300*cek), (1120, 1100+30*i+300*cek), (1300, 1300, 1)]), boya('dalga', ALTP[i], .9, 0, t*(90+30*i), i*80), [('krem', 8), ('isik', 4)], ('tunc', 1.5)) for i in range(2)]
    dalga_(); r = _rs(5); ad_ = adim(t, w+.1, w+2.4); ge = -58*bas_-8*nab*bas_+92*it+150*(1-(1-ad_)**1.6)+(9*math.sin(ad_*12.5) if 0 < ad_ < 1 else 0); it2 = ara(t, w-.06, w+.22)*(1-.45*ara(t, w+.5, w+1.6))          # itilirler, sonra omuz omuza üstüne yürürler
    ar_ = [(1130+j*170+20*math.sin(j*2)-ge*.7, 392+16*math.sin(j*1.7)) for j in range(7)]
    for j, (x, y) in enumerate(ar_): mizrak(c, x+66+16*bas_, 900, x+18-70*it2, y-286-18*math.sin(j*2.1), 4.6)                          # arka sıra: mızraklar başların arkasında dik durur
    for j, (x, y) in enumerate(ar_): c.save(); c.translate(x, y); c.rotate(-8*bas_-3+4*it2, 30, 560); _bas_er(c, ('er2', 'kadin', 'er', 'kadin2')[j % 4], t, j); c.restore()
    for j, (x, kim) in enumerate(((1800, 'er2'), (1520, 'kadin'), (1250, 'er'), (985, 'kadin2'))):                                     # ön sıra: mızrak başın üstünden, elde
        y = 372+(16 if j % 2 else 0)+4*math.sin(t*1.2+j)+10*bas_; x -= ge; its = 120*it2*(1+.12*math.sin(j*2.4)); hx, hy = x+40-its*.42, y-206+10*nab*bas_+14*it2; mizrak(c, hx+330, hy-92+10*it2, hx-430-its*.55, hy+12-22*it2+5*nab*bas_, 7.6)
        ic = lambda X, Y: ((X-x)/1.95, (Y-y)/1.95); c.save(); c.translate(x, y); c.rotate(-10*bas_-3+7*it2, 60, 640); c.translate(-x, -y); yarim(c, kim, x, y, 1.95, False, t, j, arka=((( 34, 176), ic(hx, hy), -1, dict(L=(150, 158), w=(33, 24, 17), poz='tut', elm=80, elk=1.15)),), egik=-6*bas_+5*it2, kas=-1.*(1-cek)+.45*cek, bak=.35*bas_, goz_=1-.52*bas_, agiz=.95*it2*(1-ara(t, w+1., w+1.9))); c.restore()
    for j, x in enumerate((1690, 1440, 1185, 935)): kalkan(c, x-ge*1.12-46*it2, 850+(16 if j % 2 else 0)+70*ara(t, w+1.8, w+2.9)+4*nab*bas_, 214, 3-j)
    etek()
    if bas_ > .02 or it > 0:                                                                                                             # dalganın kalkana vurduğu yerde altın sıçrar
        for i in range(42): f = (t*(1.2+.5*r.random())+r.random()) % 1; an = math.radians(r.uniform(150, 285)); d = f*(120+300*r.random()); x0 = 760-ge-300*cek*f; y0 = 690+r.uniform(-130, 190); g_ = (bas_*.9+it*(1-cek))*(1-f); g_ > .03 and koy(c, daire(x0+d*math.cos(an), y0+d*math.sin(an)+190*f*f, (5+13*r.random())*(1-f*.5)), duz(('altin', 'isik', 'zirnik')[i % 3], min(1, g_*2)))
    it > 0 and isik_hale(c, 800, 640, 620*it, 'isik', .75*it*(1-ara(t, w+.3, w+1.5)))
    c.restore()
def _bas_er(c, kim, t, s): q = KIM[kim]; bogaz(c, kim, 0); govde(c, kim); c.save(); c.translate(-8, 14); bas(c, kim, goz_=.8, kas=-.4); c.restore()
# ---- batış
SEHIR = {}
EVLER = []
def _sehir_ciz(c):
    """Atlantis, limandan bakınca: üç sur, üç sıra ev, tepede tapınak ve ona çıkan merdiven"""
    r = _rs(77); EVLER.clear()
    koy(c, yol([(-80, 640), (200, 560), (480, 470), (740, 424), (960, 414), (1180, 424), (1440, 470), (1720, 560), (2000, 640), (2000, 1500, 1), (-80, 1500, 1)]), boya('kumlu', ('kum', 'bal', 'krem', 'kiremit', 'bal'), .9), [('krem', 8), ('bal', 4)], ('toprak', 2))
    [servi(c, x, y, 3.2) for x, y in ((420, 520), (1500, 520), (330, 560), (1590, 560))]; saray(c, 640, 470, 2.25, 4, 'beyaz', 'gulbahar'); saray(c, 1280, 470, 2.25, 4, 'beyaz', 'nar'); tapinak(c, 960, 440, 2.75, 'gumus', 'altin')
    for q, (y, kk, n, sur, w, eg) in enumerate(((560, 2.6, 17, ('nar', 'kor', 'altin', 'isik', 'gulbahar'), 44, 70), (735, 3.3, 14, ('kalay', 'gumus', 'beyaz', 'civit', 'kalay'), 52, 80), (935, 4.2, 11, ('tunc', 'bal', 'altin', 'asi', 'zirnik'), 62, 90))):
        f = lambda x: y+eg*((x-960)/1000)**2
        koy(c, yol([(x, f(x)+26) for x in range(-100, 2061, 120)]+[(2060, f(960)+420, 1), (-100, f(960)+420, 1)]), boya('tas', ('kum', 'bal', 'krem', 'kiremit', 'zeytin'), .8, 0, q*90, 0), [('krem', 5)], ('toprak', 1.4))
        for i in range(n):
            x = -20+i*1960/(n-1)+r.uniform(-16, 16); k_ = kk*(.86+.28*r.random())
            if abs(x-960) < 96+q*14: continue
            if i % 5 == 3: servi(c, x, f(x)+30, k_*.8, 'yesil'); continue
            ev(c, x, f(x)+30, k_, ('gulbahar', 'kiremit', 'nar')[(i+q) % 3], 'beyaz', x > 960); EVLER.append((x-5*k_*(1 if x <= 960 else -1), f(x)+30-6*k_, k_))
        P = [(x, f(x)+30) for x in range(-100, 2061, 120)]; koy(c, yol(P+[(x, y_+w) for x, y_ in P[::-1]]), boya('gelgit', sur, .55, 0, q*200, 0), [('krem', 6), (sur[0], 3)], ('is_', 2)); [c.drawPath(dik(x-12, f(x)+30-14, 24, 16, 2), duz(sur[0])) for x in range(-60, 2000, 52)]
        [kule(c, x, f(x)+34+w, 4.0+q*.5, sur[0] if q else 'tunc', 'gulbahar') for x in ((170, 1750), (420, 1500), (60, 1860))[q]]
    for i in range(22): u = i/21; y = 452+u*560; w = 54+74*u; koy(c, dik(960-w, y, 2*w, 27, 1), duz(kar('krem', 'kum', .5*(i % 2))), [('beyaz', 2)], ('bal', 1.2))                       # tapınağa çıkan merdiven
def _sehir_kati(S):
    if S not in SEHIR: m = Kat(S); _sehir_ciz(m.c); SEHIR[S] = m.al().copy()
    return SEHIR[S]
def batis(k, t):
    """depremle yarılır, su sıra sıra çıkar, en son altın çatı"""
    S = k.S; sl = kel('E02', 'seller'); tg = kel('E02', 'Tek'); a3, b3 = Z['E03']; c = k.c
    yw = pch(t, [(sl-.6, 1010), (sl+1.2, 965), (tg+.6, 890), (a3-.5, 815), (a3+1.4, 700), (a3+3.4, 560), (a3+5.6, 455), (a3+7.6, 430)]); dy = pch(t, [(sl, 0), (tg, 6), (a3-.3, 22), (a3+1.8, 130), (a3+4.2, 330), (a3+6.3, 540), (a3+8.4, 700)]); son = ara(t, a3+5.4, a3+8.)
    c.drawPaint(boya('sal', ('gece', 'civit', 'lacivert', 'mavi', 'mor'), 1.6, 0, -t*26, 40)); isik_hale(c, 960, 300, 900, 'mor', .22*(1-son)); isik_hale(c, 960, 250, 620, 'kor', .20*(1-ara(t, a3, a3+4))); A = k.al()
    tit = (ara(t, sl-1.5, sl-.6))*(1-.75*ara(t, a3+3, a3+6)); vur = sum(math.exp(-max(0, t-q)*2.6)*(t >= q) for q in (sl-.2, tg-.1, tg+1.3, a3+.1, a3+1.9)); sx = tit*(3.2*math.sin(t*37)+2*math.sin(t*53+1))*(.35+vur); sy = tit*2.6*math.sin(t*43+2)*(.35+vur); f1 = pch(t, [(sl-.3, 0), (sl+.2, 16), (tg-.1, 20), (tg+.5, 44), (a3, 50), (a3+.6, 92), (a3+3, 170), (a3+6, 240)]); f2 = pch(t, [(tg-.2, 0), (tg+.3, 18), (tg+1.3, 24), (tg+1.8, 52), (a3+1.8, 80), (a3+2.4, 130), (a3+6, 210)])
    m = Harita(S); X, Y = m.x.copy(), m.y.copy(); zg = lambda y, s, x0: x0+26*np.abs(((y/64+s) % 2)-1)*2-26+11*np.sin(y*.047+s*3)+.10*(y-400); e1, e2 = zg(Y-dy, .3, 742.), zg(Y-dy, 1.1, 1236.); L_ = X < e1; R_ = X > e2; gk = lambda e, f: np.exp(-((X-e)/(1.6+f*.045))**2)*(min(1, f/10))
    kd = np.where(L_, f1, np.where(R_, f2, 0.)); eg = np.where(L_, (742-X)*f1*.00042, np.where(R_, (X-1236)*f2*.00042, 0)); ad = np.clip((Y-yw)/40, 0, 1); dl = ad*(5+.010*np.clip(Y-yw, 0, 400)); m.x = (X-sx-np.where(L_, -f1*.10, np.where(R_, f2*.10, 0))+dl*np.sin(Y*.034-t*2.3+1.2*np.sin(X*.006+t*.6))).astype(f32); m.y = (Y-dy-sy-kd-eg+dl*.5*np.sin(X*.017+t*1.9)).astype(f32)
    E = m.bas(_sehir_kati(S)).astype(f32); yr = np.clip(gk(e1, f1)+gk(e2, f2), 0, 1)[..., None]*(E[..., 3:]/255.); E[..., :3] = E[..., :3]*(1-yr*.9)+np.array(rgb('is_'), f32)*yr*.9
    gec_ = .50+.10*ara(t, a3, a3+4); g3 = np.array(rgb('gece'), f32); al = E[..., 3:]/255.; E[..., :3] = E[..., :3]*(1-.46*gec_)+g3*al*.40*gec_+np.array((26, 12, 40), f32)*al*.35*gec_                                 # gece ışığı
    O = ustune(A, np.clip(E, 0, 255).astype(np.uint8)); q = Kat(S); d = q.c
    kay = lambda x, y: (x+sx, y+dy+sy+(f1 if x < 742 else f2 if x > 1236 else 0))
    for i, (x, y, kk) in enumerate(EVLER):                                                                                               # pencereler: su gelince söner
        x, y = kay(x, y); a = max(0, min(1, (yw-y-8)/46)); a > 0 and (d.drawPath(dik(x-3.4*kk, y-6*kk, 7*kk, 9*kk, 3), duz('isik', a)), isik_hale(d, x, y, 15*kk, 'kor', .75*a*(.85+.15*math.sin(t*7+i*2))))
    X0, Y0 = kay(960, 440); a = max(0, min(1, (yw-Y0+190)/160)); isik_hale(d, X0, Y0-90, 330, 'altin', .55*max(.0, a)); r = _rs(12)
    for i in range(26):                                                                                                                  # merdivene koşanlar
        u = 1.25*(t-sl+.4)/(a3-sl+2.6)-.04*i-.10*r.random(); y = 1010-560*max(0, min(1, u)); w = 40+80*(y-452)/560; x = 960+w*r.uniform(-.9, .9); x, y1 = kay(x, y); s_ = 1.15+1.25*(y-450)/560
        if u > -.35 and y1 < yw+4 and u < 1.02: insan(d, x, y1+20, s_*1.35, ('krem', 'nar', 'turkuaz', 'zirnik', 'gul', 'mor')[i % 6], t*2.2, i, .9 if u < 1 else 0, i % 2 > 0, sac=('toprak', 'is_', 'kum')[i % 3])
    O = ustune(O, q.al())
    der = np.clip((Y-yw)/430, 0, 1)[..., None]; sualti = np.clip((Y-yw)/3+.5, 0, 1)[..., None]*(.60+.38*der**.6); q = Kat(S); q.c.drawPaint(boya('dalga', GECEP[1], 1.1, 0, t*34, 0)); D = q.al().astype(f32); D = D*(1-.45*der); O = O.astype(f32)*(1-sualti)+D*sualti; O[..., 3] = 255; O = np.clip(O, 0, 255).astype(np.uint8)
    q = Kat(S); d = q.c; gs = ara(t, a3+1.5, a3+3.5)*(1-ara(t, a3+6., a3+8.6)); gs > 0 and isik_hale(d, X0, min(980, Y0-40), 420-120*son, 'altin', .62*gs)                                                                 # altının ışığı dipte bir süre daha yanar
    db = 1-.55*son
    for i in range(3): y = yw+i*(34+20*i); koy(d, serit([(x, y+(12+5*i)*db*math.sin(x*.0062+t*(1.5+.3*i)*(1 if i % 2 else -1)+i*2)+5*db*math.sin(x*.017-t*2.2+i)) for x in range(-120, 2061, 70)], (12+3*i, 17+4*i, 11+3*i), 90), boya('dalga', DENIZ if i % 2 else GECEP[1], .7, 0, t*50, y), [('krem', 4.4-i), ('acik', 2)])
    by = ara(t, sl-.2, sl+1.2)*(1-ara(t, a3+4.8, a3+7.2))
    for i, (x0, v, h0, f0, gn) in enumerate(((1560, -95, 300, .55, 420), (330, 80, 270, .0, 380), (980, -70, 230, .8, 330), (1900, -110, 260, .3, 360))):                                  # dolu, tepesi köpüklü kabarmalar: içi boş kıvrım kaburga okunuyordu
        f = ((t-sl)*.17+f0) % 1; h = h0*by*math.sin(math.pi*f)**.9*(1+.22*ara(t, tg, a3+2)); X = x0+v*(f*5); Y = max(yw, 780)+210+40*math.sin(t+i)
        if h > 14:
            yn = 1 if v > 0 else -1; Q = [(X+gn*1.5*u+yn*h*(.62*math.exp(-(u*3.4-.12*yn)**2)-.10*math.sin(u*5)), Y+210*u*u-h*(math.exp(-(u*2.6)**2)+.10*math.exp(-((u+.55*yn)*5)**2))+5*math.sin(u*19+t*2.2+i)) for u in np.linspace(-1, 1, 41)]; koy(d, yol(Q+[(X+gn*1.5, 1400, 1), (X-gn*1.5, 1400, 1)]), boya('dalga', GECEP[i % len(GECEP)] if i % 2 else DENIZ, .8, -10*yn, t*60*yn, i*90), [('acik', 5)], None)
            K_ = Q[15:26]; d.drawPath(serit(K_, (.4, 5, 11, 7, .4), 60), duz('krem')); [d.drawPath(serit([(x-yn*(8+16*n_)*(1-abs(k-5)/6), y+(16+20*n_)) for k, (x, y) in enumerate(K_)], (.3, 3.6-n_, 3.2-n_, .3), 40), duz(('acik', 'krem')[n_ % 2], .8-.2*n_)) for n_ in range(3)]; X, h = X+yn*h*.62, h
            for m_ in range(7): z_ = (t*.9+m_/7+i*.3) % 1; koy(d, daire(X+yn*(18+46*z_+9*m_), Y-h*1.0+(m_*5)+110*z_*z_, (3+2.4*(m_ % 3))*(1-z_*.7)), duz('krem', 1-z_))
    yg = ara(t, sl-.6, sl+.6)*(1-.8*ara(t, a3+4.5, a3+7.5))
    for i in range(int(150*yg)): ph = (t*2.3+r.random()) % 1; rr = _rs(i*977+int(t*2.3+i*.37)*13); x, y = rr.uniform(-60, W+160), rr.uniform(-260, H); ince(d, [(x-60*ph, y+260*ph), (x-60*ph-19, y+260*ph+82)], 'acik', (.3, 1.9, .3), .55)
    u = ara(t, a3+4.4, a3+6.2); x = 1330-26*(t-a3-4.4); u > 0 and (gemi(d, x, yw+34+10*math.sin(t*1.5), 2.3*u, 'krem', 'toprak', 'nar', t, 3, False, a=8*math.sin(t*1.3)))                                             # geriye bir kayık kalır
    return ustune(O, q.al())[..., :3].copy()
# ---- ordu
def ordu(k, t):
    """toprak dalga gibi yürür; tanıdığımız yüzler gözünü yumar, geriye bir kalkan kalır"""
    from s_d import kalkan; from s_e import _er
    c = k.c; a, b = Z['E04']; tp = kel('E04', 'Atina'); sn = b+2.4; tm = lambda t0, s: adim(t, t0, t0+s); c.drawPaint(boya('sal', ('lacivert', 'civit', 'mor', 'mavi', 'gece'), 1.7, 0, t*9)); isik_hale(c, 60, 420, 900, 'gul', .28); z = 1.10-.10*ara(t, a-1, sn); c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560); sr = 3.*math.sin(t*33)*ara(t, a-1, a)*(1-ara(t, b+.6, b+1.6))
    TP = (('toprak', 'asi', 'kiremit', 'bal', 'is_'), ('asi', 'toprak', 'kum', 'kiremit', 'toprak'), ('toprak', 'kiremit', 'asi', 'bal', 'toprak'), ('is_', 'toprak', 'asi', 'kiremit', 'toprak'), ('toprak', 'asi', 'bal', 'kiremit', 'is_'))
    def sirt(i, y, g=20, fz=0.): koy(c, yol([(x, y+g*math.sin(x*.0048+i*1.7+t*.9*(1 if i % 2 else -1))+.45*g*math.sin(x*.0125+i+t*1.4)+fz*math.exp(-((x-960)/900)**2)) for x in range(-140, 2081, 80)]+[(2080, 1400, 1), (-140, 1400, 1)]), boya('tarakli', TP[i % 5], 1.0+.2*i, 0, t*16*(1 if i % 2 else -1), y+i*77), [('krem', 5+i*.8), (TP[i % 5][3], 3)], ('is_', 1.6))
    c.translate(sr, .6*sr); sirt(0, 520, 12)
    for i in range(17): x = 40+i*118; g = yumusak(tm(tp-1.1+.08*((i*7) % 17), 1.5)); g < 1 and (c.save(), c.clipRect(skia.Rect.MakeLTRB(x-90, 200, x+90, 566+12*math.sin(x*.0048-t*.9))), _er(c, x, 540+260*g, 1.12, i, t), c.restore())
    sirt(1, 566+20*ara(t, tp, tp+1), 14)
    for j in range(8):
        x = 90+j*250+20*math.sin(j*2); y = 430+16*math.sin(j*1.7); g = tm(tp-.5+.16*((j*5) % 8), 2.); g = g*g*(3-2*g)
        if g >= 1: continue
        mizrak(c, x+150+60*g, 1100, x+112-90*g, 40+330*g, 4.4); c.save(); c.translate(x, y+620*g); c.scale(.95, .95); _bas_er(c, ('er2', 'kadin', 'er', 'kadin2')[j % 4], t, j); c.restore()
    sirt(2, 760-60*ara(t, tp-.4, tp+1.4), 18)
    for j, (x, kim, t0) in enumerate(((1700, 'er2', .55), (1290, 'kadin', 1.25), (880, 'er', .85), (470, 'kadin2', 1.75))):
        y = 400+(18 if j % 2 else 0)+4*math.sin(t*1.2+j); g = tm(tp+t0, 2.3); g1 = g**1.7; gz = 1-ara(g, .10, .34); mizrak(c, x+190+30*g, 1300, x+118-150*g*(1 if j % 2 else -.6), -90+560*g1, 7.2)
        if g < 1: c.save(); c.translate(0, 980*g1); yarim(c, kim, x, y, 1.95, False, t, j, egik=-3+7*g, kas=.45*(1-g), bak=.1+.5*g, goz_=gz); c.restore()
    for i, (y0, y1) in enumerate(((1190, 770), (1240, 880), (1300, 985))): sirt(3+i, y0+(y1-y0)*ara(t, tp+.2+.25*i, tp+3.4+.2*i), 26+5*i, -70*ara(t, tp+.8, tp+2.4)*(1-ara(t, tp+3., tp+4.6)))
    for j, (x, t0) in enumerate(((1660, .55), (1250, 1.25), (840, .85), (430, 1.75))):
        g = tm(tp+t0, 2.2); g1 = yumusak(g); s_ = 1 if j == 3 else 0; y = 920+(18 if j % 2 else 0)+8*math.sin(t*1.3+j*1.4)*(1-g)
        if s_: xx, yy, ry = x+330*g1, y-40*g1, 1-.52*g1; c.save(); c.translate(xx, yy); c.rotate(-9*g1); kalkan(c, 0, 0, 188*(1-.10*g1), j, ry); c.restore()
        elif g < 1: kalkan(c, x, y+330*g1, 188, j, 1-.2*g1)
    x = 760; f = ara(t, tp+3.2, tp+4.4); f > 0 and koy(c, yol([(x-260, 1010-10*f), (x-90, 985-26*f), (x+120, 990-22*f), (x+300, 1012), (x+300, 1300, 1), (x-260, 1300, 1)]), boya('tarakli', TP[2], 1.6, 0, 40, 60), [('krem', 6*f)], None, a=f)                    # kalkanın alt kenarı toprağa gömülür
    c.restore()
# ---- son sayfa: kamışla yazılan yarım satır
HARF = dict(Z=(1.16, [[(0, -1.7), (1.0, -1.74, 1), (.02, -.02, 1), (1.1, -.04)]]), e=(.98, [[(.08, -.50), (.78, -.62), (.68, -.94), (.38, -1.0), (.06, -.55), (.20, -.09), (.50, 0), (.86, -.2)]]), u=(1.08, [[(.04, -.98), (.07, -.30), (.34, 0), (.68, -.26), (.76, -.98)], [(.76, -.98), (.76, -.2), (.98, -.03)]]), s=(.86, [[(.72, -.84), (.42, -1.0), (.12, -.78), (.42, -.51), (.70, -.25), (.40, 0), (.04, -.14)]]),
    o=(.99, [[(.46, -1.0), (.06, -.55), (.42, 0), (.86, -.47), (.50, -1.0), (.38, -.98)]]), n=(.98, [[(.06, -.98), (.10, 0)], [(.10, -.60), (.42, -.99), (.73, -.72), (.76, -.18), (.94, -.02)]]), l=(.46, [[(.10, -1.85), (.09, -.28), (.32, -.02)]]), a=(1.06, [[(.74, -.86), (.40, -1.0), (.06, -.50), (.32, 0), (.72, -.36)], [(.76, -.98), (.75, -.2), (.98, -.02)]]), r=(.70, [[(.06, -.98), (.10, 0)], [(.10, -.56), (.36, -.96), (.62, -.90)]]),
    t=(.74, [[(.28, -1.5), (.27, -.26), (.48, 0), (.68, -.08)], [(0, -.98), (.60, -1.0)]]), p=(1.0, [[(.08, -.98), (.10, .75)], [(.10, -.68), (.48, -1.0), (.84, -.55), (.50, 0), (.11, -.22)]]), d=(1.06, [[(.74, -.86), (.40, -1.0), (.06, -.50), (.32, 0), (.72, -.36)], [(.78, -1.85), (.75, -.2), (.98, -.02)]]), v=(.88, [[(.02, -.98), (.40, -.03, 1), (.80, -1.0)]]), k=(.84, [[(.08, -1.85), (.10, 0)], [(.68, -.98), (.14, -.46, 1), (.78, -.02)]]))
HARF['ı'] = (.44, [[(.08, -.98), (.09, -.22), (.32, -.02)]]); HARF['i'] = (.44, HARF['ı'][1]+[[(.08, -1.42), (.14, -1.36)]])
@functools.lru_cache(4)
def _hat(s, xh, x0, y0):
    """yazının bütün kalem izleri: [(kelime no, noktalar, boy)]"""
    L = []; x = x0; w = 0
    for h in s:
        if h == ' ': x += .60*xh; w += 1; continue
        en, C = HARF[h]
        for P in C:
            p = yol([(x+q[0]*xh, y0+q[1]*xh, *q[2:]) for q in P], False, ger=.5); m = skia.PathMeasure(p, False); n = max(4, int(m.getLength()/3)); L.append((w, [tuple(m.getPosTan(m.getLength()*i/n)[0]) for i in range(n+1)], m.getLength()))
        x += en*xh
    return L
def _uclu(c, P, w, boya_, aci=-38):
    """yassı uçlu kamış: ucun yönü sabit, çizginin kalınlığı yöne göre değişir"""
    vx, vy = w/2*math.cos(math.radians(aci)), w/2*math.sin(math.radians(aci)); p = skia.Path(); p.setFillType(skia.PathFillType.kWinding)
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        q = [(x0+vx, y0+vy), (x1+vx, y1+vy), (x1-vx, y1-vy), (x0-vx, y0-vy)]; al = sum(q[i][0]*q[(i+1) % 4][1]-q[(i+1) % 4][0]*q[i][1] for i in range(4)); q = q if al > 0 else q[::-1]; p.moveTo(*q[0]); [p.lineTo(*z) for z in q[1:]]; p.close()
    c.drawPath(p, boya_); c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, StrokeJoin=skia.Paint.kRound_Join, Color=boya_.getColor()))
SATIR = 'Zeus onları topladı ve dedi ki'
def sonsayfa(k, t):
    """kitabın son satırı yazılır; kalem cümlenin ortasında durur. Sayfanın gerisi boştur."""
    from film import KEL
    c = k.c; a5, b5 = Z['H05']; KW = [q[0]-a5 for q in KEL['H05']]; KW = [a5+q-KW[0] for q in KW]+[b5-.02]; XH = 58; x0, y0 = 300, 668; H_ = _hat(SATIR, XH, x0, y0); cy = 420+150*ara(t, a5-2.4, a5+.2)+430*ara(t, b5+1.9, b5+9.5); z = 1.0+.05*ara(t, a5-3, b5+1)
    c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -cy); koy(c, yol([(60, -200, 1), (1860, -200, 1), (1860, 2300, 1), (60, 2300, 1)]), boya('kumas', ('krem', 'su', 'kum', 'krem', 'su'), 1.3, 0, 0, 0, goz=0), [('kum', 10), ('krem', 4)], ('bal', 3)); r = _rs(41); isik_hale(c, 960, 640, 1100, 'isik', .22)
    for i in range(6):                                                                                                                   # önceki satırlar: okunmayan yazı
        y = -40+i*112; x = x0
        while x < 1600-90*(i % 3 == 1):
            w = r.uniform(70, 190); q = x; P = [(q, y)]
            while q < x+w: q += r.uniform(9, 15); P.append((q, y-r.choice([4, 22, 34, 52], p=[.4, .3, .2, .1])*(len(P) % 2)-r.uniform(0, 5)))
            _uclu(c, [tuple(v) for v in np.asarray(P)], 6.5, duz('civit', .80)); x += w+34
    uc = None
    for w in range(len(KW)-1):
        S_ = [q for q in H_ if q[0] == w]; T_ = sum(q[2] for q in S_)+26*len(S_); t0, t1 = KW[w]-(.55 if w == 0 else .12), KW[w+1]-.12 if w < len(KW)-2 else b5; g = adim(t, t0, t1)*T_
        if g <= 0: break
        for _, P, L_ in S_:
            u = min(1, max(0, g/L_)); g -= L_+26
            if u <= 0: break
            n = max(2, int(u*len(P))); _uclu(c, P[:n], 10.5, duz('civit')); uc = P[n-1]
    son = H_[-1][1][-1]; uc = uc or (x0, y0-1.7*XH); gl = ara(t, a5-2.2, a5-.7); gt = ara(t, b5+1.5, b5+3.0); yz = KW[0]-.55 <= t < b5; kx = uc[0]+(1-gl)*900+gt*1200; ky = uc[1]+(1-gl)*620+gt*760-18*ara(t, b5+.9, b5+1.5)*(1-gt)+(1.2*math.sin(t*31) if yz else .8*math.sin(t*2.1)); d_ = ara(t, b5+.05, b5+1.1); d_ > 0 and koy(c, daire(son[0]+1, son[1]+2, 3+6.5*d_, 3+5.5*d_), duz('civit'))
    gt < 1 and kalem(c, kx, ky, -40, 1.12, 'platon', t, omuz=(kx+620, ky+760)); c.restore(); q = ara(t, SURE_()-1.7, SURE_()-.1); q > 0 and c.drawPaint(duz('is_', .80*q))
def SURE_(): import tam; return tam.SURE

# ---- sefer: kalabalık küçük kalıplardan kurulur (her at arabası 14 koşu anında bir kez çizilir)
FAZ = 14
@functools.lru_cache(700)
def _arabak(f, v, k, S):
    q = k*S*1.25; h = skia.Surface(max(4, int(350*q)), max(4, int(200*q))); d = h.getCanvas(); d.clear(0); d.scale(q, q); d.translate(160, 168); araba(d, 0, 0, 1., f/FAZ*2*math.pi/7.4, v*1.3, ('altin', 'zirnik')[v % 2], ('civit', 'gulbahar', 'mor')[v % 3], ('bal', 'krem', 'toprak', 'kum')[v % 4])
    if v == 1: ince(d, [(-120, -60), (-124, -160)], 'is_', (2, 2, 1.4)); koy(d, yol([(-124, -160, 1), (-60, -146, 1), (-123, -128, 1)]), duz('nar'), [('isik', 2.4)], ('is_', 1))
    return h.makeImageSnapshot()
def _araba(c, x, y, k, t, v, s, S): c.drawImageRect(_arabak(int(((t*7.4/6.2832+s) % 1)*FAZ), v % 12, k, S), skia.Rect.MakeXYWH(x-160*k, y-168*k, 350*k, 200*k), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
def sefer(k, t):
    """önce at arabalarının arasındayız; kamera açıldıkça ordunun büyüklüğü, sonra da denizdeki gemiler görünür"""
    c = k.c; S = k.S; a = Z['D01'][0]; gm = kel('D01', 'gemi'); u = ara(t, a+.2, gm+.5); z = 1.32*(.66/1.32)**u; cy = 560+330*u; c.drawPaint(boya('sal', ('isik', 'krem', 'bal', 'gul', 'zirnik'), 1.7, 0, t*6, 0)); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -cy); isik_hale(c, 1700, 170, 900, 'isik', .8); r = _rs(8)
    for i, (x, w, h) in enumerate(((-400, 700, 120), (300, 560, 90), (1150, 760, 140), (2050, 700, 110))): koy(c, yol([(x-w, 260, 1), (x-w*.5, 190-h*.4), (x, 190-h), (x+w*.5, 180-h*.3), (x+w, 260, 1)]), duz(kar(('gul', 'bal')[i % 2], 'krem', .35)), [('krem', 6)])
    R_ = ((222, .32, 44), (270, .46, 34), (334, .64, 26), (424, .90, 19), (556, 1.28, 14), (752, 1.85, 10)); X0, X1 = -760, 2680
    for i, (y, kk, n) in enumerate(R_):
        koy(c, yol([(x, y-34*kk-12+8*math.sin(x*.004+i*2)) for x in range(-900, 2901, 200)]+[(2900, 1500, 1), (-900, 1500, 1)]), boya('tarakli', (('bal', 'krem', 'kum', 'zirnik', 'bal'), ('kum', 'bal', 'krem', 'kiremit', 'kum'))[i % 2], .5+.22*i, 0, i*90, y), [('krem', 3+i)])
        L_ = X1-X0; N = sorted(((r.uniform(-.30, .30)*24*kk+y, (j+r.uniform(-.38, .38))*L_/n, r.random(), int(r.integers(0, 12)), j) for j in range(n)))
        for y1, x0, f, v, j in N:
            x = (x0+t*150*kk*(.93+.14*f)+18*kk*math.sin(t*.7+j)) % L_+X0
            for q in range(3): p = (t*1.6+f+q/3) % 1; c.drawPath(daire(x-(140+130*p)*kk, y1-(6+26*p)*kk, (18+34*p)*kk), duz(kar('krem', 'bal', .35), .34*(1-p)))                       # toz
            _araba(c, x, y1, kk, t, v, f, S)
    g = ara(t, a+2.2, gm+.6)
    for i, (y, kk, n) in enumerate(((905, 1.0, 25), (985, 1.35, 20), (1095, 1.85, 15), (1245, 2.6, 11), (1445, 3.5, 8))):
        koy(c, yol([(x, y-26*kk+(7+4*i)*math.sin(x*.0046+i*1.9+t*(.8+.1*i))) for x in range(-900, 2901, 90)]+[(2900, 1900, 1), (-900, 1900, 1)]), boya('dalga', DENIZ, .7+.17*i, 0, -t*(20+10*i), y), [('krem', 6+i), ('acik', 3)]); L_ = X1-X0+500
        for j in range(n): f = r.random(); x = ((j+r.uniform(-.3, .3)+.5*(i % 2))*L_/n+t*(46+26*i)*(.92+.16*f)) % L_+X0-250-(1-g)*(700+500*f); gemi(c, x, y+(8+r.uniform(-6, 6))*kk, kk*(.92+.2*f), ('zirnik', 'isik', 'altin')[(i+j) % 3], ('toprak', 'asi')[j % 2], ('nar', 'gulbahar')[j % 2], t*1.3, i*5+j, True)
    c.restore()
# ---- harita
CIZME = [(-80, -80, 1), (-80, 210), (180, 268), (420, 236), (600, 262), (730, 206), (800, 204), (868, 232), (905, 314), (969, 366), (1052, 416), (1112, 466), (1136, 536), (1112, 584, 1), (1150, 578, 1), (1180, 526), (1160, 478), (1190, 440), (1250, 482, 1), (1262, 440, 1), (1172, 384), (1132, 340), (1056, 304), (1022, 242), (984, 196), (1010, 152), (1080, 178), (1150, 238), (1290, 262), (1420, 336), (1500, 312), (1560, 236), (1760, 262), (2000, 210), (2000, -80, 1)]
def etiket(c, s, x, y, u, boy=66):
    """haritada yer adı: küçük ekranda da okunur"""
    if u <= 0: return
    c.save(); c.translate(x, y+16*(1-u)); f = harf(boy); w = f.measureText(s); p = duz('civit', .92*u); c.drawRoundRect(skia.Rect.MakeLTRB(-w/2-30, -boy*.80, w/2+30, boy*.30), 16, 16, p); c.drawRoundRect(skia.Rect.MakeLTRB(-w/2-23, -boy*.80+7, w/2+23, boy*.30-7), 11, 11, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.6, Color=ren('altin', u))); yazi(c, s, 0, 0, boy, duz('krem', u)); c.restore()
def piramit(c, x, y, k): koy(c, yol([(x-62*k, y, 1), (x, y-84*k, 1), (x+62*k, y, 1)]), duz('bal'), [('krem', 4)], ('toprak', 1.6)); c.drawPath(yol([(x, y-80*k, 1), (x+57*k, y-2, 1), (x+16*k, y-2, 1)]), duz('kiremit', .55))
