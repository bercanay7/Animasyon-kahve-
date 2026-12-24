"""Okunmayan (hareketten bulanmış) kareleri bulur: python camur.py VIDEO [--kaydir SN] [--esik .22]
Her karenin keskinliği (Laplace) çevresindeki 2 saniyenin üst çeyreğiyle karşılaştırılır; esiğin altındaki ardışık kareler bir 'çamur' anıdır.
Çıktı: an sayısı, toplam süre, en uzun on an. Siyah ve donmuş kareler sayılmaz."""
import sys, cv2, numpy as np
V = sys.argv[1]; K = float(sys.argv[sys.argv.index('--kaydir')+1]) if '--kaydir' in sys.argv else 0.; E = float(sys.argv[sys.argv.index('--esik')+1]) if '--esik' in sys.argv else .22
c = cv2.VideoCapture(V); F = c.get(cv2.CAP_PROP_FPS) or 30; L = []; Y = []
while True:
    ok, k = c.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(k, (480, 270), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32); L.append(float(cv2.Laplacian(g, cv2.CV_32F).var())); Y.append(float(g.mean()))
L, Y = np.array(L), np.array(Y); n = len(L); w = int(F); C = np.array([(L[i] < E*np.percentile(L[max(0, i-w):i+w+1], 75)) and Y[i] > 14 for i in range(n)]); A = []; i = 0
while i < n:
    if C[i]:
        j = i
        while j+1 < n and C[j+1]: j += 1
        A.append((i, j-i+1)); i = j+1
    else: i += 1
dk = lambda f: f'{int((f/F+K)//60)}:{(f/F+K)%60:05.2f}'; T = sum(q for _, q in A); print(f'{len(A)} an, {T/F:.1f} sn (%{100*T/max(1, n):.1f}); 5 kareden uzun: {sum(q > 5 for _, q in A)}')
for a, q in sorted(A, key=lambda q: -q[1])[:10]: print(f'  {dk(a)}  {q} kare')
