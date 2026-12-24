"""D'nin kalabalığı ve küçük oyunları.
  adam(K, no, kam, t, ...)      kalabalıktan biri (l_kisi_NO): gövde + baş; nefes, irkilme, baş çevirme
  flama(F, x, y, sc, u, t, ..)  ad şeridi: arkasından açılıp dalgalanır
  yer_golge, kapi_ac, maske     temas karanlığı; arkadaki küçük kapı; ekran maskesi"""
from motor import *
import oyun as O
try: from s_E_yuz import yuz as _eyuz, T as EYUZ, DUZ, IF, kar      # E sahnesinin oynayan yüzleri: kalabalık iki sahnede aynı kişiler
except Exception: _eyuz, EYUZ, DUZ, IF, kar = None, {}, {}, {}, None
UC, KOK = np.array((2134., 2874.)), np.array((3104., 1800.)); BOYM = float(np.hypot(*(KOK-UC)))      # saplanan mızrağın levhadaki ucu ve sapının sonu
EKS = (KOK-UC)/BOYM; IC = 40.; GIR = UC+EKS*IC                                                      # sapın yönü (uçtan köke); ucun içeride kalan boyu; girdiği nokta
@functools.lru_cache(None)
def hafif(ad, k=2.):
    """kesiğin gereğinden büyük düzeylerini atar (kalabalık D'de yakına gelmez): bellek dörtte bire iner"""
    p = Parca(ad)
    while len(p.d) > 1 and p.d[1][0] >= k: p.d.pop(0)
    return p
def yer_golge(F, kam, x, y, rx, ry, a=.5):
    X, Y, z = kam; q = z*S; cx, cy, r, s = (x-X)*q+W/2, (y-Y)*q+H/2, rx*q, ry*q; x0, y0, x1, y1 = max(0, int(cx-2.2*r)), max(0, int(cy-2.2*s)), min(W, int(cx+2.2*r)+1), min(H, int(cy+2.2*s)+1)
    if x1-x0 > 1 and y1-y0 > 1 and a > 0: F[y0:y1, x0:x1] *= (1-a*np.exp(-(((xx[y0:y1, x0:x1]-cx)/r)**2+((yy[y0:y1, x0:x1]-cy)/s)**2)*1.4))[..., None]
# ---------- kalabalık
def gorunur(p, kam, dx, dy, sc=1., pay=60.):
    X, Y, z = kam; rx, ry = 960/z+pay, 540/z+pay; mx, my = p.mil; a, b, c, d = mx+dx+(p.x0-mx)*sc, my+dy+(p.y0-my)*sc, mx+dx+(p.x0+p.en-mx)*sc, my+dy+(p.y0+p.boy-my)*sc; return a < X+rx and c > X-rx and b-150*sc < Y+ry and d > Y-ry
def adam(K, no, kam, t, dx=0., dy=0., sc=1., egil=0., bas=0., bas_rot=0., yuk=0., bas_ayna=False, bas_sx=1., ayna=False, k=2., on='l_kisi_', golge=.35, ifade=None, nefes=1., **kw):
    """levhadaki yerinden (dx,dy) kaymış kişi. egil/bas/bas_rot radyan (sağa +). ifade: s_E_yuz sözlüğü (yüzü olanlarda gözü, kaşı, ağzı oynatır; bakış parçanın kendi yönünde)"""
    ad = on+no; p = hafif(ad, k)
    if not gorunur(p, kam, dx, dy, sc): return None
    q = kam[2]*S*sc; yz = _eyuz(no, ifade, q) if ifade is not None and no in EYUZ else None; tek = not O.var(ad+'_bas')
    s = -1 if ayna else 1; th = O.hash_(ad); X0, Y0 = p.mil; X, Y = X0+dx, Y0+dy; P, Q = O.omurga(p, t, egil*s, bas*s, nefes, th, yuk=yuk*s); koy(K, yz if tek and yz is not None else p, X, Y, kam, sc=sc, ayna=ayna, sx=bas_sx if tek else 1., golge=golge, kukla=(P, Q), **kw)
    if not tek:
        b = yz or hafif(ad+'_bas', k); hx, hy, ha = O.tasi(P, Q, *b.mil); koy(K, b, X+(hx-X0)*sc*s, Y+(hy-Y0)*sc, kam, sc=sc, rot=ha*s+bas_rot+nefes*.012*gur(t, th+5, .7), sx=bas_sx, ayna=ayna != bas_ayna, golge=golge*.6, **kw)
    return X, Y
# ---------- maske, açılan kapı
def maske(kam, P, yum=0.):
    X, Y, z = kam; q = z*S; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.asarray(P, np.float64)-(X, Y))*q+(W/2, H/2))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
