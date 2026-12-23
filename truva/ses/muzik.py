"""Truva: filmin müziği ve ses kurgusu. Tek komut:  /root/.venv-buyut/bin/python3 muzik.py
  Bütün anlar ../zaman.json'dan (film/zaman.py) sözcük kimliğiyle gelir; dosya değişince yeniden çalıştırmak yeter. Biten bölüm önbellekte kalır.
  python3 muzik.py C F      yalnız bu bölümler   ·   SINIR=50 python3 muzik.py   50 sn sonra durur, yeniden çağrılınca kaldığı yerden sürer   ·   python3 muzik.py anlar   yalnız anlar.json
Çıktı (VERI/ses): muzik.wav = muzik_calgi.wav + muzik_efekt.wav (çocukların şarkısı çalgıda, demir efektte) ; muzik_demir.wav (miks demiri kısmasın diye ayrıca)

FİKİR. Tek ezgi var: kapıda çocukların söylediği sekiz ölçü. Film onu baştan beri fon müziği olarak çalar. Bağırsak telli lir ve lavta gerçeğin, altın telli çeng uydurulan masalın sesidir.
  Üç isim: dördüncü ölçünün "re do re"si. B'de Truva re, Priamos do; üçüncü re çalınmaz (boğuk tel). L02'de "Sinon" o re'dir. Birinci donma da tam o re'nin ortasında keser.
  Dört duruş = dört donma: 1) re'nin ortasında kesilir, geç döner  2) altıncı ölçünün si'sinde kesilir, hemen döner  3) susmaz  4) yükselir. Şarkıda ve filmin müziğinde aynı notada.
  Son: "do si la sol", son la hiç gelmez."""
import os, sys, json, time, hashlib, inspect
from calgi import *
import calgi as CL
sys.path.insert(0, f'{KOK}/../film')
import zaman as Z
if os.environ.get('ZAMAN'):                              # deneme: başka bir zaman dosyası
    Z.Z = json.load(open(os.environ['ZAMAN'])); Z.C, Z.DURMA, Z.DUR = Z.Z['C'], [tuple(q) for q in Z.Z['DURMA']], Z.Z['DUR']; Z.VDUR = Z.DUR+sum(s for _, s in Z.DURMA)
A, VDUR, DUR = Z.A, Z.VDUR, Z.DUR
CIK = os.environ.get('CIKTI', VERI); ANF = os.environ.get('ANLAR', f'{KOK}/anlar.json')
# ───────────────────────────────────────────── zaman ─────────────────────────────────────────────
D1, D2, D3, D4 = [d for d, _ in Z.DURMA]; S1, S2, S3, S4 = [s for _, s in Z.DURMA]
GEC = 1.30                                               # birinci donmadan sonra müziğin gecikmesi (görüntü yürüdükten sonra)
def hik(v): return Z.hikaye(v)[0]                        # video -> hikâye
DEM = list(Z.Z['DEMIR']); DH = [hik(v) for v in DEM]     # demir: video ve hikâye zamanı
_t = lambda t: A(t) if isinstance(t, str) else float(t)
def e(t): return _t(t)                                   # efekt izi hikâye zamanında yaşar: dört donmada da donar
def m(t):                                                # müzik izi 3. ve 4. donmada susmaz: onların süresi müziğin zamanına girer
    t = _t(t); return t+(S3 if t > D3+1e-6 else 0)+(S4 if t > D4+1e-6 else 0)
