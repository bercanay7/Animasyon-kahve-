"""K02-K03: filmin tanıdık denizi, gece. C'de "denizde tek gemi yok" derken görülen kadraj (y_deniz göğü ve iki tepeli ada, s_H_deniz'in çizgili suyu), bu kez ay altında; ay vurdukça adanın ardındaki direkler tek tek belirir, sonra kara yelkenli gemi burnu dönüp büyür.
Dünya birimi y_deniz (800x450, ufuk y=150). Katmanlar: gök + yıldız + ay -> ardındaki gemiler -> ada (sK_ada, 10x) -> su -> ay yolu -> öne çıkan gemi."""
from motor import *
import oyun as O, ay, re, s_H_deniz as HD
import s_K_gemi as G
def _oku(ad, yok):
    """C ekibinin bıraktığı kadraj: s_C'yi yüklemeden dosyasından okunur"""
    try: return tuple(float(v) for v in re.search(r'^'+ad+r'\s*=\s*\(([^)]*)\)', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 's_C.py')).read(), re.M)[1].split(','))
    except Exception: return yok
DKAM_ = _oku('DENIZ_KAM', (520., 200., 4.2)); DIREK = _oku('DIREK', (553.5, 121.)); X0_ = DKAM_[0]; Z0_ = DKAM_[2]
UF = 150.; AY = (505., 48., 17.)
@functools.lru_cache(1)
def cizgiler():
    """C ve H'deki aynı dalga çizgileri; gemi sola açılınca boş kalmasın diye sola ve sağa uzatılmış"""
    r = np.random.default_rng(77); L = []
    for v, o in HD.cizgiler():
        a = min(q[0] for q in o); b = max(q[1] for q in o); ek = []
        while a > -4300: g = r.uniform(60, 250)*(1 if r.random() > .25 else .45); a -= r.uniform(3, 15); ek.append((a-g, a, r.uniform(.72, 1.25), r.normal(0, .5), r.normal(0, .35))); a -= g
        while b < 3600: g = r.uniform(60, 250)*(1 if r.random() > .25 else .45); b += r.uniform(3, 15); ek.append((b, b+g, r.uniform(.72, 1.25), r.normal(0, .5), r.normal(0, .35))); b += g
        L.append((v, list(o)+ek, float(HD.p_(v))))
    return L
