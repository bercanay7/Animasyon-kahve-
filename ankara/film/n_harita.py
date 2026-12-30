"""I13 ve I14'ün başı: uzun yol. Aynı ülke haritası (G01), aradan yıllar geçmiş: kızıl iki yakada, yeşil doğuda.
Musa sarı ipliğini kısa yola sürer, kızıl sınırda durur, güneye döner; Karaman çadırına dalarız. Sonra çadırdan geri çıkılır; karşı kıyı dikilir, elçi gelir, kızıl kol o kıyıya da uzanır; bey Musa'yı çağırır, arka kapı aralanır, sarı yelken geçer. v7h: elçinin bezi ve kız çıkarıldı, iki harita planı tek plan oldu."""
from ortak import *
from s_h import kf
import s_g
from s_g import RUM, BUR, AMA, BEY, merkez
from kadro import KIM
from n_izin import kabuk
A_ = lambda s, son=False: ykel('I13', s, son)
B_ = lambda s, son=False: ykel('I14', s, son)
def T0(): return y0('I13')-1.8
def T_da(): return A_('Karaman')-.45                                                   # çadıra dalış
def T1(): return y0('I14')-1.05
def T_in(): return B_('geldi')-.15                                                         # elçinin kayığı bu kıyıya değer
def T_bin(): return B_('denizi')-.30                                                       # Musa'nın kayığı ayrılır
def T_son(): return B_('asker')-.35
KAR_ = (1230, 762)                                                                         # Karaman çadırının ağzı
KISA = [(1300, 470), (1210, 452), (1120, 446), (1062, 452)]
GUNEY = [(1062, 452), (1046, 505), (1064, 580), (1078, 660), (1130, 738), (1228, 768)]
KUZEY = [(1228, 768), (1130, 738), (1078, 660), (1064, 570), (1062, 450), (1064, 366), (1052, 330)]
ROM = [(110, -60), (170, -260), (420, -330), (700, -310), (884, -230), (930, -70), (880, 60), (724, 112), (600, 92), (440, 124), (220, 84)]          # karşı kıyı: haritaya sonradan dikilen parça
ELCI = [(930, -60), (1010, -40), (1110, 60), (1130, 180), (1128, 262)]
DONUS = [(1128, 262), (1130, 180), (1100, 60), (1010, -30), (936, -54)]
def _sabit(b):
    """Yerinde duran parçalar: beylikler, kızıl, yeşil."""
    for j, (P, col, dx, dy) in enumerate(BEY):
        M = merkez(P); b.save(); b.tasi(dx, dy); b.parca(egri(P), kar(rgb(col), rgb('c8b48e'), .42 if j != 3 else .12), 'kece', 12, 26, 11); b.dikis(egri([tuple(M+(np.array(q)-M)*.90) for q in P]), kar(rgb(col), KEMIK, .55), 14, 9, 4, .9); b.restore()
    for P, col in ((RUM, SUL), (BUR, SUL), (AMA, MEH)):
        p = egri(P); M = merkez(P); b.save(); b.tasi(0, -9); b.parca(p, col, 'kadife', 42, 34, 24)
        if col is SUL: b.save(); b.kirp(p); [gunes_(b, M[0]+dx, M[1]+dy, 25, ALTIN, rgb('7a1626'), 46, 24) for dx, dy in ((-170, -34), (-60, 24), (52, -36), (160, 22), (-172, 80), (54, 90), (-60, -100))]; b.restore()
        b.dikis(egri([tuple(M+(np.array(q)-M)*.92) for q in P]), kar(col, KEMIK, .5), 15, 10, 4.6, 1.); b.kordon(p, ALTIN, 7, h=5); b.restore()
