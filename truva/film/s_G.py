"""G: Kralın sorusu. Kapan kuruluyor: doğru soru yanlış adama sorulur, cevap altındır, sonunda yasak isteği doğurur.
Dokuz uzun plan; aralarında düz kesme ve göz kırpması (savrulma yok, tek bilerek yapılan dalış gözün içine).
 1 G01-02 kralın yüzü kadrajı doldurur, omzunun üstünden dev at. Kral ata bakar: at masum. Kral genç adama döner: at göz ucuyla krala bakar.
 2 G02 "niye diktiler": gözüne dalarız; bebeğinde beyaz at (sağrısında mızrak). "Adak mı": altın defne. "savaş makinesi mi?": defne düşer, kapak açılır, içeride gözler. Kral gözünü kırpar.
 3 G03 "Soru doğruydu": üçü bir karede, at ortada, suçüstü yakalanmış gibi masum.
 4 G03 "Yanlış adama sordu": genç adamın yüzü; dudağından çıkan altın iplik ucunda ışıkla kadrajdan taşar, susunca dudaktan kopup söner. G04 çözülen İKİ el kalkar.
 5 G04 İMZA: iki el gökte, gün geceye döner, yıldızlar parmaklarının arasında yanar. "ortaya çıkaracağım": yenler sıyrılır, iki bilekte ip izi. "yemin": yıldızlar ipliklerle parmaklarına bağlıdır; eller inince yıldızlar da iner.
 6 G05-06 yıldızlar altın gemi olur; altın tiyatro (s_G_altin): gemiler, Pallas heykeli, şimşek, kapı, şapkalar.
 7 geri çekilince bütün bunun KRALIN GÖZ BEBEĞİNDE olduğunu görürüz (s_G_goz). Ten mine beyazı; altın yalnız kapağın kenarında. Kırpar, altın söner.
 8 G07 genç adamın kapalı ağzı; "içeri": netlik arkasındaki inik parmaklığa kayar, "demedi": ağzına döner.
 9 G08 "Alamazsınız" (s_G_tablo): iplik kulaktan kulağa krala ve atın boynuna, öteki ucu kapıya; iki uç aynı anda bağlanır, parmaklık kalkar."""
