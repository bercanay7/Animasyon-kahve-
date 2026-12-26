"""G: ikinci gece. Tüccarın bir yılı, üç ihtiyar, kılıcın hurma dalına dönmesi, gölgenin bize bağlanması."""
from sahne import *
G1, G2, G3, G4, G5, G6, G7, G8, G9 = [Z[f'G0{i}'][0] for i in range(1, 10)]; GS = AN['Gson']; YL = sz('G02', 'yıl'); SON2 = sz('G02', 'sonra'); KOL2 = sz('G02', 'Kolunun'); IHT_ = sz('G03', 'üç'); DEM = sz('G03', 'demişler'); IND = sz('G04', 'indirmiş'); OLD = sz('G05', 'öldürecek'); VZG = sz('G05', 'vazgeçen'); BLK_ = sz('G07', 'balıkçının')
TUC = dict(kaf=(AMB, SARI), ic=MERC, baslik=(MERC, SARI), kus=NARC); YV = 84.; BY = 1.22
def _yuru(t, a, b, x0, x1): u = np.clip((t-a)/(b-a), 0, 1); return kar(x0, x1, u), (1. if 0 < u < 1 else 0.)
def tel(p, x, yb, B, t, u, i, w=13.):
    """ihtiyarın sakalı uzar: yerden yatay akar, cinin tüccara uzanan bileğine dolanır; üstünde küçük bir hayvan yürür"""
    yy = (150, 124, 98)[i]; K = [(x-4, yb+8), (x-16, yb-8), (x-52, yy-6), (x-110, yy+7*math.sin(t*1.5+i)), (kar(x-110, B[0], .38), yy+16+9*math.sin(t*1.3+i+1)), (kar(x-110, B[0], .72), yy+26+9*math.sin(t*1.4+i+2)), (B[0]+46, B[1]-26+i*8), (B[0]+4, B[1]-10+i*7)]; m = skia.PathMeasure(egri(K), False); L = m.getLength(); P = [m.getPosTan(L*u*j/60)[0] for j in range(61)]; q = [(o.x(), o.y()) for o in P]; p.cz(q, w, AK, .15, .35); p.cz([(a, b+2.4) for a, b in q], 1.8, AMB, .8, .3, al=.9); p.cz([(a, b-2.4) for a, b in q], 1.5, AMB, .8, .3, al=.7)
    j = int(30+9*math.sin(t*.3+i)-6*i); u > .5 and hayvan(p, q[j][0], q[j][1]+w*.35, 1.25, i, t, ss((u-.5)/.3), -1)
