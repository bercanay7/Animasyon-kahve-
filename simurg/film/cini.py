"""Çini duvarı: boyayı karolara böler, sırlar, ışıkta parlatır. Boya skia ile düz çizilir; malzeme burada hesaplanır.
Tek fizik: her karo kendi eğimiyle ışığı yakalar. Eğim değişince parıltı gezer, sır sönünce boya matlaşır, boya çekilince karo beyaz kalır."""
import os; os.environ.setdefault('NUMBA_NUM_THREADS', '1')
import numpy as np, skia, cv2, math
from numba import njit
W, H = 1920, 1080
AK = (242, 243, 236); KOB = (26, 60, 150); LAC = (15, 32, 96); TUR = (34, 156, 172); ZUM = (24, 118, 84); MER = (206, 58, 34); TAH = (20, 26, 40); SOL = (150, 178, 214); KUM = (214, 204, 182); GEC = (11, 22, 70)
def renk(c, a=1.): return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(max(0, min(1, a))*255))
def kar(a, b, t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def sm(x, a=0., b=1.): t = max(0., min(1., (x-a)/(b-a) if b != a else float(x >= a))); return t*t*(3-2*t)
def yay(t): return 1-(1-max(0., min(1., t)))**3
def _gur(n, k, tohum):                                                                # sarılabilir gürültü, 0..1
    r = np.random.default_rng(tohum); y = np.zeros((n, n), np.float32); g = 1.
    while k <= n//2:
        a = r.random((k, k), dtype=np.float32); a = np.pad(a, ((1, 2), (1, 2)), 'wrap'); b = cv2.resize(a, None, fx=n/k, fy=n/k, interpolation=cv2.INTER_CUBIC); o = int(n/k); y += g*b[o:o+n, o:o+n]; k *= 2; g *= .5
    y -= y.min(); return y/y.max()
def _catlak(n=1024, m=150, tohum=5):                                                  # sırın kılcal çatlağı: Voronoi kenarları
    r = np.random.default_rng(tohum); P = r.random((m, 2))*n; P = np.concatenate([P+[dx*n, dy*n] for dx in (-1, 0, 1) for dy in (-1, 0, 1)]).astype(np.float32)
    from scipy.spatial import cKDTree
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); g = _gur(n, 8, 9)*60; d, _ = cKDTree(P).query(np.stack([xx+g, yy+np.roll(g, 300, 0)], -1).reshape(-1, 2), k=2, workers=4); return np.exp(-((d[:, 1]-d[:, 0]).reshape(n, n)/1.1)**2).astype(np.float32)
_onb = os.path.join(os.environ.get('CINI_ONBELLEK', '/tmp/claude-0/s/591165240433/scratchpad/si'), 'doku.npz')
def _doku():
    if os.path.exists(_onb): z = np.load(_onb); return [z[k] for k in 'abcd']
    a = _gur(1024, 4, 1); b = np.random.default_rng(2).random((1024, 1024), dtype=np.float32); b = cv2.GaussianBlur(np.pad(b, 16, 'wrap'), (0, 0), 1.)[16:-16, 16:-16]; b = (b-b.mean())/b.std()*.5; c = _gur(1024, 4, 3); d = _catlak(); np.savez(_onb, a=a, b=b.astype(np.float32), c=c, d=d); return [a, b.astype(np.float32), c, d]
G_AL, G_IN, G_DAL, G_CAT = _doku()
def _ortam():                                                                         # sırda yansıyan oda: geniş yumuşak pencere, ince ikinci ışık; pencerede dikme yok (haç okunmasın)
    y, x = np.mgrid[0:540, 0:960].astype(np.float32); x = x/960; y = y/540; k = lambda v, a, b, s: 1/(1+np.exp(-(v-a)/s))*1/(1+np.exp((v-b)/s))
    np.seterr(over='ignore'); e = .62*k(x+.45*y, .31, .352, .003)+.40*k(x+.45*y, .372, .384, .002)+.20*k(x+.45*y, .86, .885, .003)+.13*k(x+.45*y, .20, .48, .05); return cv2.GaussianBlur(e, (0, 0), 1.2).astype(np.float32)
