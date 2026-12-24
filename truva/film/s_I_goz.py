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

BUDAK = (366., 924.)                                    # gövdenin iki tahtası arasındaki aralık (164v'nin at birimi): kapağın hemen solunda
def budak_goz(K, kam, yer, bakis=(0., 0.), kirp=0., gir=1., a=1., en=13.5, yerim=BUDAK, delik=1.):
    """kapak kapalı; gövdenin iki tahtası arasındaki dar yatay aralıktan bakan tek göz (yuvarlak budak deliği yanlış okunuyordu). gir 0: tahtalar bitişik, yalnız ek yeri çizgisi; açılınca içinde HEP göz vardır. Çevrede halka çizgisi yok: düz ek yerleri ve iki perçin"""
    from ic import boya_goz
    F, E = K; X, Y, z = kam; q = z*S; bx, by = yerim
    def ek(P): P = np.array([yer(bx+u, by+v)[:2] for u, v in P], np.float64); return np.stack([(P[:, 0]-X)*q+W/2, (P[:, 1]-Y)*q+H/2], 1)
    c = ek([(0, 0)])[0]; k_ = float(np.hypot(*(ek([(1, 0)])[0]-c))); R = int(40*k_)+4; x0, y0, x1, y1 = max(0, int(c[0])-R), max(0, int(c[1])-R), min(W, int(c[0])+R), min(H, int(c[1])+R)
    if x1-x0 < 4 or y1-y0 < 4: return K
    mur = (.10, .085, .10); yatay = lambda a_, b_, v, d=0.: [(a_+(b_-a_)*w, v+.35*math.sin(w*7+v)+d*w) for w in np.linspace(0, 1, 16)]; ac = float(sg(min(gir, 1.)*(a > .01), 0., .55)); hw, hh = 12.6, 2.55*ac; kirp = .38*kirp          # göz kırparken de görünür: aralık hiç boş kara kalmaz
    def mas(P, bul=0.): m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((ek(P)-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; return (cv2.GaussianBlur(m, (0, 0), bul) if bul > .3 else m)[..., None]
    f = F[y0:y1, x0:x1]; f *= 1-.055*mas([(-34, -14.5), (30, -14.5), (30, 0), (-34, 0)], .3*k_); f *= 1-.11*mas([(-29, 0), (35, 0), (35, 14.5), (-29, 14.5)], .3*k_)      # iki tahta: biri azıcık koyu
    for L, w, op in ((yatay(-38, 34, -14.5, .5), .85, .9), (yatay(-33, 39, 14.5, -.4), .85, .9), ([(-34, -14.3), (-34.3, -7), (-34, 0)], .8, .85), ([(30, -14), (30.3, -7), (30, 0)], .8, .85), ([(-29, 0), (-28.7, 7), (-29, 14.5)], .8, .85), ([(35, 0), (35.3, 7), (35, 14.2)], .8, .85), (yatay(-20, 3, -10.6), .42, .6), (yatay(6, 26, -8.8), .42, .6), (yatay(-25, -4, 9.8), .42, .6), (yatay(0, 21, 11.2), .42, .6), (yatay(-31, -17, -4.4), .4, .5), (yatay(17, 31, 4.6), .4, .5)):
        if w*k_ > .28: P = ek(L); cizgi(F, P, w*k_*(.80+.30*np.sin(np.linspace(0, 5, len(P))+L[0][1])), mur, op, uc=(.5, .5))
    u = np.linspace(-1, 1, 31); ust, alt = [(hw*w, -hh*.92*(1-abs(w)**2.2)) for w in u], [(hw*w, hh*1.08*(1-abs(w)**2.6)) for w in u]; orta = lambda s_: [(s_*w, .25*math.sin(w*.4)) for w in np.linspace(hw-.6, 34 if s_ > 0 else 37, 12)]
    if ac > .02:
        g = mas([(w*1.05, v*1.5-.6) for w, v in ust]+[(w*1.05, v*1.5) for w, v in alt[::-1]], .9*k_); f *= 1-.22*ac*g; m = mas(ust+alt[::-1]); f *= 1-m; f += m*np.array((.024, .020, .028), f32); e_ = E[y0:y1, x0:x1]; e_ *= 1-m; e_ += m*np.array((0, .5, .5), f32)
        ee = en*k_; rr = int(ee*1.05)+3; X0, Y0 = int(c[0])-rr, int(c[1])-rr; a0, b0, a1, b1 = max(x0, X0), max(y0, Y0), min(x1, X0+2*rr), min(y1, Y0+2*rr)
        if a1 > a0 and b1 > b0: G = np.zeros((2*rr, 2*rr, 4), f32); boya_goz(G, c[0]-X0, c[1]-Y0, ee, -.03, bakis[0], bakis[1]*.35, kirp, 1., -.2, 1); G = G[b0-Y0:b1-Y0, a0-X0:a1-X0]; mm = m[b0-y0:b1-y0, a0-x0:a1-x0]; o = F[b0:b1, a0:a1]; o *= 1-G[..., 3:]*mm; o += G[..., :3]*mm
        for P in (ust, alt): P = ek(P); cizgi(F, P, .75*k_, mur, .95, uc=(.2, .2))
    for P in (orta(-1), orta(1)) if ac > .02 else (yatay(-37, 34, 0.),): P = ek(P); w_ = .95*k_; w_ > .3 and cizgi(F, P, w_, mur, .95, uc=(.6, .4))                       # tahtaların bitiştiği ince çizgi
    for u_, v_ in ((-28.5, -9.6), (29.5, 9.4)):          # iki perçin: kapağın demiriyle aynı altın
        r = 2.1*k_
        if r < .8: continue
        P = ek([(u_, v_)])[0]; n = lambda b: tuple(int(round(w*16)) for w in b); cv2.circle(F, n(P), int(r*1.42*16), mur, -1, cv2.LINE_AA, 4); cv2.circle(F, n(P), int(r*16), (.20, .46, .66), -1, cv2.LINE_AA, 4); cv2.circle(F, n(P-r*.30), int(r*.36*16), (.55, .82, .95), -1, cv2.LINE_AA, 4)
    return K
