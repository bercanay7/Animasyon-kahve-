# python3 dune-mesihi/tools/ozet_yap.py [genislik] : kurgu/kareler/Pxx.jpg → kurgu/ozet.png (plan no + ölçek etiketli kontak sayfası)
import sys, os, glob, re
from PIL import Image, ImageDraw
K = os.path.join(os.path.dirname(__file__), '..', 'kurgu')
W = int(sys.argv[1]) if len(sys.argv) > 1 else 384
H = W * 9 // 16
olc = {}
for ln in open(os.path.join(os.path.dirname(__file__), '..', 'PLANLAR.md'), encoding='utf8'):
    m = re.match(r'\| (P\d+) \| (\w+) \| ([^|]+) \|', ln)
    if m: olc[m.group(1)] = (m.group(2), m.group(3).strip())
fs = sorted(f for f in glob.glob(os.path.join(K, 'kareler', 'P*.jpg')) if re.match(r'P\d+\.jpg$', os.path.basename(f)))
cols = 6; rows = (len(fs) + cols - 1) // cols
m = Image.new('RGB', (cols * (W + 6) + 6, rows * (H + 26) + 6), (20, 20, 20))
d = ImageDraw.Draw(m)
for i, f in enumerate(fs):
    pid = os.path.basename(f)[:-4]; x = 6 + (i % cols) * (W + 6); y = 6 + (i // cols) * (H + 26)
    m.paste(Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS), (x, y + 20))
    b, o = olc.get(pid, ('', ''))
    d.text((x, y + 4), f'{pid} {b} {o}', fill=(235, 225, 205))
m.save(os.path.join(K, 'ozet.png')); print(len(fs), m.size)
