"""Kör denetmene: çizilmiş parçalardan kareler + o anda duyulan cümle. python senaryo_duvari.py PARCA_KLASORU|- CIKTI_KLASORU [t0 t1]  ("-": kareleri doğrudan çizer)"""
import sys, os, re, json, glob, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
D, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); K = os.path.dirname(os.path.abspath(__file__))+'/..'; z = open(K+'/zaman.js').read(); C = json.loads(re.search(r'CUES=(\{.*?\});', z)[1]); S = open(K+'/cem_sultan.tr.srt').read().strip().split('\n\n'); sn = lambda s: sum(float(a)*b for a, b in zip(s.replace(',', '.').split(':'), (3600, 60, 1))); L = [(sn(b.split('\n')[1][:12]), sn(b.split('\n')[1][17:29]), ' '.join(b.split('\n')[2:])) for b in S]
f = sorted(q for q in glob.glob(D+'/*.mp4') if not q.endswith('_y.mp4')); R = []; fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
if D == '-':
    sys.path.insert(0, K+'/film'); import film, multiprocessing as mp; t0, t1 = map(float, sys.argv[3:5]); Z = [a+(b-a)*u for a, b, g in film.PL if a >= t0 and a < t1 for u in ([.55] if b-a < 2.4 else [.35, .92] if b-a < 6 else [.2, .55, .93])]; f = []
    def is_(t): return t, cv2.resize(film.kare(t), (640, 360), interpolation=cv2.INTER_AREA)
    with mp.get_context('fork').Pool(3) as h: R = h.map(is_, Z)
for q in f:
    a, b = int(os.path.basename(q)[:5]), int(q[-9:-4]); v = cv2.VideoCapture(q); n = 2 if b-a > 75 else 1
    for u in ([.55] if n == 1 else [.35, .92]):
        i = int((b-a)*u); v.set(cv2.CAP_PROP_POS_FRAMES, i); ok, im = v.read()
        if ok: R.append(((a+i)/30, cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA)))
for s in range(0, len(R), 15):
    P = Image.new('RGB', (3*640, 5*415), 'white'); d = ImageDraw.Draw(P)
    for j, (t, im) in enumerate(R[s:s+15]): x, y = j % 3*640, j//3*415; P.paste(Image.fromarray(im[:, :, ::-1]), (x, y)); m = next((c for a, b, c in L if a-.3 <= t <= b+.3), '(sessiz)'); d.text((x+6, y+364), f'{int(t//60)}:{t%60:04.1f}  '+m[:62], font=fn, fill='black'); d.text((x+6, y+386), m[62:130], font=fn, fill='black')
    P.save(f'{O}/s{s//15+1:02d}.jpg', quality=85)
print(len(R), 'kare')
