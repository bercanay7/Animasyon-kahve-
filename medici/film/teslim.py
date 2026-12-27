"""Teslim kopyaları: python teslim.py FILM.mp4 ANA.wav CIKIS_KLASORU [--mb 385] [--yalniz yt,tel]
YouTube (1080p30, H.264 high, iki geçiş, hedef MB) ve telefon (720p). Çıktı depoya girmez."""
import subprocess, os, json, argparse
ap = argparse.ArgumentParser(); ap.add_argument('film'); ap.add_argument('ses'); ap.add_argument('cikis'); ap.add_argument('--mb', type=float, default=385.); ap.add_argument('--yalniz', default='yt,tel'); ap.add_argument('--ikinci', action='store_true', help='ilk geçişin kaydı duruyorsa yalnız ikinci geçiş'); q = ap.parse_args()
T = q.cikis; os.makedirs(T, exist_ok=True); sure = lambda p: float(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)['format']['duration']); SN = sure(q.film)
br = int((q.mb*8*1024**2/SN-384000)/1000); g = ['ffmpeg', '-v', 'error', '-y', '-i', q.film]; RENK = ['-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
BT = 'in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv'         # ham kareler bgr24 verildi, x264 onu bt601'e çevirdi
# ses hep 384k: ffmpeg'in aac'ı 160 ve 256k'da tek tek çıtırtı üretti (5:51, +0,5 dBTP); ana ses -2,0
SES = lambda h: ['-c:a', 'aac', '-b:a', h, '-ar', '48000', '-metadata:s:a:0', 'language=tur', '-movflags', '+faststart', '-t', f'{SN:.3f}']
if 'yt' in q.yalniz:
    v = ['-vf', 'scale='+BT, '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-b:v', f'{br}k', '-maxrate', f'{br*2}k', '-bufsize', f'{br*4}k', '-g', '60']+RENK
    if not q.ikinci: subprocess.run(g+['-map', '0:v']+v+['-pass', '1', '-passlogfile', f'{T}/gecis', '-an', '-f', 'null', '/dev/null'], check=True)
    subprocess.run(g+['-i', q.ses, '-map', '0:v', '-map', '1:a']+v+['-pass', '2', '-passlogfile', f'{T}/gecis']+SES('384k')+[f'{T}/medici_youtube.mp4'], check=True)
if 'tel' in q.yalniz: subprocess.run(g+['-i', q.ses, '-map', '0:v', '-map', '1:a', '-vf', 'scale=1280:720:flags=lanczos:'+BT, '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '2600k', '-bufsize', '5200k']+RENK+SES('384k')+[f'{T}/medici_telefon.mp4'], check=True)
for a in ('youtube', 'telefon'):
    p = f'{T}/medici_{a}.mp4'
    if os.path.exists(p): print(p, round(sure(p), 2), 'sn', round(os.path.getsize(p)/1024**2, 1), 'MiB')
