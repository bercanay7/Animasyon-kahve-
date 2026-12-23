"""D'nin oyuncuları.
  lao(K, kam, t, x, y, sc, ...)      rahip bütün boy: koşar, durur, gerilir, atar. Döner: dict(el, uc, yuz) dünya yerleri
  rahip(K, x, y, boy, ...)           rahibin portresi (ekran konumu) + elindeki mızrak ayrı açıyla
  mizrak_el(K, kam, hx, hy, sc, rot, tut)   mızrak, 'tut' birim ucundan tutulan yeri (hx,hy)'de
  adam(K, no, kam, t, ...)           kalabalıktan biri (l_kisi_NO): gövde + baş; nefes, irkilme, baş çevirme
  sopa_kol(K, x, y, sc, rot, ...)    alttan kalkan yumruk ve sopa (ekran konumu)
  flama(F, s, x, y, b, u, t, ...)    ad şeridi: arkasından açılıp dalgalanır
  yer_golge, kapi_ac, ustu"""
from motor import *
import oyun as O, portre as PO
from portre import TARIF
AYAK, OMUZ, EL, BOYUN = (3240., 2872.), (2946., 2300.), (2770., 2185.), (3040., 2262.); LK = TARIF['laokoon']; UC, KOK = np.array((2134., 2874.)), np.array((3104., 1800.)); BOYM = float(np.hypot(*(KOK-UC)))
@functools.lru_cache(None)
def hafif(ad, k=2.):
    """kesiğin gereğinden büyük düzeylerini atar (kalabalık D'de yakına gelmez): bellek dörtte bire iner"""
    p = Parca(ad)
    while len(p.d) > 1 and p.d[1][0] >= k: p.d.pop(0)
    return p
def yer_golge(F, kam, x, y, rx, ry, a=.5):
    X, Y, z = kam; q = z*S; cx, cy, r, s = (x-X)*q+W/2, (y-Y)*q+H/2, rx*q, ry*q; x0, y0, x1, y1 = max(0, int(cx-2.2*r)), max(0, int(cy-2.2*s)), min(W, int(cx+2.2*r)+1), min(H, int(cy+2.2*s)+1)
    if x1-x0 > 1 and y1-y0 > 1 and a > 0: F[y0:y1, x0:x1] *= (1-a*np.exp(-(((xx[y0:y1, x0:x1]-cx)/r)**2+((yy[y0:y1, x0:x1]-cy)/s)**2)*1.4))[..., None]
def mizrak_el(K, kam, hx, hy, sc=1., rot=0., tut=938., **kw):
    """rot: levhadaki duruşa göre dönme (0: ucu sola aşağı). tut: ucundan tutulan yere uzaklık. Döner: ucun yeri"""
    p = parca('l_mizrak'); h0 = UC+(KOK-UC)*tut/BOYM; c, s = math.cos(rot)*sc, math.sin(rot)*sc; d = np.array(p.mil)-h0; e = UC-h0; koy(K, p, hx+d[0]*c-d[1]*s, hy+d[0]*s+d[1]*c, kam, sc=sc, rot=rot, **kw); return hx+e[0]*c-e[1]*s, hy+e[0]*s+e[1]*c
def dik(rot_uc):
    """ucun baktığı yön (radyan, ekranda 0 sağ, +pi/2 aşağı) -> mizrak_el rot değeri"""
    return rot_uc-math.atan2(*(UC-KOK)[::-1])
