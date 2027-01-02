"""Duvardaki gölgeler: genç baba, Paşa, çocuk. Yandan, tek parça; kollar ve kaşık aynı lekede birleşir."""
from ortak import *
KG = rgb('1a1024')
COC = [(-118, -84), (-138, -130), (-118, -186), (-60, -214), (-22, -216), (-16, -250, 's'), (34, -250, 's'), (40, -216), (88, -206), (126, -160), (118, -112), (84, -88, 's'), (80, -50), (74, -26, 's'), (98, 2), (78, 12, 's'), (88, 24), (78, 36), (82, 50), (66, 84), (20, 98), (-4, 94, 's'), (0, 126, 's'), (62, 146), (118, 190), (150, 430), (-170, 430), (-150, 200), (-96, 150), (-52, 130, 's'), (-52, 80), (-92, 20), (-92, -60)]
def birles(P):
    p = P[0]
    for q in P[1:]: p = skia.Op(p, q, skia.kUnion_PathOp) or p
    return p
def _kasikg(x, y, a, s=1.):
    """Gölge kaşık: sapın ucu (x,y), kepçe a yönünde ileride."""
    ca, sa = math.cos(a), math.sin(a); R = lambda u, v: (x+s*(u*ca-v*sa), y+s*(u*sa+v*ca)); return [firca([R(-30, 0), R(90, 0), R(190, 0)], 17*s, uc=(.9, .9), us=.1), egri([R(236+58*math.cos(w*.3927), 38*math.sin(w*.3927)) for w in range(16)])]
def el_yol(poz, x, y, a=0., s=1., ayna=1):
    """Duvardaki elin tek parça lekesi; (x,y) bilek. Parmaklar seçilir, yumruk gibi durmaz."""
    from el import POZ, _pr
    P = POZ[poz]; p = birles([egri(P['av'])]+[_pr(q, w_) for g_ in ('ark', 'on', 'bas') for q, w_ in P[g_]]); m = skia.Matrix(); m.setScale(s, s*ayna); m.postRotate(math.degrees(a)); m.postTranslate(x, y); q = skia.Path(p); q.transform(m); return q
def kol_yol(B, a, poz='kalem', kas=None, O=(128, 292), l=(215, 205), yd=1, s=1.45):
    """Omuzdan dirseğe, dirsekten bileğe inen kol; (Bx,By) bilek. kas: kaşığın açısı."""
    from kisi import dirsek
    D_ = dirsek(O, B, l[0], l[1], yd); P = [serit(ornek([O, (O[0]*.45+D_[0]*.55, O[1]*.45+D_[1]*.55), D_, (D_[0]*.5+B[0]*.5, D_[1]*.5+B[1]*.5), B], 30), np.linspace(112, 66, 30)), daire(D_[0], D_[1], 47), el_yol(poz, B[0]-8*math.cos(a), B[1]-8*math.sin(a), a, s)]
    if kas is not None: P += _kasikg(B[0]+s*88*math.cos(a)-s*14*math.sin(a), B[1]+s*88*math.sin(a)+s*14*math.cos(a), kas)
    return P
def yol_b(t, uz=0., kas=1., tur='hunkar', kol=True, ek=()):
    """tur: 'hunkar' baba · 'yasli' sakalı uzun baba · 'kavuk' Paşa · 'ak' oğul · 'yavuz' bıyıklı dede. uz: kolu uzanır; kas: elinde kaşık; ek: lekeye eklenen yollar."""
    sr = [(-74, -96), (-136, -112), (-166, -160), (-158, -222), (-108, -270), (-42, -288), (-36, -346), (4, -358), (42, -346), (48, -286), (112, -262), (154, -212), (156, -156), (124, -112), (80, -96)] if tur != 'kavuk' else [(-74, -96), (-142, -112), (-176, -160), (-170, -224), (-122, -276), (-54, -300), (-22, -304), (-14, -330), (22, -330), (30, -304), (70, -298), (132, -270), (170, -216), (168, -156), (130, -110), (80, -96)]
    yz = [(80, -60), (88, -30), (104, 6), (84, 18), (86, 44), (72, 66), (64, 104), (30, 140)] if tur != 'yasli' else [(80, -60), (88, -30), (104, 4), (84, 18), (88, 44), (84, 110), (50, 200), (14, 190)]
    P = [egri(sr+yz+[(54, 176), (150, 210), (208, 320), (226, 560), (230, 780), (-250, 780), (-234, 600), (-210, 320), (-150, 212), (-58, 176), (-66, 100), (-92, 40), (-84, -60)])]
    if tur in ('hunkar', 'yasli'): P.append(firca([(96, -226), (132, -330), (104, -424)], 32, bas=(.3, 1., .06)))
    if tur == 'yavuz': P.append(firca([(66, 34), (118, 50), (168, 16)], 24, uc=(.9, .05)))
    if isinstance(kol, dict): P += kol_yol(**kol)
    elif kol: B = (lerp(214, 470, uz), lerp(590, 330, uz)); P += [firca([(70, 320), (lerp(170, 280, uz), lerp(500, 440, uz)), B], 104, uc=(.95, .55), us=.2), daire(B[0]+30, B[1]-8, 46, 30)]; P += _kasikg(B[0]+44, B[1]-20, -.10) if kas > .5 else []
    return birles(P+list(ek))
