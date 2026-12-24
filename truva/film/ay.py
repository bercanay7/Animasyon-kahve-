"""Gece göğü: gümüş ay (yüzsüz), altın yıldızlar, denizdeki ışık yolu. Levhanın diliyle: ak mine, leylak gölge, ince siyah çizgi, altın fırça vuruşu.
  sehir_isigi(kam, u)                    166r_z'yi pencereleri sırayla sönerek çizer (K döndürür)
  yildiz(K, kam, t)                      166r_z'nin göğüne yıldız serper (ağaçların arkasında kalır)
  ay(K, kam, x, y, r, t)                 varsayılan yer x=1040, y=-70, r=46 (tuval y=-320'ye kadar boş gök)
  yol(K, kam, t, x=1040)                 ışık yolu: üst deniz (y 167..330) ve liman (y 690..1115); deniz maskesiyle binaların arkasında kalır
  sigdir(kam)                            kamerayı levhanın içinde tutar (taşarsa görüntü bulanır)
Bütün konumlar dünya birimi. K = levha('166r_z').ciz(kam); yerinde değişir. Sıra: yildiz, ay, yol, sonra parçalar."""
import json, math, os, functools, numpy as np, cv2
f32 = np.float32; R = lambda *q: np.array(q, f32)
MASKE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca', 'g_maske.png')      # 1x, kökü (0,-320): kırmızı gök, yeşil deniz
UST = 320; ALTIN = R(.40, .74, .93); GUMUS = R(.955, .945, .945)
@functools.lru_cache(None)
def _m(): return cv2.imread(MASKE)
@functools.lru_cache(None)
def pencereler():
    """166r_z'de yanan pencereler, sönme sırasıyla: [(x, y, en, boy, parlaklık)] dünya birimi"""
    return [tuple(q) for q in json.load(open(os.path.join(os.path.dirname(MASKE), 'g_pencere.json')))]
def sehir_isigi(kam, u=0., sure=1.6, guc=1.):
    """166r_z'yi pencereleri u kadar sönmüş çizer, K döndürür (levha('166r_z').ciz(kam) yerine). u=0 hepsi yanar, u=1 hepsi sönük; pencereler() sırasıyla tek tek söner. u'yu geri oynatınca aynı sırayla tersine yanar. guc: pencere ışığını artırır (geniş planda 2 iyi)"""
    from motor import levha, W, H; A = levha('166r_zs').ciz(kam)
    if u >= 1: return A
    B = levha('166r_z').ciz(kam)
    if u <= 0 and guc == 1: return B
    P = pencereler(); n = len(P); T, z = _ek(kam); m = np.zeros((H, W), f32)
    for i, (x, y, a, b, g) in enumerate(P):
        v = float(np.clip((u*(n+sure)-i)/sure, 0, 1)); v = 1-v*v*(3-2*v); X0, Y0 = T(x-9, y-9); X1, Y1 = T(x+a+9, y+b+9); X0, Y0, X1, Y1 = max(0, int(X0)), max(0, int(Y0)), min(W, int(X1)+1), min(H, int(Y1)+1)
        if v > 0 and X1 > X0 and Y1 > Y0: m[Y0:Y1, X0:X1] = np.maximum(m[Y0:Y1, X0:X1], v)
    m = m[..., None]; return A[0]+(B[0]-A[0])*m*guc, A[1]+(B[1]-A[1])*m
