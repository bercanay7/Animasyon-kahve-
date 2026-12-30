"""M02'nin sonu: baştaki oda, aynı kare. Kardeşler birer birer yerlerinden silinir, dış çizgileri kalır. Kitabın başında Mehmed."""
from ortak import *
from s_h import kf
import s_cd
K = lambda s, son=False: ykel('M02', s, son)
def T0(): return K('Ama')+.98
SIRA = ('isa', 'suleyman', 'musa')
def t_git(i): return K('sığmıştı', True)+(.20, .92, 1.72)[i]
def cam(t): return kf(t, (K('Ama')-.2, (1392, 556, 1.10)), (t_git(0), (1392, 556, 1.12)), (t_git(2)+.1, (1380, 560, 1.15)), (y0('O01')-.10, (1010, 640, 1.62)))
def eski_an(t): return s_('C08')+.30+.16*(t-K('Ama'))
_C = {}
def dis(kim):
    """Kişinin gerçek dış çizgisi (dünya koordinatı): tek başına çizilir, sınırı alınır."""
    if kim not in _C:
        e = (dict(s_cd.GIZ), YT[0], s_cd.ANI); q = Bez(.5, 2700, 1300, saydam=True)
        try:
            s_cd.GIZ.clear(); s_cd.GIZ.update({k: float(k == kim) for k in ('mehmed',)+SIRA}); YT[0] = None; s_cd.ANI = (0, 0, 1); u = eski_an(K('sığmıştı')); q.save(); (s_cd.agabeyler if kim in ('isa', 'suleyman') else s_cd.cocuklar)(q, u); q.restore()
        finally: s_cd.GIZ.clear(); s_cd.GIZ.update(e[0]); YT[0] = e[1]; s_cd.ANI = e[2]
        a = (cv2.GaussianBlur(q.dizi()[0][..., 3], (0, 0), 3) > 120).astype(np.uint8); L, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); P = max(L, key=cv2.contourArea)[:, 0, :].astype(float)*2; n = len(P); r = 9; P = np.stack([np.convolve(np.r_[P[-r:, j], P[:, j], P[:r, j]], np.ones(2*r+1)/(2*r+1), 'valid') for j in (0, 1)], 1)[::6]; _C[kim] = P
    return _C[kim]
def ciz(b, t):
    g = {k: 1-sm(t, t_git(i), t_git(i)+.42) for i, k in enumerate(SIRA)}; C = {k: dis(k) for k in SIRA} if t > t_git(0)-.05 else {}
    def ara(b, _):
        for k, v in g.items():
            if v < 1 and k in C: p = yol(C[k], True); b.kat(sm(1-v, .1, .8)); b.dikis(p, SIYAH, 22, 15, 10, .30, .8); b.dikis(p, rgb('fff0c4'), 22, 15, 6.5, 1., 2.6); b.restore()
    ba = sm(t, t_git(2)+.25, t_git(2)+.6); ge = sm(t, t_git(2)+1.0, t_git(2)+1.35)
    try: s_cd.ANI = cam(t); s_cd.ARA = ara; s_cd.KAPA = ln(t, t_git(0)+.30, t_git(0)+1.55)**1.7; s_cd.GIZ.update(g, u=ba, yz=dict(bak=(lerp(.95, .35, ge), lerp(.05, .9, ge)), gul=-.2, kas=.35, agiz=0., cat=-.3)); s_cd.c4(b, eski_an(t))
    finally: s_cd.ANI = s_cd.ARA = None; s_cd.KAPA = 0.; s_cd.GIZ.clear()
def sahne(t, S): b = Bez(S); ciz(b, t); return b, s_cd.SICAK, None
kare = kareci(sahne)
def olay(): return [(t_git(i), 'iplik_cekilir', .5, .4) for i in range(3)]
