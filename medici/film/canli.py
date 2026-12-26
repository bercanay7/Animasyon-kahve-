"""Hareketli kişiler: oturan, yakın plan, atlı; göz kırpma ve konuşma. Yüz hiçbir planda donuk kalmaz."""
from plan import *; from figur import _p; from esya import _kanat
import zlib
def kirpar(t, s=0): """yaklaşık 3,4 saniyede bir göz kırpar"""; u = (t+s*1.37) % 3.4; v = (t+s*.77) % 7.9; return 1-max(math.exp(-((u-1.7)/.075)**2), math.exp(-((v-3.1)/.075)**2))
def konusur(t, i0, i1=None):
    """cümlenin sözcükleri sırasında ağız: 0..0,7"""
    for i in ([i0] if i1 is None else [i for i in Z if i0 <= i <= i1]):
        for w in W_[i]:
            if w[1] <= t <= w[2]: u = (t-w[1])/max(.08, w[2]-w[1]); return (.2+.5*abs(math.sin(t*12.3+len(w[0]))))*min(1., u*5, (1-u)*5+.15)
    return 0.
def nefes(t, s=0, g=2.5): return g*math.sin(t*1.35+s*2.1)
def yuz_k(t, kim, **k): s = zlib.crc32(kim.encode()) % 9; k = dict(k); k['goz'] = k.get('goz', 1.)*kirpar(t, s); return k
def yari(kim, t, x, y, k=2., ters=False, egik=0., kollar=(), kurk=None, gen=1., motif=None, onde=(), renk=None, ton=None, bas=True, **y_):
    """bel plan: baş ortası (x, y); kollar: kol() parçaları sahne koordinatında değil, kişinin kendi biriminde"""
    q = KIM[kim]; te = q['y'].get('ten', 'ten'); O = boyun(te)+govde(renk or q['renk'], kurk, gen, q['ic'], motif, ton=q['ton'] if ton is None else ton)+(T(bas_(kim, **yuz_k(t, kim, **y_)), don(-egik, 14, 58)) if bas else [])
    for w in kollar: O += w
    return T(tek(O+list(onde), f'K|{kim}|yari'), tasi(x, y+nefes(t, len(kim)))@olc(-k if ters else k, k))
def oturan(kim, t, kollar=(((-40, 250), (-120, 268), .3),), egik=0., renk=None, ton=None, bas=True, **y_):
    """yandan oturan kişi, sola bakar. baş (0,0), oturak y=352, ayak y=612"""
    q = KIM[kim]; r = renk or q['renk']; tn = q['ton'] if ton is None else ton; te = q['y'].get('ten', 'ten'); O = []
    if len(kollar) > 1: O += kol((-22, 132), *kollar[1][:2], r, (50, 44, 30), 380, tn-.22, tut=kollar[1][2], ten=te)
    O += [Parca(egri([(-150, 590), (-176, 600), (-196, 612), (-112, 614), (-100, 590)], n=5), 'agac', 84, ton=-.45, dikis=.6)]
    O += [_p([(-40, 296), (-116, 286), (-166, 300), (-182, 340), (-172, 440), (-184, 596), (-84, 602), (-84, 450), (-60, 396), (40, 392), (84, 360), (70, 300)], r, 86, tn-.10, (.7, .45, .15), n=8, sert=(5, 6), dikis=.9)]
    O += [Parca(serit([(-150, 330), (-134, 440), (-140, 594)], (.6, 7, 4), 7), r, 87, ton=tn-.5, dikis=0, a=.6), Parca(serit([(40, 330), (-60, 350), (-150, 316)], (.6, 6, 1), 7), r, 88, ton=tn-.5, dikis=0, a=.6)]
    O += boyun(te)+[_p([(4, 66), (-34, 86), (-60, 128), (-66, 220), (-62, 312), (-30, 352), (60, 360), (84, 330), (82, 210), (68, 118), (36, 76)], r, 89, tn, (.15, .5, .14), n=9, dikis=.9)]
    if q['ic']: O += [_p([(-22, 82), (-34, 100), (-46, 200), (-46, 312), (-22, 330), (-18, 200), (-6, 96)], q['ic'], 95, .02, (.1, .4, .1), n=7, dikis=.6)]
    if bas: O += T(bas_(kim, **yuz_k(t, kim, **y_)), don(-egik, 14, 56))
    if kollar: O += kol((22, 134), *kollar[0][:2], r, (62, 54, 36), 400, tn+.04, tut=kollar[0][2], elo=1.08, ten=te)
    return tek(O, f'K|{kim}|oturan')
