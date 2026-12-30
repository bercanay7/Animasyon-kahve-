"""D: Meydan. Arabanın kapısından ışığa; merhabalar; general; siyah sahne."""
from meydan import *
from sirt import *
def kapidan(t, S):
    """D01: karanlık arabanın kapısından kar ve güneş; kamera eşiği geçer."""
    b = Lake(S); a = s0('D01'); u = sm(t, a-.2, s1('D01')+.9); k = 1+u*u*4.2; b.save(); kamera(b, lerp(1180, 1010, u), lerp(520, 545, u), lerp(1.5, 1.08, u)); meydan_arka(b, t, 1100, 1.05, gun=1.25-.25*u); b.restore(); kar_yag(b, t, 60, 5, 60, (1.6, 4.4), -40, .8); ac = sm(t, a-1.0, a+.3)
    if k < 4.9:
        b.save(); b.tasi(960, 560); b.olc(k); b.tasi(-960, -560); d = egri([(700, 1000, 's'), (700, 300), (760, 190), (960, 160), (1160, 190), (1220, 300), (1220, 1000, 's')]); dis = skia.Op(dik(-900, -700, 2900, 1900), d, skia.PathOp.kDifference_PathOp); b.boya(dis, rgb('0f0f1a'), doku='kumas'); b.altin(d, 5, .9); b.altin(egri([(676, 1006, 's'), (676, 290), (742, 166), (960, 134), (1178, 166), (1244, 290), (1244, 1006, 's')], False), 2, .5); b.boya(dik(660, 996, 1260, 1030), rgb('3a221a'), h=6, kab=10)
        if ac < .98: w = 1-ac; b.save(); b.tasi(700, 0); b.olc(max(.03, w), 1); b.tasi(-700, 0); b.boya(d, LAKSI, h=8, kab=30, doku='kumas'); b.altin(d, 4); b.restore()
        b.restore()
    w = 1-sm(t, a-1.2, a-.2)
    beyaz_buz(b, w)
    cerceve(b); return b, harman(dict(ASKER_L, noktalar=[(1300, 420, 260, 900, (1.0, .72, .40))]), GUN_L, .9*w)
def gunes_yuz(t, S):
    """D02: sekiz aydır güneş görmemiş yüz; gözünü yumar, tenin altından altın geçer."""
    b = Lake(S); a = s0('D02'); m = kel('D02', 'Sarhoş'); g = sm(t, a+.6, m+1.4); s_ = sm(t, m-.2, m+.6)*(1-.4*sm(t, s1('D02'), s1('D02')+1)); b.save(); kamera(b, 1500+30*g, 500, 1.65); meydan_arka(b, t, 1500, 1.65, gun=1.+.5*g, kub=-900); b.restore(); q = .06*math.sin((t-m)*2.1)*s_; x, y = 640+22*math.sin((t-m)*2.1)*s_, 520; bust(b, x-10, y+4, 1.95, 1, rgb('4a4a5e'), SUT, uz=700, a=q*.4)
    bas_(b, x, y, 1.95, 1, -.10*g+q, 'ahs', isik=1, golge=.15, goz=lerp(.8, .06, g) if t > a+.4 else .8, kas=.35*g, gul=.5*s_, agiz=.12*s_, bak=(.8, -.1)); yz = daire(x+44, y+10, 150, 190); b.incelt(yz, .60*g, 90); b.isik(yz, (255, 190, 110), .16*g, 60); nefes(b, x+190, y+130, t, 1.7, a=.6, tohum=5); kar_yag(b, t, 40, 6, 60, (2, 6), -40, .8); cerceve(b)
    return b, dict(ASKER_L, noktalar=[(1500, 380, 320, 1100, (1.5*(.7+.5*g), 1.0*(.7+.5*g), .52))], ort=(.30, .30, .42))
