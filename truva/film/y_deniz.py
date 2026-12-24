"""Su düzeyinden deniz: ufuk, Tenedos adası, çarşaf gibi su (H02, K02 için). levha('y_deniz'): 800x450 birim, ufuk y=150, ada x 430..690.
Çizgileri baskıdaki denizin diliyle bizde çizildi, gök gerçek levhadan (Cleveland 1974.40, CC0).
  python y_deniz.py dene x0 y0 x1 y1 kat cikti | python y_deniz.py boya (4x, piramit)"""
import sys, time, numpy as np, cv2
import y_duzelt as Z, y_mine as M, boya
f32 = np.float32; W, H, U = 800, 450, 150.
ADA = [(428, 152), (440, 146), (452, 138), (470, 130), (488, 119), (508, 112), (526, 108), (541, 112), (556, 121), (572, 118), (590, 104), (606, 98), (622, 103), (636, 114), (650, 126), (664, 137), (680, 146), (694, 152)]
KOY = [(-4, 152), (-4, 128), (14, 124), (32, 130), (52, 137), (76, 144), (102, 149), (120, 152)]
AGAC = [(482, 125, 4), (494, 119, 5), (516, 111, 4), (532, 111, 5), (584, 111, 5), (598, 102, 6), (612, 101, 5), (630, 111, 4), (644, 122, 4), (8, 128, 6), (24, 129, 5), (44, 136, 4)]
def derin(y): return np.clip((y-U)/(H-U), 0, 1)
def cizgiler():
    L = np.full((H*4, W*4), 255., f32); r = np.random.default_rng(12); y = U+1.6
    f = lambda x, y, d: (.25+3.6*d)*(np.sin(x/(9+64*d)+y*.35+1.3*np.sin(y*.11))*(.55+.45*np.sin(x/(26+150*d)+y*.13))+.42*np.sin(x/(4.2+27*d)-y*.21+2*np.sin(y*.09))*(.35+.65*np.sin(x/(15+90*d)-y*.07)**2))
    while y < H+8:
        d = float(derin(y)); x = -r.uniform(0, 30+60*d)
        while x < W:
            b = r.uniform(26, 92)*(.55+1.5*d); q = np.arange(x, x+b, 2.+3*d); en = (.34+1.25*d**.8)*r.uniform(.75, 1.25); yy = y+f(q, y, d)+r.normal(0, .10+.4*d)+np.linspace(0, r.normal(0, .3+.9*d), len(q)); Z._ciz(L, np.stack([q, yy], 1), [en*.4, en, en*.9, en*.3]); x += b+r.uniform(-5, 9)*(.4+d)
        y += (1.70+8.6*d**.90)*r.uniform(.86, 1.14)
    L[:int(U*4)] = 255; L = np.clip(L, 0, 255).astype(np.uint8)
    op = [('sil', ADA, .2), ('sil', KOY, .2), ('ciz', ADA, 1.1), ('ciz', KOY, 1.1), ('ciz', [(420, 152.6), (560, 153.4), (704, 152.6)], .9), ('kivrim', [(500, 114), (526, 109), (552, 119)], [(462, 148), (510, 149), (560, 148)], 13, .55, 3), ('kivrim', [(574, 118), (606, 99), (634, 112)], [(566, 148), (610, 149), (668, 146)], 17, .55, 4), ('ciz', [(556, 121), (562, 132), (560, 148)], .9), ('tara', [(444, 144), (560, 140), (560, 151), (436, 151)], 0, 2.6, .4, 0, 5), ('tara', [(566, 140), (672, 141), (690, 151), (566, 151)], 0, 2.6, .4, 0, 6), ('tara', [(0, 134), (40, 136), (110, 150), (0, 151)], 3, 2.6, .45, 0, 7), ]+[q for x, y, g in AGAC for q in (('sil', [(x-g, y), (x-g*.8, y-g*1.1), (x, y-g*1.7), (x+g*.8, y-g*1.1), (x+g, y)], .15), ('ciz', [(x-g, y), (x-g*.8, y-g*1.1), (x, y-g*1.7), (x+g*.8, y-g*1.1), (x+g, y), (x-g, y)], .8), ('ciz', [(x-g*.4, y-g*.4), (x, y-g*.8), (x+g*.4, y-g*.4)], .5), ('ciz', [(x, y), (x, y+g*.5)], .8))]
    return Z.duzelt(L, op)
def tuval():
    r = lambda ad, s, p, **k: dict(ad=ad, sinif=s, cokgen=[list(map(float, q)) for q in p], **k)
    B = [r('gok', 'gok', [(-9, -9), (W+9, -9), (W+9, U+1.5), (-9, U+1.5)], kati='duz'), r('ada', 'yesil', ADA+[(560, 154)], alt='dag'), r('koy', 'yesil', KOY, alt='dag'), ]+[r(f'agac{n}', 'yesil', [(x-g, y), (x-g*.8, y-g*1.1), (x, y-g*1.7), (x+g*.8, y-g*1.1), (x+g, y)], alt='agac') for n, (x, y, g) in enumerate(AGAC)]
    T = M.Tuval('y_deniz', L4=cizgiler(), B=B, onbellek='yok', zemin='deniz', tohum=3); T.gokyer = (1.56, 6., 152.); return T
def pencere(T, x0, y0, x1, y1, kat):
    O = T.pencere(x0, y0, x1, y1, kat); h, w = O.shape[:2]; xx, yy = np.meshgrid(x0+np.arange(w, dtype=f32)/kat, y0+np.arange(h, dtype=f32)/kat); d = derin(yy); su = (T.al((np.isin(T.E, [0])*255).astype(np.uint8), x0, y0, h, w, kat, 2).astype(f32)/255)[..., None]
    g = 1-.30*np.exp(-d*16)-.10*d; ref = np.exp(-d*9)*(np.clip(1-np.abs(xx-562)/140, 0, 1)**.6*.42+np.clip(1-xx/110, 0, 1)*.30); isik = .12*np.exp(-((xx-330-.10*(yy-U))/(26+190*d))**2); K = (g*(1-ref)*(1+isik))[..., None]*np.stack([1+.05*np.exp(-d*6), np.ones_like(d), 1-.05*np.exp(-d*6)], -1).astype(f32)
    return np.clip(O*(1-su)+O*K*su, 0, 1)
if __name__ == '__main__':
    t = time.time(); k = sys.argv[1]; T = tuval(); print(f'kuruldu {time.time()-t:.1f}s')
    if k == 'dene': v = list(map(float, sys.argv[2:7])); cv2.imwrite(sys.argv[7], (pencere(T, *v)*255+.5).astype(np.uint8), [1, 92])
    else:
        O = np.zeros((H*4, W*4, 3), np.uint8)
        for y in range(0, H, 225):
            for x in range(0, W, 200): p = 8; im = pencere(T, x-p, y-p, x+200+p, y+225+p, 4)[p*4:-p*4, p*4:-p*4]; O[y*4:(y+225)*4, x*4:(x+200)*4] = (im*255+.5).astype(np.uint8)
        boya.piramit('y_deniz', O)
    print(f'{time.time()-t:.1f}s')
