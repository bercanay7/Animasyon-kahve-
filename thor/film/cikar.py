"""Planları ayrı ayrı çıkarır: python cikar.py [plan adları..] (boşsa eksik olanlar) -> VERI/parca/PLAN.mp4; python cikar.py birlestir AD.mp4 [SES.wav]"""
import sys, os, subprocess, json; from concurrent.futures import ThreadPoolExecutor
Y = os.path.dirname(os.path.abspath(__file__)); V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; O = V+'/parca'; os.makedirs(O, exist_ok=True)
def liste():
    import film; P = film.P; return [(p[1].__name__, round(p[0]*30), round((P[i+1][0] if i+1 < len(P) else film.SON)*30)) for i, p in enumerate(P)]
def tek(ad, f0, f1, k, n):
    import cv2, numpy as np, film; cv2.setNumThreads(1); a = f0+(f1-f0)*k//n; b = f0+(f1-f0)*(k+1)//n; y = f'{O}/{ad}_{k}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-g', '30', '-pix_fmt', 'yuv420p', y+'.t.mp4'], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write((np.clip(film.kare(i/30), 0, 1)*255).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(y+'.t.mp4', y)
if __name__ == '__main__':
    if sys.argv[1:2] == ['tek']: tek(sys.argv[2], *map(int, sys.argv[3:7])); sys.exit()
    L = liste()
    if sys.argv[1:2] == ['birlestir']:
        open(O+'/l.txt', 'w').write(''.join(f"file '{O}/{ad}_{k}.mp4'\n" for ad, a, b in L for k in range(json.load(open(f'{O}/{ad}.json'))['n']))); c = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', O+'/l.txt']; ses = sys.argv[3:4]; c += ['-i', ses[0]] if ses else []; c += ['-c:v', 'copy']+(['-c:a', 'aac', '-b:a', '256k', '-shortest'] if ses else [])+['-movflags', '+faststart', sys.argv[2]]; subprocess.run(c, check=True); sys.exit()
    iste = sys.argv[1:]; IS = []
    for ad, a, b in L:
        j = f'{O}/{ad}.json'; eski = json.load(open(j)) if os.path.exists(j) else None
        if (ad in iste) if iste else (eski is None or [a, b] != eski['f']): n = max(1, (b-a)//75); IS += [(ad, a, b, k, n) for k in range(n)]
    print(len(IS), 'parça', flush=True); B = {}
    def is_(q): r = subprocess.run([sys.executable, Y+'/cikar.py', 'tek', *map(str, q)], capture_output=True, text=True); return q, r
    with ThreadPoolExecutor(4) as E:
        for q, r in E.map(is_, IS):
            if r.returncode: print('HATA', q, r.stderr[-400:], flush=True); continue
            B[q[0]] = B.get(q[0], 0)+1
            if B[q[0]] == q[4]: json.dump(dict(f=[q[1], q[2]], n=q[4]), open(f'{O}/{q[0]}.json', 'w')); print(q[0], end=' ', flush=True)
    print('bitti')