def maske(kam, ne='deniz'):
    """ekran boyunda 0..1: 166r'nin göğü ya da denizi"""
    from motor import W, H, S; X, Y, z = kam; z = z*S; M = np.array([[z, 0, W/2-X*z], [0, z, H/2-(Y+UST)*z]], f32); return cv2.warpAffine(_m()[..., 1 if ne == 'deniz' else 2], M, (W, H), flags=cv2.INTER_LINEAR if z > .5 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255
def sigdir(kam, x0=0., y0=-320., x1=1193., y1=1419.):
    """kamerayı 166r levhasının içinde tutar. Kare kenarı taşarsa motor en küçük düzeye düşer (bulanık ve aynalı görüntü); en küçük z = 1.61"""
    from motor import W, H, S; X, Y, z = kam; z = max(z, W/S/(x1-x0)+.002, H/S/(y1-y0)+.002); a, b = W/S/2/z+.6, H/S/2/z+.6; return (min(max(X, x0+a), x1-a) if x1-x0 > 2*a else (x0+x1)/2, min(max(Y, y0+b), y1-b), z)
def _g(s, a): return float(np.random.default_rng(s*7919+a*104729+29).random())
def _ek(kam):
    from motor import W, H, S; X, Y, z = kam; z = z*S; return lambda x, y: ((x-X)*z+W/2, (y-Y)*z+H/2), z
def _yama(F, x0, y0, x1, y1):
    H, W = F.shape[:2]; x0, y0, x1, y1 = max(0, int(x0)), max(0, int(y0)), min(W, int(x1)+1), min(H, int(y1)+1); return None if x1-x0 < 2 or y1-y0 < 2 else (slice(y0, y1), slice(x0, x1))
def _vurus(F, q, renk, a, sl=None):
    """çokgen (ekran pikseli) dolgu, yumuşak kenar"""
    m = _yama(F, q[:, 0].min()-2, q[:, 1].min()-2, q[:, 0].max()+2, q[:, 1].max()+2)
    if m is None: return
    y0, x0 = m[0].start, m[1].start; z = np.zeros((m[0].stop-y0, m[1].stop-x0), np.uint8); cv2.fillPoly(z, [np.round((q-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); z = z.astype(f32)[..., None]/255*a
    if sl is not None: z = z*sl[m][..., None]
    F[m] = F[m]*(1-z)+R(*renk)*z
def _cizik(x0, x1, y, w, z, T, kav=0., n=9):
    """yatay fırça vuruşu: iki ucu incelen (dünya birimi) -> ekran çokgeni"""
    u = np.linspace(0, 1, n); g = w*.5*np.sin(math.pi*np.clip(u, .02, .98))**.6; x = x0+(x1-x0)*u; yy = y+kav*np.sin(math.pi*u); return np.array([T(a, b) for a, b in zip(np.r_[x, x[::-1]], np.r_[yy-g, (yy+g)[::-1]])])
def ay(K, kam, x=1040., y=-70., r=46., t=0., a=1., hale=1., bulut=1.):
    """gümüş ay: yüz yok. Leylak gölgeli ak mine, ince siyah çizgi, çevresinde sönük ışık halkası ve levhadaki gibi yatay altın bulut çizgileri"""
    F, E = K; T, z = _ek(kam); X, Y = T(x, y); q = r*z
    if a <= 0 or q < 1: return K
    m = _yama(F, X-q*5.5, Y-q*5.5, X+q*5.5, Y+q*5.5)
    if m is None: return K
    yy, xx = np.mgrid[m[0], m[1]].astype(f32); dx, dy = (xx-X)/q, (yy-Y)/q; d = np.sqrt(dx*dx+dy*dy); f = F[m]
    if hale > 0: nf = 1+.05*math.sin(t*.7); h = np.exp(-np.clip(d-1, 0, None)*1.05)*.30+np.exp(-np.clip(d-1, 0, None)*3.6)*.34; h = h*np.clip((5.4-d)/2.4, 0, 1); f += (h*hale*nf*a)[..., None]*R(.80, .60, .47); hl = np.exp(-((d-1.62)/.035)**2)*.10+np.exp(-((d-2.3)/.05)**2)*.05; f += (hl*hale*a)[..., None]*R(.9, .8, .7)
    aa = 1/max(q, 1); al = np.clip((1-d)/aa/1.2+.5, 0, 1)*a; ic = np.clip((1-d-.030)/aa/1.2+.5, 0, 1); zn = np.sqrt(np.clip(1-d*d, 0, 1)); isik = np.clip(.60*zn+.30*(-dx*.55-dy*.70)+.30, 0, 1); n = _doku(dx, dy); leke = np.clip(n-.22, 0, 1); leke = leke*leke*(3-2*leke); L = np.clip(isik-.34*leke*np.clip(1.25-d, 0, 1), 0, 1)[..., None]; c = R(.62, .54, .54)*(1-L)+GUMUS*L; c = c*(1-.05*np.clip(_doku(dx*3.1+4, dy*3.1), -1, 1))[..., None]
    c = R(.060, .042, .052)*(1-ic[..., None])+c*ic[..., None]; f *= 1-al[..., None]; f += c*al[..., None]; e = E[m]; e *= 1-al[..., None]; e += al[..., None]*R(0, .5, .5)
    if bulut > 0:                                    # önünden geçen birkaç altın bulut çizgisi
        for j, (bx, by, L_, w) in enumerate(((-1.45, .30, 1.35, .050), (-.50, .40, 1.75, .040), (.25, .66, 1.25, .045), (-1.05, .80, .95, .035), (.75, .16, .85, .032), (-1.9, .52, .7, .03))): o = .06*math.sin(t*.05+j)+t*.004; _vurus(F, _cizik(x+(bx+o)*r, x+(bx+o+L_)*r, y+by*r, w*r, z, T, -.02*r), ALTIN*(.92+.1*_g(j, 3)), .82*a*bulut)
        for j, (bx, by, s) in enumerate(((-.62, .22, .11), (-.45, .20, .14), (-.28, .24, .10), (.62, .53, .12), (.80, .50, .14), (.97, .55, .09))): o = .06*math.sin(t*.05+j//3)+t*.004; u = np.linspace(0, 2*math.pi, 20); _vurus(F, np.array([T(x+(bx+o+s*math.cos(p))*r, y+(by+s*.62*math.sin(p))*r) for p in u]), ALTIN*(.95+.08*_g(j, 5)), .85*a*bulut)
    return K
def _doku(u, v):
    """ayın üstündeki yumuşak lekeler (yüz okunmasın diye dağınık, bakışımsız)"""
    r = np.zeros_like(u)
    for a, b, s, k in ((-.34, -.30, .30, .62), (.10, -.46, .24, .42), (.38, -.06, .26, .40), (-.10, .10, .20, .30), (.22, .46, .30, .36), (-.52, .30, .22, .26), (.60, .34, .16, .22)): r += k*np.exp(-((u-a)/s)**2-((v-b)/(s*.72))**2)
    return r
def yildiz(K, kam, t=0., n=150, a=1., kutu=(0, -315, 1193, 150), tohum=3, gok=True, bosluk=None):
    """altın yıldızlar: çoğu nokta, birkaçı altı kollu ışıltı; ağır ağır kırpar. gok=False: maske kullanma (başka levha). bosluk=(x,y,r): ayın çevresi boş kalır"""
    F = K[0]; T, z = _ek(kam); x0, y0, x1, y1 = kutu; H, W = F.shape[:2]; mk = maske(kam, 'gok') if gok else None; b = bosluk or (1040, -70, 78)
    for j in range(n):
        u, v = _g(tohum, j*5), _g(tohum, j*5+1); x, y = x0+(x1-x0)*u, y0+(y1-y0)*v**1.15; X, Y = T(x, y)
        if not (4 < X < W-4 and 4 < Y < H-4) or math.hypot(x-b[0], y-b[1]) < b[2]: continue
        g = 1. if mk is None else float(mk[int(Y), int(X)])
        if g < .5: continue
        s = _g(tohum, j*5+2); r = (.55+1.5*s**4)*max(z, .55); p = (.62+.38*math.sin(t*(.6+1.3*_g(tohum, j*5+3))+j*1.9))*(.55+.45*s)*a; m = _yama(F, X-r*5-2, Y-r*5-2, X+r*5+2, Y+r*5+2)
        if m is None: continue
        yy, xx = np.mgrid[m[0], m[1]].astype(f32); d = np.hypot(xx-X, yy-Y); al = np.clip(r-d+.5, 0, 1)
        if s > .80:                                  # altı ince kol
            th = np.arctan2(yy-Y, xx-X)+.26+j; ko = np.abs(np.sin(th*3))*d; al = np.maximum(al, np.clip(.55*max(1, z*.35)*(1-d/(r*4.4))-ko/3+.35, 0, 1)*(d < r*4.4))
        F[m] = F[m]*(1-(al*p)[..., None])+ALTIN*(al*p)[..., None]; F[m] += (np.exp(-(d/(r*2.2))**2)*.10*p)[..., None]*ALTIN
    return K
def yol(K, kam, t=0., x=1040., a=1., y=((168, 332, 10, 44), (668, 1118, 40, 78)), n=(34, 58), deniz=True, tohum=6, kay=None, renk=None):
    """denizde kırılan ay ışığı: ortada sık, kenarda seyrek ak vuruşlar; ağır ağır yanıp söner. y: ((üst, alt, üstteki yarı en, alttaki yarı en), ...). kay: ikinci denizde yolun ortası (varsayılan x+14). renk: BGR, varsayılan gümüş; ateşin yansıması için (.16, .42, .95)"""
    vr = GUMUS if renk is None else R(*renk); hr = R(.80, .74, .70) if renk is None else R(*renk)*.9
    F, E = K; T, z = _ek(kam); mk = maske(kam) if deniz else None; H, W = F.shape[:2]
    for b, ((y0, y1, w0, w1), N) in enumerate(zip(y, n)):
        ox = x if b == 0 else (x+14 if kay is None else kay); A, B = T(ox, y0), T(ox, y1); m = _yama(F, A[0]-w1*2.4*z, A[1], A[0]+w1*2.4*z, B[1])
        if m is None: continue
        yy, xx = np.mgrid[m[0], m[1]].astype(f32); v = np.clip((yy-A[1])/max(1, B[1]-A[1]), 0, 1); en = (w0+(w1-w0)*v)*z; g = np.exp(-((xx-A[0])/(en*1.15))**2)*np.clip(v*12, 0, 1)*np.clip((1-v)*9, 0, 1)*.20*a; g = g if mk is None else g*mk[m]; F[m] += g[..., None]*hr
        for j in range(N):
            v = (j+.5+.5*(_g(tohum+b, j)-.5))/N; yj = y0+(y1-y0)*v; en = w0+(w1-w0)*v
            for q in range(3): r = [_g(tohum+b*9, j*31+q*7+i) for i in range(5)]; fz = t*(.45+.6*r[0])+r[1]*6.28; p = max(0., math.sin(fz))**.7 if q else .55+.45*math.sin(fz); u = (r[2]-.5)*(1.1 if q == 0 else 2.6)*(1+.10*math.sin(t*.3+j)); L = en*(.95 if q == 0 else .42)*(.55+.75*r[3]); X = ox+u*en+3.*math.sin(t*.5+j*.9); _vurus(F, _cizik(X-L*.5, X+L*.5, yj+r[4]*2.2, (1.15 if q == 0 else .75)*(1+.6*v+(.5 if b else 0)), z, T, -.5), vr, p*a*(.94 if q == 0 else .66), mk)
    return K
