"""Truva: filmin müziği ve ses kurgusu. Tek komut:  /root/.venv-buyut/bin/python3 muzik.py
  Bütün anlar ../zaman.json'dan (film/zaman.py) sözcük kimliğiyle gelir; dosya değişince yeniden çalıştırmak yeter, değişmeyen bölüm önbellekten gelir.
  python3 muzik.py C F      yalnız bu bölümleri hazırlar   ·   SINIR=50 python3 muzik.py   50 sn sonra durur, yeniden çağrılınca sürer   ·   python3 muzik.py anlar   yalnız anlar.json
Çıktı (VERI/ses): muzik.wav = muzik_calgi.wav + muzik_efekt.wav (çocukların şarkısı çalgıda, demir efektte); muzik_demir.wav ayrıca (miks demiri kısmasın diye)

FİKİR. Tek ezgi var: kapıda çocukların söylediği (cocuk_1.mp3; re majör, sekizlik birimle):
   A (açık):  fa#. mi fa# mi do# | mi — mi        K (kapalı):  fa#. mi fa# mi do# | re — re
Film onu baştan beri fon müziği olarak çalar. Bağırsak telli lir ve lavta gerçeğin, altın telli çeng uydurulan masalın sesidir.
  Kayıp re: K cümlesinin sonu "mi do# re"dir. B'de üç isimden Truva mi, Priamos do#; üçüncüsü çalınmaz (boğuk tel). O re Sinon'dur: masalda "Benim adımdı"ya aldatıcı akorla düşer, ikinci donma onu do#'te keser,
  "Üçüncüsü benim. Sinon."da ilk kez kendi evinde (re majör) çınlar. Bitiş ekranında ezgi do#'te kalır.
  Dört duruş = dört donma: 1) fa#'in ortasında kesilir, geç döner  2) do#'te kesilir, çabuk döner  3) şarkı susmaz; filmin müziği demirden hemen sonra, görüntü daha donukken döner  4) yükselir."""