def at_(t, hiz=1., renk='tugla', ton=-.35, ortu='kizil', s=0):
    """at, sola bakar; toynak (0,0) hattında, boyu ~560"""
    f = t*5.*hiz; O = []; bac = lambda x, y, a, b_, arka: [Parca(serit([(x, y), (x+38*math.sin(a), y+96*math.cos(a)), (x+38*math.sin(a)+46*math.sin(a+b_), y+96*math.cos(a)+92*math.cos(a+b_))], (52, 28, 19), 7), renk, 100+s+arka, .3, .7, ton-(.32 if arka else .05), (.1, .4, .1), dikis=.8), Parca(kutu(x+38*math.sin(a)+46*math.sin(a+b_)-15, y+96*math.cos(a)+92*math.cos(a+b_)-6, 27, 18), 'kara', 104+s+arka, dikis=.6)]
    y0 = -196+5*math.sin(f*2); g = lambda ph: (.42*math.sin(f+ph)*min(1, hiz), .5*max(0, math.sin(f+ph+1.2))*min(1, hiz))
    O += bac(-118, y0, *g(3.3), 1)+bac(150, y0, *g(.2), 1)
    O += bac(-134, y0+4, *g(0), 0)+bac(166, y0+4, *g(3.0), 0)
    O += [_p([(186, y0-110), (228, y0-100), (246, y0-20), (230, y0+70), (214, y0+110), (212, y0+20), (196, y0-40)], renk, 98+s, ton-.35, dikis=.7)]
    O += [_p([(-150, y0-128), (-60, y0-108), (60, y0-120), (160, y0-128), (208, y0-84), (206, y0-8), (164, y0+40), (40, y0+34), (-80, y0+44), (-150, y0+16), (-176, y0-50)], renk, 110+s, ton, (1.4, .5, .15), n=9, dikis=1.)]
    n = 6*math.sin(f+.6)*min(1, hiz); O += T([_p([(-108, y0-120), (-150, y0-200), (-196, y0-262), (-244, y0-262), (-300, y0-214), (-318, y0-196), (-306, y0-176), (-262, y0-190), (-232, y0-186), (-206, y0-110), (-168, y0-24), (-120, y0-30)], renk, 114+s, ton+.02, (.5, .45, .15), n=9, sert=(5, 6), dikis=1.), _p([(-110, y0-124), (-134, y0-188), (-180, y0-254), (-206, y0-286), (-190, y0-246), (-160, y0-190), (-128, y0-120)], 'kara', 116+s, .08, dikis=.7), Parca(A((-214, y0-258), (-222, y0-300), (-196, y0-264)), renk, 117+s, ton=ton-.1, dikis=.7), Parca(daire(-250, y0-232, 5, n=12), 'kara', 118+s, dikis=.3), Parca(serit([(-300, y0-190), (-262, y0-218), (-196, y0-200)], 6, 5), 'kizil', 119+s, dikis=.5)], don(.012*n, -110, y0-60))
    return O+([Parca(egri([(-62, y0-116), (70, y0-124), (92, y0-20), (74, y0+52), (-40, y0+52), (-70, y0-20)], n=6, sert=(3, 4)), ortu, 120+s, ton=-.05, yon=(.4, .4, .15), dikis=.8)] if ortu else [])
def atli(kim, t, hiz=1., at_renk='tugla', at_ton=-.35, kollar=(((-60, 240), (-150, 262), .9),), renk=None, elde=(), **y_):
    f = 5*math.sin(t*10*hiz)*min(1, hiz); q = oturan(kim, t, kollar, renk=renk, **y_); q = [p for p in q]; return tek(at_(t, hiz, at_renk, at_ton)+T(q+list(elde), tasi(26, -196-112-338*.76+f)@olc(.76)), f'K|{kim}|atli')
def tasin(q, x, y, k=1., ters=False, a=0.): return T(q, tasi(x, y)@don(a)@olc(-k if ters else k, k))
def isim(t0, t1, s_, y=170, boy=92, renk=(250, 224, 160)): UST.append((t0, t1, lambda im, t: yazi(im, s_, y, boy, belir(t, t0, t1), 'Cinzel_900Black.ttf', renk)))
def kose(t0, t1, s_, x=0, y=170, boy=80, renk=(246, 236, 214)): UST.append((t0, t1, lambda im, t: yazi(im, s_, y, boy, belir(t, t0, t1), 'Cinzel_900Black.ttf', renk)))
def yanda(t0, t1, s_, x, y, boy=60, renk=(246, 236, 214)):
    """karede istenen yere yazı"""
    UST.append((t0, t1, lambda im, t: yaz_yer(im, s_, x, y, boy, belir(t, t0, t1), renk)))
