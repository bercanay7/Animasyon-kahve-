"""ALTIN MASAL (F01-F09, G05-G06, M06): lacivert minenin üstünde yalnız altın iplik. Sahneyi kurarken bu açıklama ve masal_ornek.py yeter.
Bütün çağrıların sözlere bağlanmış, çalışan örneği: masal_ornek.py  (BOY=540 python masal_ornek.py cikti.jpg 151.7 153.9 ...; hikâye zamanı)

KULLANIM   from masal import *
  kam = KAM['firtina']              hazır kadraj (x, y, z=1): resim tam karedir. Yakınlaşmak için z'yi büyüt (z=1.8'e kadar keskin), kaydırmak için x, y (birim = 1080p pikseli)
  K = zemin(kam, t)                 lacivert mine (K = kare, ek). Her karede bir kez, en önce. guc= ile karart
  firtina(K, kam, t, ...)           hazır sahne: katmanlarını, paralaksını, rüzgârını kendisi oynatır; t donarsa her şey donar
  F = isikla(K, t, lx, ly, guc=.6, altin=.8, cam=.8)[0]; F = parla(F, .72, 16, .42); kare = bitir(F, int(t*30))      ışık ayarı bu: daha çoğu altını patlatır
ORTAK DEĞER  u 0..1 = ÇİZİLME: altın mürekkep çizgilerin içinde yürür, ucunda kıvılcım. Süreyi sen verirsin: kis((t-t0)/sure). Önerilen: küçük resim .8 sn, dolu resim 1.2-1.6 sn. Çizilirken kare daha pahalı.

HAZIR SAHNELER (kadraj adı: ekrandaki yeri; anahtarlar 0..1)
 F01 odysseus(K,kam,t,u,kahin_,kement,cek,dok)   'odysseus': Odysseus sağda (x 1020-1750), yüzü miğferin gölgesinde; kâhin solda. kement: iplik onun ağzından çıkıp kâhinin boynuna dolanır; cek: kâhin çekilir; dok: hepsi pul pul düşer ("ve…", 1.1 sn)
 F04 firtina(K,kam,t,u,yelken_,kalk,guc,gemi,dalgalar)   'firtina': tam kare, üç gemi, üç dalga katı. yelken_: yelkenler açılır (.5 sn); kalk: dev dalga sağdan kalkıp gemilerin üstüne kıvrılır (.5 sn), 0'a indir, yeniden kaldır
 F05 tapinak(K,kam,t,u,isik)   'tapinak': ortada tapınak, basamakta küçük elçi. isik: kapıdan taşan ışınlar ("sorduk")
     kiz(K,kam,t,u,ruzgar_,gemi)   'kiz': kız ortada (yüzü x 760-1240, y 100-690), sunak solda, örtü ve saç sağa uçar, sağ altta bekleyen küçük filo. u sırası: sunak ve duman, yüz, saç ve örtü, gemiler
 F05-F07 dizi(K,kam,t,u,isik,gergin,geri,kalk,bas)   'nefes': altı adam dizili. isik=x: gökteki yüzsüz güneşten inen demetin durduğu yer (ADAM[ad][0]: A 205, B 505, D 775, G 1115 genç adam, C 1440, E 1712). gergin 1->0: hepsi birden soluk verir; geri: genç adamdan başkası çekilip kararır; kalk: başını kaldırır. bas={'A':(.15,1)} tek tek baş çevirir (ikinci sayı -1: öbür yana bakar)
 F06 kahin(K,kam,t,u,gun,dugum,serit_,kol)   'kahin': kâhin ortada, bize bakar. gun 0..10: güneş on kez geçer, izi yay yay kalır; dugum: ağzındaki düğüm (1->0 çözülür); serit_: ağzından çıkan, arkası bize dönük yazısız şerit; kol: KULLANMAYIN, yeni zayıf (planda da yok; adı şerit söyler)
 F08 ip(K,kam,t,u,ger,kop)   'ip': iki yumruk arasında ip. ger: gerilir, lif lif atar; kop: kopar, uçlar savrulur (.5 sn)
     sazlik(K,kam,t,u,ruzgar_,gemi,git,on,ay)   'saz': genç adam yüzükoyun (x 620-1260, y 545-1020; yüzü görünmez), ay sağ üstte, uzakta gemiler. git: gemiler gider. on=0: öndeki bulanık sazlar kalkar
     yelken(K,kam,t,u,ac,git,dur,dok,ay)   'yelken': ay altında filo. ac: yelkenler açılır; git: ufka çekilir. M06: dur=1 her şey taş kesilir, sonra dok 0->1 (2.5 sn) altınları pul pul dökülür
 F09 ev(K,kam,t,u,toz_ev,toz_cocuk,toz_baba)   'ev': ev, kapıda baba (x 1140-1590), solunda arkası dönük iki çocuk. toz_ev 2.4 sn, toz_cocuk 2 sn, toz_baba 3 sn'ye yayılmalı: babanın tozu u=.45-.72 arasında havada onun yüzünü tutar (x 625-1230, y 40-950), sonra dağılır
 G05 yelken(...) gece filosu; G06 adak(K,kam,t,u,defne,isik)   sehir(K,kam,t,u,yik,tac)   olcu(K,kam,t,u,olc,tasi)   üçünün kadrajı 'olcu': aynı anda yalnız biri çizilir
     yik: şehir çatlayıp düşer (geri toplamak için 1'den 0'a oynat); tac: arkasından taç gibi güneş; olc: cetvel atın boyunu alır, tasi: kapıya gider, sığmayan parça yanıp söner
     cetvel(K, kam, x, y_ust, y_alt, u, en=, esik=)   aynı altın cetvel GERÇEK LEVHADA da çalışır (dünya birimi)

TEK TEK (hazır sahne yetmezse)
 ciz(K, 'm_kiz', kam, u, x=, y=, sc=, rot=, a=, parlak=, derin=, bukum=, akis=(genlik, tekrar, t*hız), ortu=1)   x, y resmin milinin gideceği yer (verilmezse kendi yeri; başka dünyada, levhanın üstünde de olur). ortu=1 arkasını lacivertle örter
 dagit(K, 'm_kiz', kam, u, ruzgar=(420,-160))   altın toza dönüp uçar (1.5-2.5 sn) · kip='pul', dusme=560: pul pul düşer · cizili=.5: yalnız çizilmiş yarısı · bicim=('m_baba_yuz', x, y, sc): toz bir an o resmin biçimini tutar
 iplik: uc(ad) -> (giriş, çıkış) dünya noktası;  iplik(K, yol_ip(uc('m_tapinak')[1], uc('m_kiz')[0], kam), 0, v, 5, t)   bir resimden ötekine giden altın iplik (v 0..1)
 isin(K, kam, kaynak, hedef, r)  ışık demeti · gunler(K, kam, t, gun)  on gün · halat(K, kam, noktalar, kalınlık)  burgulu altın ip · egil / dalgali / ucus  sazı, suyu, kumaşı büken bukum'lar
Resimler parca/m_*.png + .json (+ _ort.png), çizilme sıraları VERI/masal/m_*_t.npy (silinirse çizim yine çalışır ama düz halka gibi yayılır). Yeniden kurmak: masal_yap.py, masal_kisi.py, masal_yer.py + işlev adı."""
from motor import *
MASAL = f'{VERI}/masal/'; SICAK = np.array((.58, .88, 1.), f32)
def _t2(t, a): b = cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); return cv2.resize(t*(a+1e-4), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)/(b+1e-4), b
class Resim:
    """parca/ad.png (BGRA) + json(olcek,x0,y0,mil,giris,cikis) + sıra haritası; çok düzeyli"""
    def __init__(s, ad):
        p = f'{KLASOR}/{ad}'; im = cv2.imread(p+'.png', cv2.IMREAD_UNCHANGED); s.ad, s.j = ad, json.load(open(p+'.json')); j = s.j; s.k, s.x0, s.y0, s.mil = j['olcek'], j['x0'], j['y0'], j['mil']; s.giris, s.cikis = j.get('giris') or s.mil, j.get('cikis') or s.mil; s.h, s.w = im.shape[:2]; s.en, s.boy = s.w/s.k, s.h/s.k; a = im[..., 3].astype(f32)*f32(1/255); f = f'{MASAL}{ad}_t.npy'
        if os.path.exists(f): t = np.load(f).astype(f32)*f32(1/65535)
        else: y, x = np.mgrid[0:s.h, 0:s.w].astype(f32); t = np.hypot(x/s.k+s.x0-s.giris[0], y/s.k+s.y0-s.giris[1]); t /= t.max()
        g = cv2.GaussianBlur(a*255, (0, 0), max(.6, .62*s.k)); q = .0036*s.k; N = np.dstack([np.clip(127.5+cv2.Sobel(g, cv2.CV_32F, 1, 0)*q*255*.8, 0, 255), np.clip(127.5+cv2.Sobel(g, cv2.CV_32F, 0, 1)*q*255*.8, 0, 255)]).astype(np.uint8); R = im.astype(f32); R[..., :3] *= a[..., None]; R = (R+.5).astype(np.uint8); s.d = []; k = s.k
        while True:
            s.d.append((k, R, N, np.clip(t*65535, 0, 65535).astype(np.uint16)))
            if min(R.shape[:2]) < 90: break
            R = cv2.resize(R, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); N = cv2.resize(N, (R.shape[1], R.shape[0]), interpolation=cv2.INTER_AREA); t, a = _t2(t, a); t, a = [q if q.shape == R.shape[:2] else cv2.resize(q, (R.shape[1], R.shape[0])) for q in (t, a)]; k *= .5
    def noktalar(s, n, tohum=0):
        """mürekkebin üstünden rastgele noktalar: x, y (kendi dünya yeri), sıra"""
        if not hasattr(s, '_n') or s._n[0] != (n, tohum): k, R, _, T = s.d[min(1, len(s.d)-1)]; A = R[..., 3]; ys, xs = np.nonzero(A > 110); r = np.random.default_rng(tohum); i = r.choice(len(ys), n, replace=len(ys) < n); s._n = ((n, tohum), (xs[i]+r.random(n))/k+s.x0, (ys[i]+r.random(n))/k+s.y0, T[ys[i], xs[i]].astype(f32)/65535)
        return s._n[1:]
