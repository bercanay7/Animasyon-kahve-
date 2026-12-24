"""Atın içi (ikinci sürüm): kaburgalı tahta karın, kapağın dört kenarından sızan kor ışık, zırhlarıyla omuz omuza dokuz Yunan savaşçısı.
  import ic2;  F = ic2.ic(t, olay=[(0,'dinle'),(1.75,'suclu'),(2.3,'biz')], ses=1.62, kam=(960,540,1.))   -> BGR float32 kare (M.bitir'den önce)
Dünyası kendine ait: 1920x1080 birim; kam=(960,540,1.) bütün içerisi, z 2.5'a kadar çizgi keskin kalır (görüş alanı x -60..1980, y -60..1200 içinde kalsın).

ic(t, olay, ses, isik, aci, serit, kam, salla, goz_isik, karanlik, pala, kapak, disari)      (ilk on biri ic.ic ile aynı)
  olay      [(zaman, hedef)..]: herkes o anda hedefe bakar (göz önce, baş arkadan; 'biz'e yavaşça, teker teker). Hedef: 'dinle' | 'biz' | 'suclu' | 'kapak' | adam adı | (x, y)
  ses       demir sesinin zamanı: kılıç 0,17 sn önce elden kayar, tam ses anında kapağa çarpar; toz kalkar, herkes irkilip nefesini tutar (2,6 sn), suçlunun eli havada titrer. None: kılıç elinde durur
  isik      aralıktan sızan ışığın gücü · aci: ışık perdesinin yatıklığı (radyan; None: at yürürken kendisi gezer; at dururken sabit sayı ver) · serit: perdenin gücü
  salla     tekerlek sallantısı (durunca 0'a indir) · goz_isik: karanlıkta göz akının parlaklığı · karanlik: 0..1, 1'de yalnız gözler kalır · pala: kılıç çizilsin mi
  kapak     0 kapalı .. 1 tam açık: kanat yakın kenarından menteşeli, dışarı (aşağı) iner; ~.3 aralık, ~.6 kanat görünmez olur. Açılırken kılıç yerde değil suçlunun elindedir. disari: 'gece' (yanan Truva, 166r) | 'gun' (sıcak beyaz)

Adamlar ve yüz merkezleri (iki gözün ortası): suclu (1338, 596) çilli, kıvırcık saçlı, zırhı büyük gelen genç · asker (592, 590) bordo sorguçlu · usta (196, 560) eli askerin omzunda · reis (1716, 530) ak sakallı, taçlı, parmağı dudağında
  genc (772, 338) eli kulağında, mızraklı · basli (1128, 318) ağzı kapatılmış · bitias (404, 278) · yarali (1512, 286) alnı sargılı, eli baslinin ağzında · kaptan (952, 440) en arkada, taçlı
Kapağın köşeleri: uzak sol (804, 806), uzak sağ (1116, 806), yakın sağ (1204, 962), yakın sol (716, 962); ortası (960, 884)
Kılıç düşünce: ucu (804, 921), kabzasının sonu (1252, 921), kapağa çarptığı yer (1000, 921); suçlunun açık eli (1220, 850)

Nasıl çalışır: her yüzey ışık almaya hazır saklanır (ic2_boya.py; parçaları ic2_yuz.py, ic2_giyim.py, ic2_zemin.py kurar, yerler ic2_yer.py'de). Kare kurulurken önce bütün katmanlar üst üste bindirilir, sonra ışık bir kez hesaplanır:
zemin benekli koyu camdır ve düz aydınlanır; hacmi yalnız altın vuruşlar verir: kısa tuğlalar ışığa bakan yerde büyüyüp varak gibi birleşir, kenarda noktaya iner. Ten ak zemin, gölgede gri yıkama ve ince yatık tarama; ışık gelince tarama aralanır. Parlama yalnız vuruşun üstündedir.
Her adamın kaşı, kirpiği, göz altı ayrıdır (HUY). Aralığa dalış: hedef (960, 806); z 4'ten sonra aralık büyür, z 26'da kare ışıkla dolar. Kapaktan dışarı dalınacaksa pala=False (kılıç ağzın önünde kalır). Deneme: python ic2.py CIKTI.jpg t [secenek=deger ..]"""
import numpy as np, cv2, math, json, os, functools
import motor as M
from motor import f32, W, H, S, kis, sg, io, cik, gur
from at_firca import egri
from ic2_yer import ADAM
SIRA = {a[0]: i for i, a in enumerate(ADAM)}; GECIKME = (.09, .0, .035, .06, .02, .075, .05, .01, .03)
PAY = dict(b_kaptan=(.20, .5), kaptan=(.42, .62), basli=(.85, .52), genc=(.88, .52), bitias=(.92, .44), yarali=(.88, .44), usta=(1.0, .28), reis=(1.0, .28), asker=(1., .30), suclu=(1.05, .32))      # aldığı ışık payı, ışığın bize dönük bileşeni
# alttan üste: (parça, sahibi, kime uyar, tür)  g: gövde · b: baş · el: kime uyarsa onun başıyla gider
KAT = [('b_kaptan', 'kaptan', 'g'), ('kaptan', 'kaptan', 'b'), ('b_basli', 'basli', 'g'), ('basli', 'basli', 'b'), ('b_genc', 'genc', 'g'), ('e_kulak', 'genc', 'el'), ('genc', 'genc', 'b'), ('b_yarali', 'yarali', 'g'), ('b_bitias', 'bitias', 'g'), ('bitias', 'bitias', 'b'), ('yarali', 'yarali', 'b'), ('k_yarali', 'basli', 'el'),
       ('d_basli', 'basli', 'g'), ('m_genc', 'genc', 'g'), ('d_genc', 'genc', 'g'), ('e_mizrak', 'genc', 'g'), ('b_reis', 'reis', 'g'), ('reis', 'reis', 'b'), ('k_reis', 'reis', 'el'), ('b_usta', 'usta', 'g'), ('usta', 'usta', 'b'), ('b_suclu', 'suclu', 'g'), ('b_suclu_on', 'suclu', 'g'), ('suclu', 'suclu', 'b'), ('b_asker', 'asker', 'g'), ('asker', 'asker', 'b'), ('k_usta', 'asker', 'g'), ('d_asker', 'asker', 'g'), ('kilic', 'suclu', 'k'), ('e_suclu', 'suclu', 'g'), ('k_suclu', 'suclu', 'g')]
