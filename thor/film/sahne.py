"""Filmin ortak takımı: zaman, oyuncular, salon, eşyalar, kumaşa geçiş. Ölçü birimi 1920x1080; resimler 960x540 düz renk çizilir, dokuma motoru ipliğe çevirir."""
import sys, os, json, math; from cizim import *; import gelin as G, metal, dokuma
V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; _z = json.load(open(V+'/filmveri/zaman.json')); Z, W, SURE = _z['Z'], _z['W'], _z['D']; FPS = 30
sg = lambda t, a, b: float(np.clip((t-a)/(b-a+1e-9), 0, 1)); ss = lambda q: q*q*(3-2*q); yay = lambda t, a, f=3.2, s=5.: 0. if t < a else math.exp(-(t-a)*s)*math.sin((t-a)*f*2*math.pi)
A = lambda i, e=0: Z[i][e]
def S(i, kelime, e=0, n=0):
    """i cümlesinde 'kelime' ile başlayan (n.) sözcüğün başı (e=0) ya da sonu (e=1)"""
    k = lambda q: q.replace('İ', 'i').replace('I', 'ı').lower(); L = [w for w in W[i] if k(w[0]).strip('.,:?!').startswith(k(kelime))]; assert L, (i, kelime, [w[0] for w in W[i]]); return L[min(n, len(L)-1)][1+e]
gir = lambda t, a, d=.45: 1-(1-sg(t, a, a+d))**3                         # hızlı gelip yumuşak duran
kirpma = lambda t, *q: float(any(0 <= t-x < .12 for x in q) or (t*.37+.13*math.sin(t*.7)) % 1. < .028)
_K = {}
def kumas(i=1):
    if i not in _K: _K[i] = dokuma.Kumas(1920, 1080, {1: 6.6, 2: 8.6, 3: 12.}[i], tohum={1: 3, 2: 9, 3: 14}[i])
    return _K[i]
# ---------- metal ----------
TAC, CEK = [cv2.imread(f'{V}/metal/{a}.png', -1) for a in ('tac', 'cekic')]
TAC = np.dstack([np.clip((TAC[..., :3].astype(f32)-26)*1.18+14, 0, 255), TAC[..., 3]]).astype(np.uint8)
def met(p, x, y, w, rot=0., golge=(8, 22, 14, .6), isik=1., a=1.): return lambda F: metal.koy(F, p, x, y, w, rot=rot, golge=golge, isik=isik, a=a)
def tac(yer, dy=0., rot=0., **k): return met(TAC, yer[0], yer[1]+dy, yer[2], rot, **k)
# ---------- gerçek örtüden oyuncular ----------
_P, _C = {}, {}
GOZ = dict(heimdall=(301, 1317, 1.05), loki=(668, 1291, 1.25), kizkardes=(1264, 1310, 1.), freyja=(1562, 866, 2.7))
def _oku(ad):
    if ad not in _P:
        import kadro as Q; p, ox, oy, k = {'heimdall': (Q.HEIM, 90, 1060, 1.4865), 'loki': ([(x-788, y) for x, y in Q.LOKI], 520, 1240, 2.0755), 'kizkardes': ([(x-540, y) for x, y in Q.KIZ], 1130, 1220, 1.9298), 'freyja': (Q.FREY, 1100, 560, .78947), 'etek': (Q.ETEK, 750, 1240, 2.0755)}[ad]
        p = np.float32([(ox+x/k, oy+y/k) for x, y in p]); o = np.floor(p.min(0)).astype(int)-6; i = cv2.imread(f'{V}/kadro/{ad}.png', -1); g = GOZ.get(ad)
        if g: x, y, s = g[0]-o[0], g[1]-o[1], g[2]
        _P[ad] = (i, (x, y, s) if g else None)
    return _P[ad]
def sprite(ad, boy, kirp=False, bas=0.):
    """bas: başın eğimi (radyan); boy: canvas pikseli"""
    b = max(8, int(round(boy/6)*6)); k = (ad, b, bool(kirp), round(bas, 2))
    if k not in _C:
        if len(_C) > 400: _C.clear()
        i, g = _oku(ad); i = i.copy()
        if kirp and g:
            x, y, s = g
            for d in (-1, 1): X = x+d*9*s; q = np.round(np.float32([(X-7.5*s, y-1*s), (X, y-6.5*s), (X+7.5*s, y-1*s), (X+6*s, y+3*s), (X-6*s, y+3*s)])*16).astype(np.int32); cv2.fillPoly(i, [q], (*[int(v) for v in np.median(i[int(y+5*s):int(y+9*s), int(X-3*s):int(X+3*s)].reshape(-1, 4), 0)[:3]], 255), cv2.LINE_8, 4); cv2.polylines(i, [np.round(np.float32([(X-6*s, y), (X, y+2*s), (X+6*s, y)])*16).astype(np.int32)], False, (26, 32, 53, 255), max(2, int(1.6*s)), cv2.LINE_8, 4)
        if abs(bas) > .004 and g:
            h, w = i.shape[:2]; x, y, s = g; r = 34*s; ny = y+26*s; Y, X = np.mgrid[0:h, 0:w].astype(f32); dx, dy = X-x, Y-ny; m = np.clip(1.5-np.sqrt((dx/r)**2+((dy+30*s)/(r*1.35))**2), 0, 1); m = m*m*(3-2*m); q = -bas*m; c, n = np.cos(q), np.sin(q); i = cv2.remap(i, (x+dx*c-dy*n).astype(f32), (ny+dx*n+dy*c).astype(f32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        w_ = max(2, int(i.shape[1]*b/i.shape[0])); z_ = b/i.shape[0]
        if z_ > 1.15: q = cv2.resize(i, (w_, b), interpolation=cv2.INTER_CUBIC); c3 = q[..., :3].astype(f32); g3 = cv2.GaussianBlur(c3, (0, 0), 1.5*z_); c3 = np.clip(c3+1.25*(c3-g3), 0, 255); q[..., :3] = cv2.medianBlur(c3.astype(np.uint8), 5); _C[k] = q          # büyütülen figür yanındaki çizim kadar keskin dursun
        else: _C[k] = cv2.resize(i, (w_, b), interpolation=cv2.INTER_AREA)
    return _C[k]
def oyuncu(a, ad, x, y, boy, rot=0., ayna=False, egik=0., kirp=False, bas=0., sy=1., ton=None, maske=None):
    """(x, y): ayak ortası (1920 birimi); boy: ekran boyu; egik: yana kayma; ton: (renk, oran)"""
    p = sprite(ad, boy/2, kirp, bas); h, w = p.shape[:2]; c, n = math.cos(rot), math.sin(rot); m = -1 if ayna else 1; B = np.array([[c*m, -n*sy], [n*m, c*sy]])@np.array([[1., -egik*m], [0, 1.]]); M = np.zeros((2, 3)); M[:, :2] = B; M[:, 2] = np.array([x/2, y/2])-B@np.array([w/2, h-3.])
    o = cv2.warpAffine(p, M, (960, 540), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)); al = o[..., 3] > 127
    if maske is not None: al &= maske
    r = o[..., :3][al].astype(f32)/255
    if ton: r = r*(1-ton[1])+np.array(ton[0], f32)*ton[1]
    a[al] = r; return al
def eldeki(ad, x, y, boy, u, v, ayna=False):
    """oyuncunun (u, v) oranındaki noktasının ekrandaki yeri"""
    i, _ = _oku(ad); w = boy*i.shape[1]/i.shape[0]; return x+(u-.5)*w*(-1 if ayna else 1), y-boy+v*boy
# ---------- salon (OK-01707) ve kral Thrym ----------
SALON = cv2.imread(V+'/film/z2.png').astype(f32)/255*1.10
def duvar_temiz(a):
    """duvardaki kancalı köşeli motifler küçük boyda gamalı haça benziyor: duvar rengiyle kapanır, yerine baklava gelir"""
    for p, bk in (([(820, 60), (872, 60), (872, 114), (820, 114)], [(846, 88)]), ([(774, 126), (872, 126), (872, 156), (840, 163), (830, 182), (774, 182)], [(800, 152), (850, 140)]), ([(544, 164), (597, 164), (597, 208), (544, 208)], [(570, 188)]), ([(76, 136), (152, 136), (160, 178), (168, 206), (120, 246), (100, 272), (76, 272)], [(98, 158), (130, 158), (114, 188), (146, 190), (96, 220), (128, 216), (92, 250)])):
        m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(p)], 1); q = a[m > 0]; k = q[(q[:, 2] > q[:, 1]*1.9) & (q[:, 2] > .4)]; r = np.median(k, 0); n = (cv2.GaussianBlur(np.random.default_rng(5).random(a.shape[:2], f32), (0, 0), 6)-.5)*.9
        a = np.where((m > 0)[..., None], r*(1+n[..., None]), a).astype(f32)
        for x, y in bk: cv2.fillPoly(a, [np.array([(x, y-9), (x+8, y), (x, y+9), (x-8, y)])], tuple(float(v) for v in R('C08A6A')))
    return a