from motor import *
from zaman import A, Z
import portre as PO, masal as MS, oyun as O, at_goz
from at import at
from at_kapak import mizrak
from kapi import kapi
from s_G_set import *
from s_G_goz import *
from s_G_el import el as el_koy, uc_, yildiz, gok, YILDIZ, _yer as el_yer
import s_G_altin as AL, s_G_tablo as TB
from delik import delik_goz
_kf0, _yol0, _yol30 = kf, yol, yol3
def kf(t, L, *a): return _kf0(t, dz(L), *a)
def yol(t, L, *a): return _yol0(t, dz(L), *a)
def yol3(t, L): return _yol30(t, dz(L))
def gec(t, L, *a): return O.gec(t, dz(L), *a)
us_ = lambda t, a, b: kis((t-a)/max(1e-6, b-a))
SOL, SAG = at_goz.SOL, at_goz.SAG; MASUM = (.25, -1.); B_AT = (.42, -.62)      # atın masum bakışı; kralın ata bakışı
# ---------- anlar (adları ses okuyor: tSAV, tGOG, tIN, tG7, tIPG, tIPB)
tG, tH = Z['SAHNE']['G'], Z['SAHNE']['H']; tKR, tSO, tG2, tATI, tNIY, tADA, tSAV = A('G01@kral'), A('G01@sordu'), A('G02'), A('G02@atı'), A('G02@niye'), A('G02@Adak'), A('G02@savaş')
tKIR = A('G02$')+.04; tG3, tYAN, tSOR = A('G03'), A('G03@Yanlış'), A('G03@sordu'); tG4, tCOZ, tGOG, tKAL, tNEY, tSAK, tORT, tCIK, tYEM, tG4s = A('G04'), A('G04@çözülen'), A('G04@göğe'), A('G04@kaldırdı'), A('G04@Neyi'), A('G04@saklıyorlarsa'), A('G04@ortaya'), A('G04@çıkaracağım'), A('G04@yemin'), A('G04$')
tG5b = A('G05'); tIN = tG4s+.06; tG7, tICE, tDEM, tG8 = A('G07'), A('G07@içeri'), A('G07@demedi'), A('G08'); tDAL0, tDAL1 = tNIY+.02, max(tNIY+.70, tADA-.34)
tCEK0 = min(A('G06@kazanırsınız')+.32, tG7-1.05)      # göz bebeğinden çıkış (şapkalar en tepedeyken)
tK3, tKY, tGOK, tK7, tTAB = tKIR+.10, tYAN-.06, tGOG+.17, tG7+.13, min(A('G07$')+.39, tG8-.36)                              # kesmeler: kapalı kapakta, yanlış adama, göğe, kapalı kapakta, tabloya
tIPG, tIPB = min(tG8+.05, tH-1.4), min(max(A('G08$')+.04, tG8+1.05), tH-.95)                           # iplik ağızdan çıkar; iki ucu aynı anda bağlanır
# ---------- kameralar (her planın kendi düzleminde: ekranın ortasına gelen levha noktası ve px/birim)
def _el(k, t, g=1.6): a, b = el(t, g, 11); return k[0]+a/k[2], k[1]+b/k[2], k[2]
def kam_kral(t):                                      # 1-2: kralın düzlemi
    x, y = bebek_dunya(B_AT); s = O.sars(t, [(tSAV+.28, 5.)]); k = yol(t, [(tG, (968, 1915, 5.35)), (tDAL0, (962, 1911, 5.9), io), (tDAL1, (x+3.2, y+1., 74.), git), (tSAV-.05, (x+2.8, y+.8, 82.), io), (tSAV+.42, (x+.8, y+.3, 118.), git), (tKIR+.3, (x+.6, y+.2, 126.), io)]); k = _el(k, t); return k[0]+s[0]/k[2], k[1]+s[1]/k[2], k[2]
def kam_uclu(t): x, y, c = yol3(t, [(tK3-.1, (1068, 534, -1030)), (tKY+.2, (1084, 526, -960), io)]); a, b = el(t, 1.8, 11); return x+a, y+b, c      # 3: set birimi
def kam_genc(t): return _el(yol(t, [(tKY-.1, (1180, 1967, 4.05)), (tGOG+.2, (1183, 1962, 4.55), io)]), t)                                            # 4: genç adamın düzlemi
def kam_kapi(t): x, y, c = yol3(t, [(tK7-.1, (2150, 556, -935)), (tTAB+.2, (2068, 560, -815), io)]); a, b = el(t, 1.8, 11); return x+a, y+b, c       # 8: set birimi
# ---------- oyun: kim nereye bakar
def kral_hali(t):
    b = gec(t, [(tG, B_AT), (tSO-.04, (1., .08)), (tATI-.06, B_AT), (tG3+.30, (1., .05)), (tG5b, (1., 0.))], .13, .0, .04); eg = gec(t, [(tG, .0), (tSO-.02, .8), (tATI-.05, .1), (tG3+.32, .8), (tG5b, .3)], .32, .10, .12); kp = max(O.zarf(t, tKIR-.02, .09, .08, .16), O.zarf(t, tG7+.02, .09, .10, .16), O.kirpma(t, 2, 3.1, .16, [(tG, tG2), (tDAL0-.2, tK3+.3), (tCEK0, tK7+.6)])*.95); return b, eg, kp
def at_hali_(t): return gec(t, [(tG, MASUM), (tSO+.16, SOL), (tATI+.10, MASUM), (tG3+.86, SAG), (tCOZ+.2, (-.35, .5)), (tG7, SAG)], .10, 0, .0), O.zarf(t, tG3+.40, .10, .05, .14)
def sinon_hali(t):
    b = gec(t, [(tG, (-.35, 1.)), (tG3+.55, (-1., -.05)), (tCOZ+.20, (-.9, .75)), (tGOG-.12, (-.75, -1.)), (tG7, (-1., .05))], .16, 0, .0); kp = max(O.zarf(t, tG4-.30, .08, .03, .12), O.zarf(t, tDEM+.52, .10, .05, .16), .20*float(sg(t, tG7, tG7+.1))); return b, kp
