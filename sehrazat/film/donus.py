"""Dönüşüm motoru: resim kesilmez, erimez; ötekine dönüşür. İki resmin dış çizgisi birbirine akar, içleri o çizgiyle birlikte bükülür."""

from sahne import *
def levha(f, *a, **k): p = Perde(); f(p, *a, **k); return p.al().copy()
def _esit(c, n):
    c = np.vstack([c, c[:1]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; s = np.arange(n)/n*d[-1]; return np.stack([np.interp(s, d, c[:, i]) for i in (0, 1)], -1)
def kontur(im, n=128, kapa=0, dilim=None, esik=34):
    """ışık levhasının dış çizgisi (piksel). kapa: ayrık parçaları birleştirir (cm), dilim: genişliğin (a, b) payı"""
    q = im.shape[1]/800.; m = (im.max(-1) > esik).astype(np.uint8)
    if kapa: K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(kapa*q)|1,)*2); m = cv2.morphologyEx(cv2.copyMakeBorder(m, 60, 60, 60, 60, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE, K)[60:-60, 60:-60]
    if dilim: x = np.nonzero(m.any(0))[0]; a, b = x[0], x[-1]+1; m[:, :int(a+(b-a)*dilim[0])] = 0; m[:, int(a+(b-a)*dilim[1]):] = 0
    C, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(C, key=cv2.contourArea)[:, 0].astype(float); return yonlu(_esit(c, n))
def yonlu(P): x, y = P.T; return P if (x*np.roll(y, -1)-y*np.roll(x, -1)).sum() > 0 else P[::-1]
def hizala(P, Q):
    """Q'nun başlangıcını P'ninkine en az yolla eşler"""
    f = lambda A: (A-A.mean(0))/(np.ptp(A, axis=0)+1e-6); a, b = f(P), f(Q); n = len(P); return np.roll(Q, -min(range(n), key=lambda i: ((a-np.roll(b, -i, 0))**2).sum()), 0)
def akis(PA, PB, u, k=.4):
    """çizginin akışı: gidilen yöndeki uç önce varır, kuyruk arkadan gelir"""
    d = PB.mean(0)-PA.mean(0); L = np.hypot(*d); q = (PA-PA.mean(0))@(d/L) if L > 4 else np.hypot(*(PA-PA.mean(0)).T); q = (q-q.min())/(np.ptp(q)+1e-6); w = np.clip(u*(1+k)-(1-q)*k, 0, 1); w = (w*w*(3-2*w))[:, None]; return PA*(1-w)+PB*w
def _bukum(M, P, x0, y0, w, h, ad=14):
    gx, gy = np.linspace(x0, x0+w-1, max(3, w//ad)), np.linspace(y0, y0+h-1, max(3, h//ad)); G = np.stack(np.meshgrid(gx, gy), -1); W_ = 1/(((G[:, :, None]-M[None, None])**2).sum(-1)+9.)**1.7; W_ /= W_.sum(-1, keepdims=True); D = (W_@(P-M)).astype(f32)
    mx, my = np.meshgrid(np.linspace(0, len(gx)-1, w, dtype=f32), np.linspace(0, len(gy)-1, h, dtype=f32)); D = cv2.remap(D, mx, my, cv2.INTER_LINEAR); yy, xx = np.mgrid[y0:y0+h, x0:x0+w].astype(f32); return xx+D[..., 0], yy+D[..., 1]
def morf(A, PA, B, PB, u, k=.4, par=.5):
    """A levhası B'ye dönüşür -> (levha, saydamlık, çizgi)"""
    PB = hizala(PA, PB); M = akis(PA, PB, u, k); h, w = A.shape[:2]; x0, y0 = np.maximum(0, np.floor(M.min(0))-3).astype(int); x1, y1 = np.minimum((w, h), np.ceil(M.max(0))+4).astype(int); O = np.zeros_like(A); al = np.zeros((h, w), np.uint8)
    if x1-x0 < 4 or y1-y0 < 4: return O, al, M
    a, b = (cv2.remap(I, *_bukum(M, P, x0, y0, x1-x0, y1-y0), cv2.INTER_LINEAR).astype(f32) for I, P in ((A, PA), (B, PB))); c = ss((u-.18)/.62); cv2.fillPoly(al, [np.round(M*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = al[y0:y1, x0:x1, None].astype(f32)/255
    q = a*(1-c)+b*c; q = q+(255-q)*np.array([1., .74, .40], f32)*par*math.sin(math.pi*min(1, max(0, u)))**2*.55; O[y0:y1, x0:x1] = np.clip(q*m, 0, 255); return O, al, M
def ustune(A, r): O, al, _ = r; m = al[..., None].astype(f32)/255; return (A*(1-m)+O).astype(np.uint8)
def cm(M, q): return np.stack([M[:, 0]/q-400, 640-M[:, 1]/q], -1)
_s = np.random.default_rng(91).uniform(0, 1, (620, 4))
def savrul(k, M, q, u, t, n=420, yay_=30., r=1.5):
    """dönüşürken çizgiden kopup yanında uçan benekler -> ışık katı"""
    g = math.sin(math.pi*min(1., max(0., u)))
    if g < .02: return None
    s = _s[:n]; P = cm(M, q); c = P.mean(0); p = P[(s[:, 0]*len(P)).astype(int)]; d = p-c; d = d/(np.hypot(*d.T)[:, None]+1e-6); a = s[:, 1]*6.283+t*2.4; p = p+d*(s[:, 2]**1.6*yay_*g)[:, None]+np.stack([np.cos(a), np.sin(a)], -1)*(5+12*s[:, 3:])*g; return benek(k, duvar(p)[0], r*(.6+.8*s[:, 3]), guc=g*(.35+.65*s[:, 1]))
def topla_isik(*L): L = [x for x in L if x is not None]; return sum(L[1:], L[0]) if L else None
def ekran_sekil(P, renk=(1., .93, .78), g=1., yum=1.2, hale=16, hg=.5):
    """havada duran ışık biçimi (ekran birimi) -> doğrusal ışık katı"""
    s, c = _yuzey(); c.drawPath(cok(P), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*renk, 1.))); I = s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(f32)/255; return (yay(I, yum)+yay_buyuk(I, hale)*hg)*g
def ekran_cizgi(P, w=4., renk=(1., .8, .5), g=1., hale=14, hg=.8):
    """havada parlayan kapalı çizgi (ekran birimi)"""
    s, c = _yuzey(); c.drawPath(egri([tuple(x) for x in np.asarray(P)[::3]], True), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color4f=skia.Color4f(*renk, 1.))); I = s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(f32)/255; return (I+yay_buyuk(I, hale)*hg)*g
donus_esit = _esit
def perdele(im, isik_):
    """bitmiş kareye ışık ekler (ekran karışımı)"""
    return (255-(255-im.astype(f32))*(1-np.clip(isik_[..., ::-1], 0, 1))).astype(np.uint8)
def poli(P, yum=1.): m = np.zeros((PH, PW), np.uint8); cv2.fillPoly(m, [np.round(np.asarray(P)*OLC*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; return (cv2.GaussianBlur(m, (0, 0), yum*OLC) if yum*OLC > .3 else m)[..., None]
__all__ = [n for n in dir() if not n.startswith('__')]
def tkontur(al4, n=170): return kontur(np.repeat(al4[0][..., 3:4], 3, -1), n, esik=90)
def tmorf(A, PA, B, PB, u, k=.25):
    """boyanmış figür (Tuval.al(): renk, ışık) başka bir figüre dönüşür -> (renk, ışık, çizgi)"""
    PB = hizala(PA, PB); M = akis(PA, PB, u, k); h, w = A[0].shape[:2]; x0, y0 = np.maximum(0, np.floor(M.min(0))-3).astype(int); x1, y1 = np.minimum((w, h), np.ceil(M.max(0))+4).astype(int); O = [np.zeros_like(A[0]), np.zeros_like(A[1])]
    if x1-x0 < 4 or y1-y0 < 4: return (*O, M)
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(M*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m[y0:y1, x0:x1, None].astype(f32)/255; c = ss((u-.15)/.7); MA, MB = _bukum(M, PA, x0, y0, x1-x0, y1-y0), _bukum(M, PB, x0, y0, x1-x0, y1-y0)
    for o, a, b in zip(O, A, B):
        q = cv2.remap(a, *MA, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32)*(1-c)+cv2.remap(b, *MB, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32)*c; o[y0:y1, x0:x1] = np.clip(q*255/np.maximum(q[..., 3:4], 60)*m, 0, 255)
    return O[0], O[1], M
def ekran_savrul(M, u, t, n=300, yay_=70., r=2.4, renk=(1., .78, .42)):
    """tmorf çizgisinden uçuşan benekler (ekran)"""
    g = math.sin(math.pi*min(1., max(0., u)))
    if g < .02: return None
    s = _s[:n]; P = M/OLC; c = P.mean(0); p = P[(s[:, 0]*len(P)).astype(int)]; d = p-c; d = d/(np.hypot(*d.T)[:, None]+1e-6); a = s[:, 1]*6.283+t*2.4; p = p+d*(s[:, 2]**1.6*yay_*g)[:, None]+np.stack([np.cos(a), np.sin(a)], -1)*(8+20*s[:, 3:])*g; s_, cn = _yuzey()
    for (x, y), q in zip(p, s): cn.drawCircle(float(x), float(y), float(r*(.6+.8*q[3])), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*renk, float(g*(.35+.65*q[1])))))
    I = s_.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(f32)/255; return I*2.2+yay_buyuk(I, 12)*1.4
__all__ = [n for n in dir() if not n.startswith('__')]
def ekran_yol(P, w=5., renk=(1., .95, .88), g=1., hale=14, hg=1.2):
    """havada parlayan açık çizgi (ekran birimi)"""
    s, c = _yuzey(); q = skia.Path(); q.moveTo(*map(float, P[0])); [q.lineTo(*map(float, x)) for x in P[1:]]; c.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color4f=skia.Color4f(*renk, 1.))); I = s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(f32)/255; return (I+yay_buyuk(I, hale)*hg)*g
__all__ = [n for n in dir() if not n.startswith('__')]
