"""Yüz: Palekh minyatürü gibi çizgiyle kurulur. Işıklı düz ten, eriyen birkaç gölge, biçimi izleyen ince ak taramalar, uçları incelen kontur. Saç tutam tutam."""
from firca import *
R_ = rgb
DOSTEN = (R_('4a2418'), R_('b4785a'), R_('e4b48e'), R_('fff0d8'))
def _k(ten, sac, goz, dudak, stil, sakal='yok', **g): return dict(ten=ten, sac=tuple(R_(c) for c in sac), goz=R_(goz), dudak=R_(dudak), stil=stil, sakal=sakal, **g)
def _t(*c): return tuple(R_(q) for q in c)
AL0 = -15      # alın payı: üç eş bölüme yaklaşsın diye tepe aşağı alınır
KISI = {
 'dos':  _k(DOSTEN, ('3a2817', '7c5c36', 'b8925a', 'f0d8a0'), '8fb0c4', 'a4564a', 'seyrek', 'kirli', al=1, zayif=1., en=-3, huz=1., bur=(1, 2, 0), gz=1.),
 'genc': _k(DOSTEN, ('3a2817', '7c5c36', 'b8925a', 'f0d8a0'), '8fb0c4', 'a4564a', 'seyrek', 'yok', al=0, zayif=0., huz=.25, bur=(1, 2, 0), gz=1.02),
 'yasli': _k(DOSTEN, ('3a2817', '755a38', 'a88a5c', 'e4d2a6'), '8fb0c4', 'a4564a', 'acik', 'uzun', al=6, zayif=.9, huz=1., en=-2, bur=(1, 2, 0), gz=.92, yas=1.),
 'spes': _k(_t('43211a', 'a86a50', 'dba582', 'fbe6cc'), ('17100f', '35211a', '5f3e2a', 'a37850'), '6f93ad', '9a4a40', 'dagin', 'top', zayif=.5, en=2, bur=(3, -1, -2), gz=1.06, kk=1.25),
 'durov': _k(_t('432018', 'ac7054', 'dfae88', 'fbe8d0'), ('1d120d', '4a2b1a', '7c4e2e', 'bd8a58'), '7a6a48', '9c5042', 'kisa', 'kirli', zayif=.9, en=9, cu=6, bur=(5, 4, -2), gz=.92, kk=1.35),
 'momb': _k(_t('43201a', 'ac6e50', 'dda680', 'f8e2c8'), ('0c090c', '211719', '40302e', '7e6660'), '6d8a5c', 'a04e44', 'dagin', 'yok', biyik='pala', favori=1, zayif=.3, en=-4, cu=-2, bur=(-3, -2, 2), gz=1.16, kk=1.1),
 'ple':  _k(_t('4e2a1c', 'bc8060', 'eebe98', 'fff2de'), ('150d0c', '35211a', '5c3c2a', '9a7050'), '4e3a28', 'ac5c4c', 'uzun', 'yok', biyik='ince', zayif=.55, en=1, cu=-6, bur=(-2, -2, 2), gz=1.12, kk=1.25, huz=.6),
 'ahs':  _k(_t('42201a', 'a86c50', 'dca884', 'fae4ca'), ('120c0c', '2e1c16', '563626', '966a48'), '5a4a34', '9a4c40', 'dagin', 'top', zayif=.8, en=0, cu=2, bur=(2, 1, -1), gz=1.1, kk=1.3),
 'kas':  _k(_t('55281c', 'c4866a', 'f0c09c', 'fff2e2'), ('3a1a0e', '7a3a1c', 'b8602e', 'e8a060'), '7f9f8c', 'b4685a', 'kisa', 'kirli', zayif=.4, en=1, cu=-6, bur=(-4, 0, 3), gz=1.24, al=-4, ge=1),
 'gnl':  _k(_t('4e2620', 'bc7c66', 'ecb898', 'fdeadc'), ('4a4644', '86807a', 'b8b2a8', 'eeeae0'), '7c90a0', 'a4564a', 'kisa', 'yok', biyik='pala', zayif=0., en=20, cu=10, al=8, bur=(3, 6, 6), gz=.82, kk=1.7, yas=1.),
 'mis':  _k(_t('5a2e20', 'cc8e70', 'f8d0b0', 'fff8ec'), ('6a4420', 'a87838', 'd8a858', 'f8e0a0'), '6f93ad', 'b8483e', 'topuz', 'yok', zayif=0., en=8, cu=-8, bur=(-7, -4, 3), gz=1.1, kk=.6, kadin=1.),
 'rah':  _k(_t('4e2a20', 'b8806a', 'e8baa0', 'fcecdc'), ('5a5654', '9a9690', 'd0ccc4', 'fffaf2'), '7a90a0', 'a4605a', 'uzun', 'uzun', zayif=.5, en=6, cu=4, al=4, bur=(4, 6, 0), gz=.84, kk=1.4, yas=1.),
 'mihg': _k(_t('4a2418', 'b87c5e', 'ecbc96', 'fff0da'), ('33241a', '64482e', '967048', 'd2b07c'), '86a2b2', 'b4584c', 'kisa', 'yok', al=2, zayif=0., en=8, cu=-8, bur=(-3, 0, 2), gz=1.12, kk=.8, ge=4),
 'fedg': _k(DOSTEN, ('3a2817', '7c5c36', 'b8925a', 'f0d8a0'), '8fb0c4', 'b85c4e', 'dagin', 'yok', al=0, zayif=0., en=2, cu=-10, huz=.4, bur=(-3, -1, 0), gz=1.2, kk=.75, ge=5),
 'nek':  _k(_t('42201a', 'a86e52', 'dca884', 'fae4ca'), ('0f0b0d', '261a18', '48322a', '84604c'), '3f3a34', '964a40', 'kisa', 'kirli', biyik='ince', zayif=.8, en=-4, cu=6, bur=(6, 3, -1), gz=.95, kk=1.1),
 'grg':  _k(_t('4e2a1c', 'c08464', 'f0c09a', 'fff2de'), ('3a1c10', '74401f', 'ae6c34', 'e4ac68'), '6a8f7c', 'ac5c4c', 'dagin', 'yok', favori=1, zayif=.1, en=10, cu=4, bur=(2, -1, 3), gz=1.05, kk=1.3),
 'gri':  _k(_t('4e2a20', 'b88068', 'e8bca0', 'fdf0e2'), ('4a3a22', '8a7044', 'bc9e68', 'ecd8a4'), '9fb8c4', 'a4605a', 'seyrek', 'top', zayif=1.1, en=-6, cu=4, bur=(2, 3, -1), gz=1.22, huz=1.2, kk=.8),
 'pet':  _k(_t('43211a', 'a86a50', 'dba582', 'fbe6cc'), ('100b0c', '281a16', '4a3024', '86604a'), '5a4030', '964840', 'kisa', 'uzun', zayif=.3, en=12, cu=4, bur=(5, 2, 0), gz=1.0, kk=1.6),
 'gard': _k(_t('4a2418', 'b87858', 'e6b48c', 'fbe8d0'), ('2a1a12', '5c3a22', '8c6038', 'c89c64'), '7a6a4a', 'a85c4c', 'kisa', 'yok', biyik='pala', zayif=0., en=15, cu=5, bur=(1, 3, 5), gz=.86, kk=1.5, yas=.6),
 'er':   _k(_t('55281c', 'c4866a', 'f0c09c', 'fff2e2'), ('4a3018', '8a6032', 'c09250', 'ecc888'), '86a88c', 'b4685a', 'kisa', 'yok', zayif=0., en=5, cu=-7, bur=(-6, -2, 4), gz=1.2, al=-8, ge=2),
 'cocuk': _k(_t('5e2e20', 'cc8c6c', 'f6c8a4', 'fff4e6'), ('3a2414', '6e4626', 'a87440', 'dcae74'), '6a8a5a', 'c0685c', 'dagin', 'yok', zayif=0., en=10, cu=-22, bur=(-13, -4, 2), gz=1.42, al=0, kk=.75, ge=7),
 'hanim': _k(_t('5a2c22', 'c88a70', 'f6cdb0', 'fff6ea'), ('6a4018', 'b07c30', 'e0b050', 'fcea9c'), '5f7f6a', 'b8483e', 'topuz', 'yok', zayif=0., en=-5, cu=-4, bur=(-5, -2, 0), gz=1.2, kk=.7, kadin=1.),
 'anna': _k(_t('552a20', 'c08268', 'f0c4a4', 'fff2e4'), ('170f10', '34211c', '583a2e', '966c50'), '5c7088', 'ac5148', 'topuz', 'yok', zayif=0., en=0, cu=-6, bur=(-4, -1, 1), gz=1.14, kk=.85, kadin=1.),
 'mihail': _k(_t('4a2418', 'b4785a', 'e4b48e', 'fdecd4'), ('33241a', '64482e', '967048', 'd2b07c'), '86a2b2', 'a4564a', 'kisa', 'top', al=6, zayif=.3, en=6, bur=(1, 2, 0), gz=.95),
 'car': _k(_t('4a2a24', 'b88070', 'ecc2a8', 'fff4e6'), ('3a281c', '6e4e32', 'a07a4c', 'dcbc84'), '9ab4c4', 'a0544a', 'car', 'yok', biyik='car', al=8, zayif=.1, en=2, cu=4, bur=(4, -1, -2), gz=1.0, kk=1.0, yas=.5),
 'memur': _k(_t('452420', 'ac7c6c', 'e0b8a0', 'f8e8d8'), ('3c3a3a', '6e6c6a', 'a2a09a', 'dcdad0'), '6a7a80', '94544c', 'acik', 'yok', al=6, zayif=.8, en=-9, cu=6, bur=(6, 5, -3), gz=.84, yas=1.),
}
for _a, _b, _s, _k in (('h1', 'kas', ('2a1c12', '5a3c22', '8a6238', 'c49a60'), dict(sakal='top', en=8, cu=2)), ('h2', 'durov', ('3a3632', '6e6862', 'a09890', 'dcd4ca'), dict(biyik='pala', sakal='yok', yas=.8)), ('h3', 'mis', ('1a1010', '40241a', '70442c', 'b07e50'), dict(en=2, cu=2, gz=1.0)), ('h4', 'ple', ('4a3018', '8a6032', 'c09250', 'ecc888'), dict(sakal='uzun', en=8, gz=.9, yas=.4)), ('baba', 'mihail', ('2a1a10', '5e3e24', '906238', 'cc9c64'), dict(sakal='uzun', en=10, gz=1.0, kk=1.3))): KISI[_a] = dict(KISI[_b], sac=tuple(R_(c) for c in _s), **{})|_k
for _a, _b, _g in (('cargenc', 'car', dict(yas=0., al=0, biyik=None, gz=1.0, kk=1.35, favori=1, stil='dagin', en=9, cu=-2, bur=(5, 2, 0), sac=tuple(R_(c) for c in ('24150e', '54341e', '885a34', 'c8965c')))), ('aleks', 'hanim', dict(goz=R_('6f93ad'), sac=tuple(R_(c) for c in ('4a2e18', '8a5e34', 'c08c4e', 'f0cc8c'))))): KISI[_a] = {k_: v_ for k_, v_ in dict(KISI[_b], **_g).items() if v_ is not None}
KISI['polis'] = dict(KISI['gard'], sac=tuple(R_(c) for c in ('2a1410', '5e3020', '8c4c30', 'c88458')), biyik=None, favori=1, en=20, cu=14, yas=.8, bur=(4, 6, 4), kk=1.6, gz=.84); KISI['er2'] = dict(KISI['pet'], sakal='yok', biyik='pala', en=-4, cu=9, kk=1.4, stil='kisa'); KISI['er3'] = dict(KISI['er'], sac=tuple(R_(c) for c in ('3a1a0e', '7a3a1c', 'b8602e', 'e8a060')), en=15, cu=-12, bur=(-4, 1, 6), gz=1.05, biyik='ince'); KISI['er4'] = dict(KISI['gard'], sac=tuple(R_(c) for c in ('4a4644', '86807a', 'b8b2a8', 'eeeae0')), en=6, cu=12, yas=1., bur=(4, 5, 2)); ERLER = ('er', 'gard', 'er2', 'er3', 'er4')
KISI['keske'] = dict(KISI['gri'], stil='acik', sakal='uzun', sac=tuple(R_(c) for c in ('2a1a12', '5c3c24', '8c6440', 'c89e70')), en=6, zayif=.9, kk=1.3, gz=1.06)
KISI['kiz'] = dict(KISI['cocuk'], stil='topuz', kadin=.8, sac=tuple(R_(c) for c in ('5a3818', 'a87838', 'dca858', 'fae4a4')))
KISI['mombe'] = dict(KISI['momb'], stil='kisa', favori=0, sac=tuple(R_(c) for c in ('5a5654', '96928c', 'ccc8c0', 'fbf6ee')), yas=1., zayif=.6, en=4, biyik='pala', gz=1.02)
def tutam(b, P, w, S, tohum=1, a=1., n=3, tel=.5, dip=.30, uc=.06, koyu=.35):
    """Bir saç tutamı: kökte dolgun, uçta sivri; içinde tel tel ışık."""
    Q = ornek(P, 26); u = np.linspace(0, 1, 26); W_ = w*np.clip(dip+(1-dip)*np.sin(np.pi*np.clip(u*1.25, 0, .5)), 0, 1)*np.clip(np.clip((1-u)/.55, 0, 1)**.75, .05, 1); S0, S1, S2, S3 = S; p = serit(Q, W_); fir(b, p, kar(S0, S1, 1-koyu), a); d = turev(Q); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N_ = np.stack([-d[:, 1], d[:, 0]], 1); r = rg(tohum, 91)
    b.kabart(p, w*.10, max(1., w*.16))
    fir(b, serit(Q[1:-1]+N_[1:-1]*W_[1:-1, None]*.38, W_[1:-1]*.22), S0, .75*a)
    for i in range(n):
        o = -.34+.56*(i+.5)/n+r.uniform(-.05, .05); a0, a1 = int(r.uniform(0, 5)), int(r.uniform(18, 26)); c = (S2, S3, S2)[i % 3]; m = max(3, a1-a0); q = Q[a0:a1]+N_[a0:a1]*W_[a0:a1, None]*o; fir(b, serit(q, np.maximum(.5, W_[a0:a1]*.13*np.sin(np.pi*np.linspace(.12, .92, m)))), c, a*(.9 if i % 3 != 1 else .8))
