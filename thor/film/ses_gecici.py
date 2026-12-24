"""Pilotun geçici robot sesi ve kaba efektleri. python ses_gecici.py -> VERI/pilot/ses.wav, zaman.json"""
import subprocess, json, numpy as np, wave, os, re
V = '/tmp/claude-0/s/168265060195/scratchpad/thor/pilot'; S = '/tmp/claude-0/s/168265060195/scratchpad/ses'; os.makedirs(V, exist_ok=True); SR = 48000
T = [q.split(' ', 2)[1:] for q in open(os.path.dirname(os.path.abspath(__file__))+'/../senaryo.md', encoding='utf-8').read().split('\n') if re.match(r'- A\d\d ', q)]
ARA = dict(A01=1.75, A02=2.5, A03=1.1, A04=1.3, A05=1.1, A06=1.7, A07=1.0, A08=3.2); t = .55; Z = {}; P = []
for i, m in T:
    f = f'{V}/{i}.wav'
    if not os.path.exists(f): subprocess.run([f'{S}/v/bin/python', '-m', 'piper_tts' if not os.path.exists(f'{S}/v/bin/piper') else 'piper', '-m', f'{S}/model/dfki.onnx', '-f', f, '--length-scale', '1.12'] if not os.path.exists(f'{S}/v/bin/piper') else [f'{S}/v/bin/piper', '-m', f'{S}/model/dfki.onnx', '-f', f, '--length-scale', '1.12'], input=m.replace('Thor', 'Tor').encode(), check=True, capture_output=True)
    w = wave.open(f); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)/32768; k = np.abs(x) > .015; a, b = np.argmax(k), len(k)-np.argmax(k[::-1]); x = x[max(0, a-200):b+400]; x = np.interp(np.arange(0, len(x), r/SR), np.arange(len(x)), x); Z[i] = [round(t, 3), round(t+len(x)/SR, 3)]; P.append((t, x)); t += len(x)/SR+ARA[i]
json.dump(dict(Z=Z, D=round(t, 2)), open(f'{V}/zaman.json', 'w')); print(Z, t); o = np.zeros(int((t+.5)*SR))
for a, x in P: k = int(a*SR); o[k:k+len(x)] += x*.8
np.save(f'{V}/vo.npy', o.astype(np.float32))
# --- kaba efekt ve fon ---
def koy(o, x, t, g=1.): k = int(t*SR); x = x[:max(0, len(o)-k)]; o[k:k+len(x)] += x*g
rn = np.random.default_rng(7); T_ = lambda s: np.arange(int(s*SR))/SR
def tok(f, s=.35, g=1.): t = T_(s); return g*np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*28))/28))*np.exp(-t*13)
def gur(s, a, b, z): x = rn.standard_normal(int(s*SR)); F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1/SR); F *= ((q > a) & (q < b)); x = np.fft.irfft(F, len(x)); return x/np.abs(x).max()*z(T_(s)[:len(x)])
def tel(f, s=1.4, g=.3):
    N = int(SR/f); b = rn.uniform(-1, 1, N); b = np.convolve(b, np.ones(5)/5, 'same'); o = np.zeros(int(s*SR))
    for i in range(0, len(o), N): m = min(N, len(o)-i); o[i:i+m] = b[:m]; b = .5*(b+np.roll(b, 1))*.994
    return o*g
def oku(ad, hiz=1.):
    import glob; f = sorted(glob.glob(f'/tmp/claude-0/s/168265060195/scratchpad/truva/**/{ad}*', recursive=True)); 
    if not f: return tok(300)
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f[0], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float); x = np.interp(np.arange(0, len(x)-1, hiz), np.arange(len(x)), x); return x/np.abs(x).max()
A = lambda i, e=0: Z[i][e]; D = t; f = np.zeros_like(o); m = np.zeros_like(o); a1 = A('A01', 1)
for q in (a1-.75, a1+.02, a1+.62): koy(f, tok(95, .3), q, .55); koy(f, gur(.22, 300, 3200, lambda t: np.exp(-t*22)*(1+np.sin(t*190))), q, .30)
for i in range(8): q = A('A02')+.35+i*.25; koy(f, gur(.28, 500, 2200, lambda t: np.sin(np.pi*np.clip(t/.28, 0, 1))**2), q-.28, .10); koy(f, tok(210+i*22, .16), q, .42)
t2 = A('A04')+(A('A04', 1)-A('A04'))*.42; koy(f, gur(t2-A('A04')+.1, 60, 420, lambda t: (t/t.max())**2), A('A04')-.1, .30); koy(f, gur(.95, 200, 1800, lambda t: np.sin(np.pi*t/.95)), t2+.05, .35); koy(f, tok(62, .6), t2+.97, 1.); koy(f, oku('wood_hit'), t2+.97, .6)
a2 = A('A06', 1)+.10; koy(f, oku('metal_hit', 1.0), a2, .55); koy(f, tok(120, .3), a2, .4); koy(f, gur(.4, 700, 5000, lambda t: np.exp(-t*8)), A('A06')+(A('A06', 1)-A('A06'))*.5-.2, .06)
n = A('A07')+(A('A07', 1)-A('A07'))*.55; koy(f, tok(44, 1.2), n, 1.1); koy(f, oku('metal_slam', .55), n, .8)
u0, u1 = A('A08')+.7, D-1.75; tt = u0
while tt < u1: q = (tt-u0)/(u1-u0); koy(f, gur(.03, 900, 5200, lambda t: np.exp(-t*160)), tt, .10+.10*q); tt += .055*(1-q)**1.5+.007
koy(f, oku('metal_hit', .8), u0+(u1-u0)*.62, .25); koy(f, tok(40, 1.4), D-1.75, 1.2); koy(f, oku('metal_slam', .5), D-1.75, .9)
# fon: dem sesi ve kısa halk ezgisi (re, dor); gözlerde susar
dem = sum(np.sin(2*np.pi*fr*np.arange(len(o))/SR+p)*g for fr, p, g in ((73.42, 0, .5), (110., 1, .3), (146.83, 2, .16), (147.4, 0, .12))); zar = np.interp(np.arange(len(o))/SR, [0, .4, A('A04')-.2, A('A04'), A('A05')-.3, A('A05'), A('A08')+.6, D-1.8, D-1.7, D], [0, .10, .10, 0, 0, .08, .08, .13, .02, 0]); m += dem*zar
N = [293.66, 349.23, 392., 440., 392., 349.23, 329.63, 293.66, 261.63, 293.66, 440., 523.25, 493.88, 440., 392., 329.63]; R_ = [2, 1, 1, 2, 1, 1, 2, 2, 1, 1, 2, 1, 1, 2, 1, 1]; tt = .2; i = 0
while tt < A('A04')-.3: koy(m, tel(N[i % 16]), tt); (i % 4 == 0) and koy(m, tel(N[i % 16]/2, 1.8), tt, .8); tt += R_[i % 16]*.21; i += 1
tt = A('A06')-.2; i = 0
while tt < A('A07')-.4: koy(m, tel(N[i % 16]/2, 1.6), tt, .8); tt += R_[i % 16]*.27; i += 1
def norm(x, r): e = np.sqrt((x[np.abs(x) > .02]**2).mean()) if (np.abs(x) > .02).any() else 1; return x*r/e
o = norm(o, .13)+f*.42+m*.62; o = np.tanh(o*1.25)*.85; w = wave.open(f'{V}/ses.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o, -1, 1)*32000).astype(np.int16).tobytes()); w.close(); print('ses', len(o)/SR)