def bursa_yesil(b, t):
    """Bursa son görüldüğünde Mehmed'indi; kızıl kollu el değince parça elin altından kızarır."""
    u = ln(t, T_el()-.02, T_el()+.75)
    if u >= 1: return
    p = egri(BUR); M = merkez(BUR); b.save()
    if u > 0: R = 330*sm(u); q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(560, 200, 1140, 700)); q.addCircle(900, 462, R); q.setFillType(skia.PathFillType.kEvenOdd); b.kirp(q)
    b.tasi(0, -9); b.parca(p, MEH, 'kadife', 46, 34, 24); b.dikis(egri([tuple(M+(np.array(q_)-M)*.92) for q_ in BUR]), kar(MEH, KEMIK, .5), 19, 10, 4.6, 1.); b.kordon(p, ALTIN, 7, h=5); b.restore()
def zemin(b, t):
    bas(b, 'hrarka', s_g._hr_arka, 1.3, pay=290); bas(b, 'uysabit', _sabit, 1.9, pay=60)
    for j, (P, col, dx, dy) in enumerate(BEY): M = merkez(P); s_g.sancakcik(b, M[0]+dx-4, M[1]+dy+34, rgb(col), t, j, 1.35 if j == 3 else 1.)
def iz(b, P, u, faz=0.):
    """Musa'nın ardında kalan sarı dikiş."""
    if u <= .01: return
    Q = np.array(ornek(P, 120)); n = max(3, int(120*u)); p = yol(Q[:n]); b.C.drawPath(p, skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=13, Color=renk((40, 20, 10), .28), AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap)); b.dikis(p, MUS, 24, 13, 8.5, 1., 2.2)
def binek(b, t, P, u, hiz, s=.34):
    """Haritanın üstünde küçük atlı Musa."""
    x, y, a = yol_nokta(P, u); yo = -1 if math.cos(a) < -.05 else 1; b.boya(daire(x, y+4, 60*s/.34, 12), (20, 6, 16), .35, 8); return x, y, yo
def atli_(b, t, x, y, yo, hiz, s=.34, **i): atli(b, 'musa', x, y+4, s, yo, t*9.5, .06+.94*hiz, .35*hiz, at_=dict(col=DORU, ortu=rgb('7a4a1c'), boyun=.05), ifade=dict(dict(bak=(.8, 0), cat=.3, goz=1.), **i), bin=dict(pelerin=rgb('c98f1e'), ruz=.3+.7*hiz), t=t)
def yon_(t, A): return 1. if not A else 1-2*sm(t, *A)
def cekil(t, a, b_): return max(0., min(1., (t-a)*(b_-t)*8/((b_-a)**2)))
def kunye(b, ad, x, y, col, t, T): b.save(); b.tasi(x, y); b.olc(.52); s_g.levha(b, ad, 0, 0, col, t, T); b.restore()
def mehmed_(b, t, kg): b.boya(daire(1386, 474, 76, 15), (20, 6, 16), .4, 9); boydan(b, 'mehmed', 1386, 470, .50, -1, dict(bak=(.75, .1), goz=1.*kirp_goz(t, kg)), t=t, kol1=((-40, 62), (-6, 104)), kol2=((44, 66), (30, 112)))
def T_el(): return A_("Süleyman'ın")+.05                                                   # kızıl kollu el kısa yolun üstüne iner
def kizil_el(b, t):
    u = sm(t, T_el()-.45, T_el()+.05)
    if u <= .01: return
    vu = 10*math.exp(-6*max(0, t-T_el()-.05))*math.sin(26*max(0, t-T_el()-.05)); q = A_('elindeydi,'); vu += 12*max(0, math.sin((t-q)*13))*(q < t < q+.48); x, y = lerp(640, 896, u), lerp(-60, 462, u)-vu; b.boya(daire(x+20, y+22, 92, 40), (20, 6, 16), .34*u, 14); K = KIM['suleyman']; kol(b, [(x-560, y-560), (x-250, y-190), (x-46, y-30)], 168, 104, K['kaf'], h=120, ten=K['y']['ten'], els=4.0, a=.12, tut=False)
