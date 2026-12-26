"""J: gün ışığında yaşayan kadın, sofra, karanlık pencereler, fener. K: balıkçı ve son sabah."""
from sahne import *; import s_i
J1, J2, J3, J4, J5 = [Z[f'J0{i}'][0] for i in range(1, 6)]; JS = AN['Json']; KEN = sz('J05', 'bir', -1) if False else sz('J05', 'kendisi')
def J_gun(t):
    """telefonun içine girilir: sabah ışığı bu kez ne kadını ne masalı siler"""
    k = kam(t, [(J1-1., dict(pitch=-3.2, f=1.22, dz=8, yaw=0)), (J1+.6, dict(pitch=-3, f=1.16)), (J2+.3, dict(pitch=-1.5, f=1.04, dz=-8))]); g = .96*ss((t-J1+1.6)/1.5); T = Tuval(); p = Perde(); u = (t-J1+.2)/4.2; res = None; tel = 1-ss((t-J1+1.0)/1.25)
    if u > 0: kus(p, kar(-330, 250, u), 200+26*math.sin(u*5), 1.0, t, .25*max(0, math.sin(t*4)), al=min(1, u*6)); [p.dol(elips(kar(-330, 250, u)-120-i*17, 195+26*math.sin(u*5-i*.12)+14*math.sin(i*2.1), 3.4-.18*i), AK, max(0., .9-i*.07)) for i in range(12) if u > i*.03]; res = dusur(k, p)
    kadin(T, k, t, gul=.25+.45*ss((t-sz('J01', 'yaşadı')+.6)/1.), bak=(0, 0)); tel < .02 and eller(T, t, 'bos', y=kar(300, 40, ss((t-J1-.1)/.8))); im = kare_(k, T, t, res, bosta(k, t, .55*(1-.5*g)), .9, g, resim_g=5.5)
    return s_i.I_tel(t, tel, im) if tel > .001 else im
_J = np.random.default_rng(3).uniform(0, 1, N_K); BAKS = dict(x=960., y=600., z=1.12)
def J_sehir(t):
    """sofralar; sonra aynı şehirde karanlık kalan pencereler görünür olur"""
    b = anahtar(t, [(J2-.4, dict(x=900, y=690, z=1.5, c=1.7)), (J2+3.5, dict(x=1010, y=680, z=1.42, c=1.6)), (J3-.3, dict(x=980, y=650, z=1.25, c=1.3)), (J3+2.6, dict(x=960, y=600, z=1.12, c=1.12)), (J4, dict(x=960, y=600, z=1.12, c=1.12))]); sn = ss((t-J2+.3)/1.6)*(1-.86*ss((t-J3-.2)/1.8)); ps = ss_((t-J3-.5-_J*2.9)/.6); so = ss((t-J4+.35)/1.1); al = ss((t-J4+.35)/1.3)
    im = sehir(t, None, np.full(len(PB), 1-.55*ss((t-J3)/2.)), saray=.9*(1-.5*ss((t-J3)/2.)), bak=(b['x'], b['y'], b['z']), senlik=sn, gos=.95*(1-al) if t > J3 else 0., parla=ps*(.8+.2*np.sin(t*2+_J*30)))*(1-.0*so)
    T = Tuval(); cerceve(T, b['c'], isik=.9); eller(T, t, 'diz', y=20, isik=.62); im = uzerine(im, T, .62, t=t)
    if t > J4-.35:                                                        # pencereler yerinden ayrılır, fenerin delikleri olur
        w = np.clip((t-J4+.3-_J*1.3)/2.0, 0, 1); w = w*w*(3-2*w); im = im*(1-so*.999); im = im+_fener_oda(t, ss((t-J4-.6)/1.6))*so; P0 = (PK[:, :2]-(b['x'], b['y']))*b['z']+(960, 540); L_ = _fb(t); P1 = (FP[:, :2]-(FX, FY))*L_[2]+(L_[0], L_[1]); P = P0+(P1-P0)*w[:, None]; P[:, 1] -= np.sin(np.pi*w)*70; P[:, 0] += np.sin(np.pi*w)*40*np.sin(_J*40); m = float(w.mean()); I = ekran_benek(P, kar(PK[:, 2]*b['z']*.95, (.7+3.1*FP[:, 2])*FP[:, 3]*L_[2], w), .95*al, (kar(.62, 1., m), kar(.72, .74, m), kar(.95, .40, m))); im = im+I*2.0+yay_buyuk(I, 8)*.6
    return bitir(im, t)