import os
if os.environ.get('ISCI'): os.environ.update(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
import sys, json, time, hashlib, inspect
from calgi import *
import calgi as CL
sys.path.insert(0, f'{KOK}/../film')
import zaman as Z
if os.environ.get('ZAMAN'):                              # deneme: başka bir zaman dosyası
    Z.Z = json.load(open(os.environ['ZAMAN'])); Z.C, Z.DURMA, Z.DUR = Z.Z['C'], [tuple(q) for q in Z.Z['DURMA']], Z.Z['DUR']; Z.VDUR = Z.DUR+sum(s for _, s in Z.DURMA)
A, VDUR, DUR = Z.A, Z.VDUR, Z.DUR
CIK = os.environ.get('CIKTI', VERI); ANF = os.environ.get('ANLAR', f'{KOK}/anlar.json')
# ───────────────────────────────────────────── zaman ─────────────────────────────────────────────
SUSMAZ = False                                           # True: 3. ve 4. donmada müzik hiç kesilmez (ilk tasarı). False: dördünde de önce sessizlik, sonra demir
GEC = 1.30                                               # birinci donmadan sonra müziğin gecikmesi (görüntü yürüdükten sonra)
hik = lambda v: Z.hikaye(v)[0]                           # video -> hikâye
DEM = list(Z.Z['DEMIR']); DH = [hik(v) for v in DEM]     # demir: video ve hikâye zamanı
D = [d for d, _ in Z.DURMA]; SD = [s for _, s in Z.DURMA]; DV = [d+sum(SD[:i]) for i, d in enumerate(D)]          # donmalar: hikâye anı, süre, video anı
DO = [next(v-a for v in DEM if a <= v <= a+s) for a, s in zip(DV, SD)]                                               # demirin donmanın içindeki yeri
SUS = [SD[0], SD[1], 0. if SUSMAZ else min(SD[2], DO[2]+.34), 0. if SUSMAZ else min(SD[3], DO[3]+.34)]               # müziğin susma süresi
KAL_ = [s-u for s, u in zip(SD, SUS)]                    # donmanın müzikle geçen kısmı müziğin zamanına girer
_t = lambda t: A(t) if isinstance(t, str) else float(t)
e = _t                                                   # efekt izi hikâye zamanında yaşar: dört donmada da donar
def m(t): t = _t(t); return t+sum(k for d, k in zip(D, KAL_) if t > d+1e-6)
KAPI = [d for d in DH if A('I03') < d < A('I08')]        # kapıdaki dört demir (hikâye)
ILK = [d for d in DH if d < A('A04')]                    # kancadaki demir + dört haberci
def kapi():
    """eşik: atın duruşları, çekişler, şarkının susup başladığı anlar (hikâye zamanı)"""
    k = KAPI; b = {}; b['I03_at_durur'] = A('I03@durdu$')-.12; b['I03_sarki_susar'] = b['I03_at_durur']+.05; b['I02_sarki_baslar'] = b['I03_sarki_susar']-(P_[2][0]-P_[0][0]+5*.232)
    b['I05_cekerler'] = A('I05')-1.05; b['I05_at_durur'] = A('I05@durdu$')-.10; b['I05_sarki_susar'] = b['I05_at_durur']+.05; b['I05_sarki_gec_baslar'] = b['I05_sarki_susar']-(P_[3][7]-P_[3][0]+.12); b['I06_sarki_cabuk_baslar'] = k[1]+.52; b['I06_cekerler'] = k[1]+.62
    b['I06_at_durur'] = k[2]-.42; b['I07_cekerler'] = k[2]+.55; b['I07_at_durur'] = k[3]-.42; b['I08_sarki_yukselir'] = k[3]+.16; b['I08_cekerler'] = k[3]+.60; return b
# çocuk kaydındaki dört cümle: sekizlik (u) -> kayıttaki saniye (perde ve zarf ölçümü). 1 ve 3 açık (mi), 2 ve 4 kapalı (re)
P_ = [{0: .25, 3: 1.03, 4: 1.23, 6: 1.67, 7: 1.91, 8: 2.12, 12: 3.02, 14: 3.45, 16: 3.97}, {0: 3.97, 3: 4.72, 4: 4.94, 6: 5.37, 7: 5.65, 8: 5.88, 12: 6.65, 14: 7.05, 16: 7.60},
      {0: 7.60, 3: 8.35, 4: 8.53, 6: 8.95, 7: 9.17, 8: 9.40, 12: 10.23, 14: 10.60, 16: 11.06}, {0: 11.06, 3: 11.88, 4: 12.03, 6: 12.45, 7: 12.73, 8: 12.95, 12: 13.72, 14: 14.30, 16: 14.72}]
def anlar():
    """görüntüyle ses aynı kareye otursun: {ad: hikâye zamanı}"""
    a = {}; d0 = ILK[0]; ara = lambda x, y, n: np.linspace(_t(x), _t(y), n)
    a['A_tekerlek_durur'] = d0-.72; a['A_demir'] = d0; a['A02_ip_gerilir'] = A('A02@çektiler'); a.update({f'A03_demir_{i+1}': d for i, d in enumerate(ILK[1:])}); a['A03_ip_gerilir'] = A('A03@çektiler')
    u = A('B02@Üstünde'); a.update(B02_serit_1=u+.42, B02_serit_2=u+.72, B02_serit_3=u+1., B03_truva=A('B03@şehrin')+.42, B03_priamos=A('B03@Biri#2')+.48, B03_gizli_isim=A('B03$')+.80, B03_denize_dalis=A('B03$')+1.5)
    a.update({f'C01_centik_{i+1}': t for i, t in enumerate(ara('C01@on', 'C01@kuşattı$', 10))}); a.update(C02_parmaklik=A('C02@Kapıları')+.10, C02_kalabalik=A('C02@Çoluk'), C03_cadir=A('C03@çadırı'), C03_gemiler=A('C03@gemiler'), C04_dans_durur=A('C04')-.10, C04_at=A('C04@at'), C04_dag=A('C04@dağ'), C05_kapi=A('C05@içeri')+.05, C05_dalga=A('C05@Denize')+.05, C05_alev=A('C05@yakalım'), C05_burgu=A('C05@delip'), C06_icerde_fisilti=A('C06$')+.34)
    a.update(D01_kosar=A('D01@koşa'), D03_siyah_cizgi=A('D03@adam'), D05_firlar=A('D05@fırlattı')+.32, D05_saplanir=A('D05$')+.42, D06_inilti=A('D06$')+.06, D07_sopalar_kalkar=A('D07@vursaydı'), D07_yarida_kalir=A('D07$')+.05, D08_bagiris=A('D08$')-.06)
    a.update(E01_ip=A('E01@bağlı'), E02_ususur=A('E02@üşüştü'), E03_bas_kalkar=A('E03@kaldırdı'), E04_kalabalik_susar=A('E04')-.25, E05_altin_iplik=A('E05@Ne'), F01_muzik_doner=D[0]+GEC, F01_iplik_duser=A('F01@ve$')+.08, F03_iplik_kalkar=A('F03@anlat'), F04_dalga=A('F04@üstümüze'), F05_apollon=A("F05@Apollon'a"))
    a.update({f'F06_gun_{i+1}': t for i, t in enumerate(ara('F06@on', 'F06@açmadı$', 10))}); a.update(F06_isim=A('F06@söyledi'), F07_rahat_nefes=A('F07@rahat'), F07_benim_adimdi=A('F07@adımdı'), F08_ip_kopar=A('F08@koparıp'), F08_sazlar=A('F08@sazların'), F08_gemiler_gider=A('F08@yelken'), F09_dagilir=A('F09$'), F10_damla=A('F10$')+.25, F11_ip_duser=A('F11$')+.14)
    a.update(G03_yanlis=A('G03@Yanlış'), G04_el_kalkar=A('G04@göğe'), G06_atena=A("G06@Atena'ya"), G06_yikilir=A('G06@yıkılır'), G06_olcu_1=A('G06@büyük'), G06_olcu_2=A('G06@kapınızdan'), G06_olcu_3=A('G06@sığmasın'), G06_zafer=A('G06@kazanırsınız'), G07_muzik_susar=A('G06$')+.06, G08_iplik_baglar=A('G08$')+.16)
    a.update(H02_su_kabarir=A('H02@su'), H02_yilanlar=A('H02@yılan'), H02_ibik=A('H02@kan'), H03_dolanma_1=A('H03@dolandılar'), H03_laokoon_kosar=A('H03@koştu'), H03_dolanma_2=A('H03@dolandılar#2'), H03_kapanir=A('H03$')+.75, H04_kacis=A('H03$')+1.15, H04_fisilti=A('H04@fısıldaşmaya'))
    k0 = A('I01@gediği'); k1 = A('I01$')+.10; a['I01_at_carpar'] = A('I01@sığmadı$')-.02; a.update({f'I01_tokmak_{i+1}': t for i, t in enumerate(np.linspace(k0-.55, k1-.42, 5))}); a.update(I01_duvar_yikilir=k1, I02_tekerlek_1=A('I02@tekerlek')+.12, I02_tekerlek_2=A('I02@taktılar')+.22, I02_ip=A('I02@geçirdiler'), I02_borazan=A('I01$')+.75)
    a.update(kapi()); a.update(J02_soz_duvara_carpar=A('J02$')+.10, J03_celenk=A('J03@çelenk'), K03_alev=A('K03@ateşle'), K04_surgu_kayar=A('K04@sürgüyü')+.05, K04_surgu_dayanir=A('K04$')+.02, K04_kapak_aralanir=A('K04$')+.36, K06_vurus=A('K06$')+.12)
    a.update(L01_truva=A('L01@İkisini')+.10, L01_priamos=A('L01@okudum')+.22, L01_gizli_isim=A('L01@sakladım$')+.10, L02_sinon=A('L02@Sinon'), L04_altin_dokulur=A('L04@yakalamadı$'), L04_kuzen=A('L04@Kuzenimdi'), L06_on_yil=A('L06@yetmedi'), L06_bin_gemi=A('L06@yetmedi#2'), L06_asil=A('L06@yetmedi#3'), L06_duvar=A('L06@yıktılar')+.12)
    R = Z.Z['TEKRAR']; a.update({f'M02_levha_{i+1}': A('M02@dört')+i*.17 for i in range(4)}); a.update(M_geri_baslar=A('M02$')+.12, M_geri_biter=R['R1']['s'], M05_kapak_aralanir=A('M05@kapatmadın'), M06_sessizlik=A('M06$')+.10)
    a.update(N02_kapak=A('N02@açıldı')-.10, N02_atlarlar=A('N02@bizimkiler')+.10, N02_kapilar=A('N02@kapılarını'), N02_yangin=A('N02@yandı'), N03_ip=A('N03@bağladı'), N04_harfler_dokulur=A('N04$')+.55, N05_ip_gicirdar=A('N05$')+1.35, N06_surgu_kapanir=A('N06$')+.62, son_ezgi=DUR-12.+.25); return {k: round(float(v), 3) for k, v in a.items()}
AN = anlar()
# ───────────────────────────────────────────── bölüm, izler, yerleştirme ─────────────────────────────────────────────
ON, KUY = 1.5, 7.
class Bolum:
    """bir bölümün iki izi (calgi: müzik zamanı, efekt: hikâye zamanı) ve yankı yolları"""
    def __init__(s, ad, t0, t1):
        s.ad, s.r = ad, np.random.default_rng(int(hashlib.md5(ad.encode()).hexdigest()[:8], 16)); s.bas = dict(calgi=m(t0)-ON, efekt=e(t0)-ON); s.n = dict(calgi=int((m(t1)-m(t0)+ON+KUY)*SR), efekt=int((e(t1)-e(t0)+ON+KUY)*SR)); s.yol = {}
    def rn(s): return np.random.default_rng(s.r.integers(1 << 31))
    def koy(s, iz, x, t, g=0., pan=0., yan=None, kuru=0.):
        """x'i t anına (izin kendi zamanı) koyar. yan: {'oda': dB, ...} yankıya giden; kuru: doğrudan sesin dB'i (None: yalnız yankı)"""
        x = np.asarray(x); i = int(round((t-s.bas[iz])*SR)); a = (np.clip(pan, -1, 1)+1)*np.pi/4; w = np.array((np.cos(a), np.sin(a)))*(1 if x.ndim == 1 else 1.4142)
        if i < 0: x = x[-i:]; i = 0
        k = min(len(x), s.n[iz]-i)
        if k <= 0: return
        y = ((x[:k, None] if x.ndim == 1 else x[:k])*(w*db(g))).astype(f32)
        for ad, d in [('kuru', kuru)]+list((yan or {}).items()):
            if d is None: continue
            if (iz, ad) not in s.yol: s.yol[(iz, ad)] = np.zeros((s.n[iz], 2), f32)
            s.yol[(iz, ad)][i:i+k] += y*f32(db(d))
    def bitir(s):
        o = {}
        for iz in ('calgi', 'efekt'):
            y = s.yol.get((iz, 'kuru'), np.zeros((s.n[iz], 2), f32)).copy()
            for (i2, ad), x in s.yol.items():
                if i2 == iz and ad != 'kuru':
                    h = mekan(ad).astype(f32); k = x.mean(1)*f32(1.4142*.6)
                    for c in (0, 1): y[:, c] += konv(k+x[:, c]*f32(.55), h[:, c], len(y))
            o[iz] = y
        return o
# ───────────────────────────────────────────── müzik dili ─────────────────────────────────────────────
class Harita:
    """sekizlik (u) -> saniye: çapalar arasında doğrusal, uçlarda aynı hızla sürer"""
    def __init__(s, *P): s.b, s.t = np.array([p[0] for p in P], float), np.array([p[1] for p in P], float)
    def __call__(s, b):
        b = np.asarray(b, float); y = np.interp(b, s.b, s.t); h0, h1 = (s.t[1]-s.t[0])/(s.b[1]-s.b[0]), (s.t[-1]-s.t[-2])/(s.b[-1]-s.b[-2]); return np.where(b < s.b[0], s.t[0]+(b-s.b[0])*h0, np.where(b > s.b[-1], s.t[-1]+(b-s.b[-1])*h1, y))
# cümleler (dördüncü oktav, çocukların kendi perdesi): A açık, K kapalı; B ve C yalnız altın masalda: aynı cümlenin dörtlü yukarısı ve inen orta yolu
_c = lambda s: [(b, d, nota(n)) for (b, d), n in zip(((0, 3), (3, 1), (4, 2), (6, 1), (7, 1), (8, 4), (12, 2)), s.split())]
CUMLE = dict(A=_c('F#4 E4 F#4 E4 C#4 E4 E4'), K=_c('F#4 E4 F#4 E4 C#4 D4 D4'), B=_c('B4 A4 B4 A4 F#4 A4 A4'), C=_c('G4 F#4 G4 F#4 D4 E4 E4'))
def ezgi(s, u0=0., u1=1e9, ok=0.):
    """'AKBC' cümle dizisi, her biri 16u -> [(u, uzunluk, nota)]; [u0,u1) arası"""
    return [(16*i+b, d, n+ok) for i, c in enumerate(s) for b, d, n in CUMLE[c] if u0-1e-9 <= 16*i+b < u1-1e-9]
def soz(L, H, son=None, bag=.0, kabart=1.6):
    """nota listesi + tempo -> (başlangıç, çalgı sözü): cümlenin yayı ve yükselen notalar biraz öne çıkar. bag: son notadan sonra uzama"""
    b0 = L[0][0]; bn = L[-1][0]+L[-1][1]; S_ = []; t = float(H(b0)); t0 = t
    for i, (b, d, n) in enumerate(L):
        x, y = float(H(b)), float(H(b+d))+(bag if i == len(L)-1 else 0); y = min(y, son) if son else y
        if x > t+.02: S_.append((None, x-t))
        if y-x < .04: break
        S_.append((n, y-x, kabart*np.sin(np.pi*np.clip((b-b0+.5)/(bn-b0), 0, 1))-kabart/2+.06*(n-L[0][2]), '')); t = y
    return t0, S_
def tel(B, t, n, g=-8., tur='lavta', pan=0., yan=None, sus=None, v=None, kuru=0.):
    """tek tel. g: dB (REF'e göre); sus: sn sonra parmakla susturulur"""
    n = nota(n); v = float(np.clip((g+26)/24, .12, .95)) if v is None else v; x = tel_ses(n, tur, float(np.clip(v+B.r.normal(0, .05), .1, 1)), int(B.r.integers(0, 3)))
    if sus is not None and sus < len(x)/SR-.1: k = int(sus*SR); f = int(.07*SR); x = x[:k+f].copy(); x[k:] *= kos(f)[::-1]
    B.koy('calgi', x, t+B.r.normal(0, .006), g+B.r.normal(0, .5), pan+B.r.normal(0, .02), yan or {'oda': -11}, kuru)
def bogul(B, t, n, g=-14., pan=0.):                      # parmağın altında ölen tel: perde yok, yalnız tık
    x = tel_ses(nota(n), 'lir', .4, 1)[:int(.09*SR)]*np.exp(-np.arange(int(.09*SR))/SR/.016); B.koy('calgi', x*db(REF-gur(x)), t, g, pan, {'oda': -12})
def tel_ezgi(B, L, H, g=-8., tur='lavta', pan=0., yan=None, son=None, sus=1.6, vurgu=1.):
    for i, (b, d, n) in enumerate(L):
        t = float(H(b))
        if son and t >= son-.02: break
        w = {0: 1., 4: .5, 8: .8}.get(b % 16, -.5 if d < 2 else 0); tel(B, t, n, g+vurgu*w+1.4*np.sin(np.pi*(i+.7)/len(L))-.7, tur, pan, yan, sus=None if sus is None else (float(H(b+d))-t)*sus+.15)
def yay_ezgi(B, L, H, g=-9., ses='tiz', pan=0., yan=None, son=None, kisi=2, bag=0., **p):
    """bir ezgi, kisi kadar viol ile ünison"""
    t0, S_ = soz(L, H, son, bag)
    for i in range(kisi): B.koy('calgi', yay(S_, ses, B.rn(), **p), t0+max(-.02, B.r.normal(.012, .012))-.03, g-10*np.log10(kisi)+B.r.normal(0, .5)+(1.5 if kisi > 1 else 0), pan+(0 if kisi == 1 else B.r.uniform(-.22, .22)), yan or {'oda': -10})
def kaval_ezgi(B, L, H, g=-9., pan=.1, yan=None, son=None, bag=0., **p): t0, S_ = soz(L, H, son, bag); B.koy('calgi', kaval(S_, B.rn(), **p), t0-.02, g, pan, yan or {'salon': -9})
SAZ = (-.45, .40, -.18, .30)
def konsort(B, bag, g=-10., kisi=2, yan=None, birak=1.2, atak=.30, parlak=.55, uc=7000, kabar=.25, vib=11, dip=.22, kis=(0, 0, 0, 0), **p):
    """dört sesli viol topluluğu. bag: [(müzik zamanı, 'B T A S')..., (bitiş, None)]; aynı kalan ses bağlanır"""
    T = [q[0] for q in bag]; C_ = [N(q[1]) for q in bag[:-1]]
    for v in range(len(C_[0])):
        S_ = []
        for i, c in enumerate(C_):
            d = T[i+1]-T[i]
            if S_ and S_[-1][0] == c[v]: S_[-1] = (c[v], S_[-1][1]+d, 0, '')
            else: S_.append((c[v], d, B.r.normal(0, .4), ''))
        o = np.mean([q[0] for q in S_]); ses = 'pes' if o < 53 else 'tenor' if o < 64 else 'tiz'
        for k in range(kisi): B.koy('calgi', yay(S_, ses, B.rn(), atak=atak, birak=birak, parlak=parlak, uc=uc, kabar=kabar, vib=vib, dip=dip, **p), T[0]+max(0, B.r.normal(.03, .03))-.05, g-4-10*np.log10(kisi)+kis[v], SAZ[v]+B.r.uniform(-.2, .2), yan or {'oda': -8})
def dem(B, L, t0, t1, g=-14., yan=None, **p):
    """uzun ses (dem)"""
    for n in N(L): q = dict(atak=.9, birak=1.4, parlak=.45, uc=5000, vib=5, kabar=.15, dip=.1); q.update(p); B.koy('calgi', yay([(n, max(.3, t1-t0))], 'pes' if n < 53 else 'tenor' if n < 64 else 'tiz', B.rn(), **q), t0, g, B.r.uniform(-.3, .3), yan or {'oda': -8})
def titre(B, L, t0, t1, g=-14., P=((0, .2), (1, 1)), hizi=12.5, yan=None, **p):
    """titrek yay: gerilim. P: (oran, şiddet)"""
    for n in N(L):
        q = dict(atak=.15, birak=.25, parlak=.7, uc=8000, vib=0, kabar=0., dip=0., hisir=.14); q.update(p); x = yay([(n, t1-t0)], 'pes' if n < 53 else 'tenor' if n < 64 else 'tiz', B.rn(), **q); k = len(x); u = np.arange(k)/SR; f = hizi*(1+.05*yavas(B.r, k, 2, SR))+B.r.uniform(-.8, .8); w = .42+.58*np.abs(np.sin(np.pi*np.cumsum(f)/SR)); B.koy('calgi', x*w*np.interp(u/(t1-t0), [a for a, _ in P], [b for _, b in P]), t0, g, B.r.uniform(-.5, .5), yan or {'oda': -9})
def vur(B, t, tur='dum', g=-10., pan=0., v=None, yan=None, iz='calgi'):
    v = v or float(np.clip((g+24)/22, .2, 1)); j = int(B.r.integers(0, 4)); q = round(v*5)/5; x = sakla(f'vur_{tur}_{int(q*10)}_{j}', lambda: bendir(tur, q, np.random.default_rng(j)) if tur in ('dum', 'tek') else davul(q, np.random.default_rng(j)) if tur == 'davul' else alkis(np.random.default_rng(j), 8), bendir, davul, alkis, (tur, q, j)); B.koy(iz, x, t+B.r.normal(0, .005), g+B.r.normal(0, .6), pan+B.r.normal(0, .04), yan or {'acik': -12})
def ceng(B, H, u0, u1, akor, g=-15., adim=.6667, desen=(0, 2, 4, 5, 3, 4, 6, 4, 3, 5, 4, 2), yan=None, seyrek=0., tur='altin', son=None, k=1.):
    """altın çeng: akor(u) -> pesten tize 7 nota; desen boyunca kırık akor. Akor değişince yeni akorda yeri olmayan tel elle susturulur. seyrek: atlanan nota payı"""
    U = np.arange(u0, u1-1e-6, adim); A_ = [akor(u) for u in U]; i = 0
    for i, u in enumerate(U):
        L = N(A_[i]); j = desen[i % len(desen)]; t = float(H(u))
        if son and t > son: break
        if (i % 6 == 0 or B.r.random() >= seyrek) and j < len(L):
            c = next((q for q in range(i+1, len(U)) if A_[q] != A_[i] and L[j] % 12 not in [x % 12 for x in N(A_[q])]), None); bit = float(H(U[c])) if c is not None else son; tel(B, t+B.r.normal(0, .007), L[j], g+(1.6 if i % 6 == 0 else 0)+k*1.5*np.sin(np.pi*(u-u0)/(u1-u0))+B.r.normal(0, .7), tur, -.55+1.1*j/6, yan or {'salon': -8}, sus=None if bit is None else max(.25, bit-t+.05))
def halo(B, L, t0, t1, g=-20., yan=None, n=5):
    """uzaktan, sözsüz 'u' (kadın sesleri): yalnız masalın büyüsü için, çok kısık"""
    d = t1-t0; x = soyle([(q, d, 0, 'u') for q in N(L)[:1]], 'kadin', n, B.rn(), zor=.05, vib=18, kapan=.5, egim=1.6, soluk=.05, akort=14); B.koy('calgi', uclar(x, min(1.2, d*.35), min(1.5, d*.4)), t0-SOYLE_ON, g, 0, yan or {'salon': -4}, -6)
def tozu(B, t, L='B5 D6 F#6 A6 C#7 E7', n=6, sure=.8, g=-24., iz='calgi'):
    """altın tozu: birkaç küçük çan"""
    L = N(L)
    for i in range(n): q = float(B.r.choice(L)); j = int(B.r.integers(0, 3)); x = sakla(f'cam_{int(q)}_{j}', lambda: cam(q, .35, np.random.default_rng(j), .9), cam, (q, j)); B.koy(iz, x, t+sure*(i+B.r.random()*.7)/n, g+B.r.uniform(-5, 1), B.r.uniform(-.8, .8), {'salon': -5})
# ───────────────────────────────────────────── efekt yerleştirme ─────────────────────────────────────────────
def ses(B, x, t, g=-10., pan=0., yan=None, kuru=0., iz='efekt'): B.koy(iz, x, t, g, pan, yan or {'acik': -12}, kuru)
def ef(B, ad, t, g=-10., pan=0., bas=0., son=None, gir=.01, cik=.15, us=0., alt=0., hiz=1., yan=None, kuru=0.):
    """hazır kayıttan kesit: bas..son (sn), tepe gürlüğü REF+g"""
    x = kayit(ad, us, alt); x = x[int(bas*SR):int((son or 1e4)*SR)]; x = hizla(x, hiz) if hiz != 1 else x; x = uclar(x, gir, cik); B.koy('efekt', x*db(REF-gur(x)), t, g, pan, yan or {'acik': -12}, kuru)
def zarfla(x, P): n = len(x); q = np.interp(np.arange(n)/SR, [p[0] for p in P], [p[1] for p in P]); return x*(q if x.ndim == 1 else q[:, None])
def yatak(B, x, P, g=-20., pan=0., yan=None, kuru=0.):
    """döngülü ortam sesi. P: [(hikâye zamanı, 0..1)...]"""
    t0, t1 = P[0][0], P[-1][0]; B.koy('efekt', zarfla(dongu(x, int((t1-t0)*SR), B.r), [(t-t0, v) for t, v in P]), t0, g, pan, yan or {}, kuru)
def dongule(x, k=.8):
    k = int(k*SR); w = np.sqrt(np.linspace(0, 1, k)); w = w if x.ndim == 1 else w[:, None]; y = x[:-k].copy(); y[:k] = y[:k]*w+x[-k:]*w[::-1]; return y
@functools.lru_cache(None)
def KAL(hal):
    """kalabalık döngüleri: üretilmiş kayıt varsa o + altında sentez uğultu (kısık kaydın tabanını örter), yoksa yalnız sentez"""
    ad, kz, sen = dict(soz=('kalabalik_1', 0., -7.), alay=('alay_1', 0., -9.), fisilti=('mirilti_1', 0., -4.), panik=('calkanti_1', 0., -6.)).get(hal, (None, 0, 0)); K_ = dict(soz=(10, 'soz', 34, 'eeekkkc', .62, 3), alay=(5, 'alay', 14, 'eeeeek', .4, 3), fisilti=(5, 'fisilti', 11, 'ekeke', .30, 3), panik=(4.5, 'panik', 18, 'ekkce', .5, 3), cosku=(8, 'cosku', 26, 'eekc', .5, 3))[hal]
    s = sakla(f'kal_{hal}', lambda: kalabalik(K_[0], K_[1], K_[2], K_[3], 1, K_[4], K_[5]), kalabalik, CL._konus, CL.mekan, repr(K_)).astype(float); f = f'{EFK}/{ad}.mp3'
    if not ad or not os.path.exists(f): return s
    x = oku(f, SR, 2); x = uclar(yuk(x, 110), .02, .02); x = x*db(REF-gur(x)); x = dongule(x, min(.8, len(x)/SR/5)); y = x+dongu(s, len(x))*db(sen); return y*db(REF-gur(y))
def su(us=.0): return dongule(kayit('deniz', us, 90.)*1., 1.2)
@functools.lru_cache(None)
def _cocuk():
    x = oku(f'{EFK}/cocuk_1.mp3', SR, 2); x = yuk(x, 150); X = sfft.rfft(x, axis=0); f = sfft.rfftfreq(len(x), 1/SR); X *= db(np.interp(f, [0, 300, 1000, 2200, 3500, 6000, 9000, 24000], [-1, 0, 0, 2.5, 4.5, 2, -4, -12]))[:, None]; x = sfft.irfft(X, len(x), axis=0); return x*db(REF-gur(x))
def cocuk(c, u0=0., u1=16., gir=.03, cik=.14, once=.24, son_c=None):
    """çocuk kaydından c. cümle (0..3), [u0,u1) sekizlikleri -> (ses, ilk vuruşa kadarki pay). u1=16: cümlenin doğal sonu (sonraki cümlenin 'l'si başlamadan). son_c: kesit bu cümlenin u1'inde biter (kayıttaki gibi kesintisiz)"""
    f = lambda c, u: float(np.interp(u, sorted(P_[c]), [P_[c][q] for q in sorted(P_[c])])); q = c if son_c is None else son_c; a = max(0., f(c, u0)-(once if u0 == 0 else .05)); b = f(q, u1) if u1 < 15.9 else P_[q][14]+.31; return uclar(_cocuk()[int(a*SR):int((b+cik*.5)*SR)], gir, cik), f(c, u0)-a
def cocuk_H(c, t): p = P_[c]; k = sorted(p); return Harita(*[(u, t+p[u]-p[0]) for u in (0, 4, 8, 12, 16)])          # o cümlenin vuruş haritası, ilk vuruş t'de
SEC = {}
def bolum(ad, bas, son):
    def d(f): SEC[ad] = (f, bas, son); return f
    return d
# ═══════════════════════════════════════════ BÖLÜMLER ═══════════════════════════════════════════
@bolum('A', 0., 'B01')
def b_A(B):
    a = AN; r = B.r; K = {'karin': -7}
    # karanlık: tekerlek ve ip, at durunca bir tok, sonra mutlak sessizlik
    L_ = a['A_tekerlek_durur']; q = np.random.default_rng(7); K0 = {'karin': -14}; ses(B, araba(L_+.03, q, 1.05, L_, -10, -9), 0., -3.5, 0, K0); ses(B, uclar(kapi_gicir(L_+.03, q, (.7, 1.), (0, .05)), .003, .03), 0., -8.5, .15, K0); ses(B, tahta(.9, q, 2.1), L_-.03, -9.5, 0, K0)
    # "Sonra yeniden çektiler": ip gerilir, tekerlek kıpırdar
    t = a['A02_ip_gerilir']; ses(B, kapi_gicir(.62, B.rn(), (.8, 1.1), (0, .1)), t-.50, -12, .2, K); ses(B, zarfla(araba(1.35, B.rn(), .8), [(0, 0), (.10, 1), (.8, .7), (1.35, 0)]), t+.02, -12, -.1, {'karin': -8})
    # dört haberci: her demirde kamera bir adım geri; altındaki gövde de uzaklaşır
    for i in range(4):
        t = a[f'A03_demir_{i+1}']; u = i/3; ses(B, tahta(.9, B.rn(), 1.7+.5*u), t-.012, -9-5*u, 0, {'karin': -9-6*u, 'acik': -14+5*u}); vur(B, t-.008, 'davul', -13-3.5*u, 0, .7, {'acik': -9+4*u}, 'efekt')
    g = kapi_gicir(1.5, B.rn(), (.7, 1.), (.02, .2)); ses(B, zarfla(g, [(0, 0), (.2, 1), (1.0, .5), (1.5, 0)]), a['A03_demir_1']-.16, -19, .25, {'acik': -8})
    t = a['A03_ip_gerilir']; ses(B, kapi_gicir(.6, B.rn(), (.75, 1.), (0, .1)), t-.10, -17, .3); ses(B, zarfla(araba(1.6, B.rn(), .8), [(0, 0), (.15, 1), (.7, .8), (1.6, 0)]), t+.08, -16, 0, {'acik': -9})
    # "oradaydım": atın gözünün karanlığına inerken pes bir dem
    t0, t1 = m('A05@Biliyorum'), m('B01'); dem(B, 'B1 F#2', t0, t1+.3, -15, atak=1.6); dem(B, 'B2', t0+.6, t1+.2, -19, atak=1.6); x = bant(r.standard_normal(int(1.5*SR)), 140, 900, n=1); x = x/x.std()*np.interp(np.arange(len(x))/len(x), [0, .72, .86, 1], [0, 1, .25, 0])**1.6; ses(B, x*db(REF-gur(x)), t1-1.72, -19, 0, {'salon': -8})
@bolum('B', 'B01', 'C01')
def b_B(B):
    a = AN; t0 = m('B01')-.08; t1 = m(a['B02_serit_1']); H = Harita((0, t0), (16, t1)); O_ = {'oda': -9, 'salon': -17}          # ezginin ilk duyuluşu: lir, tek başına
    tel_ezgi(B, ezgi('A'), H, -6.5, 'lir', .05, O_, sus=2.2); B.r = np.random.default_rng(5)
    for u, n, g in ((0, 'B2', -9), (0, 'F#3', -13), (4, 'D3', -14), (6, 'A2', -10), (6, 'E3', -14), (8, 'E2', -9), (8, 'B2', -13), (10, 'G3', -14), (12, 'A2', -10), (14, 'E3', -14)): tel(B, float(H(u)), n, g, 'bas' if nota(n) < 48 else 'lavta', -.25, O_)
    dem(B, 'B1 F#2', t0, float(H(8)), -20); dem(B, 'E2 B2', float(H(8))-.3, t1+.6, -21); dem(B, 'A1 E2', t1, m(a['B03_priamos']), -20); dem(B, 'F#1 C#2', m(a['B03_priamos'])-.3, m(a['B03_gizli_isim'])+.5, -20)
    for i, n in enumerate(('E6', 'C#6', 'D6')): tel(B, m(a[f'B02_serit_{i+1}']), n, -13, 'altin', -.3+.3*i, {'salon': -5}); tozu(B, m(a[f'B02_serit_{i+1}']), n=2, sure=.2, g=-27)                       # "üç isim": mi do# re, minyatür
    # iki isim okunur, üçüncüsünün teli boğulur
    t = m(a['B03_truva']); [tel(B, t+i*.03, n, g, tur, p, O_) for i, (n, g, tur, p) in enumerate((('A2', -9, 'bas', -.2), ('E3', -13, 'lavta', -.1), ('A3', -13, 'lavta', 0), ('E4', -5.5, 'lir', .05)))]
    t = m(a['B03_priamos']); [tel(B, t+i*.03, n, g, tur, p, O_) for i, (n, g, tur, p) in enumerate((('F#2', -9, 'bas', -.2), ('C#3', -13, 'lavta', -.1), ('A3', -14, 'lavta', 0), ('C#4', -5.5, 'lir', .05)))]
    bogul(B, m(a['B03_gizli_isim']), 'D4', -11, .1)
    # denize dalış
    t = a['B03_denize_dalis']; x = bant(B.r.standard_normal((int(1.6*SR), 2)), 250, 2600, n=1); x = x/x.std()*np.interp(np.arange(len(x))/len(x), [0, .5, .7, 1], [0, 1, .7, 0])[:, None]**1.5; ses(B, x*db(REF-gur(x)), t-.35, -15, 0, {'acik': -8}); yatak(B, su(), [(t, 0), (t+1.0, 1), (t+3., .55), (e('C02'), .4), (e('C02@Çoluk')+1, 0)], -9)
@bolum('C', 'C01', 'D01')
def b_C(B):
    a = AN; r = B.r
    # boş deniz, sabah: kaval A cümlesini açıkta bırakır; surda on çentik
    H = Harita((0, m('C01')+.12), (16, m('C01$')-.12)); kaval_ezgi(B, ezgi('A', ok=12), H, -8.5, .15, {'acik': -9, 'salon': -13}); dem(B, 'D3 A3', m('C01')-.4, m('C02')+.3, -19); [tel(B, float(H(u))+i*.04, n, -14, 'lavta', -.2) for u, L in ((0, 'D3 A3 D4'), (8, 'E3 B3'), (12, 'A2 E3')) for i, n in enumerate(L.split())]
    for i in range(10): t = a[f'C01_centik_{i+1}']; ses(B, tahta(.3, B.rn(), .34, 1.1), t, -21+.35*i, .3); tel(B, m(t), 'B5', -21, 'altin', .3, sus=.03)
    # kapılar, dökülen şehir, oyun havası: ezgi çocukların kendi hızında
    t = a['C02_parmaklik']; ef(B, 'parmaklik', t, -13, .1, .0, 2.0, yan={'acik': -7}); ses(B, kapi_gicir(1.5, B.rn(), (.55, .85), (0, .2)), t-.05, -14, -.2, {'acik': -8}); ses(B, tahta(.8, B.rn(), 2.), t+1.42, -13)
    k = KAL('soz'); yatak(B, k, [(a['C02_kalabalik']-.5, 0), (e('C02$'), 1), (e('C03'), .8), (e('C03$'), .85), (e('C04')-.05, .9), (a['C04_at'], .35), (e('C04$'), .16), (e('C05'), .4), (e('C05$'), .6), (e('C06')-.2, .25), (e('C06')+.5, 0)], -8, 0, {'acik': -12})
    H = Harita((0, m(a['C02_kalabalik'])), (48, m(a['C04_dans_durur']))); son = m(a['C04_dans_durur'])-.02; L = ezgi('AKA')
    def ak(u): c, v = int(u//16), u % 16; return ('D3 A3 D4 F#4' if v < 6 else 'A2 E3 A3 C#4' if v < 8 else 'G2 D3 G3 B3' if c == 1 and v < 12 else 'F#2 D3 A3 D4' if c == 1 else 'E3 B3 E4 G4' if v < 12 else 'A2 E3 A3 C#4')
    tel_ezgi(B, L, H, -8, 'lavta', -.25, son=son, sus=1.1); kaval_ezgi(B, [q for q in L if q[0] >= 16], H, -10, .3, {'acik': -8}, son=son); [kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if b >= 32], H, -13, .4, {'acik': -8}, son=son)]
    for u in np.arange(0, 48):
        t = float(H(u))
        if t > son-.05: break
        v = u % 16
        if v in (0, 6, 8, 12): [tel(B, t+i*.012, n, -13.5-(0 if v in (0, 8) else 1.5), 'lavta', -.4+.1*i, sus=.45) for i, n in enumerate(ak(u).split())]
        if v in (0, 4, 8, 12): vur(B, t, 'dum', -12.5 if v in (0, 8) else -16, -.1)
        if v in (2, 6, 7, 10, 14, 15): vur(B, t, 'tek', -18.5+(1.5 if v in (6, 14) else 0), .15)
    dem(B, 'D3 A3', m(a['C02_kalabalik']), son, -18, birak=.15)
    for q, L_ in (('C03_cadir', 'A4 E5 B5'), ('C03_gemiler', 'F#4 D5 A5')): t = m(a[q]); [tel(B, t+i*.05, n, -14, 'altin', .2*i, {'salon': -7}) for i, n in enumerate(L_.split())]; tozu(B, t+.1, n=4, sure=.6, g=-25)
    # at: dans durur. pesten göğe kat kat açılan beşli
    t = m(a['C04_at']); s1 = m('C05')-.35; vur(B, t, 'davul', -11, 0, .8, {'salon': -8}); p = dict(kabar=.5, birak=1.1, parlak=.6)
    for n, q, g in (('D2', m('C04')+.1, -12), ('A2', m('C04')+.1, -13), ('E3', t, -13), ('A3', t+.25, -13.5), ('D4', m('C04@Tahtadan'), -13.5), ('E4', m('C04@Tahtadan')+.2, -14), ('A4', m(a['C04_dag']), -13), ('E5', m(a['C04_dag'])+.15, -14.5)): dem(B, n, q, s1, g, {'salon': -7}, **p)
    ses(B, kapi_gicir(2.2, B.rn(), (.42, .6), (0, .3)), e('C04@duruyordu')+.1, -17, 0, {'karin': -6, 'acik': -10}); vur(B, m(a['C04_dag']), 'davul', -13, 0, .6, {'salon': -7})
    # tartışma: iki lavta atışır, her öneri bir an ses olur
    H = Harita((0, m('C05')), (32, m('C05$')+.1)); D_ = ('F#3 E3 F#3', 'A3 G3 A3', 'E3 D3 E3', 'B3 A3 F#3', 'F#3 E3 C#3', 'G3 F#3 E3', 'F#3 E3 F#3', 'C#4 B3 A#3')
    for i, q in enumerate(D_): [tel(B, float(H(4*i+j*.62)), n, -12, 'lavta', (-.55, .55)[i % 2], sus=.22) for j, n in enumerate(q.split())]
    for i, n in enumerate(('B2', 'F#2', 'B2', 'G2', 'E2', 'F#2', 'B2', 'F#2')): tel(B, float(H(4*i)), n, -11.5, 'bas', 0, sus=.7); vur(B, float(H(4*i+2)), 'tek', -21, .1)
    dem(B, 'B2 F#3', m('C05'), m('C05$'), -20.5)
    t = a['C05_kapi']; ses(B, kapi_gicir(.7, B.rn(), (.6, .8), (0, .1)), t, -13, -.3); ses(B, tahta(.8, B.rn(), 1.7), t+.62, -13, -.3)
    ef(B, 'deniz', a['C05_dalga']-.15, -11, .3, .15, 2.3, .25, .9); ef(B, 'mesale', a['C05_alev']-.02, -11, -.1, 0, 1.6, .005, .7); [ses(B, gicirti(.26, ((0, 34), (.6, 60), (1, 42)), B.rn(), 1.25, .12), a['C05_burgu']+.02+i*.34, -14, .15, {'karin': -8}) for i in range(3)]
    # "içine bakmak": iki nota, üçüncüsü yok; karanlıkta biri nefes alır
    dem(B, 'B1 F#2', m('C06')-.2, m('C06$')+1.2, -18); O_ = {'oda': -8}; tel(B, m('C06@akıllarına'), 'E4', -7, 'lir', 0, O_); tel(B, m('C06@akıllarına')+.02, 'A2', -12, 'bas', -.2, O_); tel(B, m('C06@geldi')+.12, 'C#4', -7, 'lir', 0, O_); tel(B, m('C06@geldi')+.14, 'F#2', -11, 'bas', -.2, O_)
    ef(B, 'mirilti_1', a['C06_icerde_fisilti'], -15, .1, 1.05, 1.85, .03, .15, 0, 200., yan={'karin': -3}, kuru=-4); ses(B, tahta(.3, B.rn(), .8), a['C06_icerde_fisilti']+.92, -22, -.2, {'karin': -4})
