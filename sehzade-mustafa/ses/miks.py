"""Söz + müzik + efekt. python miks.py SES_KLASORU/vo.wav film_ses.wav cikti.wav [zemin.wav]   -> −14 LUFS, tepe −1,2 dBTP. Zemin (oda havası) sözden etkilenmez, hep aynı düzeyde durur.
Söz satır satır aynı düzeye gelir; yatak sözün altında en az PAY dB kalır (gerekirse yalnız o söz öbeğinde iner), sözün sustuğu yerde yavaşça yükselir. Boşlukta sözden BOSLUK dB aşağıda durur;
yalnız DORUK'larda (filmin adı, el, ağaç, kucaklaşma, gidiş, kart) söz düzeyini geçer: her yer yüksekse hiçbir yer doruk değildir. Sessizlik kaldırılmaz (loudnorm yok)."""
import sys, os, wave, re, subprocess, numpy as np
from scipy.signal import lfilter, butter, sosfilt
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../film'); from saat import Z, SONU, KEL, SOZ, s0, s1, kel
SR = 48000; HEDEF, TEPE, PAY, BOSLUK = -14., -1.2, 12.5, -4.
DORUK = [(s1('A11')+.2, s0('B01')-.6, 1.5), (s1('C03')+.1, s0('C04')-.2, 1.), (kel('G04', 'Çiçek')-.3, s0('G05')-.3, 2.), (s1('I03')+.3, s0('H06')-.5, -1.), (s1('J05')-.9, s0('J06')-.2, 2.), (s1('J06')-.1, s1('J06')+4.2, 1.5), (s1('K02')+.1, SONU, 1.)]; YAKIN = {('G04', 'Çiçek'): 9., ('J06', 'Mustafa'): 12., ('J05', 'onu'): 10., ('C03', 'Mustafa'): 10.}
PAYLAR = {'G01': 10., 'G04': 9., 'D02': 10.5, 'D09': 10.5, 'F06': 10.5, 'F08': 10.5, 'E01': 11., 'D13': 15., 'D23': 15., 'G06': 14., 'G07': 14., 'G08': 14.}                  # her yer aynı uzaklıkta durunca müzik tekdüze duyuluyordu: yürüyüşte ve taht korkusunda yaklaşır, müftünün sorusunda ve çadırlarda çekilir
def obek(i):
    """Satırın söz öbekleri: kelimeler arası .55 sn'den uzun susuşlarda bölünür."""
    W = KEL.get(i) or [(0, *Z[i])]; P = [[W[0][0], W[0][1], W[0][2]]]
    for p, a, b in W[1:]:
        if a-P[-1][2] > .55: P.append([p, a, b])
        else: P[-1][2] = max(P[-1][2], b)
    return P
def k_agirlik(x):                                                                          # BS.1770
    for b, a in (([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585]), ([1., -2., 1.], [1, -1.99004745483398, .99007225036621])): x = lfilter(b, a, x, axis=0)
    return x
