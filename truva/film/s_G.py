"""G: Kralın sorusu. Kapan kuruluyor: doğru soru yanlış adama sorulur, cevap altındır, sonunda herkes kapıya bakar.
Tek set (s_G_set: perspektifli kamera): solda kral, arkada ortada dev at, sağda genç adam; ONUN ARKASINDA hep bulanık duran şehir kapısı.
G01 beyazdan geri çekiliş. Kral ata bakar: at masum. Kral genç adama döner: at göz ucuyla krala bakar.
G02 kral sorar, gözüne dalarız: bebeğinde beyaz at. "Adak mı": çevresine altın defne. "savaş makinesi mi?": altın düşer, kapak açılır, içeride gözler. Kral gözünü kırpar: at yine masum.
G03 üçü bir karede. "Yanlış adama": kral bulanıklaşır, genç adam netleşir; atın gözü de ona kayar. Ağzının köşesinde altın ipliğin ucu bekler.
G04 İMZA: el göğe kalkar, gün geceye döner, yıldızlar parmaklarının arasında yanar. "ortaya çıkaracağım": yen sıyrılır, ip izi çıkar. "yemin": yıldızlar ipliklerle parmaklarına bağlıdır; el inince yıldızlar da iner.
G05 yıldızların indiği yerde altın gemiler; giderler, dönerler, kararır, herkes uyuklar, karanlıktan burun dalar. G06 altın tiyatro (s_G_altin). "siz kazanırsınız": şehir taçlanır; geri çekilince bütün bunun KRALIN GÖZ BEBEĞİNDE olduğunu görürüz.
G07 kral gözünü kırpar, altın söner. Genç adamın kapalı ağzı; netlik arkasındaki kapıya kayar, geri döner: demedi.
G08 "Alamazsınız": iplik ağzından çıkar, boyunların arkasından geçer; önce kral, sonra herkes kapıya döner; en son atın gözü. Bir tek o bakmaz."""
from motor import *
from zaman import A, Z
import portre as PO, masal as MS, oyun as O, at_goz
from at import at
from s_G_set import *
from s_G_goz import *
from s_G_el import el as el_koy, uc_, yildiz, gok, YILDIZ, _yer as el_yer
import s_G_altin as AL
SOL, SAG = at_goz.SOL, at_goz.SAG; MASUM = (.45, -.55)
# ---------- anlar
tG, tH = Z['SAHNE']['G'], Z['SAHNE']['H']; tKR, tSO, tG2, tATI, tNIY, tADA, tSAV = A('G01@kral'), A('G01@sordu'), A('G02'), A('G02@atı'), A('G02@niye'), A('G02@Adak'), A('G02@savaş')
tKIR = A('G02$')+.04; tG3, tYAN, tSOR = A('G03'), A('G03@Yanlış'), A('G03@sordu'); tG4, tCOZ, tGOG, tKAL, tNEY, tSAK, tORT, tCIK, tYEM, tG4s = A('G04'), A('G04@çözülen'), A('G04@göğe'), A('G04@kaldırdı'), A('G04@Neyi'), A('G04@saklıyorlarsa'), A('G04@ortaya'), A('G04@çıkaracağım'), A('G04@yemin'), A('G04$')
tCEK0, tCEK1 = A('G06@kazanırsınız')+.12, A('G06$')+.50; tG7, tICE, tDEM, tG8 = A('G07'), A('G07@içeri'), A('G07@demedi'), A('G08'); tDAL0, tDAL1 = tNIY+.02, max(tNIY+.75, tADA-.30)
tSAVR = tGOG+.06; tIN = tG4s+.06                      # gökyüzüne savrulma; elin inişi
# ---------- set kamerası
GOZ_SET = lambda b, z, dx=0., dy=0.: KRAL.geri((bebek_dunya(b)[0]+dx, bebek_dunya(b)[1]+dy, z))
B_AT = (.42, -.62)                                    # kralın ata bakışı
def kam(t):
    if t < tG4s:
        L = [(tG, (907, 1833, 610)), (tG+.10, (907, 1800, 600), io), (tKR+.25, (840, 560, -840), lambda u: cik(u)**1.0, 900), (tG2, (800, 548, -900), io), (tDAL0, (770, 540, -850), io), (tDAL1, GOZ_SET(B_AT, 74., 3.2, 1.0), git), (tSAV-.05, GOZ_SET(B_AT, 82., 2.8, .8), io), (tSAV+.40, GOZ_SET(B_AT, 118., .8, .3), git), (tKIR+.20, GOZ_SET(B_AT, 126., .6, .2), io), (tG3+.20, (1075, 548, -1010), git), (tYAN-.12, (1090, 545, -985), io), (tYAN+.52, (1585, 555, -850), git, 0), (tG4, (1600, 560, -800), io), (tCOZ+.1, (1600, 560, -770), io), (tGOG-.02, (1590, 540, -790), io), (tGOG+.62, (1590, -3400, -790), git)]
    else:
        s_ = min(tG8+.05, tDEM+.95); L = [(tCEK1, GOZ_SET((1., 0.), 8.4, 1., 6.)), (tG7+.42, GOZ_SET((1., 0.), 7.6, 1., 8.), io), (tG7+.98, (2010, 560, -880), git), (tDEM, (2000, 562, -860), io), (tG8+.02, (1930, 566, -760), io), (tG8+.62, SON, git), (tH, (SON[0]+14, SON[1]-4, SON[2]+16), io)]
    x, y, c = yol3(t, L); a, b = el(t, 2.4, 11); q = O.sars(t, [(tSAV+.30, 5.)]); g = min(1.6, F0/max(1., -c)) if c < 0 else 1.; return x+(a+q[0])/g, y+(b+q[1])/g, c
