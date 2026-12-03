"""Son miks (scipy/pyloudnorm yok; ffmpeg ile): vo/vo.wav + audio/muzik.wav + audio/efekt.wav → audio/mix.wav
(48 kHz stereo, -14 LUFS, ≤ -1 dBTP). stanford/tools/mix_ffmpeg.py ve aristoteles/audio/mix_ffmpeg.py mantığı; dune-mesihi/audio/ klasöründe durur.
python3 audio/mix_ffmpeg.py [müzik_farkı_LU=13] [efekt_farkı_LU=14]
Müzik, anlatımın entegre ses yüksekliğinin GAP LU altına ayarlanır (konuşma altında ayrıca score.py kısar);
efektler GAP_E LU altına; toplam iki geçişli loudnorm."""
import subprocess, json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = lambda p: os.path.join(ROOT, p)
GAP = float(sys.argv[1]) if len(sys.argv) > 1 else 13.0
GAP_E = float(sys.argv[2]) if len(sys.argv) > 2 else 14.0
if not os.path.exists(A('vo/vo.wav')):
    sys.exit('vo/vo.wav yok: anlatım henüz gelmedi, miks yapılmadı. Sıra: build_vo → timeline.js → score.py (3 iz) → mix_ffmpeg.py')
def lufs(path, extra=''):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', (extra + ',' if extra else '') + 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]); return I, P
vi, _ = lufs(A('vo/vo.wav')); mi, _ = lufs(A('audio/muzik.wav')); ei, _ = lufs(A('audio/efekt.wav'))
g = (vi - GAP) - mi; ge = (vi - GAP_E) - ei
print(f'anlatım {vi:.1f} LUFS, müzik {mi:.1f} LUFS → {g:+.1f} dB; efekt {ei:.1f} LUFS → {ge:+.1f} dB')
pre = A('audio/_premix.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', A('vo/vo.wav'), '-i', A('audio/muzik.wav'), '-i', A('audio/efekt.wav'), '-filter_complex',
  f'[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0[v];[1:a]aresample=48000,volume={g:.2f}dB[m];[2:a]aresample=48000,volume={ge:.2f}dB[e];[v][m][e]amix=inputs=3:normalize=0:duration=first[o]', '-map', '[o]', '-c:a', 'pcm_s24le', pre], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', pre, '-af', af + ',aresample=48000', '-c:a', 'pcm_s16le', A('audio/mix.wav')], check=True)
os.remove(pre)
I, P = lufs(A('audio/mix.wav')); print(f'mix.wav: {I:.2f} LUFS, tepe {P:.2f} dBFS')
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', A('audio/mix.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]; print(f'mix.wav gerçek tepe (ebur128 true peak) {tp} dBTP')
