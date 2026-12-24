"""164v'nin (eşik ve Kassandra) oynayan parçaları. Koordinatlar 164v dünya birimi; K = levha('164v_z').ciz(kam) (figürsüz) ya da levha('164v').
Yüz ayarı her işlevde aynı: bakis=(bx,by) -1..1, sağ/aşağı +, BIZ=(0,0) izleyiciye; None = baskıdaki bakış. kirp 0 açık..1 kapalı. agiz 0 kapalı..1 haykırış. kas 1 olağan, 1.6 çatık.
  kisi(K, ad, kam, t, x, y, bakis, kirp, agiz, bas, bas_rot, egil, ...)   canlı figür (gövde + varsa ayrı baş), oyun.kisi ile aynı anahtarlar
  yuz(K, ad, kam, bakis, kirp, agiz)       yalnız başı/figürü levhadaki KENDİ yerine koyar: 164v üstünde yakın planda göz, ağız oynatmak ve netlik için
  kassandra(K, x, y, boy, ...)             yakın portre (portre.sinon ile aynı düzen; kam verilirse levhadaki yerinde)
  kassandra_yuru(K, kam, t, x, y, ...)     yürüyen boy: etek savrulur, baş ayrı
  at(K, kam, ..., bakis, kirp, bas, ac, gozler)   at; ac: kapak 0 kapalı, AR levhadaki aralık, 1 sonuna dek açık
  teker(K, n, kam, aci), araba(K, kam, yol, dx, dy), at_arabali(K, kam, t, dx, dy, yol, ...)   yol: gidilen yol (birim), tekerlekler ona göre döner
  sarki(t, no)                             şarkı söyleyen ağız 0..1      ip_uclari                 ipin bağlanacağı noktalar"""
import json, math, functools, numpy as np, cv2
from motor import *
import motor, oyun as O, kass_yuz as KY, kass_at as KA
BIZ = (0., 0.); AR = .216      # AR: levhadaki aralık (bir parmak)
YUZLU = functools.lru_cache(None)(lambda ad: json.load(open(f'{KLASOR}/{ad}_t.json'))['yuz'] if os.path.exists(f'{KLASOR}/{ad}_t.json') else [])
class Gec:
    """koy()'un kabul ettiği, tek düzeyli parça"""
    def __init__(s, p, d): s.__dict__.update({q: getattr(p, q) for q in ('ad', 'k', 'x0', 'y0', 'h', 'w', 'mil', 'en', 'boy', 'j')}); s.d = [d]
