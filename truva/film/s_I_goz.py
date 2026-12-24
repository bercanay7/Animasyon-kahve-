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

BUDAK = (366., 922.)                                    # atın karnındaki budak deliği (164v'nin at birimi): kapağın solunda, küçük
def budak_goz(K, kam, yer, bakis=(0., 0.), kirp=0., gir=1., a=1., en=9.6, r=(10.2, 7.7), yerim=BUDAK, delik=1.):
    """kapak kapalı; tahtadaki budak deliğinden bakan tek göz. gir 0..1: göz karanlıktan deliğe yaklaşır. delik 0..1: budak düşmeden önce yalnız halkaları görünür (uzak planda siyah delik yanlış okunuyordu)"""
    from ic import boya_goz
    F, E = K; X, Y, z = kam; q = z*S; ek = lambda P: np.stack([(np.array([yer(*p) for p in P], np.float64)[:, 0]-X)*q+W/2, (np.array([yer(*p) for p in P], np.float64)[:, 1]-Y)*q+H/2], 1); th = np.linspace(0, 2*math.pi, 40, endpoint=False); bx, by = yerim; w = lambda k, f=0.: [(bx+(r[0]*k)*math.cos(v)*(1+.05*math.sin(3*v+1+f)+.03*math.sin(7*v)), by+(r[1]*k)*math.sin(v)*(1+.06*math.sin(2*v+.6+f))) for v in th]
    c = ek([(bx, by)])[0]; R = int(r[0]*3.2*q*np.hypot(*(np.subtract(yer(bx+1, by), yer(bx, by)))))+4; x0, y0, x1, y1 = max(0, int(c[0])-R), max(0, int(c[1])-R), min(W, int(c[0])+R), min(H, int(c[1])+R)
    if x1-x0 < 4 or y1-y0 < 4: return K
    k_ = np.hypot(*(np.subtract(yer(bx+1, by), yer(bx, by))))*q; f = F[y0:y1, x0:x1]; e_ = E[y0:y1, x0:x1]
    def mas(k, bul=.8): m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((ek(w(k))-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), max(.5, bul*S))[..., None]
    if delik < 1.: g = mas(1.05, .5*k_)*(1-delik); f *= 1-.13*g
    if delik > .01:
        dk = max(.05, float(delik)); g = mas(1.7*dk, 4*k_/3); f *= 1-.20*g; g = mas(1.16*dk, .5*k_); f *= 1-g; f += g*np.array((.20, .19, .205), f32)      # çukurun gölgesi, tahtanın kalınlığı
        m = mas(1.*dk); f *= 1-m; f += m*np.array((.022, .018, .024), f32); e_ *= 1-m; e_ += m*np.array((0, .5, .5), f32)
    else: m = np.zeros(f.shape[:2]+(1,), f32)
    ee = en*k_*(.72+.28*gir); rr = int(ee*1.05)+3; p = c+np.array(((1-gir)*7*k_, 0)); X0, Y0 = int(p[0])-rr, int(p[1])-rr; a0, b0, a1, b1 = max(x0, X0), max(y0, Y0), min(x1, X0+2*rr), min(y1, Y0+2*rr)
    if a > .01 and a1 > a0 and b1 > b0:
        G = np.zeros((2*rr, 2*rr, 4), f32); boya_goz(G, p[0]-X0, p[1]-Y0, ee, -.05, bakis[0], bakis[1], kirp, 1., -.2, 1); G = G[b0-Y0:b1-Y0, a0-X0:a1-X0]; mm = m[b0-y0:b1-y0, a0-x0:a1-x0]*a; o = F[b0:b1, a0:a1]; o *= 1-G[..., 3:]*mm; o += G[..., :3]*mm*(.55+.45*gir)
    for k, v, kal in ((1., 0., .8+1.1*delik), (.52, .7, .8*(1-delik)), (1.20, .4, .9), (1.52, 1.1, .75), (1.95, 1.9, .55)):
        if kal < .05: continue
        P = ek(w(k, v)+w(k, v)[:1]); n = len(P); i = np.arange(n) if k < 1.3 else np.arange(int(n*(.06+.1*v)), int(n*(.62+.12*v))); cizgi(F, P[i], kal*k_*(.75+.35*np.sin(np.linspace(0, 9, len(i))+v)), (.10, .085, .10), .95 if k < 1.3 else .7, uc=(.3, .3))      # budağın halkaları: atın tarama çizgisi gibi
    return K
