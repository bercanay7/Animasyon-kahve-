"""Kurgu: planlar, geçişler, ortak ışık. python film.py kare T cikti.jpg | serit T0 T1 N cikti.jpg | parca T0 T1 cikti.mp4"""
import sys, subprocess, importlib; from ortak import *
MOD = {}
def P(ad):
    m, f = ad.split('.'); 
    if m not in MOD: MOD[m] = importlib.import_module(m)
    return getattr(MOD[m], f)
import plan
def govde_(t):
    """o andaki plan(lar): geçişte iki kat, maskeyle"""
    i = max(k for k, q in enumerate(plan.PLAN) if q[0] <= t+1e-6); q = plan.PLAN[i]; r = P(q[1])(t); g = q[2] if len(q) > 2 else None
    if g and t < q[0]+g[1] and i > 0: o = P(plan.PLAN[i-1][1])(t); r = plan.gecis(g, (t-q[0])/g[1], o, r, t)
    return r
def kare(t):
    t = float(t); r = govde_(t); L = r['L']; n = nabiz(t); lx, ly = r.get('isik', (0, -.1)); al = r.get('altta', 1.)
    k = Cam(); pb = pul_boyu(t) if r.get('pul', 1) else 0.; pr = r.get('pul_isik', 0.)
    if pb > .001: kenar(k, pb, pr, t); KA = k.diz(); L = ust(KA, L, .35, 0, 0, 14)
    if r.get('ust'): L = ust(r['ust'], L, .3, 6, 8, 8)
    im = isle(L, (lx+.05*n*al, ly-.10*n*al), t, .5*math.sin(t*.31)+r.get('kx', 0), .3*math.sin(t*.23)-.05*n*al, r.get('parlak', 1.)*(1+.42*n*al), r.get('arka', 0.), r.get('goz'), r.get('vin', 1.), r.get('cam', 1.)*(1+.8*n*al))
    if r.get('sis') is not None:
        im0 = im; im = r['sis'](im)
        if pb > .001: ka = np.minimum(1, KA[0][..., 3:]+KA[1][..., 3:]); im = im*(1-ka)+im0*ka
    if r.get('uc'): X, Y = izgara(); d = np.hypot(X-r['uc'][0], Y-r['uc'][1]); im = im+(np.exp(-(d/26)**2)*.9+np.exp(-(d/110)**2)*.30)[..., None]*np.array([.55, .85, 1.], f32)
    if r.get('son_kar', 1.) < 1: im = im*max(0., r['son_kar'])
    c1, c2 = r.get('catlak', (1., plan.catlak2(t))); im = catlak(im, c1 if t > 4.7 else 0., c2, (lx, ly), r.get('catlak_guc', .40 if t > 14.4 else 1.))
    ti = r.get('titre', 0.)+1.1*n*al
    if ti > .15: im = cv2.warpAffine(im, np.array([[1, 0, ti*OLC*math.sin(t*95)*.6], [0, 1, ti*OLC*math.cos(t*81)]], f32), (PW, PH), borderMode=cv2.BORDER_REFLECT)
    return im
def u8(im): return (np.clip(im, 0, 1)*255+.5).astype(np.uint8)
if __name__ == '__main__':
    A_ = sys.argv
    if A_[1] == 'kare': cv2.imwrite(A_[3], u8(kare(float(A_[2]))), [1, 90])
    elif A_[1] == 'serit':                                             # bakmak için karelerden levha
        a, b, n = float(A_[2]), float(A_[3]), int(A_[4]); S_ = [cv2.putText(cv2.resize(u8(kare(t)), (640, 360), interpolation=cv2.INTER_AREA).copy(), f'{t:.2f}', (8, 24), 0, .7, (255, 255, 255), 2) for t in np.linspace(a, b, n)]; k = 3; S_ += [np.zeros_like(S_[0])]*(-len(S_) % k); cv2.imwrite(A_[5], np.vstack([np.hstack(S_[i:i+k]) for i in range(0, len(S_), k)]), [1, 88])
    elif A_[1] == 'parca':
        a, b = round(float(A_[2])*FPS), round(float(A_[3])*FPS); y = A_[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{PW}x{PH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast' if OLC < 1 else 'medium', '-crf', '20' if OLC < 1 else '13', '-pix_fmt', 'yuv420p', y+'.tmp.mp4'], stdin=subprocess.PIPE); cv2.setNumThreads(1)
        for i in range(a, b): p.stdin.write(u8(kare(i/FPS)).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.replace(y+'.tmp.mp4', y)