@functools.lru_cache(None)
def _taban(ad):
    """boş yüz + yüz maskesi piramidi: [(k, renk 0..1, maske)]"""
    im = cv2.imread(f'{KLASOR}/{ad}_t.png', -1).astype(f32)/255; j = json.load(open(f'{KLASOR}/{ad}_t.json')); k = j['olcek']; o = []; C, M = im[..., :3], im[..., 3]
    while True:
        o.append((k, C, M))
        if min(M.shape) < 24: break
        C = cv2.resize(C, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); M = cv2.resize(M, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k*.5
    return j['x0'], j['y0'], o
@functools.lru_cache(400)
def _yuzlu(ad, i, ayar):
    p = parca(ad); k, R, E = p.d[i]; x0, y0, T = _taban(ad)
    if i >= len(T): return p
    kt, C, M = T[i]; ox, oy = int(round((x0-p.x0)*k)), int(round((y0-p.y0)*k)); h, w = min(M.shape[0], R.shape[0]-oy), min(M.shape[1], R.shape[1]-ox)
    if h < 4 or w < 4: return p
    F = C[:h, :w].copy(); f = KY.Firca(F, p.x0+ox/k, p.y0+oy/k, k)
    for y, b, kr, ag, ks in ayar:
        if y == 'at': KY.at_goz(f, *KY.AT_GOZ[0], *(b or (.55, .15)), kr, False, None); KY.at_goz(f, *KY.AT_GOZ[1], *(b or (.55, .15)), kr, True, None, False)
        else: KY.yuz_ciz(f, y, 'oyun', b, kr, ag, ks)
    m = M[:h, :w, None]; R, E = R.copy(), E.copy(); sl = (slice(oy, oy+h), slice(ox, ox+w)); r = R[sl].astype(f32); r[..., :3] = r[..., :3]*(1-m)+np.clip(F, 0, 1)*255*m*(r[..., 3:]/255); R[sl] = (r+.5).astype(np.uint8); return Gec(p, (k, R, E))
def yuzlu(ad, olcek, bakis=None, kirp=0., agiz=None, kas=None, tek=None):
    """ad parçasının verilen yüz ayarıyla boyanmış hâli. olcek: ekran pikseli/birim. tek: {yüz: dict(bakis=..)} kalabalık parçada yüz yüz ayar"""
    Y = YUZLU(ad); p = parca(ad)
    if not Y or (bakis is None and not kirp and agiz is None and kas is None and not tek): return p
    i = 0
    for j, d in enumerate(p.d):
        if d[0] >= olcek*.98: i = j
    q = lambda v, n: None if v is None else round(float(v)*n)/n; A = []
    for y in Y:
        u = dict(bakis=bakis, kirp=kirp, agiz=agiz, kas=kas, **{}); u.update((tek or {}).get(y, {})); b = u['bakis']; A.append((y, None if b is None else (q(b[0], 20), q(b[1], 20)), q(u['kirp'], 12), q(u['agiz'], 16), q(u['kas'], 10)))
    return _yuzlu(ad, i, tuple(A))
def yuz(K, ad, kam, bakis=None, kirp=0., agiz=None, kas=None, tek=None, bas_rot=0., **kw):
    """levha('164v') üstünde yakın plan: ad 'c_cocuk_4_bas', 'c_priamos_bas', 'c_kassandra_bas', 'c_adam_2'... kendi yerinde, istenen bakışla"""
    p = yuzlu(ad, kam[2]*motor.S, bakis, kirp, agiz, kas, tek); return koy(K, p, kam=kam, rot=bas_rot, **kw)
def sarki(t, no=0, hiz=1., guc=1.):
    """şarkı söyleyen ağız: hece hece, her çocukta biraz ayrı"""
    u = t*hiz*2.35+no*.37; a = abs(math.sin(math.pi*u))**.7; b = .55+.45*math.sin(u*.71+no*1.9); return guc*max(.06, min(.85, a*(.30+.50*b)))
def kisi(K, ad, kam, t, x=None, y=None, sc=1., rot=0., egil=0., bas=0., bas_rot=0., yuk=0., tohum=None, nefes=1., ayna=False, ziplama=0., ek=(), bakis=None, kirp=None, agiz=None, kas=None, tek=None, a=1., ton=None, golge=0., bul=0., celenk=None, **kw):
    """oyun.kisi'nin yüzü de oynayanı. celenk=(x,y): boyna geçmiş çelenk, parçanın kendi yerindeki boyun dibi (Kassandra için BOYUN_DIBI). kirp=None: kendiliğinden doğal kırpar. Döner: (hx, hy, dönme) başın mili"""
    p = parca(ad); th = O.hash_(ad) if tohum is None else tohum; X0, Y0 = p.mil; X = X0 if x is None else x; Y = (Y0 if y is None else y)-ziplama; s_ = -1 if ayna else 1; P, Q = O.omurga(p, t, egil*s_, bas*s_, nefes, th, yuk=yuk*s_, ek=ek); kirp = O.kirpma(t, th) if kirp is None else kirp; z = kam[2]*motor.S*sc; bk = None if bakis is None else (bakis[0]*s_, bakis[1]); ayri = O.var(ad+'_bas'); g = p if ayri else yuzlu(ad, z, bk, kirp, agiz, kas, tek)
    koy(K, g, X, Y, kam, sc=sc, rot=rot, ayna=ayna, a=a, ton=ton, golge=golge, bul=bul, kukla=(P, Q), **kw)
    if not ayri: return X, Y, rot
    if celenk: cx, cy, ca = O.tasi(P, Q, *celenk); dx, dy = (cx-X0)*sc*s_, (cy-Y0)*sc; c, s = math.cos(rot), math.sin(rot); koy(K, 'c_celenk_on', X+dx*c-dy*s, Y+dx*s+dy*c, kam, sc=sc, rot=rot+ca*s_, a=a, ton=ton, golge=.35, gx=2, gy=5, gb=5)
    b = parca(ad+'_bas'); hx, hy, ha = O.tasi(P, Q, *b.mil); dx, dy = (hx-X0)*sc*s_, (hy-Y0)*sc; c, s = math.cos(rot), math.sin(rot); HX, HY = X+dx*c-dy*s, Y+dx*s+dy*c; r = rot+(-ha if ayna else ha)+bas_rot+nefes*.012*gur(t, th+5, .7)
    koy(K, yuzlu(ad+'_bas', z, bk, kirp, agiz, kas, tek), HX, HY, kam, sc=sc, rot=r, ayna=ayna, a=a, ton=ton, golge=golge*.6, bul=bul); return HX, HY, r
# ---------------------------------------------------------------- Kassandra
BOYUN_DIBI = (751, 1074)
KASS = dict(kutu=(700, 984, 812, 1126), orta=(764, 1036))
def kassandra(K, x=960, y=540, boy=760, bakis=(-.15, .05), kirp=0., agiz=0., kas=1., bas=0., rot=0., kam=None, ayna=False, el=False, celenk=False, **kw):
    """yakın portre: x,y yüzün ortası (1080p ekran), boy: saç tepesinden göğse (px). kam verilirse levhadaki yerinde ve büyüklüğünde. bas: başın eğimi (radyan, + sağa)"""
    ad, B = 'c_kassandra', 'c_kassandra_bas'; mx, my = KASS['orta']; s_ = -1 if ayna else 1
    if kam is None: kam_, sc = (960., 540., 1.), boy/(KASS['kutu'][3]-KASS['kutu'][1])
    else: kam_, sc = kam, 1.
    c, s = math.cos(rot), math.sin(rot); bk = None if bakis is None else (bakis[0]*s_, bakis[1])
    def Yer(px, py):
        if kam is not None: return px, py
        u, v = (px-mx)*sc*s_, (py-my)*sc; return x+u*c-v*s, y+u*s+v*c
    r0 = rot if kam is None else 0.
    for a_, r in ((ad, 0.), (B, bas*s_)): p = parca(a_); koy(K, p if a_ == ad else yuzlu(a_, kam_[2]*motor.S*sc, bk, kirp, agiz, kas), *Yer(*p.mil), kam_, sc=sc, rot=r0+r, ayna=ayna, **kw); a_ == ad and celenk and koy(K, 'c_celenk_on', *Yer(*BOYUN_DIBI), kam_, sc=sc, rot=r0, golge=.35, gx=2, gy=5, gb=5)
    if el: p = parca('c_kassandra_el'); koy(K, p, *Yer(*p.mil), kam_, sc=sc, rot=r0, ayna=ayna, **kw)
    return K
def kassandra_yuru(K, kam, t, x, y, sc=1., adim=1., yon=-1, bakis=(-.5, 0.), kirp=None, agiz=0., kas=1.2, savrul=1., itil=0., bas_rot=0., **kw):
    """yürüyen boy. x,y: ayağının bastığı yer. yon -1: sola yürür (aynalanır, eteği sağa sürünür). adim: adım hızı çarpanı (0 durur). itil: omuz çarpması -1..1"""
    f = t*2.15*adim; hop = abs(math.sin(math.pi*f)); s = math.sin(math.pi*f); g = 1. if adim > 0 else 0.; p = parca('c_kassandra'); E = [((560, 1398), (-9*savrul*g*(.5+.5*math.sin(2*math.pi*f*.5-.9)), -2.5*hop*g)), ((600, 1370), (-6*savrul*g*(.5+.5*math.sin(2*math.pi*f*.5-.5)), -2*g*hop)), ((690, 1330), (3.5*g*s, 0)), ((790, 1340), (-3.*g*s, 0)), ((742, 1396), (0, 0))]
    return kisi(K, 'c_kassandra', kam, t, x, y, sc=sc, ayna=yon < 0, egil=.035*g+.10*itil*(-1 if yon < 0 else 1), bas=.02*s*g-.10*itil, bas_rot=bas_rot, ziplama=2.4*hop*g*sc, ek=E, bakis=bakis, kirp=kirp, agiz=agiz, kas=kas, nefes=1.6, **kw)
# ---------------------------------------------------------------- at, kapak, araba
def _ceviri(ad, x, y, sc, rot):
    """parçanın kendi noktasından dünyaya"""
    X0, Y0 = parca(ad).mil; X = X0 if x is None else x; Y = Y0 if y is None else y; c, s = math.cos(rot)*sc, math.sin(rot)*sc; return lambda px, py: (X+(px-X0)*c-(py-Y0)*s, Y+(px-X0)*s+(py-Y0)*c)
def koy4(K, ad, kam, S4, D4, a=1., ton=None):
    """parçadaki dört dünya noktasını (S4) dört dünya noktasına (D4) götüren perspektif"""
    p = parca(ad); F, E = K; X, Y, z = kam; z = z*S; d = p.d[0]; en = np.linalg.norm(np.subtract(D4[2], D4[0]))/max(1e-6, np.linalg.norm(np.subtract(S4[2], S4[0])))
    for c in p.d:
        if c[0] >= z*en*.98: d = c
    k, R, Ek = d; s = ((np.array(S4, f32)-(p.x0, p.y0))*k).astype(f32); q = ((np.array(D4, np.float64)-(X, Y))*z+(W/2, H/2)).astype(f32); M = cv2.getPerspectiveTransform(s, q); h, w = R.shape[:2]; C = cv2.perspectiveTransform(np.array([[[0, 0], [w, 0], [w, h], [0, h]]], f32), M)[0]; x0, y0 = np.maximum(np.floor(C.min(0)).astype(int)-2, 0); x1, y1 = np.minimum(np.ceil(C.max(0)).astype(int)+3, (W, H))
    if x1-x0 < 2 or y1-y0 < 2: return K
    M = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]], np.float64) @ M; r = cv2.warpPerspective(R, M, (int(x1-x0), int(y1-y0)), flags=cv2.INTER_LINEAR).astype(f32)/255*a; e = cv2.warpPerspective(Ek, M, (int(x1-x0), int(y1-y0)), flags=cv2.INTER_LINEAR).astype(f32)/255*a; al = r[..., 3:]; c = r[..., :3]*(1 if ton is None else np.asarray(ton, f32)); f = F[y0:y1, x0:x1]; f *= 1-al; f += c; g = E[y0:y1, x0:x1]; g *= 1-al; g += e; return K
