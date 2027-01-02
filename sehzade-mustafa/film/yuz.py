"""Yüz: ince fırçayla, üç çeyrek duruş. Ten bir kat boya, biçim birkaç yumuşak yıkama, gerisi çizgi. Sakal ve kaş tel tel.
Baş birimi: çene–tepe yaklaşık 270. Yüz sağa bakar; yon=-1 sola çevirir."""
from murekkep import *
R_ = rgb
def _k(ten, golge, sac, goz='3b2a1c', dudak='b4584c', **g): return dict(ten=R_(ten), golge=R_(golge), sac=R_(sac[0]), tel=R_(sac[1]), goz=R_(goz), dudak=R_(dudak), **g)
# Mustafa'nın üstü: her gün firuze; beyaz yalnız çocukken ve son sabah. film.tek planın adını KIYAFET'e yazar.
AK_PLAN = {'kanca5', 'giydi', 'hediye', 'yuru', 'yahya', 'agac', 'veda', 'cadirlar', 'koridor', 'beklet', 'sonperde', 'sonyuru'}; KIYAFET = ['']
def beyaz(): return KIYAFET[0] in AK_PLAN
# ---- gece ışığı: bir mumun yeri sahne biriminde verilir; kişi ve yüz kendi yarısını karanlığa bırakır. film.tek her planda sıfırlar.
ISIK = [None]; MODU = skia.BlendMode.kModulate; ATOP = skia.BlendMode.kSrcATop
def isikver(b, x, y, r, g=.80, c=rgb('2c2350'), sicak=rgb('ffe2b4')): ISIK[0] = dict(x=x, y=y, r=r, g=g, c=c, s=sicak, M=b.C.getTotalMatrix())
def isikkes(): ISIK[0] = None
def _isikyeri(b):
    """Mumun, o an çizilen şeyin kendi birimindeki yeri."""
    z = ISIK[0]; q = z['M'].mapXY(z['x'], z['y']); t = skia.Matrix(); b.C.getTotalMatrix().invert(t); q = t.mapXY(q.x(), q.y()); return q.x(), q.y()
def _ikili(b, pc, pa, p=None):
    """Aynı ışığı boyaya ve altına uygular."""
    b.C.drawPath(p or tum(), pc); b.A.drawPath(p or tum(), pa)
def _gri(v): return skia.ColorSetRGB(int(255*v), int(255*v), int(255*v))
def yan_golge(b, sg, x0=230., x1=-230., k=.72):
    """Gövdenin mumdan uzak yanı koyulur (kişinin kendi biriminde, yalnız kişinin üstünde)."""
    z = ISIK[0]; P = [(x0*sg, 0), (x1*sg, 0)]; u = z['g']*k; _ikili(b, skia.Paint(Shader=skia.GradientShader.MakeLinear(P, [renk(AK), renk(AK), renk(kar(AK, z['c'], u*.7)), renk(kar(AK, z['c'], u))], [0, .30, .62, 1]), BlendMode=MODU), skia.Paint(Shader=skia.GradientShader.MakeLinear(P, [_gri(1), _gri(1), _gri(1-.5*u), _gri(1-.75*u)], [0, .30, .62, 1]), BlendMode=MODU))
def uzak_golge(b):
    """Mumdan uzaklaştıkça sönen ışık (sahne biriminde)."""
    z = ISIK[0]; [q.save() for q in b.k]; [q.setMatrix(z['M']) for q in b.k]; G = lambda R: skia.GradientShader.MakeRadial((z['x'], z['y']), z['r'], R, [0, .30, .68, 1]); _ikili(b, skia.Paint(Shader=G([renk(z['s']), renk(kar(AK, z['s'], .8)), renk(kar(AK, z['c'], .50*z['g'])), renk(kar(AK, z['c'], .88*z['g']))]), BlendMode=MODU), skia.Paint(Shader=G([_gri(1), _gri(.96), _gri(.55), _gri(.22)]), BlendMode=MODU)); [q.restore() for q in b.k]
def isikta(b, ciz):
    """Nesneyi (kâğıt, el, eşya) mumun ışığında çizer; ışık verilmemişse olduğu gibi."""
    if not ISIK[0]: ciz(); return
    [q.saveLayer(None, None) for q in b.k]; ciz(); uzak_golge(b); b.restore()
def kenar_isigi(b, p, sg=0, w=15., a=.6, blur=3.):
    """Siluetin kenarında ışık çizgisi. sg: ışığın yanı (0: iki yan)."""
    z = ISIK[0]; c = lambda v: renk(kar(AK, z['s'], .9), v); R = [c(a), c(0), c(0), c(a)] if not sg else [c(0), c(0), c(a*.5), c(a)]; x = 240 if sg >= 0 else -240; q = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-x, 0), (x, 0)], R, [0, .34, .66, 1]), BlendMode=ATOP, MaskFilter=bul(blur)); b.C.drawPath(p, kalemle(q, w))
