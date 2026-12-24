"""Kapağın aralığından bakan tek göz (I'nın sonu ve J): tahtanın ve sürgünün ARKASINDA durur, çevresi karanlıkta erir. s_A_halk.aralik_goz'un yakın plan sürümü."""
from motor import *
import kass_oyna as KO
def aralik_goz(K, kam, yer, ac, x=450.5, y=939., en=15.5, bakis=(0., 0.), kirp=0., a=1., rot=-.05, gir=1.):
    """yer: at()'ın çeviricisi; ac: at()'a verilen açıklık (tahta gözün üstüne yeniden çizilir); gir 0..1: karanlıktan öne gelir"""
    if a <= .01: return K
    from ic import boya_goz
    F, E = K; ek = lambda p: ((np.asarray(yer(*p), np.float64)-kam[:2])*kam[2]*S+(W/2, H/2)); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array([ek(KO._k(u, v)) for u, v in ((.075, .035), (1.13, .035), (1.13, .94), (.075, .94))])*8).astype(np.int32)], 255, cv2.LINE_AA, 3); m = m.astype(f32)[..., None]/255*a
    p = ek((x+(1-gir)*8, y)); e = en*kam[2]*S*(.84+.16*gir); r = int(e*1.05)+3; X0, Y0 = int(p[0])-r, int(p[1])-r; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0+2*r), min(H, Y0+2*r)
    if a1 > a0 and b1 > b0:
        g = np.zeros((2*r, 2*r, 4), f32); boya_goz(g, p[0]-X0, p[1]-Y0, e, rot, bakis[0], bakis[1], kirp, 1., -.2, 1); d = np.sqrt(((xx[:2*r, :2*r] if 2*r <= min(H, W) else np.mgrid[0:2*r, 0:2*r][1].astype(f32))-r)**2+((yy[:2*r, :2*r] if 2*r <= min(H, W) else np.mgrid[0:2*r, 0:2*r][0].astype(f32))-r)**2)/r; g = g*(1-sg(d, .58, .98))[..., None].astype(f32); g = g[b0-Y0:b1-Y0, a0-X0:a1-X0]; w = m[b0:b1, a0:a1]; f = F[b0:b1, a0:a1]; f *= 1-g[..., 3:]*w; f += g[..., :3]*w
    return KO.kapak(K, kam, ac, yer, delik=False)
