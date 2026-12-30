"""D: Meydan. Arabanın kapısından ışığa; merhabalar; general; siyah sahne."""
from meydan import *
def kapidan(t, S):
    """D01: karanlık arabanın kapısından kar ve güneş; kamera eşiği geçer."""
    b = Lake(S); a = s0('D01'); u = sm(t, a-.2, s1('D01')+.9); k = 1+u*u*4.2; b.save(); kamera(b, lerp(1180, 1010, u), lerp(520, 545, u), lerp(1.5, 1.08, u)); meydan_arka(b, t, 1100, 1.05, gun=1.25-.25*u); b.restore(); kar_yag(b, t, 60, 5, 60, (1.6, 4.4), -40, .8); ac = sm(t, a-1.0, a+.3)
    if k < 4.9:
        b.save(); b.tasi(960, 560); b.olc(k); b.tasi(-960, -560); d = egri([(700, 1000, 's'), (700, 300), (760, 190), (960, 160), (1160, 190), (1220, 300), (1220, 1000, 's')]); dis = skia.Op(dik(-900, -700, 2900, 1900), d, skia.PathOp.kDifference_PathOp); b.boya(dis, rgb('0f0f1a'), doku='kumas'); b.altin(d, 5, .9); b.altin(egri([(676, 1006, 's'), (676, 290), (742, 166), (960, 134), (1178, 166), (1244, 290), (1244, 1006, 's')], False), 2, .5); b.boya(dik(660, 996, 1260, 1030), rgb('3a221a'), h=6, kab=10)
        if ac < .98: w = 1-ac; b.save(); b.tasi(700, 0); b.olc(max(.03, w), 1); b.tasi(-700, 0); b.boya(d, LAKSI, h=8, kab=30, doku='kumas'); b.altin(d, 4); b.restore()
        b.restore()
    w = 1-sm(t, a-1.2, a-.2)
    if w > 0: b.boya(tum(), rgb('eef3fa'), a=w, doku=None)
    cerceve(b); return b, harman(dict(ASKER_L, noktalar=[(1300, 420, 260, 900, (1.0, .72, .40))]), GUN_L, .9*w)
def gunes_yuz(t, S):
    """D02: sekiz aydır güneş görmemiş yüz; gözünü yumar, tenin altından altın geçer."""
    b = Lake(S); a = s0('D02'); m = kel('D02', 'Sarhoş'); g = sm(t, a+.6, m+1.4); s_ = sm(t, m-.2, m+.6)*(1-.4*sm(t, s1('D02'), s1('D02')+1)); b.save(); kamera(b, 1500+30*g, 500, 1.65); meydan_arka(b, t, 1500, 1.65, gun=1.+.5*g, kub=-900); b.restore(); q = .06*math.sin((t-m)*2.1)*s_; x, y = 640+22*math.sin((t-m)*2.1)*s_, 520; bust(b, x-10, y+4, 1.95, 1, rgb('4a4a5e'), SUT, uz=700, a=q*.4)
    bas_(b, x, y, 1.95, 1, -.10*g+q, 'ahs', isik=1, golge=.15, goz=lerp(.8, .06, g) if t > a+.4 else .8, kas=.35*g, gul=.5*s_, agiz=.12*s_, bak=(.8, -.1)); yz = daire(x+44, y+10, 150, 190); b.incelt(yz, .60*g, 90); b.isik(yz, (255, 190, 110), .16*g, 60); nefes(b, x+190, y+130, t, 1.7, a=.6, tohum=5); kar_yag(b, t, 40, 6, 60, (2, 6), -40, .8); cerceve(b)
    return b, dict(ASKER_L, noktalar=[(1500, 380, 320, 1100, (1.5*(.7+.5*g), 1.0*(.7+.5*g), .52))], ort=(.30, .30, .42))
