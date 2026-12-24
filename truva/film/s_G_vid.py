"""s_G'nin sessiz bakış videosu: BOY=270 python s_G_vid.py cikti.mp4 [t0 t1]  (hikâye zamanı, 30 kare)"""
import sys, subprocess, time
from motor import *
import s_G as G
o = sys.argv[1]; a, b = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (G.tG, G.tH); n0, n1 = 0, int(round((b-a)*30)); t0 = time.time()
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', o], stdin=subprocess.PIPE)
for i in range(n0, n1): p.stdin.write(cv2.resize(G.kare(a+(i+.02)/30), (W, H), interpolation=cv2.INTER_AREA).tobytes())
p.stdin.close(); p.wait(); print('BITTI', n1, 'kare', round(time.time()-t0), 's')
