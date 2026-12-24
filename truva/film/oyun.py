"""Oyunculuk kitaplığı: kesik figürleri tahta gibi kaymaktan kurtaran küçük hareketler. Hepsi hikâye zamanı t ile çalışır, donmada kendiliğinden durur.
  zarf(t,t0,gir,kal,cik)        0..1..0 yumuşak zarf          vur(t,t0,sure,haz,tas)   0->1 geçiş: önce küçük geri çekilme, sonra taşma, sonra oturma
  adim(t,[t0,t1..])             bir kare önce hazırlanıp o karede olan sıçramaların toplamı (1,2,3..)
  omurga(p,t,egil,bas,..)       ayakta duran figürün kukla iğneleri: ayak yerde, bel, göğüs, baş sırayla gecikir. koy(..., kukla=omurga(...))
  kisi(K,ad,kam,t,...)          gövde + (varsa) ayrı baş: nefes, eğilme, baş çevirme, bakış. Tek çağrıda canlı figür.
  ip(K,kam,P,...)               gerilen, titreyen kalın halat (dünya noktaları)            sars(t,[(t0,güç)..])   sarsıntı kayması (dünya birimi/z ile bölünür)
  toz(F,kam,x,y,t,t0,...)       yerden kalkan toz bulutu      kivilcim(F,...)          altın kıvılcım
  halka(K,kam,x,y,t,t0,..)      ses halkası: cam bükülür, altın sırayla parlar
  ortu(F, g, renk)              bütün kareyi bir renge doğru örter (beyaza, geceye geçiş)"""
from motor import *
# ---------- zaman
def zarf(t, t0, gir=.18, kal=.6, cik_=.45):
    u = t-t0
    return 0. if u <= 0 or u >= gir+kal+cik_ else float(sg(u, 0, gir)) if u < gir else 1. if u < gir+kal else 1-float(sg(u, gir+kal, gir+kal+cik_))
def vur(t, t0, sure=.34, haz=.12, tas=.12):
    """0'dan 1'e oyuncu geçişi. haz: önceki geri çekilme oranı, tas: taşma oranı. t0 = hareketin GÖRÜNDÜĞÜ an (sözcükle aynı kare); hazırlık ondan önce başlar."""
    h = .16 if haz > 0 else 0.
    if t <= t0-h: return 0.
    if t < t0: return -haz*math.sin(math.pi*.5*(t-t0+h)/h)
    u = (t-t0)/sure
    if u < 1: return -haz+(1+tas+haz)*cik(u)
    v = (u-1)*sure; return 1+tas*math.exp(-7*v)*math.cos(2*math.pi*1.5*v)
def gec(t, L, sure=.34, haz=.10, tas=.10):
    """basamaklı oyun: L=[(t0,deger0),(t1,deger1)..]; her değişim vur() ile olur. Değer sayı ya da tuple."""
    v = L[0][1]; tek = not isinstance(v, tuple); d = np.array([v] if tek else v, np.float64)
    for (a, p), (b, q) in zip(L, L[1:]): d = d+(np.array([q] if tek else q, np.float64)-np.array([p] if tek else p, np.float64))*vur(t, b, sure, haz, tas)
    return float(d[0]) if tek else tuple(float(x) for x in d)
def adim(t, L): return sum(1 for x in L if t >= x)
def kirpma(t, tohum=0, ara=3.4, sure=.15, yasak=()):
    """doğal göz kırpma 0..1; yasak: [(a,b)] aralıklarında kırpmaz"""
    n = math.floor(t/ara); k = 0.
    for i in (n-1, n, n+1):
        t0 = (i+.5+.38*math.sin(i*12.9+tohum*4.7))*ara
        if any(a <= t0 <= b for a, b in yasak): continue
        u = (t-t0)/sure
        if 0 <= u <= 1: k = max(k, math.sin(math.pi*u)**.7)
    return k
def sars(t, L, f=9.):
    """[(t0, güç)]: her vuruşta sönen sarsıntı (dx,dy), güç = ilk tepe (px, 1080p). Kameraya x+dx/z, y+dy/z olarak eklenir."""
    x = y = 0.
    for i, (t0, g) in enumerate(L):
        u = t-t0
        if u >= 0: e = g*math.exp(-6.5*u); x += e*math.sin(2*math.pi*f*u+i*2.1)*.55; y += e*math.cos(2*math.pi*f*.83*u+i)*(1 if u < 9 else 0)
    return x, y