def konus(t): return any(c['s']-.12 <= t <= c['e']+.08 for c in Z.C.values())
KAPI = [d for d in DH if A('I03') < d < A('I08')]        # kapıdaki dört demir (hikâye)
ILK = [d for d in DH if d < A('A04')]                    # kancadaki demir + dört haberci
def anlar():
    """görüntüyle ses aynı kareye otursun: {ad: hikâye zamanı}"""
    a = {}; d0 = ILK[0]; ara = lambda x, y, n: np.linspace(_t(x), _t(y), n)
    a['A_tekerlek_durur'] = d0-.72; a['A_demir'] = d0; a['A02_ip_gerilir'] = A('A02@çektiler'); a.update({f'A03_demir_{i+1}': d for i, d in enumerate(ILK[1:])}); a['A03_ip_gerilir'] = A('A03@çektiler')
    u = A('B02@Üstünde'); a.update(B02_serit_1=u+.42, B02_serit_2=u+.72, B02_serit_3=u+1., B03_truva=A('B03@şehrin')+.42, B03_priamos=A('B03@Biri#2')+.48, B03_gizli_isim=A('B03$')+.80, B03_denize_dalis=A('B03$')+1.5)
    a.update({f'C01_centik_{i+1}': t for i, t in enumerate(ara('C01@on', 'C01@kuşattı$', 10))}); a.update(C02_parmaklik=A('C02@Kapıları')+.10, C02_kalabalik=A('C02@Çoluk'), C03_cadir=A('C03@çadırı'), C03_gemiler=A('C03@gemiler'), C04_dans_durur=A('C04')-.10, C04_at=A('C04@at'), C04_dag=A('C04@dağ'), C05_kapi=A('C05@içeri')+.05, C05_dalga=A('C05@Denize')+.05, C05_alev=A('C05@yakalım'), C05_burgu=A('C05@delip'), C06_icerde_nefes=A('C06$')+.30)
    a.update(D01_kosar=A('D01@koşa'), D03_siyah_cizgi=A('D03@adam'), D05_firlar=A('D05@fırlattı')+.32, D05_saplanir=A('D05$')+.42, D06_inilti=A('D06$')+.06, D07_sopalar_kalkar=A('D07@vursaydı'), D07_yarida_kalir=A('D07$')+.05, D08_bagiris=A('D08$')-.06)
    a.update(E01_ip=A('E01@bağlı'), E02_ususur=A('E02@üşüştü'), E03_bas_kalkar=A('E03@kaldırdı'), E04_kalabalik_susar=A('E04')-.25, E05_altin_iplik=A('E05@Ne'), F01_muzik_doner=D1+GEC, F01_iplik_duser=A('F01@ve$')+.08, F03_iplik_kalkar=A('F03@anlat'), F04_dalga=A('F04@üstümüze'), F05_apollon=A("F05@Apollon'a"))
    a.update({f'F06_gun_{i+1}': t for i, t in enumerate(ara('F06@on', 'F06@açmadı$', 10))}); a.update(F06_isim=A('F06@söyledi'), F07_rahat_nefes=A('F07@rahat'), F07_benim=A('F07@Benim'), F08_ip_kopar=A('F08@koparıp'), F08_sazlar=A('F08@sazların'), F08_gemiler_gider=A('F08@yelken'), F09_dagilir=A('F09$'), F10_damla=A('F10$')+.25, F11_ip_duser=A('F11$')+.14)
    a.update(G03_yanlis=A('G03@Yanlış'), G04_el_kalkar=A('G04@göğe'), G06_atena=A("G06@Atena'ya"), G06_yikilir=A('G06@yıkılır'), G06_olcu_1=A('G06@büyük'), G06_olcu_2=A('G06@kapınızdan'), G06_olcu_3=A('G06@sığmasın'), G06_zafer=A('G06@kazanırsınız'), G07_muzik_susar=A('G06$')+.06, G08_iplik_baglar=A('G08$')+.16)
    a.update(H02_su_kabarir=A('H02@su'), H02_yilanlar=A('H02@yılan'), H02_ibik=A('H02@kan'), H03_dolanma_1=A('H03@dolandılar'), H03_laokoon_kosar=A('H03@koştu'), H03_dolanma_2=A('H03@dolandılar#2'), H03_kapanir=A('H03$')+.85, H04_kacis=A('H03$')+1.30, H04_fisilti=A('H04@fısıldaşmaya'))
    k0 = A('I01@gediği'); k1 = A('I01$')+.10; a['I01_at_carpar'] = A('I01@sığmadı$')-.02; a.update({f'I01_tokmak_{i+1}': t for i, t in enumerate(np.linspace(k0-.55, k1-.42, 5))}); a.update(I01_duvar_yikilir=k1, I02_tekerlek_1=A('I02@tekerlek')+.12, I02_tekerlek_2=A('I02@taktılar')+.22, I02_ip=A('I02@geçirdiler'), I02_borazan=A('I01$')+.95)
    a.update(kapi()); a.update(J02_soz_duvara_carpar=A('J02$')+.10, J03_celenk=A('J03@çelenk'), K03_alev=A('K03@ateşle'), K04_surgu_kayar=A('K04@sürgüyü')+.05, K04_surgu_dayanir=A('K04$')+.02, K04_kapak_aralanir=A('K04$')+.36, K06_vurus=A('K06$')+.12)
    a.update(L01_truva=A('L01@okudum')-.10, L01_priamos=A('L01@okudum$')+.12, L01_gizli_isim=A('L01@sakladım$')+.10, L02_sinon=A('L02@Sinon'), L04_altin_dokulur=A('L04@yakalamadı$'), L04_kuzen=A('L04@Kuzenimdi'), L06_on_yil=A('L06@yetmedi'), L06_bin_gemi=A('L06@yetmedi#2'), L06_asil=A('L06@yetmedi#3'), L06_duvar=A('L06@yıktılar')+.12)
    R = Z.Z['TEKRAR']; a.update({f'M02_levha_{i+1}': A('M02@dört')+i*.17 for i in range(4)}); a.update(M_geri_baslar=A('M02$')+.12, M_geri_biter=R['R1']['s'], M05_kapak_aralanir=A('M05@kapatmadın'), M06_sessizlik=A('M06$')+.10)
    a.update(N02_kapak=A('N02@açıldı')-.10, N02_atlarlar=A('N02@bizimkiler')+.10, N02_kapilar=A('N02@kapılarını'), N02_yangin=A('N02@yandı'), N04_harfler_dokulur=A('N04$')+.55, N05_ip_gicirdar=A('N05$')+1.35, N06_surgu_kapanir=A('N06$')+.62, son_ezgi=DUR-12.+.25); return {k: round(float(v), 3) for k, v in a.items()}