KISI = {
 # baba: solgun, ince, kartal burunlu (Bragadin 1526)
 'baba':  _k('f6dcc0', 'cf9a78', ('3a2c22', '1e1612'), '4a3c2a', 'a8564a', sakal='kisa', burun=14, en=-9, cu=8, kk=.95, zayif=.35, serpus='hunkar', renk=LAL),
 'babay': _k('efd3b8', 'c28d70', ('b9b2a8', '6d665e'), '4a3c2a', '9a564c', sakal='uzun', burun=15, en=-12, cu=10, kk=1.0, yas=1., zayif=.9, serpus='hunkar', renk=NAR),
 'mus':   _k('f5d6b4', 'cf9468', ('2a1c14', '150e0b'), '3a2617', 'b05a48', sakal='kisa', burun=9, en=-3, cu=3, kk=1.05, serpus='ak', renk=AK),
 'musg':  _k('f6d9ba', 'd29c74', ('2a1c14', '150e0b'), '3a2617', 'b8604e', sakal='yok', biyik=.5, burun=8, en=-4, cu=-2, kk=.95, serpus='ak', renk=AK),
 'musc':  _k('f8dcc0', 'dba07c', ('2a1c14', '150e0b'), '3a2617', 'c46a58', sakal='yok', burun=-11, en=12, cu=-27, kk=.36, gz=1.13, ge=14, yuv=.46, cocuk=1., serpus='akc', renk=AK),
 'ibr':   _k('efcba4', 'bf8258', ('231612', '0f0a09'), '2e2016', 'a85446', sakal='kisa', burun=2, en=4, cu=-2, kk=1.2, serpus='kavuk', renk=LACIVERT),
 'rus':   _k('e9c19a', 'b0764e', ('3a2a20', '1a110d'), '2e2016', '96483c', sakal='uzun', burun=-2, en=16, cu=6, kk=1.5, serpus='kavuk', renk=ZUMRUT, yas=.5),
 'anne':  _k('f7dcc2', 'd69e7c', ('2a1a12', '150d0a'), '4c5a3c', 'b85648', kadin=1., burun=-4, en=0, cu=-6, kk=.7, gz=1.12, serpus='ortu', renk=MOR),
 'annei': _k('f0d2b6', 'c4906e', ('8e857b', '5a524a'), '4c5a3c', 'a0584c', kadin=1., burun=-2, en=-4, cu=0, kk=.6, gz=1.0, yas=.7, serpus='ortu', renk=MOR),
 'anney': _k('e9cbb0', 'b88868', ('d0c8bc', '8c847a'), '4c5a3c', '96584e', kadin=1., burun=2, en=-8, cu=6, kk=.55, gz=.88, yas=1.3, zayif=.7, serpus='ortu', renk=KULRENGI),
 'hur':   _k('f8dfc8', 'd8a284', ('5a3420', '2e1a10'), '4a5a4a', 'b85648', kadin=1., burun=1, en=6, cu=-4, kk=.75, gz=1.08, serpus='ortu', renk=SAFRAN, hotoz=1.),
 'yahya': _k('ecc59c', 'b67c52', ('4a3020', '24160f'), '2e2016', 'a05040', sakal='kisa', burun=3, en=3, cu=3, kk=1.2, serpus='bork', renk=R_('8a5a3a')),
 'asker': _k('ebc49c', 'b47a50', ('3a2618', '1e130d'), '2e2016', 'a05040', sakal='yok', biyik=1., burun=0, en=6, cu=2, kk=1.25, serpus='bork', renk=R_('6d7f8f')),
 'kapici': _k('e9c19a', 'b0764e', ('6e655c', '3c352e'), '2e2016', '96483c', sakal='uzun', burun=1, en=6, cu=6, kk=1.3, serpus='kavuk', renk=R_('a4763c'), yas=.6),
 'cih':   _k('f4d9c0', 'cc9a7c', ('3a2c22', '1e1612'), '4a3c2a', 'a8564a', sakal='yok', biyik=.35, burun=6, en=-10, cu=-4, kk=.9, gz=1.1, zayif=.7, serpus='kavukc', renk=GOK),
}
def killer(b, KOK, UC, n, r, w, c, a=1., yay=0., dag=.02, boy=(.7, 1.05)):
    """Kök eğrisinden uç eğrisine n kıl; her biri tek fırça teli."""
    A, B = ornek(KOK, 48), ornek(UC, 48); L = []
    for i in range(n):
        u = min(.999, max(0, (i+r.uniform(0, 1))/n)); j = u*47; p = A[int(j)]*(1-j % 1)+A[min(47, int(j)+1)]*(j % 1); v = min(.999, max(0, u+r.normal(0, dag)))*47; e = B[int(v)]*(1-v % 1)+B[min(47, int(v)+1)]*(v % 1); d = (e-p)*r.uniform(*boy); q = max(1e-6, math.hypot(*d)); n_ = np.array([-d[1], d[0]])/q; v_ = np.linspace(0, 1, 9)[:, None]; g = r.normal(0, .03)
        Q = p+d*v_+n_*((yay+g)*q*4*v_*(1-v_)); L.append(serit(Q, np.linspace(r.uniform(w*.7, w*1.2), w*.12, 9)))
    b.hat(topla(L), c, a)