_k = lambda u, v: tuple(float(q) for q in KA.ara(np.array(float(u)), np.array(float(v))))
KOSE = [_k(0, 0), _k(KA.UC, 0), _k(KA.UC, 1), _k(0, 1)]; TAM = [_k(0, 0), _k(1, 0), _k(1, 1), _k(0, 1)]; DELIK_ORTA = _k(.5, .5)
def kapak(K, kam, ac=AR, yer=None, gozler=0., bakis=(-.3, .1), kirp=0., delik=True):
    """karın kapağı: soldaki menteşeden dışa açılır. yer: at()'ın döndürdüğü çevirici. gozler 0..1: açıklıkta iki çift göz"""
    yer = yer or (lambda a, b: (a, b)); th = math.radians(115)*max(0., ac); t0 = math.acos(KA.UC); g = math.sin(th)-math.sin(t0)*min(1, th/t0); D = []
    if delik: P = parca('c_at_delik'); q = [(P.x0, P.y0), (P.x0+P.en, P.y0), (P.x0+P.en, P.y0+P.boy), (P.x0, P.y0+P.boy)]; koy4(K, 'c_at_delik', kam, q, [yer(*v) for v in q])
    if gozler > 0:
        F, E = K
        for (u, v), en, tk in (((.40, .34), 8.6, 0), ((.60, .66), 7.8, 1)):
            for du, e in ((-.125, en), (.125, en*.92)): px, py = yer(*_k(u+du, v)); X, Y = (px-kam[0])*kam[2]+960, (py-kam[1])*kam[2]+540; goz((F, E), X, Y, e*kam[2], bakis, kirp, a=gozler, acik=.60, kas=0, ustkapak=(.055, .045, .055), ak=(.86, .86, .88))
    for i, v in ((0, 0.), (3, 1.)):
        h, f = np.array(KOSE[i]), np.array(TAM[1 if i == 0 else 2]); w = f-h; L = np.hypot(*w); e = h+w*math.cos(th)+np.array((.20, .26))*L*g; m = (np.array(TAM[1])+np.array(TAM[2]))/2; e = m+(np.array((.20, .26))*L*g)+w*(math.cos(th)-1)+(e-(m+np.array((.20, .26))*L*g+w*(math.cos(th)-1)))*(1+.22*g); D.append((h, e))
    D4 = [yer(*D[0][0]), yer(*D[0][1]), yer(*D[1][1]), yer(*D[1][0])]; ic = math.cos(th) < 0; koy4(K, 'c_at_kapak_ic' if ic else 'c_at_kapak', kam, KOSE, D4, ton=None if ic else (1-.16*g,)*3); return K
