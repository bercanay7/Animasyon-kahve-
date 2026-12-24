"""156v figürlerinin ve atın gözleri: levhadaki fırçayla yeniden boyanır, bakış ve göz kırpma verir.
from k_goz import gozler; gozler(K, 'k_truvali_4', kam, bakis=(0,0), kirp=0)      parça levhada kendi yerindeyken
Parça koy() ile taşındıysa aynı değerleri ver: x, y, sc, rot, ayna, kukla. bakis: -1..1 (sağ +, aşağı +); None = özgün bakış. kirp: 0 açık, 1 kapalı. BIZ=(0,.05)
Gözü olanlar: k_truvali_1,3,4,6,7,8,9 · k_asker_2,4,5,6,7,8 · k_at_acik/kapali/kapaksiz. (k_truvali_2 ve 5'in gözü kısık çizgidir, oynamaz.)"""
import math, numpy as np, cv2
from motor import parca, W, H, S, f32
import k_yuz
from k_yuz import Tuval, YUZ, R
SAHIP = {f'k_truvali_{i}': f't{i}_yuz' for i in range(1, 10)}; SAHIP.update({f'k_asker_{i}': f's{i}_yuz' for i in (2, 4, 5, 6, 7, 8)}); SAHIP.update({a: 'at_boyun' for a in ('k_at_acik', 'k_at_kapali', 'k_at_kapaksiz')}); SAHIP['k_truvali_9_govde'] = 't9_yuz'; BIZ = (0., .05)
class _T(Tuval):
    def sur(s, a, renk, y0, x0): Tuval.sur(s, a, np.asarray(renk, f32)*.925+R(.062, .055, .060), y0, x0)      # levhanın fotoğraf düzeyi (k_mine.bitir ile aynı)
    def goz(s, x, y, w, h, aci=0., bak=(0, 0), kapak=0.):   # k_yuz.Tuval.goz ile aynı fırça; üst kapak kirpikle birlikte alt kapağa iner
        c, n = math.cos(math.radians(aci)), math.sin(math.radians(aci)); T = lambda L: [(x+a*w*c-b*h*n, y+a*w*n+b*h*c) for a, b in L]; A = [(-.52, .10), (-.28, .38), (0, .46), (.25, .40), (.54, .12)]; U = [(-.52, .10), (-.30, -.29), (0, -.48), (.30, -.30), (.54, .12)]; q = kapak; ust = T([(a+(c_-a)*q, b+(d*.92-b)*q) for (a, b), (c_, d) in zip(U, A)]); alt = T(A[::-1]); s.elips(x, y-.05*h, w*.62, h*.95, aci, .30, R(.50, .44, .48))
        if q < .9:
            K_ = np.vstack([k_yuz.egri(ust, 24), k_yuz.egri(alt, 24)]); s.doldur(K_, R(.90, .90, .92), .96); r = h*.47; ix, iy = T([(bak[0]*.24, bak[1]*.16-.04)])[0]; t = np.linspace(0, 2*math.pi, 24, endpoint=False); akm = np.zeros((s.h, s.w), np.uint8); cv2.fillPoly(akm, [np.round(s.P(K_)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); eski = s.m; s.m = eski*(akm.astype(f32)/255); s.doldur(np.stack([ix+r*np.cos(t), iy+r*np.sin(t)], 1), R(.13, .10, .115), 1.); e = r*.26; s.doldur(np.stack([ix-r*.30+e*np.cos(t), iy-r*.34+e*np.sin(t)], 1), R(.92, .92, .93), .85); s.m = eski
            s.cizgi(max(.34, h*.085), alt, g=.72, uc=(.2, .2))
        s.cizgi(max(.62, h*.21), ust, uc=(.45, .30)); s.cizgi(max(.30, h*.07), T([(-.44, -.36+.14*q), (-.05, -.88+.44*q), (.46, -.34+.14*q)]), g=.55)
def mls(v, p, q, us=1.4):
    """kuklanın bir noktaya etkisi: (yeni yer, dönme açısı)"""
    v, p, q = np.asarray(v, float), np.asarray(p, float), np.asarray(q, float); d = ((v-p)**2).sum(1); a = 1/np.maximum(d, .05)**us; a /= a.sum(); ps, qs = (a[:, None]*p).sum(0), (a[:, None]*q).sum(0); P, Q = p-ps, q-qs; c, s = (a*(P*Q).sum(1)).sum(), (a*(P[:, 0]*Q[:, 1]-P[:, 1]*Q[:, 0])).sum(); n = max(math.hypot(c, s), 1e-9); c, s = c/n, s/n; w = v-ps; return np.array([c*w[0]-s*w[1], s*w[0]+c*w[1]])+qs, math.atan2(s, c)
def gozler(K, ad, kam, bakis=None, kirp=0., x=None, y=None, sc=1., rot=0., ayna=False, kukla=None, hangi=None):
    F, E = K; p = parca(ad); mx, my = p.mil; x, y = mx if x is None else x, my if y is None else y; X, Y, z = kam; z *= S; c, n = math.cos(rot), math.sin(rot)
    for i, g in enumerate(YUZ[SAHIP[ad]].get('goz', ())):
        if hangi is not None and i != hangi: continue
        gx, gy, w, h, aci, bak = g[:6]; kp = g[6] if len(g) > 6 else 0.; v, da = (np.array([gx, gy]), 0.) if kukla is None else mls((gx, gy), *kukla); a, b = (v[0]-mx)*(-1 if ayna else 1)*sc, (v[1]-my)*sc; dx, dy = x+a*c-b*n, y+a*n+b*c; k = z*sc; px, py = (dx-X)*z+W/2, (dy-Y)*z+H/2; r = int(w*k*1.25)+4; x0, y0 = int(px)-r, int(py)-r; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0+2*r), min(H, y0+2*r)
        if X1-X0 < 3 or Y1-Y0 < 3: continue
        O = F[Y0:Y1, X0:X1]; t = _T(O, 0., 0., np.ones(O.shape[:2], f32), k); cx, cy = (px-X0+.5)/k, (py-Y0+.5)/k; b_ = bak if bakis is None else bakis; b_ = (b_[0]*(-1 if ayna and bakis is None else 1), b_[1]); ka = kp+(1-kp)*min(1, max(0, kirp)); A = (aci+math.degrees(da))*(-1 if ayna else 1)+math.degrees(rot)
        if ka > .02:                                       # eski gözü ten rengiyle kapat
            u = np.linspace(0, 2*math.pi, 28, endpoint=False); C, N = math.cos(math.radians(A)), math.sin(math.radians(A)); a_, b2 = w*.60*np.cos(u), h*(.60*np.sin(u)-.05); at = ad.startswith('k_at'); t.doldur(np.stack([cx+a_*C-b2*N, cy+a_*N+b2*C], 1), R(.875, .855, .875) if at else R(.865, .845, .885), 1., yum_=max(.6, h*k*.05))
        t.goz(cx, cy, w, h, A, b_, ka); e = E[Y0:Y1, X0:X1]; yy, xx = np.mgrid[0:e.shape[0], 0:e.shape[1]].astype(f32); m = np.clip(1.6-np.hypot((xx-(px-X0))/(w*k*.62), (yy-(py-Y0))/(h*k*.9))*1.2, 0, 1)[..., None]; e *= 1-m; e += m*np.array((0, .5, .5), f32)
    return K
if __name__ == '__main__':
    import sys; from k_levha import ciz; from motor import bitir, isikla, koy
    kam = tuple(map(float, sys.argv[2:5])); Q = []
    for i, (b, kr) in enumerate(((None, 0), (BIZ, 0), ((.9, .1), 0), (BIZ, .5), (BIZ, 1.))):
        K = ciz('156v_z' if len(sys.argv) > 5 else '156v', kam); K = (K[0].copy(), K[1].copy())
        if len(sys.argv) > 5:                               # taşınmış, dönmüş, kuklalı parça
            p = sys.argv[5]; k = dict(x=parca(p).mil[0]+6*i, y=parca(p).mil[1]-2*i, rot=.05*(i-2), sc=1+.04*i, kukla=([parca(p).mil, (parca(p).mil[0], parca(p).mil[1]-150), (parca(p).mil[0], parca(p).mil[1]-290)], [parca(p).mil, (parca(p).mil[0]+4*i, parca(p).mil[1]-150), (parca(p).mil[0]+16*i, parca(p).mil[1]-286)])); koy(K, p, kam=kam, **k); gozler(K, p, kam, b, kr, **k)
        else: [gozler(K, a, kam, b, kr) for a in SAHIP if a not in ('k_at_kapali', 'k_at_kapaksiz', 'k_truvali_9_govde')]
        isikla(K, 1., guc=.6); Q.append(bitir(K[0]))
    cv2.imwrite(sys.argv[1], np.vstack(Q), [1, 88])