def yol_k(uz=0.):
    E = (lerp(140, 300, uz), lerp(420, 190, uz)); return birles([egri(COC), firca([(50, 210), (lerp(110, 190, uz), lerp(330, 270, uz)), E], 64, uc=(.9, .6), us=.2), daire(E[0]+16, E[1]-8, 32, 24)])
def koy_(p, x, y, sx, sy=None, a=0.):
    """Yolu yerine taşır: birleşecek gölgeler için."""
    m = skia.Matrix(); m.setRotate(math.degrees(a)); m.postScale(sx, sy or abs(sx)); m.postTranslate(x, y); q = skia.Path(p); q.transform(m); return q
def golge_b(b, x, y, s, yon, t, uz=0., a=.74, kas=1., tur='hunkar', blur=6., kol=True, egil=0., c=KG, ek=()):
    b.save(); b.tasi(x, y); b.don(egil*.12*yon); b.olc(s*yon*(1+.006*math.sin(t*11)), s); b.yika(yol_b(t, uz, kas, tur, kol, ek), c, a, blur/s); b.restore()
def kat_golge(b, a, L, blur=6., c=KG):
    """Üst üste binen gölgeler tek lekede: L = [(yol, koyuluk)]. Kenarlar arasında ışık çizgisi kalmaz."""
    b.C.saveLayer(None, skia.Paint(Alphaf=a, BlendMode=skia.BlendMode.kMultiply)); [p(b.C, u) if callable(p) else b.C.drawPath(p, skia.Paint(AntiAlias=True, Color=renk(c, u), MaskFilter=bul(blur))) for p, u in L]; b.C.restore()
def atli_g(b, x, y, s, yon, faz, kim, yur=1., blur=4., c=KG):
    """Atlının gerçek çizimi tek renk lekeye döner: kat_golge'nin listesine yol yerine bu konur."""
    from at import atli
    z = min(1., max(.3, b.S*s*b.olcek()*1.1)); q = Tuval(z, 760, 800, True); atli(q, 380, 770, 1., 1, faz, kim, rgb('3a2a20'), MUREKKEP, yur=yur, t=0.); im = q.yu[0].makeImageSnapshot()
    def ciz(C, u): C.save(); C.translate(x, y); C.scale(s*yon/z, s/z); C.translate(-380*z, -770*z); bl = blur*z/s; C.drawImage(im, 0, 0, SO, skia.Paint(Alphaf=u, ColorFilter=skia.ColorFilters.Blend(renk(c), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(bl, bl))); C.restore()
    return ciz
def cadir_g(x, y, s):
    """Büyük çadırın gölgesi: tepesi, saçağı, topuzu."""
    U = lambda a, d: (x+a*s, y+d*s); L = [(*U(-150, 0), 's'), (*U(-150, -118), 's'), U(-96, -174), U(-40, -234), (*U(0, -284), 's'), U(40, -234), U(96, -174), (*U(150, -118), 's'), (*U(150, 0), 's')]
    return birles([egri(L), daire(x, y-306*s, 9*s, 13*s), firca([(x, y-270*s), (x, y-334*s)], 7*s, uc=(1, .3), us=.1)]+[egri([(*U(-156+39*i, -124), 's'), (*U(-117+39*i, -124), 's'), (*U(-136+39*i, -96), 's')]) for i in range(8)])
def golge_k(b, x, y, s, yon, t, uz=0., a=.74, blur=6., c=KG):
    """Çocuk; uz: eli kaşığa uzanır."""
    b.save(); b.tasi(x, y); b.olc(s*yon*(1+.006*math.sin(t*11+1)), s); b.yika(yol_k(uz), c, a, blur/s); b.restore()
__all__ = ['el_yol', 'kol_yol', 'golge_b', 'golge_k', 'yol_b', 'yol_k', 'koy_', 'birles', 'KG', 'kat_golge', 'atli_g', 'cadir_g']