def at(K, kam, x=None, y=None, sc=1., rot=0., bakis=None, kirp=0., bas=0., ac=AR, gozler=0., celenk=1., golge=0., t=None, **kw):
    """at (arabasız). x,y: mil (330,1262) nereye gelecek. bas: başın dönüşü (radyan, - yukarı, + aşağı; sınır ±.10). bakis: (.55,.15) baskıdaki, BIZ izleyici. Döner: yer(px,py) atın noktasının dünyadaki yeri"""
    yer = _ceviri('c_at_govde', x, y, sc, rot); koy(K, 'c_at_govde', x, y, kam, sc=sc, rot=rot, golge=golge, **kw); kapak(K, kam, ac, yer, gozler); b = parca('c_at_bas'); X, Y = yer(*b.mil); r = rot+bas; koy(K, yuzlu('c_at_bas', kam[2]*motor.S*sc, bakis, kirp), X, Y, kam, sc=sc, rot=r, **kw)
    if celenk > 0: c, s = math.cos(r)*sc, math.sin(r)*sc; p = parca('c_at_celenk'); dx, dy = p.mil[0]-b.mil[0], p.mil[1]-b.mil[1]; koy(K, p, X+dx*c-dy*s, Y+dx*s+dy*c, kam, sc=sc, rot=r+(0 if t is None else .02*gur(t, 3)), a=celenk, golge=.3, gx=2, gy=5, gb=5)
    return yer