def guney(b, t):
    T = T0(); a, dr, on, gu, da = T+.35, T_el()+.10, A_('uzun')+.10, A_('güneye'), T_da(); u, v = sm(t, a, dr), sm(t, on-.35, da-.02)
    cx, cy, cz = kf(t, (T, (1180, 460, 1.34)), (dr, (1070, 450, 1.72)), (on-.30, (1064, 456, 1.80)), (gu+.35, (1140, 600, 1.72)), (da, (1218, 716, 2.10)), (da+.8, (1230, 754, 2.7))); b.save(); kamera(b, cx, cy, cz); zemin(b, t); bursa_yesil(b, t)
    mehmed_(b, t, T+1.5)
    kizil_el(b, t)
    kunye(b, 'Karaman', 1304, 622, rgb('2f7a86'), t, gu-.35); iz(b, KISA, u); iz(b, GUNEY, v); du = sm(t, dr+.15, dr+.45)*(1-sm(t, on-.45, on-.2))
    if v <= 0: x, y, yo = binek(b, t, KISA, u, 1.); hz = cekil(t, a, dr)
    else: x, y, yo = binek(b, t, GUNEY, v, 1.); hz = cekil(t, on-.35, da-.10)
    d = sm(t, on-.52, on-.22); yo = -1 if d < .5 else 1                                  # kızıl sınırda durur, atını çevirir
    b.save(); b.tasi(x, y); b.olc(max(.12, abs(math.cos(math.pi*d))), 1); b.tasi(-x, -y); b.kat(1-sm(t, da-.10, da+.06)); atli_(b, t, x, y, yo, hz, .34*(1-.72*sm(t, da-.32, da+.02)), kas=.7*du, cat=.3+.4*du, bak=(.8, -.2*du)); b.restore(); b.restore(); b.restore()
def _kuzey_deniz(b):
    """Haritanın üstüne eklenen deniz: aynı mavi bez, yeni çerçeve."""
    b.tasi(0, 420); q = dik(60, -346, 1860, 104, 18); b.parca(q, rgb('82b4bb'), 'bez', 5, 10, 4); b.save(); b.kirp(q); r = _r(409)
    for i in range(64): x, y = r.uniform(60, 1860), -330+13.4*(i % 32)+r.uniform(-4, 4); b.ip(egri([(x, y), (x+16, y-9), (x+32, y), (x+48, y-9), (x+64, y)], False), rgb('4f8a9a'), 6, .7, 1.6, .3)
    b.restore(); b.dikis(yol([(70, 88), (1850, 88)]), rgb('e6f4f0'), 18, 12, 4.4, .9); b.kordon(yol([(64, 104), (64, -340), (1856, -340), (1856, 104)]), ALTIN, 9, h=4); b.kordon(yol([(38, 104), (38, -368), (1882, -368), (1882, 104)]), KIZIL, 6, met=0); b.tasi(0, -420)
def romanya(b, t, a):
    """Karşı kıyı: haritanın çerçevesini taşan gül kurusu parça; dikişi dolanır, üstünde konağı ve beyi."""
    u = sm(t, a, a+.55); M = merkez(ROM)
    if u <= .01: return
    b.save(); b.tasi(0, -46*(1-u)); b.kat(u) if u < 1 else b.save(); p = egri(ROM); b.parca(p, rgb('b8727c'), 'kece', 40, 30, 16); b.dikis(egri([tuple(M+(np.array(q)-M)*.93) for q in ROM]), rgb('f3dcc8'), 15, 10, 4.6, 1.); b.kordon(p, ALTIN, 6, h=5)
    for x, y, w, h in ((270, -84, 92, 96), (350, -84, 62, 146)): b.parca(dik(x, y-h, x+w, y, 4), rgb('efe0c2'), 'keten', 50, 12, 8, dokuH=.4); b.parca(yol([(x-10, y-h+4), (x+w/2, y-h-46), (x+w+10, y-h+4)], True), rgb('5a4a6a'), 'kadife', 56, 10, 7); b.parca(dik(x+w*.36, y-h+22, x+w*.62, y-h+50, 5), rgb('4a3040'), 'bez', 58, 4, -3)
    b.restore(); b.restore()