def bas(b, x, y, s=1., yon=1, a=0., k='mus', goz=1., bak=(0., 0.), kas=0., cat=0., agiz=0., gul=0., don=0., tohum=3, allik=.5, huz=0., yas_=0., serpus=True, terle=0.):
    """goz: kapak açıklığı 0-1.2 · bak: bakış (-1..1) · kas: kaş kalkar · cat: çatılır · gul: gülümseme (- üzgün) · huz: kaş içleri yukarı · don: 0 üç çeyrek, 1 daha yana."""
    K = dict(KISI[k]) if isinstance(k, str) else dict(k); yv = K.get('yuv', 0.); g = lambda n, v=0.: K.get(n, v); en, cu, bu, gz, kk, kad, coc = g('en'), g('cu'), g('burun'), g('gz', 1.), g('kk', 1.), g('kadin'), g('cocuk'); yas = max(g('yas'), yas_); zay = g('zayif'); ge = g('ge'); d = 8*don; ag = agiz; c_ = cu+15*ag
    T, G, MK = K['ten'], K['golge'], kar(MUREKKEP, K['golge'], .12); INC = kar(MUREKKEP, K['golge'], .45); b.save(); b.tasi(x, y); b.don(a); b.olc(s*yon, s); z = b.olcek()*b.S; L = min(2., max(.60, (.95/max(.05, z))**.6)); E = lambda *P: egri(P); H_ = lambda P, w, c=MK, a=1., **q: b.hat(firca(P, w*L, **q), c, a)
    if ISIK[0]: [q.saveLayer(None, None) for q in b.k]
    if serpus: _serpus_arka(b, K, L, tohum)
    _sac_arka(b, K, L, tohum)
    # kulak
    if g('serpus') not in ('ortu',):
        p = E((-86, -20), (-77, -33), (-66, -24), (-67, 6), (-74, 27), (-82, 24), (-90, 2)); b.boya(p, T); b.yika(E((-82, -14), (-74, -22), (-71, 2), (-78, 14)), G, .55, 3); H_([(-70, 28), (-83, 26), (-92, 2), (-88, -24), (-77, -35), (-67, -26)], 3.6); H_([(-83, -12), (-77, -24), (-72, -12), (-77, 6)], 2.2, INC)
    # yüz
    Y = egri([(6, -138), (-42, -126), (-70, -92), (-79, -40), (-76, 8), (-66-en, 48), (-45-en, 82+c_*.4), (-14, 108+c_*.8), (14, 118+c_), (36, 112+c_), (57+en*.3, 88+c_*.7), (73+d*.4+en*.4, 50+c_*.25), (84+d*.5, 14), (85+d*.5, -12), (79+d*.5, -42), (82+d*.5, -74), (76+d*.4, -106), (52, -130)])
    b.boya(Y, T); b.save(); b.kirp(Y); si = b.yika
    si(E((-96, -150), (-62, -140), (-66, -60), (-60, 20), (-44, 74), (-10, 110+c_), (-96, 130)), G, .55, 13); si(E((-38, -42), (-8, -46), (26+d, -38), (30+d, -12), (20+d, 2), (-12, 7), (-36, -4)), G, .42, 7); si(E((49+d, -40), (66+d, -44), (82+d, -34), (78+d, -4), (53+d, -4)), G, .40, 6)
    si(E((-52, 38), (-20, 32), (0, 50), (-4, 76), (-24, 90), (-46, 74)), G, .10+.45*zay+.15*yas, 9); si(E((26+d, 36), (48+d, 40), (66+d, 36), (58+d, 54), (32+d, 54)), G, .38, 5); si(E((20, 84+c_*.5), (38, 82+c_*.5), (54, 84+c_*.5), (38, 92+c_*.6)), G, .40, 4); si(E((-30, 102+c_*.6), (10, 110+c_), (46, 106+c_), (30, 126+c_), (-10, 124+c_)), G, .5, 7)
    al = R_('e58a72'); si(E((-36, 18), (-8, 10), (14, 24), (6, 42), (-26, 44)), al, allik*(.55+.35*max(kad, coc)), 11); si(E((62+d, 12), (80+d, 8), (77+d, 34), (62+d, 38)), al, allik*.45, 7); si(E((44+d+bu*.3, 12), (68+d+bu, 14), (66+d, 32), (46+d, 32)), al, allik*.35, 6)
    if g('serpus') not in (None, 'ortu') and serpus: si(E((-90, -150), (90, -150), (86, -86), (10, -96), (-82, -74)), G, .60, 9)      # serpuşun gölgesi
    b.restore()
    # gözler
    for i, (gx, gy, gw) in enumerate(((-4+d, -15+ge, 26*gz), (61+d*1.15, -17+ge, 15.5*gz**.6-.6*don))):
        o = max(0., goz); kp = 1-sm(o, .14, .34); M_ = lambda u, v: u+(v-u)*kp                                # ağır kapanan göz kapalı çizgiye kayarak varır
        us = [(gx-gw, M_(gy+4, gy+1.3)), (gx-gw*.55, M_(gy-(8.+6*yv)*o*gz, gy+7.2)), (gx+gw*.10, M_(gy-(12.+8*yv)*o*gz, gy+8.8)), (gx+gw*.68, M_(gy-(7.+6*yv)*o*gz, gy+6.2)), (gx+gw, M_(gy+3, gy+1.3))]; al_ = [(gx+gw*.35, M_(gy+(6.+4*yv)*min(o, 1.1)*gz, gy+9.3)), (gx-gw*.45, M_(gy+(6.4+4*yv)*min(o, 1.1)*gz, gy+9.3))]
        if o > .14:
            p = egri([(*us[0], 's')]+us[1:4]+[(*us[4], 's')]+al_); b.boya(p, kar(AK, T, .30)); b.save(); b.kirp(p); ix, iy = gx+bak[0]*gw*.42+2, gy-1.4+bak[1]*5; r = (10.5+2.6*yv)*gz**.8*(1 if i == 0 else .9); e = daire(ix, iy, r*(1 if i == 0 else .76), r); b.boya(e, K['goz'], ton=('r', ix, iy+r*.5, r*1.1, kar(K['goz'], SAFRAN, .35))); b.hat(daire(ix, iy, r*(.50 if i == 0 else .38), r*.50)); b.tel(e, MUREKKEP, 2.2); b.yika(egri([(gx-gw, gy-16*o), (gx+gw, gy-16*o), (gx+gw, gy-3*o), (gx, gy-6*o*gz), (gx-gw, gy-1.4*o)]), SEPYA, .5, 2.2); b.boya(daire(ix+3.0, iy-3.4, 2.7*L**.4), AK); b.restore()
            kuy = (7+7*kad)*(1-1.9*yv) if i == 0 else 0
            H_([(gx-gw-M_(kuy, 4), M_(gy+5-4*kad, gy+1))]+us[1:4]+[(gx+gw+M_(2, 1), M_(gy+4, gy+1))], M_((6.4 if i == 0 else 5.2)*(1-.85*yv), 5.4), MUREKKEP, uc=(M_(.10, .15), M_(.5, .05)), us=M_(.6, .75)); H_([(gx-gw*.8, M_(gy+6, gy+7))]+al_[::-1]+[(gx+gw*.95, M_(gy+4, gy+5))], 2.3, INC, 1-kp) if kp < 1 else None; H_([(gx-gw*.95, M_(gy-4*o-5, gy-8)), (gx-gw*.4, M_(gy-(13.5+6*yv)*o*gz-4, gy-11.5)), (gx+gw*.3, M_(gy-(15.5+8*yv)*o*gz-4, gy-11.6)), (gx+gw*.95, M_(gy-(7+5*yv)*o*gz-3, gy-7))], M_(2.4, 1.8), INC, M_(1-1.7*yv, 1))
        else: H_([(gx-gw-4, gy+1), (gx-gw*.35, gy+8), (gx+gw*.4, gy+8), (gx+gw+1, gy+1)], 5.4, MUREKKEP); H_([(gx-gw*.9, gy-8), (gx, gy-12), (gx+gw*.9, gy-7)], 1.8, INC)
        if yas > .2 or zay > .4: H_([(gx-gw*.75, gy+13), (gx-gw*.05, gy+18), (gx+gw*.65, gy+14)], 2.1, INC, min(1., .5+.5*yas)); (H_([(gx-gw-8, gy+2), (gx-gw-20, gy-2)], 1.8, INC, yas), H_([(gx-gw-8, gy+6), (gx-gw-19, gy+9)], 1.8, INC, yas)) if yas > .5 and i == 0 else None
    # kaşlar: uzun, ince, tel tel
    ky, ct = -12*kas-5*yv, 13*cat-6*yv; r = rg(tohum, 40)
    for j, (P, w) in enumerate((([(-46, -26+ky*.4+4*huz), (-24, -43+ky+2*huz), (4, -48+ky+ct*.4-3*huz), (29+d*.8, -41+ky*.6+ct-9*huz)], 9.), ([(47+d*1.1, -41+ky*.6+ct-9*huz), (61+d*1.2, -49+ky+ct*.3-2*huz), (80+d*1.1, -38+ky*.7+3*huz)], 7.6))):
        b.hat(firca(P, w*kk*L**.6, bas=(.05, .45, .9, 1., .7) if j == 0 else (.7, 1., .8, .4, .05)), K['sac'], .95)
        if z > .55: Q = ornek(P, 24); killer(b, Q[2:-1], Q[2:-1]+np.array([-5. if j == 0 else 5., -5.5*kk]), 16, r, 1.7, K['tel'], .8)
    if cat > .2: H_([(36+d, -40), (39+d, -52), (37+d, -64)], 2.6, INC, cat); H_([(45+d, -42), (46+d, -52), (45+d, -60)], 2.2, INC, cat*.8)
    if yas > .3 or kas > .4: [H_([(-22, -78-12*i+ky*.6), (12, -85-12*i+ky*.6), (52, -79-12*i+ky*.6)], 2., INC, min(1., .7*max(yas, kas))) for i in range(2)]
    # burun: tek vuruş; kartal kemeri bu ile
    tp = (64+bu*.9+d*1.5, 25+bu*.35); kb = min(1., max(0., (bu-5)/8)); q0, q1 = (55+d*1.2+bu*1.1, -4.), (tp[0]-1, tp[1]-11); H_([(48+d, -38), (48+d*1.1-2*kb, -24), (q0[0]+(51.5+d*1.1-q0[0])*kb, q0[1]-5*kb), ((q0[0]+q1[0])/2*(1-kb)+(57+d*1.2+bu*.9)*kb, (q0[1]+q1[1])/2*(1-kb)+5*kb), q1, (tp[0]+1, tp[1]-1), (tp[0]-6, tp[1]+9), (tp[0]-17, tp[1]+11)], 4.0, MK, bas=(.12, .35, .6, .85, 1., .8, .2)); H_([(tp[0]-29, tp[1]-4), (tp[0]-35, tp[1]+5), (tp[0]-29, tp[1]+13), (tp[0]-20, tp[1]+11)], 3.2, MK); b.hat(egri([(tp[0]-23, tp[1]+9), (tp[0]-15, tp[1]+7), (tp[0]-12, tp[1]+11), (tp[0]-20, tp[1]+13)]), INC)
    if yas+zay > .3: H_([(22+d, 38), (11, 52), (6, 70)], 2.4, INC, min(1., .4+.5*(yas+zay)))
    # ağız
    ax, ay = 37+d*1.1, 67+3*ag+cu*.4; gg = (9 if gul > 0 else 6)*gul; D = K['dudak']; gw = 20+1.5*gul-3*kad-6*coc
    if ag > .06: q = egri([(ax-gw, ay-gg*.8, 's'), (ax-6, ay-5), (ax+4, ay-3.5), (ax+gw*.85, ay-gg*.6, 's'), (ax+10, ay+9+22*ag), (ax-8, ay+9+22*ag)]); b.boya(q, R_('5a1e1a')); b.save(); b.kirp(q); b.boya(dik(ax-18, ay-10, ax+18, ay-1+2*ag), kar(AK, KUM, .4)); b.restore(); H_([(ax-gw-3, ay-gg), (ax-6, ay-6), (ax+4, ay-4.5), (ax+gw*.85+3, ay-gg*.8)], 3.8, MK); H_([(ax-13, ay+10+17*ag), (ax, ay+12+23*ag), (ax+12, ay+10+17*ag)], 4.6, D)
    else:
        b.boya(egri([(ax-gw+1, ay-gg*.8, 's'), (ax-8, ay-5-1.5*kad), (ax+2, ay-3), (ax+9, ay-5-1.5*kad), (ax+gw*.88, ay-gg*.6, 's'), (ax+9, ay+7.5+2*kad), (ax-8, ay+8+2*kad)]), D, .85); b.boya(egri([(ax-7, ay+4), (ax+6, ay+3.5), (ax+3, ay+6.2), (ax-4, ay+6.4)]), kar(D, AK, .5), .6); H_([(ax-gw-4, ay-gg+1), (ax-9, ay+1.4), (ax+2, ay+2.4), (ax+10, ay+1.2), (ax+gw*.88+3, ay-gg*.8+1)], 3.8, MK, uc=(.3, .3)); H_([(ax-10, ay+15), (ax+1, ay+17), (ax+11, ay+14.5)], 2., INC, .7)
    _sakal(b, K, tohum, d, c_, ax, ay, gg, L, z)
    if coc and g('serpus') not in ('ortu',):                                               # çocukta şakak saçı: kulağın önünde, sarığın altında
        p = E((-90, -120), (-52, -120), (-50, -84), (-58, -52), (-62, -22), (-68, -6), (-73, -26), (-84, -52)); b.boya(p, K['sac'], .94); killer(b, [(-84, -96), (-68, -98), (-54, -94)], [(-72, -14), (-66, 0), (-58, -30)], 14, rg(tohum, 41), 2.2*L, K['tel'], .9)
    # dış çizgi
    AL = [(76+d*.4, -104), (82.5+d*.5, -74), (79.5+d*.5, -43), (85.5+d*.5, -13), (84.5+d*.5, 14)]; CE = [(74+d*.4+en*.4, 50+c_*.25), (57.5+en*.3, 88+c_*.7), (37, 112+c_), (14, 118.5+c_), (-14, 108.5+c_*.8), (-45-en, 82+c_*.4), (-66-en, 48), (-75, 14)]
    H_(AL+CE if g('sakal') != 'uzun' else AL+CE[:1], 4.2, MK, n=44, uc=(.25, .15), us=.35)
    if serpus: b.save(); b.tasi(0, 0 if g('serpus') in ('ortu', 'bork') else 38 if not coc else 21); _serpus_on(b, K, L, z, tohum, d); b.restore()
    if ISIK[0]: _yuzgolge(b, c_, d); b.restore()
    b.restore()
