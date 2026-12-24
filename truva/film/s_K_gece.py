"""Gece dünyasının ortak araçları (K ve N sahneleri): 166r zemini, tek tek sönen pencereler, bekçi, gölgedeki genç adam, sıcak ışık.
Dünya birimi 166r baskısı. K = zemin(kam, yan) ile başla; sonra koy(..)lar, isik(..), en son hale(..)."""
from motor import *
import ay, ates, portre, json, oyun as O
SICAK = np.array((.30, .66, 1.), f32); AYR = np.array((1.06, .93, .82), f32)
PEN = ay.pencereler(); NP = len(PEN); PEN = PEN+[(x-w/2, y-h/2, w, h, .9) for x, y, w, h in json.load(open(os.path.join(KLASOR, 'sK_pencere.json')))]      # ilk 40'ı baskıda yanan, gerisi aynı baskının başka pencereleri
_r = np.random.default_rng(11).random(len(PEN)); SIRA = sorted(range(len(PEN)), key=lambda i: PEN[i][1]+260*_r[i])      # sönme sırası: tepeden meydana, biraz serpilmiş
RANK = [SIRA.index(i) for i in range(len(PEN))]
def T_(kam, x, y): X, Y, z = kam; return (x-X)*z*S+W/2, (y-Y)*z*S+H/2
def yanma(t, t0, t1, sure=.16, us=1.):
    """her pencere için 1 (yanıyor) .. 0 (söndü); t0..t1 arasında SIRA ile söner. sönmeden önce bir an parlar"""
    n = len(PEN); o = []
    for i in range(n):
        s = t0+(t1-t0)*(RANK[i]/(n-1))**us; u = (t-s)/sure; o.append(1. if u <= 0 else 0. if u >= 1 else (1+.5*math.sin(math.pi*min(1, u*2.2)))*(1-u*u*(3-2*u)))
    return o
def zemin(kam, yan=None, guc=1.7):
    """166r_z (kulesi örtülü); yan: pencere başına 0..1. None: hepsi sönük"""
    K = levha('166r_zs').ciz(kam)
    if yan is not None and max(yan) > 0:
        B = levha('166r_z').ciz(kam); T, z = ay._ek(kam); m = np.zeros((H, W), f32)
        for (x, y, a, b, g), v in zip(PEN[:NP], yan):
            if v <= 0: continue
            X0, Y0 = T(x-9, y-9); X1, Y1 = T(x+a+9, y+b+9); X0, Y0, X1, Y1 = max(0, int(X0)), max(0, int(Y0)), min(W, int(X1)+1), min(H, int(Y1)+1)
            if X1 > X0 and Y1 > Y0: m[Y0:Y1, X0:X1] = np.maximum(m[Y0:Y1, X0:X1], v)
        m = m[..., None]; K = (K[0]+(B[0]-K[0])*m*guc, K[1]+(B[1]-K[1])*np.minimum(m, 1))
    if yan is not None:
        F, E = K
        for (x, y, a, b, g), v in zip(PEN[NP:], yan[NP:]):
            if v <= .01: continue
            X0, Y0 = T_(kam, x, y); X1, Y1 = T_(kam, x+a, y+b); u0, v0, u1, v1 = max(0, int(X0)-1), max(0, int(Y0)-1), min(W, int(X1)+2), min(H, int(Y1)+2)
            if u1 <= u0 or v1 <= v0: continue
            gx, gy = xx[v0:v1, u0:u1]+.5, yy[v0:v1, u0:u1]+.5; m = np.clip(np.minimum(np.minimum(gx-X0, X1-gx), np.minimum(gy-Y0, Y1-gy))+.5, 0, 1)*min(1., v); q = np.clip((gy-Y0)/max(1., Y1-Y0), 0, 1)[..., None]; f = F[v0:v1, u0:u1]; f *= 1-m[..., None]; f += m[..., None]*(np.array((.16, .52, .96), f32)*(1-q)+np.array((.55, .90, 1.), f32)*q)*max(1., v)
    koy(K, 'sK_yama2', kam=kam); return koy(K, 'sK_yama', kam=kam)