def kazma(r, maden=.7, hz_=1.5):
    """kazmayla tuğlaya: kanalın kaya kaydından bir kırılma + demir ucun çınlaması"""
    z = kayit('rock_crash', .25, 90.); s0 = r.choice((.045, .205, .375, .445)); y = hizla(z[int(s0*SR):int((s0+.30)*SR)], hz_*r.uniform(.9, 1.1)); y = uclar(y, .0005, .12); y = y/np.abs(y).max(); n = int(.9*SR); o = np.zeros(n); o[:len(y)] += y[:n]; t = np.arange(n)/SR; k = bant(r.standard_normal(n), 1500, 9000, n=1)*np.exp(-t/.004)
    q = sum(a*np.sin(2*np.pi*f*r.uniform(.97, 1.03)*t+r.uniform(0, 6))*np.exp(-t/u) for f, u, a in ((1870, .035, .6), (2710, .06, 1.), (4150, .045, .7), (5930, .03, .5))); o += maden*(q*.35+k/np.abs(k).max()*.8)*np.minimum(1, t/.0004)+.35*np.sin(2*np.pi*88*t)*np.exp(-t/.05); return o*db(REF-gur(o))
def cizik(sn, r):
    """kömür kalemin tek çizgisi"""
    n = int(sn*SR); u = np.arange(n)/n; x = bant(r.standard_normal(n), 1300, 6000, n=1)*np.sin(np.pi*u)**.5*(.55+.45*np.clip(yavas(r, n, 45, SR), -1, 1)); return x*db(REF-gur(x))
def esinti(sn, r, a=250, b=2600, tepe=.55):
    """kısa hava: savrulan bakış"""
    n = int(sn*SR); x = np.stack([bant(r.standard_normal(n), a, b, n=1) for _ in 'ab'], 1); x = x*(np.interp(np.arange(n)/n, [0, tepe, tepe+.12, 1], [0, 1, .8, 0])**1.8)[:, None]; return x*db(REF-gur(x))
