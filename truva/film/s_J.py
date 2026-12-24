"""J: Kassandra. Herkes atın yanında şehre akar, tek bir kadın ata doğru, ters yöne yürür. İster: atı durdurmak. Duyan: yalnız atın içindekiler.
J01 kalabalığı kollarıyla yarar, birini iki omzundan tutup sarsar; o başını ata çevirip söylemeye devam eder · "kralın kızı": babası karşısından gelir, ona bir an bakar, sırtını dönüp yürür gider; şeridi açılır · "Olacakları görürdü": elleri şakağında, gök kızarır
    "lanetliydi": boynu gerili, başı geriye savrulmuş haykırır; ağzından YANACAK çıkar, atın beyaz karnında durur · "kimse inanmazdı": harfler çözülür, atın tarama çizgilerine karışır; budak deliğindeki göz ona bakar (duyan tek kişi)
J02 "Bu gece Truva yanacak": arkasında surdan ve çatılardan alev yükselir; önünde herkes şarkı söyler (imza); sonra yine bayram
J03 kapalı kapağa abanır, tırnakları beyaz tahtada dört çizgi bırakır · "tapınaklara çelenk": arkada sütunlu kapıya, sonra atın üstüne; çelenk tırnak izini örter. Kolları iner, vazgeçer. Üstlerine gece iner; en son çelenklerin altın taneleri söner."""
from motor import *
from zaman import A, Z
import motor, oyun as O, kass_oyna as KO, ates, portre, s_I_insan as IN, s_I_esik as ES
from s_I_goz import budak_goz
T0, T1 = Z['SAHNE']['J'], Z['SAHNE']['K']; BIZ = KO.BIZ
tKAD, tBAG, tKRL, tKIZ, tKAS = [A('J01@'+w) for w in ('kadın', 'bağırıyordu', 'kralın', 'kızı', 'Kassandra')]; tOLA, tGOR, tGO2 = A('J01@Olacakları'), A('J01@görürdü'), A('J01@görürdü$'); tAMA, tLAN, tKIM, tINA, tIN2 = A('J01@ama'), A('J01@lanetliydi'), A('J01@kimse'), A('J01@inanmazdı'), A('J01$')
tBU, tTRU, tYAN, tY2 = A('J02'), A('J02@Truva'), A('J02@yanacak'), A('J02$'); tDON, tBAK, tOLM = A('J03'), A('J03@bakan'), A('J03@olmadı'); tTAP, tCEL, tASI, tAS2 = A('J03@tapınaklara'), A('J03@çelenk'), A('J03@asıyorlardı'), A('J03$')
tYS = max(tYAN+1.55, tY2+.80); tTIR = tYS+.32; tKOP = max(tTIR+.62, min(tOLM+.30, tTAP-.14)); tGEC = min(tASI+.62, T1-1.45)      # yangın biter · tırnak değer · tırnak kopar · gece iner
def duz(L, e=.03):
    """seslendirme kayınca sıra bozulmasın: her an bir öncekinden sonra"""
    o = [L[0]]; [o.append((max(q[0], o[-1][0]+e),)+tuple(q[1:])) for q in L[1:]]; return o
tBOY_ = min(tASI+.92, T1-1.10)                                  # çelenk Kassandra'nın boynuna oturur
KX = 745.                                                       # Kassandra'nın durduğu yer
def kx_(t): return kf(t, [(T0-.4, KX+165), (tKRL-.15, KX+4, lambda u: u), (tKRL+.25, KX, cik)])
# ---------------------------------------------------------------- at: arkadan, bize göre sağa yürür; kapağı hep kapalı
SA, AY, HD = 1.25, -205., KX+150.                                # HD: atın durduğu yer (kapağın ortası)
def hx_(t): return kf(t, duz([(T0-1., KX-290, io), (tKIM+.45, KX-30, lambda u: u), (tY2-.1, KX+66, lambda u: u), (tY2, HD), (T1+9, HD)]))      # kapağın ortası (dünya)
def gat(k): x, y, z = k; return x/SA, (y-AY)/SA, z*SA
def at_ciz(K, kam, t, araba=True, celenk=1., goz_=0., bakis=(0., 0.), kirp=0.):
    g = gat(kam); dx = hx_(t)/SA-431; v = 1.*(t < tY2); r = .006*math.sin(t*5.2)*v
    if araba: KO.araba(K, g, yol=dx, dx=dx)
    ey = KO._ceviri('c_at_govde', 330+dx, 1262, 1., r); ES.ilmek(K, g, ey, t, False); yer = KO.at(K, g, 330+dx, 1262, rot=r, t=t, ac=0., bakis=(.6, .1), bas=.03*math.sin(t*2.6)*v, celenk=celenk); ES.ilmek(K, g, ey, t, True); budak_goz(K, g, yer, bakis=bakis, kirp=kirp, gir=goz_, a=min(1., goz_*1.5)); return yer
# ---------------------------------------------------------------- kalabalık: sağa akar, kimse bakmaz
HALK = [('c_cocuk_4', 0), ('c_cocuk_6', 1), ('c_cocuk_5', 0), ('c_cocuk_9', 1), ('c_cocuk_2', 0), ('c_cocuk_7', 0), ('c_cocuk_3', 0), ('c_sarayli_2', 1), ('c_cocuk_10', 0), ('c_cocuk_8', 0)]
def gorunur(x, sc, kam, pay=95.): return abs(x-kam[0]) < 960/kam[2]+pay*sc
def yuru(K, kam, t, ad, x, y, sc, ay=False, no=0, sarki=1., hiz=1., **ek):
    if not gorunur(x, sc, kam): return None
    f = t*2.05*hiz+no*.37; w = dict(bakis=(.75, -.18), agiz=KO.sarki(t, no, guc=sarki) if sarki > .02 else 0., egil=.045+.028*math.sin(math.pi*f), bas_rot=.05*math.sin(t*2.6+no*2.3), ziplama=3.4*abs(math.sin(math.pi*f))*sc, golge=.42); w.update(ek); return KO.kisi(K, ad, kam, t, x, y, sc=sc, ayna=bool(ay), **w)
