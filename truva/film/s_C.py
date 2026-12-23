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
from s_C_halk import *
B_ = Z.get('SAHNE') or {}; T0 = B_.get('C', A('C01')-.68); T1 = B_.get('D', A('D01')-.30)
def sirala(*L, ara=.06):
    """arka arkaya gelen anlar: seslendirme kaysa da sıra bozulmaz"""
    o = [L[0]]
    for t in L[1:]: o.append(max(t, o[-1]+ara))
    return o
# ---------- anlar
tDAL, tSEH, tON, tKUS, tSAB, tUYA, tKI, tDEN, tTEK, tYOK, t1S = sirala(T0+.40, A('C01@şehri'), A('C01@on'), A('C01@kuşattı$'), A('C01@Bir'), A('C01@Truva'), A('C01@ki'), A('C01@denizde'), A('C01@tek'), A('C01@yok'), A('C01$'))
tKAP, tACT, tCOL, tCOC, tBUT, tKUM, tDOK, t2S = sirala(A('C02@Kapıları'), A('C02@açtılar'), A('C02@Çoluk'), A('C02@çocuk'), A('C02@bütün'), A('C02@kumsala'), A('C02@döküldü'), A('C02$'))
t3, tKMP, tBIR, tGOS, tASL, tSUA, tGEM, tBUR, tDUR, t3S = sirala(A('C03'), A('C03@kampını'), A('C03@birbirlerine'), A('C03@gösteriyorlardı'), A("C03@Aşil'in"), A('C03@şuradaydı'), A('C03@gemiler'), A('C03@burada'), A('C03@dururdu'), A('C03$'))
t4, tAT, tDUU, tTAH, tDAG, tGIB, t4S = sirala(A('C04'), A('C04@at'), A('C04@duruyordu'), A('C04@Tahtadan'), A('C04@dağ'), A('C04@gibi'), A('C04$'))
tGOL = min(t3S+.08, t4-.98); tBEY = t4-.07                                      # gölge; toynağın beyazı
tADA = min(tYOK+.42, tKAP-.80)                                                    # adaya sıçrama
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
# ---------- C01a/e: su düzeyinden deniz. önce altın filo dolu, sabah bomboş
FILO = [('m_gemi_%d' % (1+(i*7) % 3), x, y, i % 2) for i, (x, y) in enumerate(((58, 158), (118, 157), (176, 159), (246, 157), (306, 158), (372, 157), (742, 157), (782, 159), (92, 167), (214, 168), (336, 166), (418, 169), (560, 168), (726, 168), (150, 184), (286, 187), (470, 184), (634, 188), (56, 210), (372, 213), (566, 208), (764, 216), (226, 250), (668, 262), (438, 292), (98, 330), (640, 398)))]
GEMI_BOY = dict(m_gemi_1=1.08, m_gemi_2=.86, m_gemi_3=.80)
def filo(K, kam, t, u=0., a=1.):
    """u 0..1: yaprak yaldız gibi dağılır (rüzgâr adaya doğru eser)"""
    for i, (ad, x, y, ay_) in enumerate(FILO):
        p = MS.resim(ad); boy = (.92*(y-150)+5)*GEMI_BOY[ad]; sc = boy/p.boy; sal = math.sin(t*1.2+i*1.7); yy_ = y+(p.mil[1]-p.y0-p.boy)*sc*.955+.008*boy*sal; v = kis(u*1.55-.55*(x/800)) if u > 0 else 0.; pr = .78 if y > 230 else .9
        if v <= 0: MS.ciz(K, ad, kam, 1., x, yy_, sc=sc, rot=.012*math.sin(t*1.0+i*2), sx=-1 if ay_ else 1, ortu=.95, a=a, parlak=pr)
        elif v < 1 and boy*kam[2] < 60: MS.ciz(K, ad, kam, 1., x+boy*1.2*v*v, yy_-boy*.4*v*v, sc=sc, sx=-1 if ay_ else 1, ortu=.95*(1-v), a=a*(1-v)**1.5, parlak=pr)
        elif v < 1: MS.dagit(K, ad, kam, v, ruzgar=(760, -300), x=x, y=yy_, sc=sc, ortu=.95, a=a, tane=int(min(12000, 500+boy*70)), parlak=pr)
    return K
