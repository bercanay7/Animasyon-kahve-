"""M sahnesinin geri sarma malzemesi (öteki sahneler render edildikten SONRA çalışır).
python gerisar.py kucuk  -> VERI/gerisar/kucuk/V.jpg   : 130 sn'den L'nin sonuna kadar yarım saniyede bir küçük kare (render dilimlerinden)
python gerisar.py tam    -> VERI/gerisar/tam/K_n.jpg   : dört tekrarın donmadan önceki hareketli kareleri (1080p; render dilimlerinden)
python gerisar.py buyuk  -> VERI/gerisar/buyuk/K_d.jpg : dört donmuş kare üç kat büyük (BOY=3240 ile yeniden çizilir): d = 0, 46, 50, 55, 60, 64 (don yüzdesi)
Dilim yoksa ilgili kare doğrudan sahneden çizilir."""
import os, sys, glob, re, subprocess, json, numpy as np, cv2
Y = os.path.dirname(os.path.abspath(__file__)); VERI = os.environ.get('TRUVA_VERI', '/tmp/claude-0/s/168265060195/scratchpad/truva'); G = f'{VERI}/gerisar'
DONLAR = 'EFHK'; DON_ANI = (0, 46, 50, 55, 60, 64); FPS = int(os.environ.get('FPS', 30))
def dilimden(kareler, boy):                            # {kare no: BGR}; render_{boy}_{fps} klasöründeki en yeni dilimlerden (aralık başına bir dosya, koşut okunur)
    from concurrent.futures import ThreadPoolExecutor
    D = {}
    for f in sorted(glob.glob(f'{VERI}/rnd_{boy}_{FPS}/*_*_*_*.mp4'), key=os.path.getmtime):
        m = re.match(r'.*/[A-N]_(\d+)_(\d+)_\w+\.mp4$', f)
        if m: D[(int(m[1]), int(m[2]))] = f
    def oku(q):
        (a, b), f = q; ist = sorted(k for k in kareler if a <= k < b); o = {}
        if not ist: return o
        c = cv2.VideoCapture(f); i = a
        while i <= ist[-1] and c.grab():
            if i in ist: o[i] = c.retrieve()[1]
            i += 1
        return o
    o = {}
    with ThreadPoolExecutor(4) as h:
        for q in h.map(oku, sorted(D.items(), key=lambda q: os.path.getmtime(q[1]))): o.update(q)
    return o
if __name__ == '__main__':
    k = sys.argv[1]; boy = int(os.environ.get('KAYNAK', 1080))
    if k == 'buyuk':
        os.environ['BOY'] = '3240'
    sys.path.insert(0, Y); import zaman as Z; os.makedirs(f'{G}/{k}', exist_ok=True); R = Z.Z['TEKRAR']; D = Z.DURMA
    if k == 'kucuk':
        L = [round(v*FPS) for v in np.arange(D[0][0]-1.5, Z.video(Z.Z['SAHNE']['M'])-.2, .5)]; o = dilimden(set(L), boy)
        for q, im in o.items(): cv2.imwrite(f'{G}/kucuk/{q/FPS:08.3f}.jpg', cv2.resize(im, (960, 540), interpolation=cv2.INTER_AREA), [1, 88])
        print(len(o), '/', len(L))
    elif k == 'tam':
        for h, (d, s), r in zip(DONLAR, D, R.values()):
            v1 = Z.video(d); n = round((r['e']-r['s'])*FPS)+3; n1 = round(v1*FPS); L = set(range(n1-n, n1+1)); o = dilimden(L, boy)
            for q, im in o.items(): cv2.imwrite(f'{G}/tam/{h}_{n1-q:03d}.jpg', im, [1, 95])
            print(h, len(o), '/', len(L))
    elif k == 'buyuk':
        import film, importlib
        for h, (d, s) in zip(sys.argv[2] if len(sys.argv) > 2 else DONLAR, [D[DONLAR.index(h)] for h in (sys.argv[2] if len(sys.argv) > 2 else DONLAR)]):
            m = importlib.import_module('s_'+h)
            for a in DON_ANI: cv2.imwrite(f'{G}/buyuk/{h}_{a:02d}.jpg', m.kare(d, a/100), [1, 94]); print(h, a, flush=True)
            json.dump(dict(yuz=list(m.DON_YUZ)), open(f'{G}/buyuk/{h}.json', 'w'))
