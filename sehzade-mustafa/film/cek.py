"""Video çizer: python cek.py MODUL cikti.mp4 [--s 1] [--fps 30] [--a 0] [--b son] [--q 14]. Dört işlem, her biri kendi dilimini yazar; dilimler birleştirilir."""
import sys, os, importlib, subprocess, time, multiprocessing
os.environ['NUMBA_NUM_THREADS'] = '1'                                    # numba yüklenmeden önce; sonradan değişirse derleme durur
from concurrent.futures import ProcessPoolExecutor
def dilim(a):
    m_, yol, i0, i1, fps, S, q = a; import cv2; cv2.setNumThreads(1); m = importlib.import_module(m_); w, h = int(1920*S)//2*2, int(1080*S)//2*2
    if os.path.exists(yol) and os.path.exists(yol+'.tamam'): return yol
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(q), '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', yol], stdin=subprocess.PIPE)
    for i in range(i0, i1): im = m.kare(i/fps, S); p.stdin.write(im[:h, :w].tobytes())
    p.stdin.close(); assert p.wait() == 0; open(yol+'.tamam', 'w').close(); return yol
if __name__ == '__main__':
    A = sys.argv[1:]; O = {'--s': 1., '--fps': 30., '--a': 0., '--b': None, '--q': 14., '--n': 4.}
    for k in list(O):
        if k in A: i = A.index(k); O[k] = float(A[i+1]); del A[i:i+2]
    m = importlib.import_module(A[0]); b = O['--b'] or m.SON['t']; fps = int(O['--fps']); i0, i1 = int(O['--a']*fps), int(b*fps); D = A[1]+'_d'; os.makedirs(D, exist_ok=True); n = max(4, (i1-i0)//(fps*4)); K = [i0+(i1-i0)*j//n for j in range(n+1)]; t0 = time.time()
    with ProcessPoolExecutor(int(O['--n']), mp_context=multiprocessing.get_context('spawn'), max_tasks_per_child=2) as p: Y = list(p.map(dilim, [(A[0], f'{D}/{K[j]:06d}_{K[j+1]:06d}.mp4', K[j], K[j+1], fps, O['--s'], int(O['--q'])) for j in range(n)]))
    open(D+'/l.txt', 'w').write(''.join(f"file '{os.path.abspath(y)}'\n" for y in Y)); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', D+'/l.txt', '-c', 'copy', A[1]], check=True); print(A[1], i1-i0, 'kare', round(time.time()-t0), 'sn', flush=True)
