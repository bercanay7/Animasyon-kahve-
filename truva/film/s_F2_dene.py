"""F2 deneme çağırıcısı (hikâye zamanı): python s_F2_dene.py kareler t1 t2.. | serit t0 t1 n | parca t0 t1 cikti.mp4 | hiz t1 t2 ;  -o cikti -n sütun -w en -d don"""
import sys, os, time, subprocess, numpy as np, cv2
import s_F2 as F2
from motor import H, W
from zaman import A
O_ = '/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_F2/'
def oku(v):
    try: return float(v)
    except ValueError: r, s = (v.rsplit('+', 1)+['0'])[:2] if '+' in v else (v, '0'); return A(r)+float(s)
if __name__ == '__main__':
    a = sys.argv[1:]; op = {}
    for k in ('-o', '-n', '-w', '-d'):
        if k in a: i = a.index(k); op[k] = a[i+1]; del a[i:i+2]
    k, a = a[0], a[1:]; don = float(op['-d']) if '-d' in op else None
    if k in ('kareler', 'serit'):
        T = [oku(v) for v in a] if k == 'kareler' else list(np.linspace(oku(a[0]), oku(a[1]), int(a[2]))); n = int(op.get('-n', 3 if k == 'kareler' else 4)); w = int(op.get('-w', 640 if k == 'kareler' else 480)); L = []
        for t in T: q = F2.kare(t, don); q = cv2.resize(q, (w, w*9//16), interpolation=cv2.INTER_AREA) if w != W else q; cv2.putText(q, f'{t:.2f}', (8, 22), 0, .6, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(q, f'{t:.2f}', (8, 22), 0, .6, (0, 255, 255), 1, cv2.LINE_AA); L.append(q)
        while len(L) % n and len(L) > 1: L.append(np.zeros_like(L[0]))
        n = min(n, len(L)); cv2.imwrite(op.get('-o', O_+'d.jpg'), np.vstack([np.hstack(L[i:i+n]) for i in range(0, len(L), n)]), [1, 88])
    elif k == 'hiz':
        F2.kare(oku(a[0]), don)
        for v in a: t0 = time.process_time(); F2.kare(oku(v), don); print(v, round(time.process_time()-t0, 2), 'sn')
    elif k == 'parca':
        fps = int(os.environ.get('FPS', 30)); i0, i1 = round(oku(a[0])*fps), round(oku(a[1])*fps); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-threads', '1', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', a[2]], stdin=subprocess.PIPE)
        for i in range(i0, i1): p.stdin.write(F2.kare(i/fps, don).tobytes())
        p.stdin.close(); p.wait(); print(a[2], i1-i0, 'kare')