ORT = _ortam()
_r = np.random.default_rng(77); KE = _r.normal(0, 1, (64, 64, 6)).astype(np.float32).clip(-2, 2)   # karo başına: eğim x,y; kayma x,y; ton; kalınlık
@njit(cache=True, fastmath=True)
def _pis(A, B, yum, cx, cy, z, T, bos, isi, sir, egx, egy, don, rot, olc, i0, j0, isx, isy, guc, AL, IN, DAL, CAT, ORT, KE, derz, ayna, ayg, oy, acik):
    h, w = A.shape[:2]; o = np.empty((h, w, 3), np.uint8); nj, ni = bos.shape; Tz = T*z; iz = 1/z; zt = min(z, 1.8) if z < 5. else 1.8*5./z
    for y in range(h):
        vy = (y+oy-540.)*iz+cy; fj = vy/T; tj = math.floor(fj); qb = fj-tj-.5
        for x in range(w):
            vx = (x-960.)*iz+cx; fi = vx/T; ti = math.floor(fi); p = fi-ti-.5; q = qb
            jj = min(max(tj-j0, 0), nj-1); ii = min(max(ti-i0, 0), ni-1); kj = tj & 63; ki = ti & 63
            e0 = KE[kj, ki, 0]; e1 = KE[kj, ki, 1]; th = don[jj, ii]; ro = rot[jj, ii]; ol = olc[jj, ii]; arka = False; duz = True; golg = 1.
            if ol != 1. or ro != 0. or th != 0.:
                duz = False; p /= max(ol, 1e-3); q /= max(ol, 1e-3)
                if ro != 0.: cr = math.cos(ro); sr = math.sin(ro); p, q = p*cr+q*sr, -p*sr+q*cr
                if th != 0.:
                    ct = math.cos(th); arka = ct < 0; p /= max(abs(ct), .02); golg = .55+.45*abs(ct)
            ap = abs(p); aq = abs(q); m = max(ap, aq); r = .5-m; kn = r*Tz*max(ol, 1e-3) if ol > .02 else -99.
            mx = int(vx*1.0) & 1023; my = int(vy*1.0) & 1023; al = AL[my, mx]; inc = IN[my, mx]
            if kn < derz:                                                              # derz
                kc = max(0., min(1., derz-kn)); d0 = 126.+10*inc+18*al
            else: kc = 0.; d0 = 126.
            if kn < derz-1. :
                gm = max(0., min(1., (derz-kn-2.5)/7.)); d1 = 204.+14*inc+26*(al-.5); d2 = d0+(d1-d0)*gm      # geniş boşlukta açık sıva, ince derzde gri
                o[y, x, 0] = int(max(0, min(255, d2*1.0*acik))); o[y, x, 1] = int(max(0, min(255, d2*(.97-.01*gm)*acik))); o[y, x, 2] = int(max(0, min(255, d2*(.90-.03*gm)*acik))); continue
            tx = (DAL[(my*2) & 1023, (mx*2) & 1023]-.5)*7.; ty = (DAL[(my*2+400) & 1023, (mx*2+90) & 1023]-.5)*7.
            if duz: fx = x+(KE[kj, ki, 2]*.9+tx)*zt; fy = y+(KE[kj, ki, 3]*.9+ty)*zt
            else: fx = (((ti+.5+p)*T)-cx)*z+960.; fy = (((tj+.5+q)*T)-cy)*z+540.-oy
            fx = min(max(fx, 0.), w-1.001); fy = min(max(fy, 0.), h-1.001); sx = int(fx); sy = int(fy); u1 = fx-sx; v1 = fy-sy; K = B if arka else A
            w00 = (1-u1)*(1-v1); w01 = u1*(1-v1); w10 = (1-u1)*v1; w11 = u1*v1; pr = K[sy, sx, 0]*w00+K[sy, sx+1, 0]*w01+K[sy+1, sx, 0]*w10+K[sy+1, sx+1, 0]*w11; pg = K[sy, sx, 1]*w00+K[sy, sx+1, 1]*w01+K[sy+1, sx, 1]*w10+K[sy+1, sx+1, 1]*w11
            pb = K[sy, sx, 2]*w00+K[sy, sx+1, 2]*w01+K[sy+1, sx, 2]*w10+K[sy+1, sx+1, 2]*w11; pa = (K[sy, sx, 3]*w00+K[sy, sx+1, 3]*w01+K[sy+1, sx, 3]*w10+K[sy+1, sx+1, 3]*w11)/255.; pa_ = pa; b0 = bos[jj, ii]; ye = 1-b0
            su = AL[(my*3) & 1023, (mx*3) & 1023]; s = sir[jj, ii]; fir = DAL[(my*9+int(40*al)) & 1023, (mx*2) & 1023]; yo = .66+.26*su+.12*al+.40*(fir-.18)*(.5+su)+.035*inc; kenar = (pa-yum[sy, sx]/255.); yo -= .30*max(0., kenar)*s+.10*kenar
            tn = 1+.012*KE[kj, ki, 4]; br = (241-9*(1-s)+5*(al-.5))*tn; bg = (242-11*(1-s)+4*(al-.5))*tn; bb = (237-24*(1-s)-3*KE[kj, ki, 5])*tn+2*inc
            br += 1.6*inc*(1.6-s); bg += 1.6*inc*(1.6-s)
            pa *= ye; f = max(.55, min(1.45, yo))                                      # boya yoğunluğu: ince yerde açılır
            if pa > 0:
                uk = 1/max(pa_, 1e-3); cr_ = pr*uk; cg_ = pg*uk; cb_ = pb*uk; lum = (cr_*.3+cg_*.55+cb_*.15)/255.
                ac = max(0., f-.97)*.80*(1-lum); cr_ += (255-cr_)*ac*.55; cg_ += (255-cg_)*ac*.60; cb_ += (255-cb_)*ac*.75; ko = min(1., .80+.24*f) if f < .92 else 1.
                mt = 1-s; gr = (cr_+cg_+cb_)/3; cr_ = cr_*ko; cg_ = cg_*ko; cb_ = cb_*ko; cr_ += mt*((gr*.35+cr_*.65)*.80+48-cr_); cg_ += mt*((gr*.35+cg_*.65)*.80+46-cg_); cb_ += mt*((gr*.35+cb_*.65)*.80+42-cb_)
                br += (cr_-br)*pa; bg += (cg_-bg)*pa; bb += (cb_-bb)*pa
            nx = (e0*.030+egx[jj, ii])+(DAL[my, mx]-.5)*.022; ny = (e1*.030+egy[jj, ii])+(DAL[(my+311) & 1023, (mx+177) & 1023]-.5)*.022
            ke = r*Tz*ol-derz                                                          # karonun yuvarlak kenarı
            if ke < 7.*max(z, .4):
                u = 1-ke/(7.*max(z, .4)); u = u*u
                if ap > aq: nx += u*.55*(1 if p > 0 else -1)
                else: ny += u*.55*(1 if q > 0 else -1)
                kg = 1-.16*u; br *= kg; bg *= kg; bb *= kg
            ex = (x/w*.62+isx+nx*1.5) % 1.; ey = min(max((y+oy)/1080.*.62+isy+ny*1.5, 0.), .999); E = ORT[int(ey*539), int(ex*959)]
            sp = s*guc*E*(1-.30*min(1., pa)); ct_ = CAT[my, mx]; br -= ct_*9*s*(.35+1.2*E); bg -= ct_*9*s*(.35+1.2*E); bb -= ct_*8*s*(.35+1.2*E)
            if ayg > 0:                                                                # ayna: sırın arkası gümüş
                aa = ayg*(1-.0*pa); br += (ayna[sy, sx, 0]-br)*aa; bg += (ayna[sy, sx, 1]-bg)*aa; bb += (ayna[sy, sx, 2]-bb)*aa
            is_ = isi[jj, ii]
            if is_ > 0: v = is_*(.70+.5*al); br = br*(1-.55*is_)+v*255*.92; bg = bg*(1-.72*is_)+v*(96+70*al); bb = bb*(1-.80*is_)+v*(18+30*al)
            br = br*golg*acik; bg = bg*golg*acik; bb = bb*golg*acik
            br += (255-br)*sp*.62; bg += (255-bg)*sp*.62; bb += (255-bb)*sp*.60
            if kc > 0: br += (d0*acik-br)*kc; bg += (d0*.97*acik-bg)*kc; bb += (d0*.90*acik-bb)*kc
            o[y, x, 0] = int(max(0, min(255, br))); o[y, x, 1] = int(max(0, min(255, bg))); o[y, x, 2] = int(max(0, min(255, bb)))
    return o
