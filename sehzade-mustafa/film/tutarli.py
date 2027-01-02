"""Çizim sürerken kod değiştiyse: biten hangi dilim eski kodla çıktı? Her dilimden iki kareyi şimdiki kodla yeniden çizip dilimdekiyle karşılaştırır.
python tutarli.py film CIKTI.mp4 [dilim_no …]   (N=işlem sayısı). Çıkan dilimlerin .tamam işareti silinir, cek.py yeniden koşulur."""
import sys, os, subprocess, importlib, multiprocessing
os.environ['NUMBA_NUM_THREADS'] = '1'
from concurrent.futures import ProcessPoolExecutor
def bak(g):
    m_, no, yol, a, b, fps = g; import numpy as np, cv2; cv2.setNumThreads(1); m = importlib.import_module(m_); en = (0, 0., 0, 0)
    for u in (.27, .77):
        k = a+int((b-a)*u); f = np.ascontiguousarray(m.kare(k/fps, 1.)[..., :3]); h, w = f.shape[:2]
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', yol, '-vf', f'select=eq(n\\,{k-a})', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
        q = cv2.GaussianBlur(np.abs(f.astype('f4')-np.frombuffer(r, 'u1').reshape(h, w, 3).astype('f4')).mean(2), (0, 0), 3); y, x = np.unravel_index(int(q.argmax()), q.shape); en = max(en, (int((q > 14).sum()), round(float(q.max()), 1), int(x), int(y)))
    return no, a/fps, en
if __name__ == '__main__':
    m_, cik = sys.argv[1:3]; fps = 60; D = os.path.abspath(cik)+'_d'; Y = sorted(f for f in os.listdir(D) if f.endswith('.mp4')); sec = {int(q) for q in sys.argv[3:]}; kotu = []
    J = [(m_, i, f'{D}/{f}', *map(int, f[:-4].split('_')), fps) for i, f in enumerate(Y) if os.path.exists(f'{D}/{f}.tamam') and (not sec or i in sec)]
    with ProcessPoolExecutor(int(os.environ.get('N', '4')), mp_context=multiprocessing.get_context('spawn')) as p:
        for no, t, e in p.map(bak, J):
            if e[0] > 20: print(f'dilim {no} ({t:.1f} sn): {e[0]} piksel farklı, en çok {e[1]} @ {e[2]},{e[3]}', flush=True); kotu.append(no)
    print(len(J), 'dilim bakıldı; eski kalan:', ' '.join(map(str, kotu)) or 'yok')
