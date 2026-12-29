"""I14'ün ortası: karşı kıyının elçisi Karaman'ın sofrasında bezini açar. Bezde beyi, kızı ve kızın yanında sarı teyelli boş bir yer: filmde ilk kez bir boş yer birini bekliyor."""
from ortak import *
from yardim import *
from s_h import kf
import n_fener, s_l
from beyler_ import bos_yer
from kadro import sac, arka_sac
KE = lambda s, son=False: ykel('I14', s, son)
def T0(): return KE("Musa'ya")-.60
def T_ac(): return KE("Musa'ya")+.12                                                        # bez açılır
def T_gel(): return KE('Gelsin,')-.10
def T_kiz(): return KE('kızımı')-.05
def T_as(): return KE('Asıl')-.05                                                          # Musa'nın cevabı (Neşrî: "asıl maksûd dahi buydu")
def T_bu(): return KE('buydu.')+.05                                                       # eli boş yere değer
GUL = rgb('b8727c')
BX0, BX1, BY0, BY1 = 610, 1410, 508, 858
EX = 1010                                                                                  # elçi                                                   # açık bezin yeri
def gelin(b, x, y, s, t):
    """Beyin kızı: örtüsü, inci dizili başlığı, önüne düşen iki örgüsü; yanındaki boş yere bakar."""
    k = T_kiz(); d = sm(t, k, k+.3); S_ = rgb('8a4a2a'); b.save(); b.tasi(x, y); b.olc(-s, s)
    b.parca(egri([(-196, 420, 's'), (-186, 226), (-110, 146), (0, 128), (110, 146), (186, 226), (196, 420, 's')]), rgb('4f8a7a'), 'kadife', 30, 30, 20); b.kordon(egri([(-60, 150), (0, 250), (60, 150)], False), ALTIN, 7)
    yuz(b, 0, 4, .90, sakalt='yok', biyik=0, ten=rgb('f2ccb0'), en=.94, burun=.60, sakal=S_, kasr=rgb('6a3a22'), gozr=rgb('4f7a5a'), goz=1.20*kirp_goz(t, k-1.1, k+.95), bak=(lerp(-.2, .9, d), .05), kas=.3+.4*d, gul=.8+1.5*d, dudak=(200, 84, 88), tohum=33, kulak=False)
    ic_ = egri([(0, -92), (50, -80), (64, -34), (66, 20), (54, 66), (22, 94), (-10, 96), (-42, 76), (-62, 30), (-66, -30), (-52, -80)]); dis = egri([(0, -150), (84, -124), (112, -50), (108, 40), (122, 120), (150, 196), (74, 214), (0, 178), (-74, 214), (-150, 196), (-122, 120), (-108, 40), (-112, -50), (-84, -124)]); o_ = skia.Op(dis, ic_, skia.PathOp.kDifference_PathOp); b.parca(egri([(-70, -60), (-40, -104), (0, -112), (40, -104), (70, -60), (36, -84), (0, -70), (-34, -86)]), S_, 'iplik', 42, 12, 8, aci=.6); b.parca(o_, rgb('d98f84'), 'atlas', 44, 18, 12); [b.kivrim(P, 10, 8, o_) for P in ([(-92, -40), (-88, 60), (-30, 150)], [(92, -40), (90, 60), (34, 150)], [(-60, 110), (0, 142), (60, 110)])]; b.kordon(ic_, ALTIN, 3.6, h=4)
    for z in (-1, 1): Q = ornek([(z*70, 172), (z*86, 240), (z*78, 330)], 12); b.parca(serit(Q, np.linspace(38, 24, 12)), S_, 'iplik', 56, 13, 9, aci=1.4); [b.dikis(yol([Q[i]+[-16, 0], Q[i]+[16, 6]]), kar(S_, SIYAH, .4), 60, 7, 3) for i in range(2, 11, 2)]
    g = egri([(-104, -70), (-66, -108), (0, -120), (66, -108), (104, -70), (96, -104), (58, -156), (0, -176), (-58, -156), (-96, -104)]); b.parca(g, GUL, 'kadife', 60, 14, 10); b.kordon(g, ALTIN, 5); [b.parca(daire(-78+31.2*i, -102-24*math.cos((i-2.5)*.58), 8), FIL, 'atlas', 70, 7, 8) for i in range(6)]; b.restore()