def _yuzgolge(b, c_, d):
    """Mum yüzün bir yanında: ışığın sınırı kaştan elmacığa, ağız kenarından çeneye iner."""
    z = ISIK[0]; lx, ly = _isikyeri(b); u = max(0., min(1., (lx+60)/120)); k = z['g']; X = lambda on, ar: on*u+ar*(1-u); sg = 1 if u > .5 else -1
    P = [(X(16, 34), -420), (X(4, 40), -300), (X(20, 30), -190), (X(8, 24), -118), (X(-16, 30), -74), (X(-43, 41+d), -42), (X(-50, 47+d), -16), (X(-37, 42+d), 10), (X(-15, 24), 32), (X(3, 30), 54), (X(-1, 18), 80), (X(9, 9), 122+c_), (X(-6, 20), 240)]; p = egri([(*P[0], 's')]+P[1:-1]+[(*P[-1], 's'), (-330*sg, 260, 's'), (-330*sg, -430, 's')]); m = lambda a_: renk(kar(AK, z['c'], a_))
    _ikili(b, skia.Paint(AntiAlias=True, Color=m(.86*k), BlendMode=MODU, MaskFilter=bul(6.)), skia.Paint(AntiAlias=True, Color=_gri(1-.72*k), BlendMode=MODU, MaskFilter=bul(6.)), p)
    b.C.drawPath(egri([(X(16, 34)+60*sg, -420), (X(20, 30)+34*sg, -190), (X(-16, 30)+22*sg, -74), (X(-44, 44)+16*sg, -14), (X(-10, 26)+18*sg, 40), (X(9, 9)+14*sg, 130+c_), (-60*sg, 200), (-330*sg, 200), (-330*sg, -430)]), skia.Paint(AntiAlias=True, Color=m(.26*k), BlendMode=MODU, MaskFilter=bul(15.)))
    b.C.drawPath(firca([(76+d*.4, -104), (82+d*.5, -74), (79+d*.5, -43), (85+d*.5, -13), (84+d*.5, 14), (73+d*.4, 50), (57, 88+c_*.7), (37, 110+c_)] if sg > 0 else [(-64, -100), (-79, -40), (-86, -6), (-78, 28), (-66, 52), (-46, 86+c_*.4), (-14, 110+c_)], 8.5, uc=(.1, .1)), skia.Paint(AntiAlias=True, Color=renk(z['s'], .62*min(1, abs(lx)/160)), BlendMode=ATOP, MaskFilter=bul(2.)))