LP = np.array([(3060, 2850), (3240, 2872), (3425, 2850), (3095, 2640), (3345, 2640), (3110, 2460), (3290, 2440), (3040, 2330), (3235, 2260), (3100, 2190), (2950, 2300)], np.float64)
def lao(K, kam, t, x=3240., y=2872., sc=1., ayna=False, rot=0., egil=0., etek=0., kalk=0., kol=0., miz=None, tut=938., bas_rot=0., bakis=(-1., 0.), kirp=0., agiz=None, nefes=1., golge=.35, yerg=.45, **kw):
    """x,y: ayağının yeri. egil: gövde (radyan, sağa +). etek: eteğin savrulması (birim). kalk: yerden yükseklik (dünya birimi). kol: kolun levhadakine göre dönmesi. miz: mızrağın dönmesi (None: elinde yok)"""
    s = -1 if ayna else 1; u = np.clip((2872-LP[:, 1])/690, 0, 1); th = egil*s*(.12+.95*u); d = LP-AYAK; c, n = np.cos(th), np.sin(th); Q = np.stack([AYAK[0]+d[:, 0]*c-d[:, 1]*n, AYAK[1]+d[:, 0]*n+d[:, 1]*c], 1); Q[:, 0] += etek*s*(1-u)**1.6; Q[:3, 1] -= abs(etek)*np.array((.02, .0, .02)); Q[7:, 1] -= nefes*2.4*math.sin(t*2.3)
    cr, sr = math.cos(rot), math.sin(rot)
    def yer(p): a, b = (p[0]-AYAK[0])*sc*s, (p[1]-AYAK[1])*sc; return x+a*cr-b*sr, y-kalk+a*sr+b*cr
    if yerg > 0: yer_golge(K[0], kam, x+(6*s)*sc, y+4*sc, (185+kalk*.1)*sc, 34*sc, yerg*math.exp(-kalk/(260*sc+1)))
    ox, oy, oa = O.tasi(LP, Q, *OMUZ); bx, by, ba = O.tasi(LP, Q, *BOYUN); ka = (oa+(kol or 0))*s+rot; OX, OY = yer((ox, oy)); v = np.array(EL)-OMUZ; v[0] *= s; HX, HY = OX+(v[0]*math.cos(ka)-v[1]*math.sin(ka))*sc, OY+(v[0]*math.sin(ka)+v[1]*math.cos(ka))*sc; R = dict(el=(HX, HY), omuz=(OX, OY))
    if miz is not None: R['uc'] = mizrak_el(K, kam, HX, HY, sc, miz, tut, golge=golge*.7, **kw)
    if kol is not None: koy(K, hafif('l_laokoon_kol_bos'), OX, OY, kam, sc=sc, rot=ka, ayna=ayna, golge=golge, **kw)
    p = hafif('l_laokoon_govde'); X, Y = yer(p.mil); koy(K, p, X, Y, kam, sc=sc, rot=rot, ayna=ayna, golge=golge, kukla=(LP, Q), **kw)
    BX, BY = yer((bx, by)); r = ba*s+rot+bas_rot; PO.bas(K, 'laokoon', BX, BY, kam, sc, r, bakis, kirp, agiz, True, ayna=ayna, golge=golge*.5, **kw); R['yuz'] = (BX-30*s*sc, BY-80*sc); return R
def p2e(P, x, y, boy):      # portrenin dünya noktası -> ekran (1080p px), px/birim
    q = boy/(LK['kutu'][3]-LK['kutu'][1]); return x+(P[0]-LK['orta'][0])*q, y+(P[1]-LK['orta'][1])*q, q
EKR = (960., 540., 1.)
def rahip(K, x, y, boy, kol=0., miz=0., tut=938., **kw):
    """portre + mızrak (ekran konumu). kol None: kol yok. miz None: mızrak yok. Döner: mızrağın ucu (ekran)"""
    uc = None; ek = {a: kw[a] for a in ('bul', 'ton', 'a', 'golge') if a in kw}
    if kol is not None and miz is not None: X, Y, q = p2e(OMUZ, x, y, boy); c, s = math.cos(kol), math.sin(kol); vx, vy = EL[0]-OMUZ[0], EL[1]-OMUZ[1]; uc = mizrak_el(K, EKR, X+(vx*c-vy*s)*q, Y+(vx*s+vy*c)*q-1.7*kw.get('nefes', 0)*q, q, miz, tut, **ek)
    PO.laokoon(K, x, y, boy, kol=kol, mizrak=False, **kw); return uc