def kapi():
    """eşik: atın duruşları, çekişler, şarkının susup başladığı anlar (hikâye zamanı). Anlatılan söz seste zaten olmuştur."""
    k = KAPI; b = {}; b['I02_sarki_baslar'] = A('I02@Çocuklar')-.40; b['I03_at_durur'] = A('I03@durdu$')-.12; b['I03_sarki_susar'] = b['I03_at_durur']+.06
    b['I05_cekerler'] = A('I05')-1.15; b['I05_sarki_gec_baslar'] = A('I05')-.62; b['I05_at_durur'] = A('I05@durdu$')-.12; b['I05_sarki_susar'] = b['I05_at_durur']+.05; b['I06_sarki_cabuk_baslar'] = k[1]+.50; b['I06_cekerler'] = k[1]+.62; b['I06_at_durur'] = k[2]-.42; b['I07_cekerler'] = k[2]+.55; b['I07_at_durur'] = k[3]-.42; b['I08_sarki_yukselir'] = k[3]+.10; b['I08_cekerler'] = k[3]+.60; return b
AN = anlar()
# ───────────────────────────────────────────── bölüm, izler, yerleştirme ─────────────────────────────────────────────
ON, KUY = 1.5, 7.
class Bolum:
    """bir bölümün iki izi (calgi: müzik zamanı, efekt: hikâye zamanı) ve yankı yolları"""
    def __init__(s, ad, t0, t1):
        s.ad, s.r = ad, np.random.default_rng(int(hashlib.md5(ad.encode()).hexdigest()[:8], 16)); s.bas = dict(calgi=m(t0)-ON, efekt=e(t0)-ON); s.n = dict(calgi=int((m(t1)-m(t0)+ON+KUY)*SR), efekt=int((e(t1)-e(t0)+ON+KUY)*SR)); s.yol = {}
    def rn(s): return np.random.default_rng(s.r.integers(1 << 31))
    def koy(s, iz, x, t, g=0., pan=0., yan=None, kuru=0.):
        """x'i t anına (izin kendi zamanı) koyar. yan: {'oda': dB, ...} yankıya giden; kuru: doğrudan sesin dB'i"""
        x = np.asarray(x); i = int(round((t-s.bas[iz])*SR)); q = db(g); a = (np.clip(pan, -1, 1)+1)*np.pi/4; w = np.array((np.cos(a), np.sin(a)))*(1 if x.ndim == 1 else 1.4142)
        if i < 0: x = x[-i:]; i = 0
        k = min(len(x), s.n[iz]-i)
        if k <= 0: return
        y = ((x[:k, None] if x.ndim == 1 else x[:k])*w*q).astype(f32)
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
                    h = mekan(ad); k = x.mean(1)*1.4142
                    for c in (0, 1): y[:, c] += konv(k*.6+x[:, c]*.55, h[:, c], len(y)).astype(f32)
            o[iz] = y
        return o
