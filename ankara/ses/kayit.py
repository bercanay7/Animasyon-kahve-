"""Gerçek fil sesleri: indirir, keser, normalleştirir. python kayit.py KLASOR → KLASOR/*.wav (48 kHz mono)
Kaynak: archive.org, USC Cinema / Sunset Editorial arşivi, CC0 (kamuya bırakılmış). Ham ses depoya konmaz; bu betik yeniden üretir. Künye: ../VARLIKLAR.md"""
import sys, os, subprocess, urllib.request, urllib.parse, wave, numpy as np
SR = 48000; A = 'https://archive.org/download/'
KES = {  # ad: (arşiv, dosya, baş, son)
 'boru': ('GOLD_TAPE_12_Animals', 'G12-17-Elephant Trumpeting.flac', 3.55, 6.45), 'boru2': ('GOLD_TAPE_12_Animals', 'G12-17-Elephant Trumpeting.flac', 7.35, 9.1), 'boru3': ('GOLD_TAPE_12_Animals', 'G12-17-Elephant Trumpeting.flac', 9.5, 11.0),
 'gurleme': ('GOLD_TAPE_12_Animals', 'G12-18-Elephant Roars.flac', 2.05, 4.35), 'uzak': ('GOLD_TAPE_12_Animals', 'G12-40-Elephants Trumpeting.flac', 7.0, 9.2), 'uzak2': ('GOLD_TAPE_12_Animals', 'G12-40-Elephants Trumpeting.flac', 14.5, 15.6),
 'soluk': ('Red_Library_Animals_Misc', 'R01-33-Elephant Snort.flac', .75, 2.4), 'deve': ('GOLD_TAPE_12_Animals', 'G12-05-Camel Grunt.flac', 9.6, 11.6)}
if __name__ == '__main__':
    K = sys.argv[1]; os.makedirs(K, exist_ok=True)
    for ad, (a, d, t0, t1) in KES.items():
        h = os.path.join(K, '_'+d.replace(' ', '_'))
        if not os.path.exists(h): open(h, 'wb').write(urllib.request.urlopen(urllib.request.Request(A+a+'/'+urllib.parse.quote(d), headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read())
        x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', h, '-ss', str(t0), '-to', str(t1), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').copy(); n = int(.012*SR); m = int(.12*SR); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m)**1.5; x /= np.abs(x).max()+1e-9
        with wave.open(os.path.join(K, ad+'.wav'), 'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32000).astype('<i2').tobytes())
        print(ad, round(len(x)/SR, 2))
