"""Kurgu. python film.py kare T cikti.jpg | serit T0 T1 N cikti.jpg | parca T0 T1 cikti.mp4"""
import sys, subprocess, importlib; from ortak import *
MOD = {}
def P(ad):
    m, f = ad.split('.')
    if m not in MOD: MOD[m] = importlib.import_module(m)
    return getattr(MOD[m], f)
import plan
GUN = [(0, (.93, .97, 1.)), (60, (1., .98, .93)), (140, (1., .97, .90)), (180, (1., .93, .82)), (228, (1., .90, .74))]
def gun(t):
    """film tek bir gün: sabah serin, akşam ılık"""
    a = [q[0] for q in GUN]; return tuple(float(np.interp(t, a, [q[1][k] for q in GUN])) for k in range(3))
def goster(r, t):
    if 'im' in r: return r['im']
    v = r['v']
    if r.get('kenar_', True): kenar(v, r.get('kay', 0.), r.get('kenar_renk', 0))
    if 'cek' in r: cekil(v, *r['cek'])
    im = isik(v, t, r.get('E', 1.2)*1.06, r.get('renk') or gun(t), r.get('odak'), r.get('bulut', .22), r.get('hale', .15), r.get('ic', .004), r.get('kir', .62), r.get('sus'), r.get('dal', .30))
    if r.get('son'): im = r['son'](im)
    return im
def kare(t):
    t = float(t); i = max(k for k, q in enumerate(plan.PLAN) if q[0] <= t+1e-6); q = plan.PLAN[i]; b = goster(P(q[1])(t), t); g = q[2] if len(q) > 2 else None
    if g and i and t < q[0]+g[1]:
        a = goster(P(plan.PLAN[i-1][1])(t), t); s = (t-q[0])/g[1]
        if g[0] == 'sutun': b = sutunla(a, b, s)
        elif g[0] == 'eri': b = cv2.addWeighted(a, 1-ss(s), b, ss(s), 0)
        elif g[0] == 'par': d = cv2.absdiff(a, a); w = ss(s); b = np.clip(a.astype(f32)*(1-w)+b.astype(f32)*w+70*math.sin(math.pi*s)*np.array([.75, .9, 1.]), 0, 255).astype(np.uint8)
    return b
if __name__ == '__main__':
    A_ = sys.argv
    if A_[1] == 'kare': cv2.imwrite(A_[3], kare(float(A_[2])), [1, 92])
    elif A_[1] == 'serit':
        a, b, n = float(A_[2]), float(A_[3]), int(A_[4]); S_ = [cv2.putText(cv2.resize(kare(t), (640, 360), interpolation=cv2.INTER_AREA).copy(), f'{t:.2f}', (8, 34), 0, .7, (255, 255, 255), 2) for t in np.linspace(a, b, n)]; k = 3; S_ += [np.zeros_like(S_[0])]*(-len(S_) % k); cv2.imwrite(A_[5], np.vstack([np.hstack(S_[i:i+k]) for i in range(0, len(S_), k)]), [1, 88])
    elif A_[1] == 'parca':
        a, b = round(float(A_[2])*FPS), round(float(A_[3])*FPS); y = A_[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{PW}x{PH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast' if OLC < 1 else 'medium', '-crf', '20' if OLC < 1 else '13', '-pix_fmt', 'yuv420p', y+'.tmp.mp4'], stdin=subprocess.PIPE); cv2.setNumThreads(1)
        for i in range(a, b): p.stdin.write(kare(i/FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.replace(y+'.tmp.mp4', y)