def omuzdan(b, A, B, x, y, s, t, u, col_a, col_b, boy_a=None, iz=0., ifade=None, gomlek=False, kup=None, boy_b=None):
    """Omuz üstünden: A arkadan, B'nin yüzü karşıda. u 0 birkaç adım ötede, 1 kucakta; kolları A'nın sırtında kapanır."""
    q = 4*math.sin(t*1.7+iz); sb = s*lerp(.62, 1., u); xb, yb = lerp(x+430*s, x+150*s, u), lerp(y+60*s, y-20*s, u)
    gbust(b, xb, yb-q, sb, -1, ten=KISI[B]['ten'], uz=900, a=-.04*u) if gomlek else bust(b, xb, yb-q, sb, -1, col_b, SUT, None, KISI[B]['ten'], uz=900, a=-.04*u); (boy_b(xb, yb-q, sb, -.04*u) if boy_b else None); bas_(b, xb-8*sb, yb-q, sb, -1, -.06-.10*u, B, **{**dict(golge=.2, isik=1), **(ifade or {})})
    b.sis(daire(x+42*s, y+130*s, 90*s, 150*s), (8, 6, 14), .34*sm(u, .6, 1), 26*s); xa = x-60*s; sirt(b, xa, y+10*s+q, s, col_a, .05*u, boyun=boy_a, keten=gomlek); ense(b, xa, y+q, s, .10*u-.04*(1-u), A)
    k = lerp(.62, 1., u)
    if u > .35 or kup: sirt_kol(b, xa, y+10*s+q, s, sm(u, .4 if kup else .5, 1.), col_b, KISI[B]['ten'], kup=kup, om=(490-280*u+165*k, lerp(50, -30, u)+298*k) if kup else None, k=k)
def merhaba(t, S):
    """D03: tanıyamadan bakış, sonra kucak. Arkada başka kucaklaşmalar."""
    b = Lake(S); a = s0('D03'); u = sm(t, kel('D03', 'Koşup')-.5, kel('D03', 'Koşup')+.8); tn = sm(t, a-.6, kel('D03', 'Koşup')-.4); z = lerp(1.22, 1.32, sm(t, a, s1('D03')+.5)); b.save(); kamera(b, 900, 560, z); meydan_arka(b, t, 900, z, kub=1285); b.restore()
    for (i, j, x, y, s, d) in ((6, 8, 330, 1010, .60, .5), (4, 9, 1610, 1000, .58, .1), (7, 3, 1310, 960, .50, .8)):
        v = sm(t, a+.6+d, a+2.0+d); L_ = lerp(250, 42, v); f = (1-v)*250/30 if 0 < v < 1 else None; mahkum(b, i, x-L_, y, s, 1, t, yur=f, kol1=((-120, 520), (lerp(60, 250, v), 500)), kol2=((230, 460), (330, 420)), ifade=dict(gul=.6), egil=.06*v); mahkum(b, j, x+L_, y+4, s, -1, t, yur=f, kol1=((-120, 520), (lerp(60, 250, v), 480)), kol2=((230, 460), (330, 420)), ifade=dict(gul=.6), egil=.06*v)
    omuzdan(b, 'dos', 'durov', 900, 440, 1.36, t, lerp(0, .22, tn)*(1-u)+u, BAHAR, rgb('6a4438'), NAR, ifade=dict(goz=lerp(.8+.45*tn, .12, sm(u, .75, 1)), kas=.75*tn*(1-u)+.35, gul=.75*sm(tn, .4, 1), agiz=.35*sm(tn, .5, 1)*(1-u), bak=(.55, .05))); nefes(b, lerp(1330, 1040, u), 540, t, 1.1, yon=-1, a=.6*(1-.6*u), tohum=6); kar_yag(b, t, 90, 8, 80, (2, 6), -50, .9); cerceve(b)
    return b, dict(ASKER_L, noktalar=[(1560, 300, 320, 1000, (.75, .5, .26))])
def ikili_sapka(b):
    """General şapkası: siyah, sırma kenarlı, ak tüylü."""
    p = egri([(-150, -92), (-120, -150), (-30, -232), (60, -222), (140, -140), (168, -84), (90, -110), (0, -118), (-80, -106)]); b.boya(p, rgb('17151d'), h=10, kab=50, doku='duz'); b.altin(p, 5, .95); b.altin(kalem([(36, -122), (52, -176)], 9, 9), dolu=True, h=3)
    for i in range(9): fir(b, ince([(10, -224), (-20+9*i, -262-10*math.sin(i)), (-70+16*i, -250+8*(i % 3))], 13), kar((250, 250, 252), GECE, .1*(i % 3)), .95)