TEKER = {1: (321.5, 1356.5, 33., 51., .35), 2: (521.5, 1169., 25., 42.5, 1.45), 3: (62., 1353., 31., 49.5, 2.5)}
def teker(K, n, kam, aci=0., dx=0., dy=0., sc=1., rot=0.):
    """n. tekerlek (1 ön, 2 sağ arka, 3 sol). aci: dönme (radyan); basık görünümü bozulmadan döner"""
    cx, cy, rx, ry, a0 = TEKER[n]; aci = aci+a0; koy(K, f'c_teker_{n}_yan', cx+dx, cy+dy, kam, sc=sc, rot=rot); c, s = math.cos(aci), math.sin(aci); M = np.array([[rx/ry*c, -rx/ry*s], [s, c]]); f = math.atan2(M[1, 0], M[0, 0]); U = np.array([[math.cos(f), math.sin(f)], [-math.sin(f), math.cos(f)]]) @ M; return koy(K, f'c_teker_{n}', cx+dx, cy+dy, kam, sc=sc, rot=f+rot, sx=U[0, 0], sy=U[1, 1], egim=U[0, 1]/U[1, 1])
def araba(K, kam, yol=0., dx=0., dy=0., golge=.0, tekerler=True):
    """araba + dönen tekerlekler. yol: gidilen yol (birim, sağa +)"""
    m = parca('c_araba').mil; koy(K, 'c_araba', m[0]+dx, m[1]+dy, kam, golge=golge)
    if tekerler: [teker(K, n, kam, yol/TEKER[n][3], dx, dy) for n in (2, 3, 1)]
    return K