# ───────────────────────────────────────────── müzik dili ─────────────────────────────────────────────
class Harita:
    """vuruş -> saniye: çapalar arasında doğrusal, uçlarda aynı hızla sürer"""
    def __init__(s, *P): s.b, s.t = np.array([p[0] for p in P], float), np.array([p[1] for p in P], float)
    def __call__(s, b):
        b = np.asarray(b, float); y = np.interp(b, s.b, s.t); h0, h1 = (s.t[1]-s.t[0])/(s.b[1]-s.b[0]), (s.t[-1]-s.t[-2])/(s.b[-1]-s.b[-2]); return np.where(b < s.b[0], s.t[0]+(b-s.b[0])*h0, np.where(b > s.b[-1], s.t[-1]+(b-s.b[-1])*h1, y))
    def v(s, b=0): return float(s(b+1)-s(b))
# çocukların ezgisi: (vuruş, uzunluk, nota, hece)   | la la do si | la sol la— | la do re mi | re do re— | mi mi re do | si sol la si | do si la sol | la— |
EZGI = [(0, 1, 'A4', 'a'), (1, 1, 'A4', 'a'), (2, 1, 'C5', 'y'), (3, 1, 'B4', 'a'), (4, 1, 'A4', 'y'), (5, 1, 'G4', 'a'), (6, 2, 'A4', 'y'), (8, 1, 'A4', 'a'), (9, 1, 'C5', 'a'), (10, 1, 'D5', 'y'), (11, 1, 'E5', 'a'), (12, 1, 'D5', 'y'), (13, 1, 'C5', 'a'), (14, 2, 'D5', 'y'),
        (16, 1, 'E5', 'a'), (17, 1, 'E5', 'a'), (18, 1, 'D5', 'y'), (19, 1, 'C5', 'a'), (20, 1, 'B4', 'a'), (21, 1, 'G4', 'a'), (22, 1, 'A4', 'y'), (23, 1, 'B4', 'a'), (24, 1, 'C5', 'y'), (25, 1, 'B4', 'a'), (26, 1, 'A4', 'y'), (27, 1, 'G4', 'a'), (28, 4, 'A4', 'y')]