def T_ce(): return B_("Musa'ya")-.10                                                       # kızıl kol çekilir, bey Musa'ya döner
def bey_(b, t, a):
    """Romanya beyi: kızıl kol uzanınca geri çekilir, sonra yerine döner ve karşı kıyıya el eder."""
    u = sm(t, a, a+.55)
    if u <= .6: return
    c = T_ce(); so = T_son()+.30; ur = sm(t, T_uz()+.45, T_uz()+.75)*(1-sm(t, c+.10, c+.70)); ge = sm(t, c+.10, c+.80); el = sm(t, B_('Gelsin')-.35, B_('Gelsin'))*(1-sm(t, B_('Gelsin')+1.1, B_('Gelsin')+1.6)); w = math.sin((t-B_('Gelsin'))*11)*el; g = sm(t, so-.2, so+.2); x = 790+34*ur-180*ge+2.5*ur*math.sin(t*23); h = max(el, g); h_ = 6*abs(math.sin(math.pi*ge))
    b.boya(daire(x, 2, 76, 14), (20, 6, 16), .4*u, 9); v = sm(u, .6, 1); b.save(); b.olc(1, .04+.96*v+.10*math.sin(math.pi*v)); boydan(b, 'eflak', x, -h_, .56, 1 if (ur < .5 or ge > .3) else -1, dict(bak=(.85, .1+.4*ur), gul=1.1*sm(t, c+.5, c+.9)+1.0*g, cat=-.5*ur, kas=.9*ur+.3*el, goz=(1.+.35*ur)*kirp_goz(t, a+1.6, c+1.9, so+.6)), t=t, kol1=((-46, 62-50*g), (-22-66*g, 104-130*g)), kol2=((44+14*h, 66-60*h), (30+(50-22*w)*h, 112-(128+10*w)*h))); b.restore()
def kayik_(b, t, P, u, col, s=.62):
    """Yelkeni sahibinin renginde kayık; ardında köpük."""
    x, y, a = yol_nokta(P, u); Q = np.array(ornek(P, 60)); n = int(60*u)
    if n > 4: b.dikis(yol(Q[max(0, n-16):n-1]), rgb('e6f4f0'), 18, 12, 6, .8, 2.)
    b.save(); b.tasi(x, y+3*math.sin(t*4)); yo = 1 if math.cos(a) > 0 else -1; b.olc(yo*s, s); b.don(.05*math.sin(t*3.1)); b.C.drawPath(daire(0, 34, 84, 16), _p(Color=renk((0, 0, 20), .35), MaskFilter=bul(9))); b.parca(egri([(-86, -8, 's'), (-40, 0), (40, 0), (96, -20, 's'), (64, 36), (-56, 36)]), rgb('8a5a34'), 'iplik', 70, 14, 12); b.kordon(egri([(-86, -8), (-40, 0), (40, 0), (96, -20)], False), rgb('d8b27a'), 6, h=5); b.parca(serit(np.linspace([4, 0], [4, -150], 6), 8), rgb('6a3d20'), 'iplik', 74, 4, 4); sis = 6*math.sin(t*2.3); b.parca(egri([(8, -146, 's'), (64+sis, -100), (74+sis, -40), (10, -24, 's')]), col, 'atlas', 84, 20, 18); b.parca(egri([(0, -140, 's'), (-34, -90), (-44, -34), (0, -26, 's')]), kar(col, KEMIK, .25), 'atlas', 80, 14, 12); b.restore()
def T_uz(): return B_('beyi')-.05                                                          # Süleyman'ın kolu uzar
def uzanan(b, t):
    """Kısa yolu kapatan el, bu kez denizin öte yanına: kol uzadıkça uzar, parmaklar beyin kıyısına değer."""
    u = sm(t, T_uz(), T_uz()+.80)*(1-sm(t, T_ce(), T_ce()+.60))
    if u <= .01: return
    dn = sm(t, T_ce(), T_ce()+.34); x, y = lerp(506, 676, u), lerp(lerp(204, 222, dn), 62, u)+118*dn*math.sin(math.pi*min(1, u*1.05))+4*math.sin(t*9)*sm(t, T_uz()+.8, T_uz()+1.);     # çekilirken el aşağı iner, havada açık el kalmaz
    K = KIM['suleyman']; b.boya(serit(ornek([(470, 232), (lerp(490, 586, u), lerp(240, 206, u)), (x+6, y+22)], 20), 34), (20, 6, 16), .30*u, 10); kol(b, [(456, 206), (lerp(484, 580, u), lerp(lerp(222, 236, dn), 176, u)+58*dn*math.sin(math.pi*min(1, u*1.05))), (x-26, y+26)], 46, 42, K['kaf'], h=70, ten=K['y']['ten'], els=1.75, a=lerp(-.75, .9, dn*(1-u)), tut=False)