SON = (1800., 455., -1760.)
def odak_uzak(t): return kf(t, [(tG, 900.), (tKR-.1, 900.), (tKR+.35, 0.), (tG3+.1, 0.), (tG7+.9, 0.), (tICE-.02, 0.), (tICE+.26, 3000.), (tDEM-.04, 3000.), (tDEM+.24, 0.)], git)
# ---------- oyun: kim nereye bakar
def kral_hali(t):
    b = O.gec(t, [(tG, B_AT), (tSO-.04, (1., .08)), (tATI-.06, B_AT), (tYAN-.06, (1., .05)), (tG5b, (1., 0.)), (tW[0], (1., -.62))], .13, .0, .04); eg = O.gec(t, [(tG, .0), (tSO-.02, .9), (tATI-.05, .1), (tYAN-.02, .95), (tG5b, .3), (tW[0], -.35)], .32, .10, .12); kp = max(O.zarf(t, tKIR-.02, .09, .05, .16), O.zarf(t, tG7+.03, .08, .06, .15), O.kirpma(t, 2, 3.1, .16, [(tDAL0-.2, tG3+.3), (tCEK0, tG7+.6)])*.95); return b, eg, kp
def at_hali_(t): return O.gec(t, [(tG, MASUM), (tSO+.16, SOL), (tATI+.10, MASUM), (tYAN+.14, SAG), (tG4, (-.2, .3)), (tW[-1]+.22, (1., -.1))], .10, 0, .0), max(O.zarf(t, tG3+.42, .10, .05, .14), O.zarf(t, tG+.45, .02, .22, .16)*.0)
def sinon_hali(t):
    b = O.gec(t, [(tG, (-.35, 1.)), (tSOR-.10, (-1., -.05)), (tG4+.05, (-.35, 1.)), (tGOG-.12, (-.6, -1.)), (tG4s, (-1., .05)), (tG8+.55, (-.75, .55))], .16, 0, .0); ag = PO.soz_agzi(t, 'G08')*.7; kp = max(O.zarf(t, tG4-.35, .08, .03, .12), O.zarf(t, tDEM+.42, .10, .05, .16), O.zarf(t, tG8+.98, .10, .10, .2)*.6); return b, ag, kp
