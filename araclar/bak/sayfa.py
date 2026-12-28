# İzleme sayfası: her altyazı öbeğinin karesi, altında sözüyle. Filmi "izlemek" ve taze göze vermek için.
#   python araclar/bak/sayfa.py FILM.mp4|PARCA_KLASORU FILM.srt CIKTI_KLASORU [t0 t1]
# PARCA_KLASORU: çizim sürerken 000000_000240.mp4 + .tamam dilimleri (cek.py düzeni, 60 kare). Uzun filmde t0 t1 ile bölüp yan yana çalıştır.
import cv2, sys, os, glob, numpy as np, skia
F, srt, K = sys.argv[1:4]; t0, t1 = (float(x) for x in (sys.argv[4:6] or (0, 1e9))); os.makedirs(K, exist_ok=True); cv2.setNumThreads(1)
FONT = os.path.join(os.path.dirname(__file__), '../../deniz-kizi/film/font/EBGaramond_500Medium.ttf')
sn = lambda s: sum(float(x.replace(',', '.'))*m for x, m in zip(s.split(':'), (3600, 60, 1)))
S = []
for b in open(srt, encoding='utf8').read().strip().split('\n\n'):
    q = b.split('\n'); a, e = map(sn, q[1].split(' --> ')); S.append((a, e, ' '.join(q[2:])))
if os.path.isdir(F):
    P = sorted((int(os.path.basename(p)[:6]), int(os.path.basename(p)[7:13]), p) for p in glob.glob(F+'/*_*.mp4') if os.path.exists(p+'.tamam')); fps = 60.
else:
    c = cv2.VideoCapture(F); fps = c.get(5); P = [(0, int(c.get(7)), F)]
son_ = P[-1][1]/fps
T = []; son = 0
def bos(ust, pay):
    t = son+.7
    while ust-t > pay: T.append((t, '(söz yok)')); t += 1.6
for a, e, m in S:
    bos(a, .9); n = 1 if e-a < 2.4 else 2
    T += [(a+(e-a)*(j+.5)/n, m if j == 0 else '…') for j in range(n)]; son = e
bos(son_, .3); T = [x for x in T if t0 <= x[0] < t1]
tf = skia.Typeface.MakeFromFile(FONT); I = []; ac = None
for t, m in T:
    f = round(t*fps); d = next((p for p in P if p[0] <= f < p[1]), None)
    if d is None: continue
    if ac is None or ac[0] != d[0]: ac = (d[0], cv2.VideoCapture(d[2]))
    ac[1].set(cv2.CAP_PROP_POS_FRAMES, f-d[0]); ok, im = ac[1].read()
    if not ok: continue
    g = cv2.cvtColor(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGBA); s = skia.Surface(640, 412); k = s.getCanvas(); k.clear(skia.Color(250, 248, 240))
    k.drawImage(skia.Image.fromarray(np.ascontiguousarray(g), skia.kRGBA_8888_ColorType), 0, 0); fo = skia.Font(tf, 21); L = ['']
    for x in m.split():
        if fo.measureText(L[-1]+' '+x) > 560: L.append('')
        L[-1] = (L[-1]+' '+x).strip()
    k.drawString(f'{int(t//60)}:{t%60:04.1f}', 6, 382, skia.Font(tf, 18), skia.Paint(Color=skia.Color(170, 40, 30), AntiAlias=True))
    for j, x in enumerate(L[:2]): k.drawString(x, 64, 381+22*j, fo, skia.Paint(Color=skia.ColorBLACK, AntiAlias=True))
    I.append(cv2.cvtColor(s.toarray(colorType=skia.kRGBA_8888_ColorType), cv2.COLOR_RGBA2BGR))
for p in range(0, len(I), 12):
    q = I[p:p+12]; q += [np.full((412, 640, 3), 255, np.uint8)]*(12-len(q)); cv2.imwrite(f'{K}/s{int(t0):04d}_{p//12+1:02d}.jpg', np.vstack([np.hstack(q[r:r+3]) for r in range(0, 12, 3)]), [1, 84])
print(len(I), 'kare', (len(I)+11)//12, 'sayfa', len(T)-len(I), 'eksik')
