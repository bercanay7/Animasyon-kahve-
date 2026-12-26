"""Kapaklar. python kapak.py A|B|hepsi -> ../kapak/kapak_A.jpg (1280x720)"""
import os, sys; os.environ['OLC'] = '1'
from sahne import *; from donus import *; import s_i, s_ab, film
BB = skia.Typeface.MakeFromFile([os.path.join(d, f) for d, _, F in os.walk(os.path.dirname(os.path.abspath(__file__))+'/../..') for f in F if 'ebas' in f and f.endswith('.ttf') and 'node_modules' not in d][0])
FIL = (243, 234, 215); ALT = (255, 176, 58)
def yazi(im, L, x, y, boy, ara=.93):
    """L: [(satır, renk)]; koyu yumuşak gölge, tek vurgu"""
    s = skia.Surface(1920, 1080); c = s.getCanvas(); c.clear(0); f = skia.Font(BB, boy); f.setSubpixel(True)
    for i, (q, r) in enumerate(L): c.drawString(q, x, y+i*boy*ara, f, skia.Paint(AntiAlias=True, Color=skia.Color(*r)))
    a = s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType).astype(f32); m = a[..., 3:]/255; g = cv2.GaussianBlur(m[..., 0], (0, 0), 26)[..., None]; g2 = cv2.GaussianBlur(m[..., 0], (0, 0), 7)[..., None]; im = im.astype(f32)*(1-np.clip(g*.75+g2*.55, 0, .88)); return np.clip(im*(1-m)+a[..., 2::-1]*m, 0, 255).astype(np.uint8)
def A():
    k = kam(0., [(0., dict(pitch=-3.6, yaw=-15., f=1.92, dz=24))], 0.); T = Tuval(); kadin(T, k, 299., Y=SY, kirp=0., gul=.05, don=-.10, bak=(0, 0), kas=.25, isik=1.2)
    kilic(T, y=-14, x=-310, cik=360, isik=1.35); [parmaklar(T, s, y=-14, isik=1.25, t=299.) for s in (-1, 1)]; im = birles(k, T, bosta(k, 299., 1.), None, .95, t=299.); im = np.clip(255*(im.astype(f32)/255)**.86, 0, 255).astype(np.uint8); return yazi(im, [('BİTİRSE', FIL), ('ÖLECEKTİ', ALT)], 70, 330, 325)
def B():
    ka = s_ab.kam; s_ab.kam = lambda t, K, sal=1.: (lambda d: Kamera(**{**d, 'yaw': d.get('yaw', 0)-11., 'f': d.get('f', 1.)*.92}))(anahtar(t, K))
    try: im = film.kare(s_ab.KAL+1.15)
    finally: s_ab.kam = ka
    return yazi(im, [('DEVAMI', FIL), ('YARIN', ALT)], 70, 330, 325)
if __name__ == '__main__':
    os.makedirs('../kapak', exist_ok=True)
    for ad in ('AB' if sys.argv[1:] in ([], ['hepsi']) else sys.argv[1]): im = cv2.resize(dict(A=A, B=B)[ad](), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(f'../kapak/kapak_{ad}.jpg', im, [1, 94]); cv2.imwrite(f'/tmp/claude-0/s/591165240433/scratchpad/dk/kucuk_{ad}.jpg', cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA))
