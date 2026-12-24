"""Filmin bütününü koşut çizer: python render.py CIKTI.mp4 [--ses ses.wav] [--a t0 --b t1] [--is 4] [--sahne A,B]   (BOY, FPS ortamdan; varsayılan 1080, 30)
Dilimler VERI/rnd_BOY_FPS/ altında kalır; aynı komut yeniden çalışınca yalnız eksik ya da değişen sahnelerin dilimleri çizilir (dilim adı sahne dosyasının ve zamanların özetini taşır).
Donmuş kareler bir kez çizilir. Sonda birleştirir: H.264 high, CRF 15, yuv420p, bt709; ses verilirse AAC 384k 48 kHz."""
import sys, os, subprocess, hashlib, time, argparse, json, glob
import multiprocessing as mp
Y = os.path.dirname(os.path.abspath(__file__))
def ozet(harf):
    """sahne dosyası + kullandığı ortak dosyalar + zaman.json değişince dilim yenilenir"""
    h = hashlib.md5(); L = [f'{Y}/s_{harf}.py', f'{Y}/motor.py', f'{Y}/oyun.py', f'{Y}/zaman.py', f'{Y}/../zaman.json']
    for p in L+sorted(ek_dosya(harf)): h.update(open(p, 'rb').read() if os.path.exists(p) else b'-')
    return h.hexdigest()[:8]
def ek_dosya(harf, gor=None):                         # sahnenin içe aldığı bizim modüller (özyineli)
    import re; gor = gor if gor is not None else set(); K = [f'{Y}/s_{harf}.py']
    while K:
        p = K.pop()
        if not os.path.exists(p): continue
        for m in re.findall(r'(?:from|import)\s+([\w, ]+)', open(p).read()):
            for a in re.split(r'[,\s]+', m):
                q = f'{Y}/{a}.py'
                if a and os.path.exists(q) and q not in gor and a not in ('motor', 'oyun', 'zaman', 'film'): gor.add(q); K.append(q)
    return gor
def isci(a):
    i0, i1, cik, fps = a
    if os.path.exists(cik): return cik, 0, 0
    import cv2, numpy as np; cv2.setNumThreads(1); import film, zaman as Z; from motor import H, W; t0 = time.time(); g = cik+'.gecici.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv444p', '-threads', '1', g], stdin=subprocess.PIPE); son = (None, None)
    for i in range(i0, i1):
        t, don = Z.hikaye(i/fps); k = (round(t, 6), None if don is None else round(don, 3) if abs(don-.55) < .1 else 0)
        if don is None or son[0] != k:
            try: son = (k, film.kare(i/fps))
            except Exception as e:                   # taslakta (HATA_GEC=1) bir karenin hatası bütün çizimi durdurmasın; asıl çizimde dursun
                if not os.environ.get('HATA_GEC'): raise
                import traceback; print(f'HATA kare {i} ({i/fps:.2f} sn): {type(e).__name__} {str(e)[:140]} | {traceback.format_exc().strip().splitlines()[-3].strip()[:160]}', flush=True); son = (k, son[1] if son[1] is not None else np.zeros((H, W, 3), np.uint8))                     # donmada kare aynıdır (yalnız genç adamın göz kırpması don .45-.65 arasında çizilir)
        p.stdin.write(son[1].tobytes())
    p.stdin.close(); p.wait(); os.replace(g, cik); return cik, i1-i0, time.time()-t0
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == '--dilim-isci':
    sys.path.insert(0, Y); isci((int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5])))