@functools.lru_cache(1)
def at_ardi():
    """atın arkasında kalan pencereler (at kendi yerindeyken ışıkları üstüne taşmasın)"""
    p = parca('g_at_kapali'); al = p.d[0][1][..., 3]; o = []
    for x, y, a, b, g in PEN: i, j = int((y+b/2-p.y0)*p.k), int((x+a/2-p.x0)*p.k); o.append(0 <= i < p.h and 0 <= j < p.w and al[i, j] > 100)
    return o
def hale(F, kam, yan, g=1., r=5.):
    """yanan pencerelerin çevresindeki sıcak ışık: küçük ekranda da seçilsin"""
    X, Y, z = kam
    for (x, y, a, b, gg), v, gz in zip(PEN, yan, at_ardi()):
        if v <= .01 or gz: continue
        px, py = (x+a/2-X)*z+960, (y+b/2-Y)*z+540
        if -60 < px < 1980 and -60 < py < 1140: isik_noktasi(F, px, py, r+1.9*z, .52*g*v, (.20, .56, 1.))
    return F
def isik(F, kam, L, ay_=.85, taban=AYR):
    """ay ışığı altındaki resme sıcak ışık döker. L: [(x, y, yarıçap, güç)] dünya birimi"""
    X, Y, z = kam; z *= S; G = np.zeros((H//4, W//4), f32); gx, gy = xx[::4, ::4][:H//4, :W//4], yy[::4, ::4][:H//4, :W//4]
    for x, y, r, g in L:
        if g <= 0: continue
        dx, dy = (gx-((x-X)*z+W/2))/(r*z), (gy-((y-Y)*z+H/2))/(r*z*.86); G += g/(1+(dx*dx+dy*dy)*1.6)**1.6
    G = cv2.resize(G, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]; F *= (taban*ay_*np.clip(1-.35*G, .4, 1)+SICAK*G*1.5); return F
# ---------- gece nöbetçisi (162v'den; ateş sepetli sırığının yerini mızrak aldı)
BK = .43      # 166r meydanındaki boyu
MIZ_BOY, MIZ_YER = 232., 1.615      # mızrağın boyu (166r birimi) ve yerde yatarkenki açısı (dikeyden sola, radyan)
def mizrak(K, kam, x, y, aci, boy=MIZ_BOY, ton=1., golge=.5):
    """nöbetçinin mızrağı. (x,y): dibin yeri (dünya); aci: dikeyden SOLA radyan (0 dik, 1.57 yatık). Haç okunmasın diye siperi yok."""
    F, E = K; X, Y, z = kam; q = z*S; d = np.array((-math.sin(aci), -math.cos(aci))); n = np.array((-d[1], d[0])); o = np.array((x, y)); T = lambda P: (np.asarray(P, np.float64)-(X, Y))*q+(W/2, H/2); L = lambda a, b: T(np.array([o+d*boy*u for u in np.linspace(a, b, 24)]))
    if golge > 0: cizgi(F, L(0, .97)+(5*S, 9*S), 5.2*q, (0, 0, 0), golge*.55, uc=(.8, .5))
    cizgi(F, L(0, .90), 4.9*q, (.075, .058, .066), 1., uc=(.8, 1)); cizgi(F, L(.004, .90), 3.1*q, np.array((.20, .42, .62), f32)*ton, 1., uc=(.8, 1)); cizgi(F, L(.004, .90)+n*.75*q, 1.1*q, np.array((.52, .74, .90), f32)*ton, .9, uc=(.6, .8))
    for u in (.845, .868, .891): cizgi(F, T([o+d*boy*u-n*2.5, o+d*boy*u+n*2.5]), 1.7*q, (.075, .058, .066), 1.)
    B = o+d*boy*.90; P = np.array([B-n*2.1, B-n*5.4+d*7.5, B-n*4.4+d*14, B+d*30, B+n*4.4+d*14, B+n*5.4+d*7.5, B+n*2.1]); D = lambda Q, r: _cok(F, T(Q), r); D(B+(P-B)*1.16-d*1.2, (.075, .058, .066)); D(P, np.array((.80, .74, .72), f32)*ton); D(np.vstack([P[3:], [B]]), np.array((.98, .93, .90), f32)*ton); cizgi(F, T([B, B+d*27]), .9*q, (.075, .058, .066), .85); return T([o+d*boy*1.02])[0]
def _cok(F, P, renk):
    x0, y0, x1, y1 = max(0, int(P[:, 0].min())-2), max(0, int(P[:, 1].min())-2), min(W, int(P[:, 0].max())+3), min(H, int(P[:, 1].max())+3)
    if x1-x0 < 2 or y1-y0 < 2: return
    m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)[..., None]/255; f = F[y0:y1, x0:x1]; f *= 1-m; f += m*np.asarray(renk, f32)
def bekci(K, kam, t, x, y, sc=BK, ayna=False, egil=0., bas=0., kirp=0., alev=1., adim=0., nefes=1., ton=None, golge=.45, bakis=None, a=1., miz=MIZ_YER):
    """gece nöbetçisi. x,y: ayak. egil/bas radyan (+ sağa). adim: yürüyüş evresi. miz: elinden kaymış mızrağın açısı (None: çizme; varsayılan: yerde yatıyor, N sahnesinde de öyle). Döner: elinin dünya yeri"""
    p = parca('sK_nobetci'); yon = -1 if ayna else 1; s = math.sin(adim*2*math.pi); hop = abs(math.sin(adim*2*math.pi))*7*(adim != 0); P, Q = O.omurga(p, t, egil*yon, bas*yon, nefes, 3, ek=()); M = p.mil
    if miz is not None: mizrak(K, kam, x-(845-758)*sc*yon, y-3+2*float(sg(miz, .9, 1.6)), miz*yon, ton=1. if ton is None else float(np.mean(ton)))
    X, Y, z = kam; ex, ey = (x-X)*z*S+W/2, (y-3-Y)*z*S+H/2; r = 34*sc/.43*z*S; x0, x1, y0, y1 = max(0, int(ex-r*1.6)), min(W, int(ex+r*1.6)), max(0, int(ey-r*.45)), min(H, int(ey+r*.5))
    if x1-x0 > 2 and y1-y0 > 2: K[0][y0:y1, x0:x1] *= (1-.62*np.exp(-((xx[y0:y1, x0:x1]-ex)/r)**2*1.7-((yy[y0:y1, x0:x1]-ey)/(r*.24))**2*1.4))[..., None]      # ayak dibindeki temas karanlığı
    koy(K, p, x, y-hop*sc, kam, sc, rot=.030*s*(adim != 0), ayna=ayna, golge=golge*.6, gx=5, gy=5, gb=8, ton=ton, kukla=(P, Q), a=a)
    def yer(px, py): u, v, _ = O.tasi(P, Q, px, py); c, d = math.cos(.030*s*(adim != 0)), math.sin(.030*s*(adim != 0)); u, v = (u-M[0])*sc*yon, (v-M[1])*sc; return x+u*c-v*d, y-hop*sc+u*d+v*c
    ex, ey = yer(865., 1006.); e = ((ex-X)*z+960, (ey-Y)*z+540); en = 13.5*sc*z
    if kirp > 0: goz_kapa(K, *e, en, kirp, yon, egil+bas)
    return yer(745., 1140.)
def alevli(K, kam, x, y, t, boy=40., g=1., ruzgar=0., hal=.5, tohum=4):
    """meşale alevi (ates.mesale) + kendi ışığı: ortası parlar, çevresine sıcak ışık taşar. x,y: ateşin dibi, dünya birimi"""
    if g <= .02: return
    F, E = K; X, Y, z = kam; px, py = (x-X)*z+960, (y-Y)*z+540; b = boy*z; x0, x1 = max(0, int((px-b*.9)*S)), min(W, int((px+b*.9)*S)); y0, y1 = max(0, int((py-b*1.7)*S)), min(H, int((py+b*.25)*S)); isik_noktasi(F, px, py-b*.42, b*.62, hal*g, (.10, .36, .90))
    if x1-x0 < 3 or y1-y0 < 3: return
    f = F[y0:y1, x0:x1]; e = f.copy(); ates.mesale(K, kam, x, y, t, boy=boy, isik=0., a=min(1., g*1.8), ruzgar=ruzgar, tohum=tohum); m = np.clip(np.abs(f-e).max(2)*9, 0, 1); m = cv2.GaussianBlur(m, (0, 0), max(.5, .02*b*S))[..., None]; v = np.clip(1.15-np.abs((yy[y0:y1, x0:x1]/S-(py-b*.38))/(b*.75)), .25, 1.)[..., None]; f *= 1+m*(.25+.55*v); f += m*v*np.array((.015, .13, .20), f32)
    isik_noktasi(F, px, py-b*.30, b*.17, .55*g, (.42, .80, 1.))
def goz_kapa(K, x, y, en, k, yon=1, rot=0., ten=(.86, .85, .90), koyu=(.12, .09, .11)):
    """çizgi yüzde göz kapağı: ten rengi oval, altında kirpik yayı (1080p pikseli)"""
    F, E = K; r = max(1., en*S*.62); X, Y = x*S, y*S; R = int(r*2.4)+3; x0, y0, x1, y1 = max(0, int(X)-R), max(0, int(Y)-R), min(W, int(X)+R), min(H, int(Y)+R)
    if x1-x0 < 2 or y1-y0 < 2: return
    c, s = math.cos(rot), math.sin(rot); dx, dy = xx[y0:y1, x0:x1]-X, yy[y0:y1, x0:x1]-Y; u, v = (dx*c+dy*s)/r, (-dx*s+dy*c)/(r*.72); d = np.sqrt(u*u+v*v); m = (np.clip((1-d)*r*.8+.5, 0, 1)*min(1., k*1.4))[..., None]; f = F[y0:y1, x0:x1]; f *= 1-m; f += m*np.array(ten, f32)*(.92-.10*np.clip(v, -1, 1))[..., None]
    q = np.linspace(-.92, .92, 16); P = np.stack([q, .30+.34*(1-q*q)], 1)*(r, r*.72); P = np.stack([X+P[:, 0]*c-P[:, 1]*s, Y+P[:, 0]*s+P[:, 1]*c], 1); cizgi(F, P, max(1., r*.22), koyu, min(1., k*1.4), uc=(.4, .4))
# ---------- genç adam: gerçek levhadaki gövdesi + portre başı, istenen dünyada istenen boyda
ORT = portre.SINON['orta']
def _po(): x, y, k = portre.yeri('sinon', portre.SINON['orta'], 960, 540, 1000.); return 1000./k      # portre boyu / birim
BOYB = _po()
def genc(K, kam, x, y, sc, bakis=(-1., 0.), kirp=0., agiz=0., bas=0., ton=(.62, .50, .44), govde=True, a=1., maske=None, t=0., koyu=.80):
    """x,y: yüz ortasının dünya yeri; sc: dünya birimi / gerçek levha birimi (.26 ~ 166r'de insan boyu)"""
    X, Y, z = kam; q = z*sc
    if govde: koy(K, 'l_sinon_govde', x+(1262-ORT[0])*sc, y+(2690-ORT[1])*sc, kam, sc, ton=np.array(ton, f32)*.8, a=a, maske=maske, dolu=((.022, .026, .018), koyu))      # gövdesi gölgede: elleri artık bağlı değil, kesikteki ip görünmesin
    portre.sinon(K, (x-X)*z+960, (y-Y)*z+540, BOYB*q, bakis=bakis, kirp=kirp, agiz=agiz, bas=bas, ton=ton, a=a, maske=maske); return K
def surlu(kam):
    """kapı duvarının arkasında kalan yer (duvar bize daha yakın)"""
    X, Y, z = kam; P = np.array([(-300, 300), (1500, 300), (760, 1110), (705, 1152), (607, 1231), (596, 1236), (596, 1500), (-300, 1500)], np.float64); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((P-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return m.astype(f32)/255
def yuz_eni(kam, sc): return 78*sc*kam[2]
