"""J: Kassandra. Herkes atın yanında şehre akar, tek bir kadın ata doğru, ters yöne yürür. İster: atı durdurmak. Duyan: yalnız atın içindekiler.
J01 "bir kadın": başların arasından ters yönde beliren yüz; omuzlar çarpar, dönen yok · "kralın kızı": babası karşısından gelir, gözü bir an ona değer, sonra ata kayar · "Kassandra": şeridi ardında açılır
    "Olacakları görürdü": önünden geçen kız, tam onun baktığı yerde bir an kömür olur, çelengi yanar; geçince yine şarkı söylüyordur · "lanetliydi": ağzından siyah yazı gibi çizgiler çıkar, iki karış ötede ufalanıp düşer
    "kimse ona inanmazdı": tam başının üstünden kapağın aralığı geçer; içeriden bir göz ona bakar (duyan tek kişi), ürker, kapağı içeriden çeker
J02 yüzü; gözleri bizim arkamıza bakar. "yanacak": bütün şehir alev alev, herkes kapkara, ama şarkı sürüyor (imza); sonra yine bayram
J03 kapağa yapışır, at yürür: tırnakları beyaz minede dört siyah çizgi bırakır. "bakan olmadı": önden geçen başların hepsi arkadan. "çelenk": çizgilerin üstüne çelenk asarlar; bir çelenk onun boynuna iner. Üstlerine gece iner; en son çelenklerin altın taneleri söner (K'nin pencereleri oradan başlar)."""
from motor import *
from zaman import A, Z
import motor, oyun as O, kass_oyna as KO, ates, portre
from s_I_goz import aralik_goz
from s_J_parca import UC
T0, T1 = Z['SAHNE']['J'], Z['SAHNE']['K']; BIZ = KO.BIZ
tKAD, tBAG, tKRL, tKIZ, tKAS = [A('J01@'+w) for w in ('kadın', 'bağırıyordu', 'kralın', 'kızı', 'Kassandra')]; tOLA, tGOR, tGO2 = A('J01@Olacakları'), A('J01@görürdü'), A('J01@görürdü$'); tAMA, tLAN, tKIM, tINA, tIN2 = A('J01@ama'), A('J01@lanetliydi'), A('J01@kimse'), A('J01@inanmazdı'), A('J01$')
tBU, tTRU, tYAN, tY2 = A('J02'), A('J02@Truva'), A('J02@yanacak'), A('J02$'); tDON, tBAK, tOLM = A('J03'), A('J03@bakan'), A('J03@olmadı'); tTAP, tCEL, tASI, tAS2 = A('J03@tapınaklara'), A('J03@çelenk'), A('J03@asıyorlardı'), A('J03$')
tYS = max(tYAN+.45, min(tY2-.10, tYAN+.62)); tTIR = max(tYS+.30, min(tY2+.44, tDON-.50)); tKOP = max(tTIR+.6, min(tOLM+.22, tTAP-.22)); tGEC = min(tASI+.62, T1-1.45)      # yangın biter · tırnak değer · tırnak kopar · gece iner
def duz(L, e=.03):
    """seslendirme kayınca sıra bozulmasın: her an bir öncekinden sonra"""
    o = [L[0]]; [o.append((max(q[0], o[-1][0]+e),)+tuple(q[1:])) for q in L[1:]]; return o
