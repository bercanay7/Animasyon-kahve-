"""python dene.py HARF [adım]: sahneyi 72p'de baştan sona çalıştırır, hata veren anları yazar"""
import os, sys; os.environ['BOY'] = '72'; F = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, F); os.chdir(F)
import zaman as Z, film
for h in sys.argv[1]:
    a, b = next((a, b) for q, a, b in film.sinirlar() if q == h); a, b = Z.video(a+1e-6), min(Z.video(b), Z.VDUR); v = a+.02; n = 0; H = []
    while v < b:
        try: film.kare(v); n += 1
        except Exception as x: H.append((round(v, 2), repr(x)[:100]))
        v += float(sys.argv[2]) if len(sys.argv) > 2 else .2
    print(h, f'video {a:.2f}-{b:.2f}', n, 'kare,', len(H), 'hata', H[:4])
