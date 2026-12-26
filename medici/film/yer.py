"""Mekânlar ve eşya: Floransa, İstanbul, deniz, gemi, madalyon."""
from figur import *; from figur import _p
def R(s): return np.random.default_rng(s)
def ufuk(taslar, y0, y1, s=1, egim=0., x0=-60, x1=1980):
    """gökyüzü ya da yer: yatay, dalgalı kesilmiş taş kuşaklar"""
    n = len(taslar); r = R(s); X = np.linspace(x0, x1, 9); K = [np.stack([X, y0+(y1-y0)*i/n+(r.random(9)-.5)*(y1-y0)/n*.75*(0 < i < n)+egim*(X-960)], -1) for i in range(n+1)]; O = []
    for i in range(n): a, b = egri(K[i], False, 8), egri(K[i+1], False, 8); O.append(Parca(np.vstack([a, b[::-1]]), taslar[i][0], s*10+i, .05, 1.3, taslar[i][1], (1.57, .22, .12), dikis=.9))
    return O
def servi(x, y, h, s=1, tas='yesil'): w = h*.16; return [_p([(x-w*.6, y), (x-w, y-h*.32), (x-w*.62, y-h*.72), (x, y-h), (x+w*.62, y-h*.72), (x+w, y-h*.32), (x+w*.6, y)], tas, s, -.12, (.2, .5, .25), dikis=.7), Parca(serit([(x-w*.2, y-h*.1), (x-w*.25, y-h*.5), (x, y-h*.88)], (.5, 3, .5), 6), tas, s+1, ton=.18, dikis=0)]
def ev(x, y, w, h, s=1, duvar='siena', dam='tugla', ton=0., cam=True, isik=False):
    r = R(s); O = [Parca(kutu(x, y-h, w, h), duvar, s, .1, .7, ton-.1*r.random(), (.2, .3, .1), dikis=.7), Parca(A((x-w*.07, y-h), (x+w*1.07, y-h), (x+w*.90, y-h-w*.20), (x+w*.10, y-h-w*.20)), dam, s+1, .1, .7, ton-.08, (1.57, .25, .1), dikis=.7)]
    if cam:
        nx, ny = max(1, int(w//26)), max(1, int(h//44))
        for i in range(nx):
            for j in range(ny): O.append(Parca(kemer(x+w*(i+.5)/nx, y-h+h*(j+.62)/ny+6, 8.5, 17), 'altin' if isik and r.random() < .5 else 'kara', s+9+i*7+j, dikis=.5, ton=.05))
    return O
def kubbe(x, y, r, s=1, dam='tugla', kab='fildis', g=0., yarim_=False):
    """Floransa'nın kubbesi: sekiz dilim, beyaz kaburga, fener"""
    O = []; U = np.linspace(0, .70 if yarim_ else 1, 16)*1.42; f = lambda v: np.stack([x+r*v*np.cos(U)**.80, y-np.sin(U)*r*1.24], -1); V = [-1, -.72, -.26, .26, .72, 1]
    for i in range(5): O.append(Parca(np.vstack([f(V[i]), f(V[i+1])[::-1]]), dam, s+i, .2+i*.3, .8, g+[.10, .06, 0, -.16, -.32][i], (.1, .2, .08), dikis=.8))
    O += [Parca(serit(f(v)[::3], (r*.062, r*.03), 5), kab, s+10+i, ton=g-.05*i, dikis=.6) for i, v in enumerate(V)]
    if yarim_:      # 1433: kubbe daha kapanmadı; tepesinde ahşap iskele
        yt = y-math.sin(.994)*r*1.24; w = r*math.cos(.994)**.80; iz = [Parca(kutu(x-w*1.12, yt-7, w*2.24, 9), 'agac', s+20, ton=.10, dikis=.6), Parca(kutu(x-w*.86, yt-r*.24, w*1.72, 7), 'agac', s+21, ton=.05, dikis=.6)]
        return O+[Parca(kutu(x+q*w*.78-4, yt-r*.34, 8, r*.34), 'agac', s+22+i, ton=.0, dikis=.6) for i, q in enumerate((-1, -.5, 0, .5, 1))]+[Parca(serit([(x-w*.78, yt-6), (x-w*.40, yt-r*.22)], 5, 3), 'agac', s+28, ton=-.1, dikis=.5), Parca(serit([(x+w*.40, yt-6), (x+w*.78, yt-r*.22)], 5, 3), 'agac', s+29, ton=-.1, dikis=.5)]+iz
    t = y-r*1.225; O += [Parca(kutu(x-r*.13, t-r*.04, r*.26, r*.06), kab, s+20, dikis=.6), Parca(kutu(x-r*.085, t-r*.24, r*.17, r*.21), kab, s+21, yon=(0, .4, .1), dikis=.6), Parca(kutu(x-r*.02, t-r*.21, r*.04, r*.15), 'kara', s+22, dikis=.3), Parca(A((x-r*.11, t-r*.24), (x+r*.11, t-r*.24), (x, t-r*.42)), kab, s+23, ton=-.1, dikis=.6), Parca(daire(x, t-r*.45, r*.04), 'altin', s+24, dikis=.5)]
    return O
def duomo(x, y, k=1., s=300, yarim_=False):
    """katedral: gövde, tambur, kubbe, çan kulesi. x: kubbe ortası, y: yer"""
    O = [Parca(kutu(-300, -170, 330, 170), 'fildis', s, .1, .9, -.05, (.3, .3), dikis=.9), Parca(A((-310, -170), (30, -170), (30, -200), (-292, -200)), 'tugla', s+1, .1, ton=-.1, dikis=.8), Parca(kutu(-270, -250, 260, 54), 'fildis', s+2, .1, .9, .02, dikis=.8), Parca(A((-280, -250), (0, -250), (0, -276), (-262, -276)), 'tugla', s+3, .1, ton=.02, dikis=.8)]
    for i in range(5): O += [Parca(kutu(-284+i*62, -150, 6, 150), 'yesil', s+4+i, dikis=.4), Parca(kemer(-250+i*62, -44, 20, 78, .8), 'gece', s+10+i, dikis=.6), Parca(daire(-240+i*54, -222, 11), 'yesil', s+16+i, dikis=.5)]
    O += [Parca(kutu(-30, -270, 190, 270), 'fildis', s+22, .1, .9, -.02, (.2, .3, .1), dikis=.9), Parca(kutu(-118+4, -330, 236-8, 66), 'fildis', s+23, .1, .9, .05, (.1, .3, .1), dikis=.9)]+[Parca(kutu(-22+i*46, -262, 6, 262), 'yesil', s+24+i, dikis=.4) for i in range(4)]+[Parca(daire(-78+i*52, -298, 15), 'gece', s+30+i, dikis=.6) for i in range(4)]
    O += T(yarim(66, 'tugla', s+36), tasi(-60, -150))+T(yarim(74, 'tugla', s+40), tasi(150, -150))+[Parca(kutu(80, -152, 140, 152), 'fildis', s+44, .1, .9, -.1, (.1, .35), dikis=.9)]+[Parca(kemer(104+i*46, -30, 18, 72, .8), 'gece', s+45+i, dikis=.6) for i in range(3)]
    O += kubbe(0, -330, 128, s+50, yarim_=yarim_)
    for j in range(6): h = 78; O += [Parca(kutu(-392, -h*(j+1), 74, h), 'fildis', s+80+j, .1, .8, -.03*(j % 2), (.1, .35, .1), dikis=.8), Parca(kutu(-392, -h*(j+1), 74, 7), 'mercan' if j % 2 else 'yesil', s+90+j, dikis=.4, ton=-.2), Parca(kemer(-355, -h*j-13, 24 if j > 2 else 14, 48, .8), 'gece', s+100+j, dikis=.5)]
    return T(O+[Parca(kutu(-398, -482, 86, 14), 'fildis', s+110, dikis=.7)], tasi(x, y)@olc(k))
def yarim(r, tas, s, n=4): a = np.linspace(math.pi, 2*math.pi, n+1); return [Parca(np.vstack([[r*math.cos((a[i]+a[i+1])/2)*.0, 0], daire(0, 0, r, r*.8, 7, a[i], a[i+1]*1.0+1e-9)]), tas, s+i, ton=.08-.12*i, dikis=.7) for i in range(n)]
def vecchio(x, y, k=1., s=500):
    """şehir sarayı ve kulesi"""
    O = [Parca(kutu(-90, -220, 200, 220), 'paesina', s, .1, .8, -.05, (.1, .35, .1), dikis=.9), Parca(kutu(-102, -252, 224, 34), 'paesina', s+1, .1, .8, .06, dikis=.8), Parca(kutu(-30, -430, 46, 180), 'paesina', s+2, .1, .8, .02, (.1, .4, .1), dikis=.9), Parca(kutu(-38, -468, 62, 40), 'paesina', s+3, .1, .8, .08, dikis=.8), Parca(A((-26, -496), (12, -496), (-7, -548)), 'yesil', s+4, dikis=.7)]+[Parca(kutu(-24+i*26, -496, 7, 30), 'paesina', s+5+i, dikis=.4) for i in range(2)]
    O += [Parca(kutu(-100+i*25, -268, 15, 17), 'paesina', s+8+i, .1, dikis=.6, ton=.03) for i in range(9)]+[Parca(kutu(-37+i*17, -482, 10, 15), 'paesina', s+18+i, .1, dikis=.5) for i in range(4)]
    return T(O+[Parca(kemer(-62+i*48, -118, 20, 46), 'gece', s+22+i, dikis=.6) for i in range(4)]+[Parca(kemer(-10, 0, 44, 78), 'agac', s+27, ton=-.2, dikis=.7)], tasi(x, y)@olc(k))
def floransa(gun=1., yarim_=False):
    O = ufuk([('gok', .02), ('gok', .12), ('kalsedon', -.05), ('siena', .10)], -20, 640, 11)+[_p([(-60, 640), (180, 520), (420, 575), (760, 505), (1100, 570), (1450, 490), (1760, 560), (1980, 500), (1980, 900), (-60, 900)], 'malakit', 21, -.18, (1.57, .4, .1), n=8, dikis=.9), _p([(-60, 720), (260, 640), (640, 690), (980, 640), (1380, 690), (1980, 620), (1980, 1000), (-60, 1000)], 'yesil', 22, .02, (1.57, .4, .15), n=8, dikis=.9)]
    r = R(5); D = ['siena', 'paesina', 'fildis', 'siena', 'tugla']
    for i in range(17): x = -40+i*122+r.random()*40; O += ev(x, 850+r.random()*18, 74+r.random()*50, 74+r.random()*70, 600+i*20, D[int(r.random()*5)], ton=-.06)
    O += vecchio(1330, 880, 1.02)+duomo(840, 900, 1.12, yarim_=yarim_)
    for i in range(15): x = -30+i*138+r.random()*50; O += ev(x, 985+r.random()*14, 92+r.random()*54, 84+r.random()*56, 1000+i*20, D[int(r.random()*5)], ton=.04)
    O += [q for i, (x, h) in enumerate([(120, 200), (178, 150), (1610, 190), (1672, 230), (1740, 160), (470, 130)]) for q in servi(x, 990, h, 1400+i*3)]
    return O+ufuk([('deniz', .05), ('deniz', -.12)], 980, 1140, 31)
def dalga(t, y0, y1, n=5, s=70, hiz=60., gen=26., tas='deniz'):
    """deniz: her kuşak ayrı taş, kuşaklar kayar"""
    O = []; X = np.linspace(-80, 2000, 53)
    for i in range(n):
        u = i/n; y = y0+(y1-y0)*u**1.3; L = 250+u*330; a = gen*(.35+u); f = lambda X, k=0: y+a*np.sin((X+t*hiz*(1+u)*(1 if i % 2 else .7))/L*6.283+i*1.7)*.5+a*.25*np.sin((X-t*hiz*.5)/L*14+i); T_ = np.stack([X, f(X)], -1); p = Parca(np.vstack([T_, [(2000, y1+200), (-80, y1+200)]]), tas, s+i, .03, 1.2, .10-.26*u, (1.57, .3, .18), dikis=.9); p.D = tasi(-(t*hiz*(1+u)*(1 if i % 2 else .7)), 0)@p.D; O.append(p)
        for j in range(3): x = ((j*760+i*310-t*hiz*(1+u)*(1 if i % 2 else .7)*1.0) % 2400)-200; q = np.linspace(x, x+120+90*u, 9); O.append(Parca(serit(np.stack([q, f(q)+7+5*u], -1), (.4, 5+6*u, .4), 4), 'kalsedon', s+20+i*3+j, ton=.2, dikis=.25))
    return O
def gemi(k=1., yel=1., s=800, arma='kizil'):
    """tek direkli büyük yelkenli; su hattı (0,0), burun sola"""
    Y = yel; O = [Parca(serit([(6, -30), (4, -330)], (13, 7), 4), 'agac', s, 1.5, ton=.05, dikis=.7), Parca(serit([(120, -60), (126, -200)], (9, 5), 4), 'agac', s+1, 1.5, dikis=.7), Parca(serit([(-128, -50), (-206, -118)], (9, 4), 4), 'agac', s+2, dikis=.6)]
    for i in range(5):   # büyük yelken: dikey diliş
        x0, x1 = -92+i*39, -53+i*39; b = lambda x, v: x-Y*46*math.sin(math.pi*v)*(1+.25*math.cos((x+92)/195*3.14)); q = np.linspace(0, 1, 9); O.append(Parca(np.vstack([[(b(x0*(.86+.14*v), v), -300+v*215) for v in q], [(b(x1*(.86+.14*v), v), -300+v*215) for v in q[::-1]]]), 'fildis', s+3+i, 1.5, .8, .10-.09*abs(i-1), (.1, .35, .15), dikis=.7))
    O += [Parca(serit([(-92, -302), (4, -308), (100, -302)], (6, 10, 6), 6), 'agac', s+9, dikis=.6)]
    O += [Parca(np.array([(66, -196), (176, -206), (164-Y*26, -150), (152-Y*10, -88), (84-Y*30, -92), (72-Y*28, -146)], float), 'fildis', s+10, ton=-.06, yon=(.2, .35, .1), dikis=.7)]
    O += [_p([(-150, -62), (-120, -44), (-20, -30), (90, -40), (150, -92), (178, -92), (166, -30), (138, 26), (90, 46), (-60, 46), (-116, 20)], 'agac', s+11, .02, (1.57, .45, .15), n=8, sert=(0, 4, 5), dikis=.9)]
    O += [Parca(serit([(-142+i*4, -46+i*22), (-20, -14+i*20), (100, -22+i*22), (166-i*8, -64+i*24)], (3, 5, 5, 3), 7), 'siena', s+12+i, ton=-.1, dikis=.4) for i in range(3)]+[Parca(kemer(150+i*0, -66, 14, 16), 'altin', s+16, dikis=.4)]
    O += [Parca(egri([(6, -352), (-34-Y*10, -346), (-70-Y*14, -356), (-34, -334), (6, -330)], n=6, sert=(0, 2, 4)), arma, s+17, dikis=.6)]
    return T(O, olc(k))
def gemide(G, L): """güvertedekiler: yelkenin önünde, küpeştenin ardında"""; return G[:10]+L+G[10:]
def kurek(t, k=1., n=9, s=850, hiz=2.6):
    """kadırganın kürekleri: gövdenin yanından suya; hep birlikte çekilir"""
    f = math.sin(t*hiz); O = []
    for i in range(n): x = -112+i*28; dx = -34-22*f; dy = 92+10*math.cos(t*hiz); O += [Parca(serit([(x, 2), (x+dx*.6, dy*.6), (x+dx, dy)], (5, 5, 5), 3), 'siena', s+i, ton=.12, dikis=.5), Parca(serit([(x+dx*.86, dy*.86), (x+dx*1.12, dy*1.12)], (8, 12), 3), 'siena', s+20+i, ton=.0, dikis=.5)]
    return T(O, olc(k))
def cami(x, y, k=1., s=900, minare=2, duvar='mercan', ton=-.15):
    """İstanbul'un büyük kubbesi, yan kubbeler, ince minareler"""
    O = [Parca(kutu(-150, -104, 300, 104), duvar, s, .1, .8, ton, (.1, .3, .1), dikis=.8), Parca(kutu(-96, -150, 192, 50), duvar, s+1, .1, .8, ton+.05, dikis=.8)]+[Parca(kemer(-120+i*48, -26, 20, 48), 'gece', s+2+i, dikis=.5) for i in range(6)]+[Parca(kemer(-70+i*28, -112, 10, 24), 'altin', s+10+i, dikis=.4, ton=-.1) for i in range(6)]
    O += T(yarim(62, 'gri', s+20), tasi(-104, -102))+T(yarim(62, 'gri', s+25), tasi(104, -102))+T(yarim(92, 'gri', s+30, 6), tasi(0, -148)@olc(1, 1.12))+[Parca(serit([(0, -230), (0, -258)], (3, 2), 2), 'altin', s+37, dikis=.4), Parca(daire(0, -242, 5), 'altin', s+38, dikis=.4)]
    for i in range(minare): m = [-190, 190][i]; O += [Parca(kutu(m-9, -250, 18, 250), 'fildis', s+40+i*5, .1, .8, -.06, (.05, .4, .15), dikis=.7), Parca(kutu(m-15, -258, 30, 10), 'fildis', s+41+i*5, dikis=.6), Parca(kutu(m-6.5, -300, 13, 43), 'fildis', s+42+i*5, dikis=.6), Parca(A((m-10, -299), (m+10, -299), (m, -362)), 'gri', s+43+i*5, dikis=.6)]
    return T(O, tasi(x, y)@olc(k))
def istanbul(aksam=True):
    """1479: tepedeki şehir, surlar; altı deniz için boş"""
    G = [('gece', .0), ('porfir', .02), ('mercan', -.08), ('siena', .06)] if aksam else [('gok', 0), ('gok', .1), ('kalsedon', 0), ('siena', .1)]
    O = ufuk(G, -20, 700, 41)+[Parca(daire(1500, 520, 74), 'altin', 5, dikis=.8, ton=.15)]
    O += [_p([(-60, 700), (120, 590), (420, 520), (760, 560), (1080, 500), (1460, 580), (1980, 640), (1980, 960), (-60, 960)], 'yesil', 46, -.30, (1.57, .4, .1), n=8, dikis=.9)]
    r = R(8); D = ['siena', 'fildis', 'paesina', 'kizil']
    for i in range(20): x = -30+i*98+r.random()*30; h = 585+60*abs(math.sin(i*.55)); O += ev(x, h+56, 52+r.random()*34, 40+r.random()*36, 1600+i*20, D[int(r.random()*4)], ton=-.22, isik=True)
    O += cami(1010, 560, .95, 900, 2, 'siena', -.2)+cami(430, 590, 1.16, 960, 2)
    for i in range(16): x = -60+i*128+r.random()*40; O += ev(x, 772+r.random()*12, 66+r.random()*44, 50+r.random()*40, 2000+i*20, D[int(r.random()*4)], ton=-.10, isik=True)
    O += [q for i, (x, h) in enumerate([(60, 150), (112, 190), (690, 170), (742, 130), (1290, 180), (1345, 140), (1790, 190)]) for q in servi(x, 776, h, 2400+i*3)]
    for i in range(12): x = -60+i*172; O += [Parca(kutu(x, 752, 172, 70), 'paesina', 2500+i, .1, .9, -.12, dikis=.8)]+[Parca(kutu(x+8+j*29, 736, 17, 18), 'paesina', 2520+i*7+j, .1, dikis=.5, ton=-.08) for j in range(6)]
    return O+[q for i in range(5) for q in [Parca(kutu(20+i*430, 690, 78, 134), 'paesina', 2650+i, .1, .9, .02, (.1, .35, .1), dikis=.9)]+[Parca(kutu(16+i*430+j*24, 674, 15, 18), 'paesina', 2660+i*4+j, .1, dikis=.5) for j in range(4)]]
def madalyon(r=300, icerik=None, tas='altin', s=3000):
    """dökme madalyon: kenar, boncuk dizisi, zemin; içine yandan baş"""
    O = [Parca(daire(0, 0, r, n=90), tas, s, ton=-.25, yon=(.8, .5, .35), dikis=1.2), Parca(daire(0, 0, r*.94, n=90), tas, s+1, ton=-.02, yon=(-2.3, .4, .3), dikis=.8), Parca(daire(0, 0, r*.87, n=90), 'altin', s+2, ton=-.52, yon=(.8, .3, .2), dikis=.9)]
    icerik = kirp(icerik or [], daire(0, 0, r*.865, n=90)); return O+[Parca(daire(r*.905*math.cos(a), r*.905*math.sin(a), r*.017, n=12), tas, s+3+i, dikis=.4, ton=.2) for i, a in enumerate(np.linspace(0, 6.283, 72, endpoint=False))]+icerik
def doktur(L, tas='altin', ton=0.):
    """kişiyi tek maden yapar: renkler gider, açık koyu kalır"""
    ac = dict(kara=-.75, agac=-.42, kizil=-.34, lapis=-.38, gece=-.5, tugla=-.25, ten2=-.18, siena=-.08, ten=.02, kalsedon=.2, fildis=.25, altin=.1, boz=.05, porfir=-.4, mercan=-.15, yesil=-.35, gri=-.2)
    return [p.kop(tas=tas, ton=max(-.8, min(.5, ac.get(p.tas, 0)+p.ton*.8+ton))) for p in L]

def cinili(x0, y0, x1, y1, r=46, s=4000, tas='turkuaz', ara_='lapis', ton=-.22):
    """1472'nin Çinili Köşk duvarı: altıgen turkuaz çini, aralarında lacivert üçgenler"""
    O = [Parca(kutu(x0, y0, x1-x0, y1-y0), ara_, s, .1, 1., ton-.12, dikis=0)]; dx, dy = r*2.0, r*1.735; j = 0
    while y0+j*dy < y1+r:
        for i in range(int((x1-x0)/dx)+2):
            x = x0+i*dx+(j % 2)*dx/2; y = y0+j*dy; q = R(s+j*97+i).random(2); O.append(Parca(daire(x, y, r*.985, n=6, a0=math.pi/6, a1=math.pi/6+6.2831853), tas, s+1+j*60+i, None, .5, ton-.16+.22*q[0], (.8, .25, .15), dikis=.8))
            if (i+j) % 3 == 0: O.append(Parca(daire(x, y, r*.24, n=6, a0=0, a1=6.2831853), 'altin', s+3000+j*60+i, dikis=.5, ton=ton*.6-.1))
        j += 1
    return O