def suvari(b, t, k, col, atcol, yele=None, xr=452, faz=1.57, yur=.30, bas=0., a=0., ortu=rgb('24365e'), kamci=False, sapka=None, ifade=None, pant=rgb('d9d4d2'), tohum=3, kusakli=False):
    """Atlı subay, sağa bakar; yerel ölçü 1920x1080. Önce at, sonra ceket eteği, gövde, bacak, dizgin tutan kol, baş."""
    dy = 5*math.sin(t*3)-8*abs(math.sin(faz))*yur; yr, sb = 210+dy, .84; C2 = kar(col, (6, 4, 10), .25); b.sis(daire(xr+110, 1056, 330, 22), rgb('2c3a62'), .55, 14); at(b, xr+108, 1050, 1.80, 1, faz, col=atcol, yele=yele or SIYAH, yur=yur, t=t, tohum=tohum, bas=bas, ortu=ortu); E = lambda *P: egri([(xr+q[0], q[1]+dy, *q[2:]) for q in P]); L_ = lambda *P: egri([(xr+q[0], q[1]+dy) for q in P], False)
    b.boya(E((-150, 470), (-190, 600), (-176, 690), (-90, 676), (10, 610), (70, 540)), C2, h=8, kab=30, doku='kumas'); b.altin(L_((-190, 600), (-176, 690), (-90, 676), (10, 610)), 2.4, .8)
    bust(b, xr, yr, sb, 1, col, NAR, None, KISI[k]['ten'], yaka='dik', uz=470); (b.save(), b.kirp(dik(-200, -200, 3000, 575+dy)), sys.modules['s_i'].kusak(b, xr, yr, sb), b.restore()) if kusakli else None; b.sis(E((-160, 560), (190, 560), (180, 610), (-150, 610)), (6, 4, 10), .4, 12)
    b.boya(serit(ornek([(xr-30, 590+dy), (xr+60, 616+dy), (xr+134, 700+dy)], 14), np.linspace(96, 104, 14)), pant, h=10, kab=40, doku='duz'); b.boya(E((-60, 548), (60, 550), (112, 560), (44, 588), (-20, 640), (-90, 640)), C2, h=6, kab=24, doku='kumas')
    b.save(); b.tasi(-70, 6); b.boya(E((146, 672), (200, 652), (258, 668), (252, 744), (222, 846), (290, 874), (304, 906), (146, 912), (144, 780)), rgb('1c1a22'), h=9, kab=34, doku='duz'); b.altin(L_((147, 676), (204, 690), (257, 672)), 3, .9); b.altin(L_((120, 640), (180, 780), (196, 916)), 5, .8); b.altin(L_((150, 922), (214, 928), (280, 916)), 9, .95); b.restore()
    hx, hy = xr+232, yr+338
    for k_ in (0, 1): Q = [(hx, hy+k_*8), (hx+190, hy+66+k_*14+8*math.sin(t*3)), (xr+610, 556+580*bas+k_*6)]; b.cizgi(egri(Q, False), rgb('8a2028'), 6, 1); b.altin(egri([(x, y-2) for x, y in Q], False), 1.6, .7)
    if kamci: b.boya(kalem([(hx-6, hy+6), (hx-60, hy-90), (hx-150, hy-150)], 6, 2), rgb('3a2418'), h=2, kab=3, doku=None)
    bkol(b, xr, yr, sb, 1, -1, (-96, 470), (240, 398), col, 'tut', w0=112, w1=80, ten=KISI[k]['ten'], tohum=7, manset=SUT); bas_(b, xr+4, yr+8, sb*.92, 1, a, k, **(ifade or {}))
    if sapka: b.save(); b.tasi(xr+4, yr+8); b.olc(sb*.92); b.don(a); sapka(b); b.restore()
def general(t, S):
    """D04: at karenin sağından girer; adam eyerden bağırır. Önde mahkûmların başları, arkadan."""
    b = Lake(S); a = s0('D04'); m = kel('D04', '"Vedalaşmak'); e = sm(t, a-.9, a+1.7); bag = sm(t, m-.1, m+.1)*(1-sm(t, kel('D04', 'diye'), kel('D04', 'diye')+.15))+sm(t, kel('D04', '"Dizin'), kel('D04', '"Dizin')+.1)*(1-sm(t, s1('D04')-.1, s1('D04')+.05)); b.save(); kamera(b, 1080, 520, 1.25); meydan_arka(b, t, 1080, 1.25, kub=760); b.restore(); x = lerp(2700, 1410, e)
    ks = sm(t, m, m+.4); b.save(); b.tasi(x+452*.90, 40); b.olc(-.90, .90); suvari(b, t, 'gnl', rgb('6f7c94'), rgb('ded6cc'), rgb('a8a0a0'), faz=(2700-x)/90.+.4, yur=.30*(1-e*.45), bas=.06*math.sin(t*2.2)-.10*bag, a=.05+.08*bag, ortu=rgb('31508c'), kamci=True, sapka=ikili_sapka, tohum=8, ifade=dict(isik=-1, golge=.25, agiz=(.45+.4*(.5+.5*math.sin(t*17)))*bag, kas=-.5*bag, cat=1.*bag+.4, goz=1.05*goz_kirp(t, 7), bak=(.5, .55))); b.restore()
    for i, (xx, yy, k, s_) in enumerate(((90, 830, 'ahs', .92), (690, 850, 'durov', .94), (300, 800, 'ple', 1.02), (500, 836, 'dos', 1.08))):
        c = [q for q in MAHKUM if q[0] == k][0]; q = 2*math.sin(t*1.4+i)-5*ks*(i % 2); sirt(b, xx, yy+q, s_, c[1], .02, uz=460, boyun=c[2]); ense(b, xx, yy+q, s_, .06+.05*ks+.02*math.sin(t*.9+i*2), k); nefes(b, xx+120, yy+20, t, .8, a=.5, tohum=i)
    kar_yag(b, t, 70, 9, 70, (2, 6), -50, .9); cerceve(b); return b, dict(ASKER_L)
