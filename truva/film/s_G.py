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
from delik import delik_goz
_kf0, _yol0, _yol30 = kf, yol, yol3
def kf(t, L, *a): return _kf0(t, dz(L), *a)
def yol(t, L, *a): return _yol0(t, dz(L), *a)
def yol3(t, L): return _yol30(t, dz(L))
def gec(t, L, *a): return O.gec(t, dz(L), *a)
SOL, SAG = at_goz.SOL, at_goz.SAG; MASUM = (.25, -1.)
# ---------- anlar
tG, tH = Z['SAHNE']['G'], Z['SAHNE']['H']; tKR, tSO, tG2, tATI, tNIY, tADA, tSAV = A('G01@kral'), A('G01@sordu'), A('G02'), A('G02@atı'), A('G02@niye'), A('G02@Adak'), A('G02@savaş')
tKIR = A('G02$')+.04; tG3, tYAN, tSOR = A('G03'), A('G03@Yanlış'), A('G03@sordu'); tG4, tCOZ, tGOG, tKAL, tNEY, tSAK, tORT, tCIK, tYEM, tG4s = A('G04'), A('G04@çözülen'), A('G04@göğe'), A('G04@kaldırdı'), A('G04@Neyi'), A('G04@saklıyorlarsa'), A('G04@ortaya'), A('G04@çıkaracağım'), A('G04@yemin'), A('G04$')
tCEK0, tCEK1 = A('G06@kazanırsınız')+.16, max(A('G06$')+.45, A('G07')-.10); tG7, tICE, tDEM, tG8 = A('G07'), A('G07@içeri'), A('G07@demedi'), A('G08'); tDAL0, tDAL1 = tNIY+.02, max(tNIY+.75, tADA-.30)
tSAVR = tGOG+.06; tIN = tG4s+.06                      # gökyüzüne savrulma; elin inişi
# ---------- set kamerası
GOZ_SET = lambda b, z, dx=0., dy=0.: KRAL.geri((bebek_dunya(b)[0]+dx, bebek_dunya(b)[1]+dy, z))
B_AT = (.42, -.62)                                    # kralın ata bakışı
def kam(t):
    if t < tG4s:
        L = [(tG, (907, 1833, 610)), (tG+.10, (907, 1800, 600), io), (tKR+.25, (840, 560, -840), lambda u: cik(u)**1.0, 900), (tG2, (800, 548, -900), io), (tDAL0, (770, 540, -850), io), (tDAL1, GOZ_SET(B_AT, 74., 3.2, 1.0), git), (tSAV-.05, GOZ_SET(B_AT, 82., 2.8, .8), io), (tSAV+.40, GOZ_SET(B_AT, 118., .8, .3), git), (tKIR+.20, GOZ_SET(B_AT, 126., .6, .2), io), (tG3+.20, (1075, 548, -1010), git), (tYAN-.12, (1090, 545, -985), io), (tYAN+.52, (1585, 555, -850), git, 0), (tG4, (1600, 560, -800), io), (tCOZ+.1, (1600, 560, -770), io), (tGOG-.02, (1590, 540, -790), io), (tGOG+.62, (1590, -3400, -790), git)]
    else:
        L = [(tCEK1, GOZ_SET((1., 0.), 8.4, 1., 6.)), (tG7+.42, GOZ_SET((1., 0.), 7.6, 1., 8.), io), (tG7+.98, (2140, 556, -900), git), (tDEM-.06, (2120, 558, -880), io), (tDEM+.36, AGIZ_K(7.4), git), (tG8, AGIZ_K(8.3), io), (tG8+.30, AGIZ_K(8.0), io), (tG8+.86, SON, git), (tH, (SON[0]+10, SON[1]-3, SON[2]+14), io)]
    x, y, c = yol3(t, L); a, b = el(t, 2.4, 11)
    if t < tKR+.25: v = cik(us_(t, tG+.10, tKR+.25)); x += 135*math.sin(math.pi*v**1.65)      # portrelerin düzleminden kralın omzunun sağından geçer
    q = O.sars(t, [(tSAV+.30, 5.)]); g = min(1.6, F0/max(1., -c)) if c < 0 else 1.; return x+(a+q[0])/g, y+(b+q[1])/g, c