# ---------- kalabalık
def gorunur(p, kam, dx, dy, sc=1., pay=60.):
    X, Y, z = kam; rx, ry = 960/z+pay, 540/z+pay; mx, my = p.mil; a, b, c, d = mx+dx+(p.x0-mx)*sc, my+dy+(p.y0-my)*sc, mx+dx+(p.x0+p.en-mx)*sc, my+dy+(p.y0+p.boy-my)*sc; return a < X+rx and c > X-rx and b-150*sc < Y+ry and d > Y-ry
def adam(K, no, kam, t, dx=0., dy=0., sc=1., egil=0., bas=0., bas_rot=0., yuk=0., bas_ayna=False, bas_sx=1., ayna=False, k=2., on='l_kisi_', golge=.35, yuz=None, nefes=1., **kw):
    """levhadaki yerinden (dx,dy) kaymış kişi. egil/bas/bas_rot radyan (sağa +). yuz: baş parçasının yerine geçecek parça (ifadeli yüz)"""
    ad = on+no; p = hafif(ad, k)
    if not gorunur(p, kam, dx, dy, sc): return None
    s = -1 if ayna else 1; th = O.hash_(ad); X0, Y0 = p.mil; X, Y = X0+dx, Y0+dy; P, Q = O.omurga(p, t, egil*s, bas*s, nefes, th, yuk=yuk*s); koy(K, p, X, Y, kam, sc=sc, ayna=ayna, golge=golge, kukla=(P, Q), **kw)
    if O.var(ad+'_bas'):
        b = yuz or hafif(ad+'_bas', k); hx, hy, ha = O.tasi(P, Q, *b.mil); koy(K, b, X+(hx-X0)*sc*s, Y+(hy-Y0)*sc, kam, sc=sc, rot=ha*s+bas_rot+nefes*.012*gur(t, th+5, .7), sx=bas_sx, ayna=ayna != bas_ayna, golge=golge*.6, **kw)
    return X, Y
# ---------- yerin üstüne geri koyma (mazgalın arkasından geçsin), açılan kapı
def maske(kam, P, yum=0.):
    X, Y, z = kam; q = z*S; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.asarray(P, np.float64)-(X, Y))*q+(W/2, H/2))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
def ustu(K, K0, kam, P):
    """P çokgeninin içini figürden önceki hâline döndürür: figür onun arkasında kalır"""
    m = maske(kam, P); x, y, w, h = cv2.boundingRect(m)
    if w: s = (slice(y, y+h), slice(x, x+w)); a = m[s].astype(f32)[..., None]/255; K[0][s] = K[0][s]*(1-a)+K0[0][s]*a; K[1][s] = K[1][s]*(1-a)+K0[1][s]*a
KAPI = [(3281, 2440), (3281, 2160), (3285, 2130), (3295, 2100), (3310, 2083), (3350, 2075), (3390, 2075), (3410, 2080), (3425, 2090), (3436, 2120), (3446, 2180), (3450, 2240), (3450, 2440)]
def kapi_ac(K, kam, ac):
    """rahibin arkasındaki küçük kapının iki kanadı içeri açılır: ardı karanlık"""
    if ac <= 0: return
    X, Y, z = kam; q = z*S; m = maske(kam, KAPI); x, y, w, h = cv2.boundingRect(m)
    if w < 3 or h < 3: return
    sl = (slice(y, y+h), slice(x, x+w)); a = m[sl].astype(f32)[..., None]/255; XL, XR = (3281-X)*q+W/2, (3450-X)*q+W/2; or_ = (XL+XR)/2; k = max(.02, 1-ac*.86); gx, gy = xx[sl], yy[sl]; sol = gx < or_; sx = np.where(sol, XL+(gx-XL)/k, XR-(XR-gx)/k); ic = np.where(sol, sx < or_, sx > or_); v = np.clip(np.where(sol, (sx-XL)/(or_-XL), (XR-sx)/(XR-or_)), 0, 1); sy = gy-(gy-(2262-Y)*q-H/2)*.10*ac*v
    f = cv2.remap(K[0], sx.astype(f32), sy.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)*(1-.45*ac*v)[..., None]*1.25; d = np.array((.075, .045, .045), f32)*(1-.5*np.clip((gy-(2300-Y)*q-H/2)/(150*q), -1, 1))[..., None]; o = np.where(ic[..., None], f, d); K[0][sl] = K[0][sl]*(1-a)+o*a; K[1][sl][..., 0] *= 1-a[..., 0]*(~ic)