elif __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cikti'); ap.add_argument('--ses'); ap.add_argument('--a', type=float, default=0.); ap.add_argument('--b', type=float); ap.add_argument('--is', dest='isc', type=int, default=4); ap.add_argument('--dilim', type=float, default=4.); ap.add_argument('--crf', default='15'); ap.add_argument('--birlestirme', action='store_true', help='yalnız dilimleri çiz, birleştirme'); q = ap.parse_args()
    sys.path.insert(0, Y); import zaman as Z; from motor import H, W, VERI; import film
    fps = film.FPS; b = min(q.b or Z.VDUR, Z.VDUR); K = f'{VERI}/rnd_{H}_{fps}'; os.makedirs(K, exist_ok=True); n0, n1 = round(q.a*fps), round(b*fps); d = int(q.dilim*fps); IS = []; O = {}
    def harf(v): t, _ = Z.hikaye(v); return next(h for h, a, c in film.sinirlar() if a-1e-9 <= t < c)
    i = n0
    while i < n1:                                      # dilimler sahne sınırında biter: bir sahne değişince komşusu yeniden çizilmez
        h = harf(i/fps); j = min(i-i % d+d, n1)
        while harf((j-1)/fps) != h: j -= 1
        O.setdefault(h, ozet(h)); IS.append((i, j, f'{K}/{h}_{i:06d}_{j:06d}_{O[h]}.mp4', fps)); i = j
    eksik = [x for x in IS if not os.path.exists(x[2])]; print(f'{len(IS)} dilim, {len(eksik)} çizilecek, {n1-n0} kare', flush=True); t0 = time.time(); bit = 0
    # her dilim ayrı süreç: bellek birikmez; ölen (bellek yetmeyen) dilim yeniden denenir; boş bellek azsa yenisi başlamaz
    bek = list(eksik); cal = {}; den = {}; gb = float(os.environ.get('BOS_GB', 3.2 if H >= 1080 else 2.4)); bos = lambda: next(int(x.split()[1]) for x in open('/proc/meminfo') if x.startswith('MemAvailable'))/1048576
    son_ = 0.
    while bek or cal:
        for p in [p for p in cal if p.poll() is not None]:
            x, ts = cal.pop(p); ad = os.path.basename(x[2])
            if p.returncode == 0 and os.path.exists(x[2]): bit += x[1]-x[0]; e = time.time()-t0; print(f'{ad} {(time.time()-ts)/max(1, x[1]-x[0]):.2f} sn/kare | {bit} kare, {e/60:.1f} dk, kalan ~{e/max(1, bit)*(sum(y[1]-y[0] for y in eksik)-bit)/60:.0f} dk', flush=True)
            else:
                den[ad] = den.get(ad, 0)+1; print(f'YENIDEN {ad} (kod {p.returncode}, deneme {den[ad]})', flush=True)
                if den[ad] >= 4: [k.kill() for k in cal]; raise SystemExit(f'{ad} dört kez başarısız')
                bek.insert(0, x)
        while bek and len(cal) < q.isc and (not cal or (bos() > gb and time.time()-son_ > 4)):
            x = bek.pop(0); cal[subprocess.Popen([sys.executable, os.path.abspath(__file__), '--dilim-isci', str(x[0]), str(x[1]), x[2], str(x[3])])] = (x, time.time()); son_ = time.time()
        time.sleep(.5)
    if n0 == 0 and n1 == round(Z.VDUR*fps): open(f'{K}/liste.txt.yeni', 'w').write(''.join(f"file '{x[2]}'\n" for x in IS)); os.replace(f'{K}/liste.txt.yeni', f'{K}/liste.txt')      # teslim.py bu listeyi okur
    if q.birlestirme: print(f'{len(IS)} dilim hazır, {(time.time()-t0)/60:.1f} dk'); raise SystemExit
    L = f'{K}/liste_{os.getpid()}.txt'; open(L, 'w').write(''.join(f"file '{x[2]}'\n" for x in IS)); c = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', L]
    if q.ses: c += ['-ss', f'{q.a:.4f}', '-i', q.ses]
    c += ['-map', '0:v'] + (['-map', '1:a', '-c:a', 'aac', '-b:a', '384k', '-ar', '48000', '-metadata:s:a:0', 'language=tur'] if q.ses else []) + ['-c:v', 'libx264', '-preset', 'veryfast' if H < 1080 else 'slow', '-crf', q.crf, '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-shortest', q.cikti]; subprocess.run(c, check=True); print(q.cikti, f'{(time.time()-t0)/60:.1f} dk')