def _sakal(b, K, tohum, d, c_, ax, ay, gg, L, z):
    sk = K.get('sakal', 'yok'); S, N_ = K['sac'], K['tel']; en = K.get('en', 0); r = rg(tohum, 77); by = K.get('biyik', 1. if sk in ('kisa', 'uzun') else 0.); nk = 1 if z > .5 else .55
    if sk == 'kisa':
        p = egri([(-76, 6), (-66, 10), (-58, 40), (-34, 64), (-6, 74), (10, 72), (ax-26, ay+9), (ax-10, ay+14), (ax+2, ay+15), (ax+14, ay+13), (ax+24, ay+4), (72+d*.4+en*.4, 46), (77+d*.5, 40), (62+en*.3, 92+c_*.8), (40, 122+c_), (14, 131+c_), (-16, 120+c_*.9), (-50-en, 90+c_*.5), (-70-en, 50)]); b.boya(p, S, .80); b.yika(p, S, .35, 5)
        killer(b, [(-74, 8), (-62, 44), (-36, 68), (0, 78), (ax, ay+17), (ax+22, ay+10), (74+d*.4, 46)], [(-78-en, 24), (-74-en, 66), (-50, 102+c_*.6), (-8, 134+c_), (26, 142+c_), (52, 118+c_), (70+en*.4, 72+c_*.4)], int(110*nk), r, 2.2, N_, .9, yay=.04, dag=.02)
    elif sk == 'uzun':
        ag = max(0., (ay-67-K.get('cu', 0)*.4)/3); ac_ = 1. if ag > .06 else 0.; agz = egri([(ax-24, ay-5, 's'), (ax+21, ay-5, 's'), (ax+15, ay+7+ac_*(3+19*ag)), (ax, ay+9.5+ac_*(4+24*ag)), (ax-15, ay+7+ac_*(3+19*ag))]); b.save(); [c.clipPath(agz, skia.ClipOp.kDifference, True) for c in b.k]          # sakal teli dudağın ve açık ağzın üstüne düşmez (diş gibi okunuyordu)
        p = egri([(-77, 4), (-66, 10), (-58, 40), (-34, 62), (-6, 72), (10, 71), (ax-26, ay+9), (ax-10, ay+14), (ax+2, ay+15), (ax+14, ay+13), (ax+24, ay+4), (72+d*.4+en*.4, 44), (78+d*.5, 38), (76+en*.3, 92+c_*.8), (62, 150+c_), (34, 186+c_), (6, 196+c_), (-28, 168+c_), (-58-en, 110+c_*.5), (-76-en, 54)]); b.boya(p, S, .88); b.yika(egri([(-76, 30), (-50, 60), (0, 80), (10, 196+c_), (-60, 130+c_)]), N_, .30, 12)
        killer(b, [(-75, 8), (-62, 44), (-36, 66), (0, 76), (ax, ay+17), (ax+22, ay+10), (75+d*.4, 42)], [(-80-en, 40), (-70-en, 96), (-36, 158+c_), (4, 202+c_), (36, 192+c_), (64, 150+c_), (78+en*.4, 84+c_*.4)], int(130*nk), r, 2.5, N_, .85, yay=.06, dag=.02, boy=(.55, 1.04)); killer(b, [(-60, 44), (0, 80), (60, 70)], [(-50, 130+c_), (8, 196+c_), (66, 130+c_)], int(40*nk), r, 1.8, kar(S, AK, .55), .8, yay=.05); b.restore()
    if by:
        w = 10*by+3; q = ax+2+d*.2; top_ = ay-13; [b.hat(firca([(q+i*2, top_), (q+i*13, top_+1.5), (q+i*(24+3*by), ay-4-gg*.6), (q+i*(33+6*by if i < 0 else 27+3*by), ay+6*by-gg)], w, bas=(.45, 1., .75, .05)), S if by > .4 else kar(S, K['ten'], .35), .95) for i in (-1, 1)]
        if z > .5 and by > .4: [killer(b, [(q+i*2, top_-3), (q+i*16, top_-1), (q+i*24, ay-6)], [(q+i*14, top_+6), (q+i*26, ay-1-gg*.6), (q+i*(36+5*by if i < 0 else 29+3*by), ay+7*by-gg)], 14, r, 1.9, N_, .9) for i in (-1, 1)]