def guc(x, h=.05):
    y = k_agirlik(x); y = (y**2).sum(1) if y.ndim > 1 else y**2; n = int(h*SR); return y[:len(y)//n*n].reshape(-1, n).mean(1)
L = lambda p: -.691+10*np.log10(np.maximum(p, 1e-12))
def ebur(f):
    s = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; s = s[s.rindex('Summary'):]; g = lambda a: float(re.search(a+r':\s+(-?[\d.]+)', s)[1]); return g('I'), g('Peak'), g('LRA')
def main(vo, fon, cik, zemin=None):
    w = wave.open(vo); v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32)/32768; X = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', fon, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2); n = min(len(X), int(SONU*SR)); v = np.pad(v, (0, max(0, n-len(v))))[:n]; X = X[:n]
    v = sosfilt(butter(2, 70/(SR/2), 'high', output='sos'), v).astype(np.float32); h = .05; pv = guc(v); T = (np.arange(len(pv))+.5)*h
    R = {}
    for i, (a, b) in Z.items(): q = pv[(T > a) & (T < b)]; R[i] = L(q[q > q.max()*.03].mean())
    o = np.median(list(R.values())); K = np.zeros(len(pv))
    for i, (a, b) in Z.items(): K[(T > a-.12) & (T < b+.35)] = np.clip((o-R[i])*.75, -4, 5)
    K = np.convolve(K, np.ones(3)/3, 'same'); tt = (np.arange(n)+.5)/SR; v *= (10**(np.interp(tt, T, K-18.5-o)/20)).astype(np.float32)          # söz: −18,5 (tek kanal)
    e = guc(v); r_ = np.arange(-2, 3); e = L(np.convolve(e, np.ones(4)/4, 'same')); m = -18.5; ka = np.where((e > m-19) & (e < m-4), np.minimum((m-4-e)*.55, 5.), 0)             # cümle sonunda alçalan sözcük telefonda duyulsun: en çok 5 dB kalkar
    ka = np.convolve(ka, np.hanning(9)[1:-1]/np.hanning(9)[1:-1].sum(), 'same'); v *= (10**(np.interp(tt, T, ka)/20)).astype(np.float32)
    pv = guc(np.stack([v, v], 1)*.7071); px = guc(X); G = np.full(len(px), 0.); rap = []; KP = np.convolve(px, np.ones(8)/8, 'same'); ust = np.median([L(pv[(T > a) & (T < b)].mean()) for a, b in Z.values()]); bo = np.full(len(px), BOSLUK)
    for a, b, d in DORUK: bo[(T > a) & (T < b)] = d
    bo = np.convolve(np.pad(bo, 10, 'edge'), np.hanning(23)[1:-1]/np.hanning(23)[1:-1].sum(), 'valid'); G = np.minimum(0, ust+bo-L(KP)); O_ = [(i, *q) for i in Z for q in obek(i)]
    for i, p, a, b in O_:
        m = (T > a-.05) & (T < b+.05); q = pv[m]; s = L(q[q > q.max()*.03].mean()); y = L(px[m].mean()); pay = next((v_ for (j, w), v_ in YAKIN.items() if j == i and SOZ[i].index(w) == p), PAYLAR.get(i, PAY)); d = min(0, s-pay-y); m = (T > a-.18) & (T < b+.22); G[m] = np.minimum(G[m], d); rap.append((s-y, f'{i}@{a:.0f}', d))
    for (*_, b), (_, _, c, _) in zip(O_, O_[1:]):
        if 0 < c-b < .95: m = (T >= b) & (T <= c); G[m] = np.minimum(G[m], np.interp(T[m], [b, c], [G[T < b][-1], G[T > c][0]]))              # kısa susuşta yatak yerinde kalır
    hz_ = np.full(len(G), .55); [hz_.__setitem__((T > a) & (T < b), .9) for a, b, _ in DORUK]
    for j in range(1, len(G)): G[j] = min(G[j], G[j-1]+hz_[j])                             # söz bitince 11 dB/sn ile yükselir; doruklarda daha çabuk açılır
    for j in range(len(G)-2, -1, -1): G[j] = min(G[j], G[j+1]+1.5)                          # söz gelmeden çekilir
    ker = np.hanning(9)[1:-1]; G = np.convolve(np.pad(G, 3, 'edge'), ker/ker.sum(), 'valid'); X = X*(10**(np.interp(tt, T, G)/20)).astype(np.float32)[:, None]
    sb = butter(4, [300, 4000], 'bandpass', fs=SR, output='sos'); bg = lambda x: (sosfilt(sb, x, axis=0)**2).reshape(len(x), -1).mean(1)[:int(h*SR)*len(px)].reshape(-1, int(h*SR)).mean(1); vb, xb = (np.convolve(q, np.ones(5)/5, 'same') for q in (bg(v*np.float32(.7071)), bg(X)))   # sözcük sözcük: konuşma bandında üstünlük 10 dB'nin altına inerse yatak o hecede en çok 6 dB çekilir
    hd = np.full(len(vb), 10.); [hd.__setitem__((T[:len(hd)] > Z[i][0]-.1) & (T[:len(hd)] < Z[i][1]+.1), 10.+.6*(v_-PAY)) for i, v_ in PAYLAR.items()]; ik = np.where(vb > np.percentile(vb[vb > 1e-7], 75)*.05, np.clip(hd-10*np.log10(np.maximum(vb, 1e-12)/np.maximum(xb, 1e-10)), 0, 6), 0); ik = np.max([np.roll(ik, j) for j in range(-2, 4)], 0); ke = np.hanning(21)[1:-1]; ik = np.convolve(ik, ke/ke.sum(), 'same'); X = X*(10**(-np.interp(tt, T, ik)/20)).astype(np.float32)[:, None]
    mix = X+v[:, None]*np.float32(.7071)
    if zemin: z = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', zemin, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)[:n]; mix[:len(z)] += z
    gm = guc(mix, .4); gm = gm[L(gm) > -70]; gm = gm[L(gm) > L(gm.mean())-10]; k = HEDEF-L(gm.mean())+.25
    for _ in range(3):
        y = np.concatenate([mix*np.float32(10**(k/20)), np.zeros((144, 2), np.float32)]); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', f'aresample=192000,alimiter=limit={10**((TEPE-.25)/20):.4f}:attack=3:release=70:level=false,aresample={SR},atrim=start_sample=144', '-c:a', 'pcm_s16le', cik], input=y.astype('<f4').tobytes(), check=True); I, P, RA = ebur(cik)
        if abs(I-HEDEF) < .1: break
        k += HEDEF-I
    print(f'{I:.1f} LUFS  tepe {P:.1f} dBTP  LRA {RA:.1f}  son kazanç {k:+.1f}'); rap.sort(); print('yatağın en yaklaştığı satırlar (söz−yatak, inen dB):', ' '.join(f'{i} {a:.0f}({d:.0f})' for a, i, d in rap[:16]))
    print('söz düzeyinden sapan satırlar:', {i: round(x-o, 1) for i, x in R.items() if abs(x-o) > 3}); print('ortalama iniş', round(float(np.mean([d for *_, d in rap])), 1), ' boşlukta yatak (sözün üstünde dB, ortanca)', round(float(np.median([L(guc(X[int(b*SR):int(c*SR)]).mean())-ust for (*_, b), (_, _, c, _) in zip(O_, O_[1:]) if c-b > 1.])), 1))
if __name__ == '__main__': main(*sys.argv[1:5])
