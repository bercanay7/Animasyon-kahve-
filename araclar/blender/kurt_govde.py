"""Kurt başı: anatomi uzaklık alanıyla yontulur (kafatası, elmacık yayı, çiğneme kası, dudak, diş eti), yürüyen küplerle ağa çevrilir.
Eksenler cm: x ileri (burun +), y yan, z yukarı. Çıktı: kurt.npz (ağ, maskeler, diş, dil, göz yerleri). python kurt_govde.py CIKTI.npz [adim]
"""
import numpy as np, sys, math, time
from skimage import measure
AC = math.radians(62)                       # çene açıklığı
MEN = np.array([-4.5, 0., .4])              # çene menteşesi
KUL = [-.72, .36, 1.0]                      # kulak ekseni: öfkede geriye yatar
GOZ = np.array([2.1, 3.75, 6.2]); GR = 1.42
def smin(a, b, k): h = np.maximum(k-np.abs(a-b), 0)/k; return np.minimum(a, b)-h*h*h*k/6
def smax(a, b, k): return -smin(-a, -b, k)
def elip(p, c, r, d=0.):                    # d: xz düzleminde eğim
    x, y, z = p[0]-c[0], p[1]-c[1], p[2]-c[2]
    if d: cs, sn = math.cos(d), math.sin(d); x, z = x*cs+z*sn, -x*sn+z*cs
    k0 = np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2); k1 = np.sqrt((x/r[0]**2)**2+(y/r[1]**2)**2+(z/r[2]**2)**2)+1e-6
    return k0*(k0-1)/k1
def koni(p, a, b, ra, rb, ez=1.):           # uçları yuvarlak, incelen kapsül; ez: dikey basıklık
    a, b = np.array(a, float), np.array(b, float); ba = b-a; q = [p[i]-a[i] for i in range(3)]
    h = np.clip((q[0]*ba[0]+q[1]*ba[1]+q[2]*ba[2])/(ba@ba), 0, 1); r = ra+(rb-ra)*h
    return np.sqrt((q[0]-ba[0]*h)**2+(q[1]-ba[1]*h)**2+((q[2]-ba[2]*h)/ez)**2)-r
def cene_uzayi(p):                          # alt çene kendi uzayında kapalı durur
    c, s = math.cos(AC), math.sin(AC); x, z = p[0]-MEN[0], p[2]-MEN[2]
    return [x*c-z*s+MEN[0], p[1], x*s+z*c+MEN[2]]
def cene_disari(q): 
    c, s = math.cos(AC), math.sin(AC); q = np.asarray(q, float); x, z = q[..., 0]-MEN[0], q[..., 2]-MEN[2]
    return np.stack([x*c+z*s+MEN[0], q[..., 1], -x*s+z*c+MEN[2]], -1)