tBOY_ = min(tASI+.92, T1-1.10)                                  # çelenk Kassandra'nın boynuna oturur
KX = 745.                                                       # Kassandra'nın durduğu yer
def kx_(t): return kf(t, [(T0-.4, KX+165), (tKRL-.15, KX+4, lambda u: u), (tKRL+.25, KX, cik)])
# ---------------------------------------------------------------- at: arkadan, bize göre sağa yürür
SA, AY = 1.25, -205.
def hx_(t): return kf(t, duz([(T0-1., KX-290, io), (tKIM+.45, KX-30, lambda u: u), (tY2-.1, KX+66, lambda u: u), (tTIR, KX+98, lambda u: u), (tKOP, KX+160, lambda u: u), (tKOP+.45, KX+171, cik)]))      # kapağın ortası (dünya)
def gat(k): x, y, z = k; return x/SA, (y-AY)/SA, z*SA
def ad_(px, py, t): return (px-431)*SA+hx_(t), py*SA+AY           # atın kendi noktası -> dünya
def at_ciz(K, kam, t, araba=True, celenk=1.):
    g = gat(kam); dx = hx_(t)/SA-431; v = 1-float(sg(t, tKOP, tKOP+.4)); r = .006*math.sin(t*5.2)*v
    if araba: KO.araba(K, g, yol=dx, dx=dx)
    ac = KO.AR+.30*float(sg(t, tINA-.75, tINA-.30))*(1-float(sg(t, tINA+.46, tINA+.54)))*1.; ac -= .12*float(sg(t, tINA+.46, tINA+.54)); yer = KO.at(K, g, 330+dx, 1262, rot=r, t=t, ac=ac, bakis=(.6, .1), bas=.03*math.sin(t*2.6)*v, celenk=celenk)
    a = float(sg(t, tINA-.62, tINA-.42))*(1-float(sg(t, tINA+.42, tINA+.52)))      # kapağın aralığındaki göz: ona bakar, büyür, kaçar
    if a > .01: aralik_goz(K, g, yer, ac, bakis=O.gec(t, [(tINA-1, (.6, .3)), (tINA-.26, (-.30, 1.)), (tINA+.36, (.8, .1))], .08, 0, .05), kirp=O.zarf(t, tINA+.26, .04, .01, .06)*.8, a=min(1, a*1.6), gir=a, en=17., y=941.)
    return yer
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
KOR = np.array((.10, .40, 1.), f32)
def komur(F, al, t, isik=(0., -1.), guc=1.):
    """katmanı kömüre çevirir: kapkara yüz, ateşe bakan kenarda kor çizgi"""
    d = 5*S; k = cv2.GaussianBlur(np.roll(al[..., 0], (int(isik[1]*-d), int(isik[0]*-d)), (0, 1)), (0, 0), 3.2*S+.5); r = np.clip(al[..., 0]-k, 0, 1)*al[..., 0]; L = (F @ np.array([.114, .587, .299], f32))[..., None]; return L*np.array((.060, .085, .185), f32)+(r*2.0*guc*(1+.16*gur(t, 4, 7.)))[..., None]*KOR
# ---------------------------------------------------------------- Kassandra
def kas(K, kam, t, x=None, yon=-1, **ek):
    x = kx_(t) if x is None else x; yur = 1. if t < tKRL-.1 else 0.; it = -1.05*sum(O.zarf(t, a, .06, .02, .30) for a in (T0+.55, tKAD+.12, tBAG+.62, tKIZ+1.42)); w = dict(adim=yur, yon=yon, itil=it, kas=1.45, bakis=(-.8, -.1), agiz=.12, golge=.5); w.update(ek)
    if t >= tKRL-.1: b = w.pop('adim'), w.pop('itil'); return KO.kisi(K, 'c_kassandra', kam, t, x, 1398, ayna=yon < 0, egil=.02+.05*it, nefes=1.7, **{k: v for k, v in w.items() if k != 'yon'})
    return KO.kassandra_yuru(K, kam, t, x, 1398, **w)
def haykir(t, a, b, f=5.2): return O.zarf(t, a, .06, max(.05, b-a-.10), .12)*(.62+.34*abs(math.sin((t-a)*f)))
def serit_ac(K, kam, t):
    """CASSANDRA: ardında rüzgâr almış gibi açılır, dalgalanır"""
    u = O.vur(t, tKAS, .26, 0, .10)
    if t < tKAS or t > tGOR: return
    p = parca('c_serit_kassandra'); r = .28; sx = max(.03, min(1.06, u)); vx, vy = -153*sx, 59; c, n = math.cos(r), math.sin(r); sol = (kx_(t)+16, 1088.); m = (sol[0]-(vx*c-vy*n), sol[1]-(vx*n+vy*c)); X = np.linspace(p.x0+6, p.x0+p.en-6, 7); Y0 = p.y0+p.boy*.80-(X-X[0])*.26; P = np.vstack([np.stack([X, Y0-12], 1), np.stack([X, Y0+12], 1)]); q = (X-X[0])/(X[-1]-X[0]); D = 5.5*q*np.sin(q*5.2-t*6.4)+2*np.sin(t*2.1)*q; koy(K, p, m[0], m[1], kam, sc=1.12, rot=r, sx=sx, kukla=(P, P+np.stack([0*np.r_[D, D], np.r_[D, D]], 1)), golge=.5, a=1-float(sg(t, tOLA+.1, tOLA+.4)))
