"""Nesne sesleri gerçek kayıttan: indirir, taban gürültüsünü ayıklar, keser. python kayit.py [KLASOR] → KLASOR/kesit.npz (48 kHz, tek kanal)
Kaynak: archive.org, USC Cinema / Sunset Editorial ses arşivi, CC0 1.0 (kamuya bırakılmış). Ham ses depoya girmez; bu betik aynısını yeniden üretir. Künye: ../VARLIKLAR.md
Neden: hesapla üretilen perde, kaşık, soluk, adım, kâğıt tek başına dinletilince tanınmadı (etiketiyle bile 10 üzerinden 0–3), gerçek kayıt 8–10 aldı. Hesapla kalanlar aynı sınavda öne geçenler: kılıç, ok, halıya düşen tahta."""
import sys, os, subprocess, urllib.request, urllib.parse, numpy as np
SR = 48000; A = 'https://archive.org/download/'; YER = os.environ.get('KAYIT') or os.path.expanduser('~/.cache/zaman-kuryesi/sehzade-mustafa')
R = 'Red_Library_'; F = R+'Foley_Props_'; H = R+'Animals_Horses_'
KES = {  # ad: (arşiv, dosya, alttan kesim Hz, [(baş, son[, vuruşun anı])])
 'perde': (F+'3', 'R24-18-Tent or Tarp Whoosh', 150, [(4.30, 5.95, 4.33)]),
 'soluk': (H+'1', 'R13-04-Horse Snort', 90, [(.62, 1.80)]),
 'soluk3': (H+'1', 'R13-33-Horse Breath and Snort', 90, [(20.05, 21.05)]),
 'kasik': (F+'1', 'R16-12-Wooden Spoon and Bowl', 110, [(10.26, 10.62, 10.285), (17.02, 17.48, 17.05), (21.52, 22.0, 21.55), (3.0, 3.30, 3.02), (19.0, 19.42, 19.06), (20.31, 20.72, 20.35), (6.0, 6.27, 6.02), (21.0, 21.34, 21.02)]),
 'kirik': (F+'4', 'R27-08-Snap and Break Large Stick or Limb', 90, [(3.18, 3.72, 3.26)]),
 'kirik2': (F+'4', 'R27-09-Sticks or Bones Break', 110, [(2.04, 2.50, 2.13), (4.93, 5.40, 5.02)]),
 'catir': (F+'4', 'R27-09-Sticks or Bones Break', 200, [(1.73, 1.90, 1.755), (4.0, 4.16, 4.03), (2.70, 2.90, 2.745)]),
 'kapi': ('GOLD_TAPE_31_Doors', 'G31-05-Wooden Door Slam', 45, [(3.05, 4.15), (5.90, 6.95)]),
 'kar': (R+'Footsteps_2', 'R10-45-Footsteps in Snow or Outdoor Terrain', 90, [(8.88, 9.30), (9.60, 10.12), (10.36, 10.86), (7.35, 7.80), (8.10, 8.55), (6.60, 7.05), (3.78, 4.18), (2.26, 2.66), (12.48, 12.86), (23.20, 23.58), (28.55, 28.92), (29.04, 29.42), (26.28, 26.70)]),
 'kalem': (F+'1', 'R09-64-Pen or Tape Scratches', 500, [(.93, 2.82), (3.26, 3.47)]),
 'kanat': ('SSE_Library_BIRDS', 'MISC/BIRDMisc-WINGS_Birds lightly flying and chirping_CS_USC', 120, [(28.55, 29.62), (8.02, 9.25)]),
 'kagit': (F+'2', 'R19-10-Sheet of Paper Movement and Crumple', 180, [(12.27, 14.50), (3.15, 4.75)]),
 'sayfa': (F+'2', 'R19-10-Sheet of Paper Movement and Crumple', 180, [(3.15, 4.02)]),
 'kagit2': (F+'2', 'R17-42-Paper Rattling', 180, [(2.15, 3.70)]),
 'kumas': (F+'2', 'R18-05-Put On and Take Off Coat', 70, [(14.20, 16.65)]),
 'kus': (R+'Animals_Birds', 'R01-24-Birds Chirping Outside', 1500, [(2.0, 3.45), (3.65, 4.55), (4.75, 5.60), (5.55, 6.60), (6.25, 7.20), (8.85, 9.35), (9.45, 10.30), (12.85, 13.35), (13.85, 15.35), (17.60, 18.85), (18.80, 20.50), (20.45, 21.70)]),
 'cik': (R+'Animals_Birds', 'R01-24-Birds Chirping Outside', 1500, [(10.38, 11.30), (11.35, 12.45)]),
 'kumru': (R+'Animals_Birds', 'R01-28-Pigeon Coos', 150, [(.72, 3.0), (5.90, 8.05), (8.58, 10.45)]),
 'dortnal': ('GOLD_TAPE_38_Horses', 'G38-01-Horse Gallops', 60, [(9.0, 16.0)]),
 'gece': ('GOLD_TAPE_16_17_18_Ambience', 'G16-07-Crickets Near and Far', 300, [(84.0, 112.0), (16.0, 44.0)]),
 'surgu': (R+'Doors', 'R30-22-Wood Door Hardware Variety', 90, [(16.48, 17.35), (12.58, 13.15)]),
 'kase': (F+'2', 'R19-11-Set Cup Down on Table', 70, [(5.50, 6.25, 5.60), (7.27, 7.72, 7.33)]),
 'deri': (F+'1', 'R10-12-Heavy Leather and Wood Foley', 150, [(11.18, 11.92)]),
 'ugultu': ('GOLD_TAPE_28_29_30_Crowds', 'G28-05-Low Murmuring Crowd', 120, [(6.0, 28.0)]),
 'yuru': (H+'1', 'R13-16-Soft Hoof Sounds', 70, [(15.05, 19.85)]),
 'esele': (H+'1', 'R13-06-Horse Pawing', 70, [(3.45, 4.75, 3.64), (11.70, 12.70, 11.76)]),
 'hali': (R+'Footsteps_4', 'R19-07-Footsteps on wood with Leather', 45, [(q-.005, q+.415, q) for q in (5.42, 6.36, 7.38, 13.35, 14.55, 15.63, 16.70)]),
 'kilim': (R+'Footsteps_4', 'R30-17-Slow Hard Footsteps in Small Room', 45, [(q-.005, q+.415, q) for q in (12.65, 13.68, 14.72, 15.75, 8.62)]),
 'bez': (F+'5', 'R27-32-Heavy Cloth Fluttering or Torch', 70, [(9.60, 11.00)]),
 'cek': (F+'3', 'R22-37-Wooden Drawer Slide and Close', 70, [(11.20, 12.45, 11.24)]),
 'muhur': (F+'2', 'R19-11-Set Cup Down on Table', 70, [(3.85, 4.35, 3.955)])}