tG5b = A('G05')
# ---------- kalabalık (G08): (baş, gövde ya da None, X, Y boyun, Z, boy, son dönme, ilk hâli aynalı mı)
KALA = [('l_kisi_10', 'l_kisi_10', 1140, 560, 560, 3.5, .10, 1), ('l_kisi_11', 'l_kisi_11', 2080, 640, 420, 3.5, .10, 1), ('l_kisi_19', None, 2390, 560, 640, 3.6, -.22, 1), ('l_kisi_09', 'l_kisi_09', 2370, 800, 60, 3.2, .06, 1), ('l_kisi_18', 'l_kisi_18', 2760, 740, 260, 3.4, -.62, 1), ('l_kisi_04', None, 2960, 560, 760, 3.7, -.05, 1), ('l_kisi_15', 'l_kisi_15', 3070, 830, 20, 3.2, .02, 1)]
N_ = len(KALA)+1; _w0, _w1 = tG8+.50, min(max(A('G08$')+.28, tG8+1.2), tH-.72); tW = [_w0+(_w1-_w0)*i/(N_-1) for i in range(N_)]      # iplik kimin boynundan ne zaman geçer: 0 kral, sonra KALA sırası
SIRA_ = [0, 1, 2, 3, 4, 5, 6]
def ipl(K, P, k, a=1., t=0.):
    """kalabalığın ipliği: ince koyu gölge, altın, üstünde ışık (ekran noktaları, gerçek px)"""
    F, E = K; cizgi(F, P, k*1.7, (.05, .06, .10), a*.55, golge=.3); cizgi(F, P, k, ALTIN, a, E=E); cizgi(F, P+(0, -k*.22), k*.34, (.75, .93, 1.), a*.8); return K
