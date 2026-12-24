"""Filmin ortak takımı: zaman, oyuncular, salon, eşyalar, kumaşa geçiş. Ölçü birimi 1920x1080; resimler 960x540 düz renk çizilir, dokuma motoru ipliğe çevirir."""
import sys, os, json, math; from cizim import *; import gelin as G, metal, dokuma
V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; _z = json.load(open(V+'/filmveri/zaman.json')); Z, W, SURE = _z['Z'], _z['W'], _z['D']; FPS = 30
sg = lambda t, a, b: float(np.clip((t-a)/(b-a+1e-9), 0, 1)); ss = lambda q: q*q*(3-2*q); yay = lambda t, a, f=3.2, s=5.: 0. if t < a else math.exp(-(t-a)*s)*math.sin((t-a)*f*2*math.pi)
A = lambda i, e=0: Z[i][e]
def S(i, kelime, e=0, n=0):
    """i cümlesinde 'kelime' ile başlayan (n.) sözcüğün başı (e=0) ya da sonu (e=1)"""
    L = [w for w in W[i] if w[0].lower().strip('.,:?!').startswith(kelime.lower())]; assert L, (i, kelime, [w[0] for w in W[i]]); return L[min(n, len(L)-1)][1+e]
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
GOZ = dict(heimdall=(301, 1317, 1.05), loki=(668, 1291, 1.25), kizkardes=(1263, 1308, 1.), freyja=(1560, 842, 2.7))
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
        _C[k] = cv2.resize(i, (max(2, int(i.shape[1]*b/i.shape[0])), b), interpolation=cv2.INTER_AREA)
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
    for p, bk in (([(820, 60), (872, 60), (872, 114), (820, 114)], [(846, 88)]), ([(774, 126), (872, 126), (872, 156), (840, 163), (830, 182), (774, 182)], [(800, 152), (850, 140)]), ([(544, 164), (597, 164), (597, 208), (544, 208)], [(570, 188)])):
        m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(p)], 1); q = a[m > 0]; k = q[(q[:, 2] > q[:, 1]*1.9) & (q[:, 2] > .4)]; r = np.median(k, 0); n = (cv2.GaussianBlur(np.random.default_rng(5).random(a.shape[:2], f32), (0, 0), 6)-.5)*.9
        a = np.where((m > 0)[..., None], r*(1+n[..., None]), a).astype(f32)
        for x, y in bk: cv2.fillPoly(a, [np.array([(x, y-9), (x+8, y), (x, y+9), (x-8, y)])], tuple(float(v) for v in R('C08A6A')))
    return a
SALON = duvar_temiz(SALON)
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
def kral(a, M, yuz='sakin'):
    if yuz not in _KR: _KR[yuz] = kral_kes(yuz)
    return yerlestir(*_KR[yuz], M, a)
def don(x, y, sc, rot=0., px=960, py=430, ayna=1): c, n = math.cos(rot)*sc, math.sin(rot)*sc; B = np.array([[c*ayna, -n], [n*ayna, c]]); return np.hstack([B, (np.array([x, y])-B@np.array([px, py]))[:, None]])
def _bos():
    t = Tuval(); t.a = SALON.copy(); q = np.array(KRAL); c = q.mean(0); b = c+(q-c)*1.02
    def f(t):
        t.dolu(b, R('8C3428'), None)
        for j in range(8):
            for i in range(7): t.dolu([(760+i*78+39*(j % 2)+dx, 190+j*72+dy) for dx, dy in ((0, -15), (12, 0), (0, 15), (-12, 0))], R('B07A62'), None)
    t.icine(b, f); t.dolu([(700, 704), (1240, 704), (1240, 720), (700, 720)], KAH, None); return t.a
