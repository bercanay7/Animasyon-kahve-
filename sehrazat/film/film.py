"""Kurgu. python film.py kare T cikti.jpg | serit T0 T1 N cikti.jpg | parca T0 T1 cikti.mp4"""
import sys, subprocess, importlib; from sahne import *
import plan
MOD = {}
def P(ad):
    m, f = ad.split('.')
    if m not in MOD: MOD[m] = importlib.import_module(m)
    return getattr(MOD[m], f)
def _kay(im, dx):
    """başın hızlı dönüşü: yatay kayma ve bulanıklık"""
    return cv2.warpAffine(im, np.float32([[1, 0, dx*PW], [0, 1, 0]]), (PW, PH), borderMode=cv2.BORDER_REPLICATE)
def kare(t):
    t = float(t); i = max(k for k, q in enumerate(plan.PLAN) if q[0] <= t+1e-6); q = plan.PLAN[i]; g = q[2] if len(q) > 2 else None; n = plan.PLAN[i+1] if i+1 < len(plan.PLAN) else None; gn = n[2] if n and len(n) > 2 else None; im = P(q[1])(t)
    if gn and gn[0] == 'goz' and t > n[0]-gn[1]/2: im = goz_kapagi(im, ss((t-n[0]+gn[1]/2)/(gn[1]/2)))        # göz kapanır, açılır
    if gn and gn[0] in ('sag', 'sol') and t > n[0]-gn[1]/2:
        w = (t-n[0]+gn[1]/2)/(gn[1]/2); y = 1 if gn[0] == 'sag' else -1; b = max(1, int(PW*.17*w*w)); im = cv2.blur(_kay(im, -y*w*w*.55), (b, 1))
    if g and t < q[0]+g[1]:
        w = (t-q[0])/g[1]
        if g[0] in ('goz', 'ac'): im = goz_kapagi(im, 1-ss(w*(2 if g[0] == 'goz' else 1)))
        elif g[0] in ('sag', 'sol') and w < .5: v = 1-w*2; y = 1 if g[0] == 'sag' else -1; b = max(1, int(PW*.17*v*v)); im = cv2.blur(_kay(im, y*v*v*.55), (b, 1))
        elif g[0] == 'eri': a = P(plan.PLAN[i-1][1])(t); s = ss(w); im = cv2.addWeighted(a, 1-s, im, s, 0)
    return im
if __name__ == '__main__':
    A_ = sys.argv
    if A_[1] == 'kare': cv2.imwrite(A_[3], kare(float(A_[2])), [1, 92])
    elif A_[1] == 'serit':
        a, b, n = float(A_[2]), float(A_[3]), int(A_[4]); S_ = [cv2.putText(cv2.resize(kare(t), (640, 360), interpolation=cv2.INTER_AREA).copy(), f'{t:.2f}', (8, 34), 0, .7, (255, 255, 255), 2) for t in np.linspace(a, b, n)]; k = 3; S_ += [np.zeros_like(S_[0])]*(-len(S_) % k); cv2.imwrite(A_[5], np.vstack([np.hstack(S_[i:i+k]) for i in range(0, len(S_), k)]), [1, 88])
    elif A_[1] == 'parca':
        cv2.setNumThreads(1); a, b = round(float(A_[2])*FPS), round(float(A_[3])*FPS); y = A_[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{PW}x{PH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast' if OLC < 1 else 'medium', '-crf', '20' if OLC < 1 else '15', '-pix_fmt', 'yuv420p', '-g', str(FPS), '-threads', '1', y+'.tmp.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(kare(i/FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.replace(y+'.tmp.mp4', y)
