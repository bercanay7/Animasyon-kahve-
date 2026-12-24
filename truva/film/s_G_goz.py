"""G sahnesinin gözleri.
kral_goz(K, kam, bakis, kirp, ic, ic0)   kralın gözü çok yakında (z 10..234): ince yama + göz bebeğinin içine sığan DÜNYA.
   ic(kp) -> (F, E): göz bebeğinde görünen dünyayı kp kamerasıyla çizen işlev. z = ZTAM olunca bebek kareyi tam kaplar ve kp = ic0 (o dünyanın kendi kamerası) olur: gözün içine girip çıkmak dikişsizdir.
kisi_bas(K, ad, ...)                     kalabalıktan bir baş: oynayan göz, kırpma, baş çevirme (GOZ tarifleri elle ölçüldü)."""
from motor import *
import motor, portre as PO
from portre import goz_boya, egri as pegri, PRIAMOS
ZTAM = 234.                                          # bebeğin yarıçapı 4.7 birim: 1101 px (köşegen) / 4.7
DUZ = {16: (884, 1866, 978, 1928), 32: (904, 1878, 957, 1913)}      # ölçek -> yamanın levhadaki penceresi (uzakta geniş ve kaba, yakında dar ve ince)
class Yama:
    def __init__(s, ad, k, x0, y0, d, mil): s.ad, s.k, s.x0, s.y0, s.mil, s.d, s.j = ad, k, x0, y0, mil, [d], {}; s.h, s.w = d[1].shape[:2]; s.en, s.boy = s.w/k, s.h/k
def keskin(u, r=7, g=2.0, tur=2):
    """kenarı büyütmeden keskinleştirir: sonuç yerel en küçük ve en büyük değerin dışına taşmaz (hale yok)"""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
    for _ in range(tur): a, b = cv2.erode(u, k), cv2.dilate(u, k); u = np.clip(u+g*(u-cv2.GaussianBlur(u, (0, 0), r*.55)), a, b)
    return u
@functools.lru_cache(4)
def _deri(kb):
    """gözün çevresindeki deri, kb px/birim: çizgiler keskin, yüzey pürüzsüz, üstünde minenin ince tanesi (önçarpımlı BGRA 0..255, ek, kenar payı)"""
    p = parca('p_priamos_bas'); k0, R, E = p.d[0]; x0, y0, x1, y1 = DUZ[kb]; f = lambda v, o: int(round((v-o)*k0)); s = (slice(f(y0, p.y0), f(y1, p.y0)), slice(f(x0, p.x0), f(x1, p.x0))); q = kb/k0; w, h = int((x1-x0)*kb), int((y1-y0)*kb); r = np.random.default_rng(5)
    A = R[s].copy(); C = cv2.bilateralFilter(np.ascontiguousarray(A[..., :3]), 9, 26, 3.2); A = np.dstack([C, A[..., 3]]).astype(f32); R = cv2.resize(A, (w, h), interpolation=cv2.INTER_CUBIC); E = cv2.resize(E[s].astype(f32), (w, h), interpolation=cv2.INTER_CUBIC); n_ = 5 if q > 3 else 3; R0 = cv2.GaussianBlur(R, (0, 0), .22*kb/4); R = np.dstack([keskin(np.ascontiguousarray(R[..., i]), n_*2-1, 1.6, 2) for i in range(4)]); g = R0[..., 1]; kn = cv2.morphologyEx(cv2.GaussianBlur(g, (0, 0), .10*kb), cv2.MORPH_GRADIENT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(.55*kb) | 1,)*2)); kn = np.clip((kn-34)/40, 0, 1); kn = cv2.GaussianBlur(kn, (0, 0), .15*kb)[..., None]; R = R0*(1-kn)+R*kn
    n = sum(a*cv2.resize(cv2.GaussianBlur(r.normal(size=(int(h/s_)+3, int(w/s_)+3)).astype(f32), (0, 0), .8), (w, h), interpolation=cv2.INTER_CUBIC) for s_, a in ((1.6, 1.), (4, .9), (11, .8), (40, .7))); n /= n.std(); L = R[..., :3].mean(2)/255; R[..., :3] *= (1+n*.021*np.clip(L*2, .3, 1))[..., None]
    a = np.minimum(np.minimum(np.arange(w), np.arange(w)[::-1])[None], np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]).astype(f32)/(5*kb); a = np.clip(a, 0, 1); a = a*a*(3-2*a); return np.clip(R, 0, 255), np.clip(E, 0, 255), a[..., None]
