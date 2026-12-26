"""python film.py kare T cikti.jpg | serit T0 T1 N cikti.jpg | parca T0 T1 cikti.mp4 | tum KLASOR ISCI [T0 T1]"""
import sys, subprocess, importlib, glob
import plan
import os
for m in os.environ.get("BOLUM", "s_ab,s_c,s_d,s_ef,s_g,s_h,s_i,s_j,s_kl,s_mn,s_op").split(","):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m+'.py')): importlib.import_module(m)
from plan import *
hazirla(); KF = int(os.environ.get('KFPS', FPS))          # kaba sürümde 15 yeter
def serit_(T_, y, k=4, w=480):
    S_ = [cv2.putText(cv2.resize(kare_t(t), (w, w*9//16), interpolation=cv2.INTER_AREA).copy(), f'{t:.1f}', (8, 26), 0, .62, (255, 255, 255), 2) for t in T_]; S_ += [np.zeros_like(S_[0])]*(-len(S_) % k); cv2.imwrite(y, np.vstack([np.hstack(S_[i:i+k]) for i in range(0, len(S_), k)]), [1, 90])
def parca(a, c, y):
    cv2.setNumThreads(1); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{PW}x{PH}', '-r', str(KF), '-i', '-', '-c:v', 'libx264', '-preset', 'medium' if OLC >= 1 else 'veryfast', '-crf', '15' if OLC >= 1 else '20', '-threads', '2', '-pix_fmt', 'yuv420p', y+'.tmp.mp4'], stdin=subprocess.PIPE)
    for i in range(a, c): p.stdin.write(kare_t(i/KF).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(y+'.tmp.mp4', y); print(os.path.basename(y), flush=True)
def _s(a): serit_(*a)
if __name__ == '__main__':
    A_ = sys.argv
    if A_[1] == 'kare': cv2.imwrite(A_[3], kare_t(float(A_[2])), [1, 92])
    elif A_[1] == 'sec':     # sec t1,t2,.. out.jpg: seçilmiş anlar
        from multiprocessing import Pool
        T_ = [float(q) for q in A_[2].split(',')]
        with Pool(4) as p: K = p.map(kare_t, T_, chunksize=1)
        S_ = [cv2.putText(cv2.resize(k, (640, 360), interpolation=cv2.INTER_AREA).copy(), f'{t:.1f}', (8, 26), 0, .62, (255, 255, 255), 2) for k, t in zip(K, T_)]; S_ += [np.zeros_like(S_[0])]*(-len(S_) % 3); cv2.imwrite(A_[3], np.vstack([np.hstack(S_[i:i+3]) for i in range(0, len(S_), 3)]), [1, 90])
    elif A_[1] == 'serit':
        from multiprocessing import Pool
        a, c, n = float(A_[2]), float(A_[3]), int(A_[4]); T_ = np.linspace(a, c, n)
        with Pool(4) as p: K = p.map(kare_t, T_, chunksize=max(1, n//8))
        w = 480; S_ = [cv2.putText(cv2.resize(k, (w, 270), interpolation=cv2.INTER_AREA).copy(), f'{t:.1f}', (8, 26), 0, .62, (255, 255, 255), 2) for k, t in zip(K, T_)]; S_ += [np.zeros_like(S_[0])]*(-n % 4); cv2.imwrite(A_[5], np.vstack([np.hstack(S_[i:i+4]) for i in range(0, len(S_), 4)]), [1, 90])
    elif A_[1] == 'parca': parca(round(float(A_[2])*KF), round(float(A_[3])*KF), A_[4])
    else:
        from multiprocessing import Pool
        k, n = A_[2], int(A_[3]); a, c = (float(A_[4]), float(A_[5])) if len(A_) > 5 else (0, saat.SON); os.makedirs(k, exist_ok=True); FPS = KF; g = 10*FPS; J = [(x, min(int(saat.SON*FPS), x+g), f'{k}/p{x:06d}.mp4') for x in range(int(a*FPS)//g*g, int(c*FPS), g)]; J = [j for j in J if not os.path.exists(j[2])]
        with Pool(n, maxtasksperchild=3) as p: p.starmap(parca, J, chunksize=1)
        print('BITTI')