def yayli(A_, B_, sark, n=26): u = np.linspace(0, 1, n)[:, None]; return np.asarray(A_)+(np.asarray(B_)-A_)*u+np.array((0., 1.))*4*u*(1-u)*sark
def ekr(c, X, Y, Z): s = F0/max(30., Z-c[2]); return np.array(((X-c[0])*s*S+W/2, (Y-c[1])*s*S+H/2))
def kisi_yeri(i, t): ad, gv, X, Y, Z, b, r, m = KALA[i]; f = i*1.9; g = O.vur(t, tW[i+1]-.02, .26, .10, .14); return X+3*math.sin(t*.7+f)+16*g, Y+4*math.sin(t*1.15+f)-22*g, Z
def kalabalik(K, c, t, od):
    # ipliğin düğümleri: kral boynu, genç adamın ağzı, sonra kalabalık, sonra kapı
    x, y, z = SIN.kam(c); dudak = np.array(PO.yeri('sinon', 'dudak', kam=(x, y, z))[:2])*S; ense = ekr(c, 1800, 735, 0); kral = ekr(c, KRAL.X-20, KRAL.Y+262, 0); kapi = ekr(c, ARKA.X+(2655-ARKA.lx)*ARKA.b, ARKA.Y+(1700-ARKA.ly)*ARKA.b, ARKA.Z)
    bo = [ekr(c, X, Y+44, Z_) for X, Y, Z_ in (kisi_yeri(i, t) for i in range(len(KALA)))]; ip_ = [ense]+bo+[kapi]; ts = [tW[0]+.05]+tW[1:]+[tW[-1]+.20]; tit = 5*math.exp(-5*max(0, t-tW[-1]-.2))*math.sin(t*50)*(t > tW[-1]+.2); ger = float(sg(t, tW[-1]+.05, tW[-1]+.40)); olc = F0/(-c[2]); k = 5.2*S*(olc/.57)**.5
    def bag(j):                                      # j. bağ: düğüm j -> j+1, görünen payı ve noktaları
        u = us_(t, ts[j]-.02, ts[j+1]); P = yayli(ip_[j], ip_[j+1], ((46 if j < len(KALA) else 60)*(1-.75*ger)+tit)*S*olc/.57); return u, P
    for i in sorted(range(len(KALA)), key=lambda i: -KALA[i][4]):
        ad, gv, _, _, _, b, r, m = KALA[i]; X, Y, Z_ = kisi_yeri(i, t); s = F0/(Z_-c[2]); hb = parca(ad+'_bas' if os.path.exists(f'{KLASOR}/{ad}_bas.png') else ad); mil = hb.mil if ad != 'l_kisi_19' else (2880., 3190.); kb = (mil[0]+(c[0]-X)/b, mil[1]+(c[1]-Y)/b, b*s); bl = coc(c, Z_, od, 11.)
        if gv: koy(K, gv, kam=kb, golge=.35, bul=bl)
        for j in (i, i+1):                           # önceki bağın sonu, sonraki bağın başı: başın ARKASINDAN geçer
            u, P = bag(j)
            if u > 0: n = len(P); q = P[:max(2, int(round(n*u)))] if u < 1 else P; q = q[n//2-1:] if j == i else q[:n//2+1] if j < len(KALA) else q; ipl(K, q, k) if len(q) > 1 else None; (isik_noktasi(K[0], *(P[min(n-1, int(n*u))]/S), 16, 1.) if 0 < u < 1 and (j == i) == (u > .5) or 0 < u < 1 and j == len(KALA) else None)
        v = O.donus(t, tW[i+1]-.03, -1 if m else 1, 1, .20); gz = us_(t, tW[i+1]-.12, tW[i+1]-.04); bak_ = (-1., .10) if not v[2] else (1., -.55); bak_ = (-1+.9*gz, .1-.3*gz) if not v[2] else bak_; kp = O.kirpma(t, i, 2.7, .15, [(tW[i+1]-.3, tH)]); don_ = r*(1. if v[2] > .5 else -.35)+.02*math.sin(t*.9+i)
        kisi_bas(K, ad, mil[0], mil[1], kb, rot=don_, bakis=bak_, kirp=kp, sas=.5*float(sg(t, tW[i+1], tW[i+1]+.15)), ayna=v[0], sx=v[1], golge=.3, bul=bl)
    return dudak, kral, kapi, k
us_ = lambda t, a, b: kis((t-a)/max(1e-6, b-a))
# ---------- set karesi
def set_kare(t, c=None, altin_goz=0.):
    c = c or kam(t); od = odak_uzak(t); lx = kf(t, [(tG, .5), (tSO, -.4), (tG3, .2), (tYAN, .5), (tG7, -.3), (tG8, .3), (tH, .6)]); kk = KRAL.kam(c); yakin = kk[2] > 15 and c[2] < 0; b_, eg, kp = kral_hali(t); K = kara()
    if not yakin:
        K = levha('levha_z').ciz(ARKA.kam(c), kenar=cv2.BORDER_REFLECT_101); K[0][:] *= .74; buzla(K, coc(c, ARKA.Z, od))
        if AT.var(c): ab, ak = at_hali_(t); at(K, AT.kam(c), bakis=ab, kirp=ak); buzla(K, coc(c, AT.Z, od))
    kalab = t > tG8-.05; bk = coc(c, 0, od)
    if c[2] < -150 or yakin:
        ip0 = us_(t, tG8+.18, tW[0]+.02)
        if not yakin and (SIN.X-c[0])*F0/(-c[2]) < 1650:
            sb, ag, sk = sinon_hali(t); ks = SIN.kam(c)
            if kalab: koy(K, 'l_sinon_govde', kam=ks, bul=bk)
            if kalab: dudak, kral, kapi, k = kalabalik(K, c, t, od)
            PO.sinon(K, kam=ks, bakis=sb, agiz=ag, kirp=sk, nefes=.5+.5*math.sin(t*1.6), gulus=.35*float(sg(t, tG8+1.15, tG8+1.5))*0, golge=.35, bul=bk); iplik_ucu(K, ks, t)
            if kalab and ip0 > 0: P = yayli(dudak, kral, 26*S); n = len(P); ipl(K, P[:max(2, int(n*ip0))], k)
        if kk[2] > 5 or (KRAL.X-c[0])*F0/(-c[2]) > -1500:
            koy(K, 'l_priamos_govde', kam=kk, bul=bk) if kalab else None; PO.priamos(K, kam=kk, bakis=b_, agiz=PO.soz_agzi(t, 'G02') if t < tG3 else 0., kirp=kp, bas=eg, nefes=.5+.5*math.sin(t*1.3), golge=.35, bul=bk)
            if kk[2] > 6.5: goz_ici(K, kk, t, b_, kp, eg, altin_goz)
    isikla(K, t, lx, -.45, guc=.85, altin=.95, cam=.5); F = K[0]
    if altin_goz > 0: g = altin_goz; F *= 1-(1-np.array((.62, .92, 1.10), f32))*g
    F = parla(F, .86, 14, .30); g = kf(t, [(tG, 1.), (tG+.04, 1.), (tG+.34, 0.)]); return O.ortu(F, g, (.95, .93, .94)) if t < tG+.4 else F
def iplik_ucu(K, ks, t):
    """ağzının köşesinde bekleyen altın iplik ucu"""
    u = float(sg(t, tSOR-.02, tSOR+.30))*(1-float(sg(t, tCOZ, tCOZ+.3))) if t < tG4s else 1.-float(sg(t, tDEM+.05, tDEM+.42)) if t < tG8 else 0.
    if u <= 0: return
    x, y, q = PO.yeri('sinon', 'dudak', kam=ks); L = q*(16*u); w = math.sin(t*3.1)*.12; P = [(x+q*3.0, y+q*1.0), (x-L*.15, y+q*1.6), (x-L*.55, y+q*(2.6+3*w)), (x-L*.92, y+q*(.2+5*w)), (x-L*.98, y-q*(3.2*u-3*w)), (x-L*.70, y-q*3.6*u)]; iplik(K, P, 0, .999, max(2., q*.62), t, 1., uc_isik=.35)
# ---------- kralın göz bebeği
def ic_at(kp, t):
    K = kara(); d = np.sqrt(((xx-W/2)/W)**2+((yy-H/2)/H)**2)[..., None]; K[0][:] = np.array((.080, .042, .030), f32)*(1.25-d); df = us_(t, tADA-.12, tSAV-.18); du = us_(t, tSAV-.06, tSAV+.55); m = (1866, 3010)
    if df > 0 and du < 1:                            # adak: altın defne
        for s in (-1, 1):
            q = dict(x=1866+s*400, y=3960, sc=2.15, merkez=m)
            MS.ciz(K, 'm_defne', kp, df, sx=-1. if s > 0 else 1., rot=0, ortu=0, **q) if du <= 0 else MS.ciz(K, 'm_defne', kp, 1., sx=-1. if s > 0 else 1., rot=s*.9*gir(du), a=1-du, x=q['x']+s*160*gir(du), y=3960+900*gir(du), sc=2.15, merkez=m)
    ac = O.vur(t, tSAV+.12, .34, .06, .12)*.62*(t < tKIR+.10); at(K, kp, bakis=(-.2, -.9) if t < tSAV-.05 else BIZ_, ac=max(0., ac), gozler=float(sg(t, tSAV+.30, tSAV+.62))*(t < tKIR+.10), t=t); isikla(K, t, -.2, -.6, guc=.5); return K
BIZ_ = at_goz.BIZ
def goz_ici(K, kk, t, b_, kp, eg, altin_goz):
    if t < tG3+1.5: q = float(sg(t, tSAV-.05, tSAV+.45)); ic0 = (1866+(1960-1866)*q, 3010-10*q, .92+.75*q); kral_goz(K, kk, b_, kp, (lambda p: ic_at(p, t)), ic0, bas=eg, nefes=.5+.5*math.sin(t*1.3), bul=0)
    elif t < tG7+.10: kral_goz(K, kk, b_, kp, (lambda p: AL.altin(p, min(t, tCEK1+.4))), AL.kam3(t), bas=eg, nefes=.5+.5*math.sin(t*1.3), cam=float(1-sg(kk[2], 60, 225)), sicak=.8*altin_goz, uzak=True)
# ---------- göz bebeğinden çıkış: altın tiyatro kareyken kralın gözüne dönüşür
def cikis_kam(t):
    b = (1., 0.); x, y = bebek_dunya(b, .3, .5+.5*math.sin(t*1.3)); c1 = KRAL.kam(kam(tCEK1)); u = us_(t, tCEK0, tCEK1); z = ZTAM*(c1[2]/ZTAM)**(io(u)*.55+git(u, 1.7)*.45); r = c1[2]/ZTAM; v = math.log(z/ZTAM)/math.log(r); w = (1-r**(-v))/(1-1/r); return x+(c1[0]-x)*w, y+(c1[1]-y)*w, z
def cikis_kare(t):
    k = cikis_kam(t)
    if k[2] >= ZTAM*.97: return altin_kare(t)
    c = KRAL.geri(k)
    if k[2] < 15: return set_kare(t, c, 1.)
    K = kara(); b_, eg, kp = (1., 0.), .3, 0.; nf = .5+.5*math.sin(t*1.3)
    if k[2] < 62: PO.priamos(K, kam=k, bakis=b_, bas=eg, nefes=nf)
    kral_goz(K, k, b_, kp, (lambda p: AL.altin(p, t)), AL.kam3(t), bas=eg, nefes=nf, cam=float(1-sg(k[2], 60, 225)), sicak=.8); isikla(K, t, -.2, -.5, guc=.7); F = K[0]*np.array((.62, .92, 1.10), f32) if k[2] < 200 else K[0]; g = float(sg(k[2], 120, 225)); return parla(F, .80, 16, .35+.15*g)
def altin_kare(t):
    K = AL.altin(AL.kam3(t), t); isikla(K, t, -.1, -.5, guc=.6, cam=.15); return yolbul(parla(K[0], .76, 18, .42), AL.kam3, t, 30, .5)
# ---------- G04: el ve gök
def el_hali(t):
    """(x, y, ölçek, dönme, yen, kapan) ekranda"""
    y = kf(t, [(tCOZ-.05, 1750.), (tCOZ+.55, 860., cik), (tGOG-.06, 850., io), (tGOG+.34, 500., git), (tKAL+.45, 566., io), (tNEY+.3, 575., io), (tCIK-.1, 560., io), (tCIK+.4, 540., io), (tYEM, 535., io), (tIN, 545., io), (tIN+.42, 1900., gir)]); x = kf(t, [(tCOZ, 1130.), (tGOG, 1090.), (tGOG+.5, 960.), (tG4s, 960.)]); sc = kf(t, [(tCOZ, 2.7), (tGOG, 2.9), (tGOG+.5, 3.55), (tNEY, 3.75), (tCIK-.02, 3.85), (tCIK+.45, 3.55, cik), (tYEM, 3.6), (tIN, 3.7)])
    r = .05+.02*math.sin(t*.8)-.10*float(sg(t, tCOZ, tGOG))*(1-float(sg(t, tGOG, tGOG+.5))); yen = O.vur(t, tCIK+.02, .30, .04, .10); kap = kf(t, [(tCOZ, .55), (tGOG, .2), (tGOG+.45, -.5), (tNEY, -1.), (tCIK, -.95), (tYEM, -.8), (tYEM+.35, .35), (tIN, .55)]); return x, y, sc, r, yen, kap
def yildizlar(K, t, H_):
    x, y, sc, r, _, kap = H_; F = K[0]
    for i, (a, b, s) in enumerate(YILDIZ):
        t0 = tNEY+.05+i*max(.12, (tORT-tNEY)/5.2); g = O.vur(t, t0, .16, 0, .5)
        if g <= 0: continue
        px, py = el_yer((a, b), 960, 566, 3.7, .05); d = float(gir(us_(t, tIN+.04*i, tG5b+.10+.05*i)))      # gökte sabit durur; el inince ipliklerle aşağı iner
        gx, gy, gs = AL.gemi_yeri(i, t); hx, hy = AL.FILO[i][1], 588-470*gs; k3 = AL.kam3(t); ty = (hy-k3[1])*k3[2]+540; q = px+(hx-px)*d, py+(min(ty, 1500) if t > tIN+.2 else 1500)*0+(520-py)*d
        if t > tYEM-.05 and t < tIN+.5:              # iplik: parmak ucundan yıldıza
            u = us_(t, tYEM-.05+.06*i, tYEM+.22+.06*i); c = uc_(i if i < 3 else 4, x, y, sc, r, kap, t); P = yayli(np.array(c)*S, np.array(q)*S, (10+24*d)*S); n = len(P); cizgi(F, P[:max(2, int(n*u))], 2.6*S, ALTIN, .95*(1-us_(t, tIN+.25, tIN+.5)), E=K[1])
        yildiz(F, *q, 15*s*(1-.35*d), g*(1-us_(t, tG5b+.05, tG5b+.35)), .35+i*.4, t)
def gok_kam(t): z = kf(t, [(tGOG, 3.2), (tNEY, 3.24), (tCIK, 3.34), (tIN, 3.40)]); return kf(t, [(tGOG, 1236.), (tIN, 1222.)]), kf(t, [(tGOG+.10, 640.), (tGOG+.62, 888., cik), (tIN, 886.), (tIN+.6, 1040., gir)]), z
def el_kare(t):
    H_ = el_hali(t); v = 0.
    if t < tSAVR+.17: K = [set_kare(t), None]; K[1] = kara()[1]; y0, y1 = kam(t-.5/30)[1], kam(t+.5/30)[1]; F = hareket(K[0], 0, -(y1-y0)*1.05, 1., .55); K = [F, K[1]]
    else:
        gk = float(sg(t, tNEY-.55, tSAK+.55)); K = list(gok(gok_kam(t), gk)); isikla(K, t, .3, -.6, guc=.9*(1-.6*gk), altin=1., cam=.5*(1-.5*gk)); a, b = gok_kam(t-.5/30), gok_kam(t+.5/30); K[0] = hareket(K[0], 0, -(b[1]-a[1])*a[2]*2.2, 1., .55)
        if t > tIN+.05: g = float(sg(t, tIN+.05, tIN+.50)); Fa = altin_kare(t); K[0] = K[0]*(1-g)+Fa*g
    if t > tNEY-.1: yildizlar(K, t, H_)
    if t < tIN+.42: x, y, sc, r, yen, kap = H_; dy = (el_hali(t+.5/30)[1]-el_hali(t-.5/30)[1]); el_koy(K, x, y, sc, r, yen, kap, t, golge=.35, bul=min(5., abs(dy)*.035)); K2 = [K[0], K[1]]; isikla(K2, t, .3, -.6, guc=.25, altin=.6, cam=0); K[0] = K2[0]
    return parla(K[0], .84, 16, .35)
def kare(t, don=None):
    if t < tCOZ-.06: F = set_kare(t); c0, c1 = kam(t-.5/30), kam(t+.5/30); F = hareket(F, 0, 0, 1.) if False else yolbul(F, lambda s: _duz(s), t, 30, .5)
    elif t < tG5b+.12: F = el_kare(t)
    elif t < tCEK0: F = altin_kare(t)
    elif t < tCEK1: F = cikis_kare(t); F = yolbul(F, cikis_kam, t, 30, .5)
    else: F = set_kare(t, None, 1-float(sg(t, tG7+.02, tG7+.14))); F = yolbul(F, lambda s: _duz(s), t, 30, .5)
    return bitir(F, int(t*30), ken=1.)
def _duz(t):
    """yolbul için: set kamerasının kral düzlemindeki (x,y,z) karşılığı"""
    c = kam(t); return (c[0], c[1], F0/(-c[2])) if c[2] < -20 else (c[0], c[1], F0/max(60., 900-c[2]))