@functools.lru_cache(5)
def _gozlu(kb, bx, by, ki, dolu, parilti):
    """boyanmış göz yaması; bakış ve kırpma aynıysa yeniden boyanmaz"""
    R0, E0, pay = _deri(kb); R, E = R0.copy(), E0.copy(); x0, y0, _, _ = DUZ[kb]; p = Yama('kg', kb, x0, y0, (kb, R, E), PRIAMOS['boyun'])
    if kb == 16: goz_boya(R, E, p, kb, PRIAMOS['uzak'], (bx, by), ki, dolu*.7, .25*dolu, parilti*.45, 6)
    goz_boya(R, E, p, kb, PRIAMOS['yakin'], (bx, by), ki, dolu, .35*dolu, parilti, 5); p.d = [(kb, np.clip(R*pay+.5, 0, 255).astype(np.uint8), np.clip(E*pay+.5, 0, 255).astype(np.uint8))]; return p
def _bas_yeri(bas, nefes): r, dx, dy = PO._donus('priamos', bas); m = PRIAMOS['boyun']; return (m[0]+dx, m[1]+dy-1.1*nefes), r+.006*nefes*(1 if r >= 0 else -1), m
def bebek(kam, bakis=(1., 0.), bas=0., nefes=0., goz_='yakin'):
    """göz bebeğinin ekran yeri (1080p px) ve yarıçapı (px)"""
    G = PRIAMOS[goz_]; (X, Y), r, m = _bas_yeri(bas, nefes); c, s = math.cos(r), math.sin(r); x, y = G['merkez'][0]+bakis[0]*G['rx']-m[0], G['merkez'][1]+bakis[1]*G['ry']-m[1]; X, Y = X+x*c-y*s, Y+x*s+y*c; return (X-kam[0])*kam[2]+960, (Y-kam[1])*kam[2]+540, G['r']*kam[2]
def bebek_dunya(bakis=(1., 0.), bas=0., nefes=0.): x, y, _ = bebek((0, 0, 1.), bakis, bas, nefes); return x-960, y-540      # dünya biriminde yeri (kameranın hedefi)
def ic_kam(kam, ic0, bakis, bas=0., nefes=0.):
    """gözün içindeki dünyanın bu karedeki kamerası"""
    ex, ey, _ = bebek(kam, bakis, bas, nefes); z = ic0[2]*kam[2]/ZTAM; return ic0[0]+(960-ex)/z, ic0[1]+(540-ey)/z, z
