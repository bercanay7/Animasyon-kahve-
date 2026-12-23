"""C: Kumsal. On yılın sonu, ilk sabah. İsteyen, yapan, tepki veren kişiler:
BEKÇİ (şapkalı ihtiyar): on yıl surun taşına çentik atar, her çentikte sakalı uzar, uyuyakalır; sabah bir gözünü açar, denize bakar, gemiler yok. Sonra kampta her şeyin yerini o gösterir, atın toynağına sopasını o vurur.
İKİ OĞLAN (turkuaz ve zeytin; H'de Laokoon'un oğulları): parmaklığın altından ilk onlar çıkar, biri düşman miğferini kafasına geçirir, toynağın dibinde ilk onlar durur.
C01 levhanın denizinden 156v denizine; altın filo; taşta on çentik; bekçi uyanır; gemiler yaldız gibi dağılır; Tenedos'un arkasında direkler (kimse söylemez)
C02 parmaklığın ardında yüzler; parmaklık kalkar; şehir üstümüze dökülür   C03 miğferli oğlan; parmaklar; çadır ve gemi pruvaları parmağın ucundan altınla çizilir, söner
C04 gölge düşer, herkes susar, başlar kalkar; dev toynak; "tok"; tek hamlede tırmanış; bulutların içindeki baş gözünü bize indirir   C05 her öneri atın başına altınla gelir, at gözüyle izler   C06 kapağın aralığında bir göz; ürküp kaçış"""
import kukla_ince
from motor import *
from zaman import A, Z
import oyun as O, masal as MS, at_goz
from at import at
from k_levha import ciz as lev, duzey_ciz
from k_goz import gozler, BIZ
B_ = Z.get('SAHNE') or {}; T0 = B_.get('C', A('C01')-.68); T1 = B_.get('D', A('D01')-.30)
def sirala(*L, ara=.06):
    """arka arkaya gelen anlar: seslendirme kaysa da sıra bozulmaz"""
    o = [L[0]]
    for t in L[1:]: o.append(max(t, o[-1]+ara))
    return o
# ---------- anlar
tDAL, tSEH, tON, tKUS, tSAB, tUYA, tKI, tDEN, tTEK, tYOK, t1S = sirala(T0+.40, A('C01@şehri'), A('C01@on'), A('C01@kuşattı$'), A('C01@Bir'), A('C01@Truva'), A('C01@ki'), A('C01@denizde'), A('C01@tek'), A('C01@yok'), A('C01$'))
tKAP = A('C02@Kapıları')
tSUR = tON-.22; tBAK = min(tKI+.12, tDEN-.42)                                    # taşa varış; bekçinin gözünü izleyip denize sıçrama
CEN = [tON+(tKUS-.10-tON)*i/9 for i in range(10)]                               # on çentik
def beyaz_(F, k): return np.clip(F*255, 0, 255).astype(np.uint8)
def ekle(F, k): return F, k
# ---------- C01a: levhanın denizinden 156v'nin denizine
def kam_dalis(t):
    import s_B
    x, y, z = s_B.kam_(T0); return yol(t, [(T0, (x, y, z)), (tDAL+.06, (1400, 1555, 8.5), gir)])
def dalis(t):
    """B'nin son karesinden devam: aynı ışık, aynı yumuşama"""
    k = kam_dalis(t); K = levha('levha').ciz(k, kenar=cv2.BORDER_REPLICATE); isikla(K, t, .1, -.35, guc=1.4, altin=.80, cam=.9); F = parla(K[0], .80, 18, .42); F = odak(F, 0, 0, .62, 4.5, 1.); return yolbul(F, kam_dalis, t, 30, .55)