def yaldiz(F, kam, t, t0, n=260, yol_=lambda r: ((0, 0), (1, 0)), sure=1.6, boy=2.2, tohum=0, guc=1., kay=0.):
    """uçuşan yaprak yaldız: her pul kendi ekseninde döner, dönerken bir an parlar. yol_(r) -> (başlangıç, hız) dünya birimi"""
    X, Y, z = kam; q = z*S; r = np.random.default_rng(tohum+11)
    for i in range(n):
        e = r.random(9); u = (t-t0-kay*e[0])/(sure*(.6+.8*e[1]))
        if not 0 < u < 1: continue
        (x, y), (vx, vy) = yol_(e); dt = t-t0-kay*e[0]; x += vx*dt+boy*5*math.sin(dt*3.1+e[2]*6.3); y += vy*dt+boy*4*math.sin(dt*4.3+e[3]*6.3); ex, ey = (x-X)*q+W/2, (y-Y)*q+H/2; b = boy*q*(.5+1.1*e[4])
        if not (-b < ex < W+b and -b < ey < H+b): continue
        th = e[5]*6.3+dt*(3+6*e[6]); f = math.cos(dt*(6+9*e[7])+e[8]*6.3); d = np.array([(math.cos(th), math.sin(th)), (-math.sin(th)*f, math.cos(th)*f)])*b; P = np.array([d[0], d[1]*.8, -d[0]*.8, -d[1]])+(ex, ey); ak = min(1., u*8)*min(1., (1-u)*3)*guc; par = .55+.55*abs(f)+1.5*max(0, abs(f)-.93)/.07; c = np.array(ALTIN, f32)*par
        x0, y0, x1, y1 = max(0, int(P[:, 0].min())-2), max(0, int(P[:, 1].min())-2), min(W, int(P[:, 0].max())+3), min(H, int(P[:, 1].max())+3)
        if x1-x0 < 2 or y1-y0 < 2: continue
        m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); w = m.astype(f32)[..., None]*(ak/255); g = F[y0:y1, x0:x1]; g *= 1-w; g += w*c
    return F