ONSIRA = [('c_cocuk_3', 0), ('c_cocuk_5', 0), ('c_cocuk_8', 0), ('c_cocuk_4', 0), ('c_cocuk_10', 0), ('c_cocuk_2', 0), ('c_cocuk_3', 0), ('c_cocuk_9', 1), ('c_cocuk_8', 0), ('c_cocuk_2', 0)]
def cokus(x, atla):
    """Kassandra'nın önünü boşaltan aralık: yaklaşan kişi eğilip öndeki başların ardında kaybolur, çıkışta doğrulur. (a, b[, güç])  0 ayakta .. 1 görünmez"""
    return max([(q[2] if len(q) > 2 else 1.)*(1-float(sg(max(q[0]-x, x-q[1], 0.), 0, 26))) for q in atla], default=0.)
def sira(K, kam, t, y, sc, v, faz, L=880., X0=305., ton=None, bul=0., atla=(), sarki=1., HALK=HALK, kat=3):
    n = len(HALK)
    for j in range(n):
        ad, ay = HALK[(j*kat+int(faz*7)) % n]; x = X0+((j*L/n+v*(t-T0)+faz*L) % L)
        ck = cokus(x, atla)
        if ck > .985: continue
        yuru(K, kam, t, ad, x, y+5*math.sin(j*2.1+faz)+330*sc*ck, sc*(1+.05*math.sin(j*3.7+faz)), ay, j+int(faz*10), sarki, ton=ton, bul=bul)
def onden(K, kam, t, ad, t0, v, y, sc, ay=0, no=0, bul=7., ton=(.30, .27, .30)):
    """önümüzden geçen iri, bulanık omuz: göz perdesi"""
    x = kam[0]+v*(t-t0); (yuru(K, kam, t, ad, x, y, sc, ay, no, 0., bul=bul, ton=ton, golge=0.) if gorunur(x, sc, kam) else None)
# ---------------------------------------------------------------- arka plan: şehir (ayrı derinlik)
def kb_(kam): x, y, z = kam; zb = max(2.4, z*.66); return kis(640+(x-KX)*.35, 962/zb, 1055-962/zb), kis(470+(y-1080)*.35, 542/zb, 1416-542/zb), zb
def arka(kam, bul=2.6):
    K = levha('164v_z').ciz(kb_(kam))
    if bul > 0: K[0][:] = cv2.GaussianBlur(K[0], (0, 0), bul*S)
    return K
def katman(ciz):
    """ciz(K) ne çiziyorsa ayrı katman: (renk ön çarpımlı, örtü, altın)"""
    F = np.zeros((H, W, 3), f32); E = np.full((H, W, 3), 64., f32); ciz((F, E)); return F, np.clip(1-E[..., 1:2]/64., 0, 1)
# ---------------------------------------------------------------- Kassandra: eklemli beden
KS_ = 1.2
def kas(K, kam, t, x, y=1398., yon=-1, **ek):
    w = dict(giysi='kas', bas='c_kassandra_bas', elbise=True, sc=KS_, bsc=.88, el='pence', kas=1.5, bakis=(-.8, -.1), agiz=.12, golge=.2, tohum=3.3, nefes=1.6, dirsek=(1, 1)); w.update(ek); return IN.insan(K, kam, t, x, y, yon=yon, **w)
def haykir(t, a, b, f=5.2): return O.zarf(t, a, .06, max(.05, b-a-.10), .12)*(.62+.34*abs(math.sin((t-a)*f)))
def karis(p, q, u): return tuple(a+(b-a)*u for a, b in zip(p, q))
def pozlar(t, L, sure=.20):
    """kol hedefleri: L = [(an, sol, sag)] gövdeye göre; aralarını yumuşak geçer"""
    v = L[0][1:]
    for a, b in zip(L, L[1:]):
        if t >= b[0]-sure*.4: u = float(io((t-b[0]+sure*.4)/sure)); v = tuple(karis(p, q, u) for p, q in zip(a[1:], b[1:]))
    return v
def serit_ac(K, kam, t):
    """CASSANDRA: ardında rüzgâr almış gibi açılır, dalgalanır"""
    u = O.vur(t, tKAS, .26, 0, .10)
    if t < tKAS or t > tGOR: return
    p = parca('sJ_serit'); r = .28; sx = max(.03, min(1.06, u)); vx, vy = -153*sx, 59; c, n = math.cos(r), math.sin(r); sol = (kx_(t)+20, 1092.); m = (sol[0]-(vx*c-vy*n), sol[1]-(vx*n+vy*c)); X = np.linspace(p.x0+6, p.x0+p.en-6, 7); Y0 = p.y0+p.boy*.80-(X-X[0])*.26; P = np.vstack([np.stack([X, Y0-12], 1), np.stack([X, Y0+12], 1)]); q = (X-X[0])/(X[-1]-X[0]); D = 5.5*q*np.sin(q*5.2-t*6.4)+2*np.sin(t*2.1)*q; koy(K, p, m[0], m[1], kam, sc=1.12, rot=r, sx=sx, kukla=(P, P+np.stack([0*np.r_[D, D], np.r_[D, D]], 1)), golge=.5, a=1-float(sg(t, tOLA+.1, tOLA+.4)))