def ss_(x): x = np.clip(x, 0, 1); return x*x*(3-2*x)
def _fb(t):
    b = anahtar(t, [(J4-.5, dict(x=960, y=572, z=1.16)), (J5, dict(x=960, y=570, z=1.22)), (KEN-.4, dict(y=600, z=1.30)), (JS-1.6, dict(y=770, z=1.72)), (JS+.4, dict(y=790, z=1.80))]); return b['x'], b['y']+3*math.sin(t*.6), b['z']
def _fener_oda(t, a):
    """fenerin durduğu oda: aynı delikler duvarda da; gövde koyu, içi yanık"""
    k = kam(t, [(J4, dict(yaw=13, pitch=-1, f=1.25)), (JS, dict(yaw=13.6, pitch=1.4, f=1.4))]); ga = ss((t-J5+.4)/2.2); im, _ = zemin(k, bosta(k, t, .45*ga, 2.2), None, .30*a, t=t); x, y, z = _fb(t); T = Tuval()
    im = cv2.GaussianBlur(im, (0, 0), 5*OLC+.3)*.8
    with T.yer(x-FX*z, y-FY*z, z): T.dol(elips(FX, FY+330, 330, 40), R('08050a'), .02, .05, al=.75*a); fener_govde(T, a, .55)
    eller(T, t, 'bos', y=kar(300, 66, ss((t-J4-1.6)/1.2)), isik=.55); im = uzerine(im, T, .8, t=t); return im
def J_fener(t):
    x, y, z = _fb(t); im = _fener_oda(t, ss((t-J4-.6)/1.6)); P = (FP[:, :2]-(FX, FY))*z+(x, y); g = .80+.20*np.sin(t*2.2+_J*40); I = ekran_benek(P, (.7+3.1*FP[:, 2])*FP[:, 3]*z, .95*g, (1., .74, .40)); im = im+I*2.0+yay_buyuk(I, 8)*.6+yay_buyuk(I, 60)*.6
    s = ss((t-KEN+.1)/1.5); 
    if s > 0:                                                             # en üstte bir delik daha
        X, Y = (SON_DELIK[0]-FX)*z+x, (SON_DELIK[1]+22-FY)*z+y; I = ekran_benek([(X, Y)], 8.5*z*s, 1., (1., .86, .58)); im = im+I*np.array([1., .75, .45], f32)*3.2+yay_buyuk(I, 10)*np.array([1., .62, .30], f32)*3.2*s+yay_buyuk(I, 70)*np.array([1., .55, .22], f32)*16.*s*(1+.08*math.sin(t*1.7))
    im = bitir(im, t); u = ss((t-JS+.55)/.55)                             # son deliğin ışığı kareyi doldurur, K aynı ışıktan açılır
    return im if u <= 0 else np.clip(im+u*np.array([70, 120, 170], f32), 0, 255).astype(np.uint8)
