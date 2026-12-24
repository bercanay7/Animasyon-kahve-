"""Bütün film. python film.py AD.jpg t.. -> kareler; python film.py film A B -> VERI/parca/p_KARE.mp4; python film.py liste"""
import sys, subprocess; from sahne import *; import bol1 as B1
try: import bol2 as B2
except ImportError: B2 = None
try: import bol3 as B3
except ImportError: B3 = None
P = []                                                                               # (başlangıç, işlev, geçiş): geçiş 'kes' | 'oru' (satır satır yeniden dokunur)
def ekle(t, f, g='kes', d=.5): P.append((t, f, g, d))
ekle(0., B1.A1); ekle(A('A02')-.12, B1.A2); ekle(A('A03')-.28, B1.A3); ekle(A('A04')-.10, B1.A4); ekle(A('A05')-.12, B1.A5); ekle(A('A06')-.10, B1.A6)
for B in (B1, B2, B3):
    if B and hasattr(B, 'PLAN'): [ekle(*p) for p in B.PLAN]
P.sort(key=lambda p: p[0]); SON = SURE
def _tek(i, t): b = P[i+1][0] if i+1 < len(P) else SON; return P[i][1](t, P[i][0], b)
def kare(t):
    i = max(j for j, p in enumerate(P) if p[0] <= t+1e-6); F = _tek(i, t); g, d = P[i][2:]; a = P[i][0]
    if g == 'oru' and i and t < a+d:                                                    # mekik: alttan üste yeni resim dokunur, ucu bir sağa bir sola gider
        E = _tek(i-1, t); K = kumas(1); n = K.satir.max()+1; u = (t-a)/d; w = 10; b = (n-K.satir)//w; f = np.clip(u*(n/w+1)-b, 0, 1); x = np.where(b % 2 == 0, K.ix, 1920-K.ix); m = (f*1960 > x); F = np.where(m[..., None], F, E); uc = np.abs(f*1960-x) < 16; F = np.where((uc & (f > 0) & (f < 1))[..., None], np.array(KETEN, f32)*K.golge[..., None], F)
    if g == 'kara' and t < a+d: F = F*ss(sg(t, a, a+d))
    return F
if __name__ == '__main__':
    if sys.argv[1] == 'liste': [print(round(p[0], 2), p[1].__name__, p[2]) for p in P]
    elif sys.argv[1] == 'film':
        a, b = float(sys.argv[2]), min(SON, float(sys.argv[3])); ol = float(sys.argv[4]) if len(sys.argv) > 4 else 1.; f0, f1 = round(a*FPS), round(b*FPS); os.makedirs(V+'/parca', exist_ok=True); y = f'{V}/parca/p_{f0:06d}.mp4'; cv2.setNumThreads(1); sz = (round(1920*ol/2)*2, round(1080*ol/2)*2)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{sz[0]}x{sz[1]}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17' if ol == 1 else '23', '-pix_fmt', 'yuv420p', y+'.tmp.mp4'], stdin=subprocess.PIPE)
        for i in range(f0, f1): F = (np.clip(kare(i/FPS), 0, 1)*255).astype(np.uint8); p.stdin.write((F if ol == 1 else cv2.resize(F, sz, interpolation=cv2.INTER_AREA)).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.replace(y+'.tmp.mp4', y); print(y)
    else:
        L = [(np.clip(kare(float(q)), 0, 1)*255).astype(np.uint8) for q in sys.argv[2:]]; n = 3 if len(L) > 4 else 2; w = 640 if n == 3 else 960; L = [cv2.resize(q, (w, w*9//16), interpolation=cv2.INTER_AREA) for q in L]; [cv2.putText(q, sys.argv[2+i], (8, 22), 0, .6, (255, 255, 255), 2) for i, q in enumerate(L)]; L += [np.zeros_like(L[0])]*(-len(L) % n); cv2.imwrite(V+'/film/'+sys.argv[1], np.vstack([np.hstack(L[i:i+n]) for i in range(0, len(L), n)]), [1, 88])