# ---------------------------------------------------------------- YANACAK: önce okunur, sonra çözülüp atın tarama çizgisi olur
HARF = dict(Y=[[(0, 0), (.42, .52)], [(.86, -.02), (.40, .55), (.36, 1.)]], A=[[(.02, 1.), (.40, 0)], [(.40, 0), (.62, .55), (.82, 1.02)], [(.16, .64), (.66, .62)]], N=[[(.06, 1.), (.08, 0)], [(.08, 0), (.72, 1.)], [(.72, 1.), (.74, 0)]], C=[[(.74, .14), (.44, -.02), (.10, .30), (.08, .68), (.40, 1.02), (.74, .86)]], K=[[(.08, 0), (.08, 1.)], [(.74, 0), (.12, .55)], [(.26, .46), (.52, .72), (.78, 1.02)]])
SOZ, HB, HA = 'YANACAK', 33., 25.5                               # harf boyu, harf aralığı (dünya birimi)
@functools.lru_cache(1)
def vuruslar():
    """[(harf no, harfin çizgisi, atın karnındaki tarama çizgisi)]: kapağın ortasına göre dünya birimi"""
    o = []; r = np.random.default_rng(4)
    for i, h in enumerate(SOZ):
        for P in HARF[h]: o.append([i, egri(np.array(P, float), 24)*(HB*.74, HB)+(-204+i*HA+r.uniform(-.8, .8), 48+2.4*math.sin(i*1.7)+r.uniform(-.8, .8))])
    for j, q in enumerate(o): n = len(q[1]); u = np.linspace(0, 1, n); k, s_ = j % 6, j//6; q.append(np.stack([-214+k*25+s_*9+(30-4*s_)*u, 26+s_*24+k*2.2+8.5*np.sin(math.pi*(.12+.80*u))-6*u], 1))
    return o
def sozler(K, kam, t, agz, h):
    F, E = K; X, Y, z = kam; t0, tc = tLAN+.02, tLAN+1.22
    if t < t0: return
    for j, (i, P, T_) in enumerate(vuruslar()):
        a = kis((t-t0-.052*i)/.24); c = float(io((t-tc-.030*j)/.62))
        if a <= 0: continue
        k = cik(a); q = P+(h, 1000.-48+0); m = np.array(agz); q = m+(q-m)*k if a < 1 else q; q = (q-q.mean(0))*(.30+.70*k)+q.mean(0) if a < 1 else q; n = np.linspace(0, 1, len(q)); sw = 9*math.sin(math.pi*c)*np.sin(n*5+j)[:, None]*np.array((.4, 1.)); q = q*(1-c)+(T_+(h, 960.))*c+sw; w = (4.9*(1-c)+1.05*c)*z*S; e = (q-(X, Y))*z*S+(W/2, H/2); cizgi(F, e, w*np.interp(n, [0, .25, .8, 1], [.75, 1.1, .95, .6]), (.085, .068, .08), min(1., a*3), uc=(.45, .35))
# ---------------------------------------------------------------- tırnak
def el_(t):
    """tırmalayan elin yeri (kapağın ortasına göre)"""
    u = cik(kis((t-tTIR+.16)/.16)); k = float(sg(t, tTIR, tKOP)); d = gir(kis((t-tKOP)/.30)); tt = (1-d)*(t > tTIR); return (-16-24*(1-u)+6*k-46*d+.5*tt*math.sin(t*31), 950+44*(1-u)+27*k+150*d+.4*tt*math.sin(t*19))
TRN = ((-9.6, -7.), (-3.2, -10.6), (3.4, -10.2), (9.4, -6.4))
def tirnak_izi(K, kam, t):
    """kapağın beyaz tahtasında dört çizik"""
    if t <= tTIR: return
    F, E = K; X, Y, z = kam; zs = z*S; T = np.linspace(tTIR, min(t, tKOP), 26); h = hx_(t)
    for i, (dx, dy) in enumerate(TRN): q = (np.array([(el_(v)[0]+dx+h+1.2*math.sin(v*23+i), el_(v)[1]+dy) for v in T])-(X, Y))*zs+(W/2, H/2); n = np.arange(26); w = (2.0+.35*np.sin(n*.9+i*2))*zs; cizgi(F, q+(1.0*zs, .7*zs), w*.8, (1., .99, .99), .85, uc=(.3, .6)); cizgi(F, q, w, (.085, .06, .075), 1., uc=(.35, .6))
def pullar(K, kam, t):
    """tırnağın altından düşen beyaz boya kırıntıları"""
    r = np.random.default_rng(12); X, Y, z = kam
    for i in range(30):
        a, b, c, d = r.random(4); t0 = tTIR+.02+a*(tKOP-tTIR); u = t-t0
        if not 0 < u < .8: continue
        e = el_(t0); k = TRN[i % 4]; x, y = hx_(t)+e[0]+k[0]+(-14+30*b)*u, e[1]+k[1]-26*c*u+.5*340*u*u; q = .7+1.1*d; th = u*14*(b-.5)+c*6; P = np.array([(-q, -.5*q), (.8*q, -.7*q), (q, .5*q), (-.6*q, .8*q)]); cc, nn = math.cos(th), math.sin(th); P = np.stack([P[:, 0]*cc-P[:, 1]*nn, P[:, 0]*nn+P[:, 1]*cc], 1)+(x, y); P = (P-(X, Y))*z*S+(W/2, H/2); c_ = P.mean(0); cv2.fillPoly(K[0], [np.round((c_+(P-c_)*1.55)*16).astype(np.int32)], (.16, .13, .15), cv2.LINE_AA, 4); cv2.fillPoly(K[0], [np.round(P*16).astype(np.int32)], (.97, .96, .96), cv2.LINE_AA, 4)
