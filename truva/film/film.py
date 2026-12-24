"""Filmi kurar. Sahne dosyası: s_X.py içinde  ARALIK=('A01-1.0','B03$+.5') ya da (t0,t1) hikâye zamanı;  kare(t, don) -> uint8 BGR kare.
t: hikâye zamanı (durmalar sayılmaz); don: None ya da 0..1 (görüntü donmuşken; her şey t anında kalır, yalnız filmin bilerek oynattığı oynar).
  python film.py kareler A 12.5 14 15.2 [-o cikti.jpg]     seçilen video anlarını yan yana yazar (BOY=540 hızlı)
  python film.py serit A t0 t1 n                           aralıktan n kare (hareket denetimi)
  python film.py parca t0 t1 cikti.mp4                     video zamanı aralığını render eder (BOY, FPS ortamdan)"""
import sys, os, importlib, subprocess, numpy as np, cv2
import zaman as Z
from motor import H, W
FPS = int(os.environ.get('FPS', 30)); SIRA = 'ABCDEFGHIJKLMN'
class _Bos:                                            # TASLAK=1: henüz yazılmamış sahnenin yerine koyu kare
    def __init__(s, h): s.h = h
    def kare(s, t, don=None): k = np.full((H, W, 3), 18, np.uint8); cv2.putText(k, f'{s.h} {t:.1f}', (W//2-60, H//2), 0, 1.2, (90, 140, 190), 2, cv2.LINE_AA); return k
def modul(h):
    try: return importlib.import_module('s_'+h)
    except ImportError:
        if os.environ.get('TASLAK'): return _Bos(h)
        raise
def sinirlar():
    """[(harf, t0, t1)] hikâye zamanında; her sahne bir sonrakinin başına kadar sürer"""
    B = Z.Z.get('SAHNE') or {}; K = [h for h in SIRA if h in B]; return [(h, B[h], B[K[i+1]] if i+1 < len(K) else Z.DUR+1e9) for i, h in enumerate(K)]
EK_RENK = {'C': (.896, .893, .893), 'G': (.987, 1.018, 1.025)}   # sahne ekinde önceki sahnenin son rengi / yenisinin ilk rengi (BGR); .3 sn'de 1'e döner
EK_ERIT = {'F': .17, 'H': .17, 'I': .17}                                   # iki yanı aynı kadraj olan ek: önceki sahnenin son karesi bu sürede erir (saçın ışığı tek karede değişmesin)
_son = {}
def kare(v):
    t, don = Z.hikaye(v)
    for h, a, b in sinirlar():
        if a-1e-9 <= t < b:
            k = modul(h).kare(t, don)
            if h in EK_RENK and t-a < .3: u = 1-(t-a)/.3; u = u*u*(3-2*u); k = np.clip(k*(1+(np.float32(EK_RENK[h])-1)*u)+.5, 0, 255).astype(np.uint8)
            if h in EK_ERIT and t-a < EK_ERIT[h] and don is None:
                if h not in _son: _son[h] = modul(SIRA[SIRA.index(h)-1]).kare(a-1e-4, None).astype(np.float32)
                u = (t-a)/EK_ERIT[h]; u = u*u*(3-2*u); k = np.clip(k*u+_son[h]*(1-u)+.5, 0, 255).astype(np.uint8)
            return k
    raise SystemExit(f'{v:.2f}: sahne yok')
def yaz(L, o, n=3, w=640):
    T = []
    for v, k in L: q = cv2.resize(k, (w, w*9//16), interpolation=cv2.INTER_AREA); cv2.putText(q, f'{v:.2f}', (8, 22), 0, .6, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(q, f'{v:.2f}', (8, 22), 0, .6, (0, 255, 255), 1, cv2.LINE_AA); T.append(q)
    while len(T) % n: T.append(np.zeros_like(T[0]))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 88]); print(o)
if __name__ == '__main__':
    k = sys.argv[1]; o = sys.argv[sys.argv.index('-o')+1] if '-o' in sys.argv else '/tmp/claude-0/s/168265060195/scratchpad/truva/film.jpg'; A = [q for i, q in enumerate(sys.argv[2:], 2) if q != '-o' and sys.argv[i-1] != '-o']
    if k == 'kareler': yaz([(float(v), kare(float(v))) for v in A if v.replace('.', '').isdigit()], o)
    elif k == 'serit': a, b, n = float(A[-3]), float(A[-2]), int(A[-1]); yaz([(v, kare(v)) for v in np.linspace(a, b, n)], o, 4, 480)
    elif k == 'parca':
        a, b = round(float(A[0])*FPS), round(float(A[1])*FPS); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', A[2]], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(kare(i/FPS).tobytes())
        p.stdin.close(); p.wait(); print(A[2], b-a, 'kare')