def kuzey_sabit(b, t, a):
    from s_e1 import gen
    gen(b, 'kzdeniz', _kuzey_deniz, 1960, 560, 1.7, 0, -420); romanya(b, t, a); c = T_ce(); d = sm(t, c+.2, c+.8); k = sm(t, T_uz(), T_uz()+.3)*(1-d)                 # uzanan kolu ayrı çizilir, bedendeki kol onun altında kalır
    b.boya(daire(456, 396, 76, 15), (20, 6, 16), .4, 9); boydan(b, 'suleyman', 430, 392, .50, 1, dict(bak=(lerp(.75, .7, d), lerp(-.4, .55, d)), kas=.5*k, goz=kirp_goz(t, a+.8, c+1.2)), t=t, kol1=((-40, 62), (-6, 104)), kol2=None if T_uz()+.05 < t < c+.54 else ((44, 66), (30, 112)))
def sancaklar_(b, t):
    """Kıyının ardından kalkan sarı sancaklar."""
    asl = B_('asker')
    for i, (x, y) in enumerate(((560, -96), (916, -150), (640, -150), (846, -176), (700, -196), (770, -210))):
        u = ln(t, asl+.10+.13*i, asl+.45+.13*i); u = 0 if u <= 0 else 1+.35*math.sin(math.pi*min(1, u))*(1-u)-(1-min(1, u))**2
        if u > .02: h = (176, 132, 150, 122, 106, 92)[i]*u; w = 6*math.sin(t*4.2+i); b.parca(serit(np.linspace([x, y], [x, y-h], 8), 7), rgb('6a4024'), 'iplik', 12, 4, 5, aci=1.57); b.parca(egri([(x+3, y-h, 's'), (x+46, y-h+6+w), (x+100, y-h+12-w, 's'), (x+62, y-h+30), (x+98, y-h+52+w, 's'), (x+46, y-h+48-w), (x+3, y-h+56, 's')]), MUS, 'atlas', 16, 10, 8)
def karsila(b, t):
    """Musa karşı kıyıda, beyin yanında."""
    so = T_son()+.30; m = sm(t, so, so+.35)
    if m > 0: b.kat(m); b.boya(daire(780, 9, 72, 14), (20, 6, 16), .4, 9); b.save(); b.tasi(780, 6-34*math.sin(math.pi*m)); boydan(b, 'musa', 0, 0, .56, -1, dict(bak=(.8, .1), gul=2.0, cat=-.2, goz=1.05*kirp_goz(t, so+1.1)), t=t, kol1=((-40, 62), (-6, 104)), kol2=((44, 66), (30, 112))); b.restore(); b.restore()