SUZ = {'gece': None, 'ugultu': None, 'kus': (1.2, .34), 'cik': (1.2, .34)}          # sürekli ve ince seslerde taban ayıklama az ya da hiç: fazlası teneke gibi çınlıyor
def oku(ham, ars, dosya):
    """Kaydı indirir (bir kez) ve tek kanal okur."""
    h = os.path.join(ham, dosya.split('/')[-1].replace(' ', '_')+'.flac')
    if not os.path.exists(h): v = urllib.request.urlopen(urllib.request.Request(A+ars+'/'+urllib.parse.quote(dosya+'.flac'), headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read(); open(h, 'wb').write(v)
    return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', h, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').astype(float)
def temiz(x, kat=1.6, dip=.10):
    """Taban gürültüsü ayıklanır: her frekansın en sessiz anları ölçü alınır."""
    from scipy.signal import stft, istft
    f, t, Z = stft(x, SR, nperseg=2048, noverlap=1536); M = np.abs(Z); e = M.sum(0); s = np.argsort(e); k = s[int(.02*len(e)):max(int(.02*len(e))+4, int(.12*len(e)))]; N = np.sqrt((M[:, k]**2).mean(1))[:, None]; G = np.clip(1-kat*N**2/(M**2+1e-20), dip**2, 1)**.5
    G = np.minimum(1, np.apply_along_axis(lambda v: np.convolve(v, np.ones(3)/3, 'same'), 0, G)); return istft(Z*G, SR, nperseg=2048, noverlap=1536)[1][:len(x)]
def duzey(x, h=.05):
    """Kulağın duyduğu güç (BS.1770 ağırlığı): sesin sustuğu yerler sayılmaz."""
    from scipy.signal import lfilter
    for b, a in (([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585]), ([1., -2., 1.], [1, -1.99004745483398, .99007225036621])): x = lfilter(b, a, x)
    n = int(h*SR); y = np.pad(x, (0, -len(x) % n))**2; y = y.reshape(-1, n).mean(1); return float(np.sqrt(y[y > y.max()*.05].mean()))
def kes(x, t0, t1, alt, vur=None):
    """Kesit: gövdesi aynı düzeye getirilir; döner: (ses, vuruşun kesit içindeki yeri, örnek)."""
    from scipy.signal import butter, sosfiltfilt
    y = sosfiltfilt(butter(3, alt, 'high', fs=SR, output='sos'), x[int(t0*SR):int(t1*SR)]); i = int(.008*SR); j = int(min(.16, .24*(t1-t0))*SR); y[:i] *= np.linspace(0, 1, i); y[-j:] *= np.linspace(1, 0, j)**1.5; return (y*.1/duzey(y)).astype(np.float32), int(round(((vur or t0)-t0)*SR))
if __name__ == '__main__':
    yer = sys.argv[1] if len(sys.argv) > 1 else YER; ham = os.path.join(yer, 'ham'); os.makedirs(ham, exist_ok=True); T = {}; C = {}
    for ad, (ars, dosya, alt, L) in KES.items():
        z = SUZ.get(ad, (1.6, .10)); a = (dosya, z)
        if a not in T: T[a] = temiz(oku(ham, ars, dosya), *z) if z else oku(ham, ars, dosya)
        for i, q in enumerate(L): C[f'{ad}:{i:02d}'], C[f'{ad}:{i:02d}:v'] = kes(T[a], q[0], q[1], alt, q[2] if len(q) > 2 else None)
        print(ad, len(L), 'kesit', flush=True)
    np.savez(os.path.join(yer, 'kesit.npz'), **C)
_K = {}
def al(ad):
    """[(ses, vuruşun yeri)]: o adın bütün kesitleri."""
    if not _K:
        f = os.path.join(YER, 'kesit.npz')
        if not os.path.exists(f): raise SystemExit(f'gerçek ses kesitleri yok: {f}\n  önce: python {os.path.abspath(__file__)}')
        z = np.load(f)
        for k in z.files:
            if k.count(':') == 1: _K.setdefault(k.split(':')[0], []).append((z[k], int(z[k+':v'])))
    return _K[ad]