AGIZ_K = lambda z: SIN.geri((1205., 1969., z))         # kapalı ağız
def odak_uzak(t): return kf(t, [(tG, 900.), (tKR-.1, 900.), (tKR+.35, 0.), (tG3+.05, 0.), (tG3+.25, 900.), (tYAN-.04, 900.), (tYAN+.34, 0.), (tG7+.9, 0.), (tICE-.02, 0.), (tICE+.26, 3000.), (tDEM-.04, 3000.), (tDEM+.24, 0.)], git)
# ---------- oyun: kim nereye bakar
def kral_hali(t):
    b = gec(t, [(tG, B_AT), (tSO-.04, (1., .08)), (tATI-.06, B_AT), (tYAN-.06, (1., .05)), (tG5b, (1., 0.)), (tW[0], (1., -.62))], .13, .0, .04); eg = gec(t, [(tG, .0), (tSO-.02, .9), (tATI-.05, .1), (tYAN-.02, .95), (tG5b, .3), (tW[0], -.35)], .32, .10, .12); kp = max(O.zarf(t, tKIR-.02, .09, .05, .16), O.zarf(t, tG7+.03, .08, .06, .15), O.kirpma(t, 2, 3.1, .16, [(tG, tG2), (tDAL0-.2, tG3+.3), (tCEK0, tG7+.6), (tG8, tH)])*.95); return b, eg, kp
def at_hali_(t): return gec(t, [(tG, MASUM), (tSO+.16, SOL), (tATI+.10, MASUM), (tYAN+.14, SAG), (tG4, (-.2, .3)), (tW[-1]+.22, (1., -.1))], .10, 0, .0), max(O.zarf(t, tG3+.42, .10, .05, .14), O.zarf(t, tG+.45, .02, .22, .16)*.0)
def sinon_hali(t):
    b = gec(t, [(tG, (-.35, 1.)), (tSOR-.10, (-1., -.05)), (tG4+.05, (-.35, 1.)), (tCOZ+.22, (-.95, .55)), (tGOG-.10, (-.8, -1.)), (tG4s, (-1., .05)), (tG8+.55, (-.75, .55))], .16, 0, .0); ag = PO.soz_agzi(t, 'G08')*.7; kp = max(O.zarf(t, tG4-.35, .08, .03, .12), O.zarf(t, tDEM+.62, .10, .05, .16), .20*float(sg(t, tG7, tG7+.3)), .42*float(sg(t, tW[0], tW[0]+.4))); return b, ag, kp
tG5b = A('G05')
# ---------- kalabalık (G08): (baş, gövde, son karede boynun ekran yeri x, y, Z, boy px/birim, son dönme, ilk dönme, ipteki sırası ya da None)
KALA = [('l_kisi_15', 'l_kisi_15', 1476, 668, 800., 1.30, -.10, .06, None), ('l_kisi_10', 'l_kisi_10', 1226, 652, 760., 1.40, .05, .16, None), ('l_kisi_12', 'l_kisi_18', 1590, 846, 120., 1.66, .16, .34, 3), ('l_kisi_09', 'l_kisi_09', 1330, 850, 20., 1.66, .00, .04, 2), ('l_kisi_11', 'l_kisi_11', 1092, 826, -90., 1.66, .02, .12, 1)]
BAGLI = sorted([i for i, q in enumerate(KALA) if q[8]], key=lambda i: KALA[i][8]); NB = len(BAGLI); _w0, _w1 = tG8+.86, min(max(A('G08$')+.30, tG8+1.45), tH-.72); tW = [_w0+(_w1-_w0)*i/NB for i in range(NB+1)]      # iplik kimin boynundan ne zaman geçer: 0 kral, 1.. BAGLI
DON_T = [tW[q[8]] if q[8] else tW[1]+(.62 if i == 0 else .22)*(_w1-_w0) for i, q in enumerate(KALA)]      # başın kapıya döndüğü an
def ipl(K, P, k, a=1., g=.3, e=1):
    """boyunları bağlayan iplik: koyu kenar, altın, üstünde ışık (ekran noktaları, gerçek px)"""
    if len(P) < 2: return K
    F, E = K; cizgi(F, P, k*1.75, (.05, .06, .10), a*.6, golge=g); cizgi(F, P, k, ALTIN, a, E=E if e else None); cizgi(F, P-np.stack([0*P[:, 1], np.broadcast_to(k, (len(P),))*.22], 1), k*.34, (.75, .93, 1.), a*.8); return K
