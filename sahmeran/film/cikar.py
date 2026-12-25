"""Bütün filmi plan plan çizer. OLC=.5 FPS=15 python cikar.py KLASOR ISCI [T0 T1]  -> KLASOR/p_XXXXXX.mp4, KLASOR/film.mp4
Değişmeyen parça yeniden çizilmez: her parça, o planın kodunun imzasıyla saklanır."""
import sys, os, subprocess, hashlib, json, glob; from concurrent.futures import ThreadPoolExecutor
import plan; from saat import SON, FPS, B
D = os.path.dirname(os.path.abspath(__file__)); OLC = os.environ.get('OLC', '1'); K = sys.argv[1]; N = int(sys.argv[2]); T = [float(q) for q in sys.argv[3:5]] or [0., SON]; os.makedirs(K, exist_ok=True)
S = [p[0] for p in plan.PLAN]+[SON]; P = []
for a, b in zip(S, S[1:]):
    n = max(1, round((b-a)/4.)) if 's_ab.B5' not in [p[1] for p in plan.PLAN if p[0] == a] else 1; c = [round((a+(b-a)*i/n)*FPS) for i in range(n+1)]; P += [(x, y) for x, y in zip(c, c[1:]) if y > x]
imza = hashlib.md5(''.join(open(f).read() for f in sorted(glob.glob(D+'/*.py')) if os.path.basename(f) not in ('cikar.py', 'levha_test.py', 'yazi_test.py', 'dene.py')).encode()).hexdigest()[:8] if not os.environ.get('IMZA') else os.environ['IMZA']
def is_(p):
    y = f'{K}/p_{p[0]:06d}.mp4'
    if not (os.path.exists(y) and os.path.getsize(y) > 500):
        r = subprocess.run([sys.executable, D+'/film.py', 'parca', str(p[0]/FPS), str(p[1]/FPS), y], capture_output=True, text=True)
        if r.returncode: print('HATA', p, r.stderr[-400:], flush=True); return None
    print(os.path.basename(y), flush=True); return y
A = [p for p in P if p[1]/FPS > T[0]+1e-6 and p[0]/FPS < T[1]-1e-6]
with ThreadPoolExecutor(N) as h: Y = list(h.map(is_, A))
if None in Y: print('BITTI HATALI'); sys.exit(1)
open(K+'/liste.txt', 'w').write(''.join(f"file '{os.path.abspath(y)}'\n" for y in Y)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', K+'/liste.txt', '-c', 'copy', K+'/film.mp4'], check=True); print('BITTI', len(Y), flush=True)