def T_kp(): return B_('arka')-.10                                                          # Süleyman'ın ardındaki kapı
TEYEL = [(736, 34), (742, 100), (716, 150), (628, 190), (586, 214)]
def arka_kapi(b, t):
    """Kızıl toprağın kuzey kenarında küçük bir kapı: Süleyman kısa yola bakarken ardında aralanır."""
    k = T_kp(); u = sm(t, k-.30, k+.10); ac = sm(t, k+.30, k+.95)
    iz(b, TEYEL, sm(t, B_('O kıyı')-.05, k))
    if u <= .02: return
    o = u+.30*math.sin(math.pi*u)*(1-u); b.save(); b.tasi(560, 262); b.boya(daire(4, 2, 62, 13), (20, 6, 16), .4*u, 8); b.olc(o, o); P = egri([(-50, 0, 's'), (-50, -78), (-34, -118), (0, -138, 's'), (34, -118), (50, -78), (50, 0, 's')]); b.parca(P, rgb('efe0c2'), 'keten', 70, 16, 10, dokuH=.4); b.kordon(P, ALTIN, 5); I = egri([(-34, 0, 's'), (-34, -72), (-22, -100), (0, -114, 's'), (22, -100), (34, -72), (34, 0, 's')]); b.parca(I, kar(rgb('3a1c22'), rgb('ffcf6a'), .85*ac), 'atlas', 74, 6, -5); b.isik(daire(0, -54, 74), (255, 200, 90), .42*ac, 26)
    w = 68*max(.10, 1-.90*ac); q = egri([(-34, 0, 's'), (-34, -72), (-34+w*.18, -100), (-34+w*.5, -114, 's'), (-34+w*.82, -100), (-34+w, -72), (-34+w, 0, 's')]); b.parca(q, rgb('6e4526'), 'iplik', 90, 12, 9, aci=1.57); b.parca(daire(-34+w*.8, -50, 5.5), ALTIN, 'sirma', 100, 5, 5); b.restore()
def kuzey(b, t):
    """Tek plan: çadırdan denize, elçinin kayığı, uzanan kol, çağrı, arka kapı, sarı yelken."""
    T = T1(); ka, el, ro, ge = B_("Karadeniz'in"), B_('kıyısından,')-.35, B_("Romanya'dan"), T_in(); a = T_bin(); so = T_son(); ce = T_ce(); gl = B_('Gelsin')
    cx, cy, cz = kf(t, (T+.92, (1230, 754, 2.4)), (ka+.38, (1180, 200, 1.30)), (el+.2, (950, 64, 1.36)), (ro+.3, (900, 54, 1.38)), (ge, (980, 46, 1.44)), (T_uz()-.35, (930, 44, 1.44)), (T_uz()+.55, (720, 24, 1.50)), (ce+.15, (712, 18, 1.53)), (gl+.10, (790, -12, 1.66)), (gl+.60, (790, -10, 1.67)), (T_kp()+.1, (720, 36, 1.53)), (a-.15, (718, 34, 1.55)), (a+.85, (930, 50, 1.42)), (so+.25, (880, 10, 1.54)), (so+2.2, (780, -50, 1.88)))
    b.save(); kamera(b, cx, cy, cz); zemin(b, t); kuzey_sabit(b, t, el); arka_kapi(b, t); uzanan(b, t); mehmed_(b, t, a+.9 if t > a else ka+.9)
    ((b.kat(sm(t, ka-.15, ka+.55)*(1-sm(t, T_uz()-.40, T_uz()-.05))), yazi(b, 'Karadeniz', 1330, -40, 112, rgb('eef6f2'), 1., 'atlas', 16, kont=rgb('2f6a80')), b.restore()) if t < T_uz() else None); kunye(b, 'Romanya', 420, 8, rgb('9a4a58'), t, ro-.30)
    u = sm(t, el+.35, ge); v = sm(t, el+.05, el+.45)*(1-sm(t, a-.70, a-.40)); ((b.kat(v), kayik_(b, t, ELCI, u, rgb('c98a92'), .62*(.6+.4*v)), b.restore()) if v > 0 else None)
    u = sm(t, a-.25, so+.35); (iz(b, KARA, sm(t, a-1.0, a-.05)) if t > a-1.0 else None); ((b.kat(sm(t, a-.70, a-.40)), kayik_(b, t, DONUS, u, MUS, lerp(.62, .70, sm(t, a-.70, a-.30))), b.restore()) if t > a-.70 else None); sancaklar_(b, t); bey_(b, t, el); karsila(b, t); b.restore()
KARA = [(1228, 768), (1130, 738), (1078, 660), (1064, 570), (1072, 450), (1110, 370), (1126, 290)]
def sahne(t, S): b = Bez(S); guney(b, t); return b, s_g.HARITA, None
def sahne2(t, S): b = Bez(S); kuzey(b, t); return b, s_g.HARITA, None
kare = kareci(sahne); kare2 = kareci(sahne2)