def su(k, t, dal=.35):
    """s_H_deniz.deniz'in suyu, iki boyutlu kamerayla (X, Y, z): sağa sola dönüşte ufuk ve su birlikte kayar. -> (y0, renk 0..1, çizgi maskesi 0..1, satır uzaklığı p)"""
    X, Y, z = k; yh = 540+(UF-Y)*z; zz = z/Z0_; kay = (X0_-X)*z; y0 = max(0, int(yh*S))
    if y0 >= H: return None
    n = H-y0; y = (np.arange(y0, H)-yh*S+.5)/S/zz; P = np.broadcast_to(np.maximum(y, 0)[:, None], (n, W)).astype(f32); xe = ((np.arange(W, dtype=f32)+.5)/S-960-kay)/zz; mb = HD.m_(P); u = xe[None]/mb+380; v = HD.v_(P); L = HD.doku(); mm = float(HD.m_(y[-1])*zz*S); kq, T = next((q for q in reversed(L) if q[0] >= mm*.5), L[0]); C = cv2.remap(T, (u*kq).astype(f32), (v*kq).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    m = np.zeros((n, W), np.uint8); oy = yh*S-y0
    for v0, O_, p0 in cizgiler():
        q = HD.m_(p0); ks = q*zz*S; ta = max(.50, (.40+.52*q))*zz**.7*S; Y0 = p0*zz*S+oy
        if Y0 > n+60*S: break
        for a, b, kn, eg, eg2 in O_:
            xa, xb = ((a-380)*q*zz+kay)*S+W/2, ((b-380)*q*zz+kay)*S+W/2
            if xb < -4 or xa > W+4: continue
            nn = int(np.clip((xb-xa)/(9*S), 5, 60)); w = np.linspace(0, 1, nn); x = xa+(xb-xa)*w; d = HD.dalga(a+(b-a)*w, v0, t)*dal+(eg*(w-.5)+eg2*np.sin(w*5+a))*(.45+.55*dal); yy_ = Y0+d*ks*.82; th = ta*kn*np.clip(np.minimum(w, 1-w)*5+.18, 0, 1)*.5; Q = np.stack([np.r_[x, x[::-1]], np.r_[yy_-th, (yy_+th)[::-1]]], 1); cv2.fillPoly(m, [np.round(Q*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    return y0, C, m.astype(f32)*f32(1/255)*np.clip(.42+P/120., 0, 1), P
def zemin(k, t, g=1., sis=1.):
    """gök ve su, ay ışığında. g: ayın gücü. sis: adanın ardındaki aydınlık (direkler kara kalsın diye)"""
    X, Y, z = k; F, E = HD.gok().ciz(k, kenar=cv2.BORDER_REFLECT_101); F = F.copy(); E = E.copy(); wx, wy = (xx-W/2)/(z*S)+X, (yy-H/2)/(z*S)+Y; L = F @ np.array([.20, .55, .25], f32); d = np.hypot(wx-AY[0], (wy-AY[1])*1.1)
    ha = np.exp(-d/70.); uf = np.exp(-np.clip(UF-wy, 0, None)/42.); yan = np.exp(-((wx-AY[0]-40)/210.)**2); I = (.070+.44*np.clip(L-.10, 0, 1))*(.66+1.05*ha)+.30*uf**1.25*(.42+.78*yan)*sis; F = (I*g)[..., None]*np.array((1.04, .69, .44), f32)+F*np.array((.045, .032, .025), f32); E[..., 0] *= .15; r = su(k, t)
    if r is not None:
        y0, C, al, P = r; Lc = C @ np.array([.20, .55, .25], f32); w = wx[y0:]; pay = np.exp(-np.abs(w-AY[0])/260.); I = (.15+.60*np.clip(Lc-.18, 0, 1))*(.62+.55*pay); I = I*(1-.30*np.exp(-P/50.))+.16*np.exp(-P/26.)*pay; ax = np.abs(w-560)/134.; yans = np.exp(-(P/(105.*np.clip(1.02-ax**2, .03, 1)))**2)*np.clip(1.10-ax*1.05, 0, 1); I = I*(1-.55*yans)
        N = (I*g)[..., None]*np.array((1.02, .74, .55), f32); a_ = (al*.70)[..., None]; N = N*(1-a_)+np.array((.040, .026, .020), f32)*a_; s_ = np.clip(np.arange(y0, H)-(540+(UF-Y)*z)*S+.5, 0, 1)[:, None, None].astype(f32); F[y0:] = F[y0:]*(1-s_)+N*s_; E[y0:, :, 0] *= 1-s_[..., 0]
    return F, E
def ayli(K, k, t, g=1.): ay.yildiz(K, k, t, n=110, a=.85*g, kutu=(-60, -20, 860, 112), gok=False, bosluk=(AY[0], AY[1], AY[2]*2.)); ay.ay(K, k, AY[0], AY[1], AY[2], t, a=g, hale=1.2, bulut=0.); return K
def ada(K, k, g=1.):
    """ada: kara kütle, altın fırçası sönük; ay sırtını gümüşle çizer"""
    z = k[2]; koy(K, 'sK_ada', kam=(k[0]+1.2/z, k[1]+2.6/z, z), dolu=((1.02, .90, .80), 1.), a=.85*g); koy(K, 'sK_ada', kam=k, dolu=((.026, .018, .013), .60), ton=(.95, .66, .50)); F = K[0]; X, Y, z_ = k
    yh = 540+(UF+1.6-Y)*z; x = np.linspace(426, 696, 60); P = np.stack([(x-X)*z+960, yh+1.2*np.sin(x*.31)], 1)*S; cizgi(F, P, 2.2*S, (.62, .50, .42), .45*g, uc=(.1, .1)); return K
def yolu(K, k, t, g=1.): ay.yol(K, k, t, x=AY[0], y=((UF+3., 380, 8, 62),), n=(60,), deniz=False, a=1.05*g)
def koyu_yansi(K, k, x, y, sc, a=.6, t=0.):
    """geminin suya düşen kara aksi: teknenin ters eşi, altında titreyip dağılan koyuluk"""
    F = K[0]; X, Y, z = k; q = z*S; ex, ey = (x-X)*q+W/2, (y-Y)*q+H/2
    if ey > H+4: return
    koy(K, 'sK_gemi', x, y-.6*sc, k, sc, ayna=True, sy=-.36, a=.62*a, bul=max(.6, 1.7*sc*z), dolu=((.045, .030, .022), 1.)); w, h = 150*sc*q, 100*sc*q; x0, x1, y0, y1 = max(0, int(ex-w*1.25)), min(W, int(ex+w*1.25)), max(0, int(ey-3)), min(H, int(ey+h*1.5))
    if x1-x0 < 3 or y1-y0 < 3: return
    dx, dy = (xx[y0:y1, x0:x1]-ex+6*sc*q)/w, (yy[y0:y1, x0:x1]-ey)/h; m = np.clip(1.05-np.abs(dx+.035*np.sin(dy*26+t*3.))*1.15, 0, 1)**.6*np.exp(-np.clip(dy, 0, None)*1.7)*np.clip((yy[y0:y1, x0:x1]-ey)*.4+.6, 0, 1); F[y0:y1, x0:x1] *= (1-a*m)[..., None]
def kopuk(K, k, x, y, sc, t, a=1.):
    """yarılan su: teknenin dibinde kırık ak köpük, burunda kıvrım, kıçın ardında dağılan çizgiler (gemi sola gider)"""
    F = K[0]; X, Y, z = k; q = z*S; g = sc*q
    if (y-14*sc-Y)*q+H/2 > H or g < .3*S: return
    r = np.random.default_rng(12); T = lambda P: (np.asarray(P, np.float64)*sc+(x, y)-(X, Y))*q+(W/2, H/2); AK = np.array((.97, .92, .88), f32); c = lambda P, w, al, uc=(.1, .1): cizgi(F, T(P), max(.7*S, w*g), AK, al*a, uc=uc)
    for i in range(16): u = (i+r.uniform(-.2, .2))/15; L = r.uniform(9, 24); o = -92+214*u; w = np.linspace(0, 1, 10); c(np.stack([o+L*w, 1.6+1.2*np.sin(w*5+i*1.7+t*3.1)+r.uniform(-1, 2.2)], 1), r.uniform(1.6, 3.4), .85*(.6+.4*math.sin(t*2.6+i*2.3)))
    for i, (h, l) in enumerate(((0, 1.), (5, .72), (10.5, .5))): w = np.linspace(0, 1, 14); s_ = 1+.10*math.sin(t*4.+i); c(np.stack([-86-(34+8*i)*l*w*s_, h-9*np.sin(w*2.6)*l*s_+7*w], 1), 3.2*l, .9, (.6, .05))
    for i in range(18): v = (r.random()+t*.10*(1.2-.5*r.random())) % 1; o = 92+118*v; e = r.uniform(-1, 1); L = r.uniform(16, 46)*(1-.4*v); w = np.linspace(0, 1, 12); c(np.stack([o+L*w, 3+(13+15*v)*abs(e)+1.0*np.sin(w*6+i+t*2.)], 1), r.uniform(1.2, 2.4), .55*(1-v)*min(1, v*8))
    for i in range(12): o = r.uniform(-96, 96); h = r.uniform(7, 30); L = r.uniform(12, 34); w = np.linspace(-1, 1, 12); c(np.stack([o+L*w+2*math.sin(t*1.3+i), h+.9*np.sin(w*5+t*2.2+i)], 1), r.uniform(1., 1.9), .34*(1-h/36)*(.55+.45*math.sin(t*2.1+i*1.9)))
if __name__ == '__main__':
    import sys
    T = []; t = 350.
    for i, k in enumerate(((512, 92, 4.3), DKAM_, (548, 122, 4.6), (330, 132, 4.4))):
        K = zemin(k, t); ayli(K, k, t)
        if i > 1: [G.gemi(K, k, x, 152.5, sc, t, yel=(.10, .10), faz=f) for x, sc, f in ((616, .29, 4.), (560.8, .27, 2.), (512, .30, 0.))]
        ada(K, k); yolu(K, k, t)
        if i == 3: koyu_yansi(K, k, 176., 326., 1.18, .6, t); G.gemi(K, k, 176., 326., 1.18, t, koyu=.60, tayfali=True, p=.8); kopuk(K, k, 176., 326., 1.18, t)
        F = parla(K[0], .82, 18, .4); print(i, round(float(bitir(F.copy(), 3).mean()), 1)); T.append(cv2.resize(bitir(F, 3), (960, 540), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i+2]) for i in range(0, len(T), 2)]), [1, 90])