# ---------------------------------------------------------------- çelenkler
@functools.lru_cache(None)
def taneler(ad):
    """çelengin altın taneleri: parçanın kendi birimi (milden)"""
    p = parca(ad); im = cv2.imread(f'{KLASOR}/{ad}.png', -1); h = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2HSV); m = ((h[..., 0] > 10) & (h[..., 0] < 24) & (h[..., 1] > 90) & (im[..., 3] > 200)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((int(p.k*1.1) | 1,)*2, np.uint8)); n, _, st, ce = cv2.connectedComponentsWithStats(m); return [(ce[i][0]/p.k+p.x0-p.mil[0], ce[i][1]/p.k+p.y0-p.mil[1]) for i in range(1, n) if st[i, 4] > p.k*p.k*3]
ATIN = [(tCEL, -8, 901, 1.40, 'c_celenk_dal'), (tASI+.30, 34, 868, .92, 'c_celenk_dal'), (tASI+.52, -232, 906, 1.08, 'c_celenk_dal'), (tASI+.72, -146, 842, .80, 'c_celenk_dal')]      # an, kapağa göre x, y, ölçek
SEHIR = [(tCEL+.18, 470, 300, 1.5), (tASI+.22, 668, 262, 1.7), (tASI+.42, 846, 330, 1.4), (tASI+.62, 300, 330, 1.35), (tASI+.78, 560, 408, 1.3)]                                       # şehre asılanlar (levha birimi)
def _pik(F, x, y): return F[int(kis(y, 0, H-1)), int(kis(x, 0, W-1))].copy()
def salin(t, t0): u = t-t0; return .16*math.exp(-3.2*u)*math.sin(2*math.pi*1.9*u) if u > 0 else 0.
def celenk_as(K, kam, t, L, x_of, isikli=None, elden=False):
    """elden: eller taşıyıp bıraktı, yalnız sallanır"""
    for i, q in enumerate(L):
        t0, x, y, sc = q[:4]; ad = 'c_celenk_dal'; u = 1.*(t >= t0) if elden else (t-t0+.18)/.18
        if u <= 0: continue
        k = cik(min(1, u)); X, Y = x+x_of, y-46*(1-k); r = salin(t, t0)+(.30*(1-k) if i % 2 else -.30*(1-k)); p = parca(ad); s = 1+.10*math.exp(-5*max(0, t-t0))*math.sin(12*max(0, t-t0)); P = [(p.mil[0]+a, p.mil[1]+b) for a, b in ((-92, 0), (92, 0), (0, 36), (-48, 24), (48, 24))]; d = 46*salin(t, t0); Q = [P[0], P[1], (P[2][0]+d, P[2][1]*s), (P[3][0]+d*.7, P[3][1]*s), (P[4][0]+d*.7, P[4][1]*s)]; koy(K, p, X, Y, kam, sc=sc, rot=r, kukla=(P, Q), a=min(1, u*2), golge=.5, gx=4, gy=9, gb=7)
        if isikli is not None: c, n = math.cos(r)*sc, math.sin(r)*sc; isikli += [q_+(i*7+j, kam[2]*sc, _pik(K[0], *q_)) for j, q_ in enumerate(ek_(kam, X+a*c-b*n, Y+a*n+b*c) for a, b in taneler(ad))]
