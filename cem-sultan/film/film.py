"""Bütün film. python film.py KARE klasor t1,t2,… | VIDEO cikti.mp4 t0 t1 [fps] | ORTA klasor [t0 t1] (her planın birkaç anı)"""
import sys; from parca import *; import importlib
for m in ('bc', 'de', 'fgh'):
    try: importlib.import_module(m)
    except ModuleNotFoundError as e: print('yok', e, file=sys.stderr)
BOL = [(C(k)-e, h) for k, e, h in (('C01', .45, 'C'), ('D01', .5, 'D'), ('E01', .6, 'E'), ('F01', .7, 'F'), ('G01', .7, 'G'), ('H01', .8, 'H'))]
def kare(t):
    f = None
    for a, b, g in PL:
        if a <= t < b: f = g; break
    if f is None: return np.zeros((H, W, 3), np.uint8)
    F = f(t); h = 'B'
    for a, k in BOL: h = k if t >= a else h
    if h not in 'BH' and not getattr(f, 'tonsuz', False): F = F*np.array(TON[h][::-1], f32)
    return cv2.convertScaleAbs(np.clip(F, 0, 1), alpha=255)
if __name__ == '__main__':
    k = sys.argv[1]
    if k in ('KARE', 'ORTA'):
        os.makedirs(sys.argv[2], exist_ok=True)
        if k == 'KARE': Z = list(map(float, sys.argv[3].split(',')))
        else:
            t0, t1 = map(float, sys.argv[3:5]); Z = []
            for a, b, f in PL:
                if a >= t0-.01 and a < t1: n = max(2, int(round((b-a)/1.6))); Z += [a+(b-a)*(i+.6)/n for i in range(n)]
        for t in Z:
            try: cv2.imwrite(f'{sys.argv[2]}/{int(round(t*100)):05d}.jpg', kare(t), [1, 88])
            except Exception as e: import traceback; print('HATA', round(t, 2), e, traceback.format_exc().splitlines()[-3:])
    elif k == 'VIDEO':
        t0, t1 = float(sys.argv[3]), float(sys.argv[4]); f = int(sys.argv[5]) if len(sys.argv) > 5 else 30; o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(f), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(round(t0*f), round(t1*f)): o.stdin.write(kare(i/f).tobytes())
        o.stdin.close(); o.wait()
    elif k == 'PLAN':
        s = 0
        for a, b, g in PL: print(f'{a:7.2f} {b:7.2f} {b-a:5.2f} {g.__name__}', 'BOŞLUK' if abs(a-s) > .02 else ''); s = b
