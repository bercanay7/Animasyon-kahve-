"""Shorts müziği ve efektleri: filmin motoru ve çalgıları (mitolojiler/audio), Shorts'un kendi zamanıyla. python3 tools/beste.py <shorts> [müzik farkı LU=11]
Beste <shorts>/beste.py içinde; S('A01') ve ötekiler Shorts saniyesidir. Çıktı: <shorts>/audio/mix.wav (−14 LUFS). scipy gerekir."""
import json, os, re, subprocess, sys, types, wave
from pathlib import Path
import numpy as np
K = Path(__file__).resolve().parents[1]; s = sys.argv[1]; FARK = float(sys.argv[2]) if len(sys.argv) > 2 else 11.; D = K/s; A = D/'audio'; A.mkdir(exist_ok=True); F = K.parents[1]/'mitolojiler/audio'
Z = json.loads(re.search(r'window\.SZ=(\{.*\});', (D/'zaman.js').read_text()).group(1)); zj = A/'_z.js'
zj.write_text(f"window.DUR={Z['DUR']};window.CUES={json.dumps(Z['CUES'])};window.WORDS={json.dumps(Z['WORDS'], ensure_ascii=False)};\n"); (A/'_an.json').write_text('{"c":{},"plan":[]}')
os.environ.update(VO=str(D/'vo/vo.wav'), CIKTI=str(A/'music.wav'), AN=str(A/'_an.json'), ACILIS='')
m = types.ModuleType('motor'); m.__file__ = str(F/'motor.py'); sys.modules['motor'] = m; exec(compile((F/'motor.py').read_text().replace("(FILM / 'zaman.js')", f"Path({str(zj)!r})"), 'motor.py', 'exec'), m.__dict__)
g = {'__name__': 'beste'}; k = (F/'score.py').read_text(); b = k.index('def b_acilis'); exec(compile(k[:b], 'score.py', 'exec'), g)
import ast; q = ast.parse(k[b:]); q.body = [n for n in q.body if isinstance(n, ast.FunctionDef) and not re.match(r'b_acilis|b\d|susku', n.name)]; exec(compile(q, 'score_son.py', 'exec'), g); g['MISSING'] = m.__dict__.setdefault('MISSING', []); g['SUS'] = []; g['KAZ'] = [(0, 1.)]
exec(compile((D/'beste.py').read_text(), 'beste.py', 'exec'), g); print('YOK', g['MISSING']) if g['MISSING'] else 0
def kazanc(n):                                       # KAZ: [(t, çarpan)] kaba düzey eğrisi; SUS: [(a, b, düzey)] gerçek sessizlikler; ilk 20 ms açılır, son 0,8 sn söner
    t = np.arange(0, n/m.SR+.01, .005); e = np.interp(t, [0, .02, m.DUR-.8, m.DUR-.02], [0, 1, 1, 0])
    for a, b, d in g['SUS']: e = np.minimum(e, np.interp(t, [a, a+.03, b, b+.25], [1, d, d, 1], left=1, right=1))
    return t, e*np.interp(t, *zip(*g['KAZ']))
m.master_gain = kazanc; x, _ = m.mixdown(); m.write_wav(A/'music.wav', x)
def olc(f, a='anull'): q = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-af', a+',ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; q = q[q.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)', q)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', q)[1])
vz = 'highpass=f=75,equalizer=f=230:t=q:w=1.1:g=-1.5,equalizer=f=3600:t=q:w=1.2:g=1.8,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=160:makeup=2,deesser=i=0.25'   # filmin ses zinciri (mitolojiler/tools/karistir.py)
v, _ = olc(D/'vo/vo.wav', vz); mm, _ = olc(A/'music.wav'); o = str(A/'_h.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(D/'vo/vo.wav'), '-i', str(A/'music.wav'), '-filter_complex', f'[0:a]{vz},volume={-16-v}dB,aresample=48000,pan=stereo|c0=c0|c1=c0[v];[1:a]volume={-16-FARK-mm}dB[m];[v][m]amix=inputs=2:normalize=0:duration=longest[o]', '-map', '[o]', '-c:a', 'pcm_f32le', o], check=True); i, _ = olc(o)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o, '-af', f'volume={-14-i}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=60:level=false,aresample=48000', '-c:a', 'pcm_s16le', str(A/'mix.wav')], check=True)
for f in ('_h.wav', '_z.js', '_an.json'): (A/f).unlink()
y = x.mean(1)*10**((-16-FARK-mm)/20); print('miks', olc(A/'mix.wav'), 'müzik sn sn:', ' '.join(f'{20*np.log10(np.sqrt((y[i:i+m.SR]**2).mean())+1e-9):.0f}' for i in range(0, len(y)-m.SR//2, m.SR)))
