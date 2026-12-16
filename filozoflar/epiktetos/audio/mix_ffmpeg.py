"""Son miks (scipy/pyloudnorm yok; ffmpeg ile): vo/vo.wav + audio/music.wav + audio/efekt.wav → audio/mix.wav
(48 kHz stereo, -14 LUFS, ≤ -1 dBTP). stanford/tools/mix_ffmpeg.py mantığı; bu filmin audio/ klasöründe durur.
python3 audio/mix_ffmpeg.py [müzik_farkı_LU=13] [efekt_farkı_LU=16]
KIRIK=sessiz python3 audio/mix_ffmpeg.py   → efekt_sessiz.wav ile audio/mix_sessiz.wav (A03 kırılma seçeneği)
Müzik, anlatımın entegre ses yüksekliğinin GAP LU altına ayarlanır (konuşma altında ayrıca score.py kısar);
efektler GAP_E LU altına; toplam iki geçişli loudnorm."""
import subprocess, json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = lambda p: os.path.join(ROOT, p)
GAP = float(sys.argv[1]) if len(sys.argv) > 1 else 13.0
GAP_E = float(sys.argv[2]) if len(sys.argv) > 2 else 16.0
SES = os.environ.get('KIRIK', 'darbe') == 'sessiz'
EF, OUT = ('audio/efekt_sessiz.wav', 'audio/mix_sessiz.wav') if SES else ('audio/efekt.wav', 'audio/mix.wav')
def lufs(path, extra=''):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', (extra + ',' if extra else '') + 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]); return I, P
vi, _ = lufs(A('vo/vo.wav')); mi, _ = lufs(A('audio/music.wav')); ei, _ = lufs(A('audio/efekt_sessiz.wav' if SES else 'audio/efekt.wav'))
g = (vi - GAP) - mi; ge = (vi - GAP_E) - ei
if os.environ.get('EFEKT_DB'): ge = float(os.environ['EFEKT_DB'])   # efekt izi seyrekleşince LUFS eşlemesi kazancı yükseltir; sabitlemek için
print(f'anlatım {vi:.1f} LUFS, müzik {mi:.1f} LUFS → {g:+.1f} dB; efekt {ei:.1f} LUFS → {ge:+.1f} dB')
pre = A('audio/_premix.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', A('vo/vo.wav'), '-i', A('audio/music.wav'), '-i', A(EF), '-filter_complex',
  f'[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0[v];[1:a]aresample=48000,volume={g:.2f}dB[m];[2:a]aresample=48000,volume={ge:.2f}dB[e];[v][m][e]amix=inputs=3:normalize=0:duration=first[o]', '-map', '[o]', '-c:a', 'pcm_s24le', pre], check=True)
# 16 Aralık: loudnorm çift geçişte de "dynamic" kipe düşüyordu ve sessiz kuyruğu ~6 dB kaldırıyordu (bitiş ekranında uğultu).
# Yerine: sabit kazanç + sınırlayıcı, -14 LUFS'a iki turda oturtulur. Kazanç film boyunca aynı.
pi, _ = lufs(pre); kaz = -14.0 - pi
for _ in range(3):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', pre, '-af', f'volume={kaz:.2f}dB,alimiter=limit=-3.2dB:attack=5:release=80:level=false,aresample=48000', '-c:a', 'pcm_s16le', A(OUT)], check=True)
    oi, _ = lufs(A(OUT))
    if abs(oi + 14.0) < 0.1: break
    kaz += -14.0 - oi
print(f'sabit kazanç {kaz:+.2f} dB + sınırlayıcı')
os.remove(pre)
I, P = lufs(A(OUT)); print(f'mix.wav: {I:.2f} LUFS, tepe {P:.2f} dBFS')
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', A(OUT), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]; print(f'mix.wav gerçek tepe (ebur128 true peak) {tp} dBTP')
