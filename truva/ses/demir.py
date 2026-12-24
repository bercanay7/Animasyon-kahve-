"""Filmin imza sesi: atın karnından gelen boğuk demir sesi. İki kısa vuruş (0 ve 0,105 sn), tahta kutunun içinde. Hep aynı ses.
python demir.py KAYIT.mp3 vurus_ani CIKTI.wav : gerçek kayıttan tok gövde + kipli sentezden metal. 48 kHz tek kanal."""
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; r = np.random.default_rng(7)
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
def suz(x, a, b): return sosfilt(butter(2, [a, b], 'bandpass', fs=SR, output='sos'), x)
def metal(f0, d, g, n=int(.5*SR)):
    t = np.arange(n)/SR; o = np.zeros(n)
    for k, (q, a, s) in enumerate(((1, 1, 1), (1.47, .8, .8), (2.09, .75, .62), (2.56, .6, .5), (3.41, .42, .36), (4.12, .28, .28))): o += a*np.sin(2*np.pi*f0*q*(1+r.normal(0, .004))*t+r.uniform(0, 6.28))*np.exp(-t/(d*s))
    tk = r.normal(size=n)*np.exp(-t/.0035); return g*(o*.30+suz(tk, 900, 5200)*1.3)*np.minimum(1, t/.0006)
def kutu(n=int(.22*SR)):                               # tahta kutunun kısa yankısı
    t = np.arange(n)/SR; h = np.zeros(n); h[0] = 1
    for d, g in ((.0031, .55), (.0052, .42), (.0078, .36), (.0113, .27), (.0161, .20), (.0229, .14)): h[int(d*SR)] += g*r.choice((-1, 1))
    for f, d, g in ((172, .055, .050), (287, .045, .045), (431, .036, .040), (655, .025, .030)): h += g*np.sin(2*np.pi*f*t)*np.exp(-t/d)
    return h
if __name__ == '__main__':
    x = oku(sys.argv[1]); a = int(float(sys.argv[2])*SR); N = int(1.0*SR); g = np.zeros(N); k = x[max(0, a-240):a+int(.32*SR)]; k = k/np.abs(k).max()*np.minimum(1, np.arange(len(k))[::-1]/2400); d = int(.105*SR)
    g[:len(k)] += k*.62; g[d:d+len(k)] += k*.80; m = np.zeros(N); q = metal(905, .115, .74); m[:len(q)] += q; q = metal(812, .150, 1.); m[d:d+len(q)] += q
    y = fftconvolve(m, kutu())[:N]; y = sosfilt(butter(1, 5200, 'lowpass', fs=SR, output='sos'), y); y = y/np.abs(y).max()*.9+g*.55; y = sosfilt(butter(2, 95, 'highpass', fs=SR, output='sos'), y); y *= np.minimum(1, (N-np.arange(N))/(.2*SR)); y = np.tanh(y/np.abs(y).max()*1.25)*.86
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', sys.argv[3]], input=y.tobytes()); print(sys.argv[3], round(np.abs(y).max(), 2))