def genis(x): return np.interp(x, [-8, -3, 2, 7, 11, 14.5], [6.2, 5.9, 5.0, 3.95, 3.45, 2.3])     # ağız yarı genişliği
def ust(p):
    x, y, z = p
    d = elip(p, (-6, 0, 5.2), (8.6, 6.9, 6.0), -.12)
    d = smin(d, koni(p, (-1, 0, 4.4), (12.4, 0, 2.7), 5.15, 3.05, .95), 2.2)                 # burun kemiği
    d = smin(d, koni(p, (1, 2.4, 2.1), (11.6, 1.75, 1.5), 3.4, 2.0), 1.6)                   # üst dudak eti
    d = smin(d, elip(p, (-1.6, 5.9, 3.3), (6.2, 1.75, 1.7), .10), 2.8)                      # elmacık yayı
    d = smin(d, koni(p, (3.7, 1.7, 7.35), (.2, 5.2, 8.2), 1.15, .85), 1.7)                   # kaş kemiği
    d = smin(d, elip(p, (-7, 5.6, .4), (4.8, 2.9, 4.6), .1), 2.4)                           # çiğneme kası
    d = smin(d, koni(p, (-10, 0, 4), (-26, 0, -1), 8.0, 13.0), 5.0)                         # boyun
    d = smax(d, -koni(p, (3.2, 0, 10.2), (-6, 0, 12.3), .8, .5), 2.2)                       # alın oluğu
    # hırlama kırışıkları: burun üstünde ve yanında
    w = np.clip((x-3.2)/2, 0, 1)*np.clip((12.4-x)/2.5, 0, 1)*np.clip((z-1.6)/2, 0, 1)
    d = d+w*.15*np.sin((x+.9*np.abs(y)*np.clip(1.6-.2*x, .2, 1)+.35*z+.5*np.sin(y*.9+1)+.35*np.sin(x*1.3))*2.9)*(.45+.55*np.clip(np.abs(y)/2.2, 0, 1))
    w2 = np.exp(-((x-4.6)/2.0)**2-((z-5.4)/1.7)**2-((y-3.2)/1.7)**2); d = d-w2*.26*np.sin((x*1.0+z*1.15)*3.2)
    d = smin(d, elip(p, (13.6, 0, 3.45), (1.75, 2.0, 1.55), .25), .7)                       # burun ucu
    d = smax(d, -koni(p, (15.3, .82, 3.35), (13.3, 1.15, 3.6), .43, .36, 1.15), .25)        # burun deliği
    d = smax(d, -koni(p, (14.6, 1.7, 3.05), (13.2, 2.35, 3.25), .15, .2), .2)
    d = smax(d, -koni(p, (15.6, 0, 3.4), (14.4, 0, .8), .10, .10), .25)
    return d
def alt(p):
    q = cene_uzayi(p); w = genis(q[0])
    d = koni(q, (-5, 4.6, -1.7), (11.6, 1.15, -1.55), 2.5, 1.55, 1.0)
    d = smin(d, elip(q, (11.4, 0, -1.7), (2.2, 2.35, 1.45)), 1.2)
    d = smin(d, elip(q, (1, 0, -2.7), (12, 3.6, 1.25)), 1.6)                                # ağız tabanı
    d = smin(d, elip(q, (-6, 4.6, -2.2), (4.2, 2.4, 3.0)), 1.8); return d
def bosluk(p):                              # iki çene arasındaki kama: yutak
    x, y, z = p; q = cene_uzayi(p); w = genis(x*.5+q[0]*.5)
    kub = .9*np.clip(1-(y/3.6)**2, 0, 1)*np.clip((x+5)/6, 0, 1)
    d1 = z-(.15+kub); d2 = -(q[2]-(-.35-1.1*np.clip(1-(y/3.0)**2, 0, 1)))                   # damağın altı, dilin üstü
    d = smax(d1, d2, .5); d = smax(d, y-w, .7); return smax(d, -(x+11), 1.)
def yay(x, y, w, xc, a):                    # diş yayı: arkada düz, önde yarım elips (yatay düzlemde uzaklık)
    k0 = np.sqrt((np.maximum(x-xc, 0)/a)**2+(y/w)**2); k1 = np.sqrt((np.maximum(x-xc, 0)/a**2)**2+(y/w**2)**2)+1e-6; return k0*(k0-1)/k1
UYAY, AYAY = (10.4, 3.15, .55), (9.7, 2.75, .85)
def diseti(p):
    x, y, z = p; q = cene_uzayi(p)
    r1 = np.sqrt(yay(x, y, genis(np.minimum(x, UYAY[0]))-UYAY[2], *UYAY[:2])**2+((z-.30)/1.25)**2)-.55; r1 = np.maximum(r1, -4.0-x)
    r2 = np.sqrt(yay(q[0], y, genis(np.minimum(q[0], AYAY[0]))-AYAY[2], *AYAY[:2])**2+((q[2]+.55)/1.2)**2)-.52; r2 = np.maximum(r2, -3.6-q[0]); return np.minimum(r1, r2)*.85
