"""Pilot: tek nefes. kare(t, S) -> RGB. Zamanlar saniye. Her halka bir öncekinin mürekkebinden doğar."""
import numpy as np, cv2, shapely.geometry as sg, shapely.ops as so
from functools import lru_cache
from esya import *
SON = {'t': 97.0}
ALT = [(.7, 5.4, "1402 yazında, Ankara önünde,\nbir padişah esir düştü."), (5.8, 9.3, "Ordusu dağıldı, toprakları bölündü.\nOsmanlı bitti sanıldı."), (9.6, 13.6, "Geride kardeşler\nve tek bir taht kaldı."), (14.0, 17.8, "Elli bir yıl sonra\naynı aile İstanbul'u aldı."),
       (18.2, 23.8, "Arada ne oldu?\nYıkılan bir devlet nasıl geri gelir?"), (24.3, 27.3, "Eski kroniklerin sözüyle anlatacağım."), (27.5, 30.5, "Tuhafına giden bir şey olursa, sor."),
       (35.6, 40.2, "Bayezid'e Yıldırım derlerdi.\nÇabuk öfkelenir, çabuk yumuşardı."), (40.5, 44.6, "Bir gün, küçük bir suç için\nbir sürü adamı öldürtecekti."), (44.8, 48.6, "Vezirler korkudan ağzını açamadı.\nNedimini öne sürdüler."),
       (48.9, 52.3, "\"Öldür hepsini,\" dedi nedim.\n\"Bunlar neye gerek?"), (52.5, 56.6, "Timur geliyormuş.\nSen sancağı al, ben davulu."), (56.8, 59.3, "İkimiz yeteriz.\""), (59.6, 62.0, "Bayezid vazgeçti."),
       (63.0, 67.8, "Timur, Hindistan'da\nsavaş filleriyle karşılaşmıştı."), (68.0, 72.0, "Develere odun yükledi,\nateşe verip üstlerine sürdü."), (72.2, 75.4, "Sonra filleri alıp götürdü."), (76.4, 79.6, "Ankara, 28 Temmuz 1402.\nÖğleden sonra..."),
       (82.6, 84.7, "\"Adam fil getirmiş a...\""), (88.0, 90.6, "Bunu hiçbir kronik yazmıyor."), (90.8, 95.6, "Ama filler yazıyor.\nTam otuz iki tane.")]
def nab(t, a, b): return a <= t < b
def yay(t, a, s=9., k=5.): x = max(0, t-a); return 1-np.exp(-k*x)*np.cos(s*x)   # yaylı varış
def dalga(t, f, a=1., p=0.): return a*np.sin(t*f+p)

# ---------- 1. tepe, mızraklar ----------
TEPE = egri([(60, 930), (300, 872), (540, 730), (740, 618), (960, 584), (1180, 622), (1390, 738), (1620, 870), (1860, 930)], n=16)
def halka():
    r = np.random.default_rng(3); o = []
    for i in range(24):
        a = i/24*2*np.pi+.13; x, y = 960+690*np.cos(a), 742+150*np.sin(a); o.append((x, y, (960-x)/690*.34+r.normal()*.04, 300+60*np.sin(a)+r.normal()*14, 2.6+(i*7 % 24)*.075, np.sin(a) > -.05))
    return o
HALKA = halka()
KARA = egri([(250, 300), (420, 210), (640, 236), (760, 300), (900, 250), (1130, 214), (1400, 232), (1640, 300), (1730, 460), (1660, 640), (1420, 740), (1180, 716), (960, 770), (720, 742), (560, 650), (420, 690), (260, 600), (190, 440)], True, 10)
@lru_cache(1)
def parcalar():
    """kara beş parçaya ayrılır: yırtık çizgileri tırtıklı."""
    r = np.random.default_rng(8); K = sg.Polygon(KARA).buffer(0); C = [((690, 150), (610, 800)), ((1010, 130), (900, 860)), ((1330, 140), (1290, 860)), ((880, 470), (1400, 430))]; L_ = []
    for a, b in C:
        n = 26; p = np.linspace(a, b, n)+np.c_[r.normal(0, 11, n), r.normal(0, 8, n)]; L_.append(sg.LineString(p))
    u = so.unary_union(L_+[K.exterior]); P = [q for q in so.polygonize(u) if K.contains(q.representative_point()) and q.area > 9000]; P.sort(key=lambda q: q.centroid.x); return [np.array(q.exterior.coords)[:-1] for q in P], [np.array(l.coords) for l in L_]
def tepe_ciz(q, u=1.):
    n = max(3, int(len(TEPE)*u)); T = TEPE[:n]; al = np.vstack([T, [(T[-1, 0], 1010), (T[0, 0], 1010)]]); q.bicim(sik(al, 26), 'boz', yog=.55, kenar=.55, gen=60, kont=0, kat=[(egri([(300+i*170, 900+20*np.sin(i)), (380+i*160, 800-60*np.sin(i*.5+.3)), (520+i*140, 850)]), .5) for i in range(8) if 300+i*170 < T[-1, 0]], katg=20); q.cizgi(T, 34, uc=(.3, .25), oyna=.5); q.cizgi(T+[6, 14], 9, guc=.5, uc=(.1, .1))