# ---------------------------------------------------------------- K
K1, K2, K3, K4, K5 = [Z[f'K0{i}'][0] for i in range(1, 6)]; S2 = AN['sabah2']; BIT = AN['bit']; MUH = sz('K02', 'mühürlü'); KIR_ = sz('K02', 'kırmış'); FIR = sz('K02', 'fırlamış'); BAK = sz('K04', 'bakmış'); SCN = sz('K04', 'sonra'); GUL = sz('K04', 'Gülümsemiş'); NAS = sz('K03', 'Nasıl')
KX, KY = 34., 108.
def _balikci(t):
    p = Perde(); gel = ss((t-K2+.4)/1.2); cek = ss((t-K2-.4)/(MUH-K2-.3)); ac_ = ss((t-MUH+.5)/.8); kk = ss((t-KIR_+.05)/.25); b = (t-FIR+.5)/1.6
    with p.kat(gel):
        dalga(p, 104, t*.8, R('16305c'), LACI, 7, 1., -420, 420, 60, .9); [p.dol(elips(-360+i*61, 300+(i*83 % 37), 1.7), AK, .8) for i in range(13)]
        p.dol(elips(300, 306, 17), AK, .0)
        q = kar(230, KX, ss(cek)); y = kar(78, KY-18, ss(cek)); 
        if b > 0: 
            with p.yer(KX, KY+126, .60): cin(p, 0, t, b, 0., 1., (kar(-.9, 0, ss((t-NAS+.6)/.6)), -.7), 1., agiz=.25+.75*konus(t) if K3 < t < Z['K03'][1] else .4, kilic=0., v=0, dalli=0., bilek=.35, kuy=8.)
        kup(p, q, y, 1.0, 1., 1-kk, .16*math.sin(t*5)*(1-ac_)+.05*math.sin(t*22)*(1-kk)*ss((t-MUH-.5)/.4)); 
        if 0 < t-KIR_ < 1.2: w = t-KIR_; [p.dol(egri([(KX+(i-2)*46*w-6, KY+134+(150-46*abs(i-2))*w-190*w*w), (KX+(i-2)*46*w+7, KY+140+(150-46*abs(i-2))*w-190*w*w), (KX+(i-2)*46*w, KY+126+(150-46*abs(i-2))*w-190*w*w)], True, .2), MERC, 1-w/1.2) for i in range(5)]
        if ac_ < 1:                                                       # ağ: küpü sarar, sonra çözülür
            al = 1-ac_; e = [(q-86, y+120), (q-94, y+50), (q-60, y-14), (q, y-26), (q+62, y-14), (q+92, y+52), (q+84, y+118)]; ag(p, [(-196, 210), (-120, 202+4*math.sin(t*3)), (q-60, y+146), (q, y+156), (q+58, y+146), (q+90, y+112)], [(-190, 204), (-120, 168), (q-84, y+22), (q-30, y-26), (q+34, y-26), (q+90, y+40)], 13, 2., AK, al)
        dalga(p, 90, t, LACI, R('2f7f90'), 8, 2.4, -300, 420, 40, .96); p.dol(egri([(-440, 30), (-440, 118), (-300, 122), (-190, 114), (-120, 92), (-78, 62), (-60, 30)], True, .5), ((0, 122), (0, 44), R('a8703c'), R('4a2c2a')))         # kıyı
        ko = ss((t-FIR+.3)/.5); gu = ss((t-GUL+.1)/.5); eg = .13*math.sin(t*2.6)*(1-ac_)-.10*(1-ac_)
        kol = [(16, 118), (40, 104), (56, 96+5*math.sin(t*2.6))] if ac_ < .5 else [(16, 118), (34, 98), kar_p((52, 84), (26, 122), ko*(1-gu)+.0)]
        bk = -.34*ss((t-BAK+.4)/.4)*(1-ss((t-SCN+.1)/.4))+.20*max(ko*(t < K4), ss((t-SCN+.1)/.4))
        adam(p, -238, 118, 1.12, 1, t, 0, eg-.05*ko*(1-gu), rk=BLK, baslik='bere', kol1=kol, kol2=[(-14, 118), (22, 100), (48, 90)] if ac_ < .5 else None, kork=.9*ko*(1-ss((t-K4+.3)/.8)), agiz=.0, bas_eg=bk)
        if gu > 0: p.cz([(-238+1.12*(-3), 118+1.12*140), (-238+1.12*5, 118+1.12*136.4), (-238+1.12*13, 118+1.12*140.5)], 2.6, KOY, .4, .4, al=gu)
    return p