# ---------------------------------------------------------------- siyah sözler: yazı gibi çizgiler, iki karışta düşer
@functools.lru_cache(8)
def yazi(no):
    """el yazısı gibi, okunmayan çizgi: [(vuruş noktaları)] 0..L uzunlukta, harf boyu ~6 birim"""
    r = np.random.default_rng(60+no); o = []; x = 0.
    for _ in range(int(r.integers(6, 8))):
        k = r.integers(0, 6); w = r.uniform(5.2, 9); u = np.linspace(0, 1, 14)
        if k == 0: P = np.stack([x+w*(u+.30*np.sin(2*np.pi*u)), -4.2*np.sin(np.pi*u)-5.5*np.sin(np.pi*u)**3], 1)      # ilmek
        elif k == 1: P = np.stack([x+w*u, 3.0*np.sin(3*np.pi*u)-1.], 1)
        elif k == 2: P = np.stack([x+w*(u-.22*np.sin(2*np.pi*u)), 4.5*np.sin(np.pi*u)+3.6*np.sin(np.pi*u)**4], 1)
        elif k == 3: P = np.stack([x+w*(.5-.5*np.cos(2*np.pi*u*.85)), -3.4*np.sin(2*np.pi*u*.85)], 1)
        elif k == 4: P = np.stack([x+w*(.42+.16*u), -9+13*u], 1)
        else: P = np.stack([x+w*u, -5.5*np.abs(np.sin(2*np.pi*u))+1.4], 1)
        o.append(P); x += w*.92
    return [q*1.75 for q in o], x*1.75
def sozler(K, kam, t, agz):
    """ağızdan sola uzar; 88 birimde görünmez duvara çarpmış gibi sıkışır, parça parça düşer"""
    F, E = K; X, Y, z = kam; RR = np.random.default_rng(3).uniform(-1, 1, (4, 12, 4))
    for no, t0 in enumerate((tLAN+.02, tLAN+.40, tLAN+.78)):
        u = t-t0
        if u <= 0 or u > 2.2: continue
        P, L = yazi(no); eg = -.10+.13*no; c, n = math.cos(math.pi-eg), math.sin(math.pi-eg); yol_ = 330*u
        for i, q in enumerate(P):
            s0 = L-q[0, 0]; ts = (92+4*RR[no, i, 0]+s0*.42)/330.; ds = min(yol_, 330*ts)-s0           # yazının başı önde gider
            if ds < 0: continue
            v = max(0., u-ts-.03*i); m = q.mean(0); r = v*5*RR[no, i, 1]; cc, nn = math.cos(r), math.sin(r); w = (q-m)*(1-.25*min(1, v*8)); w = np.stack([w[:, 0]*cc-w[:, 1]*nn, w[:, 0]*nn+w[:, 1]*cc], 1); bx, by = agz[0]+ds*c, agz[1]+ds*n+6*math.sin(ds*.05+no*2); g = np.stack([bx-w[:, 0]+14*RR[no, i, 2]*v, by+w[:, 1]+.5*330*v*v-10*v], 1); a = float(1-sg(v, .75, 1.0))*min(1., ds/7.)
            if a > .02: cizgi(F, (g-(X, Y))*z*S+(W/2, H/2), np.interp(np.linspace(0, 1, len(g)), [0, .3, .8, 1], [.8, 2.5, 1.9, .6])*z*S, (.075, .06, .07), a, uc=(.3, .3)); 
# ---------------------------------------------------------------- görmek: bakışının önünden geçen kız bir an yanar
def goren(K, kam, t):
    x = 545+(t-tOLA)*86; b = float(sg(t, tGOR-.04, tGOR+.10))*(1-float(sg(t, tGO2-.10, tGO2+.05)))
    f = lambda Q: yuru(Q, kam, t, 'c_cocuk_5', x, 1392, 1.16, 0, 5)
    if b <= .01: f(K); return
    F, al = katman(f); hx, hy = x-6.7, 1392-330*1.16; Q = (np.zeros_like(F), np.full_like(F, .5)); D = K[0]*(1-.55*b); hl = np.exp(-(((xx-ek_(kam, hx, hy)[0])/(120*kam[2]*S))**2+((yy-ek_(kam, hx, hy)[1])/(105*kam[2]*S))**2)); D += (hl*.42*b*(1+.15*gur(t, 9, 7.)))[..., None]*np.array((.05, .22, .80), f32); K[0][:] = D
    ates.alev(K, kam, 'g_alev_6', t, x=hx-3, y=hy+34, olc=.92, a=b); F2 = F*(1-b)+komur(F, al, t)*b; K[0][:] = K[0]*(1-al)+F2; K[1][:] = K[1]*(1-al*(1)); [ates.alev(K, kam, ad, t, x=hx+dx, y=hy+dy, olc=o, a=b, tohum=i) for i, (ad, dx, dy, o) in enumerate((('g_alev_3', -24, 20, .62), ('g_alev_5', 3, 12, .55), ('g_alev_3', 25, 26, .50)))]