KAPI = [(3281, 2440), (3281, 2160), (3285, 2130), (3295, 2100), (3310, 2083), (3350, 2075), (3390, 2075), (3410, 2080), (3425, 2090), (3436, 2120), (3446, 2180), (3450, 2240), (3450, 2440)]
def kapi_ac(K, kam, ac):
    """rahibin arkasındaki küçük kapının iki kanadı içeri açılır: ardı karanlık"""
    if ac <= 0: return
    X, Y, z = kam; q = z*S; m = maske(kam, KAPI); x, y, w, h = cv2.boundingRect(m)
    if w < 3 or h < 3: return
    sl = (slice(y, y+h), slice(x, x+w)); a = m[sl].astype(f32)[..., None]/255; XL, XR = (3281-X)*q+W/2, (3450-X)*q+W/2; or_ = (XL+XR)/2; k = max(.02, 1-ac*.86); gx, gy = xx[sl], yy[sl]; sol = gx < or_; sx = np.where(sol, XL+(gx-XL)/k, XR-(XR-gx)/k); ic = np.where(sol, sx < or_, sx > or_); v = np.clip(np.where(sol, (sx-XL)/(or_-XL), (XR-sx)/(XR-or_)), 0, 1); sy = gy-(gy-(2262-Y)*q-H/2)*.10*ac*v
    f = cv2.remap(K[0], sx.astype(f32), sy.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)*(1-.45*ac*v)[..., None]*1.25; d = np.array((.075, .045, .045), f32)*(1-.5*np.clip((gy-(2300-Y)*q-H/2)/(150*q), -1, 1))[..., None]; o = np.where(ic[..., None], f, d); K[0][sl] = K[0][sl]*(1-a)+o*a; K[1][sl][..., 0] *= 1-a[..., 0]*(~ic)
# ---------- ad şeridi: flama gibi açılır
def flama(F, x, y, sc, u, t, rot=-.08, dal=1., a=1., ad='sD_serit_laocoon'):
    """x,y: şeridin bağlandığı sol uç (1080p px), sc: px/birim (şerit 366x76 birim); u 0..1 açılma (sağa doğru sökülür, ucunda rulo); dal: dalgalanma"""
    if u <= 0 or a <= 0: return F
    p = parca(ad); q = sc*S; d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    k, R = d[0], d[1]; g0 = q/k; w, h = 366*q, 76*q; c, n = math.cos(rot), math.sin(rot); L = w*u; ru = max(3., h*.17*(1-.45*u)); pay = int(h*.55); P = np.array([(0, -h/2), (w+2*ru, -h/2), (0, h/2), (w+2*ru, h/2)]); ex, ey = x*S+P[:, 0]*c-P[:, 1]*n, y*S+P[:, 0]*n+P[:, 1]*c; x0, y0, x1, y1 = max(0, int(ex.min())-pay), max(0, int(ey.min())-pay), min(W, int(ex.max())+pay), min(H, int(ey.max())+pay)
    if x1-x0 < 2 or y1-y0 < 2: return F
    gx, gy = xx[y0:y1, x0:x1]-x*S, yy[y0:y1, x0:x1]-y*S; X, Y = gx*c+gy*n, -gx*n+gy*c; v = X/max(1., w); zf = np.clip(v*2.6, 0, 1); f1, f2 = v*5.4-t*8.5, v*12.-t*13; dg = dal*h*(.20*np.sin(f1)*zf+.05*np.sin(f2)*zf); eg = dal*(np.cos(f1)*zf+.35*np.cos(f2)*zf); sx = X-dal*h*.05*np.sin(f1+.8)
    mx, my = (sx/q-p.x0)*k-.5, ((Y-dg)/q+38-p.y0)*k-.5; o = cv2.remap(R, mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(f32)/255
    if u < .999: o = o*np.clip(L-X, 0, 1)[..., None]
    f = F[y0:y1, x0:x1]; al = o[..., 3:]*a; g = cv2.GaussianBlur(np.roll(al[..., 0], (int(9*S), int(6*S)), (0, 1)), (0, 0), 7*S)[..., None]; f *= 1-g*.5; f *= 1-al; f += o[..., :3]*(1+.17*eg)[..., None]*a
    if u < .999:      # henüz sökülmemiş rulo: silindir, iki yanında kara çizgi
        v = (X-L)/ru; e = np.clip((h*.485-np.abs(Y-dg+v*v*h*.012))+.5, 0, 1); w_ = np.clip((1-np.abs(v))*ru+.5, 0, 1)*e; go = (.44+.52*np.sqrt(np.clip(1-(v+.38)**2/1.9, 0, 1)))[..., None]*np.array((.935, .93, .95), f32); cz = np.clip(1.4*max(1., q*.8)-(1-np.abs(v))*ru, 0, 1)+np.clip(np.abs(Y-dg)-h*.485+1.4*max(1., q*.8), 0, 1); go = go*(1-np.clip(cz, 0, 1)[..., None]*.88); f *= 1-w_[..., None]*a; f += go*w_[..., None]*a
    return F
