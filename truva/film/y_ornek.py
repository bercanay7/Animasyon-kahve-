"""162v örnek kareleri: sahneyi kuracak kişi buradan kopyalayabilir. Her işlev kare döndürür: f(t) -> uint8 BGR.
  BOY=540 python y_ornek.py deniz 0.5 2 3.5 5 -o x.jpg     (deniz | yuz | sunak | dolan | laokoon | fisilti)"""
import sys, math, numpy as np, cv2
import motor as M, yilan as Y
from motor import levha, koy, kis, io, cik, sg, isikla, parla, bitir, goz
def deniz(t):
    """H02: su düzeyi, y_deniz levhası (800x450; ufuk y=150, ada x 430..690). Kabartılar gelir, boyunlar yükselir"""
    kam = (470+14*math.sin(t*.2), 250-6*io(t/6), 2.35+.55*io(t/6)); K = levha('y_deniz').ciz(kam); M.dalga(K, kam, t, maske=M.sg(((M.yy-M.H/2)/(kam[2]*M.S)+kam[1]-152)/60, 0, 1), g=1.6, boy=70., hiz=.35)
    for i, (x0, y0, x1, y1, bas, r) in enumerate(((560, 172, 395, 300, 0., 'yesil'), (590, 176, 545, 322, .45, 'mavi'))):
        u = kis((t-bas)/3.2); e = cik(u); x, y = x0+(x1-x0)*e, y0+(y1-y0)*e; b = float(np.interp(y, [165, 330], [.16, 1.])); yk = io((t-bas-2.1)/1.7); en = 21*b
        Y.kabarti(K, x, y, kam, r=46*b, g=min(1, (t-bas)*1.5)*(1-.75*yk) if t > bas else 0, t=t+i*.4)
        if yk > 0: Y.yukselen(K, x, y, kam, t, en, yuk=.15+1.05*yk, agiz=.10+.55*sg(t, bas+4.2, bas+4.8), dil=sg(t, bas+4.6, bas+5.), renk=r, faz=i*1.9)
    isikla(K, t, .2, -.7); return bitir(K[0], int(t*30))
def yuz(t):
    """gövdenin kıvrımları suyun üstünde görünüp kayboluyor (162v_b'nin koyu)"""
    kam = (330, 420, 4.6); K = levha('162v_b').ciz(kam); L = [([(458, 312), (420, 322), (382, 340), (362, 374), (366, 414), (350, 456), (330, 504)], 0., 'yesil'), ([(462, 340), (436, 356), (412, 380), (404, 414), (408, 452), (392, 484), (376, 508)], .5, 'mavi')]; ol = lambda v: float(np.interp(v, [-60, 200], [.55, 1.05]))
    for YOL, f, r in L:
        h = 104+t*20-f*16; q = 104.; P, b = Y.yuzen(YOL, h, q, A=9.5, dalga=43, t=t+f*3, olcek=ol); Y.yilan(K, P, kam, t, 4.6, bat=b, enler=[ol(v) for v in np.linspace(h, h-q, len(P))], renk=r, agiz=.2, dil=.5+.5*math.sin(t*5+f*9), tohum=int(f*9))
    isikla(K, t); return bitir(K[0], int(t*30))
SUNAK = [('y_laokoon', 366, 760, .80, False), ('y_ogul1_ayakta', 188, 716, .58, False), ('y_ogul2_ayakta', 272, 736, .58, True)]      # ad, ayak x, ayak y, ölçek, ayna
def nefes(t, i): return .012*math.sin(t*2.1+i*1.7)
def sunak(t):
    """H01: sakin; baba ve iki oğlu sunakta"""
    kam = (272, 590-4*io(t/5), 3.62+.2*io(t/5)); K = levha('162v_b').ciz(kam)
    for i, (ad, x, y, s, a) in enumerate(SUNAK): koy(K, ad, x, y, kam, s, sy=1+nefes(t, i), ayna=a, golge=.5)
    isikla(K, t, -.4, -.5); return bitir(K[0], int(t*30))