def bez_(b, t):
    """Elçinin iki eli arasında açılan gül kurusu bez."""
    u = sm(t, T_ac()-.25, T_ac()+.40); y1_ = lerp(BY0+46, BY1, u); s_ = 5*math.sin(t*1.9); p = egri([(BX0, BY0, 's'), (EX, BY0+16), (BX1, BY0, 's'), (BX1+4+s_*.4, (BY0+y1_)/2), (BX1-4, y1_, 's'), (1210, y1_+8+s_), (EX, y1_+2), (810, y1_+8-s_), (BX0+4, y1_, 's'), (BX0-4-s_*.4, (BY0+y1_)/2)]); b.C.drawPath(p, _p(Color=renk((20, 6, 6), .5), MaskFilter=bul(20))); b.parca(p, rgb('ead9b6'), 'keten', 140, 20, 10, dokuH=.7); b.save(); b.kirp(p)
    b.parca(dik(BX0-20, BY0-20, BX1+20, BY0+34), GUL, 'kadife', 146, 8, 5); b.parca(dik(BX0-20, y1_-26, BX1+20, y1_+30), GUL, 'kadife', 146, 8, 5); b.dikis(yol([(BX0+10, BY0+44), (BX1-10, BY0+44)]), rgb('9a4a58'), 16, 10, 4); b.dikis(yol([(BX0+10, y1_-36), (BX1-10, y1_-36)]), rgb('9a4a58'), 16, 10, 4)
    e = sm(t, T_ac()+.05, T_ac()+.5)
    if e > .02:
        gu = sm(t, T_gel()-.1, T_gel()+.25); yarim(b, 'eflak', 1262, 694, .56, -1, .03*math.sin(t*1.1), uz=300, bak=(.8, .1), gul=1.2+1.2*gu, kas=.3+.4*gu, agiz=.4*konus(t, T_gel(), KE('vereyim')+.5), goz=kirp_goz(t, T_gel()+.9)); gelin(b, 1012, 690, .62, t)
        ip = sm(t, T_ac()+.35, T_gel()+.55); bos_yer(b, 764, 726, .60, ip, rgb('d9a21e'), 300, 1.5)
        ka = .5+.5*math.sin(t*5.2); b.isik(daire(764, 716, 110), (255, 206, 90), (.10+.14*ka)*sm(t, T_kiz(), T_kiz()+.4)+.34*sm(t, T_bu(), T_bu()+.4), 46)
    b.restore(); b.kordon(p, ALTIN, 6, h=6)
    b.parca(serit(ornek([(BX0-34, BY0-2), (EX, BY0+12), (BX1+34, BY0-2)], 20), 26), rgb('8a5a34'), 'iplik', 160, 11, 9); [b.parca(daire(x, BY0-2, 17), ALTIN, 'sirma', 166, 10, 8) for x in (BX0-36, BX1+36)]