def kar_p(a, b, u): return (kar(a[0], b[0], u), kar(a[1], b[1], u))
def K_(t):
    g = sabah(t, S2, 1.7); k = kam(t, [(JS-1, dict(pitch=-5, f=1.35, dz=14, yaw=0)), (K1+1.7, dict(f=1.46, dz=18)), (K2+.9, dict(pitch=8.5, f=.98, dz=-40, yaw=-2)), (MUH-.4, dict(pitch=8.6, f=1.04)), (MUH+.8, dict(pitch=8., f=1.26, yaw=-7, dz=-30)), (FIR-.4, dict(f=1.30)), (FIR+1.4, dict(pitch=14.5, f=.92, dz=-70, yaw=0)), (NAS-.5, dict(pitch=14.8, f=.96)), (NAS+.9, dict(pitch=19.5, f=1.22, dz=-50, yaw=1)), (K4-.2, dict(pitch=19.6, f=1.26)), (BAK-.1, dict(pitch=14.5, f=1.08, dz=-40, yaw=-7)), (SCN, dict(pitch=15, f=1.1)), (GUL, dict(pitch=11, f=1.36, yaw=-14, dz=-10)), (GUL+.8, dict(f=1.44)), (sz('K04', 'Demiş')-.3, dict(pitch=11, f=1.42)), (sz('K04', 'Demiş')+.9, dict(pitch=-5.5, f=1.34, dz=12, yaw=0)), (S2, dict(f=1.42)), (S2+2.5, dict(pitch=-5, f=1.16, dz=0)), (BIT, dict(pitch=-4.6, f=1.06, dz=-8))])
    T = Tuval(); res = None; mas = K2-.5 < t < S2+1.7
    if mas: res = un(dusur(k, _balikci(t)), g)
    s_ = ss((t-sz('K04', 'Demiş')-.2)/.9); goz = s_*ss((t-S2+1.6)/.8)*(1-ss((t-S2-2.2)/.9))
    if t < K2+.3 or s_ > 0: _sonuk(T, k, 1., 1-ss(g*1.4))
    if g > .3: kardes(T, k, t, X=-128, Y=72, Z_=232., gul=.3, isik=1.)
    x, y, s = kadin(T, k, t, Y=SY-130*ss((t-K2+.1)/1.)*(1-ss((t-sz('K04', 'Demiş')+.4)/1.1)), kas=.95*ss((t-K1-.1)/.5)*(1-ss((t-K2+.2)/.6)), gul=.25*(t < K2)+.80*s_*(1-.45*ss((t-S2-1)/1.5)), bak=(.75*goz, .12*goz), agiz=konus(t)*(1-g), kirp=kirpma(t, .6, 4.1))
    h = ss((t-K2+.3)/.8)*(1-ss((t-K2-.8)/.6))
    if h > .02: el(T, x+335*s, y+kar(640, 30, h)*s, 1.2*s, rot=.40+.06*math.sin(t*2), poz='yassi', yen=SEH_R['kaf'], isik=1.3)
    eller(T, t, 'bos' if t < K2 or t > K2 else 'kilic', y=40)
    im = kare_(k, T, t, res, bosta(k, t, (1-g)*(1 if not mas else .0)+.35*(1-g)*s_), .85, .96*g); u = 1-ss((t-JS)/.8)
    return im if u <= 0 else np.clip(im+u*np.array([70, 120, 170], f32), 0, 255).astype(np.uint8)
def _sonuk(T, k, a, yan=0.):
    """fener yerde: gece delikleri yanar (yan 1), sabah hepsi kara (yan 0)"""
    x, y, z = k.pr([96., 0., 330.]); s = k.f/z*86/640
    with T.yer(x-FX*s, y-(FY+318)*s, s):
        T.dol(elips(FX+10, FY+322, 190, 26), R('150a1c'), .02, .1, al=.7*a); T.dol(elips(FX, FY, 10), ALT, al=0); fener_govde(T, a, .9-.35*yan); D_ = tuple(kar(p_, q_, yan) for p_, q_ in ((22, 255), (14, 224), (10, 150))); D_ = R('%02x%02x%02x' % tuple(int(q_) for q_ in D_))
        for px, py, c, d in FP: T.dol(elips(px, py, (.7+3.1*c)*d*1.15), D_, .05, .1, .85*yan, .9*a)
        T.dol(elips(SON_DELIK[0], SON_DELIK[1]+22, 8.5), D_, .05, .1, .95*yan, a)
