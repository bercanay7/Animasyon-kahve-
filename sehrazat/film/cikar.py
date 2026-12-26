"""Bütün filmi plan plan çizer. OLC=.5 FPS=15 python cikar.py KLASOR ISCI [T0 T1]  -> KLASOR/p_XXXXXX_imza.mp4, KLASOR/film.mp4
Değişmeyen parça yeniden çizilmez: her parça, o planın kodunun imzasıyla saklanır."""
import sys, os, subprocess, hashlib, glob, re; from concurrent.futures import ThreadPoolExecutor
import plan; from saat import SON, FPS, SEH
D = os.path.dirname(os.path.abspath(__file__)); OLC = os.environ.get('OLC', '1'); K = sys.argv[1]; N = int(sys.argv[2]); T = [float(q) for q in sys.argv[3:5]] or [0., SON]; os.makedirs(K, exist_ok=True)
S = [p[0] for p in plan.PLAN]+[SON]; P = []
for a, b in zip(S, S[1:]):
    n = max(1, round((b-a)/4.)) ; c = [round((a+(b-a)*i/n)*FPS) for i in range(n+1)]; P += [(x, y) for x, y in zip(c, c[1:]) if y > x]
oku = lambda f: open(f'{D}/{f}').read(); SAHNE = sorted(os.path.basename(f) for f in glob.glob(D+'/s_*.py')); ORTAK = ''.join(oku(f) for f in ('isik.py', 'kisi.py', 'masal.py', 'esya.py', 'sehir.py', 'saat.py', 'sahne.py', 'donus.py', 'film.py', 'plan.py'))+open(SEH+'/veri/zaman.json').read()+OLC+str(FPS)
def imza(t):
    """ortak dosyalar, saat, ölçek ve o parçanın sahne dosyaları (erimede önceki sahne de çizilir)"""
    i = max(k for k, q in enumerate(plan.PLAN) if q[0] <= t+1e-6); m = {plan.PLAN[k][1].split('.')[0]+'.py' for k in (i, max(0, i-1))}; m |= {f for f in SAHNE for g in set(m) if re.search(r'import '+f[:-3]+r'\b', oku(g))}
    return hashlib.md5((ORTAK+''.join(oku(f) for f in sorted(m))).encode()).hexdigest()[:8]
def is_(p):
    y = f'{K}/p_{p[0]:06d}_{imza((p[0]+.5)/FPS)}.mp4'
    if not (os.path.exists(y) and os.path.getsize(y) > 500):
        r = subprocess.run([sys.executable, D+'/film.py', 'parca', str(p[0]/FPS), str(p[1]/FPS), y], capture_output=True, text=True)
        if 'invalid value' in r.stderr: print('UYARI NaN', p, flush=True)                 # kara kare habercisi
        if r.returncode: print('HATA', p, r.stderr[-400:], flush=True); return None
    print(os.path.basename(y), flush=True); return y
A = [p for p in P if p[1]/FPS > T[0]+1e-6 and p[0]/FPS < T[1]-1e-6]
with ThreadPoolExecutor(N) as h: Y = list(h.map(is_, A))
if None in Y: print('BITTI HATALI'); sys.exit(1)
open(K+'/liste.txt', 'w').write(''.join(f"file '{os.path.abspath(y)}'\n" for y in Y)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', K+'/liste.txt', '-c', 'copy', K+'/film.mp4'], check=True); print('BITTI', len(Y), flush=True)