nf = lambda t, f: .5+.5*math.sin(t*f)
def nk(t): return nf(t, 1.3) if t < tCEK0-1 else .5   # kralın nefesi (gözün içinden çıkarken tutulur)
# ---------- set: arka plan, inik parmaklık, mızraklı at
def set_arka(K, c, t, od, ac=12., karart=.74):
    k = ARKA.kam(c); F, E = levha('levha_z').ciz(k, kenar=cv2.BORDER_REFLECT_101); K[0][:] = F; K[1][:] = E; kapi(K, k, 0.); K[0][:] *= karart; K[1][..., 0] *= .8; buzla(K, coc(c, ARKA.Z, od, ac))
    if AT.var(c): b, kp = at_hali_(t); at(K, AT.kam(c), bakis=b, kirp=kp, t=t); mizrak(K, AT.kam(c), rot=-.06, golge=.35, gx=3, gy=6, gb=7); buzla(K, coc(c, AT.Z, od, ac*.42))
AO = dict(golge=.42, gx=0, gy=4, gb=16)                # temas karanlığı (düşen gölge değil)
def isik(K, t, lx, par=.30): isikla(K, t, lx, -.45, guc=.85, altin=.95, cam=.4); return parla(K[0], .86, 14, par)
# ---------- ağızdaki iplik: ucunda ışıkla kadrajdan taşar; susunca dudaktan kopup söner
def ipek(K, kam, t, u, kop=0., yuk=-70., tohum=0.):
    """u 0..1: ucu ne kadar gitti; kop 0..1: dudaktan koptu, kopan uç uzaklaşırken söner"""
    if u <= .004 or kop >= 1: return
    x, y, q = PO.yeri('sinon', 'dudak', kam=kam); x0, y0 = x-2.0*q, y+.6*q; L = x0+150; s = np.linspace(0, 1, 220); a = np.minimum(1, s*3.2)**1.3; X = x0-s*L+10*np.sin(s*9-t*1.6)*a; Y = y0+yuk*np.sin(s*1.45)+(44*np.sin(s*8.6-t*2.3+tohum)+13*np.sin(s*17-t*3.4+tohum*2))*a; P = np.stack([X, Y], 1)*S; k0 = kop**1.25*.95
    TB.tel(K, TB.pay(P, k0, u), np.linspace(1.05, .85, 220)[:max(1, len(TB.pay(P, k0, u)))]*4.4*S, a=1-float(sg(kop, .35, 1.)), uc=(.3 if kop <= 0 else .05, .6), E=False)
    if u < 1: isik_noktasi(K[0], *(P[int(u*219)]/S), 19, 1.2)
    if kop > 0: j = int(k0*219); isik_noktasi(K[0], *(P[j]/S), 13, 1.1*(1-kop)); O.kivilcim(K[0], (960., 540., 1.), *(P[2]/S), t, t-kop*.7, n=9, hiz=120, r=2., tohum=4)
# ---------- 1-2: kralın yüzü ve gözü
def kral_kare(t):
    k = kam_kral(t); c = KRAL.geri(k); b, eg, kp = kral_hali(t); K = kara(); n = nk(t)
    if k[2] < 34: set_arka(K, c, t, 0., 11.)
    if k[2] < 62: PO.priamos(K, kam=k, bakis=b, agiz=PO.soz_agzi(t, 'G02'), kirp=kp, bas=eg, nefes=n, **AO)
    if k[2] > 6.6:
        q = float(sg(t, tSAV-.05, tSAV+.45)); ic0 = (1866+(1960-1866)*q, 2978+22*q, .86+.81*q); kral_goz(K, k, b, kp, (lambda p: ic_at(p, t)), ic0, bas=eg, nefes=n); goz_cizgi(K, k, b[1], kp, 0., eg, n, 0., t)
    return isik(K, t, kf(t, [(tG, .4), (tSO, -.3), (tDAL1, 0.)]))