N0 = np.array([.50, .80, .22]); N0 /= np.linalg.norm(N0)            # gözün baktığı yön
U0 = np.array([-.80, .52, .30]); U0 -= N0*(U0@N0); U0 /= np.linalg.norm(U0); V0 = np.cross(N0, U0); V0 *= np.sign(V0[2])
def goz(p, d):
    r = [p[i]-GOZ[i] for i in range(3)]; R = np.sqrt(sum(t*t for t in r)); u, v, n = [sum(r[i]*A[i] for i in range(3)) for A in (U0, V0, N0)]
    d = smin(d, R-(GR+.34), .7)                                     # kapak kabuğu
    a = np.clip(1-(u/1.55)**2, 0, 1); ac = np.maximum(v-(.52*a-.10*u), -(v+.50*a**1.3+.02))   # badem açıklık, üst kapak kaşın altında kızgın
    ac = np.maximum(ac, np.maximum(np.abs(u)-1.5, -n)); d = smax(d, -np.maximum(ac, R-2.6), .16)
    return np.maximum(d, -(R-(GR-.02)))
def kulak(p):
    a = np.array([-7.2, 5.0, 9.3]); eks = np.array(KUL); eks /= np.linalg.norm(eks); on = np.array([.78, .52, .0]); on -= eks*(on@eks); on /= np.linalg.norm(on); yan = np.cross(eks, on)
    r = [p[i]-a[i] for i in range(3)]; h, o, s = [sum(r[i]*A[i] for i in range(3)) for A in (eks, on, yan)]
    t = np.clip(h/8.6, 0, 1); w = 3.5*np.sqrt(np.clip(1-t, 0, 1))*(1-.18*t)+.05
    def kabuk(w, k): return np.sqrt((s/1.0)**2+((o+k)/.62)**2)-w
    dis = np.maximum(kabuk(w, .3)*.7, np.maximum(-h-2, h-8.6)); ic = np.maximum(kabuk(np.maximum(w-.42, .01), -.55)*.7, -(h-.6)); return smax(dis, -ic, .3)
def alan(p, ham=False):
    p = [p[0], np.abs(p[1]), p[2]]; g = smin(ust(p), alt(p), 1.5); b = bosluk(p); d = smax(g, -b, .55); e = diseti(p); d = smin(d, e, .28)
    d = goz(p, d); d = smin(d, kulak(p), 1.1)
    return (d, b, e) if ham else d
if __name__ == '__main__':
    h = float(sys.argv[2]) if len(sys.argv) > 2 else .16; t0 = time.time()
    X, Y, Z = np.arange(-26, 16.6, h, np.float32), np.arange(0, 17, h, np.float32), np.arange(-19, 19.5, h, np.float32)
    D = np.empty((len(X), len(Y), len(Z)), np.float32)
    for i in range(0, len(X), 24): D[i:i+24] = alan(list(np.meshgrid(X[i:i+24], Y, Z, indexing='ij')))
    D = np.concatenate([D[:, :0:-1], D], 1); D[0] = 1; D[:, :, 0] = np.maximum(D[:, :, 0], .5); D[:, 0] = np.maximum(D[:, 0], .5); D[:, -1] = np.maximum(D[:, -1], .5)
    V, F, _, _ = measure.marching_cubes(D, 0, spacing=(h, h, h)); V += [X[0], -Y[-1], Z[0]]
    P = [V[:, 0], V[:, 1], V[:, 2]]; d, b, e = alan(P, True); A = [P[0], np.abs(P[1]), P[2]]; q = np.stack(cene_uzayi(P), 1)
    R = np.sqrt(((np.stack(A, 1)-GOZ)**2).sum(1)); ag = np.clip(1-np.abs(b)/.30, 0, 1); ag = np.maximum(ag, np.clip(1-np.abs(e)/.25, 0, 1)); ag = np.where(b < 0, 1, ag)
    bur = np.clip(1-elip(A, (13.75, 0, 3.4), (1.85, 2.1, 1.7), .25)/.12, 0, 1)*(V[:, 2] > 1.4)
    np.savez_compressed(sys.argv[1], V=V.astype(np.float32), F=F[:, ::-1], agiz=ag, burun=bur, goz=R, diseti=np.clip(1-e/.3, 0, 1), q=q)
    print(len(V), len(F), round(time.time()-t0, 1), 'sn')
