"""Küçük düzeltmeden sonra yalnız etkilenen dilimler çizilsin: python dilim_tasi.py HARF a-b [a-b ..]   (video sn; bu aralıklara değmeyen eski dilimler yeni özete bağlanır; BOY=1080)
Yalnız aralık dışındaki karelerin değişmediğini BİLİYORSAN kullan (parça görselleri özete girmez, onlar değiştiyse aralığa yaz)."""
import sys, os, glob, re; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import render as R
from motor import VERI
K = f"{VERI}/rnd_{os.environ.get('BOY', 1080)}_30"; h = sys.argv[1]; A = [tuple(map(float, q.split('-'))) for q in sys.argv[2:]]; yeni = R.ozet(h); D = {}; n = 0
for f in sorted(glob.glob(f'{K}/{h}_*_*_*.mp4'), key=os.path.getmtime):
    m = re.match(r'.*/\w_(\d+)_(\d+)_(\w+)\.mp4$', f)
    if m and '.gecici' not in f: D[(int(m[1]), int(m[2]))] = (f, m[3])
for (a, b), (f, o) in sorted(D.items()):
    if o == yeni: continue
    if any(a/30 < q and b/30 > p for p, q in A): print('çizilecek', h, f'{a/30:.2f}-{b/30:.2f}'); continue
    y = f'{K}/{h}_{a:06d}_{b:06d}_{yeni}.mp4'
    if not os.path.exists(y): os.link(f, y); n += 1
print(h, yeni, 'bağlanan', n)