@bolum('D', 'D01', 'E01')
def b_D(B):
    a = AN; r = B.r
    # koşan rahip: ezgi pes viollerde, iki kat hızlı
    H = Harita((0, m('D01')-.05), (32, m('D02')-.12)); son = m('D02')-.10; L = ezgi('AK', ok=-12)
    for ses_, g, ok in (('pes', -9.5, 0), ('tenor', -13, 12)): t0, S_ = soz([(b, d, n+ok) for b, d, n in L], H, son); S_ = [(q[0], q[1], (q[2] if len(q) > 2 else 0)-7+7*i/len(S_)) for i, q in enumerate(S_)]; [B.koy('calgi', yay(S_, ses_, B.rn(), atak=.035, birak=.08, dip=.75, parlak=.9, hisir=.12, vib=0), t0, g-2, p, {'oda': -10}) for p in (-.3, .25)]
    for i, u in enumerate(np.arange(0, 32, 2)): vur(B, float(H(u)), 'dum' if i % 2 == 0 else 'tek', -17+6*i/16-(0 if i % 2 == 0 else 3), 0)
    ef(B, 'adim', a['D01_kosar']-.5, -16, -.4, .05, 4.9, .5, .3, hiz=1.75, yan={'acik': -8})
    # rahip bağırır: müzik yok sayılır, yalnız dip ses ve ürken kalabalık
    k = KAL('soz'); yatak(B, k, [(e('D01'), .25), (e('D02'), .5), (e('D02$'), .45), (e('D03$')-.1, .35), (e('D03$')+.25, 1), (e('D04')+.4, .4), (e('D04$'), .5), (e('D05'), .25), (a['D05_firlar'], .1), (a['D05_saplanir'], 0)], -9, 0, {'acik': -11})
    dem(B, 'F#1 F#2', m('D02')-.1, m('D05')+.3, -16, atak=.5); titre(B, 'C#3 G3', m('D03'), m('D04$')+.4, -20, ((0, .3), (.45, 1), (1, .35))); vur(B, m('D03$')+.04, 'davul', -13, 0, .7)
    t = a['D03_siyah_cizgi']; [ses(B, cizik(s, B.rn()), t+q, -20, p) for q, s, p in ((0, .22, -.2), (.27, .16, .1), (.46, .30, .25), (.95, .18, -.1), (1.18, .26, .2))]
    # mızrak
    t = a['D05_saplanir']; titre(B, 'F#3 C#4 F#4', m('D05'), m(t)-.01, -9.5, ((0, .06), (.55, .28), (.9, .8), (1, 1)), birak=.02)
    for i in range(16): u = i/15; vur(B, m('D05@kaldırıp')+(m(t)-m('D05@kaldırıp')-.05)*(1-(1-u)**1.15), 'dum', -23+9*u, 0)
    ses(B, esinti(.62, B.rn(), 500, 4200, .78), a['D05_firlar']+.12, -13, .3); ef(B, 'mizrak', t-.49, -7.5, 0, .30, 2.6, .05, .6, yan={'karin': -7, 'acik': -12}); ses(B, tahta(1., B.rn(), 2.5), t-.004, -5, 0, {'karin': -5, 'salon': -14}); vur(B, m(t), 'davul', -9, 0, .9, {'salon': -9})
    # at inler
    x = sakla('inilti2', lambda: inilti(3.0, np.random.default_rng(3)), inilti); ses(B, zarfla(x, [(0, 1), (1.3, 1), (1.9, .55), (3., .0)]), a['D06_inilti'], -7.5, 0, {'karin': -5, 'salon': -11})
    # sopalar kalkar, yarıda kalır
    t0, t1 = m('D07@O'), m(a['D07_yarida_kalir']); q = dict(kabar=.0, birak=.05, atak=.9, parlak=.75, vib=14); [dem(B, n, t0+i*.18, t1, g, {'oda': -9, 'salon': -16}, **q) for i, (n, g) in enumerate((('F#2', -11), ('C#3', -12.5), ('E4', -12.5), ('A#4', -12), ('E5', -14)))]; titre(B, 'F#4', m(a['D07_sopalar_kalkar']), t1, -14, ((0, .1), (1, 1)), birak=.04)
    # bağırış, savrulan bakış
    t = a['D08_bagiris']; ef(B, 'sasma_1', t-.42, -7.5, -.3, .1, 1.7, .05, .4, yan={'acik': -7}); ef(B, 'battle', t+.02, -11, -.6, 1.38, 2.35, .02, .4, yan={'acik': -5}); vur(B, m(t), 'davul', -12, -.2, .8); ses(B, esinti(.7, B.rn()), t+.12, -15, -.3)
@bolum('E', 'E01', 'F01')
def b_E(B):
    a = AN; r = B.r; k, al = KAL('soz'), KAL('alay'); u1 = e('E03@Beni')
    yatak(B, k, [(e('D08$'), 0), (e('E01'), .9), (e('E01$'), .8), (e('E02$'), 1), (a['E03_bas_kalkar'], .8), (u1, .35), (a['E04_kalabalik_susar'], .12), (e('E04'), 0)], -8.5, 0, {'acik': -11}); yatak(B, al, [(e('E01$'), 0), (a['E02_ususur'], .75), (e('E02$')+.1, 1), (e('E03'), .6), (a['E03_bas_kalkar'], .35), (u1-.2, 0)], -8, .15, {'acik': -9})
    for i, t in enumerate(np.arange(m('E01')-.1, m('E02')-.2, .84)): vur(B, t, 'dum', -15 if i % 2 == 0 else -18, -.1)
    dem(B, 'B1 F#2', m('E01')-.3, m('E02')+.2, -18); ses(B, gicirti(.75, ((0, 12), (.5, 30), (1, 14)), B.rn(), 1.4, .25, 1.2, .6), a['E01_ip'], -17, .2)
    # alay: ezgi sıkıştırılır, nispet olur
    H = Harita((0, m('E02@alay')), (16, m('E02@alay')+16*.148)); [(kaval_ezgi(B, [(b, d*.55, n+12) for b, d, n in ezgi('A')], Harita((0, t), (16, t+16*.148)), -10.5, p, {'acik': -8}, vib=0), [vur(B, t+j*.148, 'dum' if j % 4 == 0 else 'tek', -16 if j % 4 == 0 else -20, p) for j in range(0, 15, 2)]) for t, p in ((float(H(0)), -.4), (float(H(16)), .4)) if t < m('E03')-.2]
    # baş kalkar: tek viol, ezgi yalvarır; "Sustular"ın altında yalnız onun mi'si kalır
    H = Harita((0, m(u1)-.06), (8, m('E03$')-.35), (16, m('E05')-.1)); yay_ezgi(B, ezgi('A'), H, -7.5, 'tenor', -.1, {'oda': -7, 'salon': -16}, kisi=1, vib=20, kabar=.45, parlak=.9); dem(B, 'B1 F#2', m(u1), m('E05')+.2, -19); dem(B, 'D3', float(H(8)), m('E05'), -22)
    # "Ne olduysa anlatacağım": B01'deki lirin tıpatıp aynı cümlesi (anlatan aynı adam)
    dem(B, 'E2 B2', m('E05')-.2, m('E05@Ne')+.2, -20); t0 = m('E05@Ne')-.08; h = (m(a['B02_serit_1'])-m('B01')+.08)/16; H = Harita((0, t0), (16, t0+16*h)); son = m('E06')-.25; O_ = {'oda': -9, 'salon': -17}; s_ = B.r; B.r = np.random.default_rng(int(hashlib.md5(b'B').hexdigest()[:8], 16)); tel_ezgi(B, ezgi('A', 0, 9), H, -6.5, 'lir', .05, O_, sus=2.2); B.r = np.random.default_rng(5)
    for u, n, g in ((0, 'B2', -9), (0, 'F#3', -13), (4, 'D3', -14), (6, 'A2', -10), (6, 'E3', -14), (8, 'E2', -9), (8, 'B2', -13)): tel(B, float(H(u)), n, g, 'bas' if nota(n) < 48 else 'lavta', -.25, O_)
    B.r = s_; dem(B, 'B1 F#2', t0, float(H(8)), -20); dem(B, 'E2 B2', float(H(8))-.3, son, -20)
    # altın iplik: dudaktan çıkan ince, yüksek ses; donmadan sonra da ortam sürer
    dem(B, 'F#6', m('E05@Ne'), m('E06')+.1, -25, {'salon': -5}, vib=4, kabar=.6, atak=1.6); [tozu(B, m(q), n=3, sure=.7, g=-27) for q in ('E05@anlatacağım', 'E05@gelsin', 'E05@söylemem')]
    yatak(B, k, [(e('E05'), 0), (e('E05')+1.5, .5), (e('E06'), .8), (e('E06$'), 1), (D[0]+.9, 1), (e('F01@kurnazların'), .55), (e('F01$'), .6), (e('F02'), .8), (e('F03'), .8), (e('F03$'), .5), (e('F04')+.6, 0)], -13, 0, {'acik': -10}); yatak(B, su(), [(e('E05')+.5, 0), (e('E06'), .8), (D[0]+.9, .8), (e('F01$'), .3), (e('F02$'), .5), (e('F04'), 0)], -18)
@bolum('EF', 'E06', 'F02')
def b_EF(B):
    """birinci donmanın kestiği cümle: ikinci fa#'in ortasında kesilir, görüntü yürüdükten GEC sn sonra aynı örnekten sürer; "ve…"de do#'te yarım kalır"""
    u = .40; H = Harita((0, m(D[0])-5*u), (5, m(D[0])), (24, m('F01@ve$')-GEC-.02)); son = float(H(24)); L = ezgi('AK', 0, 24); O_ = {'salon': -7}
    yay_ezgi(B, L, H, -7.5, 'tiz', -.15, {'oda': -9, 'salon': -13}, son=son, kisi=2, vib=16, kabar=.4, birak=.22); tel_ezgi(B, [(b, d, n+12) for b, d, n in L], H, -9, 'altin', .2, O_, son=son, sus=2.)
    ak = lambda v: 'F#2 D3 A3 D4 E4 A4 D5' if v < 6 else 'C#3 E3 A3 C#4 E4 A4 C#5' if v < 8 else 'E2 B2 G3 B3 D4 F#4 B4' if v < 12 else 'A2 E3 G3 B3 D4 E4 A4' if v < 16 else 'B2 F#3 A3 B3 D4 F#4 A4' if v < 22 else 'F#2 C#3 A3 C#4 E4 A4 C#5'
    ceng(B, H, 0, 23.9, ak, -15.5, 1., (0, 2, 4, 5, 3, 4), O_, .12, son=son-.1); konsort(B, [(float(H(0)), 'F#2 D3 A3 D4'), (float(H(6)), 'C#3 E3 A3 C#4'), (float(H(8)), 'E2 B2 G3 D4'), (float(H(12)), 'A2 E3 G3 D4'), (float(H(16)), 'B2 F#3 A3 D4'), (float(H(22)), 'F#2 C#3 A3 E4'), (son, None)], -12.5, 2, {'salon': -8}, birak=.3)