def ezgi(b0, b1, ok=0.):
    """ezginin [b0,b1) vuruşları; 32'den sonrası baştan döner. -> [(vuruş, uzunluk, nota, hece)]"""
    o = []
    for t in range(int(b0//32), int((b1-1e-9)//32)+1): o += [(b+32*t, d, nota(n)+ok, h) for b, d, n, h in EZGI if b0-1e-9 <= b+32*t < b1-1e-9]
    return o
def soz(L, H, son=None, im=lambda i, b: '', kabart=1.6):
    """nota listesi + tempo -> (başlangıç sn, çalgı sözü): cümlenin yayı ve yükselen notalar biraz öne çıkar"""
    b0 = L[0][0]; bn = L[-1][0]+L[-1][1]; S_ = []; t = float(H(b0)); t0 = t
    for i, (b, d, n, h) in enumerate(L):
        x, y = float(H(b)), float(H(b+d)); y = min(y, son) if son else y
        if x > t+.02: S_.append((None, x-t))
        if y-x < .05: break
        S_.append((n, y-x, kabart*np.sin(np.pi*np.clip((b-b0+.5)/(bn-b0), 0, 1))-kabart/2+.10*(n-L[0][2])*.6, im(i, b) or '')); t = y
    return t0, S_
def tel(B, t, n, g=-8., tur='lavta', pan=0., yan=None, sus=None, v=None, kuru=0.):
    """tek tel. g: dB (REF'e göre); sus: sn sonra parmakla susturulur"""
    n = nota(n); v = float(np.clip((g+26)/24, .12, .95)) if v is None else v; x = tel_ses(n, tur, float(np.clip(v+B.r.normal(0, .05), .1, 1)), int(B.r.integers(0, 3)))
    if sus is not None and sus < len(x)/SR: k = int(sus*SR); f = int(.07*SR); x = x[:k+f].copy(); x[k:] *= kos(f)[::-1][:len(x)-k]
    B.koy('calgi', x, t+B.r.normal(0, .006), g+B.r.normal(0, .5), pan+B.r.normal(0, .02), yan or {'oda': -11}, kuru)
def tel_ezgi(B, L, H, g=-8., tur='lavta', pan=0., yan=None, bas=None, son=None, sus=1.5, vurgu=1.2):
    for i, (b, d, n, h) in enumerate(L):
        t = float(H(b))
        if son and t >= son-.02: break
        u = np.sin(np.pi*(i+.7)/len(L)); tel(B, t, n, g+vurgu*(1 if b % 4 == 0 else -.3 if b % 2 == 0 else -1)+1.6*u-.8+.08*(n-69), tur, pan, yan, sus=None if sus is None else (float(H(b+d))-t)*sus+.12)
def bas_tel(B, L, g=-10., tur='bas', pan=-.1, yan=None, sus=None):
    for t, n in L: tel(B, t, n, g, tur, pan, yan, sus)
def yay_ezgi(B, L, H, g=-9., ses='tiz', pan=0., yan=None, son=None, kisi=2, **p):
    """bir ezgi, kisi kadar viol ile ünison"""
    t0, S_ = soz(L, H, son)
    for i in range(kisi): B.koy('calgi', yay(S_, ses, B.rn(), **p), t0+max(-.02, B.r.normal(.012, .012))-.03, g-10*np.log10(kisi)+B.r.normal(0, .5)+(1.5 if kisi > 1 else 0), pan+(0 if kisi == 1 else B.r.uniform(-.22, .22)), yan or {'oda': -10})
def kaval_ezgi(B, L, H, g=-9., pan=.1, yan=None, son=None, **p): t0, S_ = soz(L, H, son); B.koy('calgi', kaval(S_, B.rn(), **p), t0-.02, g, pan, yan or {'salon': -9})
SAZ = (('pes', -.45), ('tenor', .40), ('tenor', -.18), ('tiz', .30))
def konsort(B, bag, g=-10., kisi=2, yan=None, birak=1.2, atak=.30, parlak=.55, uc=7000, kabar=.25, vib=11, dip=.22, kis=None, **p):
    """dört sesli viol topluluğu. bag: [(müzik zamanı, 'B T A S')..., (bitiş, None)]; aynı kalan ses bağlanır"""
    T = [q[0] for q in bag]; C_ = [N(q[1]) for q in bag[:-1]]; W = kis or (0, 0, 0, 0)
    for v in range(4):
        S_ = []
        for i, c in enumerate(C_):
            d = T[i+1]-T[i]
            if S_ and S_[-1][0] == c[v]: S_[-1] = (c[v], S_[-1][1]+d, 0, '')
            else: S_.append((c[v], d, B.r.normal(0, .4), ''))
        for k in range(kisi): ses, pan = SAZ[v]; ses = 'pes' if c_ort(S_) < 53 else 'tenor' if c_ort(S_) < 64 else 'tiz'; B.koy('calgi', yay(S_, ses, B.rn(), atak=atak, birak=birak, parlak=parlak, uc=uc, kabar=kabar, vib=vib, dip=dip, **p), T[0]+max(0, B.r.normal(.03, .03))-.05, g-4-10*np.log10(kisi)+W[v], pan+B.r.uniform(-.2, .2), yan or {'oda': -8})
def c_ort(S_): return np.mean([q[0] for q in S_])
def dem(B, L, t0, t1, g=-14., ses='pes', yan=None, **p):
    """uzun pes ses (dem)"""
    for n in N(L):
        q = dict(atak=.9, birak=1.4, parlak=.45, uc=5000, vib=5, kabar=.15, dip=.1); q.update(p); B.koy('calgi', yay([(n, t1-t0)], ses if n < 60 else 'tenor', B.rn(), **q), t0, g, B.r.uniform(-.3, .3), yan or {'oda': -8})
def vur(B, t, tur='dum', g=-10., pan=0., v=None, yan=None, iz='calgi'):
    v = v or float(np.clip((g+24)/22, .2, 1)); x = bendir(tur, v, B.rn()) if tur in ('dum', 'tek') else davul(v, B.rn()) if tur == 'davul' else alkis(B.rn(), 8); B.koy(iz, x, t+B.r.normal(0, .005), g+B.r.normal(0, .6), pan+(B.r.normal(0, .04)), yan or {'acik': -12})
# ───────────────────────────────────────────── efekt yerleştirme ─────────────────────────────────────────────
def ef(B, ad, t, g=-10., pan=0., bas=0., son=None, gir=.01, cik=.15, us=0., alt=0., hiz=1., yan=None, kuru=0., sabit=None):
    """hazır kayıttan kesit: bas..son (sn), tepe gürlüğü REF+g"""
    x = kayit(ad, us, alt); x = x[int(bas*SR):int((son or 1e4)*SR)]; x = hizla(x, hiz) if hiz != 1 else x; x = uclar(x, gir, cik); B.koy('efekt', x*db(REF-(sabit if sabit is not None else gur(x))), t, g, pan, yan or {'acik': -12}, kuru)
def ses(B, x, t, g=-10., pan=0., yan=None, kuru=0., iz='efekt'): B.koy(iz, x, t, g, pan, yan or {'acik': -12}, kuru)
def zarfla(x, P, fs=SR): n = len(x); q = np.interp(np.arange(n)/fs, [p[0] for p in P], [p[1] for p in P]); return x*(q if x.ndim == 1 else q[:, None])
def yatak(B, x, P, g=-20., pan=0., yan=None, kuru=0., rast=True):
    """döngülü ortam sesi. P: [(hikâye zamanı, 0..1)...]"""
    t0, t1 = P[0][0], P[-1][0]; n = int((t1-t0)*SR); y = dongu(x, n, B.r if rast else None); B.koy('efekt', zarfla(y, [(t-t0, v) for t, v in P]), t0, g, pan, yan or {}, kuru)
def KAL(hal, tohum=1):
    """kalabalık döngüleri (önbellekli). Kullanıcı gerçek kayıt üretirse (kalabalik_1, alay_1, mirilti_1, calkanti_1) o kullanılır"""
    ad = dict(soz='kalabalik_1', alay='alay_1', fisilti='mirilti_1', panik='calkanti_1').get(hal)
    for u in ('wav', 'mp3'):
        if ad and os.path.exists(f'{EFK}/{ad}.{u}'): x = oku(f'{EFK}/{ad}.{u}', SR, 2); return x*db(REF-gur(x))
    K = dict(soz=(11, 'soz', 38, 'eeekkkc', .62, 3), alay=(9, 'alay', 18, 'eeeeek', .35, 4), fisilti=(9, 'fisilti', 12, 'ekeke', .30, 4), panik=(6, 'panik', 22, 'ekkce', .5, 3), oyun=(9, 'oyun', 11, 'c', .32, 3), cosku=(8, 'cosku', 30, 'eekc', .5, 3))[hal]; return sakla(f'kal_{hal}_{tohum}', lambda: kalabalik(K[0], K[1], K[2], K[3], tohum, K[4], K[5]), kalabalik, CL._konus, CL.mekan, repr(K))
SEC = {}
def bolum(ad, bas, son):
    def d(f): SEC[ad] = (f, bas, son); return f
    return d