# ---------- beden
def omurga(p, t=0., egil=0., bas=0., nefes=1., tohum=0, ayak=.985, kat=(0., .30, .55, .76, .93), yuk=0., ek=()):
    """p: Parca ya da ad. egil: bütün gövdenin radyan eğimi (sağ +); bas: başın ek eğimi; yuk: kalçanın yana kayması (en oranı); ek: [((x,y),(dx,dy))] fazladan iğne (el, dirsek; dünya birimi).
    Ayaklar yerde kalır; eğim aşağıdan yukarıya artar. Dönüş: (P,Q) -> koy(kukla=)."""
    if isinstance(p, str): p = parca(p)
    w, h, xo, yo = p.en, p.boy, p.x0+p.en/2, p.y0+p.boy*ayak; n = gur(t, tohum*1.37+.3, .8); sol = nefes*.0055*math.sin(2*math.pi*t/(3.1+.5*math.sin(tohum*2.3))+tohum*1.9)          # nefes: göğüs iner kalkar
    e = egil+nefes*.008*n; P, Q = [], []; X, Y, onc = xo, yo, 0.
    for i, u in enumerate(kat):
        th = e*(.25+1.05*u)+bas*float(sg(u, .72, .95)); yy_ = (u-onc)*h*ayak
        X += math.sin(th)*yy_; Y -= math.cos(th)*yy_*(1+sol*(1.8 if 0 < u < .8 else .6)); onc = u; k = yuk*w*math.sin(math.pi*min(1, u/.55)*.5)*(1-.6*float(sg(u, .6, .95)))
        for s in (-.30, .30): P.append((xo+s*w, yo-u*h*ayak)); Q.append((X+k+s*w*math.cos(th)*(1+(sol*1.6 if .4 < u < .8 else 0)), Y+s*w*math.sin(th)))
    for (a, b), (c, d) in ek: P.append((a, b)); Q.append((a+c, b+d))
    return P, Q
def tasi(P, Q, x, y):
    """kukla altında (x,y) noktası (parçanın kendi yeri) nereye gitti ve kaç radyan döndü (başı, eli gövdeye takmak için)"""
    P, Q = np.asarray(P, np.float64), np.asarray(Q, np.float64); v = np.array((x, y), np.float64); A = 1/np.maximum(((P-v)**2).sum(1), 1.)**1.4; A /= A.sum(); ps, qs = A@P, A@Q; p, q = P-ps, Q-qs
    c, s = (A*(p*q).sum(1)).sum(), (A*(p[:, 0]*q[:, 1]-p[:, 1]*q[:, 0])).sum(); a = math.atan2(s, c); d = v-ps; return qs[0]+d[0]*math.cos(a)-d[1]*math.sin(a), qs[1]+d[0]*math.sin(a)+d[1]*math.cos(a), a
def donus(t, t0, yon0=1, yon1=-1, sure=.22):
    """baş çevirme: (ayna, sx, u). Ortada daralır, tam ortada ayna olur; 1/4 hızla başlar, sert biter."""
    if t < t0: return yon0 < 0, 1., 0.
    if yon0 == yon1 or t >= t0+sure: return yon1 < 0, 1., 1.
    u = git((t-t0)/sure, 1.8); return (yon0 if u < .5 else yon1) < 0, max(.34, abs(1-2*u)**.6), u
def kisi(K, ad, kam, t, x=None, y=None, sc=1., rot=0., egil=0., bas=0., bas_rot=0., yuk=0., tohum=None, nefes=1., ayna=False, bas_ayna=False, bas_sx=1., ziplama=0., ek=(), a=1., ton=None, golge=.0, bul=0., goz_=None, **kw):
    """gövde (parca/AD) ve varsa ayrı başı (AD_bas) canlı koyar. x,y verilmezse levhadaki yerinde. egil/bas: radyan. bas_rot: başın kendi mili çevresinde dönüşü. ziplama: dünya birimi yukarı.
    ayna: bütün figür; bas_ayna/bas_sx: yalnız baş (donus() ile). goz_: işlev(K, hx, hy, ölçek, dönme) baş çizildikten sonra çağrılır (göz boyamak için; hx,hy başın mili, dünya birimi)."""
    p = parca(ad); th = (hash_(ad) if tohum is None else tohum); X0, Y0 = p.mil; X = X0 if x is None else x; Y = (Y0 if y is None else y)-ziplama; P, Q = omurga(p, t, egil*(-1 if ayna else 1), bas*(-1 if ayna else 1), nefes, th, yuk=yuk*(-1 if ayna else 1), ek=ek)
    koy(K, p, X, Y, kam, sc=sc, rot=rot, ayna=ayna, a=a, ton=ton, golge=golge, bul=bul, kukla=(P, Q), **kw)
    if var(ad+'_bas'):
        b = parca(ad+'_bas'); hx, hy, ha = tasi(P, Q, *b.mil); dx, dy = (hx-X0)*sc*(-1 if ayna else 1), (hy-Y0)*sc; c, s = math.cos(rot), math.sin(rot); HX, HY = X+dx*c-dy*s, Y+dx*s+dy*c; r = rot+(-ha if ayna else ha)+bas_rot+nefes*.012*gur(t, th+5, .7)
        koy(K, b, HX, HY, kam, sc=sc, rot=r, sx=bas_sx, ayna=ayna != bas_ayna, a=a, ton=ton, golge=golge*.6, bul=bul)
        if goz_ is not None: goz_(K, HX, HY, sc, r)
        return HX, HY, r
    return None
