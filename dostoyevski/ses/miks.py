"""Söz + müzik + efekt. python miks.py SES_KLASORU/vo.wav film_ses.wav.npy cikti.wav   -> −14 LUFS, tepe −1,2 dBTP
Söz satır satır aynı düzeye gelir; yatak sözün altında en az PAY dB kalır (gerekirse yalnız o satırda iner). Sessizlik kaldırılmaz (loudnorm yok)."""
import sys, os, wave, re, subprocess, numpy as np
from scipy.signal import lfilter, butter, sosfilt
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../film'); from saat import Z, SONU, kel
SR = 48000; HEDEF, TEPE, PAY, BOSLUK = -14., -1.2, 13., 2.
def k_agirlik(x):                                                                          # BS.1770
    for b, a in (([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585]), ([1., -2., 1.], [1, -1.99004745483398, .99007225036621])): x = lfilter(b, a, x, axis=0)
    return x
def guc(x, h=.05):
    y = k_agirlik(x); y = (y**2).sum(1) if y.ndim > 1 else y**2; n = int(h*SR); return y[:len(y)//n*n].reshape(-1, n).mean(1)
L = lambda p: -.691+10*np.log10(np.maximum(p, 1e-12))
def ebur(f):
    s = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; s = s[s.rindex('Summary'):]; g = lambda a: float(re.search(a+r':\s+(-?[\d.]+)', s)[1]); return g('I'), g('Peak'), g('LRA')
def main(vo, fon, cik):
    w = wave.open(vo); v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32)/32768; X = np.load(fon); n = min(len(X), int(SONU*SR)); v = np.pad(v, (0, max(0, n-len(v))))[:n]; X = X[:n]
    v = sosfilt(butter(2, 70/(SR/2), 'high', output='sos'), v).astype(np.float32); h = .05; pv = guc(v); T = (np.arange(len(pv))+.5)*h
    R = {}
    for i, (a, b) in Z.items(): q = pv[(T > a) & (T < b)]; R[i] = L(q[q > q.max()*.03].mean())
    o = np.median(list(R.values())); K = np.zeros(len(pv))
    for i, (a, b) in Z.items(): K[(T > a-.12) & (T < b+.35)] = np.clip((o-R[i])*.75, -4, 5)
    K = np.convolve(K, np.ones(3)/3, 'same'); tt = (np.arange(n)+.5)/SR; v *= (10**(np.interp(tt, T, K-18.5-o)/20)).astype(np.float32)          # söz: −18,5 (tek kanal)
    e = guc(v); r_ = np.arange(-2, 3); e = L(np.convolve(e, np.ones(4)/4, 'same')); m = -18.5; ka = np.where((e > m-19) & (e < m-4), np.minimum((m-4-e)*.55, 5.), 0)             # cümle sonunda alçalan sözcük telefonda duyulsun: en çok 5 dB kalkar
    ka = np.convolve(ka, np.hanning(9)[1:-1]/np.hanning(9)[1:-1].sum(), 'same'); v *= (10**(np.interp(tt, T, ka)/20)).astype(np.float32)
    fk = np.where((T > kel('I01', '"Hepiniz')-.1) & (T < Z['I01'][1]+.1), 8.5, 0); fs_ = np.interp(tt, T, np.convolve(fk > 0, np.ones(5)/5, 'same')).astype(np.float32); v = v*(1-.7*fs_)+.7*fs_*sosfilt(butter(1, 5200/(SR/2), output='sos'), v).astype(np.float32); v *= (10**(np.interp(tt, T, np.convolve(fk, np.ones(5)/5, 'same'))/20)).astype(np.float32)             # fısıldanan tek cümle filmin düğümü: telefonda duyulsun
    pv = guc(np.stack([v, v], 1)*.7071); px = guc(X); G = np.zeros(len(px)); rap = []
    for i, (a, b) in Z.items():
        m = (T > a) & (T < b); q = pv[m]; s = L(q[q > q.max()*.03].mean()); y = L(px[m].mean()); d = min(0, s-PAY-y); G[(T > a-.15) & (T < b+.1)] = d; rap.append((s-y, i, d))
    S_ = list(Z.items())
    for (_, (a, b)), (_, (c, e_)) in zip(S_, S_[1:]):
        if 0 < c-b < 2.4: m = (T >= b) & (T <= c); G[m] = np.interp(T[m], [b, c], [G[T < b][-1], G[T > c][0]])              # kısa arada yatak yerinde kalır
    ust = np.median([L(pv[(T > a) & (T < b)].mean()) for a, b in Z.values()])+BOSLUK; kp = np.convolve(px, np.ones(8)/8, 'same'); G = np.minimum(G, np.minimum(0, ust-L(kp)-0))                              # boşlukta sözden en çok BOSLUK dB yüksek
    ker = np.hanning(9)[1:-1]; G = np.convolve(np.pad(G, 3, 'edge'), ker/ker.sum(), 'valid'); X = X*(10**(np.interp(tt, T, G)/20)).astype(np.float32)[:, None]
    sb = butter(4, [300, 4000], 'bandpass', fs=SR, output='sos'); bg = lambda x: (sosfilt(sb, x, axis=0)**2).reshape(len(x), -1).mean(1)[:int(h*SR)*len(px)].reshape(-1, int(h*SR)).mean(1); vb, xb = (np.convolve(q, np.ones(5)/5, 'same') for q in (bg(v*np.float32(.7071)), bg(X)))   # sözcük sözcük: konuşma bandında üstünlük 10 dB'nin altına inerse yatak o hecede en çok 6 dB çekilir
    ik = np.where(vb > np.percentile(vb[vb > 1e-7], 75)*.05, np.clip(10-10*np.log10(np.maximum(vb, 1e-12)/np.maximum(xb, 1e-10)), 0, 6), 0); ik = np.max([np.roll(ik, j) for j in range(-2, 4)], 0); ke = np.hanning(21)[1:-1]; ik = np.convolve(ik, ke/ke.sum(), 'same'); X = X*(10**(-np.interp(tt, T, ik)/20)).astype(np.float32)[:, None]
    mix = X+v[:, None]*np.float32(.7071)
    k = HEDEF-L(guc(mix).mean())+1
    for _ in range(4):
        y = np.concatenate([mix*np.float32(10**(k/20)), np.zeros((144, 2), np.float32)]); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', f'aresample=192000,alimiter=limit={10**((TEPE-.25)/20):.4f}:attack=3:release=70:level=false,aresample={SR},atrim=start_sample=144', '-c:a', 'pcm_s16le', cik], input=y.astype('<f4').tobytes(), check=True); I, P, RA = ebur(cik)
        if abs(I-HEDEF) < .1: break
        k += HEDEF-I
    print(f'{I:.1f} LUFS  tepe {P:.1f} dBTP  LRA {RA:.1f}  son kazanç {k:+.1f}'); rap.sort(); print('yatağın en yaklaştığı satırlar (söz−yatak, inen dB):', ' '.join(f'{i} {a:.0f}({d:.0f})' for a, i, d in rap[:16]))
    print('söz düzeyinden sapan satırlar:', {i: round(x-o, 1) for i, x in R.items() if abs(x-o) > 3}); b = (T[None] > np.array([[a, b] for a, b in Z.values()])[:, :1]) & (T[None] < np.array([[a, b] for a, b in Z.values()])[:, 1:]); b = ~b.any(0); kp = L(np.convolve(guc(X), np.ones(8)/8, 'same')); i = np.argsort(-kp*b)[:0]; q = [(round(float(kp[j]-ust+BOSLUK), 1), round(float(T[j]), 1)) for j in range(4, len(T)-4) if b[j] and kp[j] == kp[j-4:j+5].max() and kp[j] > ust-BOSLUK-1]; print('boşlukta en yüksek anlar (sözün üstünde dB, sn):', sorted(q, reverse=True)[:14])
if __name__ == '__main__': main(*sys.argv[1:4])
