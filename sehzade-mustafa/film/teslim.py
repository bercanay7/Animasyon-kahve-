"""Teslim kopyaları: python3 teslim.py ANA.mp4 ANA.wav CIKIS_KLASORU [--mb 380] [--yalniz yt,tel] [--ad sehzade-mustafa]. ANA.mp4: cek.py çıktısı (bt709, 60 kare/sn). YouTube: 1080p iki geçiş; telefon: 720p. Çıktı depoya girmez."""
import subprocess, os, json, argparse
ap = argparse.ArgumentParser(); ap.add_argument('goruntu'); ap.add_argument('ses'); ap.add_argument('cikis'); ap.add_argument('--mb', type=float, default=380.); ap.add_argument('--yalniz', default='yt,tel'); ap.add_argument('--ad', default='sehzade-mustafa'); q = ap.parse_args(); T = q.cikis; os.makedirs(T, exist_ok=True)
sure = lambda p: float(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)['format']['duration']); SN = sure(q.goruntu); assert abs(SN-sure(q.ses)) < .5, (SN, sure(q.ses))
g = ['ffmpeg', '-v', 'error', '-y', '-i', q.goruntu]; RENK = ['-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
SES = ['-c:a', 'aac', '-b:a', '384k', '-ar', '48000', '-metadata:s:a:0', 'language=tur', '-movflags', '+faststart', '-t', f'{SN:.3f}']; br = int((q.mb*8*1024**2/SN-384000)/1000)
if 'yt' in q.yalniz:
    v = ['-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-b:v', f'{br}k', '-maxrate', f'{br*2}k', '-bufsize', f'{br*4}k', '-g', '120']+RENK
    subprocess.run(g+['-map', '0:v']+v+['-pass', '1', '-passlogfile', f'{T}/gecis', '-an', '-f', 'null', '/dev/null'], check=True)
    subprocess.run(g+['-i', q.ses, '-map', '0:v', '-map', '1:a']+v+['-pass', '2', '-passlogfile', f'{T}/gecis']+SES+[f'{T}/{q.ad}_youtube.mp4'], check=True)
if 'tel' in q.yalniz: subprocess.run(g+['-i', q.ses, '-map', '0:v', '-map', '1:a', '-vf', 'scale=1280:720:flags=lanczos', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-maxrate', '2600k', '-bufsize', '5200k']+RENK+SES+[f'{T}/{q.ad}_telefon.mp4'], check=True)
for a in ('youtube', 'telefon'):
    p = f'{T}/{q.ad}_{a}.mp4'
    if os.path.exists(p): print(p, round(sure(p), 2), 'sn', round(os.path.getsize(p)/1024**2, 1), 'MiB')