def halka(x, y, boy, yer, r, tur=2.3, faz=0., r2=None):
    """ayakları (x,y) olan boy yüksekliğinde figüre dolanan yol: yer (yerdeki noktalar) + sarmal. -> YOL, derinlik"""
    C, d = Y.sarma((x, y-.06*boy), (x, y-.74*boy), r=r, tur=tur, faz=faz, r2=r2, n=60); return np.vstack([yer, C]), np.r_[np.full(len(yer), .3), d]
def dolan(t):
    """H03: iki yılan iki oğula dolanır; önden ve arkadan geçen parçalar ayrı çizilir"""
    kam = (244, 630, 4.3); K = levha('162v_b').ciz(kam); S = []
    for i, (ad, x, y, s, a) in enumerate(SUNAK[1:]):
        YOL, D = halka(x, y, 337*s, [(x+215-60*i, y-60+26*i), (x+165-46*i, y-14+10*i), (x+110-24*i, y+14), (x+62, y+10), (x+36, y-4)], 33, 2.2, faz=.15); n = Y.yol_boyu(YOL); u = io((t-.3*i)/3.4); P, d = Y.yol_uzerinde(YOL, 60+(n-60)*u, 440, D); en = 7.4; k = dict(derin=d, renk='yesil' if i == 0 else 'mavi', tohum=i, agiz=.12, dil=.8*sg(t, 3.2, 3.6)); S.append((ad, x, y, s, a, P, en, k, u, i))
    for ad, x, y, s, a, P, en, k, u, i in S:
        Y.yilan(K, P, kam, t, en, hangi='arka', ton=(.62, .62, .66), **k); sik = 1-.035*sg(u, .7, 1.)*(1+.5*math.sin(t*3)); koy(K, ad, x, y, kam, s, sx=sik, rot=.03*math.sin(t*2.3+i)*u, ayna=a, golge=.4); Y.yilan(K, P, kam, t, en, hangi='on', **k)
    isikla(K, t, -.3, -.5); return bitir(K[0], int(t*30))
def laokoon(t):
    """H03 devamı: halkalar Laokoon'un çevresinde kapanır; kamera halkalarda"""
    x, y, s = 366, 760, .80; kam = (366, 640, 4.6); K = levha('162v_b').ciz(kam); Q = []
    for i, (yer, f, tur, r) in enumerate((([(150, 742), (196, 772), (244, 776), (282, 764)], 3.3, 2.0, 'yesil'), ([(560, 716), (522, 760), (480, 774), (442, 764)], .15, 1.6, 'mavi'))):
        YOL, D = halka(x-4, y-6, 300*s, yer, 66, tur, faz=f, r2=44); n = Y.yol_boyu(YOL); P, d = Y.yol_uzerinde(YOL, 80+(n-80)*io((t-.4*i)/3.2), 640, D); Q.append((P, dict(derin=d, renk=r, tohum=i, agiz=.1, dil=.7)))
    for P, k in Q: Y.yilan(K, P, kam, t, 11.5, hangi='arka', ton=(.6, .6, .64), **k)
    koy(K, 'y_laokoon', x, y, kam, s, rot=.03*math.sin(t*2.6), golge=.4)
    for P, k in Q: Y.yilan(K, P, kam, t, 11.5, hangi='on', **k)
    isikla(K, t); return bitir(K[0], int(t*30))
def fisilti(t):
    """H04: baş başa fısıldayan yüzler (büstler 14x)"""
    kam = (560, 610, 5.2); K = levha('162v_b').ciz(kam, ek=True); K[0][:] *= .45
    koy(K, 'y_bas_2', 524, 636, kam, 1., rot=.05+.02*math.sin(t*2), golge=.5); koy(K, 'y_bas_5', 612, 640, kam, 1.0, rot=-.04+.02*math.sin(t*2.4+1), golge=.5); isikla(K, t); return bitir(K[0], int(t*30))
if __name__ == '__main__':
    import time; f = globals()[sys.argv[1]]; o = sys.argv[-1]; T = [float(v) for v in sys.argv[2:-2]]; I = []
    for t in T: a = time.time(); I.append(f(t)); print(t, f'{time.time()-a:.2f}s')
    w = 2 if len(I) > 1 else 1
    while len(I) % w: I.append(np.zeros_like(I[0]))
    cv2.imwrite(o, np.vstack([np.hstack(I[i:i+w]) for i in range(0, len(I), w)]), [1, 92])
