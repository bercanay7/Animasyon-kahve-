"""Rahibin başı: portrenin boyalı başı (p_laokoon_bas), şapkasındaki kırmızı top yerine levhadaki yapraklı çiçek (4:46'daki şapkayla aynı çiçek).
python s_D_bas.py [deneme.jpg]   -> ../parca/sD_bas.png/json"""
import cv2, json, math, sys, os, numpy as np
from s_D_3b import Boya, pisir, R, YESIL
from ic2_boya import ALTIN
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca'); CX, CY = 2977.5, 2105.5; KIR, KOR = R(.10, .055, .62), R(.09, .055, .86)
def cicek(k=8):
    s = Boya((2916, 2050, 3056, 2166), k, 4); q = lambda a, r, x=CX, y=CY: (x+r*math.cos(a), y+r*math.sin(a))
    for (x0, y0), (x1, y1), w in (((3000, 2116), (3037, 2107), 8.5), ((2998, 2122), (3026, 2121), 6.), ((2958, 2121), (2933, 2139), 7.5)):      # şerit boyunca yatan yapraklar
        d = np.array((x1-x0, y1-y0)); n = np.array((-d[1], d[0]))/np.hypot(*d); m = np.array((x0, y0)); L = [(*m, 1), tuple(m+d*.35+n*w), tuple(m+d*.72+n*w*.6), (*(m+d), 1), tuple(m+d*.72-n*w*.6), tuple(m+d*.35-n*w)]; s.sek(L, YESIL*1.7, 4.5, us=.7, yon=math.degrees(math.atan2(d[1], d[0]))+62, ara=2.5, q=.5, par=.5, kont=1.4, golge=.5, gr=3, gy=1.5, koyu=.3, genis=4, tugla=0., yaprak=.62); s.cizgi([tuple(m), tuple(m+d*.5+n*.8), tuple(m+d*.96)], [.8, .7, .3], .9)
    sira = [6, 1, 4, 7, 2, 5, 0, 3]
    for i in sira:
        a = 2*math.pi*i/8+.21; c = np.array(q(a, 20.6)); r = 11.9*(1+.05*math.sin(i*2.3)); t = np.linspace(0, 2*math.pi, 13)[:-1]; T = [tuple(c+r*np.array((math.cos(b+a)*(1.06 if abs(math.cos(b)) > .8 else 1), math.sin(b+a)))) for b in t]; s.sek(T, KIR*(.92+.12*math.sin(i*1.7)), 6.5, us=.6, q=.5, par=1., kont=1.35, golge=.55, gr=2.6, gy=1., koyu=.45, genis=5, tugla=0., yaprak=9., tane=.42)
        s.cizgi([q(a, 11), q(a+.02, 17), q(a+.05, 24)], [.9, .8, .2], .75)
        yo = 1 if i % 2 else -1; A = [a+yo*b for b in (-2.0, -1.45, -.7, 0., .7, 1.35)]; C_ = [tuple(c+8.6*np.array((math.cos(b), math.sin(b)))) for b in A]; s.serit(C_, [3.7, 2.9, 2.5, 2.8, 2.6, 1.3], ALTIN*1.25, kab=1.5, ara=2.2, kont=.75, golge=.4, gr=1.2, tugla=0., yaprak=.35)      # taç yaprağının altın kıvrımı: C
    for i in range(8): a = 2*math.pi*(i+.5)/8+.21; s.percin(*q(a, 12.6), 1.75, ALTIN*1.3)
    t = np.linspace(0, 2*math.pi, 17)[:-1]; s.sek([q(b, 9.8) for b in t], KOR, 7., us=.5, q=.5, par=1., kont=1.3, golge=.6, gr=2.4, gy=1., koyu=.35, genis=4, tugla=0., yaprak=9., tane=.2)
    im = pisir(s, koyu=.30).astype(np.float32)
    def leke(x, y, rx, ry, renk, a): u, v = (s.X-x)/rx, (s.Y-y)/ry; w = (np.exp(-(u*u+v*v)*1.6)*a*(im[..., 3]/255))[..., None]; im[..., :3] = im[..., :3]*(1-w)+np.array(renk, np.float32)*w
    leke(CX-3.2, CY-3.4, 2.6, 1.9, (214, 214, 250), .95); leke(CX+2.6, CY+4.2, 4.6, 2.4, (60, 70, 250), .55)
    for i in range(8): a = 2*math.pi*i/8+.21; x, y = q(a, 17.5); leke(x-1.2, y-1.6, 3.4, 2.2, (70, 62, 236), .55 if math.sin(a) < .3 else .30)      # cam altında folyo parıltısı
    return s, np.clip(im, 0, 255).astype(np.uint8)
def yap():
    b = cv2.imread(f'{P}/p_laokoon_bas.png', -1); j = json.load(open(f'{P}/p_laokoon_bas.json')); k = j['olcek']; s, c = cicek(k); x, y = int(round((s.x0-j['x0'])*k)), int(round((s.y0-j['y0'])*k)); x0, y0 = max(0, -x), max(0, -y); h, w = min(c.shape[0], b.shape[0]-y), min(c.shape[1], b.shape[1]-x); pay = 0
    if x < 0: pay = -x; b = cv2.copyMakeBorder(b, 0, 0, pay, 0, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); j['x0'] -= pay/k; x = 0; w = min(c.shape[1], b.shape[1])
    c = c[y0:h, :w].astype(np.float32); d = b[y+y0:y+h, x:x+w].astype(np.float32); a = c[..., 3:]/255; A = d[..., 3:]/255; o = a+A*(1-a); d[..., :3] = (c[..., :3]*a+d[..., :3]*A*(1-a))/np.maximum(o, 1e-3); d[..., 3:] = o*255; b[y+y0:y+h, x:x+w] = np.clip(d+.5, 0, 255).astype(np.uint8); cv2.imwrite(f'{P}/sD_bas.png', b); json.dump(j, open(f'{P}/sD_bas.json', 'w')); return b, j
if __name__ == '__main__':
    b, j = yap()
    if len(sys.argv) > 1:
        a = b[..., 3:].astype(np.float32)/255; f = (b[..., :3]*a+np.array((40, 52, 46))*(1-a)).astype(np.uint8); g = cv2.resize(f, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); c = np.full((900, g.shape[1], 3), (40, 52, 46), np.uint8); c[:min(900, g.shape[0])] = g[:900]; cv2.imwrite(sys.argv[1], np.hstack([cv2.resize(f[:1000, :1300], (1170, 900), interpolation=cv2.INTER_AREA), c]), [1, 93])