def yumruk(K, kam, x, y, sc, rot, ay): koy(K, 'sI_yumruk', x, y, kam, sc=sc, rot=rot, ayna=ay, golge=.45, gx=3, gy=6, gb=5)
# ---------------------------------------------------------------- kamera: cümle başına bir kadraj
tK1, tK2 = tKRL-.10, tAMA-.06
def kam_(t):
    y = [(T0-.12, (1330, 1090, 2.9)), (T0+.42, (752, 1070, 3.1), cik), (tK1, (728, 1066, 3.5), io), (tK1+.55, (700, 1058, 3.42), io), (tK2-.02, (694, 1056, 3.55), io), (tK2+.42, (634, 1022, 3.86), io), (tIN2+.05, (640, 1016, 4.08), io)]
    if t > tY2: y = [(tYS, (HD-22, 992, 3.5)), (tASI+.10, (HD-16, 988, 3.62), io), (T1, (HD-64, 1004, 2.78), io)]
    x, y_, z = yol(t, duz(y)); a, b = el(t, 2.2, 8); s = O.sars(t, [(tKAD+.12, 6.), (tTIR, 9.), (tCEL, 4.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
# ---------------------------------------------------------------- J01: akış, sarsılan adam, baba, lanet
def akis(t):
    kam = kam_(t); K = arka(kam); F, E = K; h = hx_(t); gor = float(sg(t, tGOR-.1, tGOR+.3)*(1-sg(t, tGO2-.1, tGO2+.25)))
    if gor > .01: L_ = (F @ np.array([.30, .45, .25], f32))[..., None]; F[:] = F*(1-.5*gor)+(L_*1.25*(1+.12*gur(t, 9, 7.)))*np.array((.10, .22, .85), f32)*.5*gor          # gördüğü: bir an göğün ve duvarın rengi
    a = float(sg(t, tINA-.50, tINA-.22))*(1-float(sg(t, tIN2-.10, tIN2+.06))); at_ciz(K, kam, t, araba=kam[2] < 4., goz_=a, bakis=O.gec(t, [(tINA-1, (.4, .2)), (tINA-.10, (.95, .75))], .10, 0, .05), kirp=O.zarf(t, tINA+.26, .04, .02, .06)); sozler(K, kam, t, (kx_(t)-26, 1034), h)
    sira(K, kam, t, 1380, .95, 74., 0., ton=(.80, .78, .80), atla=((360, 905, float(sg(t, tKRL-.65, tKRL-.2))), (560, 860, float(sg(t, T0+.6, T0+1.)))))
    # baba: karşıdan gelir, bir an bakar, sırtını döner, yürür gider
    tD = tKAS+.62; xk = KX-172-190*(1-cik(kis((t-tKRL+.55)/.95)))-104*max(0., t-tD-.12); yr = t < tKIZ or t > tD+.1
    if tKRL-.6 < t < tK2+.6: ES.kisi2(K, kam, t, 'c_priamos', xk, 1396, 1., ES.don(t, [(0, 1), (tD, -1)], .18), O.gec(t, [(0, (.55, -.5)), (tKIZ-.06, (.8, .1)), (tKAS+.30, (.4, -.8)), (tD, (-.7, -.3))], .12, 0, .04), 0., O.zarf(t, tKAS+.20, .05, .02, .08), .03, -.03-.07*O.vur(t, tKAS+.30, .3, 0, .05)*(t < tD), 2.4*abs(math.sin(t*4.4))*yr, ayna=t < tD+.09)
    # sarsılan kişi: omuzlarından tutulur, başı sallanır, ata döner, söylemeye devam eder
    x = kx_(t); sr = O.zarf(t, tKAD+.10, .10, max(.2, tKRL-.35-tKAD-.10), .16); sa = sr*math.sin((t-tKAD)*2*math.pi*2.7); xp = KX-88+(-120*(1-cik(kis((t-T0-.3)/(tKAD-T0-.2)))) if t < tKAD+.1 else 0)+9*sa-(150*gir(kis((t-tKRL+.22)/.75)) if t > tKRL-.22 else 0)
    if t < tKRL+.8: gb = float(sg(t, tBAG+.42, tBAG+.58)); IN.insan(K, kam, t, xp, 1398, 'bordo', 'c_cocuk_4_bas', sc=1.17, bsc=.90, elbise=True, sol=(1.75, -.15, 'aci'), sag=(1.4, .15, 'aci'), el='avuc', yat=-.10*sr+.09*sa, bas_rot=-.20*sa+.05, yon=1-2*gb, bakis=(.6, -.1) if gb < .5 else (-.6, -.4), agiz=KO.sarki(t, 2)*(1-.6*sr)+.25*sr, kirp=.0, tohum=7, golge=.2, nefes=1.)
    ag = max(haykir(t, tBAG-.35, tBAG+1.0), haykir(t, tKRL+.05, tKAS+.35, 6.), .34*O.zarf(t, tGOR, .1, .7, .2), O.zarf(t, tLAN-.02, .08, 1.0, .25)*(.92+.08*math.sin(t*23)), .30*float(sg(t, tINA-.3, tINA-.1))); bk = O.gec(t, [(T0-1, (-.9, -.05)), (tKRL-.1, (-.8, -.1)), (tKAS+.9, (-.9, .1)), (tGOR-.1, (-.2, -.9)), (tAMA, (-.9, -.6)), (tKIM+.12, (-.8, .3)), (tINA-.05, (-.9, -.5))], .12, 0, .05)
    sav = O.vur(t, tLAN-.02, .20, .10, .10)-O.vur(t, tKIM+.25, .5, 0, 0) if t > tLAN-.3 else 0.; yo = .05*math.sin(t*9)*(t < tKAD); hz = 1.*(t < tKAD-.05); ps = 1398-254*KS_                          # omuz yüksekliği
    L = [(T0-1, (-92+14*math.sin(t*7), 1118), (-70-14*math.sin(t*7), 1090)), (tKAD+.08, (xp-33-x, 1121), (xp+31-x, 1126)), (tKRL-.12, (-96, 1092), (-74, 1120)), (tKIZ+.02, (-112, 1100), (-92, 1124)), (tD+.10, (-84, 1132), (-52, 1140)), ]
    # görü: göz ve TEK el. Yazacağı el ağır ağır böğre uzanır, söz sürerken orada kalır; öteki el karnında, uzanan kolun yenini tutar
    s1, s2 = pozlar(t, L); ii = lambda a, b: float(io(kis((t-a)/(b-a)))); u1, u2, w2 = ii(tGOR-.24, tGOR+.86), ii(tGOR-.20, tGOR+.24), ii(tKIM+.22, tKIM+.84); go = float(sg(t, tGOR-.10, tGOR+.35)*(1-sg(t, tLAN-.12, tLAN+.06)))
    if t > tGOR-.24: s1 = karis(karis((-84, 1132), (-128+20*ii(tLAN+.1, tLAN+1.2), 1094), u1), (-38, 1230), w2); s2 = karis(karis((-52, 1140), (-40, 1140), u2), (34, 1230), w2)
    B = kas(K, kam, t, x, yat=-.10*hz-.05*sr+.05*sa+.20*sav-.05*(tKRL-.1 < t < tD), cok=2*hz, bas_rot=.05*math.sin(t*3.2)*(1-go)+.86*sav+.15*go-.06*sr+.10*float(sg(t, tINA-.3, tINA)), sol=(x+s1[0], s1[1]), sag=(x+s2[0], s2[1]), el='avuc' if tKRL-.05 < t < tGOR-.04 else ('pence', 'tut') if tGOR-.05 < t < tKIM+.5 else 'pence', bakis=bk, agiz=ag, kas=1.6+.7*go, kirp=(O.kirpma(t, 3) if t > tKRL else 0.)*(1-go)-.30*go, boy=(5.*sav+2.*go, 3.*sav), sal=.10*yo-.05*sa, dirsek=(1-2*w2, 1)); serit_ac(K, kam, t)
    if go > .02:                                        # gördüğü yangın gözünün içinde yanıp söner
        bx, by, r_ = B['bas']; c_, n_ = math.cos(r_), math.sin(r_); al = go*(.45+.55*abs(math.sin(t*7.3)*math.cos(t*4.1+.6)))
        for ex, ey in ((.3, -29.4), (18.7, -24.4)): ex, ey = -ex*KS_*.88, ey*KS_*.88; g_ = ek_(kam, bx+ex*c_-ey*n_, by+ex*n_+ey*c_); isik_noktasi(F, g_[0]/S, g_[1]/S, 1.5*kam[2], 1.05*al, (.08, .45, 1.)); isik_noktasi(F, g_[0]/S, g_[1]/S, 5.*kam[2], .22*al, (.04, .26, 1.))
    sira(K, kam, t, 1470+14*float(sg(t, tKRL-.2, tKRL+.4)), 1.12, 98., .37, ton=(.70, .68, .72), bul=1.2, HALK=ONSIRA, kat=1, atla=((600, 860, float(sg(t, tKAD-.45, tKAD))), (430, 1010, float(sg(t, tKRL-.55, tKRL-.1)))))
    lx = kf(t, [(T0, .5), (tKAD, -.3), (tKAS, .2), (tGOR, -.4), (tINA, .1), (T1, .1)]); isikla(K, t, lx, -.5, guc=.95, altin=1., cam=.5); F = parla(K[0], .86, 16, .30); return yolbul(F, kam_, t, 30, .5)
# ---------------------------------------------------------------- J03: tırnak izi ve onu örten çelenk
def asan(K, kam, t, x, y, sc, giysi, bas, hedef, yon, no, ay=1, **ek):
    """çelenk asan kişi: omzu, başı, iki kolu görünür"""
    w = dict(sc=sc, bsc=.90, elbise=True, sol=hedef[0], sag=hedef[1], el='tut', dirsek=(1, -1), yon=yon, bakis=(.2*yon, -.9), agiz=KO.sarki(t, no), kas=1.1, tohum=no, golge=.2); w.update(ek); return IN.insan(K, kam, t, x, y, giysi, bas, **w)
def son_akis(t):
    kam = kam_(t); K = arka(kam); F, E = K; tan = []; h = hx_(t); celenk_as(K, kb_(kam), t, SEHIR, 0., tan)
    # arkada sütunlu kapı: "tapınaklara çelenk"
    xt, yt, st = h+196., 1206., .98; koy(K, 'sJ_tapinak', xt, yt, kam, sc=st, ton=(.80, .78, .82), golge=0.); q = cik(kis((t-tTAP+.10)/.42)); sal = salin(t, tTAP+.32); yc = yt-206*st+74*(1-q); br = float(sg(t, tTAP+.45, tTAP+.70))
    if t > tTAP-.12: koy(K, 'c_celenk_dal', xt, yc, kam, sc=.76, rot=.5*sal, golge=.3, gx=3, gy=6, gb=5)
    for s_, g_, b_, no in ((-1, 'zeytin', 'c_cocuk_9_bas', 11), (1, 'lacivert', 'c_cocuk_4_bas', 12)): X = xt+s_*88; e = (xt+s_*(64+6*br), yc+3+66*br); asan(K, kam, t, X, yt+42, .66, g_, b_, (e, (X+s_*22, yt-62)) if s_ > 0 else ((X+s_*22, yt-62), e), -s_, no, ton=(.84, .82, .86), dirsek=(-1, 1), sira='ard')
    at_ciz(K, kam, t, araba=kam[2] < 3.2); tirnak_izi(K, kam, t); celenk_as(K, kam, t, ATIN[1:], h, tan)
    # iki kişi çelengi kapağın üstüne getirir: tırnak izinin tam üstüne
    gi = cik(kis((t-tTAP-.10)/max(.12, tCEL-.16-tTAP-.10))); q = cik(kis((t-(tCEL-.16))/.16)); ck = float(sg(t, tCEL+.24, tCEL+.62)); yy0 = 901+150*(1-gi)-7*math.sin(math.pi*q)*(t < tCEL); r = -.10*(1-gi) if t < tCEL else 0.; sc = 1.40; c, n = math.cos(r)*92*sc, math.sin(r)*92*sc; hc = h-8
    gl = float(sg(t, tTAP-.25, tTAP+.25)); xl, xr = hc-150-150*(1-gl)-110*gir(kis((t-tCEL-.55)/.9)), hc+152+130*(1-gl)+90*gir(kis((t-tCEL-.55)/.9)); el1, el2 = (hc-c, yy0-n+2), (hc+c, yy0+n+2)
    if tTAP+.14 < t < tCEL: koy(K, 'c_celenk_dal', hc, yy0, kam, sc=sc, rot=r, golge=.35, gx=4, gy=8, gb=6)
    celenk_as(K, kam, t, ATIN[:1], h, tan, True)
    if t > tTAP-.3:
        for s_, X, e, g_, b_, no in ((-1, xl, el1, 'bordo', 'c_cocuk_4_bas', 5), (1, xr, el2, 'kahve', 'sI_bas_s3', 6)): i_ = -s_; X0_ = hc+s_*151; p1, p2 = (X+i_*84, 968+34*ck), (X+i_*60, 990+34*ck); y_ = 1-gl; e = (X+i_*(21+34*y_)-i_*0, e[1]) if y_ > .02 else e; e, f = karis(e, p1, ck), karis((e[0]+i_*30, e[1]+17), p2, ck); asan(K, kam, t, X, 1332, 1.17, g_, b_, (e, f) if s_ < 0 else (f, e), -s_, no, yat=-s_*.16*(1-ck), dirsek=(s_, s_), bas_rot=s_*.06, sira='ard')
    # Kassandra: kapağa abanır, tırmalar; tırnağı kopar, çöker; kolları iner
    e = el_(t); k = float(sg(t, tKOP+.02, tKOP+.55)); w = float(sg(t, tASI-.10, tASI+.45)); x = HD-102-34*k-8*w; hd = (h+e[0]-9, e[1]+10); h2 = (h+e[0]-34, e[1]+34+4*math.sin(t*17)*(t < tKOP)); u = float(sg(t, tKOP, tKOP+.20)); u2 = float(sg(t, tKOP+.16, tKOP+.52)); a1, a2 = karis((x+16, 1150.), (x-34, 1222.), u2), karis((x+54, 1146.), (x+38, 1220.), u2); neck = t > tBOY_; ES.kucuk_koy if False else None
    bk = O.gec(t, [(tYS-1, (.8, -.6)), (tTIR, (.7, -.7)), (tKOP+.15, (.7, -.2)), (tCEL+.05, (.6, -.85)), (tASI+.15, (.1, .5)), (tASI+.75, (0., .9))], .16, 0, .05); B = kas(K, kam, t, x, 1398+4*k, yon=1, yat=.26*(1-k)+.02, cok=-13*(1-k)+12*k, sol=karis(h2, a1, u), sag=karis(hd, a2, u), bakis=bk, agiz=.55*O.zarf(t, tTIR-.3, .1, tKOP-tTIR+.1, .3)*(.7+.3*math.sin(t*9)), kirp=max(O.zarf(t, tKOP+.10, .06, .05, .1), O.zarf(t, tGEC+.75, .22, 9, .1)), bas_rot=-.20*(1-k)+.10*w+.12*O.vur(t, tASI+.25, .5, 0, 0), kas=1.6, dirsek=(1-2*u2, -1+2*u2), sal=.05*k)
    pullar(K, kam, t); mx, my, _ = B['bas']
    if neck or t > tBOY_-.30: v = gir(kis((t-tBOY_+.30)/.30)); koy(K, 'c_celenk_on', mx+1, my+16-150*(1-v), kam, sc=1.05, golge=.3, gx=2, gy=5, gb=5)
    sr = 1-float(sg(t, tGEC+.1, tGEC+.7)); sira(K, kam, t, 1494, 1.12, 40., .52, ton=(.72, .70, .74), bul=1., atla=((HD-190, HD-60),) if t > tKOP else (), sarki=sr, HALK=ONSIRA, kat=1)
    tan = [q_ for q_ in tan if np.abs(_pik(F, q_[0], q_[1])-q_[4]).max() < .10]; isikla(K, t, kf(t, [(tYS, .3), (tCEL, -.2), (T1, .1)]), -.5, guc=.95, altin=1., cam=.5); F = parla(K[0], .86, 16, .30); F = yolbul(F, kam_, t, 30, .5); return gece_in(F, t, tan) if t > tGEC-.02 else F
def gece_in(F, t, tan):
    """yukarıdan akan lacivert mine; en son altın taneler söner"""
    u = (t-tGEC)/(T1-.10-tGEC); e = lambda k: -1.45+3.1*k+.13*np.sin(uu*3.1+1.1)+.05*np.sin(uu*8.3+t*1.4); m = sg(e(u*1.18)-vv, 0, .62)[..., None]; m2 = sg(e(u*1.18-.34)-vv, 0, .95)[..., None]; N = gece(F, 1.)*.62; F = F*(1-m)+N*m; F = F*(1-m2*.60); k = float(sg(u, .84, 1.)); F = F*(1-.62*k)
    for x, y, i, z, _ in tan:
        g = float(m[int(kis(y, 0, H-1)), int(kis(x, 0, W-1)), 0])
        if g > .1 and -40 < x < W+40: isik_noktasi(F, x/S, y/S, 1.5+.9*z, g*(.75+.25*math.sin(t*5+i*2.3))*(1-.72*float(sg(u, .70+.02*(i % 9), 1.0))), (.38, .74, 1.))
    return F
# ---------------------------------------------------------------- J02: yüz, bayram, ardında yanan surlar
KOR = np.array((.10, .40, 1.), f32)
def kam_y(t): x, y, z = yol(t, [(tBU-.44, (752, 1046, 4.05)), (tYAN, (753, 1042, 4.25), io), (tYS+.3, (753, 1040, 4.4), io)]); a, b = el(t, 2.2, 4); return x+a/z, y+b/z, z
def kb_y(t): x, y, z = kam_y(t); return 596+(x-752)*.3, 268+(y-1050)*.3, 2.16+(z-4.)*.18
ALEV = [('g_alev_4', 236, 262, 1.25), ('g_alev_1', 338, 214, 1.2), ('g_alev_6', 455, 196, 1.35), ('g_alev_7', 588, 74, .85), ('g_alev_2', 680, 150, 1.0), ('g_alev_7', 742, 128, 1.0), ('g_alev_1', 846, 176, 1.35), ('g_alev_4', 930, 214, 1.2), ('g_alev_6', 1000, 262, 1.4), ('g_alev_4', 395, 330, 1.5), ('g_alev_1', 640, 330, 1.35), ('g_alev_2', 545, 262, 1.2), ('g_alev_6', 810, 380, 1.5), ('g_alev_1', 900, 420, 1.3), ('g_alev_4', 280, 420, 1.5)]
YAN_HALK = [('c_cocuk_7', 616, 1379, .92, 0), ('c_cocuk_5', 868, 1352, .96, 0), ('c_cocuk_4', 546, 1382, 1.06, 0), ('c_cocuk_9', 852, 1396, 1.12, 1), ('c_sarayli_3', 926, 1420, .98, 0), ('c_cocuk_2', 562, 1334, 1.10, 0)]                 # ilki tutulan komşu: omzu açıkta kalsın
def yuz_kare(t):
    kam, kb = kam_y(t), kb_y(t); b = float(sg(t, tYAN-.05, tYAN+.10))*(1-float(sg(t, tYS-.10, tYS))); K = levha('164v_z').ciz(kb); koy(K, 'sJ_kule', kam=kb); F, E = K; ag = portre.soz_agzi(t, 'J02'); G = cv2.GaussianBlur(F, (0, 0), 1.8*S)
    if b > .001:                                      # yangın yalnız arkada: surda ve çatılarda, aşağıdan yukarı büyür
        L = (F @ np.array([.30, .45, .25], f32))[..., None]; fl = 1+.10*gur(t, 5, 7.); D = F*.35+L*np.array((.06, .16, .62), f32)*(.6+.5*np.clip(vv*.6+.7, 0, 1.3))[..., None]; Q = (D, np.full_like(E, .5)); Q[1][..., 0] = 0
        for i, (ad, x, y, o) in enumerate(ALEV): g = cik(kis((t-tYAN+.05-.03*(i % 5))/.45)); ates.alev(Q, kb, ad, t, x=x, y=y, olc=o*(.25+.85*g), tohum=i) if g > .02 else None
        D = Q[0]; D += (np.exp(-((vv-.15)/.8)**2)*.13*fl)[..., None]*np.array((.03, .22, .85), f32); D = parla(D, .55, 40, .5); G = G*(1-b)+D*b
    K = (G, E)
    # solundaki eli komşusunun omzunda, uyarır gibi üç kez çeker; öteki kolu alevi gösterir. İki el birden baş hizasına çıkmaz, kollar hiç eş durmaz
    ck = sum(float(sg(t, q, q+.10)*(1-sg(t, q+.16, q+.50))) for q in (tTRU-.06, tYAN+.02, tYAN+.66)); eg = .03+.022*ck
    for j, (ad, x, y, sc, ay) in enumerate(YAN_HALK): x += -16 if x < 740 else 22; yuru(K, kam, t, ad, x+(t-tBU)*(13 if j else 5)+(0 if j else 5*ck), y+26, sc, ay, j+2, 1.15, ton=tuple(1-b*(1-q) for q in (.62, .74, .96)), **({} if j else dict(egil=eg, ziplama=0.)))
    y1 = O.vur(t, tYAN-.03, .20, .12, .10); y2 = float(sg(t, tYS-.05, tYS+.3)); kx, ky, ks = YAN_HALK[0][1:4]; s1 = (kx-16+(t-tBU)*5+5*ck+48*ks+eg*283*ks, ky+26-283*ks-2*ck); s2 = pozlar(t, [(tBU-1, (26, 1236)), (tYAN-.20, (94, 1124)), (tYAN-.02, (106, 996)), (tYS+.06, (70, 1170))], .24)[0]; s2 = (752+s2[0]+3*gur(t, 9, 1.1), s2[1]+3*gur(t, 4, 1.3)-6*ck*(t > tYAN))
    F1, al = katman(lambda Q: kas(Q, kam, t, 752, yon=1, bakis=(.0, -.12) if t < tYAN else (.05, -.25), kirp=O.zarf(t, tYS+.02, .05, .03, .08), agiz=max(ag*1.1, .10), sol=s1, sag=s2, el=('pence', 'goster'), dirsek=(1, -1), yat=-.035+.03*ck+.012*math.sin(t*2.2), bas_rot=-.06*y1*(1-y2)+.02*gur(t, 7, .8), kas=1.7, golge=0.)); d = cv2.GaussianBlur(al[..., 0], (0, 0), 7*S); rim = np.clip(al[..., 0]-d, 0, 1)*al[..., 0]*b; F = K[0]; F *= 1-al; F += F1*(1-b*(1-np.array((.74, .84, .98), f32)))+(rim*1.3)[..., None]*np.array((.10, .46, 1.), f32); E *= 1-al
    if b > .001:
        r = np.random.default_rng(6)
        for i in range(40): a, bb, c, d_ = r.random(4); v = (t*(.35+.5*c)+a) % 1; isik_noktasi(F, 1920*(bb+.03*math.sin(t*3+i)), 1120-1200*v, 1.4+2.6*d_, .7*b*math.sin(math.pi*v), (.12, .50, 1.))
    isikla(K, t, -.3, -.5, guc=.95*(1-.6*b), altin=1., cam=.5); return parla(K[0], .86, 16, .30)
def kare(t, don=None):
    F = yuz_kare(t) if tBU-.24 <= t < tYS+.10 else son_akis(t) if t >= tYS else akis(t); F = O.ortu(F, .75*(1-float(sg(t, T0-.02, T0+.13))), (.80, .79, .82))      # savrulma atın beyaz böğründen çıkar
    return bitir(F, int(t*30), ken=1.)