def sarilan(b, A, B, x, y, s, t, u, col_a, col_b, boy_a=None, iz=0., yakab='devrik'):
    """İki büst birbirine sarılır; u 0 uzak, 1 kucak. A soldan, B sağdan."""
    xa, xb = lerp(x-560*s, x-62*s, u), lerp(x+560*s, x+92*s, u); q = 4*math.sin(t*1.7+iz); ten = KISI[B]['ten']; bkol(b, xa, y, s, 1, 1, (lerp(230, 260, u), 470), (lerp(330, 330, u), lerp(420, 330, u)), kar(col_a, (6, 4, 8), .25), 'acik', tohum=3)
    bust(b, xb, y+10*s, s, -1, col_b, NAR if yakab == 'dik' else SUT, None, ten, uz=760, a=-.05*u, yaka=yakab); bas_(b, xb-8*s, y+(-26*u+10)*s+q, s, -1, -.10*u, B, golge=.2, goz=lerp(1., .12, sm(u, .6, 1)), gul=.6, kas=.3*(1-u)+.25*u, agiz=.3*(1-u), bak=(.6, .1), isik=1)
    bust(b, xa, y+16*s, s, 1, col_a, SUT, boy_a, uz=760, a=.05*u); bas_(b, xa+8*s, y+(16*u)*s-q, s, 1, .12*u, A, golge=.35, goz=lerp(1.05, .1, sm(u, .7, 1)), gul=.6, kas=.45, agiz=.35*(1-u), bak=(.7, 0))
    k = sm(u, .55, 1.); bkol(b, xb, y+10*s, s, -1, -1, (lerp(-210, 60, k), lerp(500, 440, k)), (lerp(60, 300, k), lerp(480, 318, k)), col_b, 'acik', ela=lerp(-.1, .55, k), tohum=9)
    if u > .9: b.sis(daire(x, y+300*s, 70*s, 180*s), (8, 6, 14), .25, 30*s)
def merhaba(t, S):
    """D03: tanıyamadan bakış, sonra kucak. Arkada başka kucaklaşmalar."""
    b = Lake(S); a = s0('D03'); u = sm(t, kel('D03', 'Koşup')-.5, kel('D03', 'Koşup')+.8); tn = sm(t, a-.6, kel('D03', 'Koşup')-.4); z = lerp(1.22, 1.32, sm(t, a, s1('D03')+.5)); b.save(); kamera(b, 900, 560, z); meydan_arka(b, t, 900, z, kub=1285); b.restore()
    for (i, j, x, y, s, d) in ((3, 6, 330, 1010, .60, .5), (4, 7, 1610, 1000, .58, .1), (8, 9, 1310, 960, .50, .8)):
        v = sm(t, a+.6+d, a+2.0+d); L_ = lerp(250, 42, v); f = (1-v)*250/30 if 0 < v < 1 else None; mahkum(b, i, x-L_, y, s, 1, t, yur=f, kol1=((-120, 520), (lerp(60, 250, v), 500)), kol2=((230, 460), (330, 420)), ifade=dict(gul=.6), egil=.06*v); mahkum(b, j, x+L_, y+4, s, -1, t, yur=f, kol1=((-120, 520), (lerp(60, 250, v), 480)), kol2=((230, 460), (330, 420)), ifade=dict(gul=.6), egil=.06*v)
    sarilan(b, 'dos', 'durov', 960, 440, 1.36, t, lerp(0, .28, tn)*(1-u)+u, BAHAR, rgb('6a4438'), NAR); [nefes(b, x_, y_, t, 1.1, yon=yn, a=.6*(1-.6*u), tohum=k) for x_, y_, yn, k in ((880, 540, 1, 3), (1060, 530, -1, 6))]; kar_yag(b, t, 90, 8, 80, (2, 6), -50, .9); cerceve(b)
    return b, dict(ASKER_L, noktalar=[(1560, 300, 320, 1000, (.75, .5, .26))])