def eller(t, S):
    """D05: ayrılan iki el."""
    b = Lake(S); a = s0('D05'); m = kel('D05', 'Merhaba'); d = sm(t, s1('D05')-.1, s1('D05')+1.1); b.save(); kamera(b, 700, 700, 2.1); meydan_arka(b, t, 700, 2.1); b.restore(); b.sis(tum(), rgb('8fa0c4'), .28, 1); q = 4*math.sin(t*2.); dx = 30+250*d
    kol(b, [(1960, 860), (1500, 720), (1010+dx, 548+q)], 250, 170, rgb('6a4438'), 'tut', 2.3, tohum=6, yon=-1, once=True) if False else kol(b, [(1980, 900), (1500, 740), (1030+dx, 560+q)], 250, 176, rgb('6a4438'), 'acik', 2.2, tohum=6); kol(b, [(-60, 930), (420, 740), (880-dx, 560-q)], 250, 176, BAHAR, 'tut' if d < .15 else 'acik', 2.2, tohum=5); g = sm(t, m-.2, m+.5)*(1-d); b.isik(daire(960, 560, 160), (255, 200, 120), .22*g, 60); b.incelt(daire(960, 560, 190, 150), .40*g, 60); kar_yag(b, t, 60, 10, 70, (2.5, 7), -40, .9); cerceve(b); return b, dict(ASKER_L, noktalar=[(960, 400, 260, 700, (.7*g, .5*g, .25*g))])
def sahneye(t, S):
    """D06: geniş plan. Direklerden sahneye çekilen kamera; yirmi adam merdivenden çıkar."""
    b = Lake(S); a = s0('D06'); u = sm(t, a-.8, a+5.2); z = lerp(1.9, 1.0, u); cx, cy = lerp(1440, 960, u), lerp(800, 545, u); b.save(); kamera(b, cx, cy, z); meydan_arka(b, t, cx, z); korkuluk_a_once = None; kat(b, 'sahnem', _sahnem_, 1.6 if z > 1.25 else 1.)
    n = 20; v = t-(a+1.4)
    for sira in (0, 1):                                                                    # arka sıra, ön sıra
        for i in range(10):
            j = i+10*sira; hedef = SX1-60-66*i+(0 if sira else 24); yol__ = (hedef-(SX0-150)); q = v*150-60*(i*2+sira)-0; s_ = min(max(0, q), yol__+0); X = SX0-150+s_
            if q <= -260: continue
            X = SX0-150+min(q, yol__); mer = sm(X, SX0-150, SX0+10); Y = lerp(SAL+8, (SY0+34) if not sira else (SY1-12), mer); yur = X/16. if q < yol__ else None; mahkum(b, j, X, Y, .272, 1, t, yur=yur) if S*z > .1 else None
    [direk(b, x, y) for x, y in DIREK]; b.restore(); kar_yag(b, t, 150, 11, 90, (1.4, 4.6), -50, .95); cerceve(b); return b, dict(ASKER_L)
def _sahnem_(b): _s = sys.modules['meydan']; _s._sahnem(b); korkuluk_a(b)
import sys
PLAN = [('kapidan', s0('D01')-1.2, kapidan, None), ('gunesyuz', s0('D02')-.5, gunes_yuz, dict(sure=1.1, aci=.3)), ('merhaba', s0('D03')-.7, merhaba, dict(sure=1.1, merkez=(1200, 420), en=460)), ('general', s0('D04')-.7, general, dict(sure=1.0, aci=3.0)), ('eller', s0('D05')-.4, eller, dict(sure=.9, merkez=(960, 560), en=440)), ('sahneye', s0('D06')-.8, sahneye, dict(sure=1.2, merkez=(960, 560), en=460))]