def ic_at(kp, t):
    """kralın göz bebeğindeki at"""
    K = kara(); d = np.sqrt(((xx-W/2)/W)**2+((yy-H/2)/H)**2)[..., None]; K[0][:] = np.array((.080, .042, .030), f32)*(1.25-d); df = us_(t, tADA-.12, tSAV-.18); du = us_(t, tSAV-.06, tSAV+.55); m = (1866, 3010)
    if df > 0 and du < 1:                            # adak: altın defne
        for s in (-1, 1):
            q = dict(x=1866+s*400, y=3960, sc=2.15, merkez=m)
            MS.ciz(K, 'm_defne', kp, df, sx=-1. if s > 0 else 1., rot=0, ortu=0, **q) if du <= 0 else MS.ciz(K, 'm_defne', kp, 1., sx=-1. if s > 0 else 1., rot=s*.9*gir(du), a=1-du, x=q['x']+s*160*gir(du), y=3960+900*gir(du), sc=2.15, merkez=m)
    ac = max(0., O.vur(t, tSAV+.10, .32, .06, .12))*.66; at(K, kp, bakis=MASUM if t < tSAV-.05 else (-.2, 1.), ac=ac, t=t)      # kapak açılır; at kendi karnına bakar
    g = float(sg(t, tSAV+.26, tSAV+.50))
    if g > 0: b = gec(t, [(tSAV, (-.9, .1)), (tSAV+.62, (.8, .1)), (tKIR-.32, (0., -.1))], .10, 0, 0); delik_goz(K, kp, [(1962, 3020, 46, .06, 52), (1908, 3104, 34, .12, 40), (2050, 3046, 32, -.06, 38)], b, [1-g, 1-float(sg(t, tSAV+.40, tSAV+.6)), 1-float(sg(t, tSAV+.52, tSAV+.7))], 1., ac=ac)
    mizrak(K, kp, rot=-.06); isikla(K, t, -.2, -.6, guc=.5); return K
# ---------- 3: üçü bir karede
def uclu_kare(t):
    c = kam_uclu(t); K = kara(); set_arka(K, c, t, 900., 9.); b, eg, kp = kral_hali(t); sb, sk = sinon_hali(t); bl = coc(c, 0, 900., 5.)
    sinon(K, SIN.kam(c), sb, sk, 0., nefes=nf(t, 1.6), bul=bl, **AO); PO.priamos(K, kam=KRAL.kam(c), bakis=b, kirp=kp, bas=eg, nefes=nk(t), bul=bl, **AO); return isik(K, t, .2)
# ---------- 4: genç adam, iplik, çözülen eller
def eller_on(t):
    """önünde kalkan iki el: (x, y, ölçek, dönme, yen, kapan, ayna)"""
    o = []
    for x, sc, r, g, y1, ay in ((792, 2.28, -.12, .10, 908, True), (452, 2.62, .12, 0., 822, False)):
        y = kf(t, [(tCOZ-.06+g, 1800.), (tCOZ+.50+g, y1, cik), (tGOG-.05+g*.3, y1+26., io), (tGOK+.02, 1080-224*sc, gir)]); o.append((x+8*math.sin(t*1.1+g*30), y+6*math.sin(t*1.7+g*20), sc, r+.03*math.sin(t*1.3+g*9), 0., kf(t, [(tCOZ+g, .75), (tCOZ+.62+g, .10, io), (tGOG+.1, -.4)]), ay))
    return o
def genc_kare(t):
    k = kam_genc(t); c = SIN.geri(k); K = kara(); set_arka(K, c, t, 0., 11.); K[0][:] *= .80; sb, sk = sinon_hali(t); sinon(K, k, sb, sk, 0., nefes=nf(t, 1.6), **AO); ipek(K, k, t, float(us_(t, tSOR-.06, tSOR+.86)**.85), us_(t, tG4-.02, tG4+.62))
    if t > tCOZ-.1:
        E_ = eller_on(t+.5/30); G_ = eller_on(t-.5/30)
        for h, a, b in zip(eller_on(t), E_, G_): el_koy(K, *h[:6], t, ayna=h[6], bul=min(5., abs(a[1]-b[1])*.035), **AO)
    return isik(K, t, .45, .22)
