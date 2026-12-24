"""Kapağın karanlığında iri gözler (kapak görseli ve M05). delik_goz(K, kam, L, bakis, kirp, a, x, y, sc): L = [(gx, gy, en, dönme, ara)] levha birimi; at başka yere konduysa at()'a verilen x, y, sc aynen verilir. ac: kapağın açıklığı (kanadın örttüğü gözler görünmesin)."""
from motor import *
import at_kapak as ak
from ic import boya_goz
UCU = [(1968, 3012, 40, .06, 46), (1925, 3095, 31, .12, 36), (2046, 3050, 30, -.06, 36)]
def delik_goz(K, kam, L=UCU, bakis=(-.05, .1), kirp=0., a=1., x=None, y=None, sc=1., ac=None):
    F, E = K; x = ak.AYAK[0] if x is None else x; y = ak.AYAK[1] if y is None else y; zs = kam[2]*S*sc; kirp = kirp if isinstance(kirp, (list, tuple)) else [kirp]*len(L); a = a if isinstance(a, (list, tuple)) else [a]*len(L)
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(ak._ekran(ak._yer(ak.DELIK, x, y, sc, 0), kam)*8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    if ac is not None: cv2.fillPoly(m, [np.round(ak._ekran(ak._yer(np.asarray(ak.acik(ac)[0]), x, y, sc, 0), kam)*8).astype(np.int32)], 0, cv2.LINE_AA, 3)      # kanadın örttüğü yer
    m = m.astype(f32)[..., None]/255
    for (gx, gy, en, r_, ar), kp, al in zip(L, kirp, a):
        if al <= .01: continue
        for yon in (-1, 1):
            p = ak._ekran(ak._yer((gx+yon*ar*.62*math.cos(r_), gy+yon*ar*.62*math.sin(r_)), x, y, sc, 0), kam); e = en*zs; r = int(e)+3; X0, Y0 = int(p[0])-r, int(p[1])-r; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0+2*r), min(H, Y0+2*r)
            if a1 <= a0 or b1 <= b0: continue
            q = np.zeros((2*r, 2*r, 4), f32); boya_goz(q, p[0]-X0, p[1]-Y0, e, r_, bakis[0], bakis[1], kp, 1., -.2, -yon); q = q[b0-Y0:b1-Y0, a0-X0:a1-X0]; w = m[b0:b1, a0:a1]*al; f = F[b0:b1, a0:a1]; f *= 1-q[..., 3:]*w; f += q[..., :3]*w
    return K
