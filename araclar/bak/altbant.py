# Altyazı neyi kapatıyor: SRT'yi filme yayılmış 40 kareye basar (teslim denetimindeki alt_bant için elle bakılır).
#   python araclar/bak/altbant.py FILM.mp4 FILM.srt CIKTI_ONEKI [altyazıda geçen, mutlaka bakılacak söz …]
import re, cv2, sys, subprocess, numpy as np, skia
from concurrent.futures import ThreadPoolExecutor
F, srt, O, soz = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
sn = lambda q: sum(float(x)*y for x, y in zip(q.replace(',', '.').split(':'), (3600, 60, 1)))
L = [(sn(a), sn(b), m.strip().split('\n')) for a, b, m in re.findall(r'(\S+) --> (\S+)\n(.*?)(?:\n\n|\Z)', open(srt, encoding='utf8').read(), re.S)]
uz = sorted(range(len(L)), key=lambda i: -max(map(len, L[i][2]))*len(L[i][2]))[:8]
sec = list(dict.fromkeys([i for i, x in enumerate(L) if any(s in ' '.join(x[2]) for s in soz)]+uz+list(range(3, len(L), max(1, len(L)//30)))))[:40]; sec.sort()
def al(i):
    t = (L[i][0]+L[i][1])/2
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', F, '-frames:v', '1', '-vf', 'scale=960:540', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True).stdout
    im = cv2.cvtColor(cv2.imdecode(np.frombuffer(b, np.uint8), 1), cv2.COLOR_BGR2RGBA); sf = skia.Surface(im); c = sf.getCanvas(); ft = skia.Font(skia.Typeface('DejaVu Sans'), 34); n = len(L[i][2])
    for k, m in enumerate(L[i][2]):
        w = ft.measureText(m); y = 520-44*(n-1-k); c.drawRect(skia.Rect.MakeXYWH(480-w/2-8, y-34, w+16, 44), skia.Paint(Color=skia.ColorSetARGB(190, 0, 0, 0))); c.drawString(m, 480-w/2, y, ft, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))
    o = cv2.cvtColor(sf.toarray(colorType=skia.kRGBA_8888_ColorType), cv2.COLOR_RGBA2BGR); cv2.putText(o, f'{int(t//60)}:{t%60:04.1f}', (8, 24), 0, .7, (0, 255, 255), 2); return cv2.resize(o, (640, 360), interpolation=cv2.INTER_AREA)
with ThreadPoolExecutor(3) as e: K = list(e.map(al, sec))
for p in range(0, len(K), 20):
    G = K[p:p+20]; G += [np.zeros_like(G[0])]*(-len(G) % 4); cv2.imwrite(f'{O}{p//20}.jpg', np.vstack([np.hstack(G[j:j+4]) for j in range(0, len(G), 4)]), [1, 88])
print(len(K), 'kare')