def salon_yuz(a, kork=False):
    """konukların bulanık yüzleri örtünün kendi çizgisiyle belirginleşir; renkler biraz canlanır"""
    h = cv2.cvtColor(np.clip(a*255, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(f32); h[..., 1] = np.clip(h[..., 1]*1.28, 0, 255); a = cv2.cvtColor(h.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(f32)/255; ten = R('D9AE8E')
    d = lambda p, r, k=0: (cv2.fillPoly(a, [np.round(np.array(p, float)*16).astype(np.int32)], r, cv2.LINE_8, 4), k and cv2.polylines(a, [np.round(np.array(p, float)*16).astype(np.int32)], True, KAH, k, cv2.LINE_8, 4)); l = lambda p, r, k: cv2.polylines(a, [np.round(np.array(p, float)*16).astype(np.int32)], False, r, k, cv2.LINE_8, 4)
    for x, y, s, bak, sak in ((229, 156, 1.12, 1, R('B9803A')), (717, 190, 1.08, -1, None), (876, 212, 1.0, -1, None)):
        q = lambda p: [(x+u*s, y+v*s) for u, v in p]; d(q([(-24, -20), (-10, -28), (12, -28), (25, -18), (28, 0), (22, 18), (8, 27), (-10, 26), (-24, 14), (-28, -2)]), ten, 2)
        if sak: d(q([(-26, 4), (-14, 14), (0, 11), (14, 14), (26, 2), (24, 20), (8, 34), (-10, 33), (-24, 20)]), sak, 2)
        if kork:
            for e in (-1, 1): d(q([(e*11-9, -5), (e*11, -14), (e*11+9, -5), (e*11, 4)]), KETEN, 2); d(q([(e*11-2.5, -8), (e*11+2.5, -8), (e*11+2.5, -3), (e*11-2.5, -3)]), KAH); l(q([(e*11-8, -20), (e*11+8, -18-4*e*0)]), R('5A3A28'), 2)
            l(q([(0, -2), (-4, 7), (4, 7)]), KIR, 2); d(q([(-7, 13), (7, 13), (6, 25), (-6, 25)]), R('4A1512'), 2); continue
        for e in (-1, 1): d(q([(e*10-7+bak*2, -4), (e*10+bak*2, -9), (e*10+7+bak*2, -4), (e*10+bak*2, 0)]), KETEN); l(q([(e*10-7+bak*2, -5), (e*10+bak*2, -10), (e*10+7+bak*2, -5)]), KIR2, 2); d(q([(e*10-2+bak*4, -7), (e*10+3+bak*4, -7), (e*10+3+bak*4, -2), (e*10-2+bak*4, -2)]), KAH); l(q([(e*10-7+bak*2, -14), (e*10+7+bak*2, -16)]), R('5A3A28'), 2)
        l(q([(bak*3, -2), (bak*7, 8), (bak*0, 8)]), KIR, 2); l(q([(-6+bak*2, 16), (7+bak*2, 16)]), KAH if sak else KIR, 2)
    return a
SALON0 = SALON; SALON = salon_yuz(duvar_temiz(SALON0)); SALONK = salon_yuz(duvar_temiz(SALON0), True)
KRAL = np.array([(790, 162), (868, 192), (905, 175), (932, 128), (965, 182), (1005, 186), (1055, 128), (1040, 205), (1034, 285), (1088, 372), (1058, 418), (1125, 415), (1160, 440), (1242, 575), (1236, 680), (1160, 705), (1090, 716), (800, 716), (770, 745), (698, 660), (712, 555), (850, 430), (885, 420), (868, 340), (892, 292), (862, 232)], f32)
YOK = (1., 0., 1.); bosmu = lambda a: (a[..., 0] > .99) & (a[..., 1] < .01) & (a[..., 2] > .99)
def katman(f): t = Tuval(YOK); f(t); return t.a, ~bosmu(t.a)
def ustune(a, f): L, m = katman(f); a[m] = L[m]; return m
def yerlestir(ust, al, M, a): s = np.diag([2., 2., 1.]); s2 = np.diag([.5, .5, 1.]); B = (s2@np.vstack([M, [0, 0, 1]])@s)[:2]; o = cv2.warpAffine(ust, B, (960, 540), flags=cv2.INTER_LINEAR if abs(np.linalg.det(M[:, :2])) > 1.3 else cv2.INTER_NEAREST); m = cv2.warpAffine(al, B, (960, 540), flags=cv2.INTER_LINEAR) > .5; a[m] = o[m]; return m
def kral_kes(yuz='sakin'):
    """gerçek örtüdeki kral; yüzü çizgiyle belirginleşir, masanın altında kalan bacakları örtünün diliyle çizilir. yuz: sakin | opucuk | korku | sirit | kizgin | kapali"""
    a = np.zeros((760, 960, 3), f32); a[:540] = SALON; m = np.zeros((760, 960), np.uint8); cv2.fillPoly(m, [np.round(KRAL*8).astype(np.int32)], 1, cv2.LINE_8, 4); t = Tuval(YOK, 960, 760); T2 = R('D9AE8E')
    for x, d in ((900, -1), (1050, 1)):
        t.dolu([(x-86, 700), (x+86, 700), (x+72, 1010), (x-72, 1010)], YES, kal=9); t.cizgili([(x-78, 706), (x+78, 706), (x+64, 1002), (x-64, 1002)], (YES, KIR, YES, KREM), 24); t.dolu([(x-50, 1010), (x+50, 1010), (x+36, 1240), (x-36, 1240)], SOM, kal=9); t.dolu([(x-44, 1236), (x+44, 1236), (x+110, 1290), (x+104, 1316), (x-48, 1316)], KAH, KAH, 7); t.cizgi([(x-52, 1016), (x+52, 1016)], KIR, 12)
    m2 = ~bosmu(t.a); a[m2] = t.a[m2]; mm = m > 0; a[:540][mm[:540]] = SALON[mm[:540]]; m[m2] = 1
    t.a = a; kb = 1.45 if yuz == 'korku' else 1.
    t.dolu([(925, 288), (960, 270), (1025, 276), (1042, 300), (1046, 326), (1070, 346), (1048, 358), (1040, 384), (1000, 396), (950, 378), (930, 335)], T2, KAH, 5)
    if yuz in ('opucuk', 'kapali'): t.cizgi([(984, 304), (1008, 312), (1032, 304)], KAH, 6)
    else: t.dolu([(1008+(x-1008)*kb, 303+(y-303)*kb*1.15) for x, y in ((985, 300), (1010, 290), (1032, 304), (1010, 316))], KETEN, KIR2, 4); q = .75 if yuz == 'korku' else 1.; t.dolu([(1012+(x-1010)*q, 304+(y-303)*q) for x, y in ((1008, 295), (1022, 303), (1010, 312), (1000, 303))], KAH, None)
    dk = {'korku': -14, 'kizgin': 10}.get(yuz, 0); t.cizgi([(980, 284+(-dk if yuz == 'kizgin' else dk)), (1010, 276+dk), (1034, 286+dk)], R('8A4A24'), 7)
    t.dolu([(925, 300), (950, 372), (1002, 376), (1050, 368), (1082, 380), (1068, 436), (1020, 474), (950, 420), (900, 330), (898, 296)], R('C87F33'), KAH, 6)
    if yuz == 'opucuk': t.dolu([(1034, 380), (1066, 364), (1092, 372), (1094, 384), (1070, 396), (1040, 396)], KIR, KAH, 5); t.cizgi([(1052, 380), (1090, 379)], KAH, 4)
    elif yuz == 'korku': t.dolu([(1004, 384), (1050, 380), (1052, 418), (1010, 424)], R('4A1512'), KAH, 5)
    elif yuz == 'sirit': t.dolu([(996, 384), (1052, 376), (1044, 402), (1010, 406)], KETEN, KAH, 5); t.cizgi([(1000, 394), (1048, 390)], KAH, 3)
    else: t.cizgi([(1006, 390), (1046, 386)], KIR2, 6)
    for q in range(5): t.cizgi([(930+q*30-(12 if q > 2 else 0), 368+q*9), (952+q*27-(12 if q > 2 else 0), 408+q*11)], R('9A5520'), 5)
    return t.a, m.astype(f32)
_KR = {}
def _krbas(yuz):
    """kralın yalnız başı, tacı, yakası ve sakalı; gövdesi thrym() ile çizilir"""
    if ('b', yuz) not in _KR:
        if yuz not in _KR: _KR[yuz] = kral_kes(yuz)
        a, m = _KR[yuz]; k = np.zeros(m.shape, np.uint8); cv2.fillPoly(k, [np.array([(380, 50), (640, 50), (620, 170), (560, 200), (545, 218), (522, 240), (505, 238), (470, 214), (440, 214), (424, 206), (430, 150), (425, 110)])], 1); _KR['b', yuz] = (a, m*k)
    return _KR['b', yuz]
def thrym(T, x, y, sc, yuz='sakin', kol=None, otur=False, rot=0., ayna=1, arka=None):
    """Thrym, kolları serbest: (x, y) boyun; kol: ((dirsek, el), (dirsek, el)) boyuna göre, sol/sağ; ölçü KRAL birimi"""
    K1, K2 = R('33222A'), R('4A3238'); t = T; t.yer(x, y, sc, rot, ayna)
    if otur:
        for s in (1, -1): G.uzuv(t, [(s*70, 270), (s*215, 330), (s*190, 520)], 150, YES, 10, KREM); G.uzuv(t, [(s*190, 500), (s*186, 700)], 96, SOM, 9); t.dolu([(s*150, 690), (s*226, 690), (s*276, 760), (s*140, 760)], KAH, KAH, 6)
    else:
        for s in (1, -1): p = [(s*8, 270), (s*150, 270), (s*150, 560), (s*20, 560)]; t.dolu(p, YES, kal=9); t.cizgili(p, (YES, KREM, YES, ALT), 24); t.cizgi(p, KAH, 9, True); t.dolu([(s*40, 560), (s*130, 560), (s*118, 790), (s*52, 790)], SOM, kal=9); t.dolu([(s*36, 780), (s*126, 780), (s*170, 850), (s*28, 850)], KAH, KAH, 6)
    g = [(-90, -20), (90, -20), (176, 26), (160, 290), (-160, 290), (-176, 26)]; t.dolu(g, K1, KAH, 10); t.icine(g, lambda t: [t.dolu([(i*52+26*(j % 2), 20+j*52-15), (i*52+26*(j % 2)+11, 20+j*52), (i*52+26*(j % 2), 20+j*52+15), (i*52+26*(j % 2)-11, 20+j*52)], K2, None) for j in range(6) for i in range(-4, 5)]); [t.dolu([(-9, 40+j*42), (9, 40+j*42), (9, 56+j*42), (-9, 56+j*42)], ALT, KAH, 4) for j in range(6)]; t.dolu([(-164, 270), (164, 270), (166, 306), (-166, 306)], KAH, None)
    if arka: arka(t)
    kol = kol or (((-270, 160), (-150, 270)), ((270, 160), (150, 270)))
    for s, (E, H) in zip((-1, 1), kol): G.uzuv(t, [(s*140, 50), E, H], 118, KAH, 9, KREM); M = t.M.copy(); G.pence(t, H[0], H[1], .78); t.M = M
    t.yer(); B = _krbas(yuz); return yerlestir(*B, don(x, y, sc, rot, 960, 430, ayna), T.a)
def vurus(t, n, yon=-1, X=None, tk=-90, once=.42):
    """Thor'un çekiçli kolu: kaldırma, savurma, duruş. (el, açı) döner; açı: 0 başı aşağıda, 180 başı yukarıda"""
    X = GX if X is None else X; k = ss(sg(t, n-once, n-.16)); s = sg(t, n-.15, n+.02)**1.6; g = ss(sg(t, n+.30, n+.75)); q = -yon
    D0, D1, D2 = np.array([X+yon*300, 640+tk*.3]), np.array([X+q*170, GY+tk-250]), np.array([X+yon*400, 520+tk*.4]); a = 20.*(1-k)+155*k+135*s
    el_ = D0*(1-k)+D1*k; el_ = el_*(1-s)+D2*s+np.array([0, -190*math.sin(math.pi*s)]); el_ = el_*(1-g)+D0*g; a = a*(1-g)+380*g if s >= 1 else a; return el_, a*q
def cekicli(F, el_, a, w=300, isik=1.05, yon=1):
    """sap elin içinde: parmaklar metalin önünde kalır"""
    h = w*CEK.shape[0]/CEK.shape[1]*.70; r = math.radians(a); F0 = F; F = metal.koy(F, CEK, el_[0]+h*math.sin(r), el_[1]+h*math.cos(r), w, rot=a, golge=(14, 26, 18, .6), isik=isik); m = np.zeros((1080, 1920), np.uint8); cv2.fillPoly(m, [np.int32([(el_[0]+x*yon*.98, el_[1]+y*.98) for x, y in ((-50, -34), (10, -57), (62, -34), (69, 22), (21, 55), (-50, 38))])], 1); return np.where(m[..., None] > 0, F0, F)
def pusul(m, n=38, tohum=5):
    """maskenin alt ucunu iplik iplik kısaltır: kesik kenar yerine sökülmüş etek"""
    ys = np.where(m.any(1))[0]; m = m.copy(); g = np.random.default_rng(tohum)
    if len(ys) < 2: return m
    for i, r in enumerate(range(ys.max()-n, ys.max()+1)):
        xs = np.where(m[r])[0]
        if len(xs): w = xs.max()-xs.min(); k = i/n; a = int(xs.min()+w*(.30*k**2+.16*k*g.random())); b = int(xs.max()-w*(.30*k**2+.16*k*g.random())); m[r, :a] = 0; m[r, b:] = 0
    return m
def yay_izi(T, t, n, yon, X, w=300, tk=-90):
    """savuruşun ardında kalan iplikler (saydam kopya yerine)"""
    L = []
    for z in np.linspace(0, .24, 14):
        tt = min(t, n+.02)-z
        if tt < n-.15: break
        e, a = vurus(tt, n, yon, X, tk); r = math.radians(a); L.append((e[0]+w*1.0*math.sin(r), e[1]+w*1.0*math.cos(r)))
    if len(L) > 2 and t < n+.22:
        for j, (r_, k) in enumerate(((KETEN, 1.), (ALT, .84), (KIR, .68), (KREM, .52))): e = np.array([X, 560]); q = [tuple(e+(np.array(p)-e)*k) for p in L]; T.cizgi(q, KAH, 22); T.cizgi(q, r_, 11)
def kral(a, M, yuz='sakin'):
    if yuz not in _KR: _KR[yuz] = kral_kes(yuz)
    return yerlestir(*_KR[yuz], M, a)
def don(x, y, sc, rot=0., px=960, py=430, ayna=1): c, n = math.cos(rot)*sc, math.sin(rot)*sc; B = np.array([[c*ayna, -n], [n*ayna, c]]); return np.hstack([B, (np.array([x, y])-B@np.array([px, py]))[:, None]])
def _bos():
    """kralsız salon: duvarın kendi kırmızısı ve boş kalan yüksek arkalıklı taht"""
    t = Tuval(); t.a = SALON.copy(); q = np.array(KRAL); c = q.mean(0); b = c+(q-c)*1.05; b = np.clip(b, [660, 110], [1262, 712]); z = SALON[95:240, 395:440].reshape(-1, 3); z = z[(z[:, 2] > z[:, 1]*1.9) & (z[:, 2] > .4)]; rk = tuple(float(v) for v in (np.median(z, 0) if len(z) > 50 else np.array(R('B0352A'))))
    def f(t):
        t.dolu(b, rk, None)
        for j in range(8):
            for i in range(8): t.dolu([(690+i*78+39*(j % 2)+dx, 130+j*72+dy) for dx, dy in ((0, -15), (12, 0), (0, 15), (-12, 0))], R('C08A6A'), None)
    t.icine(b, f); T1, T2 = R('6B3A22'), R('8A4E2C')
    t.dolu([(818, 706), (818, 318), (842, 262), (880, 300), (965, 236), (1050, 300), (1088, 262), (1112, 318), (1112, 706)], T1, KAH, 9); t.dolu([(856, 700), (856, 348), (965, 296), (1074, 348), (1074, 700)], T2, KAH, 7)
    for i in range(4): t.cizgi([(900+i*43, 360), (900+i*43, 700)], T1, 8)
    for x, y in ((842, 262), (965, 236), (1088, 262)): t.dolu([(x, y-26), (x+18, y), (x, y+26), (x-18, y)], ALT, KAH, 6)
    t.dolu([(700, 704), (1240, 704), (1240, 720), (700, 720)], KAH, None); return t.a
BOS = _bos(); BOSK = BOS.copy()
for _x, _y in ((229, 158), (717, 192), (876, 214)): BOSK[_y-50:_y+50, _x-42:_x+42] = SALONK[_y-50:_y+50, _x-42:_x+42]
UZUN = np.hstack([BOS[:, ::-1], BOS])                      # iki salon boyu: kralın kaçtığı uzak uç
MASA = np.zeros((540, 960), np.uint8); cv2.fillPoly(MASA, [np.array([(68, 352), (380, 366), (560, 356), (860, 353), (920, 356), (920, 540), (0, 540), (0, 352)])], 1); MASA = MASA > 0
def egil(a, x, y, r, aci):
    """gerçek figürün başını eğer: (x,y) boyun, r etki yarıçapı"""
    if abs(aci) < 1e-3: return a
    Y, X = np.mgrid[0:540, 0:960].astype(f32); dx, dy = X*2-x, Y*2-y; w = np.clip(1.25-np.sqrt((dx/r)**2+((dy+r*.75)/r)**2), 0, 1); w = w*w*(3-2*w)*np.clip((40-dy)/90, 0, 1); q = -aci*w; c, n = np.cos(q), np.sin(q); return cv2.remap(a, (x+dx*c-dy*n)/2, (y+dx*n+dy*c)/2, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
def pencere(t, x, y, w, h, r=None, cer=KAH):
    t.dolu([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], r or R('9AA7A6'), cer, 11); n = max(3, int(w/52))
    def f(t):
        for i in range(-n*2, n*3): t.cizgi([(x+i*w/n, y), (x+i*w/n+h, y+h)], R('5C5142'), 6); t.cizgi([(x+i*w/n+h, y), (x+i*w/n, y+h)], R('5C5142'), 6)
    t.icine([(x+7, y+7), (x+w-7, y+7), (x+w-7, y+h-7), (x+7, y+h-7)], f)
def nis(t, r1=CIV, r2=KREM, orta=True, pen=True, y0=0):
    """örtülerdeki salon duvarı: üstte benekli kemer kuşağı, sütun başları, kafesli pencereler"""
    for x0, x1 in ((-120, 660), (660, 1260), (1260, 2040)):
        m = (x0+x1)/2; p = [(x0, y0+300), (x0+90, y0+120), (x0+190, y0+44), (x1-190, y0+44), (x1-90, y0+120), (x1, y0+300)]; q = [(x1-46, y0+300), (x1-124, y0+168), (x1-206, y0+104), (x0+206, y0+104), (x0+124, y0+168), (x0+46, y0+300)]; t.dolu([(x0, y0-20), (x1, y0-20), (x1, y0+300)]+p[::-1], R('8C6B3C') if r1 == CIV else r1, None); t.dolu(p+q, r1, KAH, 8)
        for a, b in zip(p[:-1], p[1:]): L = math.hypot(b[0]-a[0], b[1]-a[1]); k = max(1, int(L/44)); [t.dolu([(a[0]+(b[0]-a[0])*(i+.5)/k+dx, a[1]+(b[1]-a[1])*(i+.5)/k+28+dy) for dx, dy in ((-9, -4), (9, -10), (9, 4), (-9, 10))], r2, None) for i in range(k)]
    for x in (660, 1260): t.dolu([(x-52, y0+300), (x+52, y0+300), (x+30, y0+386), (x-30, y0+386)], ALT, KAH, 8); t.dolu([(x-30, y0+386), (x+30, y0+386), (x+30, 1090), (x-30, 1090)], R('B9A98A'), KAH, 9); t.cizgili([(x-24, y0+392), (x+24, y0+392), (x+24, 1090), (x-24, 1090)], (R('B9A98A'), R('B9A98A'), R('8E2A24')), 40, 1.1)
    if pen: [pencere(t, x, y0+210, 190, 230) for x in (170, 1560)]
# ---------- eşyalar ----------
def gelinlik(t, x, y, sc, rot=0., dal=0., kol=0.):
    """boş gelinlik: mavi bluz, çizgili etek, baklavalı önlük. (x, y): yaka ortası"""
    t.yer(x, y, sc, rot); w = 250; e = 26*dal
    for s in (1, -1): t.dolu([(s*70, 0), (s*150, 14), (s*(250+40*kol), 190-120*kol), (s*(214+40*kol), 236-120*kol), (s*118, 120)], MAV, KAH, 9); t.dolu([(s*(250+40*kol), 190-120*kol), (s*(214+40*kol), 236-120*kol), (s*(228+44*kol), 262-124*kol), (s*(270+44*kol), 212-124*kol)], KREM, KAH, 7)
    sk = [(-112, 250), (112, 250), (w+e, 640), (-w+e, 640)]; t.dolu(sk, KIR, KAH, 10); t.cizgili(sk, (KIR, KIR2, KIR, CIV), 34, 0.); t.cizgi(sk, KAH, 10, True)
    on = [(-66, 250), (66, 250), (110+e, 624), (-110+e, 624)]; t.dolu(on, KREM, KAH, 8); t.icine(on, lambda t: [t.dolu([(i*46+23*(j % 2)+e*j/7, 280+j*50-20), (i*46+23*(j % 2)+15+e*j/7, 280+j*50), (i*46+23*(j % 2)+e*j/7, 280+j*50+20), (i*46+23*(j % 2)-15+e*j/7, 280+j*50)], (SOM, ALT)[j % 2], None) for j in range(8) for i in range(-3, 4)])
    t.dolu([(-w+e, 604), (w+e, 604), (w+e+8, 648), (-w+e-8, 648)], ALT, KAH, 7); t.dolu([(-126, 0), (-60, -16), (0, 30), (60, -16), (126, 0), (112, 250), (-112, 250)], MAV, KAH, 10); t.cizgili([(-46, 40), (46, 40), (40, 244), (-40, 244)], (KIR, ALT, KIR, KREM), 18, 0.); t.dolu([(-116, 236), (116, 236), (118, 268), (-118, 268)], ALT, KAH, 7); t.yer()

def okuz(t, x, y, sc, isir=(), rot=0.):
    t.yer(x, y, sc, rot); E1, E2 = R('8A4526'), R('6B2F1D')
    for a in (-250, -170, 170, 245): t.dolu([(a-26, 60), (a+26, 60), (a+16, 190), (a+22, 214), (a-18, 214), (a-14, 190)], E2, kal=9)
    g = [(-330, -60), (-260, -130), (60, -140), (270, -120), (345, -30), (320, 80), (200, 120), (-210, 120), (-320, 70)]; t.dolu(g, E1, kal=11); t.cizgili([(-290, -50), (-240, -104), (60, -112), (255, -92), (315, -25), (292, 62), (190, 94), (-200, 94), (-290, 52)], (E1, R('A65A30'), E1, E2), 44, .22); t.cizgi(g, KAH, 11, True)
    t.cizgi([(340, -40), (410, -10), (400, 90), (424, 130)], KAH, 13)
    b = [(-300, -150), (-420, -170), (-520, -60), (-540, 30), (-470, 66), (-390, 30), (-300, 40)]; t.dolu(b, E1, kal=11); t.dolu([(-540, 30), (-520, -20), (-450, 0), (-440, 58), (-470, 66)], SOM, KAH, 7); t.cizgi([(-468, -78), (-430, -78)], KAH, 11); t.cizgi([(-452, -92), (-446, -62)], KAH, 8)
    for d in (0, 70): t.dolu([(-440+d*1.2, -150), (-510+d*1.2, -230), (-490+d*1.2, -330), (-440+d*1.2, -370), (-456+d*1.2, -300), (-440+d*1.2, -236), (-384+d*1.2, -160)], KETEN, KAH, 11)
    for X, Y, r in isir: p = [(X+math.cos(k*math.pi/11)*(r if k % 2 else r*.84), Y+math.sin(k*math.pi/11)*(r if k % 2 else r*.84)) for k in range(22)]; t.dolu(p, YOK, None)
    t.yer()
def iskelet(t, x, y, sc):
    t.yer(x, y, sc); t.cizgi([(-300, -40), (300, -60)], KETEN, 20)
    for q in range(-240, 270, 62): t.cizgi([(q, -50), (q-26, 30), (q+6, 96)], KETEN, 15); 
    t.dolu([(-300, -90), (-420, -110), (-500, -20), (-470, 30), (-360, 10)], KETEN, KAH, 8); t.dolu([(-430, -60), (-400, -64), (-402, -34)], KAH, None)
    for d in (0, 60): t.dolu([(-400+d, -104), (-436+d, -166), (-410+d, -226), (-388+d, -170), (-364+d, -106)], ALT, KAH, 7)
    t.yer()
def somon(t, x, y, sc, rot=0., kil=0.):
    t.yer(x, y, sc, rot)
    if kil:
        for r, w in (((KAH, 0),) if kil == 2 else ((KAH, 14), (KETEN, 3))): t.cizgi([(-110, 0), (90, 0)], r, 11+w); [t.cizgi([(q-10, -34+abs(q)*.1), (q, 0), (q-10, 34-abs(q)*.1)], r, 8+w) for q in range(-80, 70, 30)]
        t.dolu([(80, -38), (150, 0), (80, 38)], KETEN, KAH, 8); t.dolu([(-105, 0), (-165, -40), (-165, 40)], KETEN, KAH, 8); t.dolu([(98, -14), (112, -4), (98, 8), (86, -4)], KAH, None)
    else:
        t.dolu([(-100, 0), (-175, -56), (-150, 0), (-175, 56)], SOM, KAH, 8); p = [(-110, 0), (-40, -50), (60, -48), (145, 0), (60, 48), (-40, 50)]; t.dolu(p, SOM, KAH, 9); t.disli((-62, -34), (66, -34), KIR, 24, 26); t.cizgi([(-80, 14), (70, 14)], KREM, 9); t.dolu([(-14, -48), (30, -84), (44, -48)], KIR, KAH, 7); t.dolu([(84, -36), (145, 0), (84, 36)], KREM, KAH, 6); t.dolu([(98, -14), (112, -4), (98, 8), (86, -4)], KAH, None)
    t.yer()
def el(t, x, y, sc=1., yon=1): t.yer(x, y, sc, 0, yon); t.dolu([(-46, -30), (10, -52), (58, -30), (64, 20), (20, 50), (-46, 34)], G.TEN, KAH, 9); [t.cizgi([(18, q), (58, q-4)], KIR, 5) for q in (-18, 2, 22)]; t.yer()
CEKIC = [(-26, -330), (26, -330), (26, -120), (120, -120), (190, -70), (190, 30), (120, 60), (0, 96), (-120, 60), (-190, 30), (-190, -70), (-120, -120), (-26, -120)]
_CS = {}
def cekicbos(co, x, y, sc, rot=0., g=1.):
    """yokluk: kumaşta gerçek çekicin biçiminde sökük (cozuk haritasına yazar). (x, y): ortası; rot pi: sapı aşağıda"""
    al = CEK[..., 3].astype(f32)/255; h, w = al.shape; k = 380*sc/2/w; c, n = math.cos(rot)*k, math.sin(rot)*k; M = np.float32([[c, -n, x/2-c*w/2+n*h/2], [n, c, y/2-n*w/2-c*h/2]]); q = cv2.warpAffine(cv2.GaussianBlur(cv2.morphologyEx(al, cv2.MORPH_CLOSE, np.ones((61, 61))), (0, 0), 6), M, (960, 540), flags=cv2.INTER_AREA); return np.maximum(co, (q > .5).astype(f32)*float(g))
def dev(t, x, y, sc, renk=None, goz=0., kol=0., bak=0., sal=0., sac_=None):
    """dev: iri, kürklü, sakalı göğsünü örten gövde; yüzü örtülerdeki gibi çizgiyle"""
    r = renk or R('5C6B52'); r2 = tuple(v*.66 for v in r); sk = (R('8E4A22'), R('8F8A80'), R('A9803A'), R('6B3A22'))[int(r[0]*997+r[2]*463) % 4 if sac_ is None else sac_]; t.yer(x, y, sc, sal)
    for s in (1, -1): t.dolu([(s*30, -320), (s*220, -320), (s*205, -20), (s*60, -20)], r2, kal=11); t.dolu([(s*50, -40), (s*215, -40), (s*250, 6), (s*40, 6)], KAH, KAH, 6)
    g = [(-130, -1000), (-340, -930), (-400, -640), (-330, -260), (330, -260), (400, -640), (340, -930), (130, -1000)]; t.dolu(g, r, kal=12)
    def kurk(t):
        for j in range(5):
            for i in range(-4, 5): X, Y = i*96+48*(j % 2), -900+j*140; t.dolu([(X-40, Y), (X+40, Y), (X, Y+92)], r2, None)
    t.icine(g, kurk); t.cizgi(g, KAH, 12, True); t.disli((-330, -262), (330, -262), r, 60, 70, 1); t.dolu([(-372, -430), (372, -430), (366, -350), (-366, -350)], KAH, KAH, 8); t.dolu([(-50, -450), (50, -450), (50, -330), (-50, -330)], ALT, KAH, 8)
    for s in (1, -1): yk = kol*(560 if s > 0 else 260); uz = [(s*300, -890), (s*500, -700-yk*.35), (s*440, -420-yk)]; G.uzuv(t, uz, 170, r2, 11); G.pence(t, s*440, -400-yk, 1.35)
    sac = [(-196, -1160), (-150, -1300), (-60, -1356), (60, -1356), (150, -1300), (196, -1160), (236, -980), (170, -930), (-170, -930), (-236, -980)]; sk2 = tuple(min(1., v*1.45) for v in sk)
    for i in range(15): q = math.pi*(-.06+1.12*i/14); rr = 330+60*math.sin(i*3.7); c, n = math.cos(q), math.sin(q); t.dolu([(c*196-n*30, -1150-n*200-c*30), (c*rr*.92+22*math.sin(i*2.3), -1150-n*rr*.92), (c*196+n*30, -1150-n*200+c*30)], sk if i % 2 else sk2, KAH, 7)
    t.dolu(sac, sk, kal=11); t.icine(sac, lambda t: [t.cizgi([(q*16, -1360), (q*34, -1200), (q*42, -940)], (sk2, KAH)[abs(q) % 2], 9) for q in range(-6, 7)]); t.cizgi(sac, KAH, 11, True)
    for s in (1, -1): [t.dolu([(s*(196+j*6)-26, -960+j*70), (s*(196+j*6), -984+j*70), (s*(196+j*6)+26, -960+j*70), (s*(196+j*6), -896+j*70)], sk2 if j % 2 else sk, KAH, 7) for j in range(4)]
    t.dolu([(-110, -1270), (0, -1300), (110, -1270), (140, -1160), (100, -1040), (-100, -1040), (-140, -1160)], R('C9A284'), KAH, 9); sq = [(-140, -1110), (0, -1070), (140, -1110), (170, -960), (70, -780), (0, -740), (-70, -780), (-170, -960)]; t.dolu(sq, sk, KAH, 9); [t.cizgi([(q*34, -1050), (q*24, -820)], tuple(min(1., v*1.45) for v in sk), 9) for q in range(-3, 4)]; t.disli((-120, -900), (120, -900), sk, 180, 40, 1) if 0 else None
    for s in (1, -1): t.dolu([(s*18, -1176), (s*54, -1204), (s*96, -1180), (s*54, -1152)], KETEN if goz < .5 else R('F2B24A'), KIR2, 7); t.dolu([(s*54+bak*16+dx, -1178+dy) for dx, dy in ((0, -14), (11, 0), (0, 14), (-11, 0))], KAH, None); t.dolu([(s*10, -1206), (s*16, -1236), (s*112, -1238), (s*116, -1214)], sk, None)
    t.cizgi([(-10, -1170), (-30, -1110), (30, -1110), (10, -1170)], KIR, 8); t.cizgi([(-44, -1050), (0, -1062), (44, -1050)], R('C0563C'), 9); t.yer()
def dag(t, y, boy, en, renkler, kay=0., faz=0.):
    """örtü kenarlarındaki basamaklı zikzak: dağ sırası"""
    n = int(1920/en)+3
    for i in range(-1, n):
        x = i*en-(kay % en)+faz
        for k, r in enumerate(renkler):
            h = boy*(1-k/len(renkler)); w = en*.62*(1-k/len(renkler)); q = []; m = 5
            for j in range(m): q += [(x-w+w*j/m, y-h*j/m), (x-w+w*j/m, y-h*(j+1)/m)]
            t.dolu(q+[(2*x-a, b) for a, b in q[::-1]], r, KAH if k == 0 else None, 6)
def frizz(t, y, h, r1, r2, en=84, kay=0.):
    """mazgal frizi"""
    t.dolu([(0, y), (1920, y), (1920, y+h), (0, y+h)], r1, KAH, 6)
    for i in range(-1, int(1920/en)+2): x = i*en-(kay % en); t.dolu([(x, y+h*.22), (x+en*.5, y+h*.22), (x+en*.5, y+h*.8), (x, y+h*.8)], r2, None)
HARF = {'A': [[(0, 7), (0, 2), (2, 0), (4, 2), (4, 7)], [(0, 4), (4, 4)]], 'R': [[(0, 7), (0, 0), (3, 0), (4, 1), (4, 3), (3, 4), (0, 4)], [(2, 4), (4, 7)]], 'G': [[(4, 1), (3, 0), (1, 0), (0, 1), (0, 6), (1, 7), (4, 7), (4, 4), (2, 4)]], 'I': [[(2, 0), (2, 7)]]}
def yazi(t, m, x, y, h, r, kal=None):
    """ilmekle işlenmiş kalın harfler"""
    u = h/7.; [t.cizgi([(x+i*u*5.8+a*u, y+b*u) for a, b in p], r, kal or u*1.25) for i, c in enumerate(m) if c in HARF for p in HARF[c]]
def keten(t, x, y, w, h, dal=0.):
    """katlı gelin keteni"""
    p = [(x-w/2, y-h/2), (x+w/2, y-h/2+dal), (x+w/2+12, y+h/2+dal), (x-w/2-12, y+h/2)]; t.dolu(p, KETEN, KAH, 9); [t.cizgi([(x-w/2+6, y-h/2+h*q), (x+w/2-6, y-h/2+h*q+dal)], R('C3B492'), 6) for q in (.3, .55)]; t.disli((x-w/2-10, y+h/2-4), (x+w/2+10, y+h/2-4+dal), KIR, 26, 34, 1)
# ---------- kumaşa geçiş ----------
def kumasa(a, k=1, ortu=None, yas=.75, coz=None, met_=(), zoom=None, isik=1., sok=None):
    F = kumas(k).doku(a, ortu, dalga=.55, yas=yas, cozuk=coz, sok=sok)
    for f in met_:
        if f: F = f(F)
    if zoom and abs(zoom[0]-1) > 1e-4 or zoom and zoom[0] != 1.: z, x, y = zoom; F = cv2.warpAffine(F.astype(f32), np.float32([[z, 0, x*(1-z)], [0, z, y*(1-z)]]), (1920, 1080), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return F*isik if isik != 1. else F
def dalga(F, x, y, t, a, guc=26., hiz=1500.):
    """çarpma dalgası: kumaş halka halka kabarır"""
    if t < a or t > a+1.6: return F
    r = (t-a)*hiz; Y, X = np.mgrid[0:1080, 0:1920].astype(f32); d = np.sqrt((X-x)**2+((Y-y)*1.4)**2); q = np.exp(-((d-r)/110)**2)*math.exp(-(t-a)*2.4); return cv2.remap(F.astype(f32), X-(X-x)/(d+1)*q*guc, Y-(Y-y)/(d+1)*q*guc, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)*(1-.32*q*np.clip((d-r)/110, -1, 1)*2)[..., None]
# ---------- salon sahnesi ----------
GX, GY, GS = 1430, 425, .565; UMASA = np.hstack([MASA[:, ::-1], MASA])
KM = lambda dx=0, dy=0, rot=0., sc=1.: don(960+dx, 430+dy, sc, rot)                   # kralın yerindeki duruşu
def salon(t, krM=None, yuz='sakin', kralvar=True, ac=0., kas=.35, kor=0., tk=0., sal=0., yem=None, eg=(0, 0, 0), kirp=0., elm=1, bak=0., agiz=0., gelin=True, arka=None, tacy=0., kolye=1., on=None, kollar=True, kork=False):
    """on: masanın önüne çizilen (tuval işlevi); arka: masanın arkasına, kraldan önce (dizi işlevi)"""
    a = (BOSK if kork else BOS).copy(); a = egil(a, 455, 440, 150, eg[0]); a = egil(a, 1745, 500, 130, eg[2])
    if arka: arka(a)
    if kralvar: kral(a, KM(rot=eg[1]) if krM is None else krM, yuz)
    T = Tuval(); T.a = a; r = al = None
    if gelin:
        G.thor(T, GX+sal, GY+tk, GS, kas=kas, kor=kor, kirp=kirp, bak=bak, agiz=agiz, kolye=kolye)
        for s in (1, -1): kollar and T.dolu([(GX+s*300+sal, 610), (GX+s*395+sal, 640), (GX+s*400, 770), (GX+s*255, 792), (GX+s*225, 726)], MAV, KAH, 9)
    T.a[MASA] = SALON[MASA]
    if gelin:
        for s in (1, -1): (G.uzuv(T, [(GX+s*392+sal*.6, 700), (GX+s*330, 744), (GX+s*268, 758)], 74, MAV, 8, CIV), el(T, GX+s*250, 756, .85, -s)) if elm else None
        r, al = G.duvak(GX+sal, GY+tk, GS, ac, float(np.clip(sal*.3, -12, 12)))
    for f in (yem, on):
        if f: L, m = katman(f); T.a[m] = L[m]; al[m] = 0 if al is not None else 0
    return T.a, (r, al) if gelin else None, (GX+4+sal, GY+tk-154+tacy, 420) if gelin else None
def yakin(kas=.35, kor=0., ac=0., X=960, Y=640, sc=.90, duv=1., bak=0., renk=KIR, kirp=0., agiz=0., goz=1., giysi='gelin', zemin=None, baklavali=True, daginik=0., kolye=1., baky=0., on=None, sal=0., arka=None):
    """Thor önden yakın; on: duvağın da önüne gelen (tuval işlevi)"""
    T = Tuval(renk)
    if zemin is not None: T.a = zemin.copy()
    elif baklavali: baklava(T, SOM if renk == KIR else MAV); renk == KIR and nis(T)
    if arka: arka(T)
    G.thor(T, X, Y, sc, kas=kas, kor=kor, bak=bak, kirp=kirp, agiz=agiz, goz=goz, giysi=giysi, daginik=daginik, kolye=kolye, baky=baky); o = None
    if duv > 0: r, al = G.duvak(X, Y, sc, ac, sal); al = al*duv if duv < 1 else al; o = (r, al)
    if on:
        L, m = katman(on); T.a[m] = L[m]
        if o: o[1][m] = 0
    return T.a, o, G.tacyer(X, Y, sc)
def kolu(t, S_, H_, r1=KAH, r2=KREM, en=120, bel=60):
    """omuzdan ele dirsekli kol"""
    S_, H_ = np.array(S_, float), np.array(H_, float); d = H_-S_; n = np.array([-d[1], d[0]])/(np.linalg.norm(d)+1e-6); E = (S_+H_)/2+n*bel; G.uzuv(t, [S_, E, H_], en, r1, 9, r2)
# ---------- gerçek örtüden düz levhalar ----------
def levha(ad, kut, w=960, h=540, r=2, par=1.05):
    """kut: (x0, y0, x1, y1) kaynağın oranı; temizlenmiş düz renk, diske önbellek"""
    import hashlib; f = f"{V}/filmveri/lev_{ad}_{hashlib.md5(repr((kut, w, h, r, par)).encode()).hexdigest()[:8]}.png"
    if not os.path.exists(f):
        import kadro as Q; a = cv2.imread(f'{V}/tam/{ad}.jpg'); H, B = a.shape[:2]; c = a[int(kut[1]*H):int(kut[3]*H), int(kut[0]*B):int(kut[2]*B)]; k = max(1., c.shape[1]/(w*2.2)); c = cv2.resize(c, None, fx=1/k, fy=1/k, interpolation=cv2.INTER_AREA); c = Q.temiz(c, r); c = cv2.resize(c, (w, h), interpolation=cv2.INTER_AREA if c.shape[1] > w else cv2.INTER_CUBIC); cv2.imwrite(f, np.clip(c.astype(f32)*par, 0, 255).astype(np.uint8))
    return cv2.imread(f).astype(f32)/255
def tuy(t, x, y, sc, rot=0., ac=1., n=5):
    """tüyden pelerin: kat kat yaprak; ac: kanat açıklığı"""
    t.yer(x, y, sc, rot); C = [(KREM, KAH), (MAV, CIV), (ALT, KAH), (PET, CIV), (KREM, KIR2)]
    for j in range(n-1, -1, -1):
        for s in (1, -1):
            for i in range(6):
                q = (.15+i*.27)*ac*(1.25-.09*j)-.05; L = 210+j*92+18*(i % 2); c, z = math.sin(q)*s, math.cos(q); b = np.array([c*30, z*30]); u = np.array([c*L, z*L]); m = np.array([z, -c])*(30+j*3); p = [b, b*.4+u*.6+m, u, b*.4+u*.6-m]; t.dolu(p, C[(j+i) % 2+(j % 2)*2 if j < 4 else 4][0], KAH, 6); t.cizgi([b, u*.94], C[j % 5][1], 5)
    t.dolu([(-70, -30), (70, -30), (90, 40), (0, 80), (-90, 40)], ALT, KAH, 7); t.yer()
def kopek(t, x, y, sc, ayna=1, tasma=0., kuyruk=0., bas=0.):
    r, r2 = R('8E8468'), R('5D5642'); t.yer(x, y, sc, 0, ayna)
    t.cizgi([(-150, -150), (-215, -190-40*kuyruk), (-235, -260-50*kuyruk)], KAH, 26); t.cizgi([(-150, -150), (-215, -190-40*kuyruk), (-235, -260-50*kuyruk)], r, 14)
    for a in (-120, -70, 90, 135): t.dolu([(a-20, -90), (a+20, -90), (a+16, 0), (a+34, 6), (a-16, 6)], r2, kal=8)
    g = [(-165, -170), (-60, -196), (110, -210), (165, -160), (140, -90), (0, -78), (-150, -76)]; t.dolu(g, r, kal=9); t.cizgili(g, (r, r, r2), 34, .3); t.cizgi(g, KAH, 9, True)
    b = [(100, -190), (120, -300+bas*20), (190, -330+bas*24), (262, -292+bas*30), (300, -250+bas*36), (286, -226+bas*36), (210, -222+bas*24), (176, -160)]; t.dolu(b, r, kal=9); t.dolu([(118, -300+bas*20), (92, -250+bas*20), (120, -226+bas*20), (150, -300+bas*20)], r2, KAH, 7); t.dolu([(196, -296+bas*24), (212, -290+bas*24), (200, -280+bas*24)], KAH, None); t.dolu([(286, -254+bas*36), (304, -248+bas*36), (292, -234+bas*36)], KAH, None)
    if tasma > .5: t.dolu([(98, -218), (190, -196), (180, -164), (94, -186)], ALT, KAH, 7); [t.dolu([(112+q*24, -206+q*6), (120+q*24, -196+q*6), (112+q*24, -186+q*6), (104+q*24, -196+q*6)], KIR, None) for q in range(3)]
    t.yer()
def bulut(t, x, y, sc, r=KREM): t.yer(x, y, sc); p = [(-190, 30), (-190, 0), (-130, 0), (-130, -36), (-60, -36), (-60, -70), (40, -70), (40, -40), (110, -40), (110, -6), (190, -6), (190, 30)]; t.dolu(p, r, KAH, 7); t.cizgi([(-150, 14), (150, 14)], SOM, 7); t.yer()
