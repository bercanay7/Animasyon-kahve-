"""Teslim kopyaları: python3 teslim.py KARE_KLASORU ANA.wav CIKIS_KLASORU [--mb 380] [--yalniz yt,tel]
Kareler cek.js'in yazdığı 00000.jpg… (30 kare/sn). YouTube: 1080p H.264, iki geçiş, hedef MB. Telefon: 720p. Çıktı depoya girmez."""
import subprocess, os, json, argparse, glob, sys
ap = argparse.ArgumentParser(); ap.add_argument('kare'); ap.add_argument('ses'); ap.add_argument('cikis'); ap.add_argument('--mb', type=float, default=380.); ap.add_argument('--yalniz', default='yt,tel'); q = ap.parse_args(); T = q.cikis; os.makedirs(T, exist_ok=True)
sure = lambda p: float(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)['format']['duration']); SN = sure(q.ses); N = round(SN * 30)
eksik = [i for i in range(N) if not os.path.exists(f'{q.kare}/{i:05d}.jpg')]
if eksik: sys.exit(f'{len(eksik)} kare eksik, ilki {eksik[0]}')
g = ['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', f'{q.kare}/%05d.jpg']; RENK = ['-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-frames:v', str(N)]
BT = 'in_color_matrix=bt601:out_color_matrix=bt709:in_range=pc:out_range=tv'  # tarayıcının JPEG'i bt601, tam aralık
SES = ['-c:a', 'aac', '-b:a', '384k', '-ar', '48000', '-metadata:s:a:0', 'language=tur', '-movflags', '+faststart', '-t', f'{SN:.3f}']; br = int((q.mb * 8 * 1024 ** 2 / SN - 384000) / 1000)
if 'yt' in q.yalniz:
    v = ['-vf', 'scale=' + BT, '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-b:v', f'{br}k', '-maxrate', f'{br * 2}k', '-bufsize', f'{br * 4}k', '-g', '60'] + RENK
    subprocess.run(g + ['-map', '0:v'] + v + ['-pass', '1', '-passlogfile', f'{T}/gecis', '-an', '-f', 'null', '/dev/null'], check=True)
    subprocess.run(g + ['-i', q.ses, '-map', '0:v', '-map', '1:a'] + v + ['-pass', '2', '-passlogfile', f'{T}/gecis'] + SES + [f'{T}/don_kisot_youtube.mp4'], check=True)
if 'tel' in q.yalniz: subprocess.run(g + ['-i', q.ses, '-map', '0:v', '-map', '1:a', '-vf', 'scale=1280:720:flags=lanczos:' + BT, '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-maxrate', '2600k', '-bufsize', '5200k'] + RENK + SES + [f'{T}/don_kisot_telefon.mp4'], check=True)
for a in ('youtube', 'telefon'):
    p = f'{T}/don_kisot_{a}.mp4'
    if os.path.exists(p): print(p, round(sure(p), 2), 'sn', round(os.path.getsize(p) / 1024 ** 2, 1), 'MiB')