class Duvar:
    """Bir karenin durumu. cx,cy: duvarın kare ortasındaki yeri; z: yakınlık; T: karo boyu. Karo dizileri dışarıdan değiştirilir."""
    def __init__(s, cx=960, cy=540, z=1., T=240, sir=1.):
        s.cx, s.cy, s.z, s.T = cx, cy, z, T; s.i0 = math.floor((cx-960/z)/T)-1; s.j0 = math.floor((cy-540/z)/T)-1; ni = math.ceil(1920/z/T)+3; nj = math.ceil(1080/z/T)+3; s.n = (nj, ni); y = lambda v: np.full((nj, ni), v, np.float32)
        s.bos, s.isi, s.sir, s.egx, s.egy, s.don, s.rot, s.olc = y(0), y(0), y(sir), y(0), y(0), y(0), y(0), y(1); s.isx = .0; s.isy = .0; s.guc = .9; s.derz = 1.6; s.acik = 1.; s.ayna = np.zeros((1, 1, 3), np.uint8); s.ayg = 0.; s.B = None
        jj, ii = np.mgrid[0:nj, 0:ni]; s.X = ((ii+s.i0+.5)*T).astype(np.float32); s.Y = ((jj+s.j0+.5)*T).astype(np.float32); s.R = KE[(jj+s.j0) & 63, (ii+s.i0) & 63]   # karo ortaları (duvar) ve sabit rastgeleler
    def ekle(s, c): c.translate(960, 540); c.scale(s.z, s.z); c.translate(-s.cx, -s.cy)
    def pisir(s, boya, S=1., gren=0):
        A = boya; yum = cv2.blur(A[..., 3], (int(15*S)|1, int(15*S)|1)); h, w = A.shape[:2]; B = A if s.B is None else s.B
        ay = s.ayna if s.ayg > 0 else np.zeros((1, 1, 3), np.uint8)
        return _pis(A, B, yum, s.cx, s.cy, s.z, float(s.T), s.bos, s.isi, s.sir, s.egx, s.egy, s.don, s.rot, s.olc, s.i0, s.j0, s.isx, s.isy, s.guc, G_AL, G_IN, G_DAL, G_CAT, ORT, KE, s.derz, ay, s.ayg, 0, s.acik)
def tuval(): y = skia.Surface.MakeRasterN32Premul(W, H); return y
def oku(y): a = np.zeros((H, W, 4), np.uint8); y.readPixels(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, W*4, 0, 0); return a