def atli(q, t, x=960, y=436, s=.80, sah=0., kas=-.6, yele=.3, hiz=.12, goz=(.4, 0), agiz=0.):
    D, A = at(q, x, y, s, faz=t*3.1, hiz=hiz, yele=yele, sahlan=sah, bas_a=.05*np.sin(t*2.3), renk='kir'); binici(q, D, s, kas=kas, goz=goz, agiz=agiz, tohum=t*1.3); return D
def kara_ciz(q, ac=0.):
    P, _ = parcalar(); M = np.array([960, 480.])
    for i, p in enumerate(P):
        c = p.mean(0); d = (c-M)*np.array([.17, .20])*ac; a = (.05*np.sin(i*2.3+1))*ac; o = don(p, o=c, a=a)+c+d; q.bicim(o, 'kir', yog=.75, kenar=.75, gen=36, kont=4.2, doku=.18); [q.cizgi(don(egri([(c[0]-90+j*20, c[1]-30+j*38), (c[0]-10, c[1]-44+j*38), (c[0]+90-j*16, c[1]-26+j*38)]), o=c, a=a)+c+d, 2.6, guc=.22, uc=(.1, .1)) for j in range(3)]
KARDES = [(420, 600, 'kizil', .98, False), (742, 690, 'mavi', .98, False), (1190, 690, 'sari', .80, True), (1560, 610, 'yesil', .92, True)]
def kardes(q, i, t=0., k=.78, **a):
    x, y, r, s, ay = KARDES[i]; o = dict(sakal=(.45, .4, 0, .28)[i], yas=0, goz=(.7, -.2)); o.update(a); insan(q, x, y, s*k, renk=r, kulah=r, ayna=ay, yuru=0, a=.012*np.sin(t*1.7+i), on=((84, 104), (70, 152)), **o)
