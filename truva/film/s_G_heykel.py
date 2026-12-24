"""Athena heykeli, altın masal dilinde: 164v'deki PALLAS heykeli (parca/c_heykel) + çizgiyle kaide + başının üstünde ad şeridi.
python s_G_heykel.py -> parca/sG_heykel.png .json _ort.png (masal.ciz ile çizilir; mil: kaidenin altı). Tanrının kendisi değil, HEYKEL: kaidesi ve boş gözleri var."""
import cv2, numpy as np, json, os
from PIL import Image, ImageDraw, ImageFont
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); k = 4; P = f'{K}/parca/'; f32 = np.float32
im = cv2.imread(P+'c_heykel.png', -1).astype(f32); j = json.load(open(P+'c_heykel.json')); X0, Y0 = j['x0'], j['y0']; h, w = im.shape[:2]
SOL, UST, SAG, ALT_ = 846., 462., 1064., 1012.; W, H = int((SAG-SOL)*k), int((ALT_-UST)*k); C = np.zeros((H, W, 4), f32); a, b = int((Y0-UST)*k), int((X0-SOL)*k); C[a:a+h, b:b+w] = im[:, :min(w, W-b)]
al = C[..., 3]/255; L = C[..., :3] @ np.array([.114, .587, .299], f32); ALTIN = np.array((88, 184, 240), f32)
cizgi = np.clip((92-L)/46, 0, 1)*al; ic = np.clip(cv2.erode((al > .5).astype(np.uint8), np.ones((3, 3), np.uint8)), 0, 1)*al
dolgu = np.clip((L-60)/120, 0, 1)*ic                                              # gövde: koyu altın, ışığı baskının boyasından
m = np.zeros((H, W), np.uint8); o = np.zeros((H, W), np.uint8); q = lambda x, y: (int(round((x-SOL)*k)), int(round((y-UST)*k)))
def cz(pts, kal=5, kapali=False): cv2.polylines(m, [np.array([q(*p) for p in pts], np.int32)], kapali, 255, kal, cv2.LINE_AA)
def kutu(x0, y0, x1, y1, kal=5): cv2.rectangle(o, q(x0, y0), q(x1, y1), 255, -1); cz([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], kal, True)
X = 958.                                                                          # kaide: iki silme, gövde, tarama
kutu(X-88, 908, X+92, 918, 6); kutu(X-80, 918, X+84, 926, 4); kutu(X-70, 926, X+74, 990, 6); kutu(X-82, 990, X+86, 1000, 6); r = np.random.default_rng(4)
for i in range(46): y = 929+i*1.33; u = r.uniform(.12, .42); cz([(X-68, y), (X-68+142*u*(.55 if i % 3 else 1), y+.4)], 2)
for i in range(30): y = 930+i*2.; u = r.uniform(.05, .16); cz([(X+72, y), (X+72-142*u, y+.4)], 2)
f = ImageFont.truetype(f'{K}/font/serit.ttf', 23*k); s = 'PALLAS'; ar = 3.0*k; G = [f.getlength(c) for c in s]; tw = sum(G)+ar*(len(s)-1); sx0, sx1, sy0, sy1 = X-68, X+66, 540, 574      # başın üstünde, mızrağın solunda ad şeridi
E_ = np.array([(sx0+(sx1-sx0)*u, sy0+3.2*np.sin(u*3.6+.3)) for u in np.linspace(0, 1, 40)]); A_ = E_+(0, sy1-sy0); ser = np.vstack([E_, A_[::-1]]); cv2.fillPoly(o, [np.array([q(*p) for p in ser], np.int32)], 255); T = Image.new('L', (W, H), 0); D = ImageDraw.Draw(T); x = q(X-1, 0)[0]-tw/2
for c, g in zip(s, G): u = (x+g/2)/k+SOL; D.text((x, q(0, (sy0+sy1)/2+3.2*np.sin((u-sx0)/(sx1-sx0)*3.6+.3))[1]), c, font=f, fill=255, anchor='lm', stroke_width=1); x += g+ar
cz(ser, 5, True); cz(E_+(0, 3.4), 2); cz(A_-(0, 3.4), 2); m = np.maximum(m, np.asarray(T)); eg = cv2.GaussianBlur(m, (0, 0), .8).astype(f32)/255
A = np.clip(np.maximum.reduce([cizgi, dolgu*.78, eg]), 0, 1); R = ALTIN*(np.maximum(cizgi, eg)[..., None]*1.0)+ALTIN*np.array((.62, .74, .82), f32)*(dolgu*.80)[..., None]*(1-np.maximum(cizgi, eg))[..., None]; R = R/np.maximum(A, 1e-3)[..., None]; r_ = cv2.GaussianBlur(np.random.default_rng(1).normal(size=(H, W)).astype(f32), (0, 0), 1.4); R *= (1+r_*.10)[..., None]
ort = np.maximum((al > .4).astype(np.uint8)*255, o); ort = cv2.morphologyEx(ort, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
cv2.imwrite(P+'sG_heykel.png', np.dstack([np.clip(R, 0, 255), A*255]).round().astype(np.uint8)); cv2.imwrite(P+'sG_heykel_ort.png', cv2.resize(cv2.GaussianBlur(ort, (0, 0), 1), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
json.dump(dict(olcek=k, x0=SOL, y0=UST, mil=[X, 1000.], giris=[X, 1000.], cikis=[X, 540.], goz=[[952.7, 620.], [967.2, 622.3]], kaynak='164v'), open(P+'sG_heykel.json', 'w')); print(C.shape)
t = np.zeros((40, 40, 3), np.uint8); B = np.zeros((H, W, 3), f32)+(40, 16, 10); a_ = A[..., None]; o_ = (ort/255.)[..., None]; cv2.imwrite('/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/t2/sG_heykel.jpg', cv2.resize((B*(1-a_)+R*a_).clip(0, 255).astype(np.uint8), None, fx=.55, fy=.55, interpolation=cv2.INTER_AREA), [1, 92])