@functools.lru_cache(26)
def resim(ad): return Resim(ad)
def derinkam(kam, derin, merkez):
    """paralaks: derin 1 resmin düzlemi, <1 arkada, >1 önde"""
    if derin == 1: return kam
    X, Y, z = kam; return merkez[0]+(X-merkez[0])*derin, merkez[1]+(Y-merkez[1])*derin, 1/max(.05, 1-derin+derin/z)
def _ornek(p, kam, x, y, sc, rot, sx, sy, bukum, bul=0., sira=True):
    """ekran penceresi + örneklenmiş katmanlar (r önçarpımlı BGRA 0..1, n eğim, t sıra)"""
    X, Y, z = kam; z = z*S; q = z*sc*max(abs(sx), abs(sy)); d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    k, R, N, T = d; m = z*sc/k; cs, sn = math.cos(rot), math.sin(rot); mx, my = (p.mil[0]-p.x0)*k, (p.mil[1]-p.y0)*k; tx, ty = (x-X)*z+W/2, (y-Y)*z+H/2; A = np.array([[m*sx*cs, -m*sy*sn], [m*sx*sn, m*sy*cs]], np.float64); b = np.array((tx, ty))-A @ (mx, my); h, w = R.shape[:2]; C = A @ np.array([[0, w, 0, w], [0, 0, h, h]], np.float64)+b[:, None]; pay = int(4+3*bul*S)+(0 if bukum is None else int(bukum.pay*z)); x0, y0 = max(0, int(C[0].min())-pay), max(0, int(C[1].min())-pay); x1, y1 = min(W, int(C[0].max())+pay+1), min(H, int(C[1].max())+pay+1)
    if x1-x0 < 2 or y1-y0 < 2: return None
    sz = (x1-x0, y1-y0); M = np.hstack([A, (b-(x0, y0))[:, None]]); ip = cv2.INTER_CUBIC if m > 1.25 else cv2.INTER_LINEAR
    if bukum is None: r = cv2.warpAffine(R, M, sz, flags=ip); n = cv2.warpAffine(N, M, sz, flags=cv2.INTER_LINEAR, borderValue=(127, 127)); t = cv2.warpAffine(T, M, sz, flags=cv2.INTER_LINEAR, borderValue=65535) if sira else None
    else:
        gw, gh = max(6, sz[0]//36), max(6, sz[1]//30); gx, gy = np.meshgrid(np.linspace(x0, x1, gw, dtype=f32), np.linspace(y0, y1, gh, dtype=f32)); wx, wy = (gx-W/2)/z+X, (gy-H/2)/z+Y; dx, dy = bukum(wx, wy); I = np.linalg.inv(A); ax, ay = gx-dx*z-b[0], gy-dy*z-b[1]; mp = np.dstack([I[0, 0]*ax+I[0, 1]*ay, I[1, 0]*ax+I[1, 1]*ay]).astype(f32); g = np.array([[(gw-1)/sz[0], 0, 0], [0, (gh-1)/sz[1], 0]], np.float64); mp = cv2.warpAffine(mp, g, sz, flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); r = cv2.remap(R, mp, None, ip); n = cv2.remap(N, mp, None, cv2.INTER_LINEAR, borderValue=(127, 127)); t = cv2.remap(T, mp, None, cv2.INTER_LINEAR, borderValue=65535) if sira else None
    if bul > 0: r = cv2.GaussianBlur(r, (0, 0), bul*S); n = cv2.GaussianBlur(n, (0, 0), bul*S)
    return (slice(y0, y1), slice(x0, x1)), r, n, t, (A, b, k)
class Bukum:
    """katmanı büken dalga: f(x,y dünya) -> (dx,dy) birim; pay: en büyük kayma"""
    def __init__(s, f, pay=60): s.f, s.pay = f, pay
    def __call__(s, x, y): return s.f(x, y)
def egil(t, taban, boy, guc=30., ruzgar=.5, faz=0., bol=420., us=1.7):
    """saz gibi: taban sabit, uç eğilir; rüzgâr soldan sağa dolaşır"""
    f = lambda x, y: ((lambda h: (h*guc*(ruzgar+.55*np.sin(x*2*np.pi/bol-t*1.5+faz)+.28*np.sin(x*2*np.pi/bol*2.3-t*2.7+faz*2)), h*h*guc*.10))(np.clip((taban-y)/boy, 0, 1.3)**us)); return Bukum(f, abs(guc)*2.2+4)
def dalgali(t, g=6., boy=330., hiz=1., faz=0., gy=None):
    """su gibi: çizgiler ilerleyen dalgayla yükselip alçalır"""
    f = lambda x, y: (g*.7*np.cos(x*2*np.pi/boy-t*1.7*hiz+faz+y*.004), (g if gy is None else gy)*(np.sin(x*2*np.pi/boy-t*1.7*hiz+faz)+.4*np.sin(x*2*np.pi/boy*2.1-t*2.6*hiz+faz*3+y*.006))); return Bukum(f, g*2.2+(gy or 0)*1.6+4)
def ucus(t, x0, x1, g=16., boy=420., hiz=1., us=1.4, yon=1):
    """rüzgârda saç ve örtü: x0'da sabit, x1'e doğru çırpınır"""
    f = lambda x, y: ((lambda h: (h*g*.35*np.cos(x*2*np.pi/boy*.8-t*2.6*hiz), h*g*(np.sin(x*2*np.pi/boy-yon*t*3.1*hiz+y*.004)+.45*np.sin(x*2*np.pi/boy*2.2-yon*t*4.9*hiz+y*.009))))(np.clip((x-x0)/(x1-x0), 0, 1.4)**us)); return Bukum(f, g*2.4+4)
def ciz(K, ad, kam, u=1., x=None, y=None, sc=1., a=1., rot=0., sx=1., sy=1., derin=1., merkez=None, bukum=None, genis=.045, kivilcim=1., parlak=1., akis=None, bul=0., maske=None, ton=None, ortu=0., fark=0.):
    """u: 0..1 çizilme. genis: cephenin yumuşaklığı. akis=(genlik, tekrar, faz): çizginin içinde yürüyen ışık (su, rüzgâr). ortu: arkasını lacivertle örtme oranı (0..1, json'daki ort maskesi). maske: ekran boyunda 0..1"""
    if a <= 0 or u <= 0: return K
    p = resim(ad); x = p.mil[0] if x is None else x; y = p.mil[1] if y is None else y; kam = derinkam(kam, derin, merkez or KAM.get(ad, (*p.mil, 1))[:2]); F, E = K
    if ortu > 0: ort_(K, p, kam, x, y, sc, rot, sx, sy, bukum, min(1, u*1.6)*ortu*a, maske)
    o = _ornek(p, kam, x, y, sc, rot, sx, sy, bukum, bul, u < 1 or bool(akis))
    if o is None: return K
    sl, r, n, t, (A, b, k) = o; al = r[..., 3].astype(f32)*f32(1/255); g = None; t = t.astype(f32)*f32(1/65535) if (u < 1 or akis) else None
    if u < 1: U = u*(1+genis*1.4); q = (U-t)*f32(1/genis); v = np.clip(q, 0, 1); v = v*v*(3-2*v); g = np.clip(1-np.abs(q-.75)*.8, 0, 1)*al; al = al*v
    al = al*f32(a) if a != 1 else al
    if maske is not None: al = al*maske[sl]; g = None if g is None else g*maske[sl]
    c = r[..., :3].astype(f32); c *= (al/np.maximum(r[..., 3], 1))[..., None]; m = parlak
    if akis: m = m*(1+akis[0]*np.sin(2*np.pi*(t*akis[1]-akis[2])))
    if ton is not None: c = c*np.asarray(ton, f32)
    if np.ndim(m) or m != 1: c = c*(m[..., None] if np.ndim(m) else m)
    f, e, w = F[sl], E[sl], 1-al; f *= w[..., None]; f += c; e[..., 0] = e[..., 0]*w+c[..., 2]*.92; e[..., 1:] = e[..., 1:]*w[..., None]+n.astype(f32)*(al*f32(1/255))[..., None]
    if g is not None: f += (g*(.95*a))[..., None]*SICAK
    if u < 1 and kivilcim > 0 and bukum is None: kivilcimlar(K, p, u, A, b, k, kivilcim*a)
    return K
def katman(K, ad, kam, **k): return ciz(K, ad, kam, k.pop('u', 1.), **k)
def ort_(K, p, kam, x, y, sc, rot, sx, sy, bukum, g, maske=None):
    """biçimin arkasını lacivertle kapatır (parca/ad_ort.png: tek kanal, yarım boy)"""
    if not hasattr(p, 'ort'): f = f'{KLASOR}/{p.ad}_ort.png'; p.ort = cv2.imread(f, 0) if os.path.exists(f) else None
    if p.ort is None: return
    X, Y, z = kam; z = z*S; k = p.ort.shape[1]/p.en; m = z*sc/k; cs, sn = math.cos(rot), math.sin(rot); A = np.array([[m*sx*cs, -m*sy*sn], [m*sx*sn, m*sy*cs]], np.float64); b = np.array(((x-X)*z+W/2, (y-Y)*z+H/2))-A @ ((p.mil[0]-p.x0)*k, (p.mil[1]-p.y0)*k); C = A @ np.array([[0, p.ort.shape[1]]*2, [0, 0, p.ort.shape[0], p.ort.shape[0]]], np.float64)+b[:, None]; x0, y0, x1, y1 = max(0, int(C[0].min())-2), max(0, int(C[1].min())-2), min(W, int(C[0].max())+3), min(H, int(C[1].max())+3)
    if x1-x0 < 2 or y1-y0 < 2: return
    q = cv2.warpAffine(p.ort, np.hstack([A, (b-(x0, y0))[:, None]]), (x1-x0, y1-y0), flags=cv2.INTER_AREA if m < .6 else cv2.INTER_LINEAR).astype(f32)*f32(g/255); q = q if maske is None else q*maske[y0:y1, x0:x1]; F, E = K; f = F[y0:y1, x0:x1]; f *= (1-q)[..., None]; f += q[..., None]*zemin_renk(K)[y0:y1, x0:x1]; E[y0:y1, x0:x1, 0] *= 1-q
def zemin_renk(K): return _Z.get('son', np.zeros((H, W, 3), f32)+np.array(LACI, f32))
def sac(buf, x, y, w):
    """noktaları iki doğrusal ağırlıkla serper (ekran pikseli)"""
    i = (x >= 0) & (y >= 0) & (x < W-1.01) & (y < H-1.01)
    if not i.any(): return buf
    x, y, w = x[i], y[i], w[i]; xi, yi = x.astype(np.int32), y.astype(np.int32); fx, fy = x-xi, y-yi; j = yi*W+xi; buf += np.bincount(np.concatenate([j, j+1, j+W, j+W+1]), np.concatenate([w*(1-fx)*(1-fy), w*fx*(1-fy), w*(1-fx)*fy, w*fx*fy]), W*H).astype(f32).reshape(H, W); return buf
def kivilcimlar(K, p, u, A, b, k, g=1., n=5200, son=.030):
    """çizim cephesindeki ince kıvılcımlar"""
    xs, ys, ts = p.noktalar(n); d = u*1.03-ts; i = np.nonzero((d > 0) & (d < son))[0]
    if len(i) == 0: return
    f = np.random.default_rng(7).random((n, 3)).astype(f32)[i]; s = (d[i]/son).astype(f32); C = A @ np.array([(xs[i]-p.x0)*k, (ys[i]-p.y0)*k])+np.array(b)[:, None]; ux, uy = (C[0]+(f[:, 0]-.5)*46*S*s).astype(f32), (C[1]+(f[:, 1]-.75)*52*S*s).astype(f32); m = int(16*S)+2; x0, x1, y0, y1 = max(0, int(ux.min())-m), min(W, int(ux.max())+m), max(0, int(uy.min())-m), min(H, int(uy.max())+m)
    if x1-x0 < 3 or y1-y0 < 3: return
    B = sac(np.zeros((H, W), f32), ux, uy, (1-s)*(.5+1.6*f[:, 2]**3)*2.6*S*S)[y0:y1, x0:x1]; K[0][y0:y1, x0:x1] += ((cv2.GaussianBlur(B, (0, 0), 1.0*max(.6, S))*2.3+cv2.GaussianBlur(B, (0, 0), 4.5*S)*5)*g)[..., None]*SICAK
# ---------- zemin
LACI = (.155, .060, .036); _Z = {}
@functools.lru_cache(1)
def _doku():
    """dikişsiz bulut dokusu (3 ölçek) ve yıldız tozu"""
    r = np.random.default_rng(21); n = 1024; o = []; f = np.hypot(np.fft.fftfreq(n)[:, None], np.fft.rfftfreq(n)[None])
    for s in (70, 22, 7): q = np.fft.irfft2(np.fft.rfft2(r.normal(size=(n, n)))*np.exp(-2*(np.pi*f*s)**2), (n, n)); o.append((q/np.abs(q).max()).astype(f32))
    return np.dstack(o), r.uniform(0, 1, (2600, 6)).astype(f32)
def zemin(kam, t, guc=1., yildiz=1., bulut=1.):
    """lacivert mine. Kamera gezdikçe katmanları ayrı kayar; bulut ağır ağır döner, yıldız tozu kırpışır"""
    q, y = _doku(); X, Y, z = kam; zs = z*S; h, w = H//4, W//4; o = np.zeros((h, w, 3), f32)
    def al(p, ol, dx, dy, zz): m = ol/(zz*4); return cv2.warpAffine(q, np.array([[m, 0, (X*p+dx)*ol*S-w/2*m], [0, m, (Y*p+dy)*ol*S-h/2*m]], np.float64), (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_WRAP)
    z1, z2 = z**.35, z**.6; A = al(.22, .50, t*9, t*3.1, z1); B = al(.42, .85, -t*13, t*5, z2); n1 = A[..., 0]*.75+B[..., 1]*.45; n2 = B[..., 1]*.7+A[..., 2]*.35; u_, v_ = cv2.resize(uu, (w, h)), cv2.resize(vv, (w, h)); r = np.exp(-(u_**2*.9+(v_+.10)**2*1.1)); base = np.array(LACI, f32); c = base*(.46+.78*r+.62*bulut*n1)[..., None]+np.array((.085, .030, .040), f32)*(np.clip(n1*1.4+n2*.8+.1, 0, 1)**2*bulut)[..., None]+np.array((.020, .030, .002), f32)*np.clip(n2, 0, 1)[..., None]*bulut; F = cv2.resize(np.clip(c, 0, None), (W, H), interpolation=cv2.INTER_CUBIC)*guc; E = np.zeros((H, W, 3), f32); g = cv2.resize(n2, (W, H), interpolation=cv2.INTER_LINEAR); E[..., 1] = .5+.05*g; E[..., 2] = .5-.05*g; _Z['son'] = F.copy()
    if yildiz > 0:
        B = np.zeros((H, W), f32); T = np.array((2700., 1600.)); i = np.arange(len(y)); kat = i % 3; p = np.array((.30, .55, .85), f32)[kat]; zz = np.array([z**.4, z**.65, z**.9], f32)[kat]*S; sxx = ((y[:, 0]*T[0]-X*p+T[0]/2) % T[0]-T[0]/2)*zz+W/2; syy = ((y[:, 1]*T[1]-Y*p+T[1]/2) % T[1]-T[1]/2)*zz+H/2; b = y[:, 2]**5*1.6+.10; k = .62+.38*np.sin(t*(.6+2.2*y[:, 3])+y[:, 4]*6.28); w_ = b*k*yildiz*S*S*1.5; sac(B, sxx.astype(f32), syy.astype(f32), w_.astype(f32)); G = cv2.GaussianBlur(B, (0, 0), .75*max(.8, S))*1.5; j = np.nonzero(y[:, 2] > .972)[0]; F += G[..., None]*np.array((.62, .82, .95), f32); E[..., 0] += np.clip(G*.6, 0, .5)
        for q_ in j: isik_noktasi(F, sxx[q_]/S, syy[q_]/S, 2.6+3*y[q_, 5], .55*k[q_]*yildiz, (.66, .86, 1.))
    return F, E
# ---------- dağılma
def _dagit_hazir(p, tane, hucre, tohum, yon):
    key = ('d', tane, hucre, tohum, tuple(yon)); 
    if getattr(p, '_dk', None) == key: return p._dv
    r = np.random.default_rng(tohum); k, R, _, T = p.d[0]; A = R[..., 3]; ys, xs = np.nonzero(A > 90); i = r.choice(len(ys), tane, replace=len(ys) < tane); xs, ys = xs[i], ys[i]; ts = T[ys, xs].astype(f32)/65535; n = np.hypot(*yon) or 1; pr = lambda x, y: (x/p.w*yon[0]+y/p.h*yon[1])/n
    if hucre:                                        # pul: her hücre bir parça
        c = hucre*k; gw, gh = int(p.w/c)+2, int(p.h/c)+2; sx, sy = (np.arange(gw)+.5)[None]*c+r.uniform(-.38, .38, (gh, gw))*c, (np.arange(gh)+.5)[:, None]*c+r.uniform(-.38, .38, (gh, gw))*c
        def bul(x, y):
            a, b = (x/c).astype(int), (y/c).astype(int); best = np.full(x.shape, 1e12, f32); id_ = np.zeros(x.shape, np.int32)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1): u, v = np.clip(a+dx, 0, gw-1), np.clip(b+dy, 0, gh-1); d = (sx[v, u]-x)**2+(sy[v, u]-y)**2; m = d < best; best[m] = d[m]; id_[m] = (v*gw+u)[m]
            return id_
        q = 4; yy_, xx_ = np.mgrid[0:p.h:q, 0:p.w:q].astype(f32); L = bul(xx_, yy_); o = pr(sx.ravel(), sy.ravel()); o = (o-o.min())/(np.ptp(o)+1e-6); D = np.clip(.52*(1-o)+.48*r.random(len(o)), 0, 1); harita = D[L].astype(f32); id_ = bul(xs.astype(f32), ys.astype(f32)); v = dict(D=D[id_], id=id_, mx=sx.ravel()[id_]/k+p.x0, my=sy.ravel()[id_]/k+p.y0, rn=r.random((gw*gh, 5)).astype(f32)[id_])
    else:
        q = 4; h, w = p.h//q+1, p.w//q+1; g = cv2.resize(cv2.GaussianBlur(r.normal(size=(h//26+4, w//26+4)).astype(f32), (0, 0), .8), (w, h), interpolation=cv2.INTER_CUBIC)+.55*cv2.resize(r.normal(size=(h//5+2, w//5+2)).astype(f32), (w, h), interpolation=cv2.INTER_LINEAR); g = (g-g.min())/np.ptp(g); yy_, xx_ = np.mgrid[0:h, 0:w].astype(f32); o = pr(xx_*q, yy_*q); o = (o-o.min())/(np.ptp(o)+1e-6); harita = np.clip(.60*(1-o)+.62*(g-.18), 0, 1).astype(f32); D = harita[np.clip(ys//q, 0, h-1), np.clip(xs//q, 0, w-1)]; v = dict(D=D, rn=r.random((tane, 5)).astype(f32))
    v.update(x=(xs+r.random(tane))/k+p.x0, y=(ys+r.random(tane))/k+p.y0, t=ts, harita=harita); p._dk, p._dv = key, v; return v
def dagit(K, ad, kam, u, ruzgar=(420, -160), x=None, y=None, sc=1., a=1., rot=0., derin=1., merkez=None, kip='toz', tane=None, omur=.42, cizili=1., dusme=0., hucre=None, burgu=1., parlak=1., tohum=5, ortu=0., bicim=None, **kw):
    """u 0..1. kip 'toz': rüzgârla altın toza dönüşür. kip 'pul': küçük pullar halinde kopup düşer (ruzgar yatay sürüklenme, dusme aşağı ivme birim). cizili: resmin ne kadarı çizilmişti (yarım kalan resim düşerken).
    bicim=(ad2, x, y, sc): toz havada bir an ad2 resminin biçimini tutar (u .45-.72), sonra savrulur"""
    if u >= 1 or a <= 0: return K
    p = resim(ad); x = p.mil[0] if x is None else x; y = p.mil[1] if y is None else y; pul = kip == 'pul'; tane = tane or (52000 if pul else 42000 if bicim else 15000); v = _dagit_hazir(p, tane, (hucre or 34) if pul else None, tohum, ruzgar if not pul else (ruzgar[0] or 1, -abs(ruzgar[0])*.6-1)); kam2 = derinkam(kam, derin, merkez or KAM.get(ad, (*p.mil, 1))[:2]); U = u*(1+omur) if not bicim else u/.42; F, E = K
    if bicim and .30 < u < .90: ciz(K, bicim[0], kam2, 1., bicim[1], bicim[2], sc=bicim[3], a=float(a*.42*sg(u, .32, .52)*(1-sg(u, .66, .84))), merkez=kam2[:2], akis=(.5, 7, u*3))      # tozun içinde yüzün çizgisi
    if ortu > 0: ort_(K, p, kam2, x, y, sc, rot, 1, 1, None, ortu*a*(1-u))
    o = _ornek(p, kam2, x, y, sc, rot, 1., 1., None)
    if o is not None:
        sl, r, n, t, (A, b, k) = o; M = np.hstack([A*(4*k/p.k), (b-(sl[1].start, sl[0].start))[:, None]]); h = cv2.warpAffine(v['harita'], M, (r.shape[1], r.shape[0]), flags=cv2.INTER_NEAREST if pul else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); al = r[..., 3].astype(f32)*f32(1/255); m = np.clip((h-U)/(.004 if pul else .05), 0, 1); kor = np.clip(1-np.abs(h-U-.01)/.035, 0, 1)*al if not pul else None
        if cizili < 1: c = np.clip((cizili*1.063-t.astype(f32)*f32(1/65535))/.045, 0, 1); m = m*c; kor = None if kor is None else kor*c
        al = al*m*a; c = r[..., :3].astype(f32)*(al/np.maximum(r[..., 3], 1))[..., None]*parlak; f, e, w = F[sl], E[sl], 1-al; f *= w[..., None]; f += c; e[..., 0] = e[..., 0]*w+c[..., 2]*.92; e[..., 1:] = e[..., 1:]*w[..., None]+n.astype(f32)*(al*f32(1/255))[..., None]
        if kor is not None: f += (kor*.7*a)[..., None]*SICAK
    g = (U-v['D'])/omur if not bicim else (u-v['D']*.42)/(1-v['D']*.42); i = np.nonzero((g > 0) & (g < 1) & (v['t'] < cizili))[0]
    if len(i):
        g = g[i].astype(f32); px, py = v['x'][i], v['y'][i]; rn = v['rn'][i]; T = g**1.25
        if pul:
            mx, my = v['mx'][i], v['my'][i]; th = (rn[:, 0]-.5)*7*g; ta = np.cos(g*(5+9*rn[:, 1])); cx, cy = px-mx, (py-my)*ta; c_, s_ = np.cos(th), np.sin(th); D = dusme or 560.; px = mx+cx*c_-cy*s_+ruzgar[0]*T*(.4+rn[:, 2])+22*np.sin(g*9+rn[:, 3]*6.3)*g; py = my+cx*s_+cy*c_+D*g*g*(.55+.9*rn[:, 4])+ruzgar[1]*T; w = (1-g**3)*(.55+.75*np.abs(ta))*1.15*(.85+1.3*(np.abs(ta) > .965)); agir = 1.
        else: f1, f2 = px*.0052+rn[:, 3]*1.2, py*.0061+rn[:, 4]*1.2; px = px+ruzgar[0]*T*(.35+1.1*rn[:, 0])+burgu*62*g*np.sin(f2*2+g*4.2+rn[:, 1]*2); py = py+ruzgar[1]*T*(.35+1.1*rn[:, 2])+burgu*50*g*np.cos(f1*2.3+g*3.7+rn[:, 1]*3)+dusme*g*g; w = (1-g)**1.15*(.35+2.6*rn[:, 1]**4)*(.55+.45*np.sin(g*40*rn[:, 0]+rn[:, 2]*6))*1.9
        if bicim:                                    # tozun tuttuğu yüz
            q = resim(bicim[0]); hx, hy = _hedef(q, tane); b = sg(u+(rn[:, 1]-.5)*.10, .20, .50)*(1-sg(u+(rn[:, 2]-.5)*.12, .72, 1.02)); hx = (hx[i]-q.mil[0])*bicim[3]+bicim[1]; hy = (hy[i]-q.mil[1])*bicim[3]+bicim[2]; sal = 2.2+26*sg(u, .66, 1.); hx = hx+sal*np.sin(u*11+rn[:, 3]*6.3)+(ruzgar[0]*.55*sg(u, .70, 1.)); hy = hy+sal*np.cos(u*9+rn[:, 4]*6.3)+ruzgar[1]*.4*sg(u, .70, 1.); px, py = px*(1-b)+hx*b, py*(1-b)+hy*b; w = w*(1-b)+b*(.34+.60*rn[:, 1]**2)*(1-sg(u, .80, 1.)); w = w.astype(f32)
        X, Y, z = kam2; z = z*S*sc; c_, s_ = math.cos(rot), math.sin(rot); dx, dy = px-p.mil[0], py-p.mil[1]; ex, ey = (x-X)*kam2[2]*S+W/2+(dx*c_-dy*s_)*z, (y-Y)*kam2[2]*S+H/2+(dx*s_+dy*c_)*z; B = np.zeros((H, W), f32); ol = (z/S)**2; sac(B, ex.astype(f32), ey.astype(f32), (w*a).astype(f32)*(1.35*S*S*(ol*_alan(p)/tane if pul else 1)))
        if pul: B = np.minimum(B, 1.4); F += B[..., None]*np.array(ALTIN, f32)*1.05*parlak; E[..., 0] += np.clip(B, 0, 1)*.5
        else: G = cv2.GaussianBlur(B, (0, 0), .8*max(.7, S))*1.7+cv2.resize(cv2.GaussianBlur(cv2.resize(B, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 1.6*S), (W, H), interpolation=cv2.INTER_LINEAR)*1.6; F += G[..., None]*np.array((.42, .80, 1.), f32)*parlak
    return K
def _hedef(q, n):
    """resmin mürekkebinden n nokta; soldan sağa sıralı ki toz karışmadan otursun"""
    if getattr(q, '_hd', (0,))[0] != n: k, R = q.d[0][:2]; ys, xs = np.nonzero(R[..., 3] > 120); r = np.random.default_rng(3); yo = cv2.GaussianBlur(R[..., 3].astype(f32)/255, (0, 0), 7*k)[ys, xs]; w = 1/(yo+.06)**.45; i = r.choice(len(ys), n, replace=len(ys) < n, p=w/w.sum()); q._hd = (n, xs[i]/k+q.x0, ys[i]/k+q.y0)
    return q._hd[1:]
def _alan(p):
    if not hasattr(p, '_al'): p._al = float((p.d[0][1][..., 3] > 90).sum())/p.k**2
    return p._al
KAM = {}                                             # önerilen kamera: (x, y, z) masal dünyası
for _a, _x, _y in (('odysseus', 0, 0), ('firtina', 2900, 0), ('tapinak', 5900, -200), ('kiz', 8800, 0), ('kahin', 11700, 0), ('nefes', 14600, 0), ('ip', 17500, 0), ('saz', 20400, 0), ('ev', 23300, 0), ('yelken', 26400, 0), ('olcu', 29500, 0)): KAM[_a] = (_x+960, _y+540, 1.)
KAM.update({'m_'+k: v for k, v in list(KAM.items())}); KAM.update({'m_'+a: KAM[b] for b, L in dict(saz=('saz_arka', 'saz_orta', 'saz_on', 'saz_genc', 'ay'), ev=('ev_baba', 'ev_cocuk_1', 'ev_cocuk_2', 'baba_yuz'), ip=('ip_sol', 'ip_sag'), olcu=('at', 'kapi', 'sehir', 'defne'), yelken=('yelken_deniz',)).items() for a in L})
KAM.update({'m_adam_'+a+b: KAM['nefes'] for a in 'ABCDEG' for b in ('', '_bas')}); KAM.update({'m_kahin'+a: KAM['kahin'] for a in ('_dugum', '_serit', '_kol')})
KAM.update(m_kiz_gemi=KAM['kiz'], m_kiz_duman=KAM['kiz'], m_kiz_ortu=KAM['kiz'], m_kiz_sac=KAM['kiz'], m_tapinak_isik=KAM['tapinak'], m_firtina_dev=KAM['firtina'], m_firtina_orta=KAM['firtina'], m_firtina_on=KAM['firtina'], m_gemi_1=KAM['firtina'], m_gemi_2=KAM['firtina'], m_gemi_3=KAM['firtina'])
def uc(ad): p = resim(ad); return tuple(p.giris), tuple(p.cikis)
def yol_ip(a, b, kam, egri_=.22):
    """a ve b dünya noktaları; motor.iplik için ekran noktaları (1080p birimi), hafif salınan yay"""
    A, B = np.array(a, float), np.array(b, float); d = B-A; n = np.array([-d[1], d[0]])*egri_; X, Y, z = kam; return [((p[0]-X)*z+960, (p[1]-Y)*z+540) for p in (A, A+d*.22+n*.8, A+d*.5+n*.15, A+d*.78-n*.6, B)]
# ---------- hazır sahneler
def kiz(K, kam, t, u=1., ruzgar_=1., gemi=1.):
    """F05: sunağın önünde kız. u: çizilme (önce sunak ve duman, sonra yüz, sonra örtü); ruzgar_: örtü ve saçın çırpınması"""
    m = KAM['kiz'][:2]; us = lambda a, b: kis((u-a)/(b-a)); C = lambda ad, uu_, **k: ciz(K, ad, kam, uu_, merkez=m, **k); g = ruzgar_; o, s, d = resim('m_kiz_ortu'), resim('m_kiz_sac'), resim('m_kiz_duman'); ne = 2.2*math.sin(t*.9)
    if gemi > 0: q = resim('m_kiz_gemi'); C('m_kiz_gemi', us(.80, 1.), derin=.80, x=q.mil[0]+3*math.sin(t*.5), y=q.mil[1]+2.5*math.sin(t*.8), a=gemi, bukum=dalgali(t, 1.6, 210, .8), parlak=.82)
    C('m_kiz_duman', us(.0, .6), derin=.94, bukum=Bukum(lambda x, y: ((lambda h: (h*(15*np.sin(y*.013+t*1.5)+8*np.sin(y*.029+t*2.3)+10*h*g), h*4*np.sin(x*.016-t*1.3)))(np.clip((d.mil[1]-y)/330, 0, 1.8))), 70), akis=(.35, 3, t*.5), parlak=.92)
    C('m_kiz_ortu', us(.74, 1.), derin=.97, y=o.mil[1]+ne*.6, bukum=ucus(t, o.mil[0]-40, o.mil[0]+760, 34*g, 560, .8, 1.3), akis=(.20, 3, t*.5))
    C('m_kiz_sac', us(.68, .97), derin=1., y=s.mil[1]+ne*.6, bukum=ucus(t, s.mil[0], s.mil[0]+640, 30*g, 420, 1.05, 1.3))
    q = resim('m_kiz'); C('m_kiz', us(.05, .80), sy=1+.0022*math.sin(t*.9), ortu=1); return K
def isin(K, kam, kaynak, hedef, r=150., guc=1., t=0., r0=40.):
    """gökten inen ışık demeti: kaynak ve hedef dünya noktası, r: hedefteki yarı genişlik. Vurduğu yerde yassı bir aydınlık bırakır"""
    if guc <= 0: return K
    X, Y, z = kam; q = 3; h, w = H//q, W//q; f = lambda p: (((p[0]-X)*z*S+W/2)/q, ((p[1]-Y)*z*S+H/2)/q); (a, b), (c, d) = f(kaynak), f(hedef); L = math.hypot(c-a, d-b); dx, dy = (c-a)/L, (d-b)/L; yy_, xx_ = np.mgrid[0:h, 0:w].astype(f32); u_, v_ = (xx_-a)*dx+(yy_-b)*dy, -(xx_-a)*dy+(yy_-b)*dx; p = u_/L; k = z*S/q; g = np.maximum(r0*k+(r-r0)*k*p, 1.); n = v_/g; tel = .80+.13*np.sin(n*9+t*.7)+.10*np.sin(n*21-t*1.1+2)+.05*np.sin(n*47+t*.4); m = np.exp(-(n*n)**1.8)*tel*np.clip(p*4+.2, 0, 1)*np.clip((1.012-p)*22, 0, 1)*(.72+.28*p); e = np.exp(-(((xx_-c)/(r*k*1.12))**2+((yy_-d)/(r*k*.17))**2)**1.4)
    K[0][:] += cv2.resize((m*.30+e*.34)*guc, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]*np.array((.36, .74, 1.), f32); return K
ADAM = dict(A=(205, 985), B=(505, 990), D=(775, 985), G=(1115, 1000), C=(1440, 985), E=(1712, 985))      # dizideki yerleri (ekran x, ayak y); G: genç adam
def adam(K, ad, kam, t, u=1., gergin=1., geri=0., bas=0., don_=1., parlak=1., a=1., dx=0., egil_=0., bul=0.):
    """dizideki tek adam. gergin 1: dik, nefesini tutmuş; 0: omuz düşmüş, soluk vermiş. geri 0..1: bir adım geri. bas: başın dönmesi (radyan, + öne eğilir); don_: -1 başı öbür yana bakar (A, B, C, G)"""
    p = resim('m_adam_'+ad); f = ord(ad)*1.3; ayna = ad in 'BGCE'; n = math.sin(t*(1.7+.2*math.sin(f))+f)*(.0012+.0045*(1-gergin)); sy = 1+.012*gergin-.030*(1-gergin)+n; rot = (.010*math.sin(t*.55+f)+egil_)*(1 if not ayna else -1); d = 1-.085*geri; X, Y = p.mil[0]+dx, p.mil[1]-30*geri; k = dict(merkez=KAM['nefes'][:2], parlak=parlak*(1-.45*geri), a=a*(1-.35*geri), ortu=1, bul=bul); c, s = math.cos(rot), math.sin(rot); ciz(K, 'm_adam_'+ad, kam, u, X, Y, sc=d, rot=rot, sy=sy, **k)
    if ad in 'ABCG': b = resim(f'm_adam_{ad}_bas'); vx, vy = (b.mil[0]-p.mil[0])*d, (b.mil[1]-p.mil[1])*d*sy; r = rot+(-1 if ayna else 1)*(bas+.05*(1-gergin))+.012*math.sin(t*.8+f*2); ciz(K, f'm_adam_{ad}_bas', kam, kis((u-.72)/.28), X+vx*c-vy*s, Y+vx*s+vy*c, sc=d, rot=r, sx=don_ if abs(don_) > .3 else math.copysign(.3, don_ or 1), **k)
    return K
def dizi(K, kam, t, u=1., isik=None, gergin=1., geri=0., kalk=0., tek='G', bas=None, gunes=1., guc=1., los=.42):
    """F05 sonu-F07: dizili adamlar. u: çizilme (soldan sağa). isik: demetin durduğu yer (ADAM x'i ya da ara değer; None: ışık yok). gergin 1->0: hepsi birden soluk verir. geri 0->1: tek'ten başkası bir adım çekilir. kalk 0->1: genç adam başını kaldırır. bas: {'A': (dönme, don_)}"""
    X0, Y0, _ = KAM['nefes']; X0 -= 960; Y0 -= 540; bas = bas or {}; gx, gy = X0+960, Y0+14
    if gunes > 0: ciz(K, 'm_gunes', kam, kis(u*2.2), gx, gy, sc=.62, rot=t*.045, derin=.9, merkez=KAM['nefes'][:2], parlak=.62+.45*(isik is not None)*guc, a=gunes, akis=(.18, 2, t*.5), ortu=1)
    if isik is not None: isin(K, kam, (gx, gy), (X0+isik, Y0+1000), 165, guc*.55, t)
    for i, ad in enumerate(('E', 'C', 'A', 'B', 'D', 'G')):
        x = ADAM[ad][0]; ic = 0. if isik is None else math.exp(-((x-isik)/165)**4)*guc; b, dn = bas.get(ad, (0., 1.)); tk = ad == tek; o = ('A', 'B', 'D', 'G', 'C', 'E').index(ad)/6
        adam(K, ad, kam, t, kis((u-o*.62)/.38), 1. if tk else gergin, 0. if tk else geri, b+(-.34*kalk+.10*(1-kalk) if tk else 0.), dn, los+(1.12-los)*ic if isik is not None else .85)
    if isik is not None: isin(K, kam, (gx, gy), (X0+isik, Y0+1000), 165, guc*.45, t+9)
    return K
def gunler(K, kam, t, gun, merkez_=(960, 985), rx=800., ry=815., ad='kahin', sc=.40, n=10, a=1.):
    """F06 "on gün": gun 0..10. Güneş her günde soldan doğar, tepeden geçer, sağda batar; geçtiği yol ince bir yay olarak kalır. Dönüş: günün ışığı 0..1"""
    X0, Y0, _ = KAM[ad]; X0 += merkez_[0]-960; Y0 += merkez_[1]-540; X, Y, z = kam; F, E = K; g = kis(gun, 0, n-1e-6); i0 = int(g); f = g-i0; ek = lambda x, y: ((x-X)*z*S+W/2, (y-Y)*z*S+H/2)
    for i in range(i0+1):
        R = 1+.021*(i-n/2); s = np.linspace(0, 1 if i < i0 else f, 90 if i < i0 else max(3, int(90*f))); th = math.pi*(1.04-1.08*s); P = np.stack(ek(X0+rx*R*np.cos(th), Y0-ry*R*np.sin(th)), 1); cizgi(F, P, (1.7 if i < i0 else 2.6)*z*S, ALTIN, a*(.30+.32*(i == i0)+.10*(i/n)), E=E, uc=(.2, 1))
    th = math.pi*(1.04-1.08*f); R = 1+.021*(i0-n/2); y = math.sin(th); g_ = float(sg(y, -.02, .34)); ciz(K, 'm_gunes', kam, 1., X0+rx*R*math.cos(th), Y0-ry*R*y, sc=sc, rot=t*.4, a=a*float(sg(y, -.10, .12)), parlak=1.05, ortu=1); isik_noktasi(F, *(v/S for v in ek(X0+rx*R*math.cos(th), Y0-ry*R*y)), 120*z, .16*a*g_, (.40, .76, 1.)); return g_
def kahin(K, kam, t, u=1., gun=None, dugum=1., serit_=0., isik=1., bas=0., sc=.80, dx=0., kol=0.):
    """F06. u: çizilme. gun 0..10: on gün arkasından geçer (gunler). dugum 0..1: ağzındaki düğümün çizilmesi; çözülürken 1'den 0'a indir. serit_ 0..1: ağzından çıkan, arkası bize dönük yazısız şerit. kol 0..1: eli kalkıp bize doğru uzanır (büyüyerek)"""
    m = KAM['kahin'][:2]; p = resim('m_kahin'); g = 1. if gun is None else gunler(K, kam, t, gun, a=kis(u*2)); l = isik*(.50+.62*max(g, kis(serit_), kis(kol)) if gun is not None else 1.); n = 1+.0020*math.sin(t*1.1); k = dict(merkez=m, parlak=l, sy=n, sc=sc, rot=bas+.004*math.sin(t*.5)); X, Y = p.mil[0]+dx, p.mil[1]+34; ciz(K, 'm_kahin', kam, u, X, Y, ortu=1, **k); c, s = math.cos(k['rot']), math.sin(k['rot'])
    def tak(ad, uu_, **kw): q = resim(ad); vx, vy = (q.mil[0]-p.mil[0])*sc, (q.mil[1]-p.mil[1])*n*sc; ciz(K, ad, kam, uu_, X+vx*c-vy*s, Y+vx*s+vy*c, sc=sc, merkez=m, **kw)
    if dugum > 0: tak('m_kahin_dugum', dugum, parlak=1.05*max(.7, l), rot=k['rot'])
    if serit_ > 0: tak('m_kahin_serit', serit_, bukum=ucus(t, resim('m_kahin_serit').mil[0]+dx, resim('m_kahin_serit').mil[0]+dx+700*sc, 15, 460, .5, 1.), ortu=1)
    if kol > 0: X0, Y0 = m[0]-960, m[1]-540; e = 1-(1-kis(kol))**2.2; ciz(K, 'm_kahin_kol', kam, kis(kol*4), X0+1190+130*e+dx, Y0+700-470*e+3*math.sin(t*1.7), sc=.36+.80*e, rot=.30*(1-e)+.010*math.sin(t*1.3), merkez=m, parlak=1.02, ortu=1, derin=1+.10*e)
    return K
def odysseus(K, kam, t, u=1., kahin_=0., kement=0., cek=0., dok=0.):
    """F01. u: Odysseus'un çizilmesi (yüzü miğferin gölgesinde, yalnız gülüşü görünür). kahin_: solda kâhinin çizilmesi; kement 0..1: iplik Odysseus'tan çıkıp kâhinin boynuna dolanır; cek 0..1: kâhin ona doğru çekilir. dok 0..1: iplik gevşer, resimler pul pul yere dökülür (yarım çizilmişse yalnız çizilen yarı)"""
    X0, Y0, _ = KAM['odysseus']; X0 -= 960; Y0 -= 540; q = resim('m_kahin'); x = X0+(400+210*cek); y = Y0+1010-6*math.sin(cek*math.pi)
    if dok > 0: d = dict(kip='pul', ruzgar=(26, 0), dusme=760); kahin_ > 0 and dagit(K, 'm_kahin', kam, dok, x=x, y=y, sc=.70, cizili=kahin_, merkez=KAM['odysseus'][:2], tane=42000, **d); dagit(K, 'm_odysseus', kam, dok, cizili=u, tane=64000, **d)
    else:
        if kahin_ > 0: ciz(K, 'm_kahin', kam, kahin_, x, y, sc=.70, rot=.10*math.sin(cek*math.pi)+.05*cek, merkez=KAM['odysseus'][:2], ortu=1, parlak=.92)
        ciz(K, 'm_odysseus', kam, u, y=resim('m_odysseus').mil[1]+2*math.sin(t*.8))
    if kement > 0:
        f = lambda px, py: ((X0+px-kam[0])*kam[2]+960, (Y0+py-kam[1])*kam[2]+540); bx, by = x-X0+4, y-Y0-118; g = 1-cek; th = np.linspace(-.35, 2*math.pi+.1, 13); hal = [f(bx+(196-26*cek)*math.cos(a), by+34*math.sin(a)+6*g*math.sin(3*a+t*3)) for a in th]; P = [f(1246, 706), f(1120, 790+40*g+14*g*math.sin(t*4)), f(940, 850+50*g+18*g*math.sin(t*3.2+1)), f(bx+262, by+44+26*g)]+hal; P = [(px, py+(900*dok**2+60*dok*math.sin(j*1.9))*kam[2]) for j, (px, py) in enumerate(P)]; iplik(K, P, 0, kement, 5.2*kam[2]*1.0, t)
    return K
def _nefes(t, g=1.): return 1+.004*g*math.sin(t*1.5)
def sazlik(K, kam, t, u=1., ruzgar_=1., gemi=1., git=0., on=1., ay=1.):
    """F08 ikinci yarı: gece bataklığı, sazların arasında yüzükoyun genç adam (yüzü görünmez), ay, uzakta gemiler. gemi: gemilerin çizilmesi, git 0..1: gemiler yelken açıp uzaklaşır. on: öndeki iri bulanık sazlar"""
    X0, Y0, _ = KAM['saz']; m = (X0, Y0); X0 -= 960; Y0 -= 540; us = lambda a, b: kis((u-a)/(b-a)); C = lambda ad, uu_, **k: ciz(K, ad, kam, uu_, merkez=m, **k); g = ruzgar_
    if ay > 0: C('m_ay', us(.55, .95)*ay, derin=.62, ortu=1, parlak=.95)
    if gemi > 0: q = resim('m_kiz_gemi'); C('m_kiz_gemi', us(.6, 1.)*gemi, x=X0+1230+190*git, y=Y0+606-20*git, sc=.96-.40*git, derin=.72, a=1-.5*git, parlak=1.02, bukum=dalgali(t, 1.8, 230, .7))
    C('m_saz_arka', us(.0, .6), derin=.84, bukum=egil(t, Y0+735, 420, 20*g, .4, 0, 520), parlak=.55)
    q = resim('m_saz_genc'); C('m_saz_genc', us(.25, .8), sy=_nefes(t, 1.6), ortu=1, parlak=1.08)
    C('m_saz_orta', us(.1, .85), derin=1.05, bukum=egil(t, Y0+960, 720, 40*g, .45, 1.1, 640), parlak=.92, ortu=.75)
    if on > 0: C('m_saz_on', us(.3, 1.), derin=1.35, bukum=egil(t, Y0+1230, 1200, 74*g, .5, 2.3, 900), parlak=.46, a=on, bul=3.2, ortu=1)
    return K
FILO = ((2, 1330, 640, .84), (1, 585, 662, .80), (3, 1715, 608, .56), (1, 935, 590, .30), (2, 270, 594, .33), (3, 1075, 584, .22))      # (gemi, ekran x, su hattı y, boy)
def yelken(K, kam, t, u=1., ac=1., git=0., dur=0., dok=0., ay=1.):
    """F08 "bensiz yelken açmalarını bekledim" ve M06 "Gemiler nasıl gitti?". ac 0..1: yelkenler açılır. git 0..1: filo ufka çekilir. dur 0..1: sallantı diner, her şey taş kesilir (M06). dok 0..1: altınları pul pul dökülür"""
    X0, Y0, _ = KAM['yelken']; m = (X0, Y0); X0 -= 960; Y0 -= 540; us = lambda a, b: kis((u-a)/(b-a)); v = 1-dur; D = lambda ad, uu_, d=0., **k: ciz(K, ad, kam, uu_, merkez=m, **k) if dok <= 0 else dagit(K, ad, kam, kis((dok-d)/(1-d)), ruzgar=(26, 0), kip='pul', cizili=uu_, tane=int(30000*k.get('sc', 1.)**1.2)+6000, dusme=430, merkez=m, **{a: b for a, b in k.items() if a not in ('bukum', 'akis', 'sy')})
    if ay > 0: q = resim('m_ay'); D('m_ay', us(.5, .95)*ay, .35, x=X0+960, y=Y0+250, sc=.92, derin=.7, ortu=1)
    D('m_yelken_deniz', us(0, .6), .30, bukum=dalgali(t, 2.6*v, 300, .7, gy=2.2*v) if v > 0 else None, akis=(.28*v, 5, t*.25) if v > 0 else None)
    hat = []
    for j, (i, x, y, sc) in enumerate(sorted(FILO, key=lambda q: q[3])):
        q = resim(f'm_gemi_{i}'); s = sc*(1-.55*git); xx_ = X0+x+(960-x)*.45*git; yy_ = Y0+y+(582-y)*git*.9; f = j*1.7; D(f'm_gemi_{i}', min(us(.15+.05*j, .75+.04*j), .5+.5*kis(ac*1.35-.05*j)), .05*j, x=xx_+4*v*math.sin(t*.5+f), y=yy_+2.6*v*sc*2*math.sin(t*.8+f), sc=s, rot=.020*v*math.sin(t*.7+f), ortu=1, parlak=.70+.38*sc, a=1-.35*git); hat.append((xx_, yy_+(3 if i == 3 else -7)*s, q.en*s*.60, 96*s+8))
    if dok < .55:                                    # gemilerin karnını su örter: su hattı
        M = np.zeros((H, W), f32); X, Y, z = kam
        for x, y, w, h in hat: a, b, c, d = int((x-w-X)*z*S+W/2), int((y-Y)*z*S+H/2), int((x+w-X)*z*S+W/2), int((y+h-Y)*z*S+H/2); cv2.rectangle(M, (a, b), (c, d), 1., -1)
        M = cv2.GaussianBlur(M, (0, 0), max(.8, 1.6*z*S)); ciz(K, 'm_yelken_deniz', kam, 1. if u > .55 else 0, merkez=m, ortu=.97, maske=M*float(1-sg(dok, .30, .55)), bukum=dalgali(t, 2.6*v, 300, .7, gy=2.2*v) if v > 0 else None, kivilcim=0)
    return K
def halat(K, kam, P, g=17., a=1., lif=0., t=0., tohum=0, burgu=0., kalin=3.):
    """altın çizgiyle burgulu halat: P dünya noktaları, g yarı kalınlık. lif 0..1: ortasında tel tel atan lifler"""
    F, E = K; X, Y, z = kam; Q = egri(P, 140); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; n = max(12, int(L[-1]/3)); s = np.linspace(0, L[-1], n); Q = np.stack([np.interp(s, L, Q[:, 0]), np.interp(s, L, Q[:, 1])], 1); d = np.gradient(Q, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); nr = np.stack([-d[:, 1], d[:, 0]], 1); ek = lambda R: np.stack([(R[:, 0]-X)*z*S+W/2, (R[:, 1]-Y)*z*S+H/2], 1); k = kalin*z*S; o = 1-.45*lif*np.exp(-((s/L[-1]-.5)/.09)**2); alan = np.vstack([ek(Q+nr*(g*o)[:, None]), ek(Q-nr*(g*o)[:, None])[::-1]]); x0, y0 = np.maximum(0, alan.min(0).astype(int)-4); x1, y1 = min(W, int(alan[:, 0].max())+5), min(H, int(alan[:, 1].max())+5)
    if x1-x0 > 3 and y1-y0 > 3: mk = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(mk, [np.round((alan-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); mk = mk.astype(f32)[..., None]*f32(a*.96/255); F[y0:y1, x0:x1] *= 1-mk; F[y0:y1, x0:x1] += mk*np.array(LACI, f32)*.8; E[y0:y1, x0:x1, 0] *= 1-mk[..., 0]
    for q in (-1, 1): cizgi(F, ek(Q+nr*(g*o*q)[:, None]), k*1.15, ALTIN, a, E=E, uc=(.7, .7))
    ad = g*.92; b0 = (burgu % 1)*ad
    for c in np.arange(b0, L[-1]-g*1.3, ad): i0, i1 = int(c/L[-1]*(n-1)), int(min(1, (c+g*1.5)/L[-1])*(n-1)); v = np.linspace(0, 1, 7); idx = np.clip(np.round(i0+(i1-i0)*v).astype(int), 0, n-1); w = np.sin((v-.5)*math.pi); cizgi(F, ek(Q[idx]+nr[idx]*(g*o[idx]*w)[:, None]), k*.72, ALTIN, a*.9, E=E, uc=(.35, .35))
    if lif > 0:
        r = np.random.default_rng(tohum+5)
        for j in range(int(26*lif)): c = int((.5+r.normal(0, .05))*(n-1)); c = min(max(c, 1), n-2); yon = r.choice((-1, 1)); b = (26+64*r.random())*lif*min(1, (lif*26-j)/4+.3); q = np.linspace(0, 1, 12); e = d[c]*r.choice((-1, 1)); R = Q[c]+nr[c]*yon*(g*.8+b*np.sin(q*1.9))[:, None]+e*(b*.9*q**1.5+4*np.sin(t*9+j))[:, None]*q[:, None]; cizgi(F, ek(R), k*.55, ALTIN, a, E=E, uc=(1, .2))
    return K
def ip(K, kam, t, u=1., ger=0., kop=0.):
    """F08 "iplerimi koparıp": iki yumruk arasında ip. ger 0..1: gerilir, titrer, ortasından lif lif atar. kop 0..1: kopar, uçlar kamçı gibi geri savrulur (yaklaşık .5 sn'de 0->1), kıvılcım saçılır"""
    X0, Y0, _ = KAM['ip']; m = (X0, Y0); X0 -= 960; Y0 -= 540; a, b = resim('m_ip_sol'), resim('m_ip_sag'); e = 1-(1-kis(kop))**3; tit = ger*(1-min(1, kop*8))*4.5; dx = 30*ger+230*e; rot = .05*ger-.24*e; sy_ = tit*math.sin(t*57); A = (X0+610-dx+tit*math.sin(t*61), Y0+560+sy_+40*e); B = (X0+1310+dx+tit*math.sin(t*53+1), Y0+560-sy_+40*e); up = kis(u*1.6-.6)
    if up > 0:
        if kop <= 0: s = np.linspace(0, 1, 9); sark = 92*(1-ger)**1.5; P = [(A[0]+(B[0]-A[0])*q, A[1]+(B[1]-A[1])*q+sark*4*q*(1-q)+tit*1.6*math.sin(q*math.pi)*math.sin(t*71)) for q in s]; halat(K, kam, P if up >= 1 else P[:max(3, int(9*up))], 19-3*ger, up, max(0, ger-.35)/.65, t)
        else:
            for (x, y), yon, f in ((A, 1, 0.), (B, -1, 1.7)):       # iki kopuk uç
                L = 345*(1-.30*e); P = [(x, y)]; h = 0.
                for j in range(1, 9): q = j/8; h = yon*0+(.25+2.6*e*q)*math.sin(f+3.2*q-9*kop)*(1-.35*e)+(.9*e*q); P.append((P[-1][0]+yon*math.cos(h)*L/8, P[-1][1]+math.sin(h)*L/8+3*e))
                halat(K, kam, P, 17, 1, 0, t); X, Y, z = kam; ux, uy = P[-1]; tx, ty = P[-1][0]-P[-2][0], P[-1][1]-P[-2][1]; n_ = math.hypot(tx, ty); tx, ty = tx/n_, ty/n_
                for j in range(9): q = np.linspace(0, 1, 8); s = (j-4)/4; R = np.stack([ux+tx*46*q-ty*s*(10+22*q**1.5), uy+ty*46*q+tx*s*(10+22*q**1.5)], 1); cizgi(K[0], np.stack([(R[:, 0]-X)*z*S+W/2, (R[:, 1]-Y)*z*S+H/2], 1), 2.2*z*S, ALTIN, 1, E=K[1], uc=(1, .2))
            if kop < 1: r = np.random.default_rng(3); q = r.random((170, 4)).astype(f32); th = q[:, 0]*6.28; R = (40+620*q[:, 1])*e; X, Y, z = kam; px = ((X0+960+np.cos(th)*R-X)*z*S+W/2).astype(f32); py = ((Y0+560+np.sin(th)*R*.7+260*kop*kop-Y)*z*S+H/2).astype(f32); G = sac(np.zeros((H, W), f32), px, py, (1-kop)**1.4*(.4+2*q[:, 2]**3)*5*S*S); K[0][:] += (cv2.GaussianBlur(G, (0, 0), 1.2*max(.6, S))*2.4)[..., None]*SICAK; isik_noktasi(K[0], (X0+960-X)*z+960, (Y0+560-Y)*z+540, 90, .9*(1-kis(kop*3)))
    ciz(K, 'm_ip_sol', kam, kis(u*1.7), A[0]-0, A[1]+8, rot=rot, merkez=m, ortu=1); ciz(K, 'm_ip_sag', kam, kis(u*1.7), B[0], B[1]+8, rot=-rot, merkez=m, ortu=1); return K
def ev(K, kam, t, u=1., toz_ev=0., toz_cocuk=0., toz_baba=0., yuz=True, ruzgar=(520, -190)):
    """F09. u: çizilme (ev, sonra baba ve çocuklar). toz_ev "ne evim var", toz_cocuk "Çocuklarımı", toz_baba "yaşlı babamı": 0..1 altın toza dönüş. yuz: babanın tozu havada bir an onun yüzünü tutar, sonra dağılır (toz_baba'yı en az 3 sn'ye yay)"""
    X0, Y0, _ = KAM['ev']; m = (X0, Y0); X0 -= 960; Y0 -= 540; us = lambda a, b: kis((u-a)/(b-a)); kx, ky = resim('m_ev').j['kapi']; F = K[0]
    def D(ad, uu_, z, **k):
        q = resim(ad)
        if z <= 0: ciz(K, ad, kam, uu_, merkez=m, ortu=1, **k)
        elif z < 1: dagit(K, ad, kam, z, ruzgar, merkez=m, ortu=1, **k)
    D('m_ev', us(0, .8), toz_ev, parlak=.84, **({} if toz_ev > 0 else dict(akis=(.08, 3, t*.3)))); g = us(.6, 1)*(1-kis(toz_ev*2.2))
    if g > 0: isik_noktasi(F, (kx-kam[0])*kam[2]+960, (ky+60-kam[1])*kam[2]+540, 200*kam[2], .17*g*(1+.08*math.sin(t*3.1)+.05*math.sin(t*7.3)), (.40, .76, 1.))
    D('m_ev_cocuk_2', us(.70, .98), kis(toz_cocuk*1.15-.15), **({} if toz_cocuk > 0 else dict(sy=_nefes(t+1, 2), rot=.008*math.sin(t*1.1+1)))); D('m_ev_baba', us(.55, .92), toz_baba, **({} if toz_baba <= 0 else dict(bicim=('m_baba_yuz', X0+900, Y0+470, 1.) if yuz else None)), **({} if toz_baba > 0 else dict(sy=_nefes(t, 1.4)))); D('m_ev_cocuk_1', us(.65, .96), kis(toz_cocuk*1.1), **({} if toz_cocuk > 0 else dict(sy=_nefes(t+2, 2), rot=.006*math.sin(t*.9)))); return K
def cetvel(K, kam, x, y0, y1, u=1., en=34., a=1., kalin=3., esik=None, yan=1, t=0.):
    """altın ölçü çizgisi: x'te y1'den (alt) y0'a (üst) uzar, çentikli, iki ucu kapaklı. HER dünyada çalışır (levha dahil; en ve kalin dünya birimi). esik: bu y'nin üstünde kalan parça "sığmayan" diye kabarıp yanıp söner"""
    F, E = K; X, Y, z = kam; ek = lambda px, py: ((px-X)*z*S+W/2, (py-Y)*z*S+H/2); b = y1+(y0-y1)*kis(u); k = max(1.2*S, kalin*z*S); L = lambda p, q, w=1., al=a: cizgi(F, np.array([ek(*p), ek(*q)]), k*w, ALTIN, al, E=E, uc=(1, 1)); ad = en*1.06
    for s in (0, .34*en*yan): L((x+s, y1), (x+s, b))
    L((x-en*.55, y1), (x+en*.9, y1), 1.3); L((x-en*.55, b), (x+en*.9, b), 1.3)
    for i in range(1, int(abs(y1-b)/ad)+1): L((x, y1-i*ad*math.copysign(1, y1-y0)), (x+yan*en*(1. if i % 5 == 0 else .62), y1-i*ad*math.copysign(1, y1-y0)), 1. if i % 5 == 0 else .7)
    if esik is not None and b < esik: p = .5+.5*math.sin(t*9); [L((x+s, esik), (x+s, b), 1.8+.8*p) for s in (0, .34*en*yan)]; cx, cy = ek(x+en*.17, (esik+b)/2); h = abs(esik-b)*z*S/2; m = np.exp(-(((xx-cx)/(en*1.5*z*S))**2+((yy-cy)/(h*1.15))**4)); F += (m*(.16+.16*p)*a)[..., None]*np.array((.36, .72, 1.), f32)
    if u < 1 and u > 0: isik_noktasi(F, *(v/S for v in ek(x+en*.17, b)), 22, .8*a)
    return K
def olcu(K, kam, t, u=1., olc=1., tasi=0., u_kapi=None):
    """G06 "kapınızdan sığmasın diye": olc 0..1 cetvel atın boyunu alır; tasi 0..1 cetvel kapıya gider, kemerin tepesini aşar, aşan parça yanıp söner. u: atın, u_kapi: kapının çizilmesi (verilmezse u ile)"""
    X0, Y0, _ = KAM['olcu']; m = (X0, Y0); at, kp = resim('m_at'), resim('m_kapi'); u_kapi = kis(u*1.6-.6) if u_kapi is None else u_kapi; ux, uy = at.j['ust']; kx, ky = kp.j['kemer']; ciz(K, 'm_kapi', kam, u_kapi, merkez=m, ortu=1, parlak=.86); ciz(K, 'm_at', kam, u, merkez=m, ortu=1, sy=1+.0015*math.sin(t*.9)); q = io(kis(tasi)); hx = kx-104; ky = ky+(Y0+593-ky)*(1-math.sqrt(1-(104/158)**2)); x = at.x0-52+(hx-at.x0+52)*q; kal = -36*math.sin(q*math.pi); vur_ = 0 if tasi < 1 else 0
    if olc > 0: cetvel(K, kam, x, uy+kal, Y0-540+985+kal, olc, 34, 1., 3.2, esik=ky if q > .985 else None, yan=1, t=t)
    return K
def adak(K, kam, t, u=1., defne=1., isik=1.):
    """G06 "Athena'ya adak": altın at, iki yanında defne dalı, arkasında ışın demeti (tanrıça figürü yok)"""
    X0, Y0, _ = KAM['olcu']; m = (X0, Y0); at, d = resim('m_at'), resim('m_defne'); x = X0-30
    if isik > 0: ciz(K, 'm_tapinak_isik', kam, isik, X0, Y0-40, sc=1.05, merkez=m, parlak=.50, akis=(.5, 2.4, t*.35), a=.8, kivilcim=.2, genis=.16, rot=.02*math.sin(t*.4))
    if defne > 0: [ciz(K, 'm_defne', kam, defne, X0+s*250, Y0+462, sx=s*-1. if s > 0 else 1., rot=s*.03*math.sin(t*.7), merkez=m, ortu=1, sc=1.02) for s in (-1, 1)]
    ciz(K, 'm_at', kam, u, x, Y0+462, merkez=m, ortu=1, sc=.94, sy=1+.0015*math.sin(t*.9)); return K
def sehir(K, kam, t, u=1., yik=0., tac=0.):
    """G06 "şehriniz yıkılır" / "savaşı siz kazanırsınız". yik 0..1: şehrin çizgileri çatlayıp pul pul düşer (geri toplamak için 1'den 0'a oynat). tac 0..1: arkasından taç gibi güneş doğar"""
    X0, Y0, _ = KAM['olcu']; m = (X0, Y0); q = resim('m_sehir'); k = dict(x=X0, y=Y0+420, sc=1.16, merkez=m)
    if tac > 0: ciz(K, 'm_gunes', kam, 1., X0+30, Y0+250-430*(1-(1-kis(tac))**2.2), sc=1.05, rot=t*.05, a=kis(tac*3), merkez=m, ortu=1, parlak=1.05); isik_noktasi(K[0], (X0+30-kam[0])*kam[2]+960, (Y0+250-430*tac-kam[1])*kam[2]+540, 260*kam[2], .16*tac, (.40, .76, 1.))
    if yik <= 0: ciz(K, 'm_sehir', kam, u, ortu=1, **k)
    else: dagit(K, 'm_sehir', kam, yik, ruzgar=(24, 0), kip='pul', dusme=520, hucre=46, ortu=1, tane=80000, **k)
    return K
def tapinak(K, kam, t, u=1., isik=1.):
    """F05 başı. u: çizilme; isik 0..1: kapıdan taşan ışık (u'nun sonunda aç)"""
    m = KAM['tapinak'][:2]; p = resim('m_tapinak'); kx, ky = p.j['kapi']; F = K[0]
    if isik > 0:
        q = resim('m_tapinak_isik'); ciz(K, 'm_tapinak_isik', kam, isik, derin=.9, merkez=m, kivilcim=.4, parlak=.62, akis=(.45, 2.2, t*.42), a=.95, genis=.16); ciz(K, 'm_tapinak_isik', kam, isik, derin=.9, merkez=m, kivilcim=0, parlak=.42, rot=.028+.01*math.sin(t*.3), sc=1.12, akis=(.6, 3.1, t*.33+.4), a=.6, genis=.16)
    ciz(K, 'm_tapinak', kam, u, merkez=m, ortu=.94)
    if isik > 0: x, y = (kx-kam[0])*kam[2]+960, (ky-kam[1])*kam[2]+540; g = isik*(1+.06*math.sin(t*2.1)+.04*math.sin(t*5.3)); isik_noktasi(F, x, y, 46*kam[2], .42*g, (.42, .80, 1.)); isik_noktasi(F, x, y+10, 250*kam[2], .13*g, (.36, .70, 1.))
    return K
def firtina(K, kam, t, u=1., kalk=1., guc=1., gemi=(1, 2, 3), dalgalar=(1, 2, 3), yelken_=1.):
    """F04. u: çizilme. yelken_ 0..1: yelkenler tepeden aşağı açılır (0: çıplak direkler). kalk 0..1: dev dalga denizden kalkıp gemilerin üstüne kıvrılır. guc: çalkantı"""
    m = KAM['firtina'][:2]; g = guc; s = lambda f, p, a: a*g*(math.sin(t*f+p)+.35*math.sin(t*f*2.3+p*2)); us = lambda a, b: kis((u-a)/(b-a)); C = lambda ad, uu_, **k: ciz(K, ad, kam, uu_, merkez=m, **k)
    if 1 in dalgalar: C('m_firtina_dev', us(.10, .85), derin=.86, y=resim('m_firtina_dev').mil[1]+(1-kalk)*560+s(.8, 0, 7), sy=.62+.38*kalk+.012*math.sin(t*.9), bukum=dalgali(t, 5*g, 520, .8), akis=(.30*g, 3.2, t*.22), ortu=1)
    for i, d, f, p, dx, dy, r in ((3, .90, 1.05, 2.1, 10, 13, .075), (2, .94, .92, .7, 12, 15, .085)):
        if i in gemi: q = resim(f'm_gemi_{i}'); C(f'm_gemi_{i}', min(us(.35 if i == 2 else .30, .85), .5+.5*yelken_), derin=d, x=q.mil[0]+s(f*.7, p, dx), y=q.mil[1]+s(f, p+1.2, dy), rot=s(f*.9, p, r)-.03, ortu=1)
    if 2 in dalgalar: q = resim('m_firtina_orta'); C('m_firtina_orta', us(0, .6), derin=.96, x=q.mil[0]+s(.5, .4, 16), y=q.mil[1]+s(.75, 2, 8), bukum=dalgali(t, 7*g, 430, 1.1, 1), akis=(.22*g, 5, t*.3), ortu=1)
    if 1 in gemi: q = resim('m_gemi_1'); C('m_gemi_1', min(us(.12, .8), .5+.5*yelken_), x=q.mil[0]+s(.62, .3, 16), y=q.mil[1]+s(.85, 1.6, 22), rot=s(.78, .2, .105)-.02, ortu=1)
    if 3 in dalgalar: q = resim('m_firtina_on'); C('m_firtina_on', us(0, .55), derin=1.14, x=q.mil[0]+s(.55, 2.4, 30), y=q.mil[1]+s(.8, 3.4, 16), bukum=dalgali(t, 11*g, 620, 1.2, 2), akis=(.25*g, 4, t*.35), ortu=1)
    return K
