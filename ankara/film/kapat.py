"""Filmin sonuna kapanış kartını ekler (yeniden kodlamadan): python kapat.py FILM.mp4 FILM.wav KART.mp4 KART.wav CIKIS_KOKU -> CIKIS_KOKU.mp4, .wav
Filmin sesi görüntüsünün kare sayısına kırpılır ya da sessizlikle doldurulur; kart tam o karede başlar. İki mp4 de cek.py çıktısı olmalı."""
import sys, os, subprocess, wave, numpy as np
fm, fw, km, kw, c = sys.argv[1:6]; SR = 48000
kare = lambda p: int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout.strip().strip(','))
def oku(p, n): w = wave.open(p); assert w.getframerate() == SR and w.getnchannels() == 2, p; x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2)[:n]; return np.concatenate([x, np.zeros((n-len(x), 2), '<i2')])
a, b = kare(fm), kare(km); L = c+'.txt'; open(L, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in (fm, km)))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', L, '-c', 'copy', c+'.mp4'], check=True); os.remove(L); assert kare(c+'.mp4') == a+b
w = wave.open(c+'.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.concatenate([oku(fw, a*SR//60), oku(kw, b*SR//60)]).tobytes()); w.close(); print('kart', round(a/60, 3), 'sn; toplam', round((a+b)/60, 3))