def G(t):
    gu = max(.30*ss((t-G6)/2.5), .96*sabah(t, G9-.5, 1.3)); L = ss((t-G8)/1.4)*(1-ss((t-G9+.4)/.7))
    k = kam(t, [(G1-1.2, dict(pitch=5, f=1.02, dz=-40, yaw=0)), (G1+1.2, dict(pitch=3.5, f=.94, dz=-60)), (G2-.2, dict(f=.96)), (G2+1.0, dict(pitch=9.5, f=1.06, dz=-20, yaw=2)), (YL, dict(yaw=0, f=1.08)), (SON2, dict(yaw=-1, f=1.12)), (KOL2-.2, dict(yaw=-4, f=1.16)), (KOL2+1.0, dict(pitch=9, yaw=-9, f=1.72)), (G3-.1, dict(f=1.78)), (G3+1.0, dict(pitch=13, yaw=-1, f=.88, dz=-90)), (DEM, dict(yaw=1, f=.90)), (DEM+2.5, dict(pitch=16.5, yaw=2, f=.90, dz=-120)), (G4, dict(pitch=17., f=.94)), (IND-.2, dict(pitch=15.)), (IND+1.0, dict(pitch=11, f=.92)), (G5+.2, dict(pitch=10, f=.95)), (G5+3.0, dict(pitch=1., f=.94, dz=-60, yaw=0)), (VZG, dict(pitch=-3, f=1.04, dz=-20)), (G6-.2, dict(pitch=-5, f=1.24, dz=4)), (G6+.9, dict(pitch=-12, f=1.14)), (G7-.4, dict(pitch=-11, f=1.18)), (G7+.7, dict(pitch=-4.5, f=1.1, dz=4)), (G7+4., dict(f=1.18)), (G8+1.3, dict(pitch=-6, f=1.42, dz=26)), (G9-.5, dict(f=1.48, dz=28)), (G9+.7, dict(pitch=-7, f=1.12, dz=0)), (GS+.4, dict(pitch=-9, f=1.12))])
    p = Perde(); T = Tuval(); ben = None; f = lambda a, b, s=.5: ss((t-a)/s)*(1-ss((t-b)/s)); top = None; doc = False
    if t < G3+.4:                                                         # yıl
        a = 1-ss((t-G3+.2)/.6); doc = True; yol(p, -395, 395, YV, a); m = 4*ss((t-YL)/(KOL2-YL+.2)); OR = (YL+KOL2)/2; S_ = 1080*(ss((t-YL+.3)/(OR-YL+.3))-ss((t-OR)/(KOL2-OR+.1))); [agac(p, 78+S_+j*540, YV, 1.5, t+j, a, m) for j in (-2, -1, 0) if -520 < 78+S_+j*540 < 520]; kis = max(0., 1-abs(m-2)/.8)
        if kis > 0:
            for i in range(70): x = -390+(i*97.3 % 780)+10*math.sin(t*1.3+i); y = YV+((i*53.7-t*46) % 262); p.dol(elips(x, y, 1.8+i % 3*.6), AK, .85*kis*a)
        elif .4 < m < 1.9:
            for i in range(16): y = (i*37.7-t*60) % 200; x = 40+i*11-60+14*math.sin(t*2+i); p.dol(elips(x, YV+y, 5, 2.4), R('e08a34'), .8*a)
        c = 1-ss((t-YL-.2)/1.); al_ = a*c*ss((t-G2+.8)/.8)
        if al_ > 0:
            with p.yer(258, YV-6, .46): cin(p, 0, t, 1., 0., .4, (-1., -.6), al=al_, keyif=.3, v=0.)
        if t < YL-.3: x, y = 60-250*0, 0.; x = -20; ay = 1; eg = -.10*ss((t-G2-.6)/.6)*(1-ss((t-YL+1.)/.5))
        else: x, y, ay, eg = kar(-20, -84, ss((t-OR)/1.5)), 1. if t < KOL2+.1 else 0., -1 if t < OR else 1, 0.
        kf = (t > OR-.02) or t < G1+.3; adam(p, x, YV, BY, ay, t, y*1.25, eg, rk=TUC, baslik='kulah', kefen=kf, al=a*(1-.999*math.exp(-((t-OR)/.10)**2)*0), kol1=[(16, 118), (30, 98), (12, 92)] if t < YL-.3 else None, bas_eg=-.12*(t > KOL2), goz=.7 if t > KOL2 else 1.)
        if t < G1+3.2: top = p
    if t > G3-.3 and t < G5+4.6:
        a = ss((t-G3+.3)/.7); so = 1-ss((t-G5-1.6)/2.4); ke = ss((t-G4)/2.); kl = 1-ss((t-IND+.7)/1.); dl = ss((t-IND-.25)/.7); yol(p, -395, 395, YV, a*so); agac(p, -345, YV, 1.35, t, a*so); sak = ss((t-DEM)/3.2)*(1-ss((t-IND+.3)/.8))
        bi = .72+.28*ss(ss((sak-.75)/.25)+ke*ss((t-G4)/.5))              # boştaki el tüccarın başının üstünde bekler; sakal dolanınca kalkar
        cin(p, -8, t, kar(.55, 1, ss((t-G3+.1)/1.)), kl, 1-.9*ke, (kar(-.9, .9, ss((t-IHT_-.4)/.8)*(1-ss((t-G4-1.)/1.))), -.7), a*kar(1, .0, 1-so) if so < 1 else a, ke, 1-dl, YV-24+0, None, bi)
        tuccar(p, -262, YV, 1.22, .55*(1-ss((t-IHT_-1)/1.5)), 0, t, 1, False, [(20, 62), (34, 44), (10, 52)], True, a*(1-ss((t-G5-.4)/1.4)))
        hx, hy = -8+kar(-244, -262, bi), YV-78+kar(172, 288, bi)+34
        for i in (2, 1, 0):
            x1 = (118, 226, 330)[i]; (x, y) = _yuru(t, IHT_-.6+.35*i, IHT_+2.6+.35*i, x1+330, x1); s = (1.12, 1.2, 1.08)[i]
            adam(p, x, YV, s, -1, t+i*1.3, y, .05*(i-1), rk=IHT[i], sakal='uzun', baslik=('sarik', 'kavuk', 'bere')[i], degnek=i == 1, agiz=.5*abs(math.sin(t*6+i*2))*(DEM < t < Z['G03'][1]), goz=1., bas_eg=.10*sak, kol1=[(16, 118), (34, 104), (30+4*i, 126+3*math.sin(t*2+i))] if t > DEM else None, al=a*so*ss((402-x)/66))                    # duvarın kenarında kesilmesin, ışıktan belirsin
            if sak > .02: tel(p, x1, YV+s*84, (hx, hy), t, sak, i)
        if sak > .85: w = ss((sak-.85)/.15); [p.cz([(hx+27*math.cos(b), hy-10+i*11+7*math.sin(b)) for b in np.linspace(-.4, math.pi*2*w-.4, 24)], 9, AK, .9, .9) for i in range(3)]
        doc = True
    ba = np.clip((t-BLK_+.25)/2.1, 0, 1)
    if 0 < ba < 1:                                                        # tek balık parlar, söner
        x = kar(110, 300, ba); y = 150+150*ba*(1-ba)*2.0; doc = True
        with p.yer(x, y, 1.05, kar(.7, -.7, ba)): balik(p, 0, 0, 1., t, min(1, ba*7, (1-ba)*4))
        [p.dol(elips(108+r*math.cos(i*.9), 146+r*.35*math.sin(i*.9)+18*ba, 3.4), AK, (1-ba)*.9) for i in range(7) for r in (16+70*ba,)]
    res = dusur(k, p) if doc else None
    if top is not None: u = (t-G1+.7)/2.2; res = res*(ss((u-.6)/.4) if t > G1+.35 else 1-ss((t-G1-.0)/.35)*.999) if t > G1-.3 else res
    # cinin kızıl gölgesi: duvardan süzülür, zemini geçer, elimizdeki kılıca bağlanır
    par = ss((t-OLD+.2)/1.4)*(1-ss((t-G7+.4)/1.2)); ak = np.clip((t-G5-1.2)/(OLD+1.6-G5-1.2), 0, 1.6)
    if 0 < ak < 1.6 and t < G6+1.:
        n = 900; r = np.random.default_rng(9).uniform(0, 1, (n, 3)); w = np.clip(ak*1.25-r[:, 0]*.55, 0, 1); X = (-8+(r[:, 1]-.5)*330*(1-w)**1.3+(r[:, 1]-.5)*150*w+14*np.sin(w*8+r[:, 2]*6+t)); d = np.where(w < .38, w/.38, 1.); P = np.stack([X, np.where(w < .38, (1-d)*(120+230*r[:, 2])+1, 1.5), np.where(w < .38, Z1-2, Z1-2-(w-.38)/.62*(Z1-58))], -1); R_ = benek(k, P, 2.3, np.array([1., .16, .05]), guc=np.where((w > .01) & (w < .995), .95, 0)*(1-ss((t-G6)/1.))); ben = R_*1.2+yay(R_, 5)*.5
    kad = max(ss((t-G5-2.4)/1.6), 1-ss((t-G2+.1)/.7)*(t < G5)); kon = ss((t-G7)/.6)
    if kad > .01:
        x, y, s = kadin(T, k, t, isik=1.25*kad if t > G5 else 1.25, Y=SY-(70*(1-kad) if t < G5 else 0), kas=.7*f(G7+.2, G8+1.5)+.15, gul=.12+.35*f(BLK_, G9)+.25*ss((t-G9)/1.), bak=(0, 0)); h = f(G1-.5, G2-.2, .7); h2 = f(BLK_-.6, G8-.1, .6)
        if h > .02 and t < G2+1: el(T, x+335*s, y+kar(620, 0, h)*s, 1.2*s, rot=.40+.05*math.sin(t*2), poz='yassi', yen=SEH_R['kaf'], isik=1.3)
        if h2 > .02: el(T, x+335*s, y+kar(620, 20, h2)*s, 1.2*s, rot=.42, poz='acik', yen=SEH_R['kaf'], isik=1.3)
    if t > G9-.2: kardes(T, k, t, gul=.4, isik=1.)
    cik = 96*ss((t-G6-.3)/1.4)*(1-ss((t-BLK_-.2)/.8)); br = ss((t-G9-.1)/.8)
    if br < 1: eller(T, t, y=28-165*f(G6-.2, G7-.2, .8)+330*br, cik=cik, it=30*ss((t-G6-.2)/.8)*(1-ss((t-G7)/.8)), par=par, isik=kar(.62, 1, kad))
    bo = ss((t-G9-.75)/.7)
    if bo > 0: eller(T, t, 'bos', y=kar(330, 40, bo))
    b0 = topla(k, 'G', top, (t-G1+.4)/1.9, t) if top is not None and t > G1-.2 else bosta(k, t, ss((t-G5-3)/1.5)*(1-gu)*(1-.6*(0 < ba < 1))) if t > G5+3 else None
    if b0 is not None: ben = b0 if ben is None else ben+b0
    return kare_(k, T, t, res, ben, .85, gu)
