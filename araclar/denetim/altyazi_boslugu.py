"""Altyazı ekranda yokken konuşma var mı: python3 araclar/denetim/altyazi_boslugu.py ALTYAZI.srt ANLATIM.wav [--en_az .12]
ANLATIM: yalnız konuşan sesin izi, filmin son zaman çizgisinde (müziksiz; müzikli ses verilirse sonuç geçersizdir).
Sözün ortasında kaybolan ya da geç gelen öbeği bulur. teslim_denetimi.py cümlenin yalnız son öbeğine baktığı için aradaki öbeği görmez
(Truva, 24 Aralık 2026: bitiş 338,9999 sn yuvarlanırken 5:39 yerine 5:38 yazılmış, yazı bir saniye erken kapanmıştı)."""
import re, subprocess, sys
import numpy as np
srt, ses = sys.argv[1:3]; EN = float(sys.argv[sys.argv.index('--en_az')+1]) if '--en_az' in sys.argv else .12
sn = lambda x: sum(float(a)*b for a, b in zip(x.replace(',', '.').split(':'), (3600, 60, 1)))
Q = [(sn(a), sn(b), x) for a, b, x in re.findall(r'(\d\d:\d\d:\d\d,\d{3}) --> (\d\d:\d\d:\d\d,\d{3})[^\n]*\n(.*?)(?:\n\s*\n|\Z)', open(srt, encoding='utf-8-sig').read().replace('\r', ''), re.S)]
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', ses, '-vn', '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); H = 80; n = len(v)//H      # 10 ms'lik dilim
if not n or not Q: sys.exit('ses ya da altyazı okunamadı')
db = 20*np.log10(np.convolve(np.sqrt((v[:n*H].reshape(n, H)**2).mean(1)), np.ones(3)/3, 'same')+1e-9); konus = db > np.percentile(db, 95)-24; kap = np.zeros(n, bool)
for a, b, x in Q:
    if re.sub(r'\[[^\]]*\]', '', x).strip(): kap[int(a*100):int(b*100)+1] = True      # yalnız [ses notu] olan öbek konuşma sayılmaz
acik = konus & ~kap; L = []; i = 0
while i < n:
    if acik[i]:
        j = i
        while j+1 < n and acik[j+1:j+6].any(): j += 1
        if (j-i+1)/100 >= EN: L.append((i/100, (j-i+1)/100))
        i = j+1
    else: i += 1
print(f'{len(Q)} öbek, {konus.sum()/100:.0f} sn konuşma; altyazısız kalan toplam {acik.sum()/100:.2f} sn, {len(L)} açık')
for t, d in L[:30]: print(f'  {int(t//60)}:{t%60:05.2f}  {d:.2f} sn')
sys.exit(1 if L else 0)