# ---------------------------------------------------------------- tırnak
ROT = -.52
def el_(t):
    """orta parmağın ucu (dünya), görünürlük"""
    u = cik(kis((t-tTIR+.13)/.13)); k = gir(kis((t-tKOP)/.34)); tt = float(sg(t, tTIR, tTIR+.1))*(1-k); return hx_(tTIR)-39+7*float(sg(t, tTIR, tKOP))-58*(1-u)-16*k+.35*tt*math.sin(t*31), 957+3.0*math.sin((t-tTIR)*3.1)*tt+52*(1-u)+118*k+.30*tt*math.sin(t*19), float(t > tTIR-.13)*(1-k*.0)
@functools.lru_cache(4)
def izler(n):
    """tırnakların atın üstünde (at birimi, dünya ölçeği) çizdiği yol; n: 60'lık adım"""
    c, s = math.cos(ROT), math.sin(ROT); T = [tTIR+i/90. for i in range(n+1)]; return [np.array([(lambda e, h: (e[0]+u*c-v*s-h, e[1]+u*s+v*c))(el_(q), hx_(q)) for q in T]) for u, v in UC]
def tirnak_izi(K, kam, t):
    if t <= tTIR: return
    n = int((min(t, tKOP)-tTIR)*90); L = izler(n) if n > 7 else []; X, Y, z = kam; h = hx_(t); zs = z*S; r = np.random.default_rng(4); F, E = K
    for i, P in enumerate(L):
        q = (P+(h, 0)-(X, Y))*zs+(W/2, H/2); m = len(q); w = (1.75+.30*np.sin(np.arange(m)*.17+i*2)+.16*np.sin(np.arange(m)*.61+i))*zs*(1. if i != 3 else .8); w[:6] *= np.linspace(.5, 1, 6); cizgi(F, q+(.7*zs, .9*zs), w*.8, (1., .99, .99), .8, uc=(.3, .6)); cizgi(F, q, w, (.085, .06, .075), 1., uc=(.35, .8)); E[..., 0] *= 1
def pullar(K, kam, t):
    """tırnağın altından düşen beyaz mine kırıntıları"""
    r = np.random.default_rng(12); X, Y, z = kam
    for i in range(34):
        a, b, c, d = r.random(4); t0 = tTIR+.02+a*(tKOP-tTIR); u = t-t0
        if not 0 < u < .8: continue
        e = el_(t0); k = UC[i % 4]; x, y = e[0]+k[0]+(-14+30*b)*u, e[1]+k[1]-26*c*u+.5*340*u*u; q = .8+1.3*d; th = u*14*(b-.5)+c*6; P = np.array([(-q, -.5*q), (.8*q, -.7*q), (q, .5*q), (-.6*q, .8*q)]); cc, nn = math.cos(th), math.sin(th); P = np.stack([P[:, 0]*cc-P[:, 1]*nn, P[:, 0]*nn+P[:, 1]*cc], 1)+(x, y); P = (P-(X, Y))*z*S+(W/2, H/2); c_ = P.mean(0); cv2.fillPoly(K[0], [np.round((c_+(P-c_)*1.55)*16).astype(np.int32)], (.16, .13, .15), cv2.LINE_AA, 4); cv2.fillPoly(K[0], [np.round(P*16).astype(np.int32)], (.97, .96, .96), cv2.LINE_AA, 4)
# ---------------------------------------------------------------- çelenkler
@functools.lru_cache(None)
def taneler(ad):
    """çelengin altın taneleri: parçanın kendi birimi (milden)"""
    p = parca(ad); im = cv2.imread(f'{KLASOR}/{ad}.png', -1); h = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2HSV); m = ((h[..., 0] > 10) & (h[..., 0] < 24) & (h[..., 1] > 90) & (im[..., 3] > 200)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((int(p.k*1.1) | 1,)*2, np.uint8)); n, _, st, ce = cv2.connectedComponentsWithStats(m); return [(ce[i][0]/p.k+p.x0-p.mil[0], ce[i][1]/p.k+p.y0-p.mil[1]) for i in range(1, n) if st[i, 4] > p.k*p.k*3]
