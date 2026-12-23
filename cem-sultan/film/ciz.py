"""Bütün filmi plan plan çizer; biten parça atlanır. python ciz.py KLASOR [süreç]  ·  python ciz.py SIL KLASOR plan1,plan2  ·  python ciz.py BIRLESTIR KLASOR cikti.mp4"""
import sys, os, subprocess, glob
if sys.argv[1] == 'SIL':
    for p in sys.argv[3].split(','): [os.remove(f) for f in glob.glob(f'{sys.argv[2]}/*_{p}_*.mp4')]
    sys.exit()
if sys.argv[1] == 'BIRLESTIR':
    f = sorted(q for q in glob.glob(sys.argv[2]+'/*.mp4') if not q.endswith('_y.mp4')); s = 0
    for q in f: a, b = map(int, (os.path.basename(q)[:5], q[-9:-4])); assert a == s, (q, s); s = b
    open(sys.argv[2]+'/l.txt', 'w').writelines(f"file '{q}'\n" for q in f); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', sys.argv[2]+'/l.txt', '-c', 'copy', sys.argv[3]], check=True); print(len(f), 'parça', s, 'kare', s/30); sys.exit()
import multiprocessing as mp, math, time
D = sys.argv[1]; os.makedirs(D, exist_ok=True); FPS = 30; SONK = round(653.39*FPS)
def is_(g):
    from film import kare, W, H
    y, i0, i1 = g; z = y[:-4]+'_y.mp4'; o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-video_track_timescale', '15360', z], stdin=subprocess.PIPE)
    for i in range(i0, i1):
        try: o.stdin.write(kare(i/FPS).tobytes())
        except Exception as e: o.kill(); import traceback; return f'HATA {i/FPS:.2f} {y} '+' | '.join(x.strip() for x in traceback.format_exc().splitlines()[-4:])
    o.stdin.close(); o.wait(); os.rename(z, y); return y
if __name__ == '__main__':
    from film import PL
    T, i = [], 0
    for a, b, f in PL:
        j = min(SONK, math.ceil(b*FPS-1e-6)); n = max(1, round((j-i)/90)); K = [i+(j-i)*k//n for k in range(n+1)]
        for k, (p, q) in enumerate(zip(K, K[1:])): y = f'{D}/{p:05d}_{f.__name__}_{q:05d}.mp4'; q > p and not os.path.exists(y) and T.append((y, p, q))
        i = j
    t0 = time.time(); print(len(T), 'parça kaldı', flush=True)
    with mp.get_context('fork').Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as h:
        for n, y in enumerate(h.imap_unordered(is_, T)): print(n+1, len(T), round(time.time()-t0), y[-300:] if 'HATA' in y else os.path.basename(y), flush=True)
    print('BITTI')