# ---------- 5: iki el gökte
def eller_gok(t):
    o = []
    for x, y1, sc, r, g, ay in ((1262, 628, 2.95, -.09, .09, True), (668, 566, 3.45, .05, 0., False)):
        y = kf(t, [(tGOK-.12+g*.5, 1760.), (tGOK+.40+g, y1-22., cik), (tKAL+.75+g, y1+6., io), (tCIK-.1, y1-6., io), (tCIK+.4, y1-26., io), (tYEM, y1-30., io), (tIN, y1-18., io), (tIN+.42+g*.4, y1+1350., gir)]); s = sc*kf(t, [(tGOK, .95), (tNEY, 1.), (tCIK, 1.03), (tIN, 1.03)])
        yen = O.vur(t, tCIK+.02+g, .30, .04, .10); kap = kf(t, [(tGOK, -.2), (tGOK+.5, -.6), (tNEY, -1.), (tCIK, -.95), (tYEM, -.8), (tYEM+.35, .35), (tIN, .55)]); o.append((x+7*math.sin(t*.9+g*30), y+6*math.sin(t*1.2+g*20), s, r+.018*math.sin(t*.8+g*40), yen, kap, ay))
    return o
SABIT = [(668, 556, 3.55, .05, False), (1262, 618, 3.04, -.09, True)]                                    # yıldızların gökte durduğu yer: ellerin duruşuna göre
YER_ = sorted([(el_yer((a, b), *SABIT[h][:4], SABIT[h][4]), s, h, f) for h in (0, 1) for a, b, s, f in YILDIZ], key=lambda q: q[0][0])      # soldan sağa altı yıldız
GEMI_ = sorted(range(len(AL.FILO)), key=lambda j: AL.FILO[j][1])                                        # soldan sağa altı gemi
def yildizlar(K, t, H_):
    F = K[0]; k3 = AL.kam3(t)
    for i, ((px, py), s, h, f) in enumerate(YER_):
        t0 = tNEY+.05+i*max(.10, (tORT-tNEY)/7.); g = O.vur(t, t0, .16, 0, .5)
        if g <= 0: continue
        d = float(io(us_(t, tIN+.04*i, tG5b-.06+.03*i))); j = GEMI_[i]; hx, hy = AL.FILO[j][1], 588.-500*AL.gemi_yeri(j, tG5b)[2]; tx, ty = (hx+AL.X0-960-k3[0])*k3[2]+960, (hy-k3[1])*k3[2]+540; q = px+(tx-px)*d, py+(ty-py)*d      # gökte sabit durur; eller inince ipliklerle geminin direğine iner
        if tYEM-.05 < t < tIN+.5:                    # iplik: parmak ucundan yıldıza
            x, y, sc, r, _, kap, ay = H_[1-h]; u = us_(t, tYEM-.05+.04*i, tYEM+.22+.04*i); c = uc_(f, x, y, sc, r, kap, t, ay); P = TB.yay_(np.array(c)*S, np.array(q)*S, (10+24*d)*S); n = len(P); cizgi(F, P[:max(2, int(n*u))], 2.8*S, ALTIN, .95*(1-us_(t, tIN+.25, tIN+.5)), E=K[1])
        yildiz(F, *q, 14*s*(1-.35*d), g*(1-us_(t, tG5b+.10, tG5b+.45)), .35+i*.4, t)