def _sac_arka(b, K, L, tohum):
    if K.get('kadin') or K.get('cocuk'): b.boya(egri([(-60, -110), (-88, -70), (-94, -10), (-88, 40), (-70, 46), (-62, 0), (-58, -60)]), K['sac'])
    elif K.get('serpus'): b.boya(egri([(-64, -100), (-88, -74), (-95, -36), (-90, -2), (-78, 10), (-70, -20), (-60, -70)]), K['sac'], .9)
# ---- serpuşlar
def _sarik(b, M, c, L, z, tohum, ak=False, n=6):
    """Sarık: şişkin dolama. M: kapalı dış çizgi; kıvrımlar alnın önünden yelpaze gibi açılır."""
    p = egri(M); b.boya(p, c); b.save(); b.kirp(p); x0, x1 = min(q[0] for q in M), max(q[0] for q in M); y0, y1 = min(q[1] for q in M), max(q[1] for q in M); w, h = x1-x0, y1-y0; G = kar(c, SEPYA, .42) if not ak else rgb('d9cdb8')
    if not ak: b.yika(egri([(x0-9, y0-9), (x0+w*.30, y0-9), (x0+w*.16, y0+h*.6), (x0+w*.3, y1+9), (x0-9, y1+9)]), G, .75, 12); b.yika(egri([(x0, y1-h*.20), (x0+w*.5, y1-h*.30), (x1, y1-h*.20), (x1, y1+9), (x0, y1+9)]), G, .7, 9)
    K0 = (x0+w*.80, y1-h*.16)
    for i in range(n):
        u = (i+.6)/n; e = (x0+w*(.02+.02*u), y1-h*(.16+.78*u)) if u < .55 else (x0+w*(.02+1.05*(u-.55)), y0+h*(.16-.25*(u-.55))); m = (x0+w*(.46+.10*u), y1-h*(.10+.92*u)); b.hat(firca([K0, m, e], (3.4 if not ak else 2.8)*L, uc=(.2, .4)), MUREKKEP if not ak else SEPYA, .85 if not ak else .7)
    for i in range(3): u = (i+.5)/3; b.hat(firca([(x0+w*(.84+.02*i), y1-h*.10), (x0+w*(.93+.02*i), y1-h*(.30+.14*i)), (x0+w*(.90-.10*i), y1-h*(.62+.16*i))], 2.8*L), MUREKKEP if not ak else SEPYA, .7)
    b.restore(); b.hat(firca(M+[M[0]], 4.6*L, n=52, uc=(.5, .5), us=.3), MUREKKEP)