BOS = _bos(); UZUN = np.hstack([BOS[:, ::-1], BOS])                      # iki salon boyu: kralın kaçtığı uzak uç
MASA = np.zeros((540, 960), np.uint8); cv2.fillPoly(MASA, [np.array([(68, 352), (380, 366), (560, 356), (860, 353), (920, 356), (920, 540), (0, 540), (0, 352)])], 1); MASA = MASA > 0
def egil(a, x, y, r, aci):
    """gerçek figürün başını eğer: (x,y) boyun, r etki yarıçapı"""
    if abs(aci) < 1e-3: return a
    Y, X = np.mgrid[0:540, 0:960].astype(f32); dx, dy = X*2-x, Y*2-y; w = np.clip(1.25-np.sqrt((dx/r)**2+((dy+r*.75)/r)**2), 0, 1); w = w*w*(3-2*w)*np.clip((40-dy)/90, 0, 1); q = -aci*w; c, n = np.cos(q), np.sin(q); return cv2.remap(a, (x+dx*c-dy*n)/2, (y+dx*n+dy*c)/2, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
# ---------- eşyalar ----------
def okuz(t, x, y, sc, isir=(), rot=0.):
    t.yer(x, y, sc, rot); E1, E2 = R('8A4526'), R('6B2F1D')
    for a in (-250, -170, 170, 245): t.dolu([(a-26, 60), (a+26, 60), (a+16, 190), (a+22, 214), (a-18, 214), (a-14, 190)], E2, kal=9)
    g = [(-330, -60), (-260, -130), (60, -140), (270, -120), (345, -30), (320, 80), (200, 120), (-210, 120), (-320, 70)]; t.dolu(g, E1, kal=11); t.cizgili([(-290, -50), (-240, -104), (60, -112), (255, -92), (315, -25), (292, 62), (190, 94), (-200, 94), (-290, 52)], (E1, R('A65A30'), E1, E2), 44, .22); t.cizgi(g, KAH, 11, True)
    t.cizgi([(340, -40), (410, -10), (400, 90), (424, 130)], KAH, 13)
    b = [(-300, -150), (-420, -170), (-520, -60), (-540, 30), (-470, 66), (-390, 30), (-300, 40)]; t.dolu(b, E1, kal=11); t.dolu([(-540, 30), (-520, -20), (-450, 0), (-440, 58), (-470, 66)], SOM, KAH, 7); t.cizgi([(-468, -78), (-430, -78)], KAH, 11); t.cizgi([(-452, -92), (-446, -62)], KAH, 8)
    for d in (0, 70): t.dolu([(-430+d, -160), (-470+d, -230), (-440+d, -300), (-412+d, -306), (-428+d, -238), (-392+d, -166)], ALT, KAH, 8)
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
    if kil: t.cizgi([(-110, 0), (90, 0)], KREM, 10); [t.cizgi([(q-10, -30+abs(q)*.1), (q, 0), (q-10, 30-abs(q)*.1)], KREM, 7) for q in range(-80, 70, 30)]; t.dolu([(90, -34), (150, 0), (90, 34)], KREM, KAH, 7); t.dolu([(-110, 0), (-160, -34), (-160, 34)], KREM, KAH, 7)
    else:
        t.dolu([(-100, 0), (-175, -56), (-150, 0), (-175, 56)], SOM, KAH, 8); p = [(-110, 0), (-40, -50), (60, -48), (145, 0), (60, 48), (-40, 50)]; t.dolu(p, SOM, KAH, 9); t.disli((-62, -34), (66, -34), KIR, 24, 26); t.cizgi([(-80, 14), (70, 14)], KREM, 9); t.dolu([(-14, -48), (30, -84), (44, -48)], KIR, KAH, 7); t.dolu([(84, -36), (145, 0), (84, 36)], KREM, KAH, 6); t.dolu([(98, -14), (112, -4), (98, 8), (86, -4)], KAH, None)
    t.yer()
def el(t, x, y, sc=1., yon=1): t.yer(x, y, sc, 0, yon); t.dolu([(-46, -30), (10, -52), (58, -30), (64, 20), (20, 50), (-46, 34)], G.TEN, KAH, 9); [t.cizgi([(18, q), (58, q-4)], KIR, 5) for q in (-18, 2, 22)]; t.yer()
CEKIC = [(-26, -330), (26, -330), (26, -120), (120, -120), (190, -70), (190, 30), (120, 60), (0, 96), (-120, 60), (-190, 30), (-190, -70), (-120, -120), (-26, -120)]
def cekicbos(co, x, y, sc, rot=0., g=1.):
    """yokluk: kumaşta çekiç biçiminde sökük (cozuk haritasına yazar)"""
    c, n = math.cos(rot)*sc/2, math.sin(rot)*sc/2; q = np.array([(x/2+a*c-b*n, y/2+a*n+b*c) for a, b in CEKIC]); m = np.zeros((540, 960), f32); cv2.fillPoly(m, [np.round(q*16).astype(np.int32)], float(g), cv2.LINE_8, 4); return np.maximum(co, m)
def dev(t, x, y, sc, renk=None, goz=0., kol=0., yuz=1):
    """dev: iri, taş renginde, küçük başlı gövde"""
    r = renk or R('54604F'); r2 = tuple(v*.72 for v in r); t.yer(x, y, sc)
    for s in (1, -1): t.dolu([(s*40, -300), (s*210, -300), (s*200, 0), (s*50, 0)], r2, kal=11)
    g = [(-150, -1010), (-330, -940), (-380, -640), (-290, -280), (290, -280), (380, -640), (330, -940), (150, -1010)]; t.dolu(g, r, kal=12); t.cizgili(g, (r, r, r2), 60, .35); t.cizgi(g, KAH, 12, True)
    for s in (1, -1): yk = kol*(520 if s > 0 else 200); p = [(s*300, -900), (s*470, -700-yk*.3), (s*430, -420-yk)]; G.uzuv(t, p, 150, r2, 11); t.dolu([(s*430-56, -450-yk), (s*430+56, -450-yk), (s*430+64, -350-yk), (s*430-64, -350-yk)], r, KAH, 10)
    b = [(-120, -1240), (0, -1290), (120, -1240), (150, -1110), (90, -960), (-90, -960), (-150, -1110)]; t.dolu(b, r, kal=11); t.dolu([(-90, -1060), (90, -1060), (120, -960), (0, -860), (-120, -960)], r2, KAH, 8)
    for s in (1, -1): t.dolu([(s*20, -1130), (s*56, -1156), (s*92, -1130), (s*56, -1108)], KETEN if goz < .5 else R('F2B24A'), KIR2, 6); t.dolu([(s*56-9, -1144), (s*56+9, -1144), (s*56+9, -1120), (s*56-9, -1120)], KAH, None)
    t.yer()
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
    F = kumas(k).doku(a, ortu, yas=yas, cozuk=coz, sok=sok)
    for f in met_:
        if f: F = f(F)
    if zoom and abs(zoom[0]-1) > 1e-4 or zoom and zoom[0] != 1.: z, x, y = zoom; F = cv2.warpAffine(F.astype(f32), np.float32([[z, 0, x*(1-z)], [0, z, y*(1-z)]]), (1920, 1080), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return F*isik if isik != 1. else F
def dalga(F, x, y, t, a, guc=26., hiz=1500.):
    """çarpma dalgası: kumaş halka halka kabarır"""
    if t < a or t > a+1.6: return F
    r = (t-a)*hiz; Y, X = np.mgrid[0:1080, 0:1920].astype(f32); d = np.sqrt((X-x)**2+((Y-y)*1.4)**2); q = np.exp(-((d-r)/110)**2)*math.exp(-(t-a)*2.4); return cv2.remap(F.astype(f32), X-(X-x)/(d+1)*q*guc, Y-(Y-y)/(d+1)*q*guc, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)*(1-.32*q*np.clip((d-r)/110, -1, 1)*2)[..., None]