def kam(t): return kf(t, (T0()-.3, (980, 560, 1.08)), (T_ac()+.35, (980, 556, 1.07)), (T_gel()-.15, (930, 590, 1.24)), (T_kiz()+.1, (760, 610, 1.62)), (KE('Kronik,')-.1, (752, 612, 1.66)), (T_as()-.2, (566, 556, 1.86)), (T_bu(), (590, 570, 1.84)), (T_bu()+1.6, (764, 612, 1.86)))
def sofra(b, t):
    cx, cy, z = kam(t); b.save(); kamera(b, cx, cy, z); bas(b, 'foda2', n_fener._oda2, 1.2, pay=170); g, k = T_gel(), T_kiz(); sas = sm(t, k, k+.3)
    # elçi ortada, ayakta
    eg = .05*sm(t, T0(), T0()+.4)*(1-sm(t, T0()+.7, T0()+1.0)); K = KIM['haberci']; [kol(b, [(EX+zz*120, 440), (EX+zz*270, 530), (EX+zz*376, BY0-6)], 92, 60, K['kaf'], h=40, ten=K['y']['ten'], els=.01, tut=True) for zz in (-1, 1)]; yarim(b, 'haberci', EX, 268+3*math.sin(t*1.5), .92, 1, eg, uz=700, bak=(-.5+.2*math.sin(t*.8), .3), kas=.4, gul=1.4, goz=kirp_goz(t, T0()+1.2, g+.4), agiz=.25*konus(t, T_ac()+.2, g-.2))
    yarim(b, 'musa', 372, 480+4*math.sin(t*1.6), .92, 1, -.05*sas, uz=560, bak=(.92, .25), cat=.05-.3*sas, kas=.2+.4*sas, gul=1.2*sm(t, k+.5, k+.9)+1.2*sm(t, T_as()-.4, T_as()), agiz=.28*sas*(1-sm(t, k+.5, k+.9))+.55*konus(t, T_as(), T_bu()+.30), goz=(1.+.22*sas*(1-sm(t, k+.9, k+1.4)))*kirp_goz(t, T0()+1.5, g+.2, T_as()-.5)); yarim(b, 'karaman', 1610, 466+4*math.sin(t*1.4+1), .92, -1, .04*math.sin(t*1.1+2), uz=560, bak=(.85, .3), kas=.35+.3*sas, cat=0, gul=2.0, goz=.95*kirp_goz(t, T0()+.9, g+.8))
    p = egri([(150, 850, 's'), (400, 820), (960, 810), (1520, 820), (1770, 850, 's'), (1830, 1240, 's'), (90, 1240, 's')]); b.parca(p, rgb('e8dcc0'), 'keten', 86, 26, 16, dokuH=.6); b.dikis(egri([(176, 882), (420, 854), (960, 844), (1500, 854), (1744, 882)], False), rgb('a8502c'), 18, 12, 5)
    from s_i import sahan
    sahan(b, 1690, 860, 112, 0, t); bez_(b, t); fener(b, 1500, 742, 1.7, 1.)
    [el(b, EX+zz*380, BY0+2, (math.pi/2-.3 if zz > 0 else math.pi/2+.3), 1.9, K['y']['ten'], True, 176) for zz in (-1, 1)]
    # Musa'nın eli: "ben mi?"
    uz_ = sm(t, KE('istediğim')-.1, T_bu()); hx, hy = lerp(lerp(260, 372, sas), 628, uz_), lerp(lerp(1000, 800, sas), 742, uz_)
    if sas > .01: kol(b, [(lerp(270, 280, uz_), lerp(830, 650, uz_)), (lerp(262, 424, uz_), lerp(962, 836, uz_)), (hx, hy)], 96, 62, KIM['musa']['kaf'], h=150, ten=KIM['musa']['y']['ten'], els=1.9, tut=False, a=lerp(-.9, -.25, uz_))
    b.isik(daire(1500, 800, 200), (255, 176, 84), .26, 80); b.restore(); return cx, cy, z
def yer_k(t):
    cx, cy, z = kam(t); return tuple(round(v) for v in ((764-190-cx)*z+960, (612-cy)*z+540, (764+190-cx)*z+960, (612+214-cy)*z+540))
def sahne(t, S):
    b = Bez(S); cx, cy, z = sofra(b, t); ti = 1+.05*math.sin(t*11)*math.sin(t*3.7); f = lambda x, y: ((x-cx)*z+960, (y-cy)*z+540); L = dict(n_fener.F_L, ort=(.24, .20, .25), nok=[(*f(1500, 770), 240*z, 900*z, tuple(1.0*ti*v for v in (1.0, .62, .28))), (*f(900, 520), 320*z, 900*z, tuple(.42*v for v in (1.0, .72, .42)))]); return b, L, None
kare = kareci(sahne)
