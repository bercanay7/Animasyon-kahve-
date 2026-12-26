"""H: geceler. İç içe masallar, kırpılan geceler, akşamı bekleyen eller, geri dönen ışıklar."""
from sahne import *
H1, H2, H3, H4 = [Z[f'H0{i}'][0] for i in range(1, 5)]; HS = AN['Hson']; KB = [Z['G09'][1]+1.4, H2-.35, sz('H02', 'Yüz')-.22, sz('H02', 'Bin')-.22, H3-.55]
CEK = sz('H03', 'akşamı')
_IC = [(5.2, 0., 172., -14.), (5.0, 0., 0., 0.)]
def ic_ice(p, t, u):
    """u 0..3: adamın ağzı -> kuşun gagası -> gemi. Her resim bir sonrakinin içinden çıkar"""
    Z0 = 15.; UU, VV = 0., 236.
    def kat_(i): return Z0**(u-i)
    with p.yer(UU, VV):
        s = kat_(0)
        if .02 < s < 60:                                                  # adam: ağzı (0,0)'da
            with p.yer(0, 0, s*3.3), p.kat(1-ss((u-1.02)/.25)):
                p.dol(egri([(-78, -92), (-62, -34), (-34, -14), (30, -14), (58, -34), (76, -92)], True, .5), ((-60, 0), (60, 0), LACI, TURK)); bas(p, -4, 9.5, 1., 1, 'kisa', 'sarik', 1.15*ss(u*3.2), 0., 1., 0., dict(baslik=(TURK, AK), yakin=1))
        s = kat_(1)
        if .035 < s < 60:                                                 # kuş: gagası (0,0)'da
            with p.yer(0, 0, s*1.25), p.kat(ss((u-.12)/.25)*(1-ss((u-2.02)/.25))): kus(p, -84, -28, 1., t, 1.0*ss((u-.9)*3))
        s = kat_(2)
        if .035 < s:
            with p.yer(0, 0, s*.98), p.kat(ss((u-1.12)/.25)): _deniz(p, t)
def _deniz(p, t):
    q = elips(0, 0, 176)
    with p.icinde(q): p.dol(q, ((0, 170), (0, -60), R('16244a'), R('3a5a86')), .9); [p.dol(elips(-130+i*37, 60+(i*53 % 90), 1.8), AK) for i in range(8)]; dalga(p, -44, t, LACI, TURK, 8, 0., -200, 200, -190); gemi(p, 0, -40, 1.0, t); dalga(p, -60, t*1.1, LACI, R('2f7f90'), 9, 2., -200, 200, -190, .97)
    p.cz([(176*math.cos(a), 176*math.sin(a)) for a in np.linspace(0, 6.283, 40)], 5, SARI, .9, .9)
def _gece(p, i, t):
    if i == 0: balik(p, -40, 252, 1.5, t); [p.dol(elips(80+j*26, 268+j*20+4*math.sin(t*3+j), 5-j), AK) for j in range(4)]
    if i == 1: [hayvan(p, (-262, 150, 262)[j]+t*9 % 30, 150, 1.7, j, t) for j in range(3)]; yol(p, -340, 340, 149)
    if i == 2: kus(p, 10, 250, 1.35, t, .2)