def gok_kare(t):
    if t >= tIN+.50: K = [altin_kare(t), np.zeros((H, W, 3), f32)]; yildizlar(K, t, eller_gok(t)); return K[0]      # yıldızlar gemilerin direğinde söner
    gk = float(sg(t, tNEY-.55, tSAK+.55)); z = kf(t, [(tGOK, 3.12), (tIN, 3.36)]); K = list(gok((kf(t, [(tGOK, 1238.), (tIN, 1222.)]), 886., z), gk)); isikla(K, t, .3, -.6, guc=.9*(1-.6*gk), altin=1., cam=.5*(1-.5*gk)); H_ = eller_gok(t)
    if t > tIN+.05: g = float(sg(t, tIN+.05, tIN+.50)); K[0] = K[0]*(1-g)+altin_kare(t)*g
    if t > tNEY-.1: yildizlar(K, t, H_)
    if t < tIN+.5:
        for h, a, b in zip(H_, eller_gok(t+.5/30), eller_gok(t-.5/30)): el_koy(K, *h[:6], t, ayna=h[6], bul=min(5., abs(a[1]-b[1])*.03), golge=.30, gx=0, gy=5, gb=20)
        isikla(K, t, .3, -.6, guc=.22, altin=.6, cam=0)
    return parla(K[0], .84, 16, .35*(1-float(sg(t, tIN+.05, tIN+.50))))
# ---------- 6-7: altın tiyatro ve göz bebeğinden çıkış
def altin_kare(t):
    K = AL.altin(AL.kam3(t), t); isikla(K, t, -.1, -.5, guc=.6, cam=.15); return yolbul(parla(K[0], .76, 18, .42), AL.kam3, t, 30, .5)
def cikis_kam(t): x, y = bebek_dunya((1., 0.), .3, .5); return yol(t, [(tCEK0, (x, y, ZTAM)), (tCEK0+.42, (x-4.2, y+.9, 51.), lambda u: git(u, 1.8)), (tK7+.2, (x-4.0, y+.9, 44.), io)])
def cikis_kare(t):
    k = cikis_kam(t)
    if k[2] >= ZTAM*.97: return altin_kare(t)
    K = kara(); b, _, kp = kral_hali(t); eg = .3
    if k[2] < 62: PO.priamos(K, kam=k, bakis=(1., 0.), bas=eg, nefes=.5)
    g = float(sg(k[2], 120, 225)); kral_goz(K, k, (1., 0.), kp, (lambda p: AL.altin(p, t)), AL.kam3(t), bas=eg, nefes=.5, cam=float(1-sg(k[2], 60, 225))); goz_cizgi(K, k, 0., kp, 0., eg, .5, 1-g, t); isikla(K, t, -.2, -.5, guc=.6, cam=.3); return parla(K[0], .84-.08*g, 14+4*g, .30+.12*g)
# ---------- 8: genç adam ve arkasındaki kapı
def kapi_kare(t):
    c = kam_kapi(t); od = kf(t, [(tK7, 0.), (tICE-.02, 0.), (tICE+.30, 3000.), (tDEM-.04, 3000.), (tDEM+.26, 0.)], git); K = kara(); set_arka(K, c, t, od, 12., kf(t, [(tICE, .74), (tICE+.3, .98), (tDEM, .98), (tDEM+.3, .74)])); sb, sk = sinon_hali(t); ks = SIN.kam(c); sinon(K, ks, sb, sk, 0., nefes=nf(t, 1.6), bul=coc(c, 0, od, 9.), **AO)
    ipek(K, ks, t, 1., us_(t, tK7+.26, tK7+.96), -30., 2.); return isik(K, t, kf(t, [(tK7, -.2), (tTAB, .3)]), .24)
# ---------- kare
def kare(t, don=None):
    if t < tK3: F = yolbul(kral_kare(t), kam_kral, t, 30, .5)
    elif t < tKY: F = uclu_kare(t)
    elif t < tGOK: F = genc_kare(t)
    elif t < tG5b+.46: F = gok_kare(t)
    elif t < tCEK0: F = altin_kare(t)
    elif t < tK7: F = yolbul(cikis_kare(t), cikis_kam, t, 30, .5)
    elif t < tTAB: F = kapi_kare(t)
    else: F = parla(TB.tablo(t)[0], .86, 14, .30)
    return bitir(F, int(t*30), ken=1.)