Z = json.load(open(f'{M.KLASOR}/i2_zemin.json')); KAPAK = np.array(Z['kapak'], f32); KM = KAPAK.mean(0); SOL, SAG = float(KAPAK[[0, 3], 0].mean()), float(KAPAK[[1, 2], 0].mean()); VX, VY = Z['kacis']
B3 = lambda *q: np.array(q, f32)
SOG, SOGT = B3(1.0, .80, .68), B3(1.0, .925, .945)      # soğuk dolgu: mineye, tene
KOR, KORT = B3(.46, .77, 1.0), B3(.74, .89, 1.0)      # kor ışık: mineye, tene
ALT = B3(.39, .72, .94); MUR = B3(.032, .024, .032)
NK = 15; cB, cG, cR, cZ, cNX, cNY, cT, cM, cQ, cP, cO, cD, cL, cE, cW = range(NK)      # katman düzlemleri: renk, ışık payı, eğim, tarama, mürekkep, malzeme, cila, gölge, kabarıklık, ışığın bize dönüklüğü, kendi ışığı, göz akı
# ---------- parçalar
@functools.lru_cache(None)
def _json(ad): return json.load(open(f'{M.KLASOR}/i2_{ad}.json'))
@functools.lru_cache(None)
def duzey(ad, i):
    """i. yarılanmış düzey: (renk+örtü, eğim+tarama+mürekkep, malzeme (yarım boy)) uint8"""
    if i == 0: p = f'{M.KLASOR}/i2_{ad}'; return tuple(cv2.imread(p+e, -1) for e in ('.png', '_n.png', '_m.png'))
    a = duzey.__wrapped__(ad, 0) if i == 1 else duzey(ad, i-1); return tuple(cv2.resize(v, (max(1, v.shape[1]//2), max(1, v.shape[0]//2)), interpolation=cv2.INTER_AREA) for v in a)
def cevrim(kam, q): x, y, z = kam; return 960+(x-960)*(1+q), 540+(y-540)*(1+q*.7), z*(1+q*(min(z, 5.)-1)*.6)      # derinliğe göre kamera; çok yakında oran sabitlenir (arkadaki katman dalışta küçülmesin)
def _bindir(K, sl, a, c, n, u, zp, lz):
    """dilime örtüyle bindirir; a: örtü 0..1, c, n, u: uint8 katmanlar"""
    k255 = f32(1/255); P = [cv2.extractChannel(c, i) for i in range(3)]; N = cv2.split(n); U = cv2.split(u); V = K[(slice(None), *sl)]
    for i, p in ((cB, P[0]), (cG, P[1]), (cR, P[2]), (cT, N[2]), (cM, N[3]), (cQ, U[0]), (cP, U[1]), (cO, U[2])): X = V[i]; X += (p.astype(f32)*k255-X)*a
    for i, p in ((cNX, N[0]), (cNY, N[1])): X = V[i]; X += (p.astype(f32)*f32(2/255)-f32(1)-X)*a
    X = V[cD]; X += (U[3].astype(f32)*f32(2/255)-X)*a
    for i, v in ((cZ, zp), (cL, lz)): X = V[i]; X += (f32(v)-X)*a
    b = 1-a; V[cE] *= b; V[cW] *= b
def _koy(K, ad, kam, q, x, y, sc, rot, zp, lz, gol=.5, don=None):
    """parçanın mili (x,y)'ye oturur. don: (dx, dy) kabarıklığa göre kayma (birim): baş gerçekten döner. Döner: parça pikselinden ekrana matris, kayma işlevi"""
    j = _json(ad); kx, ky, kz = cevrim(kam, q); zs = kz*S; g = sc*zs/j['k']; i = 0
    while g < .52*.5**i and i < 5: i += 1
    k = .5**i; mx, my = j['mil']; c, s = math.cos(rot)*g, math.sin(rot)*g; m = np.array([[c, -s, 0], [s, c, 0]], np.float64); m[:, 2] = np.array(((x-kx)*zs+W/2, (y-ky)*zs+H/2))-m[:, :2] @ (mx, my)
    C, N, U = duzey(ad, i); h_, w_ = C.shape[:2]; m0 = m.copy(); R = m[:, :2] @ np.array([[0, w_, 0, w_], [0, 0, h_, h_]], np.float64)/k+m[:, 2:]; pay = int(30*zs)+2; fx, fy = max(0, int(R[0].min())-1), max(0, int(R[1].min())-1); x1, y1 = min(W, int(R[0].max())+2), min(H, int(R[1].max())+2)
    if x1-fx < 2 or y1-fy < 2: return None
    m = m.copy(); m[:, :2] /= k; m[:, 2] -= (fx, fy); bo = (x1-fx, y1-fy); ip = cv2.INTER_CUBIC if g/k > 1.15 else cv2.INTER_LINEAR; mu = m.copy(); mu[:, :2] *= 2; u = cv2.warpAffine(U, mu, bo, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if don is not None and abs(don[0])+abs(don[1]) > .06:
        d = cv2.GaussianBlur(cv2.extractChannel(u, 3), (0, 0), max(.8, 7*zs)).astype(f32)*f32(2/255)-f32(.42); iv = cv2.invertAffineTransform(m).astype(f32); X = np.arange(bo[0], dtype=f32)[None]-d*f32(don[0]*zs); Y = np.arange(bo[1], dtype=f32)[:, None]-d*f32(don[1]*zs); mapx, mapy = X*iv[0, 0]+Y*iv[0, 1]+iv[0, 2], X*iv[1, 0]+Y*iv[1, 1]+iv[1, 2]
        c = cv2.remap(C, mapx, mapy, ip, borderMode=cv2.BORDER_CONSTANT); n = cv2.remap(N, mapx, mapy, ip, borderMode=cv2.BORDER_REPLICATE); u = cv2.remap(U, mapx*f32(.5), mapy*f32(.5), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    else: c = cv2.warpAffine(C, m, bo, flags=ip, borderMode=cv2.BORDER_CONSTANT); n = cv2.warpAffine(N, m, bo, flags=ip, borderMode=cv2.BORDER_REPLICATE)
    a = cv2.extractChannel(c, 3).astype(f32)*f32(1/255); sl = (slice(fy, y1), slice(fx, x1))
    if gol:      # altındakine düşen gölge: kapaktan uzağa doğru
        X0, Y0, X1, Y1 = max(0, fx-pay), max(0, fy-pay), min(W, x1+pay), min(H, y1+pay); e = np.array((x-KM[0], y-KM[1])); e = e/max(1e-6, np.hypot(*e))*8*zs; w4, h4 = max(2, (X1-X0)//4), max(2, (Y1-Y0)//4); q4 = cv2.warpAffine(cv2.resize(a, (max(1, bo[0]//4), max(1, bo[1]//4)), interpolation=cv2.INTER_AREA), np.array([[1, 0, (fx-X0+e[0])/4], [0, 1, (fy-Y0+e[1])/4]], np.float64), (w4, h4)); q4 = cv2.GaussianBlur(q4, (0, 0), max(.5, 12*zs/4)); K[cO, Y0:Y1, X0:X1] *= 1-f32(gol)*cv2.resize(q4, (X1-X0, Y1-Y0), interpolation=cv2.INTER_LINEAR)
    _bindir(K, sl, a, c, n, u, zp, lz); return m0, g, zs
# ---------- göz: ic.py'deki göz, küçük alanda; kirpik ve kapak gölgesi eklendi
# kaş (BGR), kaş kalınlığı, kirpik (yalnız gençlerde), göz altı torbası
HUY = dict(suclu=((.10, .20, .33), .85, 1, 0.), genc=((.12, .27, .44), .80, 1, 0.), basli=((.12, .088, .11), .90, 1, 0.), yarali=((.10, .15, .24), 1.0, 0, .7), asker=((.075, .06, .08), 1.35, 0, .3), bitias=((.09, .17, .29), 1.45, 0, .5), kaptan=((.08, .10, .16), 1.2, 0, .3), usta=((.42, .46, .52), 1.25, 0, .8), reis=((.66, .76, .84), 1.5, 0, 1.))
def _goz(K, x, y, en, rot, bx, by, kirp, acik, kas, ic, zp, uzak=False, huy=((.12, .088, .11), 1., 1, 0.)):
    """en: gözün ekrandaki genişliği (px). ic: burun hangi yanda (+1 sağ). bx, by: -1..1. kas: -1 çatık, +1 kalkık. uzak: yüzün öbür yanındaki göz (kuyruk ve kirpik kontura taşmasın)"""
    r_ = int(en*.95)+3; X0, Y0 = int(x)-r_, int(y)-r_; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0+2*r_), min(H, Y0+2*r_)
    if a1-a0 < 2 or b1-b0 < 2: return
    ss = 4 if en < 70 else 3 if en < 130 else 2 if en < 320 else 1; n = 2*r_; c, s = math.cos(rot), math.sin(rot); RM = np.array([[c, s], [-s, c]])*en*ss*16; O_ = ((x-X0)*ss*16-8*(ss > 1), (y-Y0)*ss*16-8*(ss > 1)); px = lambda P: np.round((np.asarray(P, np.float64)*(ic, 1)) @ RM+O_).astype(np.int32); cl = (slice(b0-Y0, b1-Y0), slice(a0-X0, a1-X0)); sl = (slice(b0, b1), slice(a0, a1)); V = K[(slice(None), *sl)]
    ac = max(0., 1-kirp)*acik; au = ac*(1-.30*max(0, by)+.10*max(0, -by)); al = ac*(1+.10*by); bos = lambda: np.zeros((n*ss, n*ss), np.uint8)
    def al_(m, bul=0.):      # örnekleri küçültür, kırpar
        m = cv2.resize(m, (n, n), interpolation=cv2.INTER_AREA) if ss > 1 else m; m = m.astype(f32)*f32(1/255); m = cv2.GaussianBlur(m, (0, 0), max(.4, bul*en)) if bul else m; return m[cl]
    def cz(m, P, w0): P = np.asarray(P); k = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(w0)), w0); t = np.gradient(P, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]; N = np.stack([-t[:, 1], t[:, 0]], 1)*(k/2)[:, None]; cv2.fillPoly(m, [px(np.vstack([P+N, (P-N)[::-1]]))], 255, cv2.LINE_AA, 4); return m
    ust = egri([(-.52, .045), (-.36, .03-.155*au), (-.10, .02-.262*au), (.16, .02-.240*au), (.36, .04-.13*au), (.53, .10)], .035); alt = egri([(-.52, .045), (-.30, .05+.095*al), (.0, .06+.125*al), (.30, .08+.085*al), (.53, .10)], .035); r = .200; ix, iy = bx*.272*ic, by*.118-.022
    def kat(m, renk, isi=None, mur=None, g=1.):
        m = m*f32(g) if g != 1. else m
        for i in range(3): X = V[i]; X += (f32(renk[i])-X)*m
        if isi is not None: X = V[cW]; X += (f32(isi)-X)*m
        if mur is not None: X = V[cM]; X += (f32(mur)-X)*m
        X = V[cQ]; X -= X*m
    # göz çukuru: üst kapağın ve altın gölgesi
    V[cO] *= 1-f32(.34)*al_(cz(bos(), egri([(-.60, .0), (-.35, -.20), (.0, -.27), (.35, -.19), (.60, .06)], .05), [.02, .18, .24, .22, .06]), .055)-f32(.26)*al_(cz(bos(), alt+(0, .06), [.02, .08, .10, .07, .02]), .04)
    A = bos(); cv2.fillPoly(A, [px(np.vstack([ust, alt[::-1]]))], 255, cv2.LINE_AA, 4); I = bos(); q = px([(ix, iy)])[0]; cv2.ellipse(I, tuple(int(v) for v in q), (int(r*en*ss*16*(1-.13*abs(bx))), int(r*1.04*en*ss*16)), math.degrees(rot), 0, 360, 255, -1, cv2.LINE_AA, 4); I = cv2.bitwise_and(I, A); ak = al_(A); ir = al_(I); go = np.clip(al_(cz(bos(), ust+(0, .065), [.03, .15, .19, .15, .03]), .034), 0, 1)*ak
    if ak.max() > .02:
        kat(ak, (.965, .955, .955), 1., 1.); V[cNX][...] *= 1-ak; V[cNY][...] *= 1-ak; V[cO] += (f32(1)-V[cO])*ak*f32(.85); kat(go, (.40, .35, .38), .62, g=.66); kat(ir, (.050, .040, .055), .30, g=1.)
        if en > 60:      # yakında bebeğin çevresinde ince, koyu kahve halka
            J = bos(); cv2.ellipse(J, tuple(int(v) for v in q), (int(r*.80*en*ss*16*(1-.13*abs(bx))), int(r*.83*en*ss*16)), math.degrees(rot), 0, 360, 255, max(1, int(.060*en*ss)), cv2.LINE_AA, 4); kat(al_(cv2.bitwise_and(J, I)), (.075, .115, .190), .30, g=.75)
        L = bos(); cv2.circle(L, tuple(int(v) for v in px([(ix-.07*ic, iy-.075)])[0]), int(.036*en*ss*16), 255, -1, cv2.LINE_AA, 4); L = cv2.bitwise_and(L, I); kat(al_(L), (.92, .91, .91), 1.2, g=.9*min(1, ac*1.3))
        if en > 60: L = bos(); cv2.circle(L, tuple(int(v) for v in px([(ix+.075*ic, iy+.085)])[0]), int(.020*en*ss*16), 255, -1, cv2.LINE_AA, 4); kat(al_(cv2.bitwise_and(L, I)), (.70, .80, .90), .9, g=.55)
    # çizgiler: kapak, kirpik, kıvrım, kaş
    m = cz(bos(), ust, [.035, .085, .108, .10, .075, .03]); None if uzak else cz(m, egri([(-.50, .035), (-.66, .10)], .05), [.05, .012]); t_ = np.gradient(ust, axis=0); t_ /= np.hypot(t_[:, 0], t_[:, 1])[:, None]
    for u, b_ in () if uzak or not huy[2] else ((.03, .066), (.11, .072), (.20, .066), (.31, .052)): i = int(u*(len(ust)-1)); p, e = ust[i], np.array((t_[i][1], -t_[i][0])); b__ = b_*(.55+.45*min(1, ac)); w_ = np.array((-.55+u*.9, 0)); cz(m, egri([p, p+(e+w_*.6)*b__*.6, p+(e+w_*1.3)*b__], .03), [.024, .015, .004])
    kat(al_(m), (.05, .038, .05), 0., 1.); m = cz(bos(), alt, [.02, .034, .044, .036, .02]); kat(al_(m), (.10, .08, .10), 0., g=.85); kv = -.135*au-.10*min(1, acik); m = cz(bos(), egri([(-.40, kv+.07), (-.12, kv-.055), (.20, kv-.035), (.42, kv+.075)], .04), [.012, .032, .034, .012]); kat(al_(m), (.16, .12, .15), 0., g=.80)
    q = -.44-.05*max(0, kas); ds, k_ = -.05*min(0, kas)*2, -.10*kas; m = cz(bos(), egri([(-.66, q+.17+.06*kas), (-.38, q-.015), (.02, q-.03+ds*.5), (.40, q+.055+ds+k_*.6), (.58, q+.125+ds*1.6+k_)], .04), np.array([.02, .085, .115, .105, .04])*huy[1]); kat(al_(m, .010), huy[0], 0., g=.90)
    if huy[3]: m = cz(bos(), alt+(.02, .135), [.004, .022, .028, .020, .004]); kat(al_(m), (.20, .16, .19), 0., g=.62*huy[3])      # göz altı
def _ter(K, m0, g, zs, dn, u):
    """suçlunun alnından kaşına süzülen tek ter damlası"""
    v = 1-math.exp(-u*.55); x, y = TER[0][0]+(TER[1][0]-TER[0][0])*v, TER[0][1]+(TER[1][1]-TER[0][1])*v; p = m0[:, :2] @ (x, y)+m0[:, 2]+np.array(dn)*zs*.55; r = 3.1*zs*min(1., u*3); R = int(r*4)+3; x0, y0, x1, y1 = max(0, int(p[0])-R), max(0, int(p[1])-R), min(W, int(p[0])+R), min(H, int(p[1])+R)
    if r < .5 or x1-x0 < 2 or y1-y0 < 2: return
    X, Y = (M.xx[y0:y1, x0:x1]-p[0])/r, (M.yy[y0:y1, x0:x1]-p[1])/r; d = np.hypot(X*np.where(Y < 0, 1-Y*.55, 1), Y*np.where(Y < 0, .55, 1.)); a = np.clip((1.12-d)*r*.8+.5, 0, 1); V = K[:, y0:y1, x0:x1]; h = np.exp(-((X+.30)**2+(Y+.05)**2)/.10); ken = np.clip(1-np.abs(d-1.05)*r*.55, 0, 1)*a
    for i, c in enumerate((1.0, .98, .97)): V[i] += (c-V[i])*a*.75
    V[cNX] += (np.clip(-X*.75, -.9, .9)-V[cNX])*a; V[cNY] += (np.clip(-Y*.75, -.9, .9)-V[cNY])*a; V[cM] *= 1-.55*ken; V[cW] = np.maximum(V[cW], h*a*1.3); V[cO] *= 1-.35*np.exp(-((d-1.25)/.3)**2)*(Y > .2)
TER = None
# ---------- oyun: kim nereye bakar, ne zaman irkilir
def _zaman(t, ses):      # demir sesinden sonra herkes nefesini tutar: salınımın saati neredeyse durur
    if ses is None or t <= ses: return t
    u = t-ses; f = lambda v: .04*v+.96*.05*(1-math.exp(-v/.05)); return ses+f(u) if u < 2.6 else ses+f(2.6)+.04*(u-2.6)+.96*((u-2.6)-.5*(1-math.exp(-(u-2.6)/.5)))
def _yer(i, te, g):      # adamın o anki yeri: tekerlek üstünde hafif sallanma, nefes
    ad, x, y, sc, rot, q, e = ADAM[i][:7]; return x+g*(5*math.sin(te*1.55+e*.35)+2.2*gur(te, e, .7)), y+g*(2.6*math.sin(te*3.1+e)+1.4*gur(te, e+5, .8))+1.1*math.sin(te*2.05+e*2.3), sc, rot+g*(.012*math.sin(te*1.55+e*.35+.6)+.008*gur(te, e+9, .5))
def bakisi(i, t, hedef):
    """i. adamın hedefe bakışı (-1..1). hedef: 'dinle' | 'biz' | 'suclu' | 'kapak' | adam adı | (x,y)"""
    ad, x, y = ADAM[i][:3]
    if hedef == 'biz': return (-.06 if x > 960 else .06), .04
    if hedef == 'dinle': e = ADAM[i][6]; n = math.floor(t*.55+e); r = np.random.default_rng(int(n*13+i*101)); return ((-.80, -.80), (.80, -.75), (.15, -1.), (-.6, -.5), (.65, -.45))[int(r.integers(5))]      # dışarıyı dinler
    if hedef == ad: return -.35, .85      # kendi eline
    p = KM if hedef == 'kapak' else (ADAM[SIRA[hedef]][1], ADAM[SIRA[hedef]][2]+20) if isinstance(hedef, str) else hedef; dx, dy = (p[0]-x)/170, (p[1]-y)/250; r = max(1., math.hypot(dx, dy)); return kis(dx/r*1.06, -1, 1), kis(dy/r, -1, 1)
def _donus(i, t, te, hedef):      # başın dönüşü (birim, kabarıklık başına kayma)
    ad, x, y, sc = ADAM[i][:4]; f = ADAM[i][10]
    if hedef == 'biz': return -7.*f*sc, 1.5*sc
    if hedef == 'dinle': return 2.4*sc*gur(te, i*1.7+2, .55)+1.5*f*sc, -3.*sc+1.5*sc*gur(te, i*2.3+8, .5)
    b = bakisi(i, t, hedef); return b[0]*9*sc, b[1]*6*sc
def goz_durumu(i, t, te, olay, ses):
    """olaylar listesinden bakış, kırpma, baş dönüşü, başın kayması. Göz önce gider (85 ms), baş arkadan gelir."""
    ad = ADAM[i][0]; gec = GECIKME[i]; hy = olay[0][1]; son = None; b = bakisi(i, t, hy); d = _donus(i, t, te, hy); bas = 0.
    for t0, h in olay[1:]:
        gec = GECIKME[i]*(2.6 if h == 'biz' else 1.)      # bize yavaşça ve teker teker dönerler
        if t < t0+gec: break
        u = M.git(kis((t-t0-gec)/(.24 if h == 'biz' else .085))); b1, b0 = bakisi(i, t, h), bakisi(i, t0, hy); b = (b0[0]+(b1[0]-b0[0])*u, b0[1]+(b1[1]-b0[1])*u); v = io(kis((t-t0-gec-.04)/(.62 if h == 'biz' else .40))); d1 = _donus(i, t, te, h); d = (d[0]+(d1[0]-d[0])*v, d[1]+(d1[1]-d[1])*v); son, hy = t0, h; bas = (0. if h in ('dinle', 'biz') else b1[0])*v
    e = ADAM[i][6]; T = 3.1+.9*math.sin(e*7); f = (t+e*1.9) % T; k = math.exp(-((f-.09)/.055)**2) if f < .3 else 0.      # kırpma: sese yakınken kimse kırpmaz
    if son is not None and hy != 'dinle' and t-son < 2.6 or ses is not None and -.5 < t-ses < 2.6: k = 0.
    if ses is not None and ad == 'suclu' and t > ses: k = -.16*math.exp(-(t-ses)*.8)
    elif ses is not None and t > ses: k = -.10*math.exp(-(t-ses)*2.2)
    return b, k, d, bas
# ---------- kapak
KB = _json('kapak')['boy']; F_ = 1000.; ZY, ZU = F_*1.1/(float(KAPAK[2:, 1].mean())-VY), F_*1.1/(float(KAPAK[:2, 1].mean())-VY)      # yakın ve uzak kenarın derinliği
def _kanat(ac):
    """kapak kanadının dört köşesi (uzak sol, uzak sağ, yakın sağ, yakın sol): yakın kenarından menteşeli, dışarı (aşağı) iner"""
    th = math.radians(74*ac**1.7); L = ZU-ZY; Zz, Yy = ZY+L*math.cos(th), 1.1+L*math.sin(th); y = VY+F_*Yy/Zz; g = (KAPAK[1, 0]-KAPAK[0, 0])/F_*ZU/2; ox = float(KAPAK[:2, 0].mean()); return np.array([(ox-g*F_/Zz, y), (ox+g*F_/Zz, y), KAPAK[2], KAPAK[3]], f32), th
def kenar_uzak(x, y, P):      # kapağın kenarına uzaklık (birim)
    d = np.full(x.shape, 1e9, f32)
    for i in range(4): a, b = P[i], P[(i+1) % 4]; e = b-a; u = np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e @ e), 0, 1); d = np.minimum(d, np.hypot(x-a[0]-u*e[0], y-a[1]-u*e[1]))
    return d
def _ekran(kam, P): x, y, z = kam; return (np.asarray(P, np.float64)-(x, y))*z*S+(W/2, H/2)
@functools.lru_cache(2)
def _zemin(kam, ac, disari):
    """değişmeyen arka plan (kamera başına bir kez): karın + kapak kanadı + açılan yerden dışarısı"""
    X, Y, z = kam; K = np.zeros((NK, H, W), f32); K[cL] = .34
    for ad in ('zemin', 'zemin_y') if z*S > 1.3 else ('zemin',):      # yakında kapağın çevresi 3x yamayla keskinleşir (desen yere bağlı, dikiş görünmez)
        j = _json(ad); g = z*S/j['k']; i = 0
        while g < .52*.5**i and i < 3: i += 1
        k = .5**i; C, N, U = duzey(ad, i); mx, my = j['mil']; fx = fy = 0; bo = (W, H); a = None
        if ad == 'zemin_y':      # yalnız yamanın düştüğü yer, kenarı yumuşak
            (a0, b0), (a1, b1) = _ekran(kam, [j['kutu'][:2], j['kutu'][2:]]); fx, fy, x1, y1 = max(0, int(a0)), max(0, int(b0)), min(W, int(a1)), min(H, int(b1)); bo = (x1-fx, y1-fy)
            if bo[0] < 2 or bo[1] < 2: continue
            ge = 14*z*S; ax = np.clip(np.minimum(np.arange(fx, x1)-a0, a1-np.arange(fx, x1))/ge-.2, 0, 1); ay = np.clip(np.minimum(np.arange(fy, y1)-b0, b1-np.arange(fy, y1))/ge-.2, 0, 1); a = np.minimum(ax[None], ay[:, None]).astype(f32)
        m = np.array([[g/k, 0, W/2-X*z*S-mx*g-fx], [0, g/k, H/2-Y*z*S-my*g-fy]], np.float64); mu = m.copy(); mu[:, :2] *= 2; ip = cv2.INTER_CUBIC if 1.15 < g/k < 5 else cv2.INTER_LINEAR; b = cv2.BORDER_REFLECT_101; c, n, u = cv2.warpAffine(C, m, bo, flags=ip, borderMode=b), cv2.warpAffine(N, m, bo, flags=ip, borderMode=b), cv2.warpAffine(U, mu, bo, flags=cv2.INTER_LINEAR, borderMode=b)
        if a is not None: n[..., 2] = cv2.convertScaleAbs(n[..., 2], alpha=.80, beta=53.); q_ = (slice(fy, fy+bo[1]), slice(fx, fx+bo[0])); _bindir(K, q_, a, c, n, u, 1., .34); K[(cP, *q_)] = -1; continue
        for q, v in ((cB, (c, 0)), (cG, (c, 1)), (cR, (c, 2)), (cT, (n, 2)), (cM, (n, 3)), (cQ, (u, 0)), (cP, (u, 1)), (cO, (u, 2))): K[q] = cv2.extractChannel(*v)*f32(1/255)
        for q, v in ((cNX, 0), (cNY, 1)): K[q] = cv2.extractChannel(n, v)*f32(2/255)-f32(1)
        K[cD] = cv2.extractChannel(u, 3)*f32(2/255); K[cT] *= f32(.80); K[cT] += f32(.21); K[cP] = -1      # cila -1: tahta. Orada altın seyrek ve sönük, kehribar cam öne çıkar: göz adamlarda kalsın
    q = 8; gx, gy = ((np.arange(0, W, q)+3.5-W/2)/(z*S)+X)[None], ((np.arange(0, H, q)+3.5-H/2)/(z*S)+Y)[:, None]; K[cZ] = cv2.resize((.86-.62*np.exp(-((gx-KM[0])/430)**2-((gy-KM[1]-20)/210)**2)).astype(f32), (W, H), interpolation=cv2.INTER_LINEAR)
    Q, th = _kanat(ac); P = _ekran(kam, Q); A = _ekran(kam, KAPAK); x0, y0 = np.maximum(np.floor(np.minimum(P.min(0), A.min(0))-4), 0).astype(int); x1, y1 = np.minimum(np.ceil(np.maximum(P.max(0), A.max(0))+4), (W, H)).astype(int)
    if x1-x0 < 2 or y1-y0 < 2: return K, None
    sl = (slice(y0, y1), slice(x0, x1)); bo = (int(x1-x0), int(y1-y0)); mas = lambda q: (lambda m_: (cv2.fillPoly(m_, [np.round((q-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4), m_.astype(f32)/255)[1])(np.zeros(bo[::-1], np.uint8)); ag = mas(A)
    if ac > 0:      # açılan yer: kendi ışığıyla dışarısı
        dj = _json('disari_'+disari); D = cv2.imread(f'{M.KLASOR}/i2_disari_{disari}.png', -1); g = z*S/dj['k']; D = cv2.warpAffine(D, np.array([[g, 0, (dj['x0']-X)*z*S+W/2-x0], [0, g, (dj['y0']-Y)*z*S+H/2-y0]], np.float64), bo, flags=cv2.INTER_AREA if g < .7 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); V = K[(slice(None), *sl)]
        for i in range(3): V[i] += (D[..., i].astype(f32)/255-V[i])*ag
        V[cE] += (1-V[cE])*ag; V[cP] += (D[..., 3].astype(f32)/255*1.6-V[cP])*ag
    if ac == 0 or P[:2, 1].mean() < P[2:, 1].mean()-1:      # kanadın içe bakan yüzü
        kj = _json('kapak'); g = max(np.linalg.norm(P[2]-P[3])/KB[0], .1)/kj['k']; i = 0
        while g < .52*.5**i and i < 4: i += 1
        C, N, U = duzey('kapak', i); kk = kj['k']*.5**i; T = cv2.getPerspectiveTransform(f32([(0, 0), (KB[0]*kk, 0), (KB[0]*kk, KB[1]*kk), (0, KB[1]*kk)]), f32(P-(x0, y0))); Tu = T @ np.diag((2., 2., 1.)); w = lambda a, t: cv2.warpPerspective(a, t, bo, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); _bindir(K, sl, mas(P), w(C, T), w(N, T), w(U, Tu), .22+.5*ac, .30+.4*math.sin(th)); V = K[(slice(None), *sl)]; V[cNY] += f32(-.28*math.cos(th)+.25*math.sin(th))*mas(P); V[cP] -= (V[cP]+1)*mas(P)
    return K, (sl, ag)
def _sizinti(K, kam, ac, t, isik, tt):
    """kapalı kapağın dört kenarı: tahtanın arasından sızan, düzensiz ince ışık (kendi ışığı düzlemine yazılır)"""
    zz = kam[2]*S; P = _ekran(kam, KAPAK); gn = 1+.30*max(0., kam[2]-4); sn = 1-sg(ac, .0, .16); r = np.random.default_rng(5); yum = lambda n, s: (lambda q: q/max(1e-6, q.std()))(cv2.GaussianBlur(r.normal(size=(1, n+80)).astype(f32), (0, 0), sigmaX=s, sigmaY=.1)[0, 40:40+n])      # gn: dalarken aralık büyür
    if sn <= 0: return
    n = 640; u = np.linspace(0, 1, n); aa = max(.8, .55*zz); gu = f32(min(1.25, isik)*tt*sn); hw = 4.2*zz*(1+.7*(gn-1)); m = np.zeros((H, W), f32); hl = np.zeros((H, W), f32); D = []
    for i, g in enumerate((.70, .90, 1., .88)):
        a, b = P[i], P[(i+1) % 4]; lu = float(np.linalg.norm(b-a)); e = (b-a)/max(1e-6, lu); kay_ = (yum(n, 44)*1.0*zz).astype(f32); p1, p2 = yum(n, 20), yum(n, 36); par = np.clip(.80+.26*p2+.07*np.sin(t*2.1+u*9+i*2), .22, 1.15)
        if i in (1, 3): v = u if i == 1 else 1-u; par = par*(1-.86*np.exp(-((v-.22)/.045)**2)-.86*np.exp(-((v-.78)/.050)**2))      # kuşakların altında ışık kesilir
        par = (par+(1-par)*min(1., (gn-1)*.5)).astype(f32); kal = (np.clip(2.5+.75*p1, 1.0, 4.6)*zz*gn*(1.35 if i == 2 else 1.)*np.clip(np.minimum(u, 1-u)*26, .25, 1)*.5).astype(f32); pay = 2.4*hw+float(kal.max())+3*zz+3; x0, y0 = np.maximum(np.floor(np.minimum(a, b)-pay), 0).astype(int); x1, y1 = np.minimum(np.ceil(np.maximum(a, b)+pay), (W, H)).astype(int)
        if x1-x0 < 2 or y1-y0 < 2: continue
        sl = (slice(y0, y1), slice(x0, x1)); dx, dy = M.xx[sl]-f32(a[0]), M.yy[sl]-f32(a[1]); w = (dx*f32(e[0])+dy*f32(e[1]))*f32(1/lu); j = np.clip(w*(n-1), 0, n-1).astype(np.int32); d = dy*f32(e[0])-dx*f32(e[1])-kay_[j]; ic_ = ((w >= 0) & (w <= 1))*par[j]*f32(g); q = np.clip((kal[j]-np.abs(d))*f32(1/aa)+f32(.5), 0, 1)*ic_; q2 = cv2.exp(d*d*f32(-1/(hw*hw)))*ic_; np.maximum(m[sl], q, out=m[sl]); np.maximum(hl[sl], q2, out=hl[sl]); D.append((x0, y0, x1, y1))
    if not D: return
    D = np.array(D); sl = (slice(D[:, 1].min(), D[:, 3].max()), slice(D[:, 0].min(), D[:, 2].max())); m, hl = m[sl], hl[sl]; V = K[(slice(None), *sl)]; o = np.minimum(m*1.15+hl*f32(.55), 1); k = np.clip(m*1.5-f32(.35), 0, 1)
    for i, (c0, c1) in enumerate(((.10, .66), (.46, .93), (1., 1.))): X = V[i]; X += (f32(c0)+f32(c1-c0)*k-X)*o
    V[cE] += (m*f32(1.55)+hl*f32(.60))*gu
def _isikli(K, kam, isik, aci, serit, tt, ac, disari, t, goz_isik, karanlik):
    """bütün kareyi ışıklandırır: soğuk dolgu, kapaktan yayılan kor, iki ışık perdesi; tarama eşiği ışığa bağlı"""
    X, Y, z = kam; zz = z*S; q = 4; gx = ((np.arange(0, W, q, dtype=f32)+1.5-W/2)/zz+X)[None]; gy = ((np.arange(0, H, q, dtype=f32)+1.5-H/2)/zz+Y)[:, None]; h4, w4 = gy.shape[0], gx.shape[1]; gx, gy = np.broadcast_to(gx, (h4, w4)), np.broadcast_to(gy, (h4, w4)); buy = lambda a: cv2.resize(a.astype(f32), (W, H), interpolation=cv2.INTER_LINEAR)
    dx, dy = KM[0]-gx, (KM[1]-gy)*1.08; d = np.sqrt(dx*dx+dy*dy); ka = isik*tt*(1-.75*ac); kf = kenar_uzak(gx, gy, KAPAK); key = ka*(1.45/(1+(d/265)**2.2)+.26/(1+(d/760)**2)); ken = ka*(1.30*np.exp(-kf/11)+.55*np.exp(-kf/44)); ko, kt = KOR, KORT
    if ac > 0:      # açık kapak: gündüz sıcak beyaz, gece ay mavisi ile uzak alevin turuncusu
        ti = 1+.16*gur(t, 31, 5.)+.10*gur(t, 32, 11.); e = ac**.75*(2.5/(1+(d/340)**2)+.62/(1+(d/950)**2))*max(isik, .6)
        if disari == 'gun': o, p = B3(.80, .93, 1.), B3(.90, .97, 1.)
        else: o, p = B3(.33, .62, 1.), B3(.60, .80, 1.); e = e*ti*.62
        key = key+e; u = ac**.6; ko, kt = KOR*(1-u)+o*u, KORT*(1-u)+p*u
    amb = (.262+.035*isik+.10*ac)*(.84+.30/(1+(d/640)**2)); dn = np.maximum(d, 70); key, ken, amb, lx, ly = buy(key), buy(ken), buy(amb), buy(dx/dn), buy(dy/dn)
    F = np.empty((H, W, 3), f32); B = 60      # şerit şerit: ara sonuçlar önbelleğe sığar
    x = ((M.xx[0]-W/2)/zz+X).astype(f32)[None]; yy_ = ((np.arange(H, dtype=f32)-H/2)/zz+Y)[:, None]; ta = math.tan(aci); wz = f32(.28/max(1., z)**.7*(1. if H > 800 else 1.5)); kl = f32(1-karanlik); gi = B3(1., .95, .92)*goz_isik; sg_ = f32(serit*(.35+.65*min(1.3, isik))*(1-.35*ac))
    for y0 in range(0, H, B): _serit_isik(F[y0:y0+B], K[:, y0:y0+B], key[y0:y0+B], ken[y0:y0+B], amb[y0:y0+B], lx[y0:y0+B], ly[y0:y0+B], x, yy_[y0:y0+B], ta, sg_, wz, kl, gi, ko, kt)
    return F, (gx, gy, d, ko, buy)
def _serit_isik(F, K, key, ken, amb, lx, ly, x, y, ta, serit, wz, kl, gi, ko, kt):
    nx, ny, T, D, L, O, ZP, C3 = K[cNX], K[cNY], K[cT], K[cD], K[cL], K[cO], K[cZ], K[:3]; nz = cv2.sqrt(np.maximum(1-nx*nx-ny*ny, 0)); cz = 1-f32(.55)*L*L; lam = np.maximum((nx*lx+ny*ly)*cz+nz*L+f32(.17), 0)*f32(1/1.17); O1 = f32(.28)+f32(.72)*O; I = (key*ZP+ken)*lam*O1
    if serit > 0:      # iki perde: kabarıklığa göre bükülür
        yu = KAPAK[2, 1]-y; sn = np.clip(yu/140, 0, 1)*np.clip(1.15-yu/1150, 0, 1); ge = 1/(1+np.maximum(yu, 0)/900); D62 = D*f32(62); s = None
        if sn.max() > 0:
            for xs, g in ((SOL, 1.), (SAG, .92)): u = (x-(xs+yu*ta)-D62)*ge; u *= u; v = cv2.exp(u*f32(-1/256.)); v += f32(.24)*cv2.exp(u*f32(-1/3364.)); v *= f32(g); s = v if s is None else s+v
            I += s*sn*np.minimum(f32(.26)+f32(.58)*nz+f32(.46)*ny, f32(1.2))*O1*(f32(.45)+f32(.55)*ZP)*serit
    Am = amb*(f32(.62)-f32(.20)*ny)*(f32(.22)+f32(.78)*O)*(f32(.50)+f32(.50)*ZP); Q = K[cQ]; te = np.clip(1-2*Q, 0, 1); alt = np.clip(2*Q-1, 0, 1); ma = 1-te; e = I+f32(.50)*Am; sab = np.clip(lx*nx*f32(.75)-ny*f32(.50)+nz*f32(.42)-f32(.34), 0, 1)*O; es = np.minimum(e*(f32(1.32)+f32(.40)*alt)-f32(.19)+f32(.17)*alt+sab*f32(1.15), f32(.84)+f32(.13)*alt); g = np.clip((es-T)/wz+f32(.5), 0, 1); vur = np.clip((es-T)*f32(1.7)+np.maximum(es-f32(.60), 0)*f32(2.4), 0, 1); ap = (f32(.60)+f32(.52)*vur)*(f32(1.21)-f32(.52)*T)*(1+alt*np.clip(C3[2]*f32(2.86)-1, -.5, .8)*f32(.50))*(f32(.86)+f32(.20)*np.minimum(e, f32(1.2)))*g*ma; bz = (1-g)*ma      # vur: vuruşun ortası kabarık, kenarı sönük
    PP = np.maximum(K[cP], 0); th = np.maximum(-K[cP], 0); ap *= 1-f32(.40)*th; bz *= 1+f32(.55)*th
    Id = (key*ZP+ken)*(f32(.46)+f32(.30)*lam)*O1      # camın kendisi düz ışık alır; hacmi altın vuruş verir
    hz = 1/cv2.sqrt(2+2*L); hx, hy = nx-lx*cz*hz, ny-ly*cz*hz; sp = cv2.exp((hx*hx+hy*hy)*f32(-20))*PP*I; sp = sp*(g*vur*ma+te*f32(.6)); Mm = K[cM]; m1 = (1-Mm)*(f32(.25)+Id+Am); E = K[cE]; E0 = 1-np.minimum(E, 1); tp = np.minimum(K[cW], f32(1.35)); isi = tp.max() > .003; arka = f32(.72)+f32(.28)*ZP; te1 = te*(1-np.minimum(tp, 1)) if isi else te
    # ten: ak zemin, gölgede gri yıkama, üstünde ince paralel tarama; ışık gelince tarama aralanır
    nd = np.clip(lx*nx*f32(.62)-ny*f32(.50)+nz*f32(.70), 0, 1.2); Ay = Am*(f32(.26)+f32(.92)*nd)      # ressamın kendi ışığı: loşta da burun, elmacık, alın ak kalır
    If = Id*f32(1.12); mo = (I+f32(.68)*Ay)/(If+Am+f32(.03)); mo = np.clip(mo*f32(1.02)-f32(.10), 0, 1); mo = mo*mo*(3-2*mo); tr = np.clip((T-f32(.46)-f32(.80)*mo)/f32(.30)+f32(.5), 0, 1)*f32(.34); yk = (f32(.44)+f32(.56)*mo)*(1-tr); Ip2 = np.maximum(I-If, 0)
    Iv = I*f32(1.32)/(1+f32(.55)*I)      # altının tonu düz kalır (varak): ışığı parlaklık değil, dolan yer anlatır
    for i in range(3):
        a, k = Am*f32(SOG[i]), Iv*f32(ko[i]); C = C3[i]; ten = (Ay*f32(SOGT[i]*2.05)+If*f32(kt[i]*1.12))*(yk+(1-yk)*f32((.10, .0, .03)[i]))+Ip2*f32(kt[i]*.95); o = C*((a*f32(1.75)+Id*f32(ko[i]*1.70))*bz+ten*te1); o += (a*f32(2.15)+k*f32(1.00)+f32(.03))*ap*f32(ALT[i]*1.22); o += sp*f32(ko[i]*.55); o *= Mm; o += f32(MUR[i])*m1; o *= kl
        if isi: o += C*np.minimum(tp*np.maximum(np.minimum(Am*f32(SOGT[i]*1.3)+I*f32(kt[i]*1.05), f32(1.05)), arka*f32(gi[i])), f32(1.15))
        o *= E0; o += C*E*kl; F[..., i] = o
def ic(t=0., olay=((0., 'dinle'),), ses=None, isik=1., aci=None, serit=1., kam=(960., 540., 1.), salla=1., goz_isik=.60, karanlik=0., pala=True, kapak=0., disari='gece'):
    """olay: [(zaman, hedef)..]; ses: demir sesinin zamanı (kılıç kapağa düşer, suçlu donar). isik: aralıktan sızan ışığın gücü. aci: ışık perdesinin yatıklığı (radyan; None: at yürürken kendisi gezer). serit: perdenin gücü.
    karanlik: 0..1, 1'de yalnız gözler kalır. salla: tekerlek sallantısı (durunca 0'a indir). goz_isik: karanlıkta göz akının parlaklığı. kapak: 0 kapalı .. 1 tam açık (kanat dışarı iner); disari: 'gece' | 'gun'."""
    if aci is None: aci = .52*math.sin(t*.62-.9)+.10*gur(t, 3, .8)
    sk = None if kapak > 0 else ses      # kapak açılırken kılıç yerde değil, suçlunun elindedir
    kam = tuple(float(v) for v in kam); ac = float(kis(kapak)); tt = 1+.06*gur(t, 21, 3.); zz = kam[2]*S; te = _zaman(t, ses); A, ag = _zemin(kam, round(ac, 4), disari); K = A.copy(); _sizinti(K, kam, ac, t, isik, tt)
    if ac > 0 and disari == 'gece' and ag is not None: sl, a = ag; K[(cE, *sl)] *= 1+a*np.clip(K[(cP, *sl)], 0, 1)*f32(.30*gur(t, 41, 6.)+.12*gur(t, 42, 14.))      # uzak alevler titrer
    D = []; u = None if ses is None or t <= ses else t-ses
    for i, a in enumerate(ADAM):
        ad = a[0]; x, y, sc, rot = _yer(i, te, salla); b, kp, dn, bas = goz_durumu(i, t, te, olay, ses); bx = x+bas*5; brot = rot+bas*.030
        if u is not None:
            v = max(0., u-GECIKME[i]*.5); ir = math.exp(-v*7)*math.sin(min(v, .5)*9); gu = 9. if ad == 'suclu' else 3.4; y -= gu*ir*sc**.5
            if ad == 'suclu': brot += .02*M.yay(u, 3., 6.); bx += .8*math.sin(u*52)*math.exp(-u*1.1)
        kas = a[7]+(0 if u is None else .55*math.exp(-u*2.6)); ts = next((t0 for t0, h in olay[1:] if h == 'suclu' and t > t0), None)
        if ts is not None: kas += (.30 if ad == 'suclu' else -.32 if ad in ('asker', 'usta', 'reis', 'bitias') else .12)*io(kis((t-ts-.12)/.5))*math.exp(-max(0, t-ts-2.2)*.6)
        D.append((x, y, sc, rot, bx, brot, b, kp, dn, kis(kas, -1, 1.25)))
    for ad, kim, tur in KAT:
        i = SIRA[kim]; a = ADAM[i]; x, y, sc, rot, bx, brot, b, kp, dn, kas = D[i]; qd = a[5]; zp, lz = PAY.get(ad, PAY[kim]); dx, dy = x-a[1], y-a[2]
        if tur == 'b':
            r = _koy(K, ad, kam, qd, bx, y, sc, brot, zp, lz, .55, dn)
            if r is None: continue
            m0, g, zs = r; j = _json(ad)
            for ex, ey, en, er in j['goz']: p = m0[:, :2] @ (ex, ey)+m0[:, 2]; p = p+np.array(dn)*zs*(.62 if en > max(v[2] for v in j['goz'])*.9 else .34); _goz(K, p[0], p[1], en*a[9]*g, er+brot, b[0], b[1], max(0, kp), a[8]*(1-min(0, kp)*1.6), kas, 1 if ex < j['mil'][0] else -1, zp, en < max(v[2] for v in j['goz'])*.9, HUY[ad])
            if ad == 'suclu' and u is not None and u > .55: _ter(K, m0, g, zs, dn, u-.55)
        elif tur == 'k':
            if pala: _kilic(K, t, sk, kam, zp)
        else:
            if ad == 'e_suclu': ad = 'e_suclu_tut' if sk is None or t < sk-.17 or not pala else 'e_suclu_ac'
            X, Y = _json(ad)['yer']; f = .9 if tur == 'el' else .45; kr = _kacis(t, sk) if pala and ad in ('k_suclu', 'e_suclu_tut', 'e_suclu_ac') else 0.; _koy(K, ad, kam, qd-.004, X+dx*f+((bx-x)*.8 if tur == 'el' else 0), Y+dy*(.95 if tur == 'el' else .55), 1., (rot-a[4])*(.6 if tur == 'el' else .35)+kr, zp, lz, .5)
    F, (gx, gy, d, ko, buy) = _isikli(K, kam, isik, aci, serit, tt, ac, disari, t, goz_isik, karanlik); kl = 1-karanlik
    # hale, havadaki perdeler, toz
    kc = cv2.resize(K[cE]*np.clip(K[cB]*f32(.18)+K[cG]*f32(.52)+K[cR]*f32(.40)-f32(.10)*(ac > 0), 0, 1), (W//4, H//4), interpolation=cv2.INTER_AREA); h1, h2 = cv2.GaussianBlur(kc, (0, 0), max(.5, 2.6*zz)), cv2.GaussianBlur(kc, (0, 0), max(.8, 15*zz)); h3 = cv2.GaussianBlur(kc, (0, 0), max(1., 44*zz)); hv = (h1*.80+h2*2.3+h3*3.2)*(1-.62*ac); ta = math.tan(aci); pr = np.zeros_like(hv); hx = cv2.resize(gx, (W//4, H//4)) if gx.shape != hv.shape else gx; hy = cv2.resize(gy, (W//4, H//4)) if gy.shape != hv.shape else gy
    for a, b, g in ((KAPAK[0], KAPAK[3], 1.), (KAPAK[1], KAPAK[2], .92)):
        for v in (0., .33, .66, 1.): p = a*(1-v)+b*v; yu = p[1]-hy; pr = pr+g*np.exp(-((hx-p[0]-yu*ta)/(16+yu*.05))**2)*np.clip(yu/60, 0, 1)*np.exp(-np.clip(yu, 0, None)/430)*.25
    if ac > 0: yu = KAPAK[2, 1]-hy; pr = pr*(1-.5*ac)+ac*.9*np.exp(-((hx-KM[0]-yu*ta*.5)/(230+yu*.35))**2)*np.clip(yu/160, 0, 1)*np.exp(-np.clip(yu, 0, None)/380)
    hv = (hv+pr*.135*serit*isik*(1+.30*_duman(t, kam)))*kl
    for i in range(3): F[..., i] += cv2.resize((hv*f32(ko[i]*.55+(.88, .95, 1.)[i]*.45)).astype(f32), (W, H), interpolation=cv2.INTER_LINEAR)
    _toz(F, t, kam, aci, serit*isik*kl, ko)
    if sk is not None and pala and t > sk: _toz_kalk(F, t-sk, kam, kl*min(1.2, isik), ko)
    return F
@functools.lru_cache(1)
def _duman_doku(): from at_firca import gurultu; g = gurultu(256, 256, 22, 7); return np.pad(g, ((0, 256), (0, 256)), mode='reflect')
def _duman(t, kam):
    g = _duman_doku(); h, w = H//4, W//4; k = 1/(S*kam[2]*1.0); m = np.array([[k*1.1, 0, 40+t*2.2+kam[0]*.05], [0, k*1.1, 60-t*3.1+kam[1]*.05]], np.float64); return cv2.warpAffine(g, m, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT_101)
TOZ = np.random.default_rng(77).random((90, 7))
def _toz(F, t, kam, aci, guc, ko):
    """perdelerin içinde parlayan toz zerreleri"""
    if guc <= .02: return
    X, Y, z = kam; zz = z*S; ta = math.tan(aci)
    for a, b, c, d, e, f, g in TOZ:
        x = 420+1080*((a+t*(.004+.006*c)*(1 if d > .5 else -1)) % 1)+9*math.sin(t*.9+e*9); y = 930-820*((b+t*(.008+.012*f)) % 1); yu = KAPAK[2, 1]-y; p = sum(math.exp(-((x-xs-yu*ta)/(26+yu*.05))**2) for xs in (SOL, SAG))*math.exp(-yu/620); p = (p*.9+.05*math.exp(-((x-KM[0])/330)**2-((y-KM[1])/300)**2))*guc*(.55+.45*math.sin(t*(1.5+3*g)+e*20))
        if p < .03: continue
        sx, sy = (x-X)*zz+W/2, (y-Y)*zz+H/2; r = (.8+1.5*f*f)*zz**.8; R = int(r*3)+2; x0, y0, x1, y1 = max(0, int(sx)-R), max(0, int(sy)-R), min(W, int(sx)+R+1), min(H, int(sy)+R+1)
        if x1 <= x0 or y1 <= y0: continue
        q = (np.exp(-((M.xx[y0:y1, x0:x1]-sx)**2+(M.yy[y0:y1, x0:x1]-sy)**2)/(r*r*1.1))*(p*.8))[..., None]; F[y0:y1, x0:x1] += q*(ko*.4+B3(.85, .95, 1.)*.6)
def _toz_kalk(F, u, kam, guc, ko):
    """kılıç tahtaya çarpınca kalkan ince toz: hızla açılır, ışıkta asılı kalıp söner"""
    if u > 2.4: return
    X, Y, z = kam; zz = z*S; r = np.random.default_rng(31)
    for a, b, c, d in r.random((46, 4)):
        k = 1-math.exp(-u*(3.2+2.5*c)); x = 830+310*a+(a-.5)*150*k*(.4+b)+6*math.sin(u*3+a*30); y = 926-(16+120*b*b)*k-9*u; p = (1-math.exp(-u*30))*math.exp(-u*(1.1+1.3*d))*guc*(.35+.65*c); sx, sy = (x-X)*zz+W/2, (y-Y)*zz+H/2; q = (.9+1.5*d*d)*zz**.8; R = int(q*3)+2; x0, y0, x1, y1 = max(0, int(sx)-R), max(0, int(sy)-R), min(W, int(sx)+R+1), min(H, int(sy)+R+1)
        if p < .02 or x1 <= x0 or y1 <= y0: continue
        F[y0:y1, x0:x1] += (np.exp(-((M.xx[y0:y1, x0:x1]-sx)**2+(M.yy[y0:y1, x0:x1]-sy)**2)/(q*q*1.1))*(p*.8))[..., None]*(ko*.5+B3(.85, .95, 1.)*.5)
_s = _json('suclu'); _k = _s['k']; TER = ((_s['mil'][0]+_k*6, _s['mil'][1]-_k*62), (_s['mil'][0]+_k*(-2), _s['mil'][1]-_k*24))      # alın ortasından iki kaşın arasına
def _kacis(t, ses):
    """kolun omuzdan kalkıklığı (radyan): kılıcı kapağın üstünde tutar; kayınca el boşalıp biraz daha yukarı kaçar ve titrer"""
    if ses is None or t < ses-.17: return .130+.007*gur(t, 6, .7)
    v = t-ses+.17; return .130+.040*(1-math.exp(-v*15)*(1+5*v))+.007*math.sin(v*50)*math.exp(-v*2.0)*(v > .17)
def _kilic(K, t, ses, kam, zp):
    """suçlunun kılıcı: ses anında elinden kayar, kapağın tahtasına yatay düşer, iki kez seker"""
    X, Y = _json('kilic')['yer']; el = -56.      # eldeyken bu kadar yukarıda
    if ses is None or t < ses-.17: y, rot, x = el-400*.007*gur(t, 6, .7), .007*gur(t, 6, .7)+.03, 24.
    elif t < ses: u = kis((t-ses+.17)/.17)**2.; y, rot, x = el*(1-u), .03*(1-u)-.075*math.sin(u*math.pi), 24-34*u
    else: v = t-ses; y = -13*abs(math.sin(min(v, .42)*math.pi/.21))*math.exp(-v*6.5) if v < .42 else 0.; rot, x = .034*math.sin(v*38)*math.exp(-v*8.5), -10-6*(1-math.exp(-v*9))
    _koy(K, 'kilic', kam, .02, X+x, Y+y, 1., rot, 1.1, .55, .62)
if __name__ == '__main__':
    import sys, time
    kw = dict(q.split('=', 1) for q in sys.argv[3:]); kw = {a: eval(b) for a, b in kw.items()}; ic(float(sys.argv[2]), **kw); t0 = time.time(); F = ic(float(sys.argv[2]), **kw); print(round(time.time()-t0, 2), 'sn'); cv2.imwrite(sys.argv[1], M.bitir(F, 0), [1, 92])