ATIN = [(tCEL, -62, 918, 1.12, 'c_celenk_dal'), (tASI+.30, 26, 868, .92, 'c_celenk_dal'), (tASI+.52, -232, 906, 1.08, 'c_celenk_dal'), (tASI+.72, -146, 842, .80, 'c_celenk_dal')]      # an, kapağa göre x, y, ölçek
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
# ---------------------------------------------------------------- kamera
def kam_(t):
    y = [(T0-.12, (1330, 1090, 2.9)), (T0+.42, (816, 1080, 2.75), cik), (tKAD-.10, (800, 1072, 3.15), io), (tBAG+.1, (764, 1062, 3.7), io), (tKRL-.12, (738, 1060, 3.75), io), (tKRL+.40, (752, 1062, 4.0), git), (tKAS+.10, (786, 1058, 3.85), io), (tKAS+.80, (800, 1056, 3.9), io), (tOLA+.24, (680, 1046, 5.1), git), (tGO2, (686, 1042, 5.4), io), (tLAN+.10, (668, 1040, 5.2), io), (tLAN+1.0, (664, 1044, 5.35), io), (tINA-.62, (668, 1046, 5.4), io), (tINA-.20, (738, 998, 8.2), git), (min(tIN2+.10, tBU-.44), (739, 996, 8.8), io), (tBU-.19, (746, 1034, 15.), gir),      # sonunda yüze atılır: J02'ye bulanıkla geçilir
         (tTIR-.42, (700, 1010, 5.2)), (tTIR-.02, (796, 992, 5.5), git), (tKOP-.1, (806, 992, 5.8), io), (tTAP+.05, (818, 984, 5.6), io), (tCEL+.12, (830, 972, 5.5), io), (tASI-.06, (830, 972, 5.6), io), (tASI+.62, (790, 1000, 2.62), git), (T1+.2, (786, 992, 2.45), io)]
    x, y_, z = yol(t, duz(y)); a, b = el(t, 2.2, 8); s = O.sars(t, [(tKAD+.12, 6.), (tBAG+.62, 7.), (tTIR, 10.), (tCEL, 5.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
# ---------------------------------------------------------------- J01 ve J03: akış
def akis(t):
    kam = kam_(t); K = arka(kam); son = t > tY2; tan = []; F, E = K
    if son: celenk_as(K, kb_(kam), t, SEHIR, 0., tan)
    yak = kam[2] > 4.6; at_ciz(K, kam, t, araba=not yak); tirnak_izi(K, kam, t)
    if son: celenk_as(K, kam, t, ATIN[1:], hx_(t), tan)
    if not son:
        sira(K, kam, t, 1380, .95, 74., 0., ton=(.80, .78, .80), atla=((560, 905, float(sg(t, tKRL-.65, tKRL-.2))),))
        # baba: karşıdan gelir; gözü ona değer, ata kayar
        xk = KX-172+(t-tKRL+.5)*50
        if tKRL-1.4 < t < tOLA+1.: KO.kisi(K, 'c_priamos', kam, t, xk, 1396, ayna=True, egil=.03+.02*math.sin(t*4), ziplama=2*abs(math.sin(t*4.2)), bakis=O.gec(t, [(0, (.55, -.5)), (tKIZ-.06, (.75, .12)), (tKAS+.18, (.5, -.75))], .12, 0, .04), kirp=O.zarf(t, tKAS+.10, .05, .02, .08), bas_rot=-.03-.09*O.vur(t, tKAS+.18, .3, 0, .05), golge=.5)
        if tOLA-1. < t < tY2: goren(K, kam, t)
        xs = 500+(t-tAMA)*36
        if tAMA-.8 < t < tY2: yuru(K, kam, t, 'c_sarayli_3', xs, 1398, 1.0, 0, 12, .9, bakis=(.8, -.35))
    if t < tY2:
        ag = max(haykir(t, tBAG-.35, tBAG+1.0), haykir(t, tKRL+.05, tKAS+.35, 6.), .30*O.zarf(t, tGOR, .1, .7, .2), haykir(t, tLAN-.02, tLAN+1.05, 8.), .34*float(sg(t, tINA-.3, tINA-.1))); bk = O.gec(t, [(T0-1, (-.9, -.05)), (tKRL-.1, (-.7, -.15)), (tKAS+.9, (-.9, .05)), (tOLA+.2, (-1., .10)), (tGOR+.55, (-.8, .2)), (tAMA, (-1., .0)), (tKIM+.12, (-.7, .75)), (tINA-.34, (-.05, -1.15))], .12, 0, .05)
        kx = kas(K, kam, t, agiz=ag, bakis=bk, kirp=O.zarf(t, tINA-.40, .04, .01, .07) if t > tGOR else O.kirpma(t, 3), bas_rot=(.05*math.sin(t*3.2)-.07*float(sg(t, tINA-.4, tINA-.1))+.05*O.zarf(t, tKIM+.1, .15, .3, .15))); serit_ac(K, kam, t)
        if tLAN < t < tLAN+3: sozler(K, kam, t, (kx_(t)-23, 1050))
        sira(K, kam, t, 1470+14*float(sg(t, tKRL-.2, tKRL+.4)), 1.12, 98., .37, ton=(.70, .68, .72), bul=1.2, HALK=ONSIRA, kat=1, atla=((600, 860, float(sg(t, tINA-1.15, tINA-.7))), (700, 1010, float(sg(t, tKAS-.75, tKAS-.3)*(1-sg(t, tOLA, tOLA+.45))))))
        for ad, t0, v, y, sc, ay, no in (('c_cocuk_3', T0+.42, 900, 1800, 2.35, 0, 1), ('c_cocuk_10', T0+1.75, 760, 1835, 2.2, 0, 4), ('c_cocuk_8', tKRL+.12, 1500, 1720, 2.4, 0, 2)): onden(K, kam, t, ad, t0, v, y, sc, ay, no)
    else:
        w = float(sg(t, tASI-.05, tASI+.4)); bk = O.gec(t, [(tY2, (.9, -.55)), (tDON+.10, (.55, .85)), (tBAK+.10, (.95, .75)), (tOLM+.12, (.9, -.5)), (tCEL+.1, (.6, -.2)), (tASI+.45, (0., .0)), (max(tGEC+.55, tBOY_+.08), (.0, .85))], .14, 0, .05); neck = t > tBOY_; sr = 1-float(sg(t, tGEC+.1, tGEC+.7))
        if w > .02: sira(K, kam, t, 1384, .95, 26., .15, atla=((672, 836),), sarki=sr)
        kas(K, kam, t, x=KX-2, yon=1, bakis=bk, agiz=.42*O.zarf(t, tTIR-.4, .1, tKOP-tTIR, .3)*(.7+.3*math.sin(t*9)), kirp=max(O.zarf(t, tOLM+.05, .06, .04, .1), O.zarf(t, tGEC+.75, .22, 9, .1)), bas_rot=-.06*(1-w)+.07*O.zarf(t, tBOY_, .06, .08, .4)+.03*float(sg(t, tBOY_, tBOY_+.3)), celenk=KO.BOYUN_DIBI if neck else None)
        e = el_(t)
        if e[2] > 0 and t < tKOP+.34: koy(K, 'sJ_kol', e[0], e[1], kam, rot=ROT+.5*gir(kis((t-tKOP)/.34)), golge=.5, gx=5, gy=9, gb=6)
        pullar(K, kam, t); celenk_as(K, kam, t, ATIN[:1], hx_(t), tan, True)
        if tTAP-.05 < t < tCEL+.45:                      # çelengi asan eller
            q = cik(kis((t-(tCEL-.18))/.18)); gi = cik(kis((t-tTAP)/max(.1, tCEL-.18-tTAP))); ck = gir(kis((t-tCEL-.10)/.30)); h = hx_(t)-62; sc = 1.12; yy0 = 918+128*(1-gi)-6*math.sin(math.pi*q)+104*ck
            r = -.22*(1-gi)-.10*(1-q) if t < tCEL else 0.
            if t < tCEL: koy(K, 'c_celenk_dal', h, yy0, kam, sc=sc, rot=r, golge=.5, gx=4, gy=9, gb=7)
            c, n = 0, 0; c, n = math.cos(r)*92*sc, math.sin(r)*92*sc; [koy(K, f'sI_uzanan_{no}', h+s_*c, yy0+s_*n+4, kam, sc=1.0, rot=-s_*1.10, ayna=s_ > 0, golge=.45, gx=4, gy=8, gb=7) for s_, no in ((-1, 2), (1, 1))]; yumruk(K, kam, h-c, yy0-n-2, 1.05, 2.0, False); yumruk(K, kam, h+c, yy0+n-2, 1.05, 1.2, True)
        if tBOY_-.30 < t <= tBOY_: q = gir(kis((t-tBOY_+.30)/.30)); koy(K, 'c_celenk_on', KX+4, 1074-150*(1-q), kam, golge=.4, gx=2, gy=6, gb=5)
        if w > .02: sira(K, kam, t, 1470, 1.14, 34., .52, atla=((680, 830),), sarki=sr, HALK=ONSIRA, kat=1)
        else:                                            # "dönüp bakan olmadı": önden geçen başların hepsi arkadan
            for j, (ad, x, dy) in enumerate((('c_cocuk_10', 584, 6), ('c_cocuk_8', 880, 18), ('c_cocuk_3', 642, 34), ('c_cocuk_3', 962, 10), ('c_cocuk_10', 916, 40), ('c_cocuk_8', 536, 30))): sc = dict(c_cocuk_3=1.44, c_cocuk_8=1.50, c_cocuk_10=1.46)[ad]; yuru(K, kam, t, ad, x+(t-tTIR)*13, 1060+dy+dict(c_cocuk_3=300, c_cocuk_8=296, c_cocuk_10=292)[ad]*sc, sc, 0, j+3, 0., .8, bul=1.4, ton=(.74, .72, .76), golge=.4)
    tan = [q for q in tan if np.abs(_pik(F, q[0], q[1])-q[4]).max() < .10]
    lx = kf(t, [(T0, .5), (tKAD, -.3), (tKAS, .2), (tGOR, -.4), (tINA, .1), (tTIR, .3), (tCEL, -.2), (T1, .1)]); isikla(K, t, lx, -.5, guc=.95, altin=1., cam=.5); F = parla(K[0], .86, 16, .30)
    if kam[2] > 4.4: F = odak(F, 0, 0, .68, 4., float(sg(kam[2], 4.4, 7)))
    F = yolbul(F, kam_, t, 30, .5); return gece_in(F, t, tan) if t > tGEC-.02 else F
def gece_in(F, t, tan):
    """yukarıdan akan lacivert mine; en son altın taneler söner"""
    u = (t-tGEC)/(T1-.10-tGEC); e = lambda k: -1.45+3.1*k+.13*np.sin(uu*3.1+1.1)+.05*np.sin(uu*8.3+t*1.4); m = sg(e(u*1.18)-vv, 0, .62)[..., None]; m2 = sg(e(u*1.18-.34)-vv, 0, .95)[..., None]; N = gece(F, 1.)*.62; F = F*(1-m)+N*m; F = F*(1-m2*.93); k = float(sg(u, .78, 1.)); F = F*(1-.80*k)
    for x, y, i, z, _ in tan:
        g = float(m[int(kis(y, 0, H-1)), int(kis(x, 0, W-1)), 0])
        if g > .1 and -40 < x < W+40: isik_noktasi(F, x/S, y/S, 1.5+.9*z, g*(.75+.25*math.sin(t*5+i*2.3))*(1-.72*float(sg(u, .70+.02*(i % 9), 1.0))), (.38, .74, 1.))
    return F
# ---------------------------------------------------------------- J02: yüz, bayram, bir an bütün şehir alev
def kam_y(t):
    x, y, z = yol(t, duz([(tBU-.42, (742, 1030, 7.4)), (tBU+.02, (756, 1050, 5.1), git), (tTRU, (759, 1048, 5.4), io), (tYAN, (762, 1046, 6.0), io), (tY2, (763, 1045, 6.3), io), (tTIR-.42, (764, 1044, 6.4), io), (tTIR-.16, (905, 1010, 5.8), gir)])); a, b = el(t, 2.2, 4); return x+a/z, y+b/z, z
def kb_y(t): x, y, z = kam_y(t); return 596+(x-752)*.3, 268+(y-1050)*.3, 2.28+(z-4.6)*.18
ALEV = [('g_alev_4', 236, 262, 1.25), ('g_alev_1', 338, 214, 1.2), ('g_alev_6', 455, 196, 1.35), ('g_alev_7', 588, 74, .85), ('g_alev_2', 680, 150, 1.0), ('g_alev_7', 742, 128, 1.0), ('g_alev_1', 846, 176, 1.35), ('g_alev_4', 930, 214, 1.2), ('g_alev_6', 1000, 262, 1.4), ('g_alev_4', 395, 330, 1.5), ('g_alev_1', 640, 330, 1.35), ('g_alev_2', 545, 262, 1.2), ('g_alev_6', 810, 380, 1.5), ('g_alev_1', 900, 420, 1.3), ('g_alev_4', 280, 420, 1.5)]
YAN_HALK = [('c_cocuk_7', 598, 1384, .92, 0), ('c_cocuk_5', 868, 1352, .96, 0), ('c_cocuk_4', 646, 1398, 1.06, 0), ('c_cocuk_9', 852, 1396, 1.12, 1), ('c_sarayli_3', 926, 1420, .98, 0), ('c_cocuk_2', 616, 1326, 1.10, 0)]
YAN_BAS = [(598+32, 1384-385*.92, .55), (868-8, 1352-338*.96, .62), (646+4, 1398-322*1.06, .62), (852-4, 1396-282*1.12, .58)]
def yuz_kare(t):
    kam, kb = kam_y(t), kb_y(t); b = float(sg(t, tYAN-.01, tYAN+.05))*(1-float(sg(t, tYS, tYS+.07))); K = levha('164v_z').ciz(kb); F, E = K; ag = portre.soz_agzi(t, 'J02')
    def halk(Q):
        for j, (ad, x, y, sc, ay) in enumerate(YAN_HALK): yuru(Q, kam, t, ad, x+(t-tBU)*13, y, sc, ay, j+2, 1.15)
    kass = lambda Q: KO.kisi(Q, 'c_kassandra', kam, t, 752, 1398, bakis=(.02+.05*gur(t, 2, .5), -.34), kirp=O.zarf(t, tY2+.10, .05, .02, .08), agiz=max(ag*1.05, .10), kas=1.5, egil=-.012, bas_rot=.03*gur(t, 7, .8)-.03*float(sg(t, tYAN-.05, tYAN+.1)), nefes=2., golge=.5)
    if b < .999: G = cv2.GaussianBlur(F, (0, 0), 3.2*S); gE = E.copy()
    if b > .001:                                      # şehir kor: altın çizgiler erimiş, gök kan karası
        L = (F @ np.array([.30, .45, .25], f32))[..., None]; fl = 1+.10*gur(t, 5, 7.); D = L*np.array((.05, .12, .52), f32)*(.55+.45*np.clip(vv*.6+.7, 0, 1.3))[..., None]+(np.clip(E[..., 0]*1.1, 0, 1)*fl)[..., None]*np.array((.05, .30, .95), f32)*.85; Q = (D, np.full_like(E, .5)); Q[1][..., 0] = 0
        for i, (ad, x, y, o) in enumerate(ALEV): ates.alev(Q, kb, ad, t, x=x, y=y, olc=o, tohum=i)
        D = Q[0]; D = cv2.GaussianBlur(D, (0, 0), 1.6*S); D += (np.exp(-((vv-.35)/.75)**2)*.16*fl)[..., None]*np.array((.03, .22, .85), f32); D = parla(D, .55, 40, .55)
    if b < .999: Kg = (G, gE); halk(Kg); kass(Kg); isikla(Kg, t, -.3, -.5, guc=.95, altin=1., cam=.5); G = parla(Kg[0], .86, 16, .30)
    if b > .001:
        C, al = katman(halk); D = D*(1-al)+komur(C, al, t, (0, -1), 1.25)*1.; Q = (D, np.zeros_like(E)+.5); [ates.alev(Q, kam, ('g_alev_3', 'g_alev_5')[i % 2], t, x=x+(t-tBU)*13, y=y+16, olc=o, tohum=i+20) for i, (x, y, o) in enumerate(YAN_BAS)]; C, al = katman(kass); d = cv2.GaussianBlur(al[..., 0], (0, 0), 7*S); rim = np.clip(al[..., 0]-d, 0, 1)*al[..., 0]; D = D*(1-al)+C*np.array((.62, .74, .92), f32)*(.86+.05*fl)+(rim*1.35*fl)[..., None]*np.array((.10, .46, 1.), f32)
        r = np.random.default_rng(6)
        for i in range(46): a, bb, c, d_ = r.random(4); v = (t*(.35+.5*c)+a) % 1; isik_noktasi(D, 1920*(bb+.03*math.sin(t*3+i)), 1120-1200*v, 1.4+2.6*d_, .75*math.sin(math.pi*v), (.12, .50, 1.))
    F = G if b <= .001 else D if b >= .999 else G*(1-b)+D*b; F = odak(F, 0, -.05, .8, 3.5, .8); return yolbul(F, kam_y, t, 30, .5)
def kare(t, don=None):
    F = yuz_kare(t) if tBU-.20 <= t < tTIR-.27 else akis(t); F = O.ortu(F, .75*(1-float(sg(t, T0-.02, T0+.13))), (.80, .79, .82))      # savrulma atın beyaz böğründen çıkar
    return bitir(F, int(t*30), ken=1.)
