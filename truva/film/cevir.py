"""Gravürü mineye çevirir. mine(gri, bolge) -> BGR uint8
bolge: {ad: maske 0..1}; adlar: 'ten' (beyaz beden), 'bez' (lacivert giysi + altın çizgi), 'koyu' (kahve giysi), 'yesil' (toprak), 'tugla', 'altin', 'deniz', 'gece' (varsayılan zemin), 'at' (bembeyaz)
altincizgi(gri) -> BGRA: yalnız altın çizgi (Sinon'un uydurduğu hikâye), koyu mine üstüne konur."""
import cv2, numpy as np
f32 = np.float32
P = dict(ten=[(0, (.10, .07, .08)), (.35, (.44, .37, .38)), (.65, (.80, .76, .77)), (1, (.98, .96, .96))], at=[(0, (.12, .09, .09)), (.3, (.55, .50, .50)), (.6, (.88, .85, .85)), (1, (1, .985, .98))],
         bez=[(0, (.06, .02, .01)), (.40, (.34, .09, .05)), (.72, (.60, .20, .12)), (.9, (.42, .55, .62)), (1, (.42, .74, .92))], koyu=[(0, (.02, .02, .05)), (.45, (.07, .13, .30)), (.75, (.12, .32, .58)), (1, (.40, .74, .95))],
         yesil=[(0, (.02, .03, .02)), (.55, (.07, .16, .10)), (.85, (.12, .34, .30)), (1, (.38, .70, .82))], tugla=[(0, (.03, .02, .05)), (.5, (.13, .11, .34)), (.85, (.20, .26, .52)), (1, (.42, .72, .90))],
         altin=[(0, (.03, .07, .16)), (.5, (.16, .46, .72)), (1, (.48, .84, 1.))], deniz=[(0, (.16, .08, .06)), (.45, (.56, .42, .36)), (1, (.92, .82, .78))], gece=[(0, (.05, .018, .012)), (.5, (.26, .09, .055)), (.85, (.46, .19, .11)), (1, (.62, .30, .18))])
def ton(g, L):
    X = [a for a, _ in L]; return np.stack([np.interp(g, X, [c[k] for _, c in L]) for k in range(3)], -1).astype(f32)
def gri(im, dus=2, yuk=98):
    """kâğıt lekesini ve sarılığı atar: yerel kâğıt düzeyine böler, 0..1"""
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(f32) if im.ndim == 3 else im.astype(f32); k = max(31, min(g.shape)//14 | 1); s = cv2.resize(g, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA); z = cv2.dilate(s, np.ones((max(3, k//16) | 1,)*2)); z = cv2.GaussianBlur(z, (0, 0), k/10); z = cv2.resize(z, (g.shape[1], g.shape[0]), interpolation=cv2.INTER_CUBIC); g = g/np.maximum(z, 40); a, b = np.percentile(g[::7, ::7], (dus, yuk)); return np.clip((g-a)/(b-a), 0, 1)
def mine(im, bolge=None, zemin='gece', kont=1.12):
    g = gri(im) if im.dtype == np.uint8 else im; g = np.clip((g-.5)*kont+.5, 0, 1); y = cv2.GaussianBlur(g, (0, 0), 2.2); g2 = np.clip(g*.72+y*.28, 0, 1); C = ton(g2, P[zemin])
    for ad, m in (bolge or {}).items():
        m = (m.astype(f32)/(255 if m.max() > 1 else 1)); m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; C = C*(1-m)+ton(g2, P[ad])*m
    r = np.random.default_rng(1); d = cv2.GaussianBlur(r.normal(size=(g.shape[0]//8+1, g.shape[1]//8+1)).astype(f32), (0, 0), 6); d = cv2.resize(d, (g.shape[1], g.shape[0]))*6; C *= (1+.10*np.clip(d, -1.5, 1.5))[..., None]      # camın düzensizliği
    return np.clip(C*255, 0, 255).astype(np.uint8)
def altincizgi(im, kalin=1., esik=.42):
    """koyu çizgiler altına döner; alfa = çizgi koyuluğu"""
    g = gri(im) if im.dtype == np.uint8 else im; c = np.clip((esik+.25-g)/.45, 0, 1); c = cv2.GaussianBlur(c, (0, 0), .6*kalin); c = np.clip(c*1.25, 0, 1); r = np.random.default_rng(2); d = cv2.resize(cv2.GaussianBlur(r.normal(size=(g.shape[0]//4+1, g.shape[1]//4+1)).astype(f32), (0, 0), 3), (g.shape[1], g.shape[0]))*4
    R = np.array((.34, .74, .96), f32)*(1+.16*np.clip(d, -1.5, 1.5))[..., None]; return np.dstack([np.clip(R*255, 0, 255), c*255]).astype(np.uint8)
