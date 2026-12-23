"""Canova'nın Medusa'sının (Met 204758, CC0) ağzından gravür ağız kareleri. Çizgi film dudağının yerine geçti (Neon, 22 Aralık).
/root/.venv-buyut/bin/python3 tools/agiz_gravur.py [onizleme.jpg]   → varlik/film/mur.webp (mürekkep, doğal açıklık), dud0–dud7.webp (vermilyon dudak, kapalı → bağırır)"""
import cv2, numpy as np, sys
a = cv2.imread('varlik/film/medusa.webp', -1)[830:1050, 330:710, :3]; Z = 6; g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); g = cv2.resize(g, None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; H, W = g.shape; k = Z/3.
Y, X = np.mgrid[0:H, 0:W].astype(np.float32); x_ = X[0]/k
ip = lambda P: np.interp(x_, *zip(*P)).astype(np.float32)*k
ust = ip([(0, 250), (225, 250), (270, 243), (320, 213), (430, 212), (500, 222), (600, 243), (700, 240), (800, 248), (860, 268), (905, 285), (1140, 300)]); alt = ip([(0, 250), (225, 250), (270, 266), (310, 305), (450, 312), (600, 325), (700, 328), (830, 342), (880, 318), (905, 285), (1140, 300)])
yv = lambda v, s=22: cv2.GaussianBlur(v.reshape(1, -1), (0, 0), s*k, borderType=cv2.BORDER_REPLICATE)[0]; ust, alt = yv(ust), yv(alt)
dud = np.zeros((H, W), np.float32); cv2.fillPoly(dud, [np.int32(np.array(P)*k) for P in ([(215, 252), (255, 222), (300, 186), (360, 140), (410, 118), (455, 116), (520, 142), (588, 170), (640, 156), (700, 148), (790, 166), (850, 212), (915, 285), (880, 330), (225, 262)], [(225, 256), (300, 350), (350, 408), (430, 448), (520, 468), (610, 482), (715, 486), (800, 460), (850, 410), (893, 338), (905, 285)])], 1.); dud = cv2.GaussianBlur(dud, (0, 0), 5)
gd = g.copy(); ic = (Y > ust-6*k) & (Y < alt+6*k) & (X > 235*k) & (X < 900*k); gd = cv2.inpaint((gd*255).astype(np.uint8), (ic*255).astype(np.uint8), 9, cv2.INPAINT_TELEA).astype(np.float32)/255
n = cv2.GaussianBlur(gd, (0, 0), 5); lo, hi = np.percentile(n, 2), np.percentile(n, 88); T = np.clip((n-lo)/(hi-lo), 0, 1); yum = cv2.GaussianBlur(gd, (0, 0), 26)
sol = np.clip(1.35-np.sqrt(((X/k-570)/470)**2+((Y/k-320)/(270))**2)*1.25, 0, 1)
def kare(ac, renk):
    p = np.clip(1-((X/k-575)/345)**2, 0, 1)**.55; hed = ust+(alt-ust)*0+ac*k*p; kal = -.22*max(0, ac-90)*k*p; ust2, hed2 = ust+kal, hed+kal*.3
    fa = lambda d, L: np.clip(1-d/(L*k), 0, 1)**1.5
    sy = np.where(Y < (ust2+hed2)/2, Y-kal*fa(ust2-Y, 210), Y+(alt-hed2)*fa(Y-hed2, 330)); R = lambda f: cv2.remap(f, X, sy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    t, d, s, yu = R(T), R(dud), sol, R(yum); icte = np.clip(np.minimum(Y-ust2, hed2-Y)/3+.5, 0, 1)*(p > 0)
    faz = (sy+150*yu*k+.02*k*(X/k-570)**2/9)/(8.2*k); q = np.abs((faz % 1)-.5)*2; kal_ = np.clip((1-t)*1.12-.05, 0, .93)*np.clip(s*1.3, 0, 1); m = np.clip((kal_-(1-q))*7*k/2+.5, 0, 1)*(kal_ > .035)
    faz2 = (X*.5+sy*1.0)/(9.5*k); q2 = np.abs((faz2 % 1)-.5)*2; k2 = np.clip((.42-t)*1.7, 0, .7)*s; m = np.maximum(m, np.clip((k2-(1-q2))*7*k/2+.5, 0, 1)*(k2 > .03))
    cev = np.exp(-((Y-ust2)/(3.4*k))**2)+np.exp(-((Y-hed2)/(2.4*k))**2); m = np.maximum(m, np.clip(cev*1.6*(p > .02), 0, 1)); m = np.maximum(m, icte)
    if ac > 45:                                       # üst dişler: kâğıt, aralarında ince çizgi; dil: seyrek tarama
        dh = min(46, ac*.24)*k*np.clip(p*1.25-.2, 0, 1); di = np.clip(np.minimum(Y-ust2-5*k, ust2+5*k+dh-Y)/3+.5, 0, 1)*(p > .22); ar = np.abs((((X/k-575)/(58-.02*np.abs(X/k-575)))+.5) % 1-.5); di *= np.clip((np.abs(ar-.0)-.035)*30, 0, 1); m = m*(1-di*.96)
        if ac > 120: dl = np.clip((Y-(hed2-ac*.40*k*np.clip(1-((X/k-575)/215)**2, 0, 1)))/3, 0, 1)*icte*np.clip((np.abs(((sy/(9*k)) % 1)-.5)*2-.62)*5, 0, 1); m = m*(1-.75*dl)
    o = np.zeros((H, W, 4), np.float32); M = np.array([.07, .05, .08]); KR = np.array([.17, .17, .47]) if renk else M; al = m.copy(); C = np.ones((H, W, 3), np.float32)*M
    if renk: dy = d*(1-icte)*np.clip(sol*3, 0, 1)*.84; al = 1-(1-m)*(1-dy); C = (M*m[..., None]+KR*(dy*(1-m))[..., None])/np.maximum(al, 1e-4)[..., None]
    o[..., :3], o[..., 3] = C, al; return (cv2.resize(o, (W//2, H//2), interpolation=cv2.INTER_AREA).clip(0, 1)*255).astype(np.uint8)
K = {'mur': kare(78, 0)}; K.update({f'dud{i}': kare(v, 1) for i, v in enumerate([0, 22, 50, 84, 122, 162, 205, 245])})
for n_, v in K.items(): cv2.imwrite(f'varlik/film/{n_}.webp', v, [cv2.IMWRITE_WEBP_QUALITY, 92])
if len(sys.argv) > 1:
    f = lambda v: cv2.resize((v[..., :3]*(v[..., 3:]/255.)+np.array([190, 220, 232])*(1-v[..., 3:]/255.)).astype(np.uint8), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA); L = [f(K[n_]) for n_ in ('mur', 'dud0', 'dud2', 'dud4', 'dud6', 'dud7')]; cv2.imwrite(sys.argv[1], np.vstack([np.hstack(L[:3]), np.hstack(L[3:])]))