def at_arabali(K, kam, t=0., dx=0., dy=0., yol=None, salla=0., **kw):
    """at arabanın üstünde. dx,dy: baskıdaki yerinden kayma; yol verilmezse dx. salla: öne/arkaya yaslanma (radyan; at() anahtarları geçer: bakis, kirp, bas, ac, gozler, celenk). Döner: at çeviricisi"""
    araba(K, kam, dx if yol is None else yol, dx, dy); m = parca('c_at_govde').mil; return at(K, kam, m[0]+dx, m[1]+dy, rot=salla, t=t, **kw)
SIRA = ['c_kalabalik_arka', 'c_kalabalik_on', 'c_cocuk_10', 'c_cocuk_9', 'c_cocuk_8', 'c_cocuk_7', 'c_cocuk_6', 'c_cocuk_5', 'c_cocuk_4', 'c_cocuk_3', 'c_cocuk_2', 'c_cocuk_1']      # baskıdaki üst üste binme: arkadan öne
def kalabalik(K, kam, t, sarki_=0., bakis=None, salla=1., dx=0., dy=0., haric=(), ayar=None):
    """baskıdaki çocuk kalabalığı, herkes yerinde ve ayrı zamanda oynar. sarki_: 0..1 şarkının gücü; ayar: {'c_cocuk_4': dict(bakis=.., agiz=.., bas_rot=..)} kişiye özel"""
    for j, ad in enumerate(SIRA):
        if ad in haric: continue
        m = parca(ad).mil; ev = 'kalabalik' in ad; tek = {y: dict(agiz=sarki(t, j*3+i, guc=sarki_)) for i, y in enumerate(YUZLU(ad))} if ev else None; w = dict(bakis=bakis, agiz=sarki(t, j, guc=sarki_) if sarki_ > 0 and not ev else (0. if sarki_ <= 0 else None), tek=tek if sarki_ > 0 else None, egil=salla*(.008 if ev else .030)*math.sin(t*2.1+j*1.7), bas_rot=0 if ev else salla*.055*math.sin(t*2.6+j*2.3), ziplama=0 if ev else salla*sarki_*2.2*abs(math.sin(t*4.2+j*1.1))); w.update((ayar or {}).get(ad, {})); kisi(K, ad, kam, t, m[0]+dx, m[1]+dy, **w)
    return K
IP_UCLARI = dict(boyun=(470, 800), boyun_arka=(404, 806), gogus=(484, 905), on_bacak=(417, 1101), oglanin_beli=(479, 1046), omuz_8=(572, 650))      # at/ip bağlantı noktaları (164v birimi); at oynarsa yer(...) ile çevir
if __name__ == '__main__': pass