def cz(b, P, w=3., col=(40, 20, 16), a=.95): fir(b, ince(P, w, 24, .6), col, a)
def bas(b, x, y, s=1., yon=1, a=0., k='dos', goz=1., bak=(0., 0.), kas=0., cat=0., agiz=0., gul=0., don=0., isik=1, golge=.5, tohum=3, allik=.30, kc=None, yas_=0.):
    """isik: ışığın geldiği yan (1 yüzün baktığı yan, -1 arka). golge: karşı yanın koyulaşması 0-1. don: başın dönüşü (-1 öne, 1 yana)."""
    K = dict(KISI[k]) if isinstance(k, str) else dict(k); K['_gul'] = gul; T0, T1, T2, T3 = K['ten']; S = K['sac']; S0, S1, S2, S3 = S; d = 8*don; ag = agiz; zy = K.get('zayif', 0.); al, en, cu, (bb, bk_, bt), gz, kk, yas, kad = (K.get(n, v) for n, v in (('al', 0), ('en', 0), ('cu', 0), ('bur', (0, 0, 0)), ('gz', 1.), ('kk', 1.), ('yas', 0.), ('kadin', 0.))); al += AL0
    b.save(); b.tasi(x, y); b.don(a); b.olc(s*yon, s); si = b.sis; E = lambda *P: egri(P); z = b.olcek()*b.S; L = min(1.9, max(1., (1.15/max(.05, z))**.55)); KN = kar(T0, (16, 8, 10), .45); c_ = cu+16*ag
    sac_arka(b, K, tohum)
    # kulak
    p = E((-88, -22), (-77, -34), (-66, -22), (-67, 6), (-74, 26), (-83, 22), (-91, 2))
    if K['stil'] not in ('uzun', 'topuz'): b.boya(p, kar(T1, T2, .35), doku=None, h=4, kab=9, yum=True); si(E((-84, -16), (-76, -24), (-72, -4), (-79, 12)), T0, .55, 3); cz(b, [(-70, 26), (-84, 24), (-93, 2), (-89, -24), (-77, -35), (-68, -24)], 2.8*L, KN); cz(b, [(-84, -14), (-78, -25), (-73, -14), (-77, 4)], 2.*L, T0, .8)
    # yüz
    Yn = [(6, -150-al), (-42, -134-al*.8), (-70, -94), (-80, -40), (-77, 8), (-67-en, 48), (-44-en, 84+c_*.4), (-12, 110+c_*.8), (14, 119+c_), (36, 113+c_), (58+en*.3, 88+c_*.7), (74+d*.4+en*.4, 50+c_*.25), (84+d*.5, 14), (85+d*.5, -12), (79+d*.5, -42), (83+d*.5, -74), (78+d*.4, -106), (56, -136-al*.7)]
    Y = egri(Yn); b.boya(Y, kar(T1, T2, .62), doku=None, h=11, kab=54, yum=True); b.save(); b.kirp(Y); g = golge; sy = 1 if isik > 0 else -1
    si(E((10, -140-al), (52, -128), (72, -92), (60, -66), (10, -70), (-30, -84), (-34, -120)), T2, .75, 14)
    if sy > 0: si(E((-92, -150), (-50, -146), (-62, -90), (-56, -20), (-48, 40), (-24, 84), (-6, 122), (-92, 120)), kar(T0, T1, .45), .30+.45*g, 15); si(E((-94, -150), (-70, -130), (-76, -40), (-66, 40), (-40, 92), (-94, 110)), T0, .25+.55*g, 11)
    else: si(E((96, -150), (70, -128), (66, -80), (62, -20), (62, 40), (44, 84), (20, 124), (96, 120)), kar(T0, T1, .4), .30+.5*g, 11); si(E((24, -36), (42, -40), (48, 24), (30, 40)), T0, .10, 6)
    si(E((-40, -40), (-10, -46), (26+d, -38), (30+d, -14), (22+d, 2), (-10, 8), (-36, -2)), kar(T0, T1, .35), .50+.15*zy, 7); si(E((50+d, -40), (66+d, -44), (80+d, -34), (76+d, -4), (54+d, -4)), kar(T0, T1, .35), .55, 6)                           # göz çukuru
    si(E((-54, 34), (-22, 28), (0, 46), (-2, 74), (-22, 90), (-44, 74)), kar(T0, T1, .35), .12+.50*zy, 9); si(E((62+d, 34), (78+d, 26), (70+d, 66), (56+d, 70)), kar(T0, T1, .35), .20+.35*zy, 5)                                                 # çökük yanak
    si(E((26+d, 34), (48+d, 38), (66+d, 34), (58+d, 54), (32+d, 54)), kar(T0, T1, .3), .42, 5); si(E((22, 82+c_*.5), (38, 80+c_*.5), (52, 82+c_*.5), (38, 90+c_*.6)), kar(T0, T1, .3), .45, 4); si(E((-30, 100+c_*.6), (10, 108+c_), (44, 104+c_), (30, 124+c_), (-10, 122+c_)), kar(T0, T1, .4), .45, 7)
    si(E((-36, 18), (-8, 10), (14, 24), (6, 42), (-26, 44)), R_('d2584a'), allik*(.7+.5*kad), 11); si(E((66+d, 12), (80+d, 8), (76+d, 34), (64+d, 36)), R_('d2584a'), allik*.8, 6); si(E((46+d, 14), (68+d, 16), (68+d, 34), (48+d, 36)), R_('d2584a'), allik*.55, 6)
    # ak katlar
    for P_, a_, bl in (([(-24, -108-al*.6), (16, -124-al*.8), (52, -108-al*.5), (56, -86), (16, -84), (-22, -84)], .42, 11), ([(-34, 12), (-6, 7), (12, 17), (-6, 27), (-32, 27)], .50, 7), ([(64+d, 2), (75+d, -2), (74+d, 14), (65+d, 18)], .45, 3.5), ([(16, 96+c_), (34, 94+c_), (40, 104+c_), (22, 110+c_)], .40, 5), ([(-34, -52), (0, -60), (28, -52), (0, -50)], .38, 4)): si(egri(P_), T3, a_*(1 if sy > 0 else .85), bl)
    tp = (66+bb*1.2+d*1.5, 25-bt); si(E((38+d, -42), (47+d, -44), (50+d*1.2+bk_, -10), (tp[0]-4, tp[1]-8), (tp[0]-7, tp[1]+4), (tp[0]-16, tp[1]-3), (42+d, -8)), T3, .70, 3.2)
    if sy > 0: si(E((30+d, -30), (42+d, -34), (44+d, 0), (50+d, 26), (32+d, 34), (28+d, 8)), kar(T0, T1, .45), .38, 5)
    # biçimi izleyen ak tarama
    if z > .5:
        fir(b, demet([(-38, 12), (-30, 26)], [(8, 12), (4, 30)], 6, rg(tohum, 5), .02, (.5, 1.), .6, (.9, 1.4), yay=-.10), T3, .30 if cu > -15 else .10); cu > -15 and fir(b, demet([(-26, -94-al*.5), (-20, -116-al*.6)], [(56, -92-al*.4), (46, -116-al*.6)], 7, rg(tohum, 6), .02, (.45, 1.), .6, (.8, 1.3), yay=.10), T3, .16)
        fir(b, demet([(41+d, -32), (46+d, -32)], [(tp[0]-15, tp[1]-4), (tp[0]-8, tp[1]-5)], 4, rg(tohum, 7), .0, (.8, 1.), .2, (1.3, 1.8)), T3, .7); fir(b, demet([(14, 98+c_), (18, 108+c_)], [(42, 95+c_), (38, 106+c_)], 4, rg(tohum, 8), .02, (.5, 1.), .4, (.8, 1.3), yay=-.1), T3, .28)
    b.restore(); b.kabart(E((44+d, -40), (52+d, -40), (tp[0], tp[1]-4), (tp[0]-4, tp[1]+8), (34+d, 32)), 2.4, 5, Y)
    # gözler
    ge = K.get('ge', 0)
    for i, (gx, gy, gw) in enumerate(((-3+d, -15+ge, 25*gz), (62+d*1.15, -17+ge, 14.*gz**.6-.6*don))):
        o = goz; ust = [(gx-gw, gy+4), (gx-gw*.55, gy-7.*o*gz), (gx+gw*.10, gy-11.*o*gz), (gx+gw*.68, gy-6.5*o*gz), (gx+gw, gy+3)]; alt_ = [(gx+gw, gy+3), (gx+gw*.35, gy+7.*min(o, 1.15)*gz), (gx-gw*.45, gy+7.4*min(o, 1.15)*gz), (gx-gw, gy+4)]; P = [(*ust[0], 's')]+ust[1:4]+[(*ust[4], 's')]+alt_[1:3]
        if o > .14:
            p = egri(P); b.boya(p, kar((226, 214, 194), T1, .16), doku=None); b.save(); b.kirp(p); ix, iy = gx+bak[0]*gw*.40+2, gy-1.6+bak[1]*5; R = 10.2*gz**.8*(1 if i == 0 else .92); e = daire(ix, iy, R*(1 if i == 0 else .78), R); b.boya(e, kar(K['goz'], (14, 18, 28), .55), doku=None); fir(b, daire(ix+.8, iy+3.4, R*(.70 if i == 0 else .54), R*.56), K['goz'], .95); b.C.drawPath(e, kalemle(skia.Paint(AntiAlias=True, Color=renk((18, 14, 20), .95)), 2.)); fir(b, daire(ix, iy, R*(.44 if i == 0 else .35), R*.44), (8, 6, 10))
            si(egri([(gx-gw, gy-16*o), (gx+gw, gy-16*o), (gx+gw, gy-3.4*o), (gx, gy-6.6*o*gz), (gx-gw, gy-1.6*o)]), (44, 20, 18), .62, 2.4); fir(b, daire(ix+(-3.4 if isik < 0 else 3.2), iy-3.6, 2.7*L**.5), (255, 252, 240)); b.restore()
            cz(b, [(gx-gw-5-2*kad, gy+5-3*kad)]+ust[1:4]+[(gx+gw+2, gy+4)], (5.4 if i == 0 else 4.6)*L, (24, 11, 13), 1.); cz(b, [(gx-gw*.75, gy+6.2)]+[(q[0], q[1]+.8) for q in alt_[1:3]][::-1]+[(gx+gw*.95, gy+4)], 1.9*L, T0, .75)
            cz(b, [(gx-gw*1.0, gy-4*o-4), (gx-gw*.4, gy-13*o*gz-3.5), (gx+gw*.3, gy-15*o*gz-3.5), (gx+gw*.95, gy-6*o*gz-3)], 2.2*L, T0, .85)
            if kad: [cz(b, [(gx-gw*(.95-.22*j), gy-1-5.*j*o), (gx-gw*(1.12-.2*j)-3, gy-8-6.*j*o)], 2.4, (24, 11, 13), .9) for j in range(0)]
        else: si(egri([(gx-gw*.9, gy-9), (gx, gy-14), (gx+gw*.9, gy-8), (gx, gy+3)]), T2, .8, 4); cz(b, [(gx-gw-3, gy+2), (gx-gw*.35, gy+8), (gx+gw*.4, gy+8), (gx+gw+1, gy+1)], 4.6*L, (28, 13, 14), 1.); cz(b, [(gx-gw*.9, gy-7), (gx, gy-12), (gx+gw*.9, gy-7)], 1.8*L, T0, .5)
        if zy+yas > .25: cz(b, [(gx-gw*.72, gy+13), (gx-gw*.05, gy+18), (gx+gw*.65, gy+14)], 2.*L, T0, .30+.30*min(1, zy+yas)); si(egri([(gx-gw*.7, gy+9), (gx, gy+13), (gx+gw*.6, gy+9), (gx, gy+16)]), T0, .20*min(1.4, zy+yas), 2.5)
    # kaşlar
    ky, ct = -11*kas, 12*cat; hz = K.get('huz', 0.)*(1-min(1, 1.3*cat))*(1-min(1, max(0, gul)))
    for j, (P, w) in enumerate((([(-44, -28+ky*.4+2*hz), (-24, -43+ky+2*hz), (4, -48+ky+ct*.4-2*hz), (29+d*.8, -41+ky*.6+ct-5*hz)], 10.), ([(47+d*1.1, -41+ky*.6+ct-5*hz), (61+d*1.2, -49+ky+ct*.3-1*hz), (79+d*1.1, -39+ky*.7+2*hz)], 8.4))): Q = ornek(P, 20); u = np.linspace(0, 1, 20) if j == 0 else np.linspace(1, 0, 20); p = serit(Q, w*kk*np.clip(np.clip(u/.62, 0, 1)**.8, .06, 1)*np.clip((1-u)/.10+.35, 0, 1)); fir(b, p, kar(S0, S1, .30), .95); (fir(b, demet(P, [(q[0]+4, q[1]-3*kk) for q in P], 12, rg(tohum, 40+j), .01, (.7, 1.2), .4, (1., 1.6)), S2, .55) if z > .5 and j == 0 else None)
    if cat > .2: cz(b, [(35+d, -40), (38+d, -52), (36+d, -66)], 2.6*L, T0, .8*cat); cz(b, [(44+d, -42), (46+d, -52), (45+d, -62)], 2.*L, T0, .6*cat)
    ya = max(yas, yas_, .7*max(0, kas))
    if ya > .15: [cz(b, [(-24, -84-13*i+ky*.6-al*.3), (10, -92-13*i+ky*.6-al*.3), (54, -86-13*i+ky*.6-al*.3)], 2.*L, T0, .40*ya) for i in range(3 if yas else 2)]
    # burun: tek çizgi
    cz(b, [(49+d, -36), (47+d*1.1, -22), (51.5+d*1.2+bk_, -4), (tp[0]-3.5, tp[1]-13)], 1.7*L, kar(KN, T1, .30), .8); cz(b, [(50+d*1.2+bk_, -8), (tp[0]-1, tp[1]-9), (tp[0]+2, tp[1]+1), (tp[0]-6, tp[1]+11), (tp[0]-18, tp[1]+13)], 2.5*L, kar(KN, T0, .45), .92); cz(b, [(tp[0]-31, tp[1]-3), (tp[0]-37, tp[1]+6), (tp[0]-31, tp[1]+14), (tp[0]-21, tp[1]+12)], 3.*L, KN, .9); fir(b, egri([(tp[0]-24, tp[1]+10), (tp[0]-15, tp[1]+8), (tp[0]-12, tp[1]+12), (tp[0]-21, tp[1]+14)]), (40, 16, 14), .85)
    if zy+yas > .3 and K['sakal'] in ('yok', 'kirli'): cz(b, [(24+d, 40), (12, 54), (6, 72)], 2.2*L, T0, .35+.35*min(1, yas+zy*.4))
    # ağız
    ax, ay = 38+d*1.1, 68+3*ag+cu*.4; gg = (9 if gul > 0 else 5)*gul; D = K['dudak']; gw = 21+1.5*gul-3*kad
    if ag > .06:
        q = egri([(ax-gw, ay-gg*.8, 's'), (ax-6, ay-5), (ax+4, ay-3.5), (ax+gw*.85, ay-gg*.6, 's'), (ax+10, ay+10+22*ag), (ax-8, ay+10+22*ag)]); b.boya(q, (52, 16, 16), doku=None); b.save(); b.kirp(q); fir(b, egri([(ax-16, ay-8), (ax+16, ay-8), (ax+14, ay-1+2*ag), (ax-14, ay-1+2*ag)]), (236, 224, 202)); si(egri([(ax-12, ay+10+16*ag), (ax, ay+5+16*ag), (ax+12, ay+10+16*ag), (ax, ay+22+24*ag)]), (172, 70, 62), .95, 2.5); b.restore(); cz(b, [(ax-gw-3, ay-gg), (ax-6, ay-6), (ax+4, ay-4.5), (ax+gw*.85+3, ay-gg*.8)], 3.6*L, (66, 22, 20)); cz(b, [(ax-13, ay+10+17*ag), (ax, ay+13+23*ag), (ax+12, ay+10+17*ag)], 4.4*L, D, .95)
    else:
        fir(b, egri([(ax-gw+1, ay-gg*.8, 's'), (ax-8, ay-4.6-1.4*kad), (ax+2, ay-2.8), (ax+9, ay-4.6-1.4*kad), (ax+gw*.88, ay-gg*.6, 's'), (ax+8, ay+1.5), (ax-8, ay+1.8)]), kar(D, T0, .25), .85); fir(b, egri([(ax-gw*.7, ay+1.5, 's'), (ax, ay+2.5), (ax+gw*.66, ay+1.2, 's'), (ax+8, ay+8+2*kad), (ax-8, ay+8.6+2*kad)]), kar(D, T2, .30), .80); si(egri([(ax-7, ay+4), (ax+6, ay+3.5), (ax+3, ay+6.4), (ax-4, ay+6.6)]), T3, .55, 1.4)
        cz(b, [(ax-gw-3, ay-gg+1), (ax-9, ay+1.4), (ax+2, ay+2.4), (ax+10, ay+1.2), (ax+gw*.88+3, ay-gg*.8+1)], 3.6*L, (66, 22, 20), 1.); cz(b, [(ax-10, ay+14), (ax+1, ay+16.5), (ax+11, ay+13.5)], 2.*L, T0, .45)
    sakal(b, K, tohum, d, c_, ax, ay, L)
    # dış çizgi
    cz(b, [(74+d*.4, -112), (83.5+d*.5, -76), (79.5+d*.5, -44), (85.5+d*.5, -13), (84.5+d*.5, 14), (74.5+d*.4+en*.4, 50+c_*.25), (59+en*.3, 88+c_*.7), (37, 113+c_), (14, 119.5+c_), (-12, 110.5+c_*.8), (-44-en, 84+c_*.4), (-67-en, 47), (-75, 18)], 3.4*L, KN) if K['sakal'] not in ('top', 'uzun') else cz(b, [(74+d*.4, -112), (83.5+d*.5, -76), (79.5+d*.5, -44), (85.5+d*.5, -13), (84.5+d*.5, 14), (81+d*.4, 26)], 3.2*L, KN)
    sac_on(b, K, tohum)
    if kc and golge > .3 and isik > 0: b.save(); b.kirp(E((-130, -200), (-40, -200), (-60, 0), (-40, 150), (-140, 160))); b.restore()
    b.restore()