def yerde(t0, t1, s_, P, dy=70, boy=60, renk=(246, 236, 214)):
    """haritadaki noktanın altına, kamera nereye giderse gitsin"""
    def f(im, t): q = uygula(simdi(t), A(P))[0]; return yaz_yer(im, s_, q[0], q[1]+dy, boy, belir(t, t0, t1), renk)
    UST.append((t0, t1, f))
def yaz_yer(im, s_, x, y, boy, a, renk):
    k = np.zeros_like(im); w = skia.Font(yuz_tipi('Cinzel_900Black.ttf'), boy).measureText(s_); M = np.float32([[1, 0, (x-960)*OLC], [0, 1, 0]]); m = yazi(np.zeros_like(im), s_, y, boy, 1., 'Cinzel_900Black.ttf', renk); g = yazi(np.full_like(im, 255), s_, y, boy, 1., 'Cinzel_900Black.ttf', (0, 0, 0)); m = cv2.warpAffine(m, M, (PW, PH)); g = cv2.warpAffine(g, M, (PW, PH), borderValue=(255, 255, 255)); al = 1-g.astype(f32)/255; return np.clip(im*(1-al*a)+m*a, 0, 255).astype(np.uint8)
def sir(n, a, c): return [a+(c-a)*i/max(1, n-1) for i in range(n)]
def gorun(L, a):
    """a: 0 yok, 1 var. Taş saydamlaşır; insan saydamlaşmaz, tek levha gibi dönerek gelir gider"""
    if a >= .999: return L
    if a <= .003: return []
    G, gor = {}, {}
    for i, p in enumerate(L):
        if p.ad and p.ad[:2] in ('K|', 'M|') and (p.kes is None or p.ad[:6] == 'M|pul|'):
            g = p.ad.split(':')[0]; w = gor.setdefault(g, [0, set()])
            if p.ad in w[1]: w[0] += 1; w[1] = set()
            w[1].add(p.ad); G.setdefault(f'{g}|{w[0]}', []).append(i)
    if not G: return [p.kop(a=p.a*a) for p in L]
    M = {}; e = max(.02, math.sin(a*math.pi/2))
    for I in G.values(): c = np.vstack([L[i].P for i in I]); M.update({i: olc(e, 1, (c[:, 0].min()+c[:, 0].max())/2, 0) for i in I})
    return [p.t(M[i]) if i in M else p.kop(a=p.a*a) for i, p in enumerate(L)]
def dus(L, v, dy=-120, d=.0):
    """yerine düşen taş: v 0..1"""
    v = min(1, max(0, v)); w = otur(v); return [] if v <= 0 else L if v >= 1 else [p.t(tasi(0, dy*(1-w))).kop(kalk=(1-w)*1.2+p.kalk, a=p.a*min(1, v*3)) for p in L]
def kon(t, a, sure=.55): return (t-a)/sure
def elde(L, x, y, a=0., sap=230):
    """hançer/kılıç elde: kabza (x, y)'de; uç yönü a=0 aşağı, pi/2 sola, pi yukarı, -pi/2 sağa"""
    return T(L, tasi(x, y)@don(a)@tasi(0, sap))
def hanc(x, y, a=0., k=1., s=0): return elde(hancer(k, s), x, y, a, 230*k)
def kili(x, y, a=0., k=1., s=0): return elde(kilic(k, s), x, y, a, 588*k)
def kolla(L, *K):
    """kolu kişiye bağlar: geçişte gövdeyle birlikte döner"""
    g = next(p.ad for p in L if p.ad and p.ad[:2] == 'K|').split(':')[0]; return list(L)+[p for k in K for p in tek(k, g)]
def uzan(S, H, renk, w=(120, 110, 76), buk=90, **k):
    """omuzu S'de duran, eli H'ye uzanan kol; dirsek aşağıda"""
    S, H = A(*S), A(*H); d = S-H; n = max(1., np.hypot(*d)); k.setdefault('elo', 2.2); return T(kol(tuple(d), tuple(d*.52+A(0, buk)), tuple(d/n*46+A(0, 12)), renk, w, **k), tasi(*H))
