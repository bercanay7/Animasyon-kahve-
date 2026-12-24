"""Teslim kopyaları: python teslim.py [--mb 385]
cikar.py'nin parçalarından iki kopya: YouTube (1080p30, H.264 high, iki geçiş, hedef MB) ve telefon (720p). Çıktı VERI/teslim/ (depoya girmez)."""
import subprocess, os, json, argparse
from cikar import V, O, liste
ap = argparse.ArgumentParser(); ap.add_argument('--mb', type=float, default=385.); ap.add_argument('--yalniz', default='yt,tel'); q = ap.parse_args()
T = V+'/teslim'; os.makedirs(T, exist_ok=True); L = liste(); SN = L[-1][2]/30; ses = V+'/filmveri/ana.wav'
open(O+'/l.txt', 'w').write(''.join(f"file '{O}/{ad}_{k}.mp4'\n" for ad, a, b in L for k in range(json.load(open(f'{O}/{ad}.json'))['n'])))
g = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', O+'/l.txt']; br = int((q.mb*8*1024**2/SN-384000)/1000); RENK = ['-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
BT = 'scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv'         # ham kareler ffmpeg'e bgr24 verildi, x264 onu bt601'e çevirdi
SES = lambda h: ['-c:a', 'aac', '-b:a', h, '-ar', '48000', '-metadata:s:a:0', 'language=tur', '-movflags', '+faststart', '-t', f'{SN:.3f}']
if 'yt' in q.yalniz:
    v = ['-vf', BT, '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-b:v', f'{br}k', '-maxrate', f'{br*2}k', '-bufsize', f'{br*4}k', '-g', '60']+RENK
    subprocess.run(g+['-map', '0:v']+v+['-pass', '1', '-passlogfile', f'{T}/gecis', '-an', '-f', 'null', '/dev/null'], check=True)
    subprocess.run(g+['-i', ses, '-map', '0:v', '-map', '1:a']+v+['-pass', '2', '-passlogfile', f'{T}/gecis']+SES('384k')+[f'{T}/thor_youtube.mp4'], check=True)
if 'tel' in q.yalniz: subprocess.run(g+['-i', ses, '-map', '0:v', '-map', '1:a', '-vf', 'scale=1280:720:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '2600k', '-bufsize', '5200k']+RENK+SES('160k')+[f'{T}/thor_telefon.mp4'], check=True)
for a in ('youtube', 'telefon'):
    p = f'{T}/thor_{a}.mp4'
    if os.path.exists(p): j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)['format']; print(p, round(float(j['duration']), 2), 'sn', round(int(j['size'])/1024**2, 1), 'MiB')