# ---- saç
def _dizi(n): return [(i+.5)/n for i in range(n)]
def _m(A, B, u): return [(p[0]+(q[0]-p[0])*u, p[1]+(q[1]-p[1])*u) for p, q in zip(A, B)]
def sac_arka(b, K, tohum):
    S = K['sac']; st = K['stil']; S0, S1, S2, S3 = S; al = K.get('al', 0)+AL0; c = kar(S0, S1, .30)
    if st in ('seyrek', 'kisa', 'dagin', 'car', 'acik'):
        v = {'seyrek': 0, 'kisa': 4, 'dagin': 8, 'car': -4, 'acik': -3}[st]; b.boya(egri([(66, -132-al), (30, -172-al-v), (-22, -178-al-v), (-74, -154-al*.5-v), (-105-v, -104), (-112-v, -52), (-104-v, -4), (-88, 34), (-70, 40), (-60, -30), (-20, -120)]), c, doku=None, h=9, kab=36, yum=True)
    elif st == 'uzun':
        b.boya(egri([(70, -128-al), (34, -174-al), (-20, -182-al), (-78, -160-al), (-114, -104-al*.5), (-122, -40), (-124, 20), (-126, 70), (-104, 104), (-78, 96), (-64, 50), (-40, -60)]), c, doku=None, h=9, kab=36, yum=True); b.boya(egri([(62, -130-al), (88, -96-al*.6), (92, -40), (95, 10), (100, 52), (88, 72), (76, 50), (70, 0)]), kar(S0, S1, .1), doku=None, h=5, kab=20, yum=True)
        for u in _dizi(6): tutam(b, _m([(-84, -140-al), (-122, -50), (-118, 30), (-142, 82)], [(-58, -130-al), (-82, -30), (-70, 40), (-86, 116)], u), 27, S, tohum+int(u*50), n=3)
        for u in _dizi(3): tutam(b, _m([(84, -100-al*.6), (94, -30), (94, 16), (110, 54)], [(72, -100-al*.6), (78, -20), (77, 24), (82, 70)], u), 16, S, tohum+70+int(u*50), n=2)
    elif st == 'topuz':
        b.boya(egri([(66, -130-al), (30, -172-al), (-24, -178-al), (-78, -154-al*.8), (-108, -96-al*.4), (-110, -36), (-92, 16), (-66, 26), (-50, -40), (-20, -120)]), c, doku=None, h=9, kab=36, yum=True); b.boya(daire(-116, 4, 40, 44), c, doku=None, h=10, kab=30, yum=True)
        for i in range(5): f = -2.4+i*1.0; tutam(b, [(-116+36*math.cos(f), 4+40*math.sin(f)), (-116+24*math.cos(f+.9), 4+26*math.sin(f+.9)), (-116+8*math.cos(f+2), 4+10*math.sin(f+2))], 20, S, tohum+i, n=2)