def _serpus_arka(b, K, L, tohum):
    sp = K.get('serpus')
    if sp == 'ortu':
        c = K['renk']; p = egri([(20, -178), (70, -164), (97, -118), (106, -54), (103, 20), (90, 78), (84, 122), (104, 170), (40, 176), (-40, 170), (-100, 196), (-130, 130), (-116, 40), (-114, -40), (-98, -116), (-50, -168)]); bo = egri([(-58, 40, 's'), (-50, 104), (-26, 166), (12, 236), (48, 168), (62, 110), (66, 40, 's')]); p = skia.Op(p, bo, skia.kDifference_PathOp) or p; b.yika(daire(6, 96, 58, 34), K['golge'], .45, 9); b.boya(p, kar(c, MUREKKEP, .22)); b.hat(firca([(-58, 84), (-50, 112), (-30, 160)], 3.6*L)); b.hat(firca([(64, 84), (60, 114), (50, 160)], 3.6*L)); b.yika(egri([(70, -130), (108, -90), (106, 20), (88, 90), (70, 60)]), MUREKKEP, .30, 8)
        b.hat(firca([(72, -160), (97, -118), (106, -54), (103, 20), (90, 78), (84, 122), (102, 166)], 4.4*L, n=44, uc=(.3, .2), us=.3))
def ortu_sirt(b, K, L):
    """Örtünün sırta inen ucu: gövdenin arkasında durur, omzun dışından görünür."""
    c = K['renk']; p = egri([(-60, -60), (-116, 20), (-132, 110), (-170, 190), (-206, 300), (-226, 420), (-232, 520), (-120, 540), (-40, 300), (0, 120)]); b.boya(p, kar(c, MUREKKEP, .14)); b.save(); b.kirp(p); b.yika(egri([(-60, 60), (-120, 180), (-150, 330), (-160, 540), (0, 540), (20, 100)]), MUREKKEP, .45, 16); b.restore(); [b.hat(firca([(-128+14*i, 130+10*i), (-176+18*i, 290), (-206+26*i, 520)], 2.8*L), MUREKKEP, .6) for i in range(3)]; b.kontur(p, 4.4*L, en=60)
def ortu_omuz(b, K, L):
    """Örtünün yakın omuzdan sırta inen kenarı: koldan sonra çizilir, omuzda yuvarlak leke kalmaz."""
    c = K['renk']; D_ = [(-108, -24), (-118, 44), (-130, 110), (-166, 186), (-202, 292), (-222, 410), (-230, 512)]; I_ = [(-203, 516), (-192, 410), (-168, 306), (-132, 232), (-92, 176), (-66, 126), (-62, 84), (-72, 36), (-77, -6)]; p = egri(D_+I_); b.boya(p, c, ton=(-170, 60, -70, 250, kar(c, MUREKKEP, .22))); b.save(); b.kirp(p); b.yika(egri([(-78, 0), (-58, 90), (-70, 160), (-140, 260), (-190, 420), (-200, 530), (-216, 420), (-176, 290), (-120, 190), (-88, 110)]), MUREKKEP, .36, 8); b.restore()
    b.hat(firca(D_, 4.4*L, n=60, uc=(.12, .5), us=.3)); b.hat(firca(I_, 4.2*L, n=60, uc=(.5, .2), us=.3)); [b.hat(firca(Q, 2.8*L), MUREKKEP, .6) for Q in ([(-98, 20), (-108, 100), (-146, 190), (-184, 300), (-206, 430)], [(-84, 50), (-90, 120), (-124, 192), (-160, 270)])]
