"""Görüntülü kör karşılaştırma: filmin aynı parçası iki ses hâliyle art arda (önce A, sonra B), söz varsa sözüyle. Nesne sesini resimsiz dinleyen yanlış tanıyor (perde 'yağmur', at soluğu 'bozuk hırıltı'); izleyici resmi görüyor.
python kor_resim.py ESKI.wav YENI.wav cikti.mp4 dizin 'GORUNTU.mp4:sinir,GORUNTU2.mp4' 23.5-32.5 …   (sinir: o saniyeye kadar ilk video)   KOR_TERS=ilk_dizin/anahtar.json: aynı çiftler ters sırada"""
import sys, subprocess, random, json, os, glob
W = sys.argv[4]+'/'; os.makedirs(W, exist_ok=True); V = [(q.split(':')[0], float(q.split(':')[1]) if ':' in q else 1e9) for q in sys.argv[5].split(',')]
C = [tuple(map(float, q.split('-'))) for q in sys.argv[6:]]; TERS = json.load(open(os.environ['KOR_TERS'])) if os.environ.get('KOR_TERS') else None
ttf = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film', 'font', '*.ttf')))[0]; K = {}; L = []; n = 0; T = 0.
for i, (a, b) in enumerate(C):
    yA = TERS[str(i+1)]['A'] == 'eski' if TERS else random.SystemRandom().random() < .5; K[str(i+1)] = {'A': 'yeni' if yA else 'eski', 'film': [a, b], 'klip': round(T, 1)}; g = next(v for v, u in V if b <= u)
    for h in 'AB':
        f = sys.argv[2] if (h == 'A') == yA else sys.argv[1]; o = f'{W}{n:02d}.mp4'; n += 1; d = b-a
        r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-ss', str(a), '-t', str(d), '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; k = -18-float(r[r.rindex('I:')+2:].split()[0])
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(a), '-t', str(d), '-i', g, '-ss', str(a), '-t', str(d), '-i', f, '-filter_complex', f"[0:v]fps=4,scale=640:360,setsar=1,tpad=stop_mode=clone:stop_duration=1,drawtext=fontfile={ttf}:text='{i+1}. ÇİFT  {h}':fontsize=30:fontcolor=white:box=1:boxcolor=black@.75:boxborderw=8:x=14:y=12[v];[1:a]volume={k}dB,afade=t=in:d=0.15,afade=t=out:st={d-.4}:d=0.4,apad=pad_dur=1.[a]", '-map', '[v]', '-map', '[a]', '-t', str(d+1.), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '29', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '128k', o], check=True); L.append(f"file '{o}'"); print(i+1, h, round(k, 1), '%.1f' % T); T += d+1.
json.dump(K, open(W+'anahtar.json', 'w')); open(W+'l.txt', 'w').write('\n'.join(L)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', W+'l.txt', '-c', 'copy', sys.argv[3]], check=True)
