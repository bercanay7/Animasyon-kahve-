"""Söz izinde kopuk kırıntı arar: iki yanı sessiz, 0,22 sn'den kısa sesler (kesimde sonraki satıra düşen son ünsüz, kayıt başı tıkırtısı) ve sert kesimler.
python ses_kirintisi.py SOZ.wav  (müziksiz iz) -> zaman, süre, tepe, önceki ve sonraki sessizlik. Öncesi 1 sn'den uzun sessiz olan kırıntı neredeyse hep kusurdur."""
import sys, subprocess, numpy as np
SR = 48000; d = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
n = 240; m = len(d)//n; e = 20*np.log10(np.sqrt((d[:m*n].reshape(m, n)**2).mean(1))+1e-6); v = e > -58; B = []; i = 0
while i < m:
    if not v[i]: i += 1; continue
    j = i
    while j < m and v[j:j+8].any(): j += 1
    B.append((i, j)); i = j
for q, (i, j) in enumerate(B):
    o = (i-B[q-1][1])*n/SR if q else 9.; s = (B[q+1][0]-j)*n/SR if q+1 < len(B) else 9.
    if (j-i)*n/SR < .22 and o > .1 and s > .1: print(f"{i*n/SR:8.2f} kırıntı {(j-i)*n/SR:.2f} sn, tepe {e[i:j].max():.0f} dB, önce {o:.2f} sonra {s:.2f} sn sessiz{'  <- bak' if o > 1 and s > .3 else ''}")
    if j < m-2 and e[max(0, j-6):j].max() > -40 and e[j:j+3].max() < -100: print(f'{j*n/SR:8.2f} sert kesim ({e[max(0, j-6):j].max():.0f} dB’den sıfıra)')