def H(t):
    n = sum(t >= a for a in KB)                                           # 1: iç içe, 2–4: geceler, 5: gündüz
    kp = goz_kirp(t, KB, .30); T = Tuval(); p = Perde()
    if n <= 1:
        u = np.clip((t-H1-.3)/(H2-H1-1.6), 0, 1)*2.03; k = kam(t, [(KB[0]-.5, dict(pitch=6, f=.98, dz=-40)), (H1+1.0, dict(pitch=9., f=1.02)), (H2, dict(pitch=9.5, f=1.1))]); ic_ice(p, t, u); a = ss((t-KB[0]-.1)/.5)
        x, y, s = kadin(T, k, t, Y=SY-8, isik=1.2); el(T, x+335*s, y+20*s, 1.2*s, rot=.40+.07*math.sin(t*2), poz='yassi', yen=SEH_R['kaf'], isik=1.3); eller(T, t, y=30); im = kare_(k, T, t, dusur(k, p)*a, None, .8)
    elif n <= 4:
        i = n-2; k = kam(t, [(KB[1], dict(pitch=(-1., -2.6, -5.)[i], f=(1.0, 1.2, 1.62)[i], dz=(-10, 6, 22)[i], yaw=(-3, 2, 0)[i])), (KB[4], dict(f=(1.1, 1.3, 1.76)[i]))]); _gece(p, i, t); kadin(T, k, t, gul=(.15, .3, .55)[i], don=(.35, .1, .2)[i], kas=(.4, 0, .1)[i]); i < 2 and kardes(T, k, t, gul=.3, X=DX+i*8); eller(T, t, ('kilic', 'tepsi', 'minder')[i], y=(24, 6, 30)[i]); im = kare_(k, T, t, dusur(k, p), bosta(k, t, .35), .85)
    else:                                                                 # gündüz: boş minder, parmaklar dizde; ışık çekilir
        w = ss((t-H3-1.4)/2.8); k = kam(t, [(KB[4], dict(pitch=-9, f=1.02)), (H4, dict(pitch=-7, f=1.12))]); x, y, z = k.pr([SX, 0., 268.]); s = k.f/z*.44
        with T.yer(x, y, s):                                              # yer minderi: kabarık, püsküllü, üstünde işleme
            T.dol(elips(6, 4, 92, 20), R('150a1c'), .02, .1, al=.7); q = egri([(-84, -8), (-90, -26), (-70, -44), (-30, -53), (0, -55), (30, -53), (70, -44), (90, -26), (84, -8), (46, 6), (0, 9), (-46, 6)], True); T.dol(q, R('2f7a78'), ((-90, 0), (90, 0), .35, .9), .85); T.isik(egri([(-96, -20), (-50, -10), (0, -7), (50, -10), (96, -20), (84, 14), (-84, 14)], True), .10, .32, .75, 5); T.cz([(-88, -24), (-46, -13), (0, -10), (46, -13), (88, -24)], 4, ALT, .8, .8, .4, .85)
            T.dol(elips(0, -34, 42, 13), R('c98a2e'), .7, .85); T.dol(elips(0, -34, 33, 9.5), R('1f5a5c'), .6, .8); T.dol(egri([(-18, -34), (0, -41), (18, -34), (0, -27)], True, .3), R('d9a044'), .7, .9)
            for a in (-1, 1): T.dol(uzuv([(a*86, -14), (a*98, -4), (a*103, 8)], [9, 10, 13]), ALT, .5, .8); [T.cz([(a*(97+j*4), 4), (a*(99+j*5), 14)], 2.4, R('8a5a20'), .6, .4, .4, .6) for j in range(3)]
        vr = [max(0., math.sin(t*7.2-j*.75))**3*(1-.0*w) for j in range(4)]; eller(T, t, 'bos', y=34, vur=vr); im = kare_(k, T, t, None, bosta(k, t, ss((w-.75)/.25)*.7), .1+.8*w, .96*(1-.90*w), gunrenk=(kar(.62, .50, w), kar(.74, .36, w), kar(1., .62, w)), leke=1-.45*w)
    return goz_kapagi(im, kp)
_GR = np.random.default_rng(12).uniform(0, 1, len(PB))
def H_sehir(t):
    """ışıklar geri döner; eski pencerelerin yeri karanlık kalır"""
    b = anahtar(t, [(H4-.6, dict(x=1330, y=440, z=.42, c=1.4)), (H4+1.3, dict(x=1240, y=470, z=.34, c=1.3)), (HS-.7, dict(x=960, y=545, z=.05, c=1.04)), (HS+.3, dict(x=VEV[0], y=VEV[1]-3, z=.9, c=2.))]); z = math.exp(b['z']); kv = 1-np.clip((t-H4+1.6-np.linspace(0, 3.6, 120))/3.0, 0, 1); kv = kv[(kv > 0) & (kv < 1)]
    im = sehir(t, None, ss_dizi((t-H4-.2-_GR*2.9)/.5), saray=.9, kervan=kv if len(kv) else None, bak=(b['x'], b['y'], z)); T = Tuval(); cerceve(T, b['c'], isik=.9); eller(T, t, 'diz', y=20, isik=.62); return bitir(uzerine(im, T, .62, t=t), t)
def ss_dizi(x): x = np.clip(x, 0, 1); return x*x*(3-2*x)
