"""İzleme dökümü (Fable'ın izleyici okuması için; Lale'deki araçtan, Sokrates'e uyarlandı ve genişletildi).
Son mp4'ten:
  - sayfa_XX.jpg: her ADIM saniyede bir kare + o anın altyazısı ve zaman damgası (5×4 hücre);
  - plan/<mmssd>_<id>.jpg: her planın ortasından tam boy kare (1280 px), planlar.md'deki başlangıç zamanlarıyla;
  - metin.txt: zamanlı metin (altyazı satırları);
  - saniye.tsv: saniye saniye hareket (ardışık karelerin ortalama mutlak farkı, 0–255) ve ses düzeyi (RMS dBFS).
Kullanım: python3 tools/izleme_dokumu.py film.mp4 çıktı_klasörü [adım=2]"""
import sys, os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mp4, out = sys.argv[1], sys.argv[2]; ADIM = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
os.makedirs(out, exist_ok=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
srt = open(os.path.join(ROOT, 'epiktetos.tr.srt'), encoding='utf-8').read().strip().split('\n\n')
def ts(x): h, m, s = x.replace(',', '.').split(':'); return int(h) * 3600 + int(m) * 60 + float(s)
def mmss(t): return '%d:%04.1f' % (int(t) // 60, t % 60)
subs = []
for b in srt:
    L = b.split('\n'); a, e = L[1].split(' --> '); subs.append((ts(a), ts(e), ' '.join(L[2:])))
def sub_at(t):
    for a, e, s in subs:
        if a <= t <= e + .3: return s
    return ''
with open(os.path.join(out, 'metin.txt'), 'w') as f:
    for a, e, s in subs: f.write(f'{mmss(a)}–{mmss(e)}  {s}\n')
# 1) sayfalar
tmp = os.path.join(out, '_k'); os.makedirs(tmp, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vf', f'fps=1/{ADIM},scale=384:216', os.path.join(tmp, 'k%04d.jpg')], check=True)
files = sorted(os.listdir(tmp))
fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13); fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
def wrap(s, n=52):
    w, L = s.split(), ['']
    for x in w:
        if len(L[-1]) + len(x) + 1 > n: L.append(x)
        else: L[-1] = (L[-1] + ' ' + x).strip()
    return L[:3]
CW, CH = 384, 216 + 62
for p in range(0, len(files), 20):
    pg = Image.new('RGB', (5 * (CW + 6), 4 * (CH + 6)), 'white'); d = ImageDraw.Draw(pg)
    for i, f in enumerate(files[p:p + 20]):
        t = (p + i) * ADIM
        X, Y = (i % 5) * (CW + 6), (i // 5) * (CH + 6)
        pg.paste(Image.open(os.path.join(tmp, f)), (X, Y))
        d.text((X + 4, Y + 219), mmss(t), fill=(170, 0, 0), font=fb)
        for k, l in enumerate(wrap(sub_at(t))): d.text((X + 70, Y + 219 + k * 15), l, fill=(20, 20, 20), font=fn)
    pg.save(os.path.join(out, 'sayfa_%02d.jpg' % (p // 20 + 1)), quality=84)
for f in files: os.remove(os.path.join(tmp, f))
os.rmdir(tmp)
# 2) plan kareleri (planlar.md tablosundaki başlangıçlar)
pl = []
for line in open(os.path.join(ROOT, 'planlar.md'), encoding='utf-8'):
    m = re.match(r'\|\s*(P\d{3}\w*)\s*\|\s*(\d+):(\d+(?:\.\d+)?)\s*\|', line)
    if m: pl.append((m.group(1), int(m.group(2)) * 60 + float(m.group(3)), line.split('|')[6].strip()))
pd = os.path.join(out, 'plan'); os.makedirs(pd, exist_ok=True)
with open(os.path.join(out, 'planlar.txt'), 'w') as f:
    for i, (pid, a, ne) in enumerate(pl):
        e = pl[i + 1][1] if i + 1 < len(pl) else dur
        t = min((a + e) / 2, dur - .1)
        name = '%dm%04.1fs_%s.jpg' % (int(t) // 60, t % 60, pid)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', mp4, '-frames:v', '1', '-vf', 'scale=1280:720', '-q:v', '3', os.path.join(pd, name)], check=True)
        f.write(f'{pid}\t{mmss(a)}–{mmss(e)}\t{e - a:.1f} sn\t{name}\t{ne}\n')
# 3) saniye saniye hareket ve ses
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', 'fps=4,scale=160:90,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(np.int16)
mot = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
au = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
with open(os.path.join(out, 'saniye.tsv'), 'w') as f:
    f.write('saniye\thareket\tses_dBFS\n')
    for s in range(int(dur)):
        m = mot[s * 4:(s + 1) * 4]; a = au[s * 8000:(s + 1) * 8000]
        f.write(f'{mmss(s)}\t{(m.max() if len(m) else 0):.2f}\t{20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-9):.1f}\n')
print('sayfa', (len(files) + 19) // 20, 'kare', len(files), 'plan', len(pl), 'süre', round(dur, 1))