def _serpus_on(b, K, L, z, tohum, d):
    sp = K.get('serpus'); H_ = lambda P, w, c=MUREKKEP, a=1., **q: b.hat(firca(P, w*L, **q), c, a)
    if sp in ('hunkar', 'ak'):                                                             # mücevveze: uzun kavuk, bol dolama, sorguç
        ak = sp == 'ak'; c = AK if ak else rgb('ece2d0'); kv = LAL if not ak else rgb('efe6d6')
        kb = not ak or not beyaz(); p = egri([(-26, -232), (-20, -330), (10, -342), (40, -330), (44, -232)]); b.boya(p, NAR if kb else AK, ton=(-26, 0, 44, 0, LAL) if kb else None); b.altin(egri([(-22, -322), (10, -334), (42, -322), (43, -306), (10, -318), (-23, -306)])); H_([(-26, -232), (-20, -328), (10, -342), (40, -328), (44, -232)], 4.4, uc=(.5, .5), us=.3)
        [b.hat(firca([(-14+12*i, -240), (-11+10.5*i, -300)], 2.4*L), MUREKKEP if not ak else SEPYA, .6) for i in range(5)]
        _sarik(b, [(88+d*.3, -92), (40, -106), (-20, -100), (-78, -72), (-112, -76), (-142, -128), (-140, -196), (-96, -246), (-20, -266), (62, -256), (116, -206), (122, -140)], c, L, z, tohum, ak, n=8)
        if not ak or K.get('sorguc', 1):                                                  # sorguç: taş ve tüy
            x, y = 84, -146; q = [(x, y-26), (x+6, y-80), (x-6, y-140), (x-46, y-176)]; b.boya(firca(q, 26, bas=(.2, .8, 1., .7, .1)), MUREKKEP if not ak else rgb('cfc4b0')); b.altin(egri([(x-13, y+20), (x, y+30), (x+13, y+20), (x+15, y-10), (x, y-30), (x-15, y-10)])); b.boya(daire(x, y+2, 8, 11), ZUMRUT if not ak else LACIVERT); b.tel(daire(x, y+2, 8, 11), MUREKKEP, 2*L); r = rg(tohum, 5); killer(b, [(x, y-30), (x+5, y-90), (x-10, y-144)], [(x-18, y-80), (x-34, y-150), (x-60, y-176)], 22, r, 2.2, MUREKKEP if not ak else SEPYA, .7)
    elif sp in ('kavuk', 'kavukc'):
        kc = {'kavuk': ZUMRUT, 'kavukc': GOK}[sp]; kc = kar(K['renk'], kc, .2); p = egri([(-40, -220), (-26, -286), (10, -296), (44, -284), (54, -220)]); b.boya(p, kc); [b.hat(firca([(-28+15*i, -222), (-18+11*i, -290)], 2.4*L), MUREKKEP, .55) for i in range(5)]; H_([(-40, -220), (-26, -286), (10, -296), (44, -284), (54, -220)], 4.4, uc=(.5, .5), us=.3)
        _sarik(b, [(88+d*.3, -92), (40, -106), (-20, -100), (-78, -72), (-108, -80), (-134, -128), (-128, -186), (-88, -228), (-16, -244), (62, -236), (108, -194), (114, -136)], rgb('e2d6bf'), L, z, tohum, False, n=7)
    elif sp == 'akc':                                                                     # çocuğun küçük sarığı
        p = egri([(-26, -190), (-14, -232), (10, -240), (34, -230), (44, -190)]); b.boya(p, K.get('sarikr', AK)); H_([(-26, -190), (-14, -232), (10, -240), (34, -230), (44, -190)], 4.2, uc=(.5, .5), us=.3); [b.hat(firca([(-12+11*i, -194), (-4+7*i, -234)], 2.2*L), SEPYA, .6) for i in range(4)]
        _sarik(b, [(86+d*.3, -84), (40, -98), (-20, -94), (-74, -68), (-100, -70), (-122, -112), (-116, -164), (-80, -198), (-14, -212), (58, -204), (100, -168), (106, -120)], K.get('sarikr', AK), L, z, tohum, True, n=6)
    elif sp == 'bork':                                                                    # yeniçeri börkü: keçe, arkaya dökülür
        c = rgb('ddd0b6'); p = egri([(82, -88), (84, -150), (70, -232), (30, -262), (-30, -258), (-92, -214), (-132, -120), (-140, -20), (-138, 70), (-100, 78), (-96, -10), (-80, -72), (-20, -98), (40, -104)]); b.boya(p, c); b.save(); b.kirp(p); b.yika(egri([(-150, 90), (-150, -140), (-80, -240), (-60, -120), (-90, -40), (-90, 90)]), SEPYA, .35, 14); b.restore(); H_([(82, -88), (84, -150), (70, -232), (30, -262), (-30, -258), (-92, -214), (-132, -120), (-140, -20), (-138, 70), (-100, 78), (-96, -10), (-80, -72)], 4.6, n=50, uc=(.5, .3), us=.3); H_([(-60, -226), (-96, -150), (-112, -40), (-114, 60)], 3., a=.7)
        q = egri([(86, -86), (40, -102), (-20, -98), (-80, -70), (-84, -96), (-22, -126), (40, -132), (88, -114)]); b.altin(q); b.tel(q, MUREKKEP, 2.6*L)
    elif sp == 'ortu':
        c = K['renk']; ya = K.get('yas', 0) > .5; p = egri([(74, -96), (44, -116), (4, -122), (-40, -106), (-70, -62), (-76, 0), (-72, 50), (-92, 120), (-122, 60), (-118, -40), (-100, -122), (-50, -176), (20, -186), (72, -160), (92, -116)]); b.boya(p, c, ton=(0, -180, -60, 120, kar(c, MUREKKEP, .25))); H_([(74, -96), (44, -116), (4, -122), (-40, -106), (-70, -62), (-76, 0), (-72, 50), (-92, 120)], 4.4, n=40, uc=(.5, .1), us=.3); H_([(74, -96), (92, -116), (72, -160), (20, -186), (-50, -176), (-100, -122), (-118, -40), (-122, 60), (-134, 140)], 4.8, n=44, uc=(.5, .2), us=.3)
        if K.get('hotoz'): q = egri([(-48, -150), (-40, -236), (16, -254), (70, -236), (74, -146), (16, -166)]); b.boya(q, GOK); b.altin(egri([(-47, -158), (-45, -184), (16, -202), (73, -182), (74, -154), (16, -174)])); [b.altin(daire(*o, 5)) for o in ((-20, -216), (16, -224), (50, -214))]; b.kontur(q, 4.4*L, en=40)
        if not ya: b.altin(firca([(78, -104), (46, -124), (4, -130), (-44, -114), (-78, -66)], 9, uc=(.8, .3), us=.2)); [b.altin(daire(*q, 4.5)) for q in ornek([(76, -94), (44, -112), (4, -118), (-36, -104)], 9)]
        [b.hat(firca([(40-22*i, -176-2*i), (-40-10*i, -140+8*i), (-96-3*i, -40+30*i)], 2.6*L), MUREKKEP, .5) for i in range(3)]