def sac_on(b, K, tohum):
    S = K['sac']; st = K['stil']; S0, S1, S2, S3 = S; al = K.get('al', 0)+AL0; al_ = al*.8
    AL = lambda P, u=0: [(q[0], q[1]-al_) if q[1] < -90 else q for q in P]
    if st in ('seyrek', 'genc'):                                                           # yandan ayrık ince saç
        for u in _dizi(7): tutam(b, AL(_m([(-40, -170), (-88, -150), (-116, -84), (-104, -4)], [(-36, -146), (-58, -128), (-80, -80), (-80, -26)], u)), 19, S, tohum+int(u*70), n=3, koyu=.25)
        for u in _dizi(8): tutam(b, AL(_m([(-42, -168), (0, -188), (54, -172), (86, -84)], [(-34, -140), (0, -150), (32, -146), (58, -130)], u)), 17-3*u, S, tohum+20+int(u*70), n=3, koyu=.2)
        for P, w in (([(-30, -146), (14, -150), (50, -138), (68, -118)], 6), ([(-34, -146), (-56, -122), (-72, -90), (-78, -58)], 6)): tutam(b, AL(P), w, S, tohum+9, n=1)
        b.altin(ince(AL([(-38, -166), (2, -182), (50, -168), (80, -112)]), 2.4), a=.7, dolu=True, h=.2); b.altin(ince(AL([(-42, -160), (-86, -138), (-108, -80), (-100, -20)]), 2.2), a=.6, dolu=True, h=.2)
    elif st == 'uzun':
        for u in _dizi(7): tutam(b, AL(_m([(-34, -176), (-92, -150), (-122, -60), (-118, 30)], [(-28, -146), (-62, -122), (-80, -60), (-82, 20)], u)), 22, S, tohum+int(u*70), n=3)
        for u in _dizi(7): tutam(b, AL(_m([(-36, -176), (10, -194), (64, -172), (94, -70)], [(-26, -146), (12, -154), (44, -146), (66, -122)], u)), 20-3*u, S, tohum+20+int(u*70), n=3)
        b.altin(ince(AL([(-32, -170), (10, -188), (64, -166), (92, -100)]), 2.4), a=.6, dolu=True, h=.2); b.altin(ince(AL([(-38, -168), (-92, -140), (-116, -50), (-114, 24)]), 2.4), a=.6, dolu=True, h=.2)
    elif st in ('kisa', 'dagin'):
        r = rg(tohum, 19); D = 1.6 if st == 'dagin' else .8
        for u in _dizi(6): tutam(b, AL(_m([(-46, -166), (-96, -138), (-114, -70), (-100, 6)], [(-50, -132), (-68, -112), (-78, -70), (-79, -22)], u)), 21, S, tohum+int(u*70), n=3)
        SC = ornek([(-74, -84), (-58, -116), (-28, -134), (10, -140), (46, -132), (72, -112), (84, -84)], 40); TP = ornek([(-62, -158), (-30, -176), (0, -184), (22, -184)], 40); UT = ornek([(-60, -150), (-20, -184), (30, -188), (72, -160), (94, -110)], 40)
        for kat_, (n, U_) in enumerate(((9, UT*.6+SC*.4), (10, UT*.25+SC*.75), (10, SC))):
            for i in range(n)[::-1]: u = (i+.5)/n; A_ = TP[int(39*u)]+[r.uniform(-4, 4), 6*kat_]; B_ = U_[int(39*u)]+[r.uniform(-7, 7)*D, r.uniform(-6, 8)*D]; k_ = (B_-A_); nn = np.array([k_[1], -k_[0]]); s_ = 1 if u > .25 else -1; tutam(b, AL([tuple(A_), tuple(A_+k_*.36+nn*.20*s_), tuple(A_+k_*.74+nn*.17*s_), tuple(B_+k_*.04)]), 19 if kat_ else 21, S, tohum+100+kat_*20+i, n=3, koyu=.2)
        b.altin(ince(AL([(-60, -160), (-10, -186), (44, -176), (82, -130)]), 2.4), a=.55, dolu=True, h=.2)
    elif st == 'topuz':
        for u in _dizi(8): tutam(b, AL(_m([(10, -180), (-56, -178), (-112, -100), (-104, 10)], [(16, -146), (-40, -130), (-76, -66), (-82, 8)], u)), 20, S, tohum+int(u*70), n=3)
        for u in _dizi(5): tutam(b, AL(_m([(8, -180), (50, -174), (84, -136), (88, -70)], [(18, -146), (46, -138), (72, -112), (79, -62)], u)), 17, S, tohum+30+int(u*70), n=2)
        b.altin(ince(AL([(10, -174), (-54, -170), (-104, -98), (-100, 0)]), 2.4), a=.7, dolu=True, h=.2)
    elif st == 'car':                                                                     # öne taranmış, şakakta kıvrık
        for u in _dizi(6): tutam(b, AL(_m([(-60, -160), (-104, -120), (-114, -60), (-92, 0)], [(-46, -140), (-66, -112), (-78, -70), (-70, -34)], u)), 20, S, tohum+int(u*70), n=3)
        for u in _dizi(7): tutam(b, AL(_m([(-56, -170), (-6, -186), (52, -170), (84, -102)], [(-44, -140), (0, -152), (32, -150), (58, -134)], u)), 16, S, tohum+20+int(u*70), n=2)
        tutam(b, [(-80, -50), (-84, -16), (-74, 20), (-58, 44)], 20, S, tohum+5, n=3); tutam(b, [(-74, -54), (-74, -20), (-64, 14), (-48, 32)], 14, S, tohum+6, n=2)
    elif st == 'acik':                                                                    # tepesi açılmış
        for u in _dizi(7): tutam(b, AL(_m([(-62, -168), (-108, -120), (-118, -60), (-102, 10)], [(-60, -138), (-74, -112), (-82, -70), (-80, -24)], u)), 20, S, tohum+int(u*70), n=3)
        for u in _dizi(6): tutam(b, AL(_m([(-62, -170), (-20, -188), (38, -178), (82, -112)], [(-56, -140), (-20, -152), (18, -152), (46, -140)], u)), 14, S, tohum+20+int(u*70), a=.9, n=2, koyu=.1)
        tutam(b, [(-80, -44), (-84, -12), (-76, 20), (-66, 44)], 15, S, tohum+5, n=2)
