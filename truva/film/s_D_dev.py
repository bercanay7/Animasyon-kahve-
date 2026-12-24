"""D için geliştirme kabuğu: film.py'nin komutları, ama kesikler diskten hazır düzeylerle açılır (15 sn yerine 1 sn). Yalnız denemede kullanılır; sahne buna bağlı değil.
  BOY=540 python s_D_dev.py kareler 75.1 76 -o x.jpg | serit t0 t1 n -o x.jpg | parca t0 t1 x.mp4 | tek 83.9 x.png | hiz 76 83.9"""
import os, sys, time
os.environ.setdefault('BOY', '540')
import motor, numpy as np, json
ON = f'{motor.VERI}/sahne_D/onbellek'; os.makedirs(ON, exist_ok=True); _eski = motor.Parca.__init__
def _hizli(s, ad):
    p = f'{motor.KLASOR}/{ad}.png'; m = int(os.path.getmtime(p)*10); f = f'{ON}/{ad}.json'
    if os.path.exists(f):
        j = json.load(open(f))
        if j['m'] == m:
            jj = json.load(open(p[:-4]+'.json')) if os.path.exists(p[:-4]+'.json') else {}; s.ad, s.k, s.x0, s.y0 = ad, jj.get('olcek', 1), jj.get('x0', 0), jj.get('y0', 0); s.h, s.w = j['hw']; s.mil = jj.get('mil', [s.x0+s.w/s.k/2, s.y0+s.h/s.k/2]); s.j = jj; s.en, s.boy = s.w/s.k, s.h/s.k; s.d = [(k, np.asarray(np.load(f'{ON}/{ad}_{i}_r.npy', mmap_mode='r')), np.asarray(np.load(f'{ON}/{ad}_{i}_e.npy', mmap_mode='r'))) for i, k in enumerate(j['k'])]; return
    _eski(s, ad)
    for i, (k, R, E) in enumerate(s.d): np.save(f'{ON}/{ad}_{i}_r.npy', R); np.save(f'{ON}/{ad}_{i}_e.npy', E)
    json.dump(dict(m=m, hw=[s.h, s.w], k=[q[0] for q in s.d]), open(f, 'w'))
motor.Parca.__init__ = _hizli
import cv2, film, zaman as Z
from motor import H, W
if __name__ == '__main__':
    k = sys.argv[1]; o = sys.argv[sys.argv.index('-o')+1] if '-o' in sys.argv else f'{motor.VERI}/sahne_D/cik.jpg'; A = [q for i, q in enumerate(sys.argv[2:], 2) if q != '-o' and sys.argv[i-1] != '-o']; import importlib; D = importlib.import_module(os.environ.get('MOD', 's_D')); kare = lambda v: D.kare(*Z.hikaye(v))
    if k == 'kareler': film.yaz([(float(v), kare(float(v))) for v in A], o, *((4, 480) if len(A) > 12 else (3, 640)))
    elif k == 'serit': a, b, n = float(A[0]), float(A[1]), int(A[2]); film.yaz([(v, kare(v)) for v in np.linspace(a, b, n)], o, 4, 480)
    elif k == 'tek': cv2.imwrite(o if '-o' in sys.argv else A[1], kare(float(A[0])))
    elif k == 'hiz':
        for v in A: kare(float(v)); t = time.time(); kare(float(v)); print(v, round(time.time()-t, 3))
    elif k == 'parca':
        import subprocess; F = film.FPS; a, b = round(float(A[0])*F), round(float(A[1])*F); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-threads', '1', A[2]], stdin=subprocess.PIPE); t = time.time()
        for i in range(a, b): p.stdin.write(kare(i/F).tobytes())
        p.stdin.close(); p.wait(); print(A[2], b-a, 'kare', round(time.time()-t, 1), 'sn')