@bolum('F', 'F02', 'G01')
def b_F(B):
    """altın masal: filmin en güzel müziği. Altı uzun cümle (A K B C A K), altı kez aldatıcı karar; son re "adımdı" sözüne, evi olmayan bir akorla düşer"""
    a = AN; r = B.r; S_ = {'salon': -6}; O_ = {'oda': -9, 'salon': -13}
    # iplik düşer (F01'in sonu), yerde yatar; kalabalık ısrar edince kalkar
    t = m(a['F01_iplik_duser']); [tel(B, t+i*.085+.004*i*i, n, -15-i*1.1, 'altin', .3-.1*i, S_, sus=.5) for i, n in enumerate(('B5', 'A5', 'F#5', 'E5', 'C#5', 'B4', 'F#4'))]; tozu(B, t+.1, n=6, sure=1.2, g=-23)
    t = m(a['F03_iplik_kalkar']); t1 = m('F04@Eve')-.12; L = N('A2 E3 A3 B3 D4 E4 G4 A4 C#5 E5'); [tel(B, t+(t1-t)*(i/len(L))**.92, n, -17+.7*i, 'altin', -.5+.1*i, S_) for i, n in enumerate(L)]; dem(B, 'A2 E3', t, t1+.3, -17, S_, atak=1.0, kabar=.5); tozu(B, t1-.7, n=5, sure=.8, g=-24)
    # büyük şarkı
    H = Harita((0, t1), (16, m('F05')-.05), (32, m('F05@dönüş')-.08), (48, m('F06@ortaya')-.02), (64, m('F07')-.05), (72, m('F07@adımdı')+.02)); G = {}
    AK = {0: ('F#2 D3 A3 D4 E4 A4 D5', 'F#2 D3 A3 E4'), 6: ('C#3 E3 A3 C#4 E4 A4 C#5', 'C#3 E3 A3 E4'), 8: ('E2 B2 G3 B3 D4 F#4 B4', 'E2 B2 G3 D4'), 12: ('A2 E3 G3 B3 D4 E4 A4', 'A2 E3 G3 D4'),
          16: ('B2 F#3 A3 B3 D4 F#4 A4', 'B2 F#3 A3 D4'), 22: ('F#2 C#3 A3 C#4 E4 A4 C#5', 'F#2 C#3 A3 C#4'), 24: ('G2 D3 G3 B3 D4 F#4 B4', 'G2 D3 B3 D4'), 28: ('E2 B2 G3 B3 D4 F#4 A4', 'E2 B2 G3 D4'),
          32: ('G2 D3 G3 B3 D4 F#4 B4', 'G2 D3 B3 F#4'), 38: ('F#2 D3 A3 D4 F#4 A4 D5', 'F#2 D3 A3 F#4'), 40: ('F#2 C#3 A3 C#4 E4 A4 C#5', 'F#2 C#3 A3 E4'), 44: ('B2 F#3 A3 D4 F#4 A4 D5', 'B2 F#3 A3 D4'),
          48: ('E2 B2 G3 B3 D4 G4 B4', 'E2 B2 G3 D4'), 54: ('B2 F#3 B3 D4 F#4 B4 D5', 'D3 F#3 B3 D4'), 56: ('A2 E3 G3 D4 E4 A4 D5', 'A2 E3 G3 D4'), 60: ('A2 E3 G3 C#4 E4 G4 C#5', 'A2 E3 G3 C#4'),
          64: ('F#2 D3 A3 D4 F#4 A4 D5', 'F#2 D3 A3 F#4'), 70: ('A2 E3 G3 C#4 E4 G4 A4', 'A2 E3 G3 E4')}
    ks = sorted(AK); ak = lambda u: AK[[k for k in ks if k <= u+1e-6][-1]][0]; L = ezgi('AKBCK', 0, 72); son = m('F07@adımdı')+.02
    kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if b < 32], H, -7.5, .12, {'salon': -7}, vib=12); yay_ezgi(B, [q for q in L if 16 <= q[0] < 32], H, -13, 'tiz', -.25, O_, vib=16, kabar=.45)       # ikinci cümlede viol alttan katılır
    yay_ezgi(B, [q for q in L if 32 <= q[0] < 56], H, -7.5, 'tiz', -.15, {'oda': -9, 'salon': -9}, vib=20, kabar=.45, parlak=.85, kisi=3); kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if 32 <= b < 48], H, -12.5, .25, {'salon': -7}, vib=12)
    tel_ezgi(B, [(b, d, n+12) for b, d, n in L if 48 <= b < 64], H, -10, 'altin', .15, S_, sus=3.); kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if b >= 64], H, -8.5, .12, {'salon': -7}, vib=12, son=son); yay_ezgi(B, [q for q in L if q[0] >= 64], H, -11, 'tiz', -.2, O_, son=son, vib=16)
    ceng(B, H, 0, 16, ak, -16, .6667, (0, 2, 4, 5, 3, 4), S_, .10, k=1.); ceng(B, H, 16, 32, ak, -14.5, .6667, (0, 2, 4, 5, 3, 4, 6, 4, 3, 5, 4, 2), S_, .12, k=1.); ceng(B, H, 32, 48, ak, -13, .6667, (0, 3, 5, 6, 4, 5, 6, 5, 3, 4, 5, 3), S_, .08); ceng(B, H, 48, 53, ak, -15, 1., (0, 3, 5, 4), S_, .2); ceng(B, H, 64, 71, ak, -14, .6667, (0, 2, 4, 5, 6, 5, 4, 6, 5, 3, 4, 2), S_, .1, son=son)
    bag = [(float(H(k)), AK[k][1]) for k in ks if k < 56]; konsort(B, bag[:4]+[(float(H(16))+.05, None)], -15, 1, S_, kabar=.4, parlak=.45, kis=(0, -1, 0, 1)); konsort(B, bag[4:8]+[(float(H(32))+.05, None)], -12.5, 2, S_, kabar=.4, kis=(0, -1, 0, 1)); konsort(B, bag[8:]+[(float(H(56)), None)], -10, 3, S_, kabar=.45, parlak=.65, kis=(0, 0, 0, 1)); konsort(B, [(float(H(k)), AK[k][1]) for k in ks if k >= 64]+[(son, None)], -11, 2, S_, birak=.5, kabar=.4)
    Q = ((0, 'F#1', -11), (8, 'E2', -13), (16, 'B1', -12), (24, 'G1', -11.5), (32, 'G1', -10), (40, 'F#1', -11), (48, 'E2', -12), (64, 'F#1', -11), (71.5, 0, 0)); [tel(B, float(H(u)), n, g, 'bas', -.1, O_, sus=float(H(v))-float(H(u))-.05) for (u, n, g), (v, _, _) in zip(Q, Q[1:])]
    halo(B, 'A4', m(a['F05_apollon'])-.3, float(H(24))+1, -23); halo(B, 'D5', m(a['F05_apollon'])+.2, float(H(24))+1, -26); tozu(B, m(a['F05_apollon'])-.05, n=9, sure=1.6, g=-20)
    yatak(B, dongule(kayit('firtina', .3, 120.), 1.), [(a['F04_dalga']-1.7, 0), (a['F04_dalga']+.1, 1), (a['F04_dalga']+.9, .6), (e('F05')+.3, 0)], -11, 0, {'salon': -7}, -4); titre(B, 'D3 A3', m(a['F04_dalga'])-1.2, m('F05')+.2, -18, ((0, 0), (.6, 1), (1, 0)), yan=S_)
    # on gün susar: çeng durur, on küçük tel; sonra isim
    for i in range(10): tel(B, m(a[f'F06_gun_{i+1}']), 'E6' if i % 2 == 0 else 'D6', -21+.4*i, 'altin', -.4+.09*i, S_, sus=.09)
    titre(B, 'A2 E3 G3', m('F06@Sonra')-.2, m('F07')-.05, -14, ((0, .15), (.7, 1), (1, .4)), yan=S_)
    # "Benim adımdı": re gelir ama altındaki toprak çekilmiştir
    t = son; dem(B, 'Bb1 F2', t, m('F08')+.6, -11, {'salon': -7}, atak=.25, kabar=.2); [tel(B, t+i*.05, n, -9-i, 'altin' if i else 'bas', 0, S_) for i, n in enumerate(('Bb1', 'F3', 'Bb3', 'D4', 'A4'))]; yay_ezgi(B, [(0, 1, nota('D5'))], Harita((0, t), (1, m('F08')+.2)), -10.5, 'tiz', -.1, {'salon': -7}, vib=14, kabar=.1, birak=1.2)
    # kaçış, kopan ip, bataklıkta gece
    for i, t in enumerate(np.arange(m('F08')-.1, m('F08@koparıp')-.1, .30)): vur(B, t, 'dum', -17+3*min(1, i/6)-(3 if i % 2 else 0), 0, yan={'salon': -10}); i % 2 == 0 and tel(B, t, ('D2', 'D2', 'F2', 'E2')[(i//2) % 4], -13, 'bas', 0, S_, sus=.4)
    t = a['F08_ip_kopar']+.18; ses(B, uclar(kapi_gicir(.42, B.rn(), (.9, 1.2), (0, .05)), .1, .02), t-.40, -13, .2, {'salon': -9}); x = tahta(1., B.rn(), .55, 1.2); ses(B, x, t, -8, .1, {'salon': -7}); tel(B, m(t), 'D2', -7, 'altin', 0, S_, v=.95); tel(B, m(t)+.01, 'A2', -9, 'altin', 0, S_, v=.95)
    x = dongule(kayit('saz', 0., 200.), 1.); yatak(B, x, [(e('F08@Bütün')-.6, 0), (a['F08_sazlar'], 1), (e('F08@bensiz'), .55), (e('F08$'), .45), (e('F09')+.6, 0)], -13, 0, {'salon': -10}); ses(B, cirpir(6.5, B.rn(), 4), e('F08@Bütün')-.2, -24, 0, {'salon': -8})
    H2 = Harita((0, m('F08@Bütün')-.1), (16, m('F08$')+.25), (32, m('F09$')-.05)); yay_ezgi(B, ezgi('C'), H2, -10.5, 'tenor', -.1, {'salon': -7}, vib=16, kabar=.4, parlak=.5, uc=5500, kisi=3)
    [tel(B, float(H2(u)), n, -14, 'altin', p, S_) for u, n, p in ((0, 'B3', -.3), (2, 'E5', .3), (4, 'D5', .1), (6, 'B3', -.2), (8, 'A3', -.4), (9.5, 'E5', .3), (11, 'D5', .2), (12.5, 'A4', 0), (14, 'C#5', .1))]; dem(B, 'E3 B3', float(H2(0)), float(H2(8)), -17.5, S_); dem(B, 'A2 G3', float(H2(8))-.1, float(H2(16)), -17.5, S_); ef(B, 'deniz', a['F08_gemiler_gider']-.4, -16, .3, .2, 3.6, .8, 1.6, yan={'salon': -6})
    # evi yok: ezgi tek nefese iner, notaları seyrelir, toza dağılır
    L = [q for q in ezgi('A') if q[0] not in (6, 12)]; kaval_ezgi(B, [(b, d+(1 if b == 4 else 0)+(2 if b == 8 else 0), n+12) for b, d, n in L], Harita((0, float(H2(16))), (16, float(H2(32)))), -8.5, .1, {'salon': -6}, vib=14, soluk=.9)
    [tel(B, float(H2(16+u)), n, -14-g, 'altin', p, S_) for u, n, p, g in ((0, 'D3', -.3, 0), (0, 'A3', -.1, 1), (3.5, 'E5', .3, 1), (6, 'C#3', -.3, 1), (8, 'B2', -.3, 1), (9, 'D5', .3, 3), (11, 'F#4', .1, 4))]; tozu(B, float(H2(26)), n=12, sure=3.2, g=-22)
    # damla
    t = m(a['F10_damla']); tel(B, t, 'A5', -10, 'altin', .1, {'salon': -4}); tel(B, t+.02, 'D2', -13, 'bas', 0, S_); x = np.sin(2*np.pi*np.cumsum(1250+900*(1-np.exp(-np.arange(6000)/SR/.012)))/SR)*np.exp(-np.arange(6000)/SR/.03); ses(B, x*db(REF-gur(x)), t-.03, -20, .1, {'salon': -5})
    # acıyanlar: ılık viol topluluğu; "Artık bizdensin" sonuna do#'e varır ve ikinci donma onu re'ye varmadan keser
    H3 = Harita((0, m('F11')-.12), (23.72, m(D[1])), (32, m(D[1])+(8.28)*.40)); L = ezgi('BK'); C3 = [(0, 'G2 D3 B3 F#4'), (6, 'F#2 D3 A3 F#4'), (8, 'F#2 C#3 A3 E4'), (12, 'B2 F#3 A3 D4'), (16, 'E2 B2 G3 D4'), (20, 'G2 D3 B3 D4'), (22, 'A2 E3 G3 E4'), (23.4, 'A2 E3 G3 C#4'), (24.02, 'B2 F#3 B3 D4'), (28, 'G2 D3 B3 D4')]
    konsort(B, [(float(H3(u)), c) for u, c in C3]+[(float(H3(33)), None)], -10, 3, S_, kabar=.4, parlak=.6, birak=2.2, kis=(0, 0, 0, .5)); yay_ezgi(B, L, H3, -7, 'tiz', -.1, {'oda': -8, 'salon': -10}, vib=20, kabar=.45, parlak=.85, kisi=3, bag=1.); tel_ezgi(B, L, H3, -11, 'lavta', .3, {'salon': -9}, sus=2.2); ceng(B, H3, 0, 22, lambda u: {0: 'G2 D3 G3 B3 D4 F#4 A4', 8: 'F#2 C#3 A3 C#4 E4 F#4 A4', 12: 'B2 F#3 A3 D4 E4 F#4 A4', 16: 'E2 B2 G3 B3 D4 E4 G4'}[max(k for k in (0, 8, 12, 16) if k <= u+1e-6)], -17, 1., (0, 2, 4, 5, 3, 4), S_, .25)
    t = a['F11_ip_duser']; ses(B, tahta(.3, B.rn(), .7, 1.1), t+.16, -15, .1); ses(B, esinti(.35, B.rn(), 500, 3500), t-.16, -19, .1); yatak(B, KAL('fisilti'), [(e('F11')-.3, 0), (e('F11@acıyordu'), .8), (e('F12')-.2, .2), (e('F12$'), .35), (D[1]+.9, .35), (e('F13$'), 0)], -15, 0, {'salon': -10})
@bolum('G', 'G01', 'H01')
def b_G(B):
    a = AN; O_ = {'oda': -8, 'salon': -15}; S_ = {'salon': -6}
    # kralın sorusu: ağır, dürüst viol topluluğu
    konsort(B, [(m('G01')-.2, 'B1 F#2 D3 F#3'), (m('G02')-.1, 'E2 B2 G3 E4'), (m('G02@niye'), 'F#2 C#3 A3 F#4'), (m('G02@Adak')-.1, 'D2 A2 F#3 D4'), (m('G02@savaş')-.1, 'F#2 C#3 A#3 E4'), (m('G02$')+.35, None)], -12.5, 2, O_, parlak=.5, birak=.6)
    t = m('G03@doğruydu')+.05; [tel(B, t+i*.03, n, -10-i, 'lavta', 0, O_) for i, n in enumerate(('D4', 'A3', 'D3'))]; t = m(a['G03_yanlis'])+.35; tel(B, t, 'E4', -9, 'altin', .1, S_); tel(B, t+.42, 'C#4', -9, 'altin', .1, S_); tel(B, t+.02, 'G2', -14, 'altin', -.3, S_)                  # aynı soru, altın tel: mi do#, cevap yok
    # yemin: el kalkar, çeng göğe çıkar, yıldızlar
    t = m(a['G04_el_kalkar'])-.1; L = N('A2 E3 A3 B3 E4 F#4 A4 B4 C#5 E5 F#5 A5 B5 E6'); [tel(B, t+1.25*(i/len(L))**.9, n, -17+.35*i, 'altin', -.6+.09*i, S_) for i, n in enumerate(L)]; tozu(B, t+1.1, 'E6 F#6 A6 B6 C#7 E7', 14, 4.5, -23)
    H = Harita((0, m('G04@Neyi')-.05), (16, m('G05')-.15)); tel_ezgi(B, ezgi('A', ok=12), H, -10, 'altin', .1, S_, sus=3); konsort(B, [(t+.5, 'A2 E3 B3 E4'), (float(H(0)), 'D3 A3 E4 F#4'), (float(H(6)), 'C#3 A3 E4 A4'), (float(H(8)), 'B2 G3 D4 F#4'), (float(H(12)), 'A2 G3 D4 E4'), (m('G05')+.1, None)], -14, 2, S_, kabar=.4)
    # "geri gelecekler": altından tehdit, davul uzakta
    H = Harita((0, m('G05')), (16, m('G05$')+.35)); yay_ezgi(B, ezgi('K', ok=-12), H, -11.5, 'pes', -.1, O_, son=float(H(15)), kisi=3, dip=.7, vib=4, parlak=.7); [vur(B, float(H(u)), 'davul', -17+2.5*u/16, 0, .6, S_) for u in (0, 4, 6, 8, 12, 14)]; dem(B, 'B1', m('G05'), m('G06')+.1, -17)
    # Atena: aydınlık beşli; "yıkılır"da yer oynar
    t = m(a['G06_atena']); konsort(B, [(m('G06')-.1, 'A2 E3 B3 E4'), (t, 'D3 A3 E4 A4'), (m('G06@Ona')-.1, 'E2 B2 G3 E4'), (m('G06@şehriniz'), 'E2 Bb2 G3 C#4'), (m(a['G06_yikilir'])+.45, None)], -12, 2, S_, birak=.7); halo(B, 'A4', t-.2, m('G06@Ona')+.5, -22); [tel(B, t+i*.05, n, -12, 'altin', -.3+.1*i, S_) for i, n in enumerate('D3 A3 E4 A4 D5 F#5'.split())]
    vur(B, m(a['G06_yikilir'])+.05, 'davul', -10, 0, .8, {'salon': -7}); ses(B, zarfla(hizla(kayit('rock_crash', .2, 70.), .6)*1., [(0, 0), (.05, 1), (1.2, .5), (2.6, 0)])*.12, a['G06_yikilir']+.05, -3, 0, {'salon': -6}, -6)
    # tuzak: ezgi en parlak hâliyle yürür, "kazanırsınız"da do#'te kesilir
    H = Harita((0, m('G06@Bilerek')-.05), (16, m('G06@Çünkü')-.10), (24, m(a['G07_muzik_susar']))); son = m(a['G07_muzik_susar']); L = ezgi('AK', 0, 24); tel_ezgi(B, [(b, d, n+12) for b, d, n in L], H, -8, 'altin', .15, S_, son=son, sus=1.8); yay_ezgi(B, L, H, -8.5, 'tiz', -.15, O_, son=son, kisi=3, birak=.10, vib=14, parlak=.9); kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if b >= 16], H, -10, .25, S_, son=son, birak=.08)
    ak = lambda u: 'D3 A3 D4 E4 F#4 A4 D5' if u < 6 else 'C#3 A3 C#4 E4 A4 C#5 E5' if u < 8 else 'E2 B2 G3 B3 E4 G4 B4' if u < 12 else 'A2 E3 A3 D4 E4 A4 D5' if u < 16 else 'B2 F#3 A3 D4 F#4 A4 D5' if u < 22 else 'A2 E3 G3 C#4 E4 G4 A4'
    ceng(B, H, 0, 23.6, ak, -14, .5, (0, 2, 4, 3, 5, 4, 6, 5), S_, .1, son=son-.05); konsort(B, [(float(H(0)), 'D3 A3 D4 F#4'), (float(H(6)), 'C#3 A3 C#4 E4'), (float(H(8)), 'E2 B2 G3 E4'), (float(H(12)), 'A2 E3 A3 E4'), (float(H(16)), 'B2 F#3 A3 F#4'), (float(H(22)), 'A2 E3 G3 E4'), (son, None)], -11, 2, S_, birak=.10, kabar=.3); [vur(B, float(H(u)), 'dum' if u % 4 == 0 else 'tek', -14 if u % 4 == 0 else -19, 0) for u in range(0, 24, 2)]
    ef(B, 'borazan', e('G06@savaşı')-.35, -13, .3, 1.32, 3.2, .02, .12, yan={'salon': -5}); [tel(B, m(a[q])+.05, n, -13, 'altin', p, S_, sus=.12) for q, n, p in (('G06_olcu_1', 'A5', -.4), ('G06_olcu_2', 'E5', .4), ('G06_olcu_3', 'B5', 0))]
    # "Alamazsınız": iplik gerilir, bağlanır
    dem(B, 'B1', m('G07@atı'), m('G08')-.2, -19, atak=1.2); t = a['G08_iplik_baglar']; ses(B, kapi_gicir(.85, B.rn(), (1., 1.3), (0, .05)), t, -17, .2, {'salon': -9}); [tel(B, m(t)+.10+i*.36, n, -12+i, 'altin', .1, S_) for i, n in enumerate(('E5', 'C#5'))]; dem(B, 'C#6', m(t)+.40, m('H01')-.2, -24, S_, vib=3, kabar=.5, atak=.5)
@bolum('H', 'H01', 'I01')
def b_H(B):
    a = AN; r = B.r; O_ = {'oda': -8, 'salon': -13}
    # çarşaf gibi deniz, ağır tören
    yatak(B, su(), [(e('G08$')+.7, 0), (e('H01'), .8), (e('H01$'), .6), (e('H02@çarşaf'), .30), (a['H02_su_kabarir']-.6, .25), (a['H02_su_kabarir']+.6, .9), (e('H02$'), .8), (e('H03'), .7), (a['H03_kapanir'], .9), (e('H04')+1, .4), (e('H05'), .3), (e('H05$')+1.2, 0)], -9, 0, {'acik': -13})
    dem(B, 'B1 F#2', m('H01')-.3, m('H02')+.3, -17.5); [vur(B, t, 'dum', -15, -.1) for t in np.arange(m('H01')+.15, m('H01$')+.6, 1.24)]; H = Harita((0, m('H01')+.2), (8, m('H01@kurban'))); tel_ezgi(B, ezgi('A', 0, 8), H, -11, 'lavta', .15, O_, sus=2.4); tel(B, m('H01@İki')+.1, 'A4', -13, 'lavta', .3, O_); tel(B, m('H01@oğlu')+.1, 'F#4', -13, 'lavta', .35, O_)
    # tek düz ses; sonra su kabarır, iki çizgi yaklaşır
    dem(B, 'F#5', m('H02')-.2, m(a['H02_su_kabarir'])+.6, -20, {'salon': -7}, vib=2, atak=1.2); ef(B, 'kabarma', a['H02_su_kabarir']-1.1, -9, -.2, 0, 4.6, .4, 1.2, yan={'acik': -8}); t0, t1 = m(a['H02_su_kabarir'])-.2, m('H03')-.05
    titre(B, 'B1 F#2 C3 F3', t0, t1, -9.5, ((0, .1), (.45, .5), (.9, 1), (1, .8))); titre(B, 'C5 F#5', m(a['H02_yilanlar']), t1, -14, ((0, .05), (.8, .8), (1, 1)), 14.)
    for ses_, n0, p, g in (('tenor', nota('F#4'), -.5, -13), ('tenor', nota('C4'), .5, -13)):          # iki yılan: yarım seslerle birbirine dolanan iki viol
        q = [(n0+d, .30-.004*i, -5+6*i/26) for i, d in enumerate(([0, 1, 0, -1, 0, 1, 2, 1, 0, 1, 0, -1, -2, -1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5]))]; T = sum(x[1] for x in q); k_ = (t1-m(a['H02_yilanlar'])+.25)/T; B.koy('calgi', yay([(x[0], x[1]*k_, x[2]) for x in q], ses_, B.rn(), port=.035, vib=0, atak=.04, dip=.25, parlak=.9, hisir=.12, birak=.1), m(a['H02_yilanlar'])-.25, g+4.5, p, O_)
    [ef(B, 'tislama', a[q]+d, g, p, 0, 2.8, .15, .8, yan={'acik': -9}) for q, d, g, p in (('H02_yilanlar', .3, -15, -.5), ('H02_ibik', -.1, -13, .5))]; vur(B, m(a['H02_ibik']), 'davul', -12, 0, .7)
    # dolanma: ezginin başı incecik başlar, boğulur; çember daralır
    t0, t1 = m('H03')-.05, m(a['H03_kapanir']); T = t0; i = 0; M_ = ('B2', 'C3', 'A#2', 'B2', 'D3', 'C3')
    while T < t1-.05: u = (T-t0)/(t1-t0); h = .235-.115*u; [tel(B, T, nota(M_[i % 6])+o, -15+4*u-(4 if o else 0), 'lavta', (-.35, .35)[i % 2], sus=.2) for o in (0, 12)]; i % 6 == 0 and vur(B, T, 'dum', -13+4*u, 0); T += h; i += 1
    titre(B, 'B2 F3 C4', t0, t1, -8, ((0, .25), (.55, .7), (1, 1)), birak=.05); titre(B, 'F5 F#5', m(a['H03_dolanma_1']), t1, -12.5, ((0, .1), (1, 1)), 15., birak=.03); T2 = t0; q = []
    while T2 < t1-.05: u = (T2-t0)/(t1-t0); h = .235-.115*u; q.append((nota(M_[len(q) % 6])-(12 if nota(M_[len(q) % 6]) > 47 else 0), h, -3+5*u)); T2 += h
    [B.koy('calgi', yay(q, 'pes', B.rn(), atak=.03, birak=.05, dip=.8, parlak=1., hisir=.16, vib=0), t0, -8.5, p, O_) for p in (-.35, .3)]; [vur(B, m(a[q])+.05, 'davul', g, 0, .85) for q, g in (('H03_dolanma_1', -9.5), ('H03_dolanma_2', -8), ('H03_kapanir', -6.5))]; [tel(B, m('H03@çocuklara')+q, n, -9.5, 'lavta', .3, O_, sus=.35, v=.7) for q, n in ((0, 'F#5'), (.36, 'E5'), (.50, 'F#5'))]
    [ef(B, 'tislama', a[q]-.2, g, p, 0, 2.4, .1, .6, yan={'acik': -9}) for q, g, p in (('H03_dolanma_1', -14, .4), ('H03_dolanma_2', -12, -.4))]; [ses(B, gicirti(.8, ((0, 26), (1, 60)), B.rn(), .8, .2, .8, 1.2), a[q]+.1, -15, p) for q, p in (('H03_dolanma_1', .3), ('H03_dolanma_2', -.3))]
    # kaçış, fısıltı
    t = a['H04_kacis']; x = KAL('panik'); yatak(B, x, [(t-.25, 0), (t+.15, 1), (e('H04@kaçıştı$'), .7), (e('H04@Sonra')+.3, 0)], -6.5, .1, {'acik': -8}); ef(B, 'battle', t-.05, -10, .5, .0, 1.3, .02, .6, yan={'acik': -5}); ef(B, 'adim', t, -12, -.4, 0, 4.6, .05, 1., us=.2, hiz=1.7)
    yatak(B, KAL('fisilti'), [(e('H04@Sonra'), 0), (a['H04_fisilti'], .8), (e('H04$'), 1), (e('H05'), .7), (e('H05$'), .8), (D[2]+1., .8), (e('I01')+.2, 0)], -9, 0, {'acik': -10}); dem(B, 'B1 F#2', m('H04')-.2, m('H05')+.2, -18)
    # "ya haklıysa": karanlık topluluk K cümlesini söyler; üçüncü donma do#'te keser, demir çalar, müzik görüntüyü beklemeden re'yi örter
    H = Harita((0, m(D[2])-7.55*.44), (7.55, m(D[2])), (16, m(D[2])+8.45*.40)); t0 = m('H05')-.1
    konsort(B, [(t0, 'B1 F#2 B2 F#3'), (float(H(0)), 'B1 F#2 D3 B3'), (float(H(4)), 'G1 D2 D3 B3'), (float(H(6)), 'F#1 C#2 A#2 C#4'), (float(H(8)), 'B1 F#2 D3 B3'), (float(H(17)), None)], -11, 2, O_, parlak=.5, birak=1.6); yay_ezgi(B, ezgi('K'), H, -8, 'tenor', -.1, O_, vib=14, kabar=.4, parlak=.75, kisi=3, bag=.6); tel_ezgi(B, ezgi('K'), H, -13, 'lavta', .25, O_, sus=2.)
def alay_esl(B, c, t, u0=0, u1=16, g=0., alkisli=False):
    """şarkının altındaki yürüyüş: çerçeve davul ve boş beşli lavta; çocukların fa#'i iki perde arasında olduğu için üçlü çalınmaz. t: cümlenin ilk vuruşu (müzik zamanı)"""
    H = cocuk_H(c, t); kap = c % 2 == 1
    for u in range(int(np.ceil(u0)), int(np.ceil(u1))):
        x = float(H(u))
        if u in (0, 4, 8, 12): vur(B, x, 'dum', -11+g-(0 if u in (0, 8) else 3), -.05)
        if u in (2, 6, 10, 14, 7, 15): vur(B, x, 'tek', -16+g-(0 if u < 15 and u != 7 else 3), .1)
        if alkisli and u in (2, 6, 10, 14): vur(B, x, 'alkis', -12+g, 0)
        if u in (0, 6, 8, 12): [tel(B, x+i*.011, n, -13+g-(0 if u in (0, 8) else 2), 'lavta', -.35+.1*i, {'acik': -11}, sus=.4) for i, n in enumerate(('D3 A3 D4 A4' if u == 0 else 'A2 E3 A3 E4' if u == 6 or not kap else 'G2 D3 G3 D4' if u == 8 else 'B2 F#3 B3').split())]
@bolum('I', 'I01', 'J01')
def b_I(B):
    """eşik: hep fonda duyulan ezgi çocukların ağzında. 1) kesilir, geç döner 2) kesilir, çabuk döner 3) susmaz 4) yükselir"""
    a = AN; r = B.r; Y = {'acik': -11}; k = KAL('soz')
    yatak(B, k, [(e('I01')-.2, .35), (a['I01_at_carpar'], .5), (a['I01_at_carpar']+.3, 1), (e('I01@Düşmanın'), .5), (a['I01_duvar_yikilir'], .8), (e('I02'), .7), (a['I03_at_durur'], .75), (a['I03_at_durur']+.12, .0), (a['I05_cekerler'], .0), (a['I05_cekerler']+.6, .5), (a['I05_at_durur'], .5), (a['I05_at_durur']+.1, .06), (a['I06_cekerler'], .1), (a['I06_cekerler']+.5, .6), (a['I08_sarki_yukselir'], .7), (a['I08_sarki_yukselir']+.5, 1), (e('J01'), .9), (e('J01')+3, .0)], -11, 0, Y)
    # at kapıya çarpar; tokmaklar; duvar iner
    t = a['I01_at_carpar']; ses(B, tahta(1., B.rn(), 2.6), t, -5, 0, {'karin': -7, 'acik': -8}); vur(B, m(t), 'davul', -11, 0, .8); ses(B, kapi_gicir(.9, B.rn(), (.5, .7), (0, .1)), t+.12, -14, 0, {'acik': -8}); dem(B, 'B1 F#2', m('I01')-.2, m(a['I01_duvar_yikilir']), -17)
    for i in range(5): t = a[f'I01_tokmak_{i+1}']; ses(B, kazma(B.rn()), t, -7+.6*i, (-.4, .35, -.15, .5, 0)[i], {'acik': -7}); vur(B, m(t), 'dum', -11+.5*i, 0); vur(B, m(t)+.26, 'tek', -17+.5*i, .2)
    t = a['I01_duvar_yikilir']; ef(B, 'yikim_1', t, -5, 0, 0, 3., .003, .8, yan={'acik': -6}); ef(B, 'tas', t+.35, -14, .4, 2., 5., .2, 1., yan={'acik': -8}); vur(B, m(t), 'davul', -9, 0, .9, {'salon': -10}); ses(B, cirpinti(1.8, B.rn(), 26)*.10, t+.5, 0, -.2, Y)
    ef(B, 'borazan', a['I02_borazan'], -13, .45, 0, 4.2, .01, .3, yan={'acik': -4})
    for q, p in (('I02_tekerlek_1', -.3), ('I02_tekerlek_2', .3)): ses(B, tahta(.8, B.rn(), 1.1), a[q], -13, p, Y); ses(B, tahta(.6, B.rn(), .8), a[q]+.17, -17, p, Y)
    ses(B, kapi_gicir(.9, B.rn(), (.75, 1.05), (0, .1)), a['I02_ip']-.1, -14, .2, Y)
    # tekerlekler: her çekişte yürür, her duruşta tok diye durur
    for t0, t1, g in ((a['I02_sarki_baslar']-.5, a['I03_at_durur'], -13), (a['I05_cekerler'], a['I05_at_durur'], -11), (a['I06_cekerler'], a['I06_at_durur'], -12.5), (a['I07_cekerler'], a['I07_at_durur'], -13), (a['I08_cekerler'], e('J01')+3.5, -14)):
        y = araba(t1-t0+.05, B.rn(), .95, t1-t0 if t1 < e('J01') else None); y = zarfla(y, [(0, 0), (.45, 1), (t1-t0-1.5, 1), (t1-t0+.05, 1 if t1 < e('J01') else 0)]); ses(B, y, t0, g, -.1, Y); ses(B, kapi_gicir(.75, B.rn(), (.75, 1.05), (0, .05)), t0-.25, -12, .3, Y)
        if t1 < e('J01'): ses(B, tahta(.9, B.rn(), 2.2), t1-.02, -8, 0, {'karin': -8, 'acik': -10}); ses(B, kapi_gicir(.35, B.rn(), (.6, .9), (0, .02)), t1+.03, -19, 0, Y)
    # giriş: lavta ezgiyi son kez tek başına söyler, sonra çocuklar alır
    s0 = m(a['I02_sarki_baslar']); H = Harita((0, s0-16*.234), (16, s0)); tel_ezgi(B, ezgi('K'), H, -7.5, 'lavta', -.1, Y, sus=1.2); [vur(B, float(H(u)), 'dum' if u % 8 == 0 else 'tek', -13 if u % 8 == 0 else -17, 0) for u in (0, 2, 4, 6, 8, 10, 12, 14)]; [tel(B, float(H(u))+i*.011, n, -14, 'lavta', -.3, Y, sus=.4) for u, L in ((0, 'D3 A3 D4'), (6, 'A2 E3 A3'), (8, 'G2 D3 G3'), (12, 'A2 E3 A3')) for i, n in enumerate(L.split())]
    def soyler(c, t, g, u0=0., u1=16., kes=.14, pan=0., yan=None, son_c=None): x, on = cocuk(c, u0, u1, .03, kes, son_c=son_c); B.koy('calgi', x, t-on, g, pan, yan or {'acik': -13})
    P0 = lambda c, d: s0+P_[c][0]-P_[d][0]
    # 1. tur: iki cümle, üçüncüsü fa#'te kesilir
    g = -4.; soyler(0, s0, g, 0, 5., .07, son_c=2); alay_esl(B, 0, s0); alay_esl(B, 1, P0(1, 0)); alay_esl(B, 2, P0(2, 0), 0, 5)
    # 2. tur: geç, çekingen; do#'te kesilir
    t = m(a['I05_sarki_gec_baslar']); soyler(3, t, g-1.5, 0, 7.4, .07); alay_esl(B, 3, t, 2, 7.4, -2)
    # 3. tur: demirden yarım saniye sonra; üçüncü demirin üstünden susmadan geçer
    t = m(a['I06_sarki_cabuk_baslar']); t4 = m(a['I08_sarki_yukselir']); t2 = max(t+P_[3][0]-P_[2][0]-.12, t4-(P_[1][14]-P_[1][0])-.10); soyler(2, t, g+.5); soyler(1, t2, g+.5); alay_esl(B, 2, t, g=.5); alay_esl(B, 1, t2, 0, 13, .5)
    # 4. tur: iki kat çocuk, arkalarında büyükler, alkış, kaval
    for j, (c, d) in enumerate(((0, 2), (3, 1))):
        t = t4 if j == 0 else t4+P_[1][0]-P_[0][0]-.05; soyler(c, t, g+4.5, pan=-.15); soyler(d, t+.015, g+3., pan=.2); alay_esl(B, c, t, g=3.5, alkisli=True); H = cocuk_H(c, t); L = ezgi('AK'[j]); kaval_ezgi(B, [(b, q, n+12) for b, q, n in L], H, -8, .3, Y); tel_ezgi(B, [(b, q, n+12) for b, q, n in L], H, -9, 'lavta', -.3, Y, sus=1.)
        t0, S_ = soz(L, H, kabart=.5); S_ = [(q[0], q[1], q[2] if len(q) > 2 else 0, 'y' if i % 3 == 1 else 'a') for i, q in enumerate(S_)]
        for tur, ok, n, g_ in (('erkek', -12, 7, -12), ('kadin', 0, 6, -13)): x = sakla(f'koro_{tur}_{j}_{hashlib.md5(repr([(round(q[1], 2)) for q in S_]).encode()).hexdigest()[:6]}', lambda: soyle([(q[0]+ok if q[0] else None, *q[1:]) for q in S_], tur, n, np.random.default_rng(j+3), zor=.75, akort=32, dagil=.045, oynak=3.2, egim=1.3, soluk=.06, vib=10), soyle, CL._sarkici, (tur, ok, n, j)); B.koy('calgi', x, t0-SOYLE_ON, g_, 0, {'acik': -9})
    co = KAL('cosku'); yatak(B, co, [(a['I08_sarki_yukselir']-.1, 0), (a['I08_sarki_yukselir']+.5, .8), (e('I08$'), .9), (e('I08$')+1.4, 1), (e('J01')+1.5, 0)], -8, 0, Y)
@bolum('J', 'J01', 'K01')
def b_J(B):
    a = AN; Y = {'acik': -6}; O_ = {'oda': -9, 'salon': -13}
    def uzak(c, t, g, f): x, on = cocuk(c); x = alc(x, f, n=1); B.koy('calgi', x*db(REF-gur(x)), t-on, g, .35, Y, -4)
    # şarkı uzaklaşır; ona karşı yürüyen tek ses: ezginin aynadaki tersi (fa# sol fa# sol la# | si)
    t = m(a['I08_sarki_yukselir'])+P_[1][0]-P_[0][0]-.05+P_[3][16]-P_[3][0]-.05
    for i, c in enumerate((2, 3, 0, 1)):
        if t > m('J02')-1.0: break
        uzak(c, t, -11-2.2*i, 1700-330*i); [vur(B, float(cocuk_H(c, t)(u)), 'dum', -19-2*i, .3, yan=Y) for u in (0, 4, 8, 12)]; t += P_[c][16]-P_[c][0]
    AY = [(0, 3, 'F#5'), (3, 1, 'G5'), (4, 2, 'F#5'), (6, 1, 'G5'), (7, 1, 'A#5'), (8, 6, 'B5'), (16, 3, 'F#5'), (19, 1, 'G5'), (20, 2, 'F#5'), (22, 1, 'G5'), (23, 1, 'A#5'), (24, 6, 'C#6')]; H = Harita((0, m('J01@bir')), (32, m('J01$')+.35)); yay_ezgi(B, [(b, d, nota(n)) for b, d, n in AY], H, -8.5, 'tiz', -.2, O_, kisi=1, vib=30, hiz=6.1, kabar=.5, parlak=1., birak=.2); titre(B, 'F#2 C#3', m('J01@bir'), m('J02')-.02, -15, ((0, .2), (.7, .7), (1, 1)), birak=.04); titre(B, 'G3', m('J01@Olacakları'), m('J02')-.02, -18, ((0, .1), (1, 1)), birak=.04)
    # sözü duvara çarpar, düşer
    t = a['J02_soz_duvara_carpar']; vur(B, m(t), 'davul', -8, 0, .9, {'salon': -7}); ses(B, kazma(B.rn(), .15, .95), t, -10, .2, {'acik': -5}); ses(B, zarfla(cirpinti(1.3, B.rn(), 16), [(0, 1), (1.3, .1)])*.10, t+.10, 0, .2, Y); x, S_ = 0, [((nota('F#5'), nota('F#5')), .01)]
    y = yay([('F#4', 1.2)], 'tenor', B.rn(), birak=.5, vib=0); n = len(y); ix = np.cumsum(2**(-np.clip(np.arange(n)/SR/.95, 0, 1)**1.4*14/12)); y = np.interp(ix, np.arange(n), y); B.koy('calgi', zarfla(y, [(0, 1), (1.0, .4), (1.5, 0)]), m(t)+.02, -13, .1, O_)
    # kimse dönüp bakmadı: şarkı uzakta, neşeyle sürüyor
    t = m('J03')-.35; q = [(0, t), (1, t+P_[1][0]-P_[0][0])]
    for i, (c, t_) in enumerate(q): uzak(c, t_, -10-3.5*i, 1500-500*i); [vur(B, float(cocuk_H(c, t_)(u)), 'dum' if u % 8 == 0 else 'tek', -17-3*i, .3, yan=Y) for u in (0, 4, 8, 12)]
    yatak(B, KAL('soz'), [(e('J02$')+.9, 0), (e('J03'), .8), (e('J03$'), .5), (e('J03$')+1.5, 0)], -15, .2, Y, -3)
@bolum('K', 'K01', 'L01')
def b_K(B):
    a = AN; r = B.r; S_ = {'salon': -6}; O_ = {'oda': -8, 'salon': -13}
    yatak(B, cirpir(9, B.rn(), 6), [(e('J03$')+.2, 0), (e('K01'), 1), (D[3]+.5, .9), (e('K02'), .4), (e('K02@Gemiler'), .16), (e('K03'), 0)], -19, 0, {'acik': -10})
    # ninni: ezgi iki kat yavaş; dördüncü donma do#'te keser, demirden sonra re yükselerek gelir
    d4 = m(D[3]); u = (d4-m('K01')+.05)/7.5; H = Harita((0, d4-7.5*u), (7.5, d4), (8, d4+.20), (12, m('K02')+.75), (16, m('K02@Gemiler')-.15)); L = ezgi('K'); tel_ezgi(B, L, H, -7.5, 'lavta', .05, {'oda': -9, 'salon': -9}, sus=2.4); yay_ezgi(B, [q for q in L if q[0] < 8], H, -13, 'tenor', -.2, {'salon': -7}, vib=8, kabar=.3, parlak=.4, uc=5000, kisi=2)
    [tel(B, float(H(v)), n, -13, 'lavta', -.25, {'salon': -8}) for v, n in ((0, 'B2'), (1.5, 'F#3'), (3, 'D3'), (4, 'G2'), (5, 'D3'), (6, 'A2'), (7, 'E3'))]; konsort(B, [(float(H(0))-.3, 'B1 F#2 D3 F#3'), (float(H(4)), 'G1 D2 B2 F#3'), (float(H(6)), 'A1 E2 G2 E3'), (float(H(8)), None)], -16, 2, S_, parlak=.35, uc=4500, birak=.3)
    t = float(H(8)); t1 = m('K02@Gemiler')+.2; q = dict(kabar=.0, birak=1.6, atak=.22, parlak=.75, vib=14); [dem(B, n, t, t1, g, {'salon': -6, 'oda': -10}, **q) for n, g in (('G1', -7), ('G2', -7.5), ('D3', -7.5), ('B3', -8), ('D4', -6.5), ('F#4', -9))]; [tel(B, t+i*.03, n, -7, tur, 0, S_) for i, (n, tur) in enumerate((('G1', 'bas'), ('D4', 'lavta'), ('D5', 'altin'), ('F#5', 'altin')))]; halo(B, 'D5', t, t1, -18)
    # gemiler: aynı ezgi suyun üstünden, altında kürek
    yatak(B, su(), [(e('K02')-.2, 0), (e('K02@deniz'), .7), (e('K02@Gemiler'), .8), (e('K02$'), .7), (e('K03$'), .3), (e('K04')-.2, 0)], -11, 0, {'salon': -12}); H = Harita((0, m('K02@Gemiler')-.10), (8, m('K02@Aslında')), (24, m('K02$')-.10)); L = ezgi('AK', 0, 24); son = m('K02$')+.4; kaval_ezgi(B, [(b, d, n+12) for b, d, n in L], H, -8.5, .15, {'salon': -7}, vib=10, son=son, bag=.5)
    T = np.arange(m('K02@Gemiler'), m('K03')-.1, .62)
    for i, t in enumerate(T): x = i/len(T); tel(B, t, ('B1', 'F#2', 'B1', 'F#2', 'G1', 'D2', 'A1', 'E2')[i % 8], -13+3*x, 'bas', 0, O_, sus=.6); i % 2 == 0 and (vur(B, t, 'davul', -21+5*x, 0, .5, S_), ef(B, 'water', e('K02@Gemiler')+i*.62+.05, -21+2*x, .3*(-1)**(i//2), .2+.4*(i % 4), .9+.4*(i % 4), .08, .35, yan={'salon': -9}))
    titre(B, 'B2 F#3', m('K02@Gemiler'), m('K03')+.1, -17, ((0, .1), (1, .8)), yan=S_); ef(B, 'tislama', e('K02@yılanların'), -23, -.5, .2, 2.6, .5, 1., yan={'salon': -5})
    # ateş işareti
    t = a['K03_alev']; ef(B, 'mesale', t-.03, -8, .1, 0, 2.6, .004, 1.2, yan={'salon': -8}); [tel(B, m(t)+q, n, -11, 'altin', p, S_) for q, n, p in ((.05, 'B4', .1), (.30, 'F#5', .2))]; dem(B, 'F#1 F#2', m('K03')-.1, m('K04')+.2, -14, S_, birak=.8); titre(B, 'C#4', m(t), m('K03$')+.5, -18, ((0, 1), (1, .1)), yan=S_)
    # sürgü: müzik yok; tahta, demirsiz
    t0, t1 = a['K04_surgu_kayar'], a['K04_surgu_dayanir']; n = int((t1-t0+.02)*SR); u = np.arange(n)/SR; x = bant(r.standard_normal(n), 280, 2300, n=1)*(.45+.55*np.abs(np.sin(np.pi*np.cumsum(26+9*yavas(r, n, 5, SR))/SR))**.7)*np.interp(u/u[-1], [0, .08, .9, 1], [0, .8, 1, .2]); ses(B, x*db(REF-gur(x)), t0, -12, .1, {'karin': -6}); ses(B, gicirti(t1-t0, ((0, 24), (1, 46)), B.rn(), .9, .25, .8), t0, -13, .1, {'karin': -6}); ses(B, tahta(.9, B.rn(), 1.25), t1-.004, -6, .1, {'karin': -4, 'salon': -16})
    ses(B, zarfla(kapi_gicir(1.5, B.rn(), (.5, .72), (0, .15)), [(0, 0), (.1, 1), (1., .8), (1.5, 0)]), a['K04_kapak_aralanir'], -11, 0, {'karin': -5, 'salon': -15}); ses(B, kapi_gicir(.4, B.rn(), (.9, 1.1), (0, .02)), e('K05@ip')-.05, -21, .2)
    tel(B, m('K05')-.35, 'F#4', -10, 'lir', 0, O_)
    # "O el benimdi": çengin iki notası, bir oktav aşağıda; üçüncüsü yine yok
    t = m(a['K06_vurus']); vur(B, t, 'davul', -9, 0, .8, {'salon': -7}); [tel(B, t+q, n, g, tur, p, S_) for q, n, g, tur, p in ((0, 'A1', -8, 'bas', 0), (.02, 'E3', -9, 'altin', -.2), (.05, 'E4', -6, 'altin', .1), (.85, 'F#1', -9, 'bas', 0), (.87, 'C#3', -10, 'altin', -.2), (.90, 'C#4', -6, 'altin', .1))]; dem(B, 'A1 E2', t, t+.9, -14, S_, atak=.1); dem(B, 'F#1 C#2', t+.85, m('L01')+.1, -14, S_, atak=.1, birak=1.)
@bolum('L', 'L01', 'M01')
def b_L(B):
    a = AN; S_ = {'salon': -6}; O_ = {'oda': -9, 'salon': -15}
    # üç isim yeniden: mi do# ve boğuk tel; sonra "Sinon" kayıp re'dir, filmin ilk ve tek tam kararı
    t = m('L01@üç'); [(tel(B, t+q, n, -13, 'altin', p, S_), tozu(B, t+q, n=2, sure=.2, g=-27)) for q, n, p in ((0, 'E6', -.3), (.30, 'C#6', 0), (.58, 'D6', .3))]
    for q, L in (('L01_truva', (('A2', -10, 'bas'), ('E3', -14, 'lavta'), ('E4', -6, 'lir'))), ('L01_priamos', (('F#2', -10, 'bas'), ('C#3', -14, 'lavta'), ('C#4', -6, 'lir')))): [tel(B, m(a[q])+.03*i, n, g, tur, 0, O_) for i, (n, g, tur) in enumerate(L)]
    bogul(B, m(a['L01_gizli_isim']), 'D4', -10, .1); t = m(a['L02_sinon']); konsort(B, [(m('L02')-.15, 'E2 B2 G3 D4'), (m('L02@benim')-.05, 'A1 E2 G3 C#4'), (t, 'D2 A2 F#3 D4'), (m('L03')+.2, None)], -11.5, 3, S_, parlak=.6, birak=1.4, kabar=.3); [tel(B, t+q, n, g, tur, p, S_) for q, n, g, tur, p in ((0, 'D2', -8, 'bas', 0), (0, 'D4', -4, 'lir', 0), (.01, 'A3', -11, 'lavta', -.2), (.02, 'D5', -9, 'altin', .2), (.04, 'F#5', -13, 'altin', .35), (.06, 'D6', -14, 'altin', .1))]; tozu(B, t+.1, 'D6 F#6 A6 D7', 7, 1.6, -22)
    # herkes kendi sesiyle: rahibin koşan pesi, kralın topluluğu, Kassandra'nın aynası; genç adam anlatıcının liriyle
    H = Harita((0, m('L03')), (8, m('L03')+8*.155)); [B.koy('calgi', yay(soz(ezgi('A', 0, 8, -12), H)[1], 'pes', B.rn(), atak=.035, birak=.1, dip=.75, parlak=.9, hisir=.12, vib=0), m('L03'), -11, p, O_) for p in (-.3, .2)]; t = m('L03@kral'); konsort(B, [(t-.05, 'B1 F#2 D3 F#3'), (t+1.35, None)], -12, 2, O_, birak=.4)
    t = m('L03@Kassandra'); yay_ezgi(B, [(0, 3, nota('F#5')), (3, 1, nota('G5')), (4, 2, nota('F#5')), (6, 1, nota('G5')), (7, 1.6, nota('A#5'))], Harita((0, t), (8, t+1.75)), -11, 'tiz', -.2, O_, kisi=1, vib=30, hiz=6.1, parlak=1., birak=.2); t = m('L03@genç'); tel_ezgi(B, ezgi('A', 0, 9), Harita((0, t), (8, t+8*.27)), -7, 'lir', .05, O_, sus=1.8); dem(B, 'B1 F#2', t, m('L04')+.2, -19)
    # altın dökülür: masalın çengi aynı cümleyi söyler, notaları eksilir, akordu düşer
    H = Harita((0, m('L04')-.1), (16, m('L04@Odisseus')-.05), (32, m('L04@Kuzenimdi')-.15)); r = B.r
    for i, (b, d, n) in enumerate(ezgi('AK')):
        if i in (4, 6, 8, 10, 11, 13): tel(B, float(H(b)), 'F#4', -20, 'altin', .2, S_, sus=.05); continue
        x = tel_ses(n+12, 'altin', .5, i); k = np.cumsum(2**(-np.clip((np.arange(len(x))/SR-.18)/1.2, 0, 1)*(.25+.16*i)/12*2)); x = np.interp(k, np.arange(len(x)), x); B.koy('calgi', x, float(H(b)), -10-.25*i, .15, S_)
    t = a['L04_altin_dokulur']; ef(B, 'dokulme', t, -15, .1, 0, 3.8, .01, .6, hiz=.8, yan=S_); ef(B, 'altin', t+.2, -19, 0, .3, 4.5, .1, 1., yan=S_); dem(B, 'B1 F#2', m('L04'), m('L04@Kuzenimdi')-.1, -17); t = m(a['L04_kuzen']); vur(B, t, 'davul', -11, 0, .7, S_); [tel(B, t+i*.03, n, -10, 'bas' if i == 0 else 'lavta', -.1, O_) for i, n in enumerate(('E2', 'B2', 'G3'))]
    [ses(B, tahta(.4, B.rn(), .95), e('L04@vardı$')+.12+q, -16+g, .1, {'karin': -2}, -5) for q, g in ((0, 0), (.21, -2))]
    # yılanlar tanrıların işiydi
    yatak(B, su(), [(e('L05')-.4, 0), (e('L05')+.6, .8), (e('L05$'), .5), (e('L06'), 0)], -11, 0, {'salon': -12}); ef(B, 'tislama', e('L05')-.1, -21, -.4, .1, 2.8, .4, 1., yan={'salon': -7}); dem(B, 'B1 C3', m('L05')-.2, m('L05@Ama'), -17, S_); dem(B, 'B1 F#2', m('L05@Ama'), m('L06')+.1, -18, S_)
    # üç basamak; sonra tek viol; sonra duvar
    for q, c, g in (('L06_on_yil', 'B1 F#2 D3 B3', -12), ('L06_bin_gemi', 'E2 B2 G3 E4', -11), ('L06_asil', 'F#2 C#3 A#3 F#4', -10)): t = m(a[q]); konsort(B, [(t-.03, c), (t+1.05, None)], g, 3, O_, atak=.06, birak=.35, parlak=.8, kabar=0.); vur(B, t, 'davul', g+.5, 0, .8, S_)
    t0, t1 = m('L06@Ben')-.05, m('L06$')+.02; H = Harita((0, t0), (8, t1), (16, m('M01')+.1)); yay_ezgi(B, ezgi('K', 0, 10), H, -7.5, 'tenor', -.1, {'oda': -8, 'salon': -13}, kisi=1, vib=20, kabar=.4, parlak=.9, birak=.8); t = a['L06_duvar']; ef(B, 'yikim_1', t, -6.5, 0, 0, 3., .003, .9, yan={'salon': -7}); vur(B, m(t), 'davul', -8.5, 0, .9, {'salon': -6})
    konsort(B, [(t1, 'B1 F#2 D3 D4'), (m('M01')-.25, None)], -10, 3, S_, atak=.12, birak=1., kabar=.0)
@bolum('M', 'M01', 'N01')
def b_M(B):
    a = AN; S_ = {'salon': -6}; O_ = {'oda': -9, 'salon': -15}
    dem(B, 'B1 F#2', m('M01')-.1, m('M01@Sen')-.08, -16.5, birak=.12, atak=.6); [tel(B, m(a[f'M02_levha_{i+1}']), 'D5', -13, 'altin', -.45+.3*i, O_, sus=.07) for i in range(4)]
    # (geri sarma ve dört tekrar: müzik yok. Bkz. geri_sar)
    dem(B, 'F#1 F#2', m('M05'), m(a['M05_kapak_aralanir'])-.05, -18, birak=.15); t = a['M05_kapak_aralanir']; ses(B, zarfla(kapi_gicir(.75, B.rn(), (.55, .75), (0, .05)), [(0, .3), (.1, 1), (.75, .4)]), t+.02, -13, 0, {'karin': -5, 'oda': -12}); [tel(B, m('M05')+i*.16, 'D5', -16, 'altin', -.45+.3*i, O_, sus=.07) for i in range(4)]
    # masalın gemileri bir an döner, soru gelince susar
    H = Harita((0, m('M06')-.05), (12, m('M06@Gemiler')-.75)); tel_ezgi(B, [(b, d, n+12) for b, d, n in ezgi('C', 0, 12)], H, -10, 'altin', .1, S_, sus=1.6, son=m('M06@Gemiler')-.3); [tel(B, float(H(u)), n, -14, 'altin', p, S_, sus=1.6) for u, n, p in ((0, 'E3', -.3), (2, 'B3', -.1), (4, 'G3', -.2), (6, 'B2', -.3), (8, 'A2', -.3), (9, 'E3', -.1))]
    # "İkinize de ben anlattım": lirin iki notası
    t = m('M08@Onlar')-.1; konsort(B, [(t, 'G1 D2 B2 F#3'), (m('M09')-.1, 'A1 E2 G2 E3'), (m('M09$')+.45, None)], -14.5, 2, S_, parlak=.4, uc=5000, birak=.7); t = m('M09$')+.10; tel(B, t, 'E4', -7, 'lir', 0, O_); tel(B, t+.45, 'C#4', -7.5, 'lir', 0, O_)
@bolum('N', 'N01', DUR)
def b_N(B):
    """müziksiz: yalnız olan bitenin sesi. Sürgüden sonra, bitiş ekranında tek lir: ezgi do#'te kalır"""
    a = AN; r = B.r; Y = {'acik': -9}
    t = a['N02_kapak']; ses(B, zarfla(kapi_gicir(1.6, B.rn(), (.5, .8), (0, .1)), [(0, 0), (.1, 1), (1.6, .3)]), t-.1, -9, 0, {'karin': -5, 'salon': -13}); [ses(B, tahta(.6, B.rn(), q), a['N02_atlarlar']+d, g, p, {'acik': -8, 'karin': -10}) for d, q, g, p in ((0, .95, -11, -.2), (.31, .8, -13, .15), (.52, 1.0, -12, .3), (.93, .85, -14, -.35), (1.16, .9, -14, 0))]
    t = a['N02_kapilar']; ses(B, kapi_gicir(1.7, B.rn(), (.4, .6), (0, .15)), t-.1, -10, -.1, {'salon': -7}); ef(B, 'parmaklik', t+.15, -15, .2, 0, 1.9, .05, .3, yan={'salon': -7}); ses(B, tahta(1., B.rn(), 2.6), e('N02@açtılar$')+.10, -6, 0, {'salon': -7})
    x = alc(KAL('panik'), 1900, n=1); yatak(B, x*db(REF-gur(x)), [(e('N02@uykusunda'), 0), (e('N02@bastılar'), .9), (e('N02@bastılar$')+.5, 1), (e('N02@o'), .4), (a['N02_yangin'], .3), (e('N03')+.6, 0)], -11, 0, {'salon': -5}, -4); ef(B, 'mesale', a['N02_yangin']-.03, -8, 0, 0, 2.6, .005, 1., yan={'salon': -8}); f_ = dongule(kayit('ates_yakin', 0., 100.)*.5+kayit('ates', .5, 90.)*1., 1.); yatak(B, f_, [(a['N02_yangin'], 0), (a['N02_yangin']+.6, 1), (e('N02$')+.6, .9), (e('N03')+.8, .3), (e('N03@Truvalılar')+.6, 0)], -9, 0, {'salon': -12})
    ses(B, kapi_gicir(.6, B.rn(), (.8, 1.1), (0, .03)), a['N03_ip'], -14, .2, {'oda': -9}); ef(B, 'deniz', e('N04@kumsalda')-.6, -14, 0, .1, 4.2, 1., 2., yan={'acik': -12})
    ef(B, 'dokulme', a['N04_harfler_dokulur'], -9, .1, 0, 3.4, .004, 1.6, yan={'oda': -7, 'salon': -14}); t = a['N05_ip_gicirdar']; ses(B, zarfla(kapi_gicir(2.5, B.rn(), (.70, .95), (.05, .35)), [(0, 0), (.15, 1), (2., .9), (2.5, 0)]), t, -10.5, .1, {'karin': -6, 'oda': -13})
    t = a['N06_surgu_kapanir']; n = int(.34*SR); x = bant(r.standard_normal(n), 280, 2300, n=1)*(.4+.6*np.abs(np.sin(np.pi*np.arange(n)/SR*34)))*np.interp(np.arange(n)/n, [0, .2, .92, 1], [0, .7, 1, 0]); ses(B, x*db(REF-gur(x)), t-.33, -12, 0, {'karin': -6}); ses(B, tahta(1., B.rn(), 1.5), t-.004, -3.5, 0, {'karin': -4, 'salon': -17})
    H = Harita((0, m(a['son_ezgi'])), (23, m(DUR)-1.95)); tel_ezgi(B, ezgi('AK', 0, 24), H, -8, 'lir', .05, {'oda': -7, 'salon': -13}, sus=None); [tel(B, float(H(u)), n, -13, 'bas', -.2, {'oda': -9}) for u, n in ((0, 'B1'), (8, 'E2'), (16, 'B1'), (22, 'A1'))]
# ═══════════════════════════════════════════ KURULUM ═══════════════════════════════════════════
_KOD = open(__file__).read(); _ORTAK = hashlib.md5((_KOD[:_KOD.index('# ═══════════════════════════════════════════ BÖLÜMLER')]+open(f'{KOK}/calgi.py').read()).encode()).hexdigest()
def anahtar(ad):
    """bölümün kodu + kendi çevresindeki sözlerin göreli zamanı: anlatım kayınca yalnız içi değişen bölüm yeniden üretilir"""
    f, b0, b1 = SEC[ad]; t0, t1 = _t(b0), _t(b1); g = lambda t: round(t-t0, 3); yak = lambda t: t0-14 < t < t1+14
    v = [ad, g(t1), [(k, [(w, g(p), g(q)) for w, p, q in c['w']]) for k, c in Z.C.items() if yak(c['s']) or yak(c['e'])], [g(d) for d in DH if yak(d)], [(g(d), s, u) for d, s, u in zip(D, SD, SUS) if yak(d)], [(g(q['s']), g(q['son'])) for q in Z.Z['TEKRAR'].values() if yak(q['s'])], g(DUR) if yak(DUR-12) else 0, round(AN['B02_serit_1']-A('B01'), 3) if ad == 'E' else 0]
    dosya = sorted((q, os.path.getsize(f'{EFK}/{q}')) for q in os.listdir(EFK)); return hashlib.md5((_ORTAK+inspect.getsource(f)+json.dumps(v)+repr(dosya)).encode()).hexdigest()[:12]
yol = lambda ad: f'{ONB}/bolum_{ad}_{anahtar(ad)}'
def uret(ad):
    t = time.time(); f, b0, b1 = SEC[ad]; B = Bolum(ad, _t(b0), _t(b1)); f(B); o = B.bitir(); p = yol(ad)
    for iz, x in o.items(): np.save(f'{p}_{iz}.npy', x)
    for q in sorted((q for q in os.listdir(ONB) if q.startswith(f'bolum_{ad}_')), key=lambda q: -os.path.getmtime(f'{ONB}/{q}'))[4:]: os.remove(f'{ONB}/{q}')          # son iki hâl kalır
    return ad, round(time.time()-t, 1)
def kes_yapistir(o, x, c0, C_, S_, son=None, ek=0.):
    """x (c0'dan başlayan kendi zamanında) -> video: C_ anlarında S_ kadar sessizlik girer (3 ms uçlar). ek: ilk kesimden sonra fazladan gecikme"""
    n = len(x); K_ = [int(round((c-c0)*SR)) for c in C_]; sinir = [0]+[min(n, max(0, k)) for k in K_]+[n]; f = int(.003*SR)
    for j in range(len(sinir)-1):
        a, b = sinir[j], sinir[j+1]
        if b-a < 2*f: continue
        y = x[a:b].copy(); w = np.linspace(0, 1, f)[:, None].astype(f32)
        if j > 0 and 0 < K_[j-1] < n: y[:f] *= w
        if j < len(K_) and 0 < K_[j] < n: y[-f:] *= w[::-1]
        i = int(round(c0*SR))+a+int(round((sum(S_[:j])+(ek if j > 0 else 0))*SR)); s = max(0, -i); k = min(len(y), len(o)-i)
        if k > s: o[i+s:i+k] += y[s:k]
def geri_sar(mix):
    """film geri sarar: kendi sesi (müzik, efekt, varsa anlatım) tersten, hızlanıp yavaşlayarak; sonra üç kısa ileri atlama"""
    vo = f'{VERI}/vo.wav'; m_ = mix.copy()
    if os.path.exists(vo): v = oku(vo).astype(f32)[:len(m_)]; m_[:len(v)] += v[:, None]*f32(.7)
    o = np.zeros_like(mix[:int(24*SR)]); t0 = Z.video(AN['M_geri_baslar']); T = Z.video(AN['M_geri_biter'])-t0-.04; r = np.random.default_rng(9); R = list(Z.Z['TEKRAR'].values())
    def tara(tb, T, v0, v1, tepe, ters, g):
        t = 0.
        while t < T:
            u = t/T; s_ = u*u*(3-2*u); hz_ = 1+tepe*4*u*(1-u); L_ = r.uniform(.050, .075); p = v0+(v1-v0)*s_; n = int(L_*SR); i = int(p*SR); q = m_[max(0, i):max(0, i)+int(n*hz_)+2]
            if len(q) > int(n*hz_): q = q[::-1] if ters else q; ix = np.arange(n)*hz_; j = ix.astype(int); w = (ix-j)[:, None]; y = (q[j]*(1-w)+q[np.minimum(j+1, len(q)-1)]*w)*np.hanning(n)[:, None]; rm = np.sqrt((y**2).mean())+1e-5; y = y*min(6., .055/rm); k = int((tb+t)*SR); o[k:k+n] += (y*g*min(1, t/.05+.2)*min(1, (T-t)/.06+.1)).astype(f32)
            t += L_*.46
    tara(.0, T, t0-.45, DV[0]-.25, 3.4, True, 1.); b0 = t0
    D_ = list(DV)
    for k in range(3): a = Z.video(R[k]['son'])-t0-.02; b = Z.video(R[k+1]['s'])-t0-.03; b = min(b, a+.42); tara(a, max(.12, b-a), D_[k]+1.5, D_[k+1]-1.2, 3.2, False, .75)
    o = np.tanh(alc(o, 9000, n=1)*4)/4; return b0, uclar(o, .004, .01)
def birlestir():
    n = int(round(VDUR*SR)); cal = np.zeros((n, 2), f32); efk = np.zeros((n, 2), f32); MC = [m(d) for d in D]
    for ad in SEC: p = yol(ad); f, b0, b1 = SEC[ad]; kes_yapistir(cal, np.load(p+'_calgi.npy'), m(b0)-ON, MC, SUS, ek=GEC if ad == 'EF' else 0.); kes_yapistir(efk, np.load(p+'_efekt.npy'), e(b0)-ON, D, SD)
    # demir: her yerde aynı ses, aynı düzey; yalnız açılıştaki dört haberci kamerayla uzaklaşır
    dm = np.zeros((n, 2), f32); x = oku(f'{EFK}/demir_b.wav'); x = x*db(DEMIR_G-gur(x)); h = mekan('karin'); y = np.zeros((len(x)+len(h), 2)); y[:len(x)] = x[:, None]*.7071
    for c in (0, 1): y[:, c] += konv(x*.7071, h[:, c], len(y))*db(-11)
    for v, t in zip(DEM, DH):
        q = y
        if t in ILK[1:]: i = ILK.index(t)-1; u = i/3; q = alc(y, 6500-3600*u, n=1)*db(-2.2-2.7*i); ac_ = mekan('acik'); z = np.zeros((len(q)+int(1.2*SR), 2)); z[:len(q)] = q*db(-1.5*u); [z.__setitem__((slice(None), c), z[:, c]+konv(q.mean(1)*1.4, ac_[:, c], len(z))*db(-15+7*u)) for c in (0, 1)]; q = z
        i = int(round(v*SR)); k = min(len(q), n-i); dm[i:i+k] += q[:k].astype(f32)
    # demir duyulsun diye müzik ve ortam o an geri çekilir
    k = np.ones(n, f32); tt = np.arange(int(.9*SR))/SR; w = np.interp(tt, [0, .05, .34, .75, .9], [1, db(-9), db(-9), 1, 1]).astype(f32)
    for v in DEM: i = int((v-.05)*SR); i >= 0 and k.__setitem__(slice(i, i+len(w)), np.minimum(k[i:i+len(w)], w[:len(k[i:i+len(w)])]))
    cal *= k[:, None]; efk *= k[:, None]
    if 'M' in SEC: t0, g = geri_sar(cal+efk+dm); i = int(t0*SR); efk[i:i+len(g)] += g[:n-i]*db(GERI_G)
    son = int(.9*SR); w = kos(son)[::-1][:, None].astype(f32); cal[-son:] *= w; efk[-son:] *= w; mu = cal+efk+dm; tp = np.abs(mu).max(); k = min(1., .84/tp); print('tepe', round(float(tp), 3), 'kazanç', round(float(k), 3))
    return cal*k, (efk+dm)*k, dm*k
DEMIR_G, GERI_G = -20., -3.
def main():
    A_ = sys.argv[1:]; json.dump(AN, open(ANF, 'w'), ensure_ascii=False, indent=0)
    if A_ == ['anlar']: print(len(AN), 'an ->', ANF); return
    t0 = time.time(); sinir = float(os.environ.get('SINIR', 1e9)); is_ = [a for a in (A_ or list(SEC)) if not os.path.exists(yol(a)+'_efekt.npy')]
    if is_:
        import concurrent.futures as cf, multiprocessing as mp
        os.environ['ISCI'] = '1'; kal = list(is_)
        with cf.ProcessPoolExecutor(min(2, len(is_)), mp_context=mp.get_context('spawn')) as P:
            F_ = {P.submit(uret, kal.pop(0)) for _ in range(min(2, len(kal)))}
            while F_:
                b, F_ = cf.wait(F_, return_when=cf.FIRST_COMPLETED)
                for q in b: ad, s = q.result(); print(f'{ad} {s} sn', end=' · ', flush=True); (kal and time.time()-t0 < sinir) and F_.add(P.submit(uret, kal.pop(0)))
        print(f'[{time.time()-t0:.0f} sn]')
        if kal: print('kalan', kal, '-> aynı komutu yeniden çalıştır'); return
    if A_: return
    c, f, d = birlestir()
    for ad, x in (('muzik_calgi', c), ('muzik_efekt', f), ('muzik_demir', d), ('muzik', c+f)): yaz(f'{CIK}/{ad}.wav', x)
    print('tamam', round(len(c)/SR, 3), 'sn', f'[{time.time()-t0:.0f} sn]')
if __name__ == '__main__': main()
