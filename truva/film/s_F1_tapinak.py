"""F05 "Apollon'a sorduk": altı sütunlu, üçgen alınlıklı Yunan tapınağı (altın çizgi). python s_F1_tapinak.py -> parca/sF1_tapinak (json: kapi, esik)
Yapı elle çizildi (Dor düzeni); alınlıktaki güneş filmin kendi güneşi (m_gunes); basamaktaki elçi masal_yap.tapinak'takiyle aynı (Salvator Rosa, Met 397926, CC0)."""
from masal_arac import *
from masal_yap import figur, ELCI
def kur():
    X0, Y0 = 5760., -280.; tv = Tuval(2200, 1240, 1.6); cx = 1100.; r = np.random.default_rng(7); C = lambda P, w=2., t=None, a=1., uc=(.7, .7), **k: tv.cizgi(P, w, t, a, uc=uc, **k); T = lambda y: float(np.interp(y, [130, 312, 470, 930, 1060], [1., .80, .62, .16, .0]))      # yerden tepeye çizilir
    yt, yb = 470, 930; SX = [cx+212*i for i in (-2.5, -1.5, -.5, .5, 1.5, 2.5)]
    # cella duvarı: sütun aralarında sık dikey tarama, ortada kapı
    for x in np.arange(cx-560, cx+561, 11): abs(x-cx) > 74 and C([(x, yt+6), (x, yb)], .9, (.30, .55), .42+.10*r.random(), titre=.3, tohum=int(x))
    for y in range(500, 930, 43): C([(cx-560, y), (cx-78, y)], .8, (.3, .5), .34); C([(cx+78, y), (cx+560, y)], .8, (.3, .5), .34)
    tv.sil([(cx-76, 536), (cx+76, 536), (cx+82, yb), (cx-82, yb)])
    for s in (-1, 1): C([(cx+s*66, yb), (cx+s*60, 560)], 4.2, (.20, .5)); C([(cx+s*80, yb), (cx+s*73, 546)], 1.8, (.2, .5)); C([(cx+s*(66+3), yb-4), (cx+s*63, 566)], 1.2, (.2, .5))
    C([(cx-84, 546), (cx+84, 546)], 2.6, (.5, .56)); C([(cx-62, 560), (cx+62, 560)], 3.4, (.5, .56)); C([(cx-90, 534), (cx+90, 534)], 3., (.5, .58))
    # sütunlar: şişkin gövde (entasis), yivler; dış yan koyu
    for i, x in enumerate(SX):
        g = lambda v: 41-9*v+2.6*math.sin(v*math.pi); v = np.linspace(0, 1, 30); y = yb-(yb-yt-40)*v; w = np.array([g(q) for q in v]); tv.sil(np.vstack([np.stack([x-w-1, y], 1), np.stack([x+w+1, y], 1)[::-1]])); ic = 1 if x < cx else -1            # kapıya bakan yan aydınlık
        for q in np.linspace(-1, 1, 9): h = math.sin(q*math.pi/2); kn = abs(q) > .99; C(np.stack([x+w*h, y], 1), 4.2 if kn else 1.5+1.1*max(0, h*ic), (.16, .62), 1. if kn else .72+.28*max(0, h*ic), uc=(1, 1))
        for q in np.arange(.5, .98, .055): h = -ic*q; C(np.stack([x+w*h, y], 1), 1., (.2, .62), .55, uc=(1, 1))
        ku = yt; tv.sil([(x-58, ku), (x+58, ku), (x+58, ku+18), (x+36, ku+44), (x-36, ku+44), (x-58, ku+18)]); C([(x-34, ku+43), (x+34, ku+43)], 2.6, (.60, .63)); C([(x-33, ku+37), (x+33, ku+37)], 1.4, (.60, .63)); C([(x-33, ku+35), (x-44, ku+26), (x-52, ku+17)], 3., (.62, .64)); C([(x+33, ku+35), (x+44, ku+26), (x+52, ku+17)], 3., (.62, .64)); C([(x-58, ku+17), (x+58, ku+17), (x+58, ku), (x-58, ku), (x-58, ku+17)], 2.8, (.62, .66), uc=(1, 1))
    # taban: üç basamak
    for i in range(3): a, y0 = 628+i*46, yb+i*36; tv.sil([(cx-a, y0), (cx+a, y0), (cx+a, y0+36), (cx-a, y0+36)]); C([(cx-a, y0), (cx+a, y0)], 3.8, (.08-.03*i, .16-.03*i)); C([(cx-a, y0), (cx-a, y0+36)], 3., (.08, .1)); C([(cx+a, y0), (cx+a, y0+36)], 3., (.08, .1)); [C([(x_, y0+5), (x_+r.uniform(-2, 2), y0+r.uniform(18, 33))], .9, (.05, .12), .55) for x_ in np.arange(cx-a+8, cx+a-6, 9) if abs(x_-cx) > 96+i*22]
    C([(cx-770, yb+108), (cx+770, yb+108)], 3.4, (0., .06))
    # taşıyıcı kiriş, friz (üç yivli plakalar), saçak
    A = 604; tv.sil([(cx-A-44, 312), (cx+A+44, 312), (cx+A+44, yt-1), (cx-A-44, yt-1)]); [C([(cx-A, y), (cx+A, y)], w, (.66, .74)) for y, w in ((yt-2, 3.4), (438, 1.4), (424, 1.4), (404, 3.), (398, 1.4), (340, 2.6))]; [C([(cx+s*A, yt-2), (cx+s*A, 340)], 3.4, (.66, .72)) for s in (-1, 1)]
    for i in range(-11, 12):
        if i % 2 == 0 or abs(i) == 11: x = cx+i*53; [C([(x+d, 342), (x+d, 398)], 2.6 if abs(d) > 15 else 1.7, (.72, .77), uc=(1, 1)) for d in (-18, -6, 6, 18)]; C([(x-20, 409), (x+20, 409)], 2.2, (.7, .74))
    [C([(cx-B, y), (cx+B, y)], w, (.76, .82)) for y, w, B in ((334, 1.6, A+20), (326, 3.4, A+44), (312, 3.6, A+44))]; [C([(cx+s*(A+44), 312), (cx+s*(A+44), 326)], 3.4, (.78, .8)) for s in (-1, 1)]
    # alınlık: üçgen, içinde güneş
    tp = 118; [tv.sil([(cx-A-52, 312), (cx+A+52, 312), (cx, tp-6)])]
    for d, w in ((0, 4.4), (15, 1.8), (27, 3.2)): k = (A+48-d*3.4); [C([(cx+s*k, 312-d*.12), (cx, tp+d*1.08)], w, (.80, .95), uc=(1, 1)) for s in (-1, 1)]
    for s in (-1, 1):
        for q in np.arange(.10, .74, .026): x = cx+s*(A-70)*(1-q); yy = 312-(312-tp-46)*q; C([(x, 306), (x, yy+7)], .95, (.80, .92), .55)
    g = cv2.imread(PARCA+'m_gunes.png', -1)[..., 3].astype(f32)/255; sc = .118; h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w]; disk = np.clip((np.hypot(xx-w/2, yy-h/2) < w*.47)*1., 0, 1).astype(f32); tv.koy(g**.8, cx-w*sc/2, 236-h*sc/2, sc, ort=disk); m = tv.t.shape; yy, xx = np.mgrid[0:m[0], 0:m[1]]; q = np.hypot(xx/1.6-cx, yy/1.6-236); tv.t[q < 84] = (.94+.06*q[q < 84]/84)
    for x, y, b in ((cx, tp-16, 15), (cx-A-44, 296, 12), (cx+A+44, 296, 12)): th = np.linspace(0, 2*math.pi, 26); P = np.stack([x+b*np.cos(th), y+b*np.sin(th)], 1); tv.sil(P); C(P, 2.6, (.95, .99), uc=(1, 1)); C([(x-b*.8, y+b+3), (x+b*.8, y+b+3)], 3., (.93, .95))
    # zemin: birkaç kır çizgisi; elçi basamağın önünde
    for i in range(30): x = cx+r.uniform(-1000, 1000); y = yb+124+r.uniform(0, 1)**1.4*150; abs(x-cx) > 210 and C([(x, y), (x+r.uniform(40, 150), y+r.uniform(-3, 3))], 1.3, (0, .1), .5, uc=(.1, .1))
    fs = .190; fi, fo = figur('masal/met_397926.jpg', (290, 190, 1080, 1840), ELCI, 1.5, ek=[[(946, 222), (962, 222), (928, 562), (908, 562)], [(893, 790), (914, 796), (842, 1722), (808, 1716)]], kont=2.0, sc=fs); ex, ey = cx-330, 782; tv.koy(fi*.95, ex, ey, fs/1.5, None, fo, ayna=True, t=.12)
    tv.dolu([(cx-A-46, 326), (cx-A-46, 312), (cx, tp-8), (cx+A+46, 312), (cx+A+46, 326), (cx+A+2, yt), (cx+590, yb), (cx+720, yb+108), (cx-720, yb+108), (cx-590, yb), (cx-A-2, yt)]); kaydet('sF1_tapinak', tv, (cx, 1040), (cx, tp), X0, Y0, mil=(cx, 880), bilgi=dict(kapi=[cx+X0, 745+Y0], esik=[cx+X0, yb+Y0])); bak(tv.al(), VERI+'/sahne_F1/tapinak.jpg')
if __name__ == '__main__': kur()