def yayli(A_, B_, sark, n=26): u = np.linspace(0, 1, n)[:, None]; return np.asarray(A_)+(np.asarray(B_)-A_)*u+np.array((0., 1.))*4*u*(1-u)*sark
def ekr(c, X, Y, Z): s = F0/max(30., Z-c[2]); return np.array(((X-c[0])*s*S+W/2, (Y-c[1])*s*S+H/2))
def boyun(ad): return parca(ad+'_bas').mil
def kisi_yeri(i, t): sx, sy, Z = KALA[i][2:5]; X, Y = ekrandan(sx, sy, Z); f = i*1.9; g = O.vur(t, DON_T[i]-.02, .26, .10, .14); return X+5*math.sin(t*.7+f)+14*g, Y+7*math.sin(t*1.15+f)-26*g, Z, KALA[i][5]*(Z-SON[2])/F0
us_ = lambda t, a, b: kis((t-a)/max(1e-6, b-a))
def son_u(t): return git(us_(t, tG8+.30, tG8+.86)) if t > tG4s else 0.
def at_kat(t): return kat_kar(AT, AT_SON, son_u(t))
def arka_kat(t): return kat_kar(ARKA, ARKA_SON, son_u(t))
GIZ = {1: (34, 74)}                                   # düğüm -> boynun arkasında kalan pay (sol, sağ)
class Ipler:
    """genç adamın ağzından iki yana: sola kral, atın boynu; sağa herkes, sonra kapı. dugum[j] -> dugum[j+1] bağı ts[j]..ts[j+1] arasında çekilir"""
    def __init__(s, c, t):
        a, k = at_kat(t), arka_kat(t); s.c = c; s.k = 6.2*S*min(2.2, (F0/-c[2])/.5); olc = F0/-c[2]/.5; s.ger = float(sg(t, tW[-1]+.10, tW[-1]+.45)); e = t-tW[-1]-.16; s.tit = 7*math.exp(-6*e)*math.sin(e*52) if e > 0 else 0.; s.sark = (54*(1-.62*s.ger)+s.tit)*S*olc
        s.dudak = np.array(PO.yeri('sinon', 'dudak', kam=SIN.kam(c))[:2])*S; s.ense = ekr(c, SIN.X+88, SIN.Y+190, 0); s.kral = ekr(c, KRAL.X+6, KRAL.Y+318, 0); ap = lambda x, y: ekr(c, a.X+(x-a.lx)*a.b, a.Y+(y-a.ly)*a.b, a.Z); s.at = egri([ap(*q) for q in ((1440, 2590), (1482, 2664), (1566, 2716), (1664, 2716), (1752, 2668), (1806, 2596))], 60); s.kapi = ekr(c, k.X+(2664-k.lx)*k.b, k.Y+(1470-k.ly)*k.b, k.Z)
        s.sag = [s.ense]+[ekr(c, X, Y+30, Z) for X, Y, Z, _ in (kisi_yeri(i, t) for i in BAGLI)]+[s.kapi]; s.ts = [tW[0]+.02]+tW[1:]+[tW[-1]+.26]; s.t = t
    def bag(s, j):
        u = us_(s.t, s.ts[j]-.03, s.ts[j+1]); A_, B_ = s.sag[j], s.sag[j+1]
        if j < NB: return u, yayli(A_, B_, s.sark, 34)
        o = F0/-s.c[2]/.5*S; g = 1-.35*s.ger; return u, egri([A_, A_+np.array((110, 30*g))*o, A_+np.array((222, 14*g))*o, A_+np.array((268, -110))*o, B_+np.array((74, 190))*o, B_+np.array((20, 60))*o, B_], 72)      # son boyundan omzun üstünden, kapının karanlığına
    def ciz(s, K, j, yari=0):
        """yari 0: bütün bağ, -1: ilk yarı, 1: ikinci yarı"""
        u, P = s.bag(j)
        if u <= 0: return
        n = len(P); m = max(1, int(round(n*u))); q = P[:m]; q = q[:n//2+1] if yari < 0 else q[n//2-1:] if yari > 0 else q; q = s.ayir(q, j); ipl(K, q, s.k if j < NB else s.k*np.linspace(1., .5, max(2, len(q))))
        if 0 < u < 1 and (yari == 0 or (yari < 0) == (u < .5)): isik_noktasi(K[0], *(P[m-1]/S), 15, 1.)
    def ayir(s, q, j):
        """boynun arkasında kalan parçayı atlar: düğümün çevresi (GIZ, px)"""
        o = F0/-s.c[2]/.5*S; d = [(q[:, 0]-s.sag[i][0])/o for i in (j, j+1)]; g0, g1 = [GIZ.get(i, (0, 0)) for i in (j, j+1)]; m = ~(((d[0] > -g0[0]) & (d[0] < g0[1])) | ((d[1] > -g1[0]) & (d[1] < g1[1]))); i = np.nonzero(m)[0]; return q[i[0]:i[-1]+1] if len(i) else q[:0]
def kalabalik(K, c, t, ip_):
    for i in range(len(KALA)):                       # uzaktan yakına sıralı
        ad, gv, _, _, _, _, r, r0, no = KALA[i]; X, Y, Z_, b = kisi_yeri(i, t); s = F0/(Z_-c[2]); mil = boyun(ad); kb = (mil[0]+(c[0]-X)/b, mil[1]+(c[1]-Y)/b, b*s); g = parca(gv+'_bas').mil if gv != ad else mil; arka = no is None; kw = dict(ton=(.86, .82, .82), bul=.6) if arka else dict(ton=(1.10, 1.10, 1.10))
        koy(K, gv, parca(gv).mil[0]+mil[0]-g[0], parca(gv).mil[1]+mil[1]-g[1], kb, golge=.4, **kw)
        if no: ip_.ciz(K, no-1, 1); ip_.ciz(K, no, -1 if no < NB else 0)          # iplik gövdenin önünden, başın ARKASINDAN geçer
        tw = DON_T[i]; v = O.donus(t, tw-.03, -1, 1, .20); gz = us_(t, tw-.13, tw-.05); don_ = gec(t, [(tG8, r0), (tw+.04, r)], .24, 0, .16)*(1 if v[2] > .5 else -1)+.018*math.sin(t*.9+i)
        kisi_bas(K, ad, mil[0], mil[1], kb, rot=don_, bakis=(1., -.50) if v[2] > .3 else (-1+.95*gz, .10-.25*gz), kirp=O.kirpma(t, i, 2.7, .15, [(tw-.3, tH)]), sas=.6*float(sg(t, tw, tw+.15)), ayna=v[0], sx=v[1], golge=.35, **kw)
    return K
# ---------- set karesi
def set_kare(t, c=None, altin_goz=0., kk=None):
    """kk: kral portresinin kamerası dışarıdan verilirse (göz bebeğinden çıkış) set ona göre kurulur"""
    c = c or (KRAL.geri(kk) if kk else kam(t)); od = odak_uzak(t); lx = kf(t, [(tG, .5), (tSO, -.4), (tG3, .2), (tYAN, .5), (tG7, -.3), (tG8, .3), (tH, .6)]); kk = KRAL.kam(c); on = c[2] < 0; b_, eg, kp = kral_hali(t); K = kara(); a, r = at_kat(t), arka_kat(t); ac = 12.*(1-.80*son_u(t))
    if not (on and kk[2] > 34 and t > tKR):
        K = levha('levha_z').ciz(r.kam(c), kenar=cv2.BORDER_REFLECT_101); us__ = son_u(t); kp_ = ekr(c, r.X+(2600-r.lx)*r.b, r.Y+(1560-r.ly)*r.b, r.Z); q_ = np.exp(-((xx-kp_[0])/(330*S))**2-((yy-kp_[1])/(430*S))**2) if us__ > 0 else 0; K[0][:] *= .74 if us__ <= 0 else (.74-.24*us__+(.72*us__)*q_)[..., None]; K[1][..., 0] *= 1-.72*us__; buzla(K, max(coc(c, r.Z, od, ac), 1.5*us__))
        if a.var(c): ab, ak = at_hali_(t); at(K, a.kam(c), bakis=ab, kirp=ak); buzla(K, coc(c, a.Z, od, ac*.55))
    if t < tKR: on = c[2] < -62                      # açılışta kamera portrelerin düzleminden geçer
    if not on: pass
    else:
        kalab = t > tG8+.28; bk = coc(c, 0, od, ac); nf = lambda f: .5+.5*math.sin(t*f)
        if kk[2] < 15 and abs((SIN.X-c[0])*F0/(-c[2])) < 1900:
            sb, ag, sk = sinon_hali(t); ks = SIN.kam(c); ip_ = Ipler(c, t) if kalab else None
            if kalab:
                u0 = us_(t, tW[0]-.14, tW[0]); u1 = us_(t, tW[0], tW[1]); P = yayli(ip_.dudak, ip_.kral, ip_.sark*1.5, 34)
                if u1 > 0: q_ = ip_.at[:max(2, int(60*u1))]; ipl(K, q_, ip_.k*.80, e=0); isik_noktasi(K[0], *(q_[-1]/S), 13, .9) if u1 < 1 else None
                kalabalik(K, c, t, ip_); koy(K, 'l_sinon_govde', kam=ks, golge=.4)
            sinon(K, ks, sb, sk, ag, nefes=nf(1.6), golge=.35, bul=bk); ipek(K, ks, t)
            if kalab:                                # sola: kral ve atın boynu. Kralın başı ipliğin önünde
                koy(K, 'l_priamos_govde', kam=kk, golge=.4); PO._kur(K, 'priamos', [('p_priamos_govde', None, (893, 1992-1.7*nk(t)), 0., {})], 960, 540, 720, kk, 0., False, dict(golge=.3))
                if u0 > 0: ipl(K, P[:max(2, int(34*u0))], ip_.k); isik_noktasi(K[0], *(P[min(33, int(34*u0))]/S), 15, 1.) if u0 < 1 else None
                PO._kur(K, 'priamos', [PO._bas('priamos', 'p_priamos_bas', PO.yuz_priamos(b_, kp, 0., 0., 1., 0.), eg, nk(t), None)], 960, 540, 720, kk, 0., False, dict(golge=.25))
        if not kalab and (kk[2] > 5 or (KRAL.X-c[0])*F0/(-c[2]) > -1500):
            PO.priamos(K, kam=kk, bakis=b_, agiz=PO.soz_agzi(t, 'G02') if t < tG3 else 0., kirp=kp, bas=eg, nefes=nk(t), golge=.35, bul=bk)
            if kk[2] > 6.5: goz_ici(K, kk, t, b_, kp, eg, altin_goz)
    isikla(K, t, lx, -.45, guc=.85, altin=.95, cam=.5); F = K[0]
    if altin_goz > 0: F *= 1-(1-np.array((.62, .92, 1.10), f32))*altin_goz
    F = parla(F, .86, 14, .30); g = kf(t, [(tG, 1.), (tG+.04, 1.), (tG+.34, 0.)]); return O.ortu(F, g, (.95, .93, .94)) if t < tG+.4 else F
def ipek(K, ks, t):
    """ağzının köşesinden sarkan altın tel: örümcek ipeği gibi ince, havada salınır; "demedi"de içeri çekilir"""
    u = float(cik(us_(t, tSOR-.05, tSOR+.9)))*(1-float(sg(t, tCOZ, tCOZ+.35))) if t < tG4s else 1.-float(gir(us_(t, tDEM+.10, tDEM+.58))) if t < tG8 else 0.
    if u <= .01: return
    x, y, q = PO.yeri('sinon', 'dudak', kam=ks); L = q*(52 if t < tG4s else 62)*u; s = np.linspace(0, 1, 40); g = 1.+(1-u)*1.4; X = x+q*2.4-s*L*(1-.10*np.sin(t*1.1)); Y = y+q*(.8+s*2.)+q*(7.0*s**1.4*np.sin(s*5.2-t*2.3*g)+2.6*s*np.sin(s*11-t*3.7))*min(1, u*1.6)+q*7*s*s; P = np.stack([X, Y], 1)*S; k = np.maximum(np.linspace(.58, .20, 40)*q, 1.5)*S; cizgi(K[0], P, k*2.2, (.05, .06, .10), .55); cizgi(K[0], P, k, (.22, .60, .86), 1.); j = int(((t*.55) % 1)*39); isik_noktasi(K[0], X[j], Y[j], 1.1*q, .55)
# ---------- kralın göz bebeği
def ic_at(kp, t):
    K = kara(); d = np.sqrt(((xx-W/2)/W)**2+((yy-H/2)/H)**2)[..., None]; K[0][:] = np.array((.080, .042, .030), f32)*(1.25-d); df = us_(t, tADA-.12, tSAV-.18); du = us_(t, tSAV-.06, tSAV+.55); m = (1866, 3010)
    if df > 0 and du < 1:                            # adak: altın defne
        for s in (-1, 1):
            q = dict(x=1866+s*400, y=3960, sc=2.15, merkez=m)
            MS.ciz(K, 'm_defne', kp, df, sx=-1. if s > 0 else 1., rot=0, ortu=0, **q) if du <= 0 else MS.ciz(K, 'm_defne', kp, 1., sx=-1. if s > 0 else 1., rot=s*.9*gir(du), a=1-du, x=q['x']+s*160*gir(du), y=3960+900*gir(du), sc=2.15, merkez=m)
    ac = max(0., O.vur(t, tSAV+.10, .32, .06, .12))*.66*(t < tKIR+.10); at(K, kp, bakis=MASUM if t < tSAV-.05 else (-.2, 1.), ac=ac, t=t)      # kapak açılır; at kendi karnına bakar
    g = float(sg(t, tSAV+.26, tSAV+.50))*(t < tKIR+.10)
    if g > 0: b = gec(t, [(tSAV, (-.9, .1)), (tSAV+.62, (.8, .1)), (tKIR-.32, (0., -.1))], .10, 0, 0); delik_goz(K, kp, [(1962, 3020, 46, .06, 52), (1908, 3104, 34, .12, 40), (2050, 3046, 32, -.06, 38)], b, [1-g, 1-float(sg(t, tSAV+.40, tSAV+.6)), 1-float(sg(t, tSAV+.52, tSAV+.7))], 1., ac=ac)
    isikla(K, t, -.2, -.6, guc=.5); return K
BIZ_ = at_goz.BIZ
def goz_ici(K, kk, t, b_, kp, eg, altin_goz):
    if t < tG3+1.5: q = float(sg(t, tSAV-.05, tSAV+.45)); ic0 = (1866+(1960-1866)*q, 3010-10*q, .92+.75*q); kral_goz(K, kk, b_, kp, (lambda p: ic_at(p, t)), ic0, bas=eg, nefes=nk(t), bul=0)
    elif t < tG7+.10: kral_goz(K, kk, b_, kp, (lambda p: AL.altin(p, min(t, tCEK1+.4))), AL.kam3(t), bas=eg, nefes=nk(t), cam=float(1-sg(kk[2], 60, 225)), sicak=.8*altin_goz, uzak=True)
# ---------- göz bebeğinden çıkış: altın tiyatro kareyken kralın gözüne dönüşür
def nk(t): return .5+.5*math.sin(t*1.3) if t < tCEK0-1 else .5+.5*math.sin(max(0, t-tCEK1)*1.3)      # kralın nefesi (gözün içinden çıkarken tutulur)
def cikis_kam(t):
    """önce göz kareyi doldurur ve sessizlikte durur, sonra yüz"""
    x, y = bebek_dunya((1., 0.), .3, .5); c1 = KRAL.kam(kam(tCEK1)); return yol(t, [(tCEK0, (x, y, ZTAM)), (tCEK0+.44, (x-4.2, y+.9, 50.), lambda u: git(u, 1.8)), (tCEK1-.32, (x-4.0, y+.9, 43.), io), (tCEK1, c1, git)])
def cikis_kare(t):
    k = cikis_kam(t)
    if k[2] >= ZTAM*.97: return altin_kare(t)
    if k[2] < 34: return set_kare(t, None, 1., k)
    K = kara(); b_, eg = (1., 0.), .3; nf = .5
    if k[2] < 62: PO.priamos(K, kam=k, bakis=b_, bas=eg, nefes=nf)
    kral_goz(K, k, b_, 0., (lambda p: AL.altin(p, t)), AL.kam3(t), bas=eg, nefes=nf, cam=float(1-sg(k[2], 60, 225)), sicak=.8); isikla(K, t, -.2, -.5, guc=.7); F = K[0]; q = 1-float(sg(k[2], 150, 230)); F *= 1-(1-np.array((.62, .92, 1.10), f32))*q; g = float(sg(k[2], 120, 225)); return parla(F, .80, 16, .35+.15*g)
def altin_kare(t):
    K = AL.altin(AL.kam3(t), t); isikla(K, t, -.1, -.5, guc=.6, cam=.15); return yolbul(parla(K[0], .76, 18, .42), AL.kam3, t, 30, .5)
# ---------- G04: el ve gök
def el_hali(t):
    """(x, y, ölçek, dönme, yen, kapan) ekranda"""
    y = kf(t, [(tCOZ-.05, 1750.), (tCOZ+.55, 860., cik), (tGOG-.06, 850., io), (tGOG+.34, 500., git), (tKAL+.45, 566., io), (tNEY+.3, 575., io), (tCIK-.1, 560., io), (tCIK+.4, 540., io), (tYEM, 535., io), (tIN, 545., io), (tIN+.42, 1900., gir)]); x = kf(t, [(tCOZ, 560.), (tGOG, 590.), (tGOG+.5, 960., git), (tG4s, 960.)]); sc = kf(t, [(tCOZ, 2.5), (tGOG, 2.6), (tGOG+.5, 3.55), (tNEY, 3.75), (tCIK-.02, 3.85), (tCIK+.45, 3.55, cik), (tYEM, 3.6), (tIN, 3.7)])
    r = .05+.02*math.sin(t*.8)+.13*float(sg(t, tCOZ, tGOG))*(1-float(sg(t, tGOG, tGOG+.5))); yen = O.vur(t, tCIK+.02, .30, .04, .10); kap = kf(t, [(tCOZ, .55), (tGOG, .2), (tGOG+.45, -.5), (tNEY, -1.), (tCIK, -.95), (tYEM, -.8), (tYEM+.35, .35), (tIN, .55)]); return x, y, sc, r, yen, kap
ES = (0, 2, 4, 1)                                      # hangi yıldız hangi geminin direğine iner
def yildizlar(K, t, H_):
    x, y, sc, r, _, kap = H_; F = K[0]
    for i, (a, b, s) in enumerate(YILDIZ):
        t0 = tNEY+.05+i*max(.12, (tORT-tNEY)/5.2); g = O.vur(t, t0, .16, 0, .5)
        if g <= 0: continue
        px, py = el_yer((a, b), 960, 566, 3.7, .05); d = float(io(us_(t, tIN+.05*i, tG5b-.08+.05*i)))      # gökte sabit durur; el inince ipliklerle aşağı iner
        hx, hy = AL.FILO[ES[i]][1], 588.-500*AL.gemi_yeri(ES[i], tG5b)[2]; k3 = AL.kam3(t); ty = (hy-k3[1])*k3[2]+540; q = px+((hx-k3[0]+AL.X0)-px)*d, py+(ty-py)*d
        if t > tYEM-.05 and t < tIN+.5:              # iplik: parmak ucundan yıldıza
            u = us_(t, tYEM-.05+.06*i, tYEM+.22+.06*i); c = uc_(i if i < 3 else 4, x, y, sc, r, kap, t); P = yayli(np.array(c)*S, np.array(q)*S, (10+24*d)*S); n = len(P); cizgi(F, P[:max(2, int(n*u))], 2.6*S, ALTIN, .95*(1-us_(t, tIN+.25, tIN+.5)), E=K[1])
        yildiz(F, *q, 15*s*(1-.35*d), g*(1-us_(t, tG5b+.10, tG5b+.45)), .35+i*.4, t)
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
    if t < tCOZ-.06: F = yolbul(set_kare(t), _duz(t), t, 30, .5)
    elif t < tG5b+.12: F = el_kare(t)
    elif t < tCEK0: F = altin_kare(t)
    elif t < tCEK1: F = cikis_kare(t); F = yolbul(F, cikis_kam, t, 30, .5)
    else: F = set_kare(t, None, 1-float(sg(t, tG7+.02, tG7+.14))); F = yolbul(F, _duz(t), t, 30, .5)
    return bitir(F, int(t*30), ken=1.)
def _duz(t0):
    """yolbul için: set kamerasının (x,y,z) karşılığı. Düzlem karenin ortasına (t0) göre bir kez seçilir; yoksa düzlem değişirken tek kare zum bulanığına gömülüyordu"""
    ilk = t0 < tKR+.25
    def f(t): c = kam(t); return (c[0], c[1], F0/(900-c[2]) if ilk else F0/max(1., -c[2]))      # açılışta at düzlemi, sonra portre düzlemi
    return f