@functools.lru_cache(None)
def var(ad): return os.path.exists(f'{KLASOR}/{ad}.png')
def hash_(s): return sum((i+1)*ord(c) for i, c in enumerate(s)) % 97 * .37
# ---------- halat
def ip(K, kam, P, kalin=13., gergin=1., t=0., titre=0., renk=(.60, .72, .80), koyu=(.08, .08, .10), a=1., sark=60., golge=.35, altin=0., u1=1., tohum=0):
    """burgulu halat. P: dünya noktaları (en az 2). kalin: dünya birimi. gergin 0..1: 0'da aralarda 'sark' kadar sarkar. titre: genlik (dünya birimi), gerilince tel gibi titrer. u1: 0..1 görünen uzunluk."""
    F, E = K; X, Y, z = kam; q = []
    for (ax, ay), (bx, by) in zip(P, P[1:]):
        u = np.linspace(0, 1, 40)[:-1]; L = math.hypot(bx-ax, by-ay); nx, ny = -(by-ay)/max(L, 1e-6), (bx-ax)/max(L, 1e-6); s = np.sin(u*math.pi); d = titre*math.sin(t*2*math.pi*8.5+tohum)*s+titre*.4*math.sin(t*2*math.pi*17+1)*np.sin(u*2*math.pi)
        q.append(np.stack([ax+(bx-ax)*u+nx*d, ay+(by-ay)*u+ny*d+4*u*(1-u)*sark*(1-gergin)*L/400], 1))
    Q = np.vstack(q+[np.array([P[-1]], np.float64)]); n = max(2, int(len(Q)*u1)); Q = Q[:n]; e = np.stack([(Q[:, 0]-X)*z*S+W/2, (Q[:, 1]-Y)*z*S+H/2], 1); k = kalin*z*S
    if k < .4: return K
    cizgi(F, e, k*1.28, koyu, a, golge=golge); cizgi(F, e, k*.92, renk, a, E=E if altin > 0 else None)
    s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(e, axis=0), axis=1))]
    if k > 3.2 and s_[-1] > k:                      # burgu: S biçimli koyu çizgiler + üst kenarda ışık
        sirt = np.arange(k*.4, s_[-1], k*.62); ex, ey = np.interp(sirt, s_, e[:, 0]), np.interp(sirt, s_, e[:, 1]); d = np.gradient(np.stack([ex, ey], 1), axis=0) if len(ex) > 1 else np.array([[1., 0.]]); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6)
        ic = (ex > -k) & (ex < W+k) & (ey > -k) & (ey < H+k)
        for x, y, (dx, dy) in zip(ex[ic], ey[ic], d[ic]):
            v = np.linspace(-1, 1, 7)[:, None]; b = np.array((x, y))+np.array((-dy, dx))*v*k*.44+np.array((dx, dy))*(v*k*.36+np.sin(v*math.pi)*k*.07); cizgi(F, b, max(.8, k*.085), koyu, a*.85, uc=(.4, .4))
        d2 = np.gradient(e, axis=0); d2 /= np.maximum(np.linalg.norm(d2, axis=1, keepdims=True), 1e-6); y_ = np.where(d2[:, :1] >= 0, 1, -1); cizgi(F, e+np.stack([d2[:, 1], -d2[:, 0]], 1)*y_*k*.22, max(.7, k*.13), (.93, .95, .97), a*.45)
    return K