def sakal(b, K, tohum, d, c, ax, ay, L):
    S = K['sac']; S0, S1, S2, S3 = S; sk = K['sakal']; bi = K.get('biyik'); r = rg(tohum, 23); si = b.sis
    if K.get('favori'):                                                                    # şakaktan çeneye inen favori
        for v in _dizi(7): tutam(b, _m([(-80, -26), (-88, 14), (-80, 58), (-50, 92+c*.5)], [(-64, -10), (-62, 22), (-52, 56), (-30, 74+c*.4)], v), 17, S, tohum+400+int(v*60), n=2, dip=.4)
    if sk == 'kirli':
        A = egri([(-79, -6), (-74, 30), (-62, 62), (-36, 92+c*.4), (-8, 112+c*.8), (16, 121+c), (40, 113+c), (57, 88+c*.7), (67+d*.4, 50), (60+d*.4, 52), (52, 74), (30, 88+c*.5), (6, 84+c*.4), (-26, 66), (-52, 36), (-66, 0)]); si(A, kar(S0, S1, .4), .50, 6)
        fir(b, demet([(-70, 6), (-58, 42), (-30, 74), (4, 92+c*.5), (34, 95+c*.7), (54, 78+c*.4)], [(-76, 26), (-62, 64), (-32, 96+c*.4), (6, 118+c), (40, 113+c), (62, 74+c*.4)], 90, rg(tohum, 60), .015, (.2, .55), 1., (1.3, 2.1)), S0, .60); fir(b, demet([(-70, 6), (-58, 42), (-30, 74), (4, 92+c*.5), (34, 95+c*.7), (54, 78+c*.4)], [(-76, 26), (-62, 64), (-32, 96+c*.4), (6, 118+c), (40, 113+c), (62, 74+c*.4)], 60, rg(tohum, 61), .015, (.2, .6), 1., (1., 1.6)), S2, .55)
        for A_, B_ in (([(ax+2, ay-19), (ax-2, ay-9)], [(ax-26, ay-4), (ax-23, ay+4)]), ([(ax+6, ay-18), (ax+8, ay-9)], [(ax+24, ay-6), (ax+22, ay+2)])): fir(b, demet(A_, B_, 15, rg(tohum, 62), .03, (.5, 1.), 1., (1.3, 2.2), yay=.06 if B_[0][0] < ax else -.06), S0, .75); fir(b, demet(A_, B_, 9, rg(tohum, 63), .03, (.5, 1.), 1., (1., 1.6), yay=.06 if B_[0][0] < ax else -.06), S2, .7)
    if sk in ('top', 'uzun'):
        q = 34 if sk == 'top' else 78; w = 1. if sk == 'top' else .92; fir(b, egri([(-80, -12), (-84, 26), (-78, 66), (-56, 104+q*.4), (-22, 122+q*.8), (14, 128+q), (44, 118+q*.8), (66, 92+q*.35), (72+d*.4, 60), (72+d*.4, 44), (62, 62), (48, 68), (36, 68), (12, 72), (-16, 70), (-44, 52), (-66, 16)]), kar(S0, S1, .30))
        UK = [(-78, -16), (-66, 14), (-46, 42), (-20, 60), (10, 64), (40, 60), (62, 52), (72, 34)]; AK = [(-84, 40), (-74, 74), (-48, 104), (-14, 116), (14, 120), (44, 112), (64, 92), (72, 66)]
        kok = ornek([(q_[0], q_[1]+14) for q_ in UK], 40); uc_ = ornek([(-82, 66), (-64, 100+q*.4), (-30, 118+q*.8), (12, 126+q), (44, 118+q*.8), (66, 92+q*.3)], 40)
        for u in _dizi(11): k0, k1 = kok[int(u*39)], uc_[int(u*39)]; tutam(b, [tuple(k0), tuple(k0*.6+k1*.4+[-7+10*u, 0]), tuple(k1)], 24, S, tohum+200+int(u*70), n=3, dip=.40)
        for i, (c_1, w_, n_, a_) in enumerate(((kar(S0, S1, .3), 3.2, 120, .95), (S1, 2.4, 60, .8), (S2, 1.8, 36, .75), (S3, 1.1, 10, .6))): fir(b, demet(UK, AK, n_, rg(tohum, 300+i), .02, (.35, .95), 2., (w_*.7, w_*1.2)), c_1, a_)
        fir(b, egri([(ax-14, ay+4, 's'), (ax, ay+5), (ax+13, ay+3, 's'), (ax, ay+11)]), kar(K['dudak'], (30, 10, 10), .1), .95); bi = bi or 'dolu'
    if bi:
        n, g, u_, w = {'dolu': (4, 32, 14, 12), 'pala': (4, 44, 8, 13), 'ince': (3, 33, 11, 6), 'car': (3, 34, -6, 9)}[bi]
        gu = max(0, K.get('_gul', 0)); g += 4*gu                                                   # gülünce bıyığın ucu yukarı kalkar, yakın yan daha çok
        for v in _dizi(n):
            tutam(b, [(ax+2, ay-17+6*v), (ax-10, ay-12+7*v), (ax-g*.75, ay-3+u_*.5+4*v-9*gu), (ax-g, ay-2+u_*(.7+.5*v)-20*gu)], w, S, tohum+250+int(v*40), n=2); tutam(b, [(ax+4, ay-17+6*v), (ax+13, ay-12+7*v), (ax+g*.62, ay-4+u_*.5+4*v-4*gu), (ax+g*.84, ay-3+u_*(.7+.5*v)-9*gu)], w*.9, S, tohum+270+int(v*40), n=2)
__all__ = [n for n in globals() if not n.startswith('__')]