def _aciklik(kam, X, Y, r, m, G, ki, by):            # kapakların arası (ekran maskesi): üst kapağın kirpik çizgisi bebeği örter
    n = 48; z = kam[2]*S; ust, alt, kap = [pegri(G[q], n) for q in ('ust', 'alt', 'kapali')]; ke = float(np.clip(1-(1-ki)*(1-.40*max(0., by))*(1+.10*max(0., -by)), -.12, 1)); u = ust*(1-ke)+kap*ke; t = np.linspace(0, 1, n); u = u+np.column_stack([np.zeros(n), np.interp(t, *G['kirpik'])*.30]); P = np.vstack([u, alt[::-1]])-m; c, s = math.cos(r), math.sin(r); P = np.stack([(X+P[:, 0]*c-P[:, 1]*s-kam[0])*z+W/2, (Y+P[:, 0]*s+P[:, 1]*c-kam[1])*z+H/2], 1); o = np.zeros((H, W), np.uint8); cv2.fillPoly(o, [np.round(np.clip(P, -20000, 20000)*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return (cv2.GaussianBlur(o, (0, 0), max(.6, min(6., .08*z))) if z > 7 else o).astype(f32)*f32(1/255)
def kral_goz(K, kam, bakis=(1., 0.), kirp=0., ic=None, ic0=None, dolu=0., bas=0., nefes=0., cam=1., yama_=True, sicak=0., uzak=True, **kw):
    """portrenin ÜSTÜNE çağrılır (kam: levha birimi, portre ile aynı). cam: bebeğin camsı kenarı ve parıltısı (içine girerken 0'a iner); sicak: gözün akına vuran altın ışık; uzak: öteki göz de aynı şeyi yansıtsın"""
    F, E_ = K; G = PRIAMOS['yakin']; (X, Y), r, m = _bas_yeri(bas, nefes); ki = 1-(1-kirp)*(1-.10*dolu); tam = kam[2] >= ZTAM*.97; bakis = (round(bakis[0], 2), round(bakis[1], 2)); ki = round(ki, 2)
    if yama_ and not tam and kam[2]*S > 5: koy(K, _gozlu(32 if kam[2] > 40 else 16, *bakis, ki, round(dolu, 2), 0. if ic else 1.), X, Y, kam, rot=r, **kw)
    if ic is None or ki > .97: return K
    Fi, Ei = ic(ic_kam(kam, ic0, bakis, bas, nefes)); g = cam
    for ad in (('yakin', 'uzak') if uzak and kam[2] < 40 else ('yakin',)):
        ex, ey, R_ = bebek(kam, bakis, bas, nefes, ad); ex, ey, R_ = ex*S, ey*S, max(1e-3, R_*S); a0, b0, a1, b1 = (0, 0, W, H) if tam else (max(0, int(ex-R_*1.9)-3), max(0, int(ey-R_*1.9)-3), min(W, int(ex+R_*1.9)+4), min(H, int(ey+R_*1.9)+4))
        if a1-a0 < 3 or b1-b0 < 3: continue
        sl = (slice(b0, b1), slice(a0, a1)); x_, y_ = xx[sl]-ex, yy[sl]-ey; d = np.sqrt(x_*x_+y_*y_)/R_; mk = np.clip((1-d)*R_/max(1.2, .035*R_)+.3, 0, 1); f_, e_ = Fi, Ei
        if ad == 'uzak': qx, qy, qr = bebek(kam, bakis, bas, nefes); q = PRIAMOS['uzak']['r']/PRIAMOS['yakin']['r']; M = np.float32([[q, 0, ex-qx*S*q], [0, q, ey-qy*S*q]]); f_, e_ = [cv2.warpAffine(v, M, (W, H), flags=cv2.INTER_AREA) for v in (Fi, Ei)]
        if not tam: mk = mk*_aciklik(kam, X, Y, r, m, PRIAMOS[ad], ki, bakis[1])[sl]
        kub = (1-g*(.10+.72*np.clip((d-.45)/.55, 0, 1)**1.6))*(1-g*.25*np.clip(-y_/R_, 0, 1)); kub = kub*(.62 if ad == 'uzak' else 1); mk = mk[..., None]; f, e = F[sl], E_[sl]; f *= 1-mk; f += f_[sl]*(mk*kub[..., None]); e *= 1-mk; e += e_[sl]*mk
        if g > .02:                                  # camsı parıltı (sol üst) ve alttan ince yansıma: küre gibi dursun
            u, v = x_+.52*R_, y_+.56*R_; q = np.exp(-((u*.80+v*.60)/(.24*R_+.1))**2-((-u*.60+v*.80)/(.105*R_+.1))**2); q = np.clip(q*2.2-.55, 0, 1)*.42; al = np.exp(-((d-.86)/.05)**2)*np.clip(y_/R_-.25, 0, 1); f += (((q*(.62 if ad == 'yakin' else .34)+al*.20)*g)[..., None]*mk)*np.array((1., .97, .94), f32)
        if sicak > 0: ku = np.clip(1.9-d, 0, 1)*(d > 1)*sicak; f += (f*ku[..., None])*np.array((-.35, .02, .28), f32)
    return K
# ---------- yakın planda ustanın kalemi: kapak çizgisi, kıvrım, tarama (her yakınlıkta keskin; ekran çizgisi)
KOYU = (.092, .068, .083)
@functools.lru_cache(1)
def _tarama():
    """durağan çizgiler: [(noktalar, kalınlık, uç payı)] levha birimi"""
    r = np.random.default_rng(11); G = PRIAMOS['yakin']; alt = pegri(G['alt'], 90); L = []; e = lambda P, w, uc=(.12, .12), n=26: L.append((pegri(np.array(P, float)+r.normal(0, .04, (len(P), 2)), n), w, uc))
    e([(912.2, 1899.2), (914.6, 1903.0), (918.6, 1906.6), (924.2, 1909.1), (930.4, 1909.9), (935.4, 1908.9)], .46, (.05, .1)); e([(908.2, 1900.6), (911.4, 1905.8), (916.2, 1910.4), (922., 1913.6)], .40, (.05, .15)); e([(905.6, 1903.4), (908.6, 1908.8), (913., 1914.)], .28, (.1, .2))      # göz altı kıvrımları
    for a, b, c in (((913.2, 1895.4), (909.6, 1893.2), (905.2, 1892.2)), ((912.9, 1896.6), (909., 1896.2), (904.4, 1896.6)), ((913., 1897.8), (909.8, 1899.), (906.2, 1901.2))): e([a, b, c], .24, (.5, .05), 16)      # dış köşe
    for i in range(58):                              # alt kapağın altı: sık, ince, kısa gölge taraması
        u = .07+.86*i/57+r.normal(0, .003); q = alt[int(u*89)]; g = math.sin(math.pi*u); h = (.55+.95*g)*(.85+.3*r.random()); e([q+(0, .72), q+(-.30*(.5-u), .72+h*.5), q+(-1.1*(.5-u), .72+h)], .072+.02*r.random(), (.7, .03), 8)
    for i in range(26):                              # göz altı kıvrımının içi
        u = i/25; x = 913.4+21*u; y = 1905.5+4.5*math.sin(math.pi*min(1, u*1.05)*.62); e([(x, y), (x+.7, y+1.1), (x+1.0, y+1.9+.5*r.random())], .085+.02*r.random(), (.5, .03), 8)
    B = pegri([(943.4, 1884.), (944.9, 1891.), (945.4, 1898.), (944.2, 1905.), (944.8, 1911.)], 60); e([B[0], B[15], B[30], B[45], B[59]], .36, (.1, .1))      # burnun yanı ve ondan sağa içbükey gölge
    for i in range(36): q = B[4+int(i*51/35)]; w = 2.4+1.3*math.sin(i*.21+.4); e([q+(.12, 0), q+(w*.5, .35), q+(w, .35+.25*r.random())], .10+.03*r.random(), (.8, .03), 9)
    return L
def _ek(kam, P, X, Y, r, m): c, s = math.cos(r), math.sin(r); Q = np.asarray(P, np.float64)-m; z = kam[2]*S; return np.stack([(X+Q[:, 0]*c-Q[:, 1]*s-kam[0])*z+W/2, (Y+Q[:, 0]*s+Q[:, 1]*c-kam[1])*z+H/2], 1)
def goz_cizgi(K, kam, by=0., kirp=0., dolu=0., bas=0., nefes=0., altin=0., t=0., a=1.):
    """kral_goz'den SONRA. altin 0..1: altın masalın ışığı, yalnız kapağın alt kenarında, ıslak çizgide ve elmacıkta ince parıltı (ten mine beyazı kalır)"""
    a = a*float(sg(kam[2], 11, 24))
    if a <= .01 or kam[2] >= ZTAM*.97: return K
    F, E = K; G = PRIAMOS['yakin']; (X, Y), r, m = _bas_yeri(bas, nefes); ki = 1-(1-kirp)*(1-.10*dolu); z = kam[2]*S; e_ = lambda P: _ek(kam, P, X, Y, r, m); n = 72; ust, alt, kap, kiv = [pegri(G[q], n) for q in ('ust', 'alt', 'kapali', 'kivrim')]; ke = float(np.clip(1-(1-ki)*(1-.40*max(0., by))*(1+.10*max(0., -by)), -.12, 1)); u = ust*(1-ke)+kap*ke; v = np.linspace(0, 1, n); tit = 1+.10*np.sin(v*23+1)*np.sin(v*9.7)
    for P, w, uc in _tarama(): cizgi(F, e_(P), w*z*(1+.12*np.sin(np.linspace(0, 7, len(P)))), KOYU, a*.86, uc=uc)
    cizgi(F, e_(kiv), (.26+.46*np.sin(math.pi*v)**.8)*z*tit, KOYU, a*.92, uc=(.2, .2))
    for i in range(52):                              # kapağın üstünde kıvrımdan inen tarama: iki yanda sık, ortada yok
        q = i/51
        if .30 < q < .66: continue
        j = int(q*(n-1)); d = u[j]-kiv[j]; b = .30+.30*abs(q-.48)*2; P = kiv[j]+d*np.linspace(.04, b, 8)[:, None]+np.array((.5*(.5-q), 0))*np.linspace(0, 1, 8)[:, None]**2*2; cizgi(F, e_(P), (.095+.02*math.sin(i*5.1))*z, KOYU, a*.80, uc=(.7, .03))
    Wk = np.interp(v, *G['kirpik'])*tit; P = u-np.column_stack([np.zeros(n), Wk*.18]); cizgi(F, e_(P), Wk*z, KOYU, a, uc=(1., .6)); cizgi(F, e_(alt+(0, .16)), np.interp(v, (0, .2, .55, .85, 1), (.55, .62, .52, .46, .3))*z*tit, KOYU, a*.90, uc=(.5, .5))
    cizgi(F, e_(P[4:-4]-np.column_stack([np.zeros(n-8), Wk[4:-4]*.30])), Wk[4:-4]*.10*z, (.30, .25, .28), a*.55, uc=(.1, .1))      # kapak çizgisinin sırtında mine parlaması
    if altin > 0:
        g = altin*a*(.90+.10*math.sin(t*5.3)); A_ = np.zeros((H, W, 3), f32); al = (.30, .72, 1.)
        for Q, w, k in ((u[int(n*.30):int(n*.97)]+(0, .34+.10), np.linspace(.06, .26, int(n*.97)-int(n*.30)), 1.), (alt[int(n*.42):int(n*.95)]-(0, .34), .15, .85), (pegri([(914.4, 1908.6), (919.2, 1911.2), (925., 1912.7), (931., 1912.6)], 40), .15, .70), (pegri([(911.4, 1910.4), (915.2, 1913.2), (919.6, 1914.8)], 30), .11, .55), (kiv[int(n*.52):int(n*.93)]+(0, .50), .12, .60)):
            cizgi(A_, e_(Q), np.broadcast_to(w, (len(Q),))*z, al, k, uc=(.02, .05))
        q = cv2.GaussianBlur(cv2.resize(A_, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), max(1., .32*z/4)); F += (A_*1.05+cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR)*.55)*g
    return K
# ---------- kalabalık: gerçek levhadan kesik başlar, üstünde oynayan göz
# ad: (yakın göz (x, y, en, dönme°), uzak göz ya da None, profil mi)   hepsi sağa bakan başlar
KISI = {'l_kisi_09': ((927.5, 2792.5, 27, -24), (958.5, 2785, 17, -22), 0), 'l_kisi_10': ((1029, 2724, 23, -30), None, 1), 'l_kisi_11': ((1208, 2758, 28, -22), (1237, 2749, 18, -20), 0), 'l_kisi_12': ((1048, 3005, 23, -42), None, 1),
        'l_kisi_15': ((2366, 3074.5, 24, 2), None, 1), 'l_kisi_18': ((2763, 3066, 27, 34), (2786, 3089, 17, 40), 0), 'l_kisi_19': ((2903, 3094, 27, 14), (2931, 3107, 17, 18), 0), 'l_kisi_04': ((2123.5, 1856, 27, 6), (2156, 1864, 18, 10), 0)}
def _tarif(kaynak, x, y, en, don, ayna=False):
    G = PRIAMOS[kaynak] if kaynak != 'profil' else PO.SINON['goz']; P = np.array(G['ust']+G['alt']); c = np.array([(P[:, 0].min()+P[:, 0].max())/2, (P[:, 1].min()+P[:, 1].max())/2]); s = en/np.ptp(P[:, 0]); a = math.radians(don); f = np.array((-1., 1.)) if ayna else np.array((1., 1.)); D = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    T = lambda Q: ((np.asarray(Q, np.float64)-c)*f*s) @ D+(x, y); q = {k: T(G[k])[::-1 if ayna else 1] for k in ('ust', 'alt', 'kapali', 'kivrim')}; m = T([G['merkez']])[0]; q.update(merkez=tuple(m), rx=G['rx']*s*1.05, ry=G['ry']*s*1.15, r=G['r']*s*1.04, yassi=G.get('yassi', 0), kirpik=G['kirpik']); return q
@functools.lru_cache(None)
def _temiz_bas(ad, us=1):
    """başın kopyası, eski gözleri deriyle kapatılmış"""
    a = ad+'_bas' if os.path.exists(f'{KLASOR}/{ad}_bas.png') else ad; p = parca(a); k0, R, E = p.d[0]; k = k0*us; R = cv2.resize(R.astype(f32), None, fx=us, fy=us, interpolation=cv2.INTER_CUBIC); E = cv2.resize(E.astype(f32), None, fx=us, fy=us, interpolation=cv2.INTER_CUBIC); R = np.clip(R, 0, 255); h, w = R.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(f32); X, Y = X/k+p.x0, Y/k+p.y0; r = np.random.default_rng(2)
    for g in KISI[ad][:2]:
        if g is None: continue
        x, y, en, don = g; c, s = math.cos(math.radians(don)), math.sin(math.radians(don)); u, v = ((X-x)*c+(Y-y)*s)/en, (-(X-x)*s+(Y-y)*c)/en; d = np.sqrt((u/.62)**2+(v/.36)**2); L = R[..., :3].mean(2); hal = (d > 1.) & (d < 1.7) & (R[..., 3] > 250) & (L > 118); renk = np.median(R[hal][:, :3], 0) if hal.sum() > 60 else np.array((165, 158, 162), f32); m = np.clip((1.12-d)/.30, 0, 1)*(R[..., 3]/255); m = (m*m*(3-2*m))[..., None]*.94; n = cv2.GaussianBlur(r.normal(size=(h, w)).astype(f32), (0, 0), 1.2)[..., None]*9; R[..., :3] = R[..., :3]*(1-m)+(renk*(.97-.10*np.clip(-v*2, 0, 1)[..., None])+n)*m; E *= 1-m
    return a, k, p, R, E
@functools.lru_cache(60)
def _kisi_gozlu(ad, bx, by, kirp, sas):
    a, k, p, R0, E0 = _temiz_bas(ad); R, E = R0.copy(), E0.copy(); q = Yama(a, k, p.x0, p.y0, (k, R, E), p.mil); yk, uz, prof = KISI[ad]
    for g, src in ((uz, 'uzak'), (yk, 'profil' if prof else 'yakin')):
        if g is None: continue
        G = _tarif(src, g[0], g[1], g[2]*(1+.06*sas), g[3], bool(prof)); goz_boya(R, E, q, k, G, (bx, by), kirp-.12*sas, 0, 0, .8, 4)
    d = []; R, E, kk = np.clip(R, 0, 255), np.clip(E, 0, 255), k
    while min(R.shape[:2]) > 40: d.append((kk, (R+.5).astype(np.uint8), (E+.5).astype(np.uint8))); R, E, kk = cv2.resize(R, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(E, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), kk/2
    q.d = d; return q
def kisi_bas(K, ad, x, y, kam, sc=1., rot=0., bakis=(1., 0.), kirp=0., sas=0., ayna=False, sx=1., **kw):
    """x,y: boynun yeri (kam birimi). bakis ekrana göre (sağ +); ayna olunca kendisi çevirir"""
    b = (round((-bakis[0] if ayna else bakis[0])*12)/12, round(bakis[1]*12)/12); return koy(K, _kisi_gozlu(ad, *b, round(kis(kirp)*8)/8, round(sas*3)/3), x, y, kam, sc=sc, rot=rot, sx=sx, ayna=ayna, **kw)
# ---------- genç adam: dudakları gerçekten kapanan portre
def sinon(K, kam, bakis=(-1., 0.), kirp=0., agiz=0., bas=0., nefes=0., gulus=0., kapa=1., **kw):
    """portre.sinon ile aynı, ama ağzı kapalıyken dudaklar birbirine değer (kapa 1). Konuşurken kapa kendiliğinden açılır"""
    f = PO.yuz_sinon(bakis, kirp, agiz, 0., gulus); q = kapa*(1-min(1., agiz*3.5))
    def f2(R, E, p, k):
        f(R, E, p, k)
        if q > .02:
            M = pegri(PO.SINON['hat'], 40)
            def alan(X, Y): y0 = np.interp(X.ravel(), M[:, 0], M[:, 1]).reshape(X.shape).astype(f32)-.75; v = Y-y0; d = -3.05*q*PO.yum(v, 0, 1.3)*(1-PO.yum(v, 3.2, 21.))*(1-PO.yum(X, 1202.5, 1212.)); return d*0, d
            PO.buk(R, E, p, k, (1174, 1974, 1216, 2008), alan)
    return PO._kur(K, 'sinon', [('p_sinon_govde', None, (1256, 2008-1.7*nefes), 0., {}), PO._bas('sinon', 'p_sinon_bas', f2, bas, nefes, None)], 960, 540, 720, kam, 0., False, kw)
