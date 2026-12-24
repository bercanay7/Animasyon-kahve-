"""K02-K03: filmin tanıdık denizi, gece. C'de "denizde tek gemi yok" derken görülen kadraj (y_deniz göğü ve iki tepeli ada, s_H_deniz'in çizgili suyu), bu kez ay altında; ay vurdukça adanın ardındaki direkler tek tek belirir, sonra kara yelkenli gemi burnu dönüp büyür.
Dünya birimi y_deniz (800x450, ufuk y=150). Katmanlar: gök + yıldız + ay -> ardındaki gemiler -> ada (sH_ada, H ve C ile aynı) -> su -> ay yolu -> öne çıkan gemi."""
from motor import *
import oyun as O, ay, re, s_H_deniz as HD
import s_K_gemi as G
def _oku(ad, yok):
    """C ekibinin bıraktığı kadraj (s_C_sahil): sahneyi yüklemeden dosyasından okunur"""
    for f in ('s_C_sahil', 's_C_sur', 's_C'):
        try: return tuple(float(v) for v in re.search(r'^'+ad+r'\s*=\s*\(([^)]*)\)', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f+'.py')).read(), re.M)[1].split(',') if v.strip())
        except Exception: pass
    return yok
DKAM_ = _oku('DENIZ_KAM', (520., 200., 4.2)); DIREK = _oku('DIREK', (556., 121.3)); X0_ = DKAM_[0]; Z0_ = DKAM_[2]
UF = 150.; AY = (505., 48., 17.)
def zemin(k, t, g=1., sis=1., cizik=1.):
    """C01'in boş denizi (s_C_sur.bos_deniz ile aynı işlev, aynı kadraj), ay ışığında; adasız. g: ayın gücü. sis: adanın ardındaki aydınlık (direkler kara kalsın diye). cizik: su çizgilerinin kalınlığı"""
    X, Y, z = k; F, E = HD.deniz(yh=540+(UF-Y)*z, zz=z/Z0_, t=t, ada_x=X, gokz=Z0_, dal=.35, sx=(X-X0_)*Z0_, yeni=True, ada=0., cizik=cizik); F = F.copy(); E = E.copy(); wx, wy = (xx-W/2)/(z*S)+X, (yy-H/2)/(z*S)+Y; L = F @ np.array([.20, .55, .25], f32); su = np.clip((wy-UF)*z*S+.5, 0, 1)
    d = np.hypot(wx-AY[0], (wy-AY[1])*1.1); ha = np.exp(-d/70.); uf = np.exp(-np.clip(UF-wy, 0, None)/42.); yan = np.exp(-((wx-AY[0]-40)/210.)**2); Ig = (.070+.44*np.clip(L-.10, 0, 1))*(.66+1.05*ha)+.30*uf**1.25*(.42+.78*yan)*sis
    P = np.clip(wy-UF, 0, None)*Z0_; pay = np.exp(-np.abs(wx-AY[0])/260.); Is = (.035+.66*np.clip(L-.09, 0, 1))*(.62+.55*pay)*(1-.30*np.exp(-P/50.))+.15*np.exp(-P/26.)*pay; ax = np.abs(wx-560)/134.; Is = Is*(1-.55*np.exp(-(P/(105.*np.clip(1.02-ax**2, .03, 1)))**2)*np.clip(1.10-ax*1.05, 0, 1))
    su = su[..., None]; N = Ig[..., None]*np.array((1.04, .69, .44), f32)*(1-su)+Is[..., None]*np.array((1.02, .74, .55), f32)*su; F = N*g+F*np.array((.045, .032, .025), f32)*(1-su); E[..., 0] *= .10; return F, E
def ayli(K, k, t, g=1.): ay.yildiz(K, k, t, n=110, a=.85*g, kutu=(-60, -20, 860, 112), gok=False, bosluk=(AY[0], AY[1], AY[2]*2.)); ay.ay(K, k, AY[0], AY[1], AY[2], t, a=g, hale=1.2, bulut=0.); return K
def ada(K, k, g=1., b=1.):
    """H'nin kayalı adası (sH_ada; C01 ve H02'deki ada), gece: kara kütle, altın fırçası sönük; ay sırtını gümüşle çizer, dibindeki köpük parlar. b: boyu (yaklaşırken gökten hızlı büyür, gemileri saklar)"""
    z = k[2]; koy(K, 'sH_ada', None, 152.4, kam=k, sc=b, sy=-.42, a=.55*g, bul=1.3*z/Z0_, dolu=((.045, .030, .022), 1.)); koy(K, 'sH_ada', kam=(k[0]+1.2/z, k[1]+2.8/z, z), sc=b, dolu=((1.02, .90, .80), 1.), a=.85*g); koy(K, 'sH_ada', kam=k, sc=b, dolu=((.026, .018, .013), .54), ton=(1.05, .74, .56)); return K
def ipucu(K, k, t, g=1.):
    """C01'deki ipucu: adanın belinden çıkan tek direk ucu, aynı yerde, bu kez gece (ada üstüne çizilince dibi örtülür)"""
    if g <= 0: return
    F = K[0]; X, Y, z = k; q = z*S; e = lambda *P: (np.array(P, np.float64)-(X, Y))*q+(W/2, H/2); x, y = DIREK[:2]; u = (x+.25*math.sin(t*1.1), y-16.5); G_ = F.copy(); kr, gu = (.030, .020, .016), (.86, .76, .68)
    for d in (-6.5, 7.5): cizgi(G_, e((u[0], u[1]+1.5), (x+d, y+9)), .5*q, gu, .45)
    cizgi(G_, e((x, y+8), u), 1.6*q, kr); cizgi(G_, e((x-.5, y+8), (u[0]-.5, u[1])), .5*q, gu, .8); v = np.linspace(0, 1, 12); cizgi(G_, e(*[(u[0]-6.4*a, u[1]+1.+.9*math.sin(a*5-t*6)*a+.7*a) for a in v]), 1.9*q, kr, 1., uc=(.02, .6)); F *= 1-g; F += G_*g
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