def kam_deniz(t):
    y = [(tDAL-.06, (250, 318, 11.)), (tSEH-.05, (398, 232, 2.46), cik), (tSUR-.24, (402, 230, 2.55), io), (tSUR+.02, (760, 250, 4.6), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 2., 21); return x+a/z, y_+b/z, z
def kam_deniz2(t):
    y = [(tBAK+.10, (250, 250, 3.6)), (tBAK+.46, (392, 226, 2.46), cik), (tYOK, (404, 222, 2.56), io), (tADA-.24, (440, 214, 2.72), io), (tADA+.04, (640, 160, 7.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 2.2, 22); return x+a/z, y_+b/z, z
def deniz(t, ikinci=False):
    kf_ = kam_deniz2 if ikinci else kam_deniz; k = kf_(t); K = duzey_ciz(levha('y_deniz'), k, cv2.BORDER_REFLECT_101); m = np.clip(((yy-H/2)/(k[2]*S)+k[1]-151.)/6., 0, 1); dalga(K, k, t, m, g=.9, boy=60, hiz=.35); u = kis((t-tTEK+.02)/(tADA+.02-tTEK)) if ikinci else 0.
    filo(K, k, t, u*.92); isikla(K, t, -.55 if not ikinci else kf(t, [(tDEN, -.5), (tADA, .6)]), -.75, guc=.55, altin=.75, cam=.9)
    if ikinci: yaldiz(K[0], k, t, tTEK+.10, n=240, yol_=lambda e: ((60+700*e[2]*.8, 150+240*e[3]**1.6), (260+210*e[4], -40-70*e[5])), sure=1.2, boy=1.6, kay=.55, tohum=2)
    F = parla(K[0], .86, 16, .30); return yolbul(F, kf_, t, 30, .55)
KADA = (292., 410., 3.42)                                                         # K02 ile aynı kadraj: izleyici orada hatırlayacak
def kam_ada(t):
    y = [(tADA-.02, (278, 408, 5.6)), (tADA+.30, KADA, cik), (tKAP-.36, (300, 410, 3.52), io), (tKAP-.06, (640, 424, 5.), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 1.8, 8); return max(x+a/z, 960/z+.5), y_+b/z, z
def ada(t):
    k = kam_ada(t); K = lev('156v_z', k); isikla(K, t, -.1, -.5, guc=.85, altin=1.05, cam=.5); yaldiz(K[0], k, t, tADA-.35, n=150, yol_=lambda e: ((-60+260*e[2], 300+190*e[3]), (170+190*e[4], 6-34*e[5])), sure=1.4, boy=1.5, kay=.35, tohum=5); F = parla(K[0], .82, 16, .32); return yolbul(F, kam_ada, t, 30, .55)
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
# ---------- C02: kapı açılır, şehir dökülür
KEM = [((px-960)/6+708, (py-540)/6+425) for px, py in ((680, 882), (668, 760), (655, 700), (650, 500), (665, 380), (700, 300), (760, 230), (850, 190), (950, 178), (1030, 185), (1110, 215), (1180, 265), (1215, 320), (1235, 400), (1250, 480), (1255, 600), (1262, 700), (1265, 884))]
def poli(kam, P, tuy=.8):
    X, Y, z = kam; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.array(P, np.float64)-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), max(.6, tuy*S))
boyu = lambda y: 78+(y-481)*.27                                                   # yoldaki insan boyu (uzaktan yakına)
ICERI = [  # parmaklığın ardında bekleşenler (ad, x, ayak y, boy, koyuluk)
    ('k_truvali_6', 690, 473, 80, .50), ('k_truvali_4', 716, 472, 84, .52), ('y_seyirci_8', 742, 473, 82, .46), ('k_truvali_3', 703, 477, 78, .78), ('k_truvali_1', 676, 477, 76, .72), ('k_truvali_8', 733, 477, 80, .76), ('y_kadin', 748, 479, 72, .80), ('y_ogul2_ayakta', 692, 481, 47, .95), ('y_ogul1_ayakta', 715, 481.5, 50, 1.)]
OGL = [('y_ogul1_ayakta', tACT+.10, 712, 648, 3.75, 1035, 1.50), ('y_ogul2_ayakta', tACT+.30, 700, 742, 3.55, 1062, 1.55)]      # (ad, çıkış, kapıda x, sonda x, süre, son y, ivme)
_halk = ['k_truvali_1', 'y_kadin', 'k_truvali_4', 'y_seyirci_6', 'k_truvali_3', 'y_seyirci_5', 'k_truvali_6', 'y_seyirci_10', 'k_truvali_2', 'y_seyirci_2', 'y_adam_1', 'k_truvali_8', 'y_seyirci_9', 'y_seyirci_3', 'k_truvali_7', 'y_seyirci_7', 'y_seyirci_8']
_yan = [.62, -.55, .95, -.92, .30, -.28, 1.15, -1.18, .48, -.75, .80, -.40, 1.0, -1.05, .20, -.62, .70]
KOSAN = [(_halk[i % 17], tACT+.34+(tDOK+.55-tACT-.34)*(i/33)**.92, 706+20*math.sin(i*2.4), 700+330*_yan[i % 17]*(1+.12*math.sin(i*1.7)), 2.35+.35*math.sin(i*1.3)**2, 1330, 1.75, (i // 17) % 2) for i in range(34)]
def yol_kos(q, t):
    ad, t0, x0, x1, su, ys, iv = q[:7]; s_ = (t-t0)/su; return s_, x0+(x1-x0)*max(0., s_)**(iv*.80), 481+(ys-481)*max(0., s_)**iv
def parmak_yuk(t):
    """parmaklığın yüksekliği 0 inik .. 1 kalkık: iki silkinme, sonra fırlar"""
    return kis(.10*O.vur(t, tACT-.16, .10, 0, .25)+.16*O.vur(t, tACT+.02, .10, 0, .2)+.76*O.vur(t, tACT+.20, .24, 0, .03), 0, 1.02)
def kam_kapi(t):
    y = [(tKAP-.12, (560, 424, 5.6)), (tKAP+.10, (708, 427, 6.3), cik), (tACT+.30, (708, 430, 6.0), io), (tCOL+.2, (708, 440, 5.6), io)]; x, y_, z = yol(t, y); u = float(sg(t, tACT+.30, tCOL+.10))
    if u > 0:                                         # kamera en öndeki çocukla birlikte geri geri koşar
        _, cx, cy = yol_kos(OGL[0], t); q = kf(t, [(tACT, 400.), (tDOK, 330.)])/(boyu(cy)*.62); z = z*(q/z)**u; x = x*(1-u)+(cx+22)*u; y_ = y_*(1-u)+(cy-300/q)*u
    v = kis((t-(t3-.12))/.26)
    if v > 0: v = v**3; x, y_, z = x+(980-x)*v, y_+(740-y_)*v, z*(4.4/z)**v
    a, b = el(t, 2.2, 31); s = O.sars(t, [(tACT-.16, 7.), (tACT+.02, 9.), (tACT+.44, 13.)]); kos = float(sg(t, tCOL-.5, tCOL+.3))*(1-float(sg(t, t2S, t3))); return x+(a+s[0]+7*kos*math.sin(t*9.4))/z, y_+(b+s[1]+9*kos*abs(math.sin(t*9.4)))/z, z
def zincir(F, kam, x, y0, y1, t, tit=0.):
    """altın halkalı zincir"""
    X, Y, z = kam; q = z*S; n = int((y1-y0)/3.4)
    for i in range(n):
        v = i/max(1, n); yy_ = y0+(y1-y0)*v; dx = tit*math.sin(v*math.pi)*math.sin(t*46+v*9); c = np.array(((x+dx-X)*q+W/2, (yy_-Y)*q+H/2)); a = np.linspace(0, 2*math.pi, 16); r = np.array((1.15, 2.3) if i % 2 else (.45, 2.3))*q; P = c+np.stack([np.cos(a), np.sin(a)], 1)*r; cizgi(F, P, 1.35*q, (.06, .05, .07), 1.); cizgi(F, P, .75*q, (.34, .60, .76), 1.)
def kapi_sahne(t):
    k = kam_kapi(t); X, Y, z = k; K = lev('156v_z', k); F, E = K; ph = parmak_yuk(t)
    if Y-540/z < 482:                                 # kapının içi
        m = poli(k, KEM)
        for i, (ad, x, y, b, g) in enumerate(ICERI):
            if t >= tACT+.10+(.2*(ad == 'y_ogul2_ayakta') if 'ogul' in ad else .24+i*.11): continue
            it = O.vur(t, tACT-.10+.03*i, .2, .1, .1); bk = (.9*math.sin(t*2.2+i*1.9), -.1) if t < tACT-.16 else (0, -.9) if t < tACT+.25 else (0, .1); hop = abs(math.sin(t*7+i*1.3))*2.2*float(sg(t, tACT-.2, tACT+.1))
            insan(K, k, ad, x+1.6*math.sin(t*2.6+i*2), y+2*it, b, t, egil=.05*math.sin(t*1.9+i)-.02, bak=bk, ton=(g, g, g*1.02), golge=0, zip_=hop, maske=m, faz=i*1.7)
        yp = 478-104*ph; koy(K, 'sC_parmaklik', 707.5, yp, k, 1., maske=m, golge=.5, gx=5, gy=5, gb=5, rot=.004*math.sin(t*60)*math.exp(-max(0., t-tACT-.4)*9)*(t > tACT-.2)); g_ = cv2.GaussianBlur(m, (0, 0), 14*S*z/6); F *= (1-.55*np.clip(g_*(1-g_)*4, 0, 1)*m)[..., None]
    L = []
    for i, q in enumerate(OGL+KOSAN):
        s_, x, y = yol_kos(q, t)
        if s_ > 0 and y < Y+540/z+boyu(y)*1.1: L.append((y, i, q, x, s_))
    for y, i, q, x, s_ in sorted(L, key=lambda e: e[0]):
        ad, t0, og = q[0], q[1], i < 2; b = boyu(y)*(.62 if og else 1.+.10*math.sin(i*1.9)); g = b*z; f = (t-t0)*(12.5 if og else 9.5+1.6*math.sin(i*2.2)**2)+i*2.1; bul = min(9., (g-820)/85) if g > 820 else 0.; ic_ = kis((y-481)/16.); eg = .26*(1-kis((t-t0)/.42)) if og else .05*math.sin(i*2.7)+.03; kis_ = 1-(.36*(1-kis((t-t0)/.40)) if og else 0)
        if g > 150 and bul < 3: O.toz(F, k, x, y+2, t, t-.30*((t*2.6+i*.37) % 1)-.05, en=b*.35, yuk=b*.13, n=4, sure=.8, guc=.26, renk=(.44, .52, .52), tohum=i+int(t*2.6+i*.37)*7)
        insan(K, k, ad, x, y, b*kis_, t, kos=1., faz=f, egil=eg, bak=(.35*math.sin(i*3.3), .15), ayna=bool(len(q) > 7 and q[7]), ton=np.array((1, 1, 1), f32)*(.42+.58*ic_)*(1-.05*bul), bul=bul, golge=.40, zip_=b*.05*max(0, math.sin(f*.5))**2 if og else 0, sakal=1. if ad == 'k_truvali_7' else 0.)
    O.toz(F, k, 707, 484, t, tACT+.42, en=96, yuk=22, n=16, sure=1.0, guc=.5, renk=(.50, .56, .56), tohum=3)
    isikla(K, t, .1, -.6, guc=.80, altin=1.0, cam=.5); F = parla(F, .84, 16, .32); return yolbul(F, kam_kapi, t, 30, .5)
# ---------- C03: boş kamp. miğferli oğlan; parmaklar; çadır ve gemiler parmağın ucundan altınla çizilir
MIG = (886., 852., 62.)                                                            # miğferli oğlanın çadır kapısındaki yeri, boyu
GRUP = [  # (ad, x, y, boy, ayna, sakal)
    ('k_truvali_3', 396, 985, 214, 0), ('y_seyirci_6', 352, 1000, 222, 0), ('k_truvali_9_govde', 590, 988, 216, 0), ('k_truvali_5', 660, 1004, 205, 0), ('k_truvali_7', 498, 1012, 206, 0)]
CAD = (842., 1012., .60)                                                           # altın çadırın yeri, ölçeği
PRUVA = [('m_gemi_1', 300, 822, .47, 1), ('m_gemi_2', 176, 850, .62, 0), ('m_gemi_3', 62, 884, .80, 1)]
def kam_kamp(t):
    y = [(t3-.06, (640, 800, 3.2)), (t3+.22, (842, 792, 4.7), cik), (tBIR-.22, (836, 800, 4.95), io), (tBIR+.16, (560, 926, 2.72), git), (tASL-.05, (566, 922, 2.80), io), (tASL+.42, (706, 884, 2.52), git), (tGEM-.16, (712, 880, 2.58), io), (tGEM+.26, (392, 858, 2.44), git), (t3S+.02, (380, 855, 2.50), io), (tGOL, (384, 856, 2.52), io), (tGOL+.30, (640, 700, 3.6), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 2.2, 41); return x+a/z, y_+b/z, z
def migferli(K, k, t):
    """çadırdan düşman miğferiyle çıkan oğlan: kör yürür, direğe toslar, miğferi kaldırır, gülen kardeşine bakar"""
    ta = t3+.10; tb = ta+.62; tc = tb+.46; u = kis((t-ta)/(tb-ta)); x = MIG[0]-52*u+9*O.zarf(t, tb, .05, .10, .25); y = MIG[1]+13*u; carp = O.zarf(t, tb, .04, .05, .30); kal = O.vur(t, tc, .22, .1, .12); b = MIG[2]*(1+.10*u)
    yur = 1. if t < tb else 0.; fz = (t-ta)*13; r = insan(K, k, 'y_ogul2_ayakta', x, y, b, t, kos=yur*.9, faz=fz, egil=.07*math.sin(fz*.5)*yur+.20*carp, bas=-.06*kal, bak=(-.75, .15) if t < tc+.55 else (0, 0), kirp=O.zarf(t, tc+.42, .05, .02, .08), golge=.45, ac=1.25)
    if r:
        px, py, sc, kk = r; mx, my, da = nokta('y_ogul2_ayakta', kk, (-12, 296), px, py, sc); koy(K, 'sC_migfer', mx+sc*(3*math.sin(t*9)*yur+2*carp), my+sc*(9*(1-kal)-17*kal+2.2*abs(math.sin(fz))*yur), k, sc*1.12, da-.22*kal+.16*carp*math.sin(t*50)+.05*math.sin(fz*.5)*yur, golge=.35, gx=4, gy=5, gb=5)
    if tb < t < tb+.6: O.kivilcim(K[0], k, x-9, y-b*.86, t, tb+.01, n=12, hiz=90, sure=.45, r=2.2, tohum=3, aci=-1.57, yay_=1.5)
    k2 = O.vur(t, tb+.10, .20, 0, .1); hop = abs(math.sin((t-tb)*11))*7*kis((t-tb-.08)*5)*(1-float(sg(t, tb+1.0, tb+1.4))); insan(K, k, 'y_ogul1_ayakta', 772, 872, 70, t, egil=.10*k2*math.sin(t*11)*.6+.06, bas=.08*k2, bak=(.85, .10), kirp=.45*k2*(1 if t < tb+1.1 else 0), golge=.45, zip_=hop)
def kamp(t):
    k = kam_kamp(t); X, Y, z = k; K = lev('156v_z', k); F, E = K
    if z > 3.1 and t < tBIR:
        insan(K, k, 'k_truvali_6', 690, 842, 158, t, egil=.06*O.vur(t, t3+.3, .5), bak=(.8, .5), golge=.45); migferli(K, k, t); insan(K, k, 'k_truvali_4', 962, 880, 160, t, egil=-.10+.04*math.sin(t*1.3), bas=-.10, bak=(-.9, .7), golge=.45)
    else:
        # çadır: ihtiyarın sopasının ucundan
        uc_ = kis((t-tASL-.10)/max(.3, tSUA+.10-tASL-.10)); son = float(sg(t, tGEM+.30, tGEM+1.0)); x, y, sc = CAD
        if uc_ > 0 and son < 1: MS.ciz(K, 'sC_cadir', k, uc_, x, y, sc=sc, ortu=.92, a=1.) if son <= 0 else MS.dagit(K, 'sC_cadir', k, son, ruzgar=(500, -200), x=x, y=y, sc=sc, ortu=.9)
        for i, (ad, gx, gy, gs, ay_) in enumerate(PRUVA):
            t0 = tGEM+.10+i*.20; u = kis((t-t0)/.50); p = MS.resim(ad); yy_ = gy+(p.mil[1]-p.y0-p.boy)*gs*.97; so = float(sg(t, tGOL-.02+i*.05, tGOL+.35+i*.05))
            if u > 0 and so < 1: MS.ciz(K, ad, k, u, gx, yy_, sc=gs, sx=-1 if ay_ else 1, ortu=.92, a=1-so)
        ucl = {}
        for i, (ad, gx, gy, gb, ay_) in enumerate(GRUP):
            sola = float(sg(t, tGEM-.05+i*.05, tGEM+.14+i*.05)); saga = float(sg(t, tASL-.08+i*.05, tASL+.12+i*.05))*(1-sola); once = .8*math.sin(t*1.7+i*2.2)
            bx = -.95*sola+.95*saga+once*(1-max(sola, saga)); egl = .035*math.sin(t*1.5+i*2)+(.05*saga-.06*sola); r = insan(K, k, ad, gx, gy, gb, t, egil=egl, bas=.05*saga-.07*sola, bak=(bx, -.15 if max(sola, saga) > .5 else .15), ayna=bool(ay_), golge=.45, sakal=1. if ad == 'k_truvali_7' else 0.); ucl[ad] = r
            if ad == 'k_truvali_9_govde' and r:        # ayrı kol: önce sağı, sonra solu gösterir
                px, py, gsc, kk = r; ox, oy, da = nokta(ad, kk, (763, 444), px, py, gsc); r_ = O.gec(t, [(tBIR-.5, .62), (tGOS, -.12), (tASL-.02, -.30), (tGEM-.02, 2.5)], .26, .12, .14); koy(K, 'k_truvali_9_kol', ox, oy, k, gsc, da+r_+.03*math.sin(t*6), golge=.3, gx=5, gy=5, gb=5)
        for i, (ad, ax, ay2, ab) in enumerate((('y_ogul1_ayakta', 556, 1040, 132), ('y_ogul2_ayakta', 440, 1044, 126))):
            kc = float(sg(t, tSUA+.05+i*.12, tSUA+.75+i*.12)) if i == 0 else float(sg(t, tBUR, tBUR+.8)); dx, dy = ((230, -20) if i == 0 else (-215, -30)); yur = 1. if .02 < kc < .98 else 0.; insan(K, k, ad, ax+dx*kc, ay2+dy*kc, ab, t, kos=yur, faz=t*13, bak=((.9, -.2) if i == 0 and t > tASL else (-.9, -.2) if t > tGEM else (.6*math.sin(t*2+i), 0)), golge=.45, zip_=6*abs(math.sin(t*5+i)) if t < tASL else 0)
    isikla(K, t, kf(t, [(t3, .4), (tASL, .3), (tGEM, -.4)]), -.6, guc=.75, altin=.95, cam=.5); F = parla(F, .84, 16, .32); return yolbul(F, kam_kamp, t, 30, .5)
# ---------- C04a: gölge düşer; konuşan herkes sırayla susar, gözler ve başlar kalkar
GRB = [('k_truvali_8', 716, 592, 0, .33), ('k_truvali_9', 760, 592, 0, .30), ('k_truvali_3', 594, 776, 0, .08), ('k_truvali_4', 650, 762, 0, .14), ('k_truvali_1', 520, 772, 0, .0), ('k_truvali_2', 588, 764, 0, .10), ('k_truvali_6', 772, 752, 0, .22), ('k_truvali_7', 808, 780, 0, .26), ('k_truvali_5', 735, 790, 0, .20)]
def kam_golge(t):
    y = [(tGOL+.24, (560, 640, 3.8)), (tGOL+.46, (664, 560, 4.35), cik), (tBEY-.12, (655, 552, 4.62), io), (tBEY+.06, (420, 330, 5.2), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 1.8, 51); return x+a/z, y_+b/z, z
def golge(t):
    k = kam_golge(t); X, Y, z = k; K = lev('156v_z', k); F, E = K; ts = tGOL+.34
    for i, (ad, x, y, ay_, g) in enumerate(GRB):
        t0 = ts+g*1.15; d = O.vur(t, t0, .22, .08, .12); gz = float(sg(t, t0-.07, t0)); L, yt, h = iskelet(ad); once = 1-kis(d); insan(K, k, ad, x-parca(ad).mil[0]+L[0][1], yt, h, t, egil=.045*math.sin(t*5.2+i*2)*once-.035*d, bas=-.17*d+.05*math.sin(t*6.1+i)*once, bak=(.8*math.sin(t*3+i*1.9)*(1-gz)-.62*gz, .1*(1-gz)-1.*gz), kirp=O.zarf(t, t0+.24, .05, .02, .07), golge=.35, sakal=1. if ad == 'k_truvali_7' else 0.)
    u = kis((t-ts+.05)/.55); kn = kis((uu*.9+vv*.35+1.3-u*3.2)*-2.2+.0) if False else np.clip((u*3.3-1.35-(uu*.95+vv*.30))*1.9, 0, 1); F *= (1-.58*kn)[..., None]*(1-np.array((.0, .06, .10), f32)*kn[..., None])      # soldan ilerleyen gölge
    isikla(K, t, .5, -.6, guc=.7*(1-.55*u), altin=.9, cam=.4); F = parla(F, .84, 16, .3); return yolbul(F, kam_golge, t, 30, .5)
def kare(t, don=None):
    if t < tDAL: F = dalis(t)
    elif t < tSUR-.02: F = deniz(t)
    elif t < tBAK+.16: F = sur(t)
    elif t < tADA: F = deniz(t, True)
    elif t < tKAP-.10: F = ada(t)
    elif t < t3+.02: F = kapi_sahne(t)
    elif t < tGOL+.27: F = kamp(t)
    elif t < tBEY: F = golge(t)
    else: F = np.zeros((H, W, 3), f32)+.1
    w = .05
    if abs(t-tDAL) < w: u = float(sg(t, tDAL-w, tDAL+w)); F = dalis(t)*(1-u)+deniz(t)*u
    return bitir(F, int(t*30), ken=1.)