def ikili_sapka(b):
    """General şapkası: siyah, sırma kenarlı, ak tüylü."""
    p = egri([(-150, -92), (-120, -150), (-30, -232), (60, -222), (140, -140), (168, -84), (90, -110), (0, -118), (-80, -106)]); b.boya(p, rgb('17151d'), h=10, kab=50, doku='duz'); b.altin(p, 5, .95); b.altin(kalem([(36, -122), (52, -176)], 9, 9), dolu=True, h=3)
    for i in range(9): fir(b, ince([(10, -224), (-20+9*i, -262-10*math.sin(i)), (-70+16*i, -250+8*(i % 3))], 13), kar((250, 250, 252), GECE, .1*(i % 3)), .95)
def general(t, S):
    """D04: at karenin üstünden girer; adam bağırır. Aşağıda mahkûmların başları."""
    b = Lake(S); a = s0('D04'); m = kel('D04', '"Vedalaşmak'); e = sm(t, a-.9, a+1.7); bag = sm(t, m-.1, m+.1)*(1-sm(t, kel('D04', 'diye'), kel('D04', 'diye')+.15))+sm(t, kel('D04', '"Dizin'), kel('D04', '"Dizin')+.1)*(1-sm(t, s1('D04')-.1, s1('D04')+.05)); b.save(); kamera(b, 1080, 470, 1.35); meydan_arka(b, t, 1080, 1.35); b.restore(); x = lerp(2700, 1240, e); f = (2700-x)/90.; sh = .06*math.sin(t*2.2)
    G = rgb('6f7c94'); b.save(); b.tasi(x, 1360); b.olc(2.05); at(b, 0, 0, 1., -1, f, col=rgb('ded6cc'), yele=rgb('a8a0a0'), yur=1-e*.96, t=t, bas=.10*sh+.12*bag, dizgin=rgb('8c2a22'), tohum=8, agiz=.4*bag, ortu=rgb('31508c'))
    # binici
    b.boya(kalem([(6, -262), (-34, -186), (-20, -96)], 62, 44), rgb('2a2f44'), h=7, kab=26, doku='kumas'); b.save(); b.tasi(-26, -84); b.olc(-.20, .20); bot(b, 0, 0, 0.); b.restore(); b.save(); b.tasi(8, -432); b.olc(.37); bust(b, 0, 0, 1., -1, G, NAR, yaka='dik', uz=520, a=-.04); bas_(b, -6, 4, 1., -1, -.05-.08*bag, 'gnl', isik=1, agiz=(.45+.4*(.5+.5*math.sin(t*17)))*bag, kas=-.5*bag, cat=1.*bag+.4, goz=1.05*goz_kirp(t, 7), bak=(.5, .55)); b.save(); b.tasi(-6, 4); b.olc(-1, 1); b.don(-.05-.08*bag); ikili_sapka(b); b.restore(); b.restore()
    kol(b, [(-52, -326), (-92, -268), (-134, -282)], 42, 30, G, 'yumruk' if 'yumruk' in ELLER else 'tut', .36, tohum=3); b.boya(kalem([(-140, -284), (-206, -250), (-262, -192)], 4, 2), rgb('3a2418'), h=2, kab=3, doku=None); b.restore()
    for i, (xx, yy, k) in enumerate(((190, 900, 'ple'), (430, 930, 'dos'), (640, 900, 'durov'), (60, 960, 'ahs'))): c = [q for q in MAHKUM if q[0] == k][0]; ks = sm(t, m, m+.4); bust(b, xx, yy, 1.05, 1, c[1], SUT, c[2], KISI[k]['ten'], uz=460); bas_(b, xx+4, yy+2*math.sin(t*1.4+i), 1.05, 1, -.16-.06*ks, k, golge=.3, bak=(.7, -.8), goz=(.85+.3*ks)*goz_kirp(t, i+2), kas=.3+.4*ks, agiz=.1*ks); nefes(b, xx+110, yy+70, t, .8, a=.5, tohum=i)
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