# ---------- 156v ortak
def deniz156(kam, tuy=1.5):
    """156v'nin açık denizleri (ekran maskesi): yakın koy, orta su, uzak deniz"""
    X, Y, z = kam; m = np.zeros((H, W), np.uint8)
    for P in ([(-5, 577), (262, 577), (262, 598), (268, 600), (262, 640), (226, 652), (212, 676), (170, 690), (150, 712), (60, 722), (-5, 722)], [(-5, 740), (60, 752), (138, 748), (110, 762), (-5, 800)]): cv2.fillPoly(m, [np.round(((np.array(P, np.float64)-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), tuy*S)
FILO = [  # (resim, x, su çizgisi y, ölçek, ayna) uzaktan yakına
    ('m_gemi_3', 392, 372, .085, 1), ('m_gemi_1', 432, 384, .075, 0), ('m_gemi_2', 344, 392, .10, 0), ('m_gemi_1', 232, 598, .115, 1), ('m_gemi_3', 176, 604, .15, 0), ('m_gemi_2', 40, 612, .19, 1), ('m_gemi_1', 122, 640, .205, 0), ('m_gemi_2', 205, 668, .26, 0), ('m_gemi_3', 62, 700, .36, 1)]
def filo(K, kam, t, u=0., a=1.):
    """altın filo; u 0..1 yaprak yaldız gibi dağılır (soldan esen sabah rüzgârı, adaya doğru)"""
    for i, (ad, x, y, sc, ay_) in enumerate(FILO):
        p = MS.resim(ad); yy_ = y+(p.mil[1]-p.y0-p.boy)*sc*.96+.9*math.sin(t*1.3+i*1.7); v = kis(u*1.5-.5*((x+60)/500)) if u > 0 else 0.
        if v <= 0: MS.ciz(K, ad, kam, 1., x, yy_, sc=sc, rot=.010*math.sin(t*1.1+i*2), sx=-1 if ay_ else 1, ortu=.93, a=a)
        elif v < 1: MS.dagit(K, ad, kam, v, ruzgar=(-900, -330), x=x, y=yy_, sc=sc, ortu=.93, a=a, tane=9000)
    return K
KADA = (292., 410., 3.42)                                                         # K02 ile aynı kadraj: izleyici orada hatırlayacak
def kam_deniz(t):
    y = [(tDAL-.06, (74, 627, 13.4)), (tSEH+.02, (262, 545, 3.62), cik), (tSUR-.26, (268, 541, 3.70), io), (tSUR+.02, (470, 470, 6.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 2., 21); return x+a/z, y_+b/z, z
def deniz(t):
    k = kam_deniz(t); K = lev('156v_z', k); dalga(K, k, t, deniz156(k), g=1.1, boy=46, hiz=.35); filo(K, k, t); isikla(K, t, -.3, -.5, guc=.85, altin=1.1, cam=.6); F = parla(K[0], .84, 16, .35); return yolbul(F, kam_deniz, t, 30, .55)
# ---------- C01b: surun taşı, on çentik, bekçi
@functools.lru_cache(1)
def _sur():
    A0, A1, I = [np.load(f'{VERI}/sahne_C/sur_{q}.npy') for q in '01i']; return [(1., A0, ekle_hesapla(A0), A1, ekle_hesapla(A1), I)]+[(o, *[cv2.resize(q, None, fx=o, fy=o, interpolation=cv2.INTER_AREA) for q in (A0, ekle_hesapla(A0), A1, ekle_hesapla(A1))], cv2.resize(I, None, fx=o, fy=o, interpolation=cv2.INTER_NEAREST)) for o in (.5,)]
def sur_ciz(kam, n):
    """n: kazınmış çentik sayısı"""
    X, Y, z = kam; z *= S; o, A0, E0, A1, E1, I = _sur()[1 if z < .52 else 0]; m = z/o; M = np.array([[m, 0, W/2-X*z], [0, m, H/2-Y*z]], f32); g = lambda q, ip=cv2.INTER_LINEAR: cv2.warpAffine(q, M, (W, H), flags=ip, borderMode=cv2.BORDER_REFLECT_101)
    F, E = g(A0).astype(f32)/255, g(E0).astype(f32)/255
    if n > 0: w = g(((I > 0) & (I <= n)).astype(np.uint8)*255).astype(f32)[..., None]/255; F = F*(1-w)+g(A1).astype(f32)/255*w; E = E*(1-w)+g(E1).astype(f32)/255*w
    return F, E
BEK = (1700., 2230., 8.2)                                                         # bekçinin ayağı (surun dünyası) ve ölçeği
def bekci_koy(K, kam, x, y, sc, t, egil=0., bas=0., bakis=(-.6, .6), kirp=0., kirp2=None, sakal=1., ad='sC_bekci', golge=.5, a=1., ton=None, bul=0., nefes=1., yuk=0., rot=0., ek=()):
    """şapkalı ihtiyar: gövde, sakal, gözler aynı kuklayla. kirp2: öbür göz ayrı"""
    n = math.sin(t*2.1); P = [(800, 690), (850, 690), (822, 640), (838, 610), (806, 602), (778, 570), (820, 556), (786, 540)]; Q = []; mx, my = 815, 690
    for i, (px, py) in enumerate(P):
        u = kis((690-py)/130.); th = egil*(.15+.85*u)+(bas if i >= 4 else 0)*.9; dx, dy = px-mx, py-my; c, s = math.cos(th), math.sin(th); q = [mx+dx*c-dy*s+yuk*u, my+dx*s+dy*c-nefes*.9*n*u]; Q.append(q)
    if bas:                                             # baş boyundan döner
        bx, by = Q[4]; c, s = math.cos(egil+bas), math.sin(egil+bas)
        for i in (5, 6, 7): dx, dy = P[i][0]-P[4][0], P[i][1]-P[4][1]; Q[i] = [bx+dx*c-dy*s, by+dx*s+dy*c-nefes*.5*n]
    for (px, py), (dx, dy) in ek: P.append((px, py)); Q.append([px+dx, py+dy])
    kk = (P, Q); koy(K, ad, x, y, kam, sc, rot, a=a, ton=ton, golge=golge, bul=bul, kukla=kk, gx=26, gy=16, gb=16)
    if sakal > .02:
        from k_goz import mls
        p = parca(ad); s_ = parca('sC_sakal'); (vx, vy), da = mls(s_.mil, *kk); c, s = math.cos(rot), math.sin(rot); dx, dy = (vx-p.mil[0])*sc, (vy-p.mil[1])*sc; koy(K, s_, x+dx*c-dy*s, y+dx*s+dy*c, kam, sc, rot+da, sy=sakal, sx=.90+.10*sakal, a=a, ton=ton, bul=bul)
    for i, kp in enumerate((kirp, kirp if kirp2 is None else kirp2)): gozler(K, 'k_truvali_7', kam, bakis, kp, x, y, sc, rot, kukla=kk, hangi=i)
    return kk
def kam_sur(t):
    y = [(tSUR-.24, (560, 560, 1.6)), (tSUR+.10, (1130, 612, 1.10), cik), (tKUS+.05, (1160, 610, 1.13), io), (tSAB+.10, (1250, 600, 1.16), io), (tUYA+.05, (1430, 592, 1.42), io), (tBAK-.04, (1420, 590, 1.47), io), (tBAK+.26, (300, 640, 1.15), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 2.4, 4); s = O.sars(t, [(c, 5.+(6. if i in (4, 9) else 0)) for i, c in enumerate(CEN)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
def sur(t):
    k = kam_sur(t); n = O.adim(t, CEN); K = sur_ciz(k, n); X, Y, z = k; f = (n-1+min(1., (t-CEN[n-1])/.09))/9 if n else 0.; f = kis(f)
    uy = kf(t, [(CEN[-1], .55), (CEN[-1]+.35, 1.)]) if n >= 10 else .55*f            # göz kapağı: yıllar geçtikçe ağırlaşır, sonda kapanır
    ac1 = O.vur(t, tUYA-.02, .10, 0, .10); ac2 = O.vur(t, tUYA+.34, .10, 0, .10); dik = O.vur(t, tUYA+.36, .30, .10, .16); bk = float(sg(t, tUYA+.42, tUYA+.56)); ir = O.vur(t, tKI-.02, .18, .16, .10)
    sag = float(sg(t, tUYA+.10, tUYA+.20)); kir = O.zarf(t, tUYA+.24, .06, .02, .08)*(1-ac2) if t < tUYA+.4 else 0
    k1 = uy*(1-kis(ac1)*.62)+kir if t < tUYA+.34 else uy*(1-max(.62, kis(ac2))); k2 = uy*(1-kis(ac2)); yil = .02+.115*f; eg = yil*(1-dik)-.02*dik-.075*ir; bs = .20*f*(1-dik)+.05*(1-float(sg(t, tKUS, tSAB)))*0-.05*dik; h = math.sin((t-tKUS)*2.4) if n >= 10 and t < tUYA else 0.
    bak = (-.6*(1-bk)*(1-sag)+.75*sag*(1-bk)-1.*bk, .55*(1-bk)*(1-sag)+.05*bk+.1*sag); sic = .10*math.exp(-(t-CEN[n-1])/.05) if 0 < n <= 10 and t >= CEN[n-1] else 0
    bekci_koy(K, k, BEK[0]-26*ir, BEK[1]+30*f*(1-dik)-34*dik-sic*60, BEK[2], t, egil=-eg, bas=-bs+.018*h, bakis=bak, kirp=k1, kirp2=k2, sakal=.06+.94*f, golge=.55, nefes=1. if t > tKUS else .2)
    for i, c in enumerate(CEN):                           # taş tozu, kıvılcım
        from s_C_parca import CENTIK
        p, q = CENTIK[i]; O.kivilcim(K[0], k, (p[0]+q[0])/2, (p[1]*.7+q[1]*.3), t, c, n=16 if i not in (4, 9) else 30, hiz=430, sure=.34, r=2.6, tohum=i, aci=-1.2, yay_=1.9, guc=1.)
    gun = float(sg(t, tSAB-.05, tUYA+.05)); lx = kf(t, [(tSUR, -.5), (tSAB, -1.5), (tUYA+.1, .15), (tKI+.3, .5)]); F, E = K; F *= (np.array((.86, .74, .70), f32)*(1-gun)+np.array((.97, 1.03, 1.08), f32)*gun); isikla(K, t, lx, -.55, guc=.75+1.0*gun, altin=1.05, cam=.6+.8*O.zarf(t, tSAB, .3, .3, .5)); F = parla(K[0], .86, 16, .35); return yolbul(F, kam_sur, t, 30, .5)
def kare(t, don=None):
    if t < tDAL: F = dalis(t)
    elif t < tSUR-.02: F = deniz(t)
    elif t < tBAK+.20: F = sur(t)
    else: F = np.zeros((H, W, 3), f32)+.1
    w = .05
    if abs(t-tDAL) < w: u = float(sg(t, tDAL-w, tDAL+w)); F = dalis(t)*(1-u)+deniz(t)*u
    return bitir(F, int(t*30), ken=1.)