def damla(q, x, y, r, renk): q.bicim(egri([(x, y-r*1.7), (x+r*.55, y-r*.5), (x+r, y+r*.4), (x, y+r*1.2), (x-r, y+r*.4), (x-r*.55, y-r*.5)], True, 7), renk, yog=1.1, kenar=.6, gen=9, kont=3)
def sahne1(L, t):
    m = gec(t, 6.0, 7.7); esr = lambda q: atli(q, t, sah=.22*np.exp(-((t-3.4)/.5)**2)+.12*np.exp(-((t-4.6)/.4)**2), kas=-.8, goz=(.3+.6*np.sin(t*2.6), 0), yele=.3)
    miz = [h for h in HALKA]; ucus = gec(t, 7.0, 8.4); ac = gec(t, 7.6, 9.6)
    def mz(on):
        for i, (x, y, a, b, t0, o) in enumerate(miz):
            if o != on or t < t0: continue
            u = min(1, (t-t0)/.16); tit = .035*np.exp(-(t-t0-.16)*6)*np.sin((t-t0)*46) if t > t0+.16 else 0
            if ucus <= 0: mizrak(L, (x, y), a+tit, b, u, en=11)
            elif ucus < 1:                                                # mızrak yere yatar, yırtık çizgisinin bir parçası olur
                _, C = parcalar(); c = C[i % 4]; j = int((i//4)/6*len(c)); k = min(len(c)-1, j+5); d = np.array([np.sin(a), -np.cos(a)]); P0 = np.array([x, y], float); v = float(ss(ucus*1.35-.35*(i % 6)/6)); A0 = ara(P0, c[j], v); B0 = ara(P0+d*b, c[k], v); M = ara((P0+P0+d*b)/2, c[(j+k)//2], v)+[0, -70*np.sin(np.pi*v)]; L.cizgi(egri([A0, M, B0]), 11-5*v, guc=.92, uc=(.6, .5))
    if t < 6.0:
        mz(False); u = gec(t, .15, 1.75); u > .02 and tepe_ciz(L, u)
        if t < 1.95 and u > .02: p = TEPE[min(len(TEPE)-1, int(len(TEPE)*u))]
        w = (t-1.35)/1.25
        if w > 0:
            y = 200+min(1, (t-1.35)/.42)**2*250; drp = lambda q: damla(q, 960, y, 40, 'koyu')
            drp(L) if t < 1.77 else morf(L, lambda q: damla(q, 960, 450, 40, 'koyu'), esr, (t-1.77)/.95, k=.2)
        mz(True)
    else:
        if ucus < 1: mz(False)
        if m < 1: morf(L, tepe_ciz, lambda q: kara_ciz(q, 0), m, k=.3)
        else: kara_ciz(L, ac)
        if ucus < 1: mz(True)
        yy = gec(t, 6.2, 7.6)*24; w = gec(t, 9.5, 11.0)
        fa = lambda q: atli(q, t, y=436+yy, kas=-.5-.4*gec(t, 7.5, 9), goz=(.2, .5), hiz=.05, yele=.1); fb = lambda q: taht(q, 960, 604, .92)
        morf(L, fa, fb, w, k=.1) if 0 < w < 1 else (fa if w <= 0 else fb)(L)
        for i in range(4):
            t0 = 10.4+i*.42; x, y, r, s, ay = KARDES[i]
            if t > t0:
                v = min(1, (t-t0)/.34)**2; damla(L, x, -60+v*(y-60+40), 34, r) if v < 1 else morf(L, lambda q: damla(q, x, y-20, 34, r), lambda q: kardes(q, i, t), (t-t0-.34)/.8, k=.15)

# ---------- 2. sur, kapı, kitap ----------
def ic_dunya(L, t):
    kara_ciz(L, 1.); taht(L, 960, 604, .92); [kardes(L, i, t, goz=(.5+.4*np.sin(t*1.1+i), -.1)) for i in range(4)]
SY = 60
def sahne2(L, t):
    zu = gec(t, 20.6, 24.2); z = np.exp(np.log(9.5)*zu); acik = gec(t, 18.3, 20.4)
    if t < 15.6:                                                          # taht büyür, sur olur; ötekiler surun ardında kalır
        kara_ciz(L, 1.); [kardes(L, i, t) for i in range(4)]; w = (t-13.9)/1.7; morf(L, lambda q: taht(q, 960, 604, .92), lambda q: (sur(q), kapi(q, 0)), w, k=.25, kapa=16)
        return
    if acik > 0:                                                          # kapının ardında aynı dünya, uzakta
        ks = .118; g = ks*z if zu < 1 else 1.; g = min(1.12, ks*z); L2 = Levha(L.S); L2.kam(960, 520, g); ic_dunya(L2, t)
        x0, y0 = 960, 540+(956-540)*1.0; my = ara(0, 0, 0); Y = 940+(540-940)*zu; dy = (Y-540)*L.S; L.T[:] = 1; L.T = cv2.warpAffine(L2.T, np.float32([[1, 0, 0], [0, 1, dy]]), (L.w, L.h), borderValue=(1, 1, 1)); L.altin = cv2.warpAffine(L2.altin, np.float32([[1, 0, 0], [0, 1, dy]]), (L.w, L.h))
        if zu > 0: L.kam(960, 540+(940-540)*min(1, zu*1.25), z)
    if z < 9.3: sur(L); kapi(L, acik)
def kitap(L, t):
    """Aynı dünya bir yazmanın içindeki resimmiş: çerçeve, satırlar, boş pay, bekleyen kalem."""
    ic_dunya(L, t); c = np.array([(110, 60), (1810, 60), (1810, 900), (110, 900)], float); L.cizgi(sik(np.vstack([c, c[:1]])), 7, uc=(1, 1), oyna=.1); c2 = np.array([(90, 40), (1830, 40), (1830, 920), (90, 920)], float); L.cizgi(sik(np.vstack([c2, c2[:1]])), 3, uc=(1, 1), oyna=.1)
    for a, b in zip(np.vstack([c, c[:1]])[:-1], np.vstack([c, c[:1]])[1:]): n = np.array([-(b-a)[1], (b-a)[0]])/np.hypot(*(b-a)); L.yaldiz(np.array([a-n*4, b-n*4, b-n*14, a-n*14]))
    for i in range(9): satir(L, 120, 1800, -560+i*66, 1, i, h=17, en=7); satir(L, 120, 1800, 1030+i*66, 1, 20+i, h=17, en=7)
    x = 2960; L.cizgi([(1990, -900), (1996, 400), (1990, 1900)], 3, guc=.4, uc=(1, 1)); L.cizgi([(3020, -900), (3012, 400), (3022, 1900)], 9, guc=.75, uc=(1, 1))
    L.yikama(np.zeros((L.h, L.w), np.float32)); X = np.arange(L.w)[None]; sx = float(L.e([(3020, 0)])[0, 0]); D = np.clip((X-sx)/(260*L.b), 0, 1)**.6*2.2; L.T *= np.exp(-D[..., None]*MUREKKEP).astype(np.float32); hokka(L, 2740, 1010, 1.35)
def sahne3(L, t):
    """geri çekiliş, sonra boş paya giriş; kalem adı yazar."""
    a = gec(t, 24.2, 27.0); b = gec(t, 28.6, 31.0); z = np.exp(ara(np.log(1.12), np.log(.52), a)); x, y = ara(960, 1560, a), ara(520, 540, a); z = np.exp(ara(np.log(z), np.log(1.0), b)); x, y = ara(x, 2505-0, b), ara(y, 520, b)
    L.kam(x, y, z); kitap(L, t) if b < .999 else hokka(L, 2740, 1010, 1.35)
    u1, u2 = gec(t, 31.0, 32.3), gec(t, 32.4, 33.7); ad(L, u1, u2, 2505)
    d = gec(t, 26.6, 27.4); dur = np.array([2620, 760]); hv = 8*np.sin(t*2.1)
    if t < 30.6: uc = dur+[0, hv]
    elif t < 31.0: uc = ara(dur, [1650, 400], gec(t, 30.4, 31.0))
    elif t < 32.35: uc = np.array([1650+1700*np.clip((t-31)/1.35, 0, 1), 420+60*np.sin(t*19)])
    elif t < 33.75: uc = np.array([1650+1700*np.clip((t-32.35)/1.4, 0, 1), 720+60*np.sin(t*19)])
    else: uc = ara([3350, 720], [3700, 1500], gec(t, 33.75, 34.4))
    el(L, uc[0], uc[1], .92, a=.03*np.sin(t*2))
def ad(L, u1, u2, cx=2505, dy=0): u1 > 0 and yazi(L, 'ANKARA', cx, 460+dy, 330, 'Abril', u=u1); u2 > 0 and yazi(L, 'SAVAŞI', cx, 790+dy, 330, 'Abril', u=u2)

# ---------- 3. Bayezid, vezirler, nedim ----------
def bayezid(q, t, x=440, y=905, s=1.45, **k): o = dict(kulah='altin', kusak='altin', renk='kir'); o.update(k); return insan(q, x, y, s, **o)
def vezir(q, i, t, kork=0., zip_=0.):
    x = 1000+i*205; s = 1.0+.05*(i % 2); y = 872+(-18 if i % 2 else 10)-zip_*(70+22*(i % 3)); titre = 2.2*kork*np.sin(t*31+i*2)
    b = dict(kir=RENK['kir'], a=boya(188, 176, 158), b=boya(170, 164, 150)); insan(q, x+titre, y, s, ayna=True, renk=(boya(196, 184, 164), boya(176, 168, 150), boya(204, 196, 178), boya(182, 172, 152), boya(196, 186, 170))[i], kulah='boz', sakal=(1.0, .8, 1.15, .7, .95)[i], sakal_renk=(None, boya(176, 168, 158), None, boya(190, 184, 174), boya(120, 110, 104))[i], goz=(.6*(1-kork), .8*kork), kas=.5*kork-.1, on=((88, 104), (44, 128)), arka=((-88, 104), (-30, 140)), bas_a=-.04+.18*kork, bas_y=16*kork+5*zip_, salla=6*np.sin(t*1.3+i), yas=.8, agiz=zip_*.8)
def suclu(q, i, t, kalk=0.):
    x = 1010+i*200; q_ = 1-kalk; insan(q, x, 930, .62+.10*kalk, ayna=True, tip='kulah', renk=boya(192, 178, 156), basr='boz', kusak='boz', sakal=.35, yas=.2, kisa=.62+.38*kalk, etek=112, goz=(.3, .9*q_-.4*kalk), kas=.8, bas_a=.30*q_, on=((70, 92), (40, 118)) if kalk < .5 else ((92, 40), (112, -40+10*np.sin(t*9+i))), arka=((-70, 92), (-20, 122)) if kalk < .5 else ((-92, 40), (-112, -40+10*np.sin(t*9+i+1))), parmak=kalk, parmak2=kalk, agiz=.7*kalk)
def nedim(q, t, x, y=925, s=1.02, vur=0., yuru=0., ayna=True, agiz=0., goz=(.6, 0)): 
    insan(q, x, y, s, ayna=ayna, tip='kulah', renk=boya(206, 190, 160), basr=boya(226, 190, 132), kusak='odun', kulah='boz', sakal=.22, yas=.2, kas=.7, agiz=agiz, goz=goz, kisa=.86, davul=1, arka=((-92, 96), (-20, 116)), on=((112, 74-30*vur), (104+10*vur, 128-78*vur)), yuru=yuru, a=.03*np.sin(yuru), bas_a=-.05+.06*np.sin(t*3))
def ordu(q, x0=940, x1=1900, y=640, k=1., t=0.):
    """ufuk boyu mızrak: tek kütle, üstünde sayısız uç."""
    r = np.random.default_rng(12); n = 90; X = np.linspace(x0, x1, n); bas_ = np.array([y-34-9*np.abs(np.sin(i*1.3))-4*r.random() for i in range(n)]); 
    for i in range(110): x = x0+(x1-x0)*r.random(); h = (150+60*r.random())*k; e = .10*r.normal()+.012*np.sin(t*2+i); P = np.array([(x, y-20), (x+h*e*.5, y-20-h*.55), (x+h*e, y-20-h)]); q.cizgi(P, 5.5, uc=(.9, .1), oyna=.1)
    q.bicim(np.vstack([np.c_[X, bas_], [(x1, y+46), ((x0+x1)/2, y+60), (x0, y+46)]]), 'boz', yog=1.3, kenar=.8, gen=30, kont=4); 
    for i in range(0, n, 2): q.bicim(elips(X[i], bas_[i]+8, 11, 13, n=14), 'koyu', yog=.8, kenar=.6, gen=5, kont=2)
def sancak(t):
    def f(L, D, s, e):
        e = np.array(e, float)+[20, 4]; L.cizgi(D([e+[-14, 190], e+[4, -60], e+[22, -300]]), 9*s, uc=(.9, .7), oyna=.1); u = np.linspace(0, 1, 14); f1 = np.c_[e[0]+20+u*190, e[1]-292+12*np.sin(u*6-t*6)*u]; f2 = np.c_[e[0]+12+u*190, e[1]-190-14*u+12*np.sin(u*6-t*6+.4)*u]; L.bicim(D(np.vstack([f1, [((f1[-1]+f2[-1])/2)+[-46, 0]], f2[::-1]])), 'sari', yog=.8, kenar=.7, gen=14*s, kont=3.4*s, kat=[(D(np.c_[e[0]+20+u*170, e[1]-250+12*np.sin(u*6-t*6+.2)*u+i*28]), .5) for i in range(2)], katg=7*s)
    return f
def sahne4(L, t):
    OF = (2505-960, -20)
    if t < 40.4:                                                          # ad akar, şaha kalkan at olur
        w = (t-34.4)/1.5; sh = gec(t, 35.6, 36.3)*(1-gec(t, 38.2, 39.1)); of = np.clip(1-(t-38.3)/1.2, 0, 1); x = 960; tt = t
        fb = lambda q: atli(q, t, x=940, y=560, s=1.55, sah=.95*max(sh, 1-gec(t, 35.6, 35.7)) if t < 38.2 else .95*sh, kas=-1+1.3*(1-of), yele=.9 if of > .5 else .3, hiz=.1+.5*sh, agiz=.75*of, goz=(.6, 0))
        w < 1 and hokka(L, 960+(2740-2505), 1010+20+600*gec(t, 34.3, 35.2), 1.35)
        morf(L, lambda q: ad(q, 1, 1, 960, 20), fb, w, k=.25, kapa=90) if w < 1 else (L.golge(900, 850, 330, .4), fb(L)); return
    # duruş: at eriyip ayakta Bayezid olur
    w = (t-40.4)/1.2; ofke = 1-gec(t, 59.4, 60.2); ku = gec(t, 44.9, 46.2)
    hay = gec(t, 52.4, 53.7)*(1-gec(t, 59.2, 60.4)); vk = [49.4, 53.9, 54.6, 55.3, 56.0, 56.9, 57.5, 58.1]; vur = max([np.exp(-((t-v)/.07)**2) if t < v else np.exp(-(t-v)*7) for v in vk]); zp = np.exp(-((t-49.72)/.17)**2)+.5*np.exp(-((t-50.3)/.14)**2)
    bk = dict(kas=-1*ofke+.55*(1-ofke), goz=(.7, .1), agiz=.35*ofke*(t > 41.3)*abs(np.sin(t*5.2))*(t < 44.4)+(1-ofke)*(.45+.25*abs(np.sin(t*7))), on=((124, 92), (176+6*np.sin(t*5)*(t < 44.4), 60)) if t < 59.4 else ((104, 120), (64, 128)), parmak=.05, a=.02*np.sin(t*5)*(1-ofke), sakal=1.05)
    if hay <= 0 or t > 60.4:
        if w < 1: morf(L, lambda q: atli(q, t, x=940, y=560, s=1.55, kas=.3), lambda q: bayezid(q, t, **bk), w, k=.35)
        else: bayezid(L, t, **bk)
    if hay < 1 or t > 59.2:
        def sag(q):
            for i in (1, 3, 0, 2, 4):
                v = yay(t, 41.0+i*.16, 7, 5) if t < 44 else 1; q.kam_y = 0; k = Kay(q, 0, (1-v)*620); vezir(k, i, t, kork=ku if t < 59 else 0, zip_=zp)
            [suclu(Kay(q, 0, (1-(yay(t, 42.4+i*.12, 7, 5) if t < 45 else 1))*420), i, t, kalk=gec(t, 60.0+i*.1, 60.6+i*.1)) for i in range(5)]
        if hay <= 0 or t > 60.4: sag(L)
    if 0 < hay < 1:
        u = hay; morf(L, lambda q: [vezir(q, i, t, ku) for i in (1, 3, 0, 2, 4)], lambda q: ordu(q, t=t), u, k=.3); morf(L, lambda q: bayezid(q, t, **bk), lambda q: ikili_b(q, t), u, k=.2)
        [suclu(Kay(L, 0, 420*gec(u, 0, .6)), i, t) for i in range(5)] if t < 57 else [suclu(Kay(L, 0, 420*(1-gec(1-u, .4, 1))), i, t) for i in range(5)]
    elif hay >= 1: ordu(L, t=t); ikili_b(L, t)
    # nedim: vezirlerin arasından öne itilir
    nx = 1480-640*(yay(t, 46.6, 5.5, 4) if t > 46.6 else 0); ny = 925; gir = gec(t, 46.3, 46.9)
    if t > 46.3:
        h = hay; x = ara(nx, 520+(t-54)*26, h) if h > 0 else nx; s = ara(1.02, .66, h); y = ara(ny, 760, h)
        if t > 60.4: x = nx
        if t < 46.9: q = L.yavru(); nedim(q, t, nx, ny, 1.02); L.bas_(q, gir)
        else: nedim(L, t, float(x), float(y), float(s), vur=vur, yuru=t*7*(h >= 1) if h >= 1 else 0., ayna=h < .5, agiz=.6*abs(np.sin(t*6.1))*(nab(t, 49.0, 52.2) or nab(t, 52.5, 56.4) or nab(t, 56.9, 58.6)), goz=(.6, -.3))
def ikili_b(q, t): x = 300+(t-54)*26; bayezid(q, t, x=x, y=745, s=.78, yuru=t*7+1.6, elde=sancak(t), on=((104, 96), (112, 96)), kas=.4, goz=(.8, 0))
class Kay:
    """Levha'yı kaydırılmış dünya ile sarar."""
    def __init__(s, L, dx, dy): s.__dict__['L'] = L; s.__dict__['d'] = np.array([dx, dy], float)
    def __getattr__(s, n):
        f = getattr(s.L, n)
        if n in ('bicim', 'cizgi', 'yaldiz', 'cevre', 'serit', 'leke'):
            def g(P, *a, **k):
                if k.get('kat'): k['kat'] = [(np.asarray(q)+s.d, w) for q, w in k['kat']]
                if k.get('eri'): e = k['eri']; k['eri'] = (np.asarray(e[0])+s.d, e[1], e[2])
                return f(np.asarray(P, float)+s.d, *a, **k)
            return g
        if n == 'golge': return lambda x, y, *a, **k: f(x+s.d[0], y+s.d[1], *a, **k)
        return f
    def __setattr__(s, n, v): setattr(s.L, n, v)

# ---------- 4. Hindistan: davul → fil, ateşli develer ----------
def sahne5(L, t):
    """Kamera davulu izleyip sağa kayar; dünya x + 1920."""
    p = gec(t, 62.0, 63.5); L.kam(960+1920*p, 540, 1, ofs=(2505-960, -20)); ox = 1920
    if p < .999: sahne4_son(L, t)
    dv = lambda q, x, y, s: davul_(q, lambda P: don(P, s=s, x=x, y=y, a=(x-840)/210), s, 0, 0, 62, 1)
    u = gec(t, 62.0, 63.4); x = ara(880, ox+1300, u); y = 800-260*np.sin(np.pi*u)*.8-u*180
    don_ = gec(t, 70.6, 72.0); git = max(0, t-71.6)
    H1 = [(56, 6), (96, 40), (138, 10), (150, -60), (128, -120), (100, -140)]; H0 = [(56, 6), (92, 70), (98, 150), (92, 220), (112, 262), (140, 262)]
    F = [(1300, 540, 1.15), (1660, 500, .92), (1010, 470, .70)]
    def filler(q, i):
        X, Y, s = F[i]; kork = gec(t, 69.0, 70.4); h = ara(H1 if i != 1 else H0, H0, .5+.5*np.sin(t*1.7+i*2)) if t < 68.6 else ara(H1, H0, gec(t, 70.4, 71.6)); fil_yan(q, ox+X+kork*70+22*np.sin(t*24)*kork*(1-don_)*.2, Y, s, faz=t*2.0+i, ayna=True, hortum=h, kulak=.5+.5*np.sin(t*3+i), tohum=i, hiz=.35+.5*kork, goz=(0, 0))
    def giden(q, i): X, Y, s = F[i]; fil_yan(q, ox+X+70+git*(40+git*90), Y, s, faz=t*3.4+i, hortum=H0, kulak=.3, tohum=i, hiz=.8)
    if t < 63.4: dv(L, x, y, 1+.4*u)
    else:
        w = (t-63.4)/1.15
        for i in (2, 1, 0):
            if t > 70.6: morf(L, lambda q: filler(q, i), lambda q: giden(q, i), (t-70.6-.12*i)/1.0, k=.1)
            elif i == 0: morf(L, lambda q: dv(q, ox+1300, 620, 1.4), lambda q: filler(q, 0), w, k=.2)
            else: morf(L, lambda q: dv(q, ox+F[i][0], F[i][1]+100, .4), lambda q: filler(q, i), (t-63.9-.25*i)/1.0, k=.2) if t > 63.9+.25*i else None
    # Timur'un atlıları soldan gelir, ürker
    for i, (X, Y, s, r) in enumerate([(330, 470, .72, 'kir'), (470, 640, .98, 'boz')]):
        g = gec(t, 64.0+.2*i, 65.4+.2*i); kac = gec(t, 66.2, 67.9); sh = np.exp(-((t-66.0-.15*i)/.42)**2)
        if t < 68.3: xx = ox+X-900*(1-g)-1000*kac**1.5; ay = kac > .02 and t > 66.5; D, A = at(L, xx, Y, s, faz=t*9+i*2, hiz=.9 if g < 1 or ay else .15, sahlan=.9*sh, yele=.6, renk=r, ayna=ay, agiz=sh); binici(L, D, s, renk=('boz', 'kir')[i], kulah='boz', kusak='odun', kas=.9*sh-.3, agiz=sh, tip='kulah', basr='boz', tohum=t, goz=(.7, 0))
    for i, (X, Y, s) in enumerate([(150, 430, .72), (420, 560, .95), (60, 640, 1.05)]):
        g = (t-68.2-.22*i)
        if g > 0: xx = ox-420+X+g*330-90*max(0, g-2.6)**1.5; deve(L, xx, Y, s, faz=t*8+i*2, alev=1, t=t*1.6, tohum=i) if xx < ox+2300 else None
def sahne4_son(L, t): sahne4(L, min(t, 63.6))

# ---------- 5. tas, toz, filler ----------
def yuzuk(t): return [((t-a)/1.25) for a in (77.2, 78.3, 79.2, 79.9)]
def b_yakin(q, t):
    k = gec(t, 81.0, 82.4); ac = gec(t, 82.5, 83.1); insan(q, 470, 1290, 2.5, kulah='altin', kusak='altin', kas=-.3+1.3*k, goz=(.55+.4*gec(t, 80.6, 81.0), -.55*k), agiz=.10*k+.75*ac*(.75+.25*abs(np.sin(t*8.5))), a=-.03*k, on=((126, 120), (170, 118-30*k)), arka=((-120, 100), (-70, 170)), parmak=k)
def toz(L, t, g):
    if g <= .01: return
    r = np.random.default_rng(2); D = np.zeros((L.h//4, L.w//4), np.float32); yy, xx = np.mgrid[0:L.h//4, 0:L.w//4].astype(np.float32); sc = L.S/4
    for i in range(34): x, y = 1920-r.random()*1350*g+30*np.sin(t*.9+i), 960-r.random()*720+20*np.cos(t*.7+i*2); w = (90+130*r.random())*(.6+.6*g); D += (.16+.14*r.random())*np.exp(-(((xx-x*sc)/(w*sc))**2+((yy-y*sc)/(w*.72*sc))**2)*1.2)
    D = cv2.resize(D, (L.w, L.h), interpolation=cv2.INTER_LINEAR)*(1+.35*L.g)*g; L.yikama(np.clip(D, 0, .9)*.75)
    for i in range(9): x, y = 1880-r.random()*1100*g+40*np.sin(t*.8+i), 930-r.random()*560; s = 50+60*r.random(); a = t*.7+i; L.cizgi(np.array([(x+s*q*np.cos(q*7+a), y+s*q*.7*np.sin(q*7+a)) for q in np.linspace(.15, 1, 26)]), 5, guc=.35*g, uc=(.1, .1))
FY = [(1700, 380, 1.05, 81.35), (1050, 400, .82, 81.75), (1395, 430, 1.32, 80.9)]
def sahne6(L, t):
    sars = 0
    for a in (77.2, 78.3, 79.2, 79.9, 80.6, 81.3, 82.0): sars += 7*np.exp(-(t-a)*7)*np.sin((t-a)*50) if t > a else 0
    bor = gec(t, 83.35, 83.7); sars += 16*bor*np.sin(t*70)*(t < 85); L.kam(960, 540+sars, 1, ofs=(2505, 0)); dg = gec(t, 79.6, 80.8); toz(L, t, dg)
    if t < 80.7:
        gir = yay(t, 75.9, 5, 4); f = lambda q: tas(q, 900, 560+900*(1-gir), 1.7, yuzuk(t), a=.012*np.sin(t*1.3)); w = (t-79.75)/.95; morf(L, f, lambda q: b_yakin(q, t), w, k=.2)
    for i, (x, y, s, t0) in enumerate(FY):
        if t > t0:
            g = gec(t, t0, t0+1.5); xx, yy = x+(1-g)*170, y+(1-g)*36+5*np.sin(t*4+i); H0 = np.array([(0, 40), (0, 130), (-14+8*np.sin(t*2+i), 230), (-40, 320), (-90, 350), (-128, 330)], float); H1 = np.array([(0, 40), (-6, 120), (-54, 186), (-128, 176), (-176, 96), (-196, 4)], float); h = ara(H0, H1, gec(t, 82.9, 83.45)) if i == 2 else H0
            q = L.yavru(); fil_on(q, xx, yy, s, hortum=h, bak=(-1, .6), kulak=.4*np.sin(t*2.4+i)+(.8*bor if i == 2 else 0), tohum=i, ac=bor*(i == 2)); L.bas_(q, gec(t, t0, t0+.8)); toz(L, t, dg*(1-g)*.8) if g < 1 else None
    if t >= 80.7: b_yakin(L, t)
    if bor > 0:                                                           # borudan çıkan mürekkep ekranı kapatır
        g = gec(t, 83.5, 84.9); c = np.array([1395-196*1.32, 430+4*1.32]); a0 = np.pi*1.08; r = np.random.default_rng(5)
        for i in range(8): a = a0+(i-3.5)*.13; l0, l1 = 60+260*((t*1.9+i*.37) % 1)*(1-g), 0; d = np.array([np.cos(a), np.sin(a)]); L.cizgi(np.array([c+d*(40+l0+q*(70+30*(i % 3))) for q in np.linspace(0, 1, 5)]), 13, uc=(.3, .1)) if g < .5 else None
        if g > 0: th = np.linspace(0, 2*np.pi, 160, endpoint=False); R = g**1.6*2300; w = 1+.16*np.sin(th*5+1)+.10*np.sin(th*11+t*2)+.07*np.sin(th*23); L.bicim(np.c_[c[0]+R*w*np.cos(th), c[1]+R*w*np.sin(th)*.9], 'koyu', yog=2.4, kenar=.4, gen=30, kont=0)
def sahne7(L, t):
    L.kam(960, 540, 1, ofs=(5000, 300)); hx, hy = 1660, 905; hokka(L, hx, hy, 1.35); g = 1-gec(t, 85.6, 87.6)
    gr = []
    for k in range(32): b, i = divmod(k, 5); sr, kl = divmod(b, 4); gr.append((250+kl*345+i % 3*92+(46 if i > 2 else 0), 190+sr*300+(i//3)*92, .84))
    tk = lambda k: 88.2+5.3*(k/32)**.92; aktif = None
    for k, (x, y, s) in enumerate(gr):
        u = (t-tk(k))/max(.16, tk(k+1)-tk(k)); u > 0 and minik_fil(L, x, y, s, min(1, u), k)
        if 0 <= u < 1: aktif = (x-46+u*110, y+20*np.sin(u*20))
    if g > 0: th = np.linspace(0, 2*np.pi, 160, endpoint=False); R = 34+g**1.5*2300; w = 1+(.16*np.sin(th*5+1)+.10*np.sin(th*11-t*2)+.07*np.sin(th*23))*min(1, g*3); L.bicim(np.c_[hx+R*1.4*w*np.cos(th), hy-150+R*w*np.sin(th)*(.35+.65*min(1, g*2))], 'koyu', yog=2.4, kenar=.4, gen=30, kont=0, alfa=min(1, g*9))
    if t > 86.9:
        a = np.array([1660, 770.]); p = np.array(gr[0][:2])
        if t < 87.5: uc = ara([2300, 1300], a, gec(t, 86.9, 87.5))
        elif t < 88.2: uc = ara(a, p, gec(t, 87.6, 88.2))+[0, -60*np.sin(np.pi*gec(t, 87.6, 88.2))]
        elif aktif is not None: uc = np.array(aktif)
        else: uc = ara(np.array(gr[-1][:2])+[60, 0], [1500, 820], gec(t, 93.6, 94.6))
        el(L, uc[0], uc[1], .8, a=.03*np.sin(t*2.2))
def alt_yazi(L, t):
    for a, b, m in ALT:
        if a <= t < b:
            g = min(1, (t-a)/.18, (b-t)/.18); return m, g
    return None, 0
def ham(t, S=1.):
    L = Levha(S); L.kam()
    if t < 13.9: L.kam(960, 540-10*gec(t, 2, 5), 1+.03*gec(t, 0, 6)*(1-gec(t, 6, 9))) if t < 9 else None; sahne1(L, t)
    elif t < 24.2: sahne2(L, t)
    elif t < 34.4: sahne3(L, t)
    elif t < 62.0: L.kam(960, 540, 1, ofs=(2505-960, -20)); sahne4(L, t)
    elif t < 75.9: sahne5(L, t)
    elif t < 85.2: sahne6(L, t)
    else: sahne7(L, t)
    return L
def kare(t, S=1.):
    L = ham(t, S); im = L.bitir(.30+.10*np.sin(t*.7)); return im
if __name__ == '__main__':
    import sys
    from concurrent.futures import ProcessPoolExecutor
    T = [float(x) for x in sys.argv[2].split(',')]; S = float(sys.argv[3]) if len(sys.argv) > 3 else .33
    with ProcessPoolExecutor(4) as p: R = list(p.map(kare, T, [S]*len(T)))
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    for r, t in zip(R, T): cv2.putText(r, f'{t:.1f}', (8, 24), 0, .7, (200, 30, 20), 2)
    while len(R) % n: R.append(np.zeros_like(R[0]))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(R[i:i+n]) for i in range(0, len(R), n)])[..., ::-1])
