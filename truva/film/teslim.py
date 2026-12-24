"""Teslim kopyaları: python teslim.py SES.wav [--mb 385]
render.py'nin son bıraktığı dilim listesinden (VERI/rnd_1080_30/liste.txt) iki kopya: YouTube (1080p30, H.264 high, iki geçiş, hedef MB) ve telefon (720p). Donmalar burada uzar (uzat.py). Çıktı VERI/teslim/ (depoya girmez)."""
import sys, os, subprocess, argparse, json
from motor import VERI
import zaman as Z
from uzat import suzgec, SURE, ses as uzat_ses
ap = argparse.ArgumentParser(); ap.add_argument('ses'); ap.add_argument('--mb', type=float, default=385.); ap.add_argument('--liste', default=f'{VERI}/rnd_1080_30/liste.txt'); ap.add_argument('--yalniz', default='yt,tel'); q = ap.parse_args()
T = f'{VERI}/teslim'; os.makedirs(T, exist_ok=True); g = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', q.liste]; br = int((q.mb*8*1024**2/SURE-384000)/1000); uzat_ses(q.ses, f'{T}/ses_uzun.wav'); q.ses = f'{T}/ses_uzun.wav'; RENK = ['-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
SES = ['-c:a', 'aac', '-b:a', '384k', '-ar', '48000', '-metadata:s:a:0', 'language=tur', '-movflags', '+faststart', '-shortest']
if 'yt' in q.yalniz:
    v = ['-vf', suzgec(), '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-tune', 'grain', '-b:v', f'{br}k', '-maxrate', f'{br*2}k', '-bufsize', f'{br*4}k', '-g', '60']+RENK
    subprocess.run(g+['-map', '0:v']+v+['-pass', '1', '-passlogfile', f'{T}/gecis', '-an', '-f', 'null', '/dev/null'], check=True); subprocess.run(g+['-i', q.ses, '-map', '0:v', '-map', '1:a']+v+['-pass', '2', '-passlogfile', f'{T}/gecis']+SES+[f'{T}/truva_youtube.mp4'], check=True)
if 'tel' in q.yalniz: subprocess.run(g+['-i', q.ses, '-map', '0:v', '-map', '1:a', '-vf', suzgec()+',scale=1280:720:flags=lanczos', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-maxrate', '2500k', '-bufsize', '5000k']+RENK+SES[:3]+['160k']+SES[4:]+[f'{T}/truva_telefon.mp4'], check=True)
for a in ('youtube', 'telefon'):
    p = f'{T}/truva_{a}.mp4'
    if os.path.exists(p): j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)['format']; print(p, round(float(j['duration']), 2), 'sn', round(int(j['size'])/1024**2, 1), 'MiB')