# ---------- toz, kıvılcım
def _puf(F, x, y, r, a, renk):                       # gerçek piksel; yumuşak kenarlı kıvrımlı bulut
    R = int(r*1.25)+2; x0, y0, x1, y1 = max(0, int(x)-R), max(0, int(y)-R), min(W, int(x)+R), min(H, int(y)+R)
    if x1-x0 < 2 or y1-y0 < 2 or a <= .004: return
    dx, dy = (xx[y0:y1, x0:x1]-x)/r, (yy[y0:y1, x0:x1]-y)/r; d = np.sqrt(dx*dx+dy*dy); th = np.arctan2(dy, dx); d = d*(1+.10*np.sin(th*5+x*.07)+.06*np.sin(th*9+y*.05)); m = (np.clip(1-d, 0, 1)**.9*a)[..., None]; is_ = np.clip(.80-.28*dy, .4, 1.1)[..., None]
    F[y0:y1, x0:x1] = F[y0:y1, x0:x1]*(1-m)+m*is_*np.array(renk, f32)
def toz(F, kam, x, y, t, t0, en=300., yuk=90., n=16, sure=1.5, guc=.5, renk=(.80, .86, .90), tohum=0, yon=0.):
    """yerden kalkan toz: (x,y) dünya noktası çevresinde en genişliğinde; yon: rüzgâr (dünya birimi/sn)"""
    u = (t-t0)/sure
    if u <= 0 or u >= 1.25: return F
    X, Y, z = kam; r = np.random.default_rng(tohum*31+7)
    for i in range(n):
        a, b, c, d = r.random(4); v = (t-t0)/(sure*(.6+.6*d))
        if v >= 1: continue
        k = 1-(1-v)**2.4; px = x+(a-.5)*en*(1+.9*k)+yon*(t-t0)*(.5+c); py = y-(b*.9+.15)*yuk*k; R = (yuk*.22+yuk*.34*c)*(.35+1.1*k); _puf(F, (px-X)*z*S+W/2, (py-Y)*z*S+H/2, max(2., R*z*S), guc*(1-v)**1.4*min(1., v*9), renk)
    return F
def kivilcim(F, kam, x, y, t, t0, n=22, hiz=520., sure=.7, r=3.2, tohum=0, aci=-1.57, yay_=1.2, guc=1.):
    if not 0 < t-t0 < sure*1.4: return F
    X, Y, z = kam; q = np.random.default_rng(tohum*17+3); u = t-t0
    for i in range(n):
        a, b, c, d = q.random(4); s = sure*(.5+.9*c); v = u/s
        if v >= 1: continue
        th = aci+(a-.5)*2*yay_; h = hiz*(.35+.9*b); px, py = x+math.cos(th)*h*u, y+math.sin(th)*h*u+.5*900*u*u*.6; isik_noktasi(F, ((px-X)*z*S+W/2)/S, ((py-Y)*z*S+H/2)/S, r*(.5+d)*(1-.6*v), guc*(1-v)**1.2)
    return F
def halka(K, kam, x, y, t, t0, hiz=900., en=90., bukme=7., altin=1.6, ak=.10, omur=1.6, sik=2, renk=(.45, .82, 1.), maske=None):
    """ses halkası: (x,y) dünya noktasından yayılan dalga. bukme: camın bükülmesi (px, 1080p); altin: geçerken altının parlaması; sik: art arda kaç halka. Sesin görüntüsü."""
    u = t-t0
    if u <= 0 or u >= omur: return K
    F, E = K; X, Y, z = kam; q = z*S; cx, cy = (x-X)*q+W/2, (y-Y)*q+H/2; dx, dy = xx-cx, yy-cy; r = np.sqrt(dx*dx+dy*dy)+1e-3; d = (1-u/omur)**1.5; b = np.zeros((H, W), f32); eg = np.zeros((H, W), f32); R0 = r/q
    for i in range(sik):
        c = hiz*(u-i*en*2.1/hiz)
        if c <= 0: continue
        v = (R0-c)/en; g = np.exp(-v*v)*(.72**i); b += g; eg += -2*v*g
    if maske is not None: b = b*maske; eg = eg*maske
    if bukme > 0:
        k = eg*bukme*S*d; mx, my = (xx+dx/r*k).astype(f32), (yy+dy/r*k).astype(f32); F[:] = cv2.remap(F, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); E[:] = cv2.remap(E, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    F += (E[..., 0]*b*altin*d)[..., None]*np.array(renk, f32); F *= (1+(b*1.2-.35*np.abs(eg))*ak*d)[..., None]; return K
def ortu(F, g, renk=(.95, .95, .96)): return F if g <= 0 else F*(1-g)+np.asarray(renk, f32)*g