# ---------- alttan kalkan yumruk ve sopa
@functools.lru_cache(None)
def kol_renk(i):
    """rahibin yenli kolundan başka renkte kollar (0 turuncu, 1 lacivert, 2 bordo, 3 yeşil, 4 turkuaz)"""
    p = Parca('l_laokoon_kol_bos')
    if i:
        q = Parca.__new__(Parca); q.__dict__.update(p.__dict__); q.d = []; M_ = {1: ((1.9, .55, .22), .9), 2: ((.62, .30, .62), .85), 3: ((.55, 1.05, .42), .9), 4: ((2.2, 1.15, .28), 1.)}[i]
        for k, R, E in p.d:
            r = R.astype(f32); L = (r[..., 0]*.114+r[..., 1]*.587+r[..., 2]*.299); doy = np.clip((r[..., 2]-r[..., 0])/np.maximum(r[..., 2], 1), 0, 1); altin = np.clip((L-105)/45, 0, 1); m = np.clip((doy-.38)/.18, 0, 1)*(1-altin); c = L[..., None]*np.array(M_[0], f32)*1.05*M_[1]; r[..., :3] = r[..., :3]*(1-m[..., None])+np.minimum(c, r[..., 3:4])*m[..., None]; q.d.append((k, np.clip(r, 0, 255).astype(np.uint8), E))
        return q
    return p
SOPA = {1: ((1772., 1826.), -1.16), 2: ((2036., 1818.), -1.24), 3: ((1932., 2000.), -.95), 4: ((2310., 1764.), -1.80)}      # sapının ucu, levhadaki yönü (radyan)
def sopa_kol(K, x, y, sc, aci, renk=0, sopa=1, ayna=False, tut=46., arac=None, kol_aci=0., **kw):
    """yumruğun ekran yeri (x,y), sc: px/birim. aci: sopanın yönü (ekranda, -pi/2 yukarı). sopa 0: mızrak"""
    if sopa: p = hafif(f'l_sopa_{sopa}', 4.); (sx, sy), a0 = SOPA[sopa]; r = aci-a0; c, s = math.cos(r)*sc, math.sin(r)*sc; hx, hy = sx+math.cos(a0)*tut, sy+math.sin(a0)*tut; d = p.mil[0]-hx, p.mil[1]-hy; koy(K, p, x+d[0]*c-d[1]*s, y+d[0]*s+d[1]*c, EKR, sc=sc, rot=r, **kw)
    else: mizrak_el(K, EKR, x, y, sc*.8, dik(aci), 900., **kw)
    s = -1 if ayna else 1; r = kol_aci; p = kol_renk(renk); d = np.array(OMUZ)-EL; d = d*(s, 1)*sc*1.12; koy(K, p, x+d[0]*math.cos(r)-d[1]*math.sin(r), y+d[0]*math.sin(r)+d[1]*math.cos(r), EKR, sc=sc*1.12, rot=r, ayna=ayna, **kw)
# ---------- ad şeridi: flama gibi açılır
def flama(F, x, y, sc, u, t, rot=-.08, dal=1., a=1., ad='sD_serit_laokoon'):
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
