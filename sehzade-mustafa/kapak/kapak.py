"""Kapaklar. python kapak.py A|B|C cikti.jpg [S]"""
import sys, os; _Y = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_Y, '..', 'film')); os.environ.setdefault('NUMBA_NUM_THREADS', '2')
from s_g import *; from s_f import *; from s_f import _cadiri, _cadirb; from s_a import *; import cv2
FIL, KIZ = rgb('fbf3e2'), rgb('ffc24a'); FD = os.path.join(_Y, '..', '..', 'dostoyevski', 'film', 'font')
def metin(b, m, x, y, boy, c=FIL, koyu=(.95, .85)):
    f1, f0 = [skia.Font(skia.Typeface.MakeFromFile(os.path.join(FD, n)), boy) for n in ('Bebas0.ttf', 'Bebas1.ttf')]; q = x; T = skia.Path()
    for ch in m:
        f = f1 if f1.textToGlyphs(ch)[0] or ch == ' ' else f0; g = f.textToGlyphs(ch); p = f.getPath(g[0]); w = f.getWidths(g)[0]
        if p is not None and ch != ' ': r = skia.Path(p); r.offset(q, y); T.addPath(r)
        q += w+boy*.012
    G = skia.Path(T); G.offset(boy*.018, boy*.03); K = rgb('120a10'); b.yika(G, K, koyu[0], boy*.05); b.yika(T, K, koyu[1], boy*.10); b.boya(T, c); return q-x
def A(S):
    """Son perdenin önünde, arkası dönük. Perde yazıyla konuşur."""
    b = Tuval(S); b.boya(tum(), MUREKKEP); b.save(); b.tasi(-330, 0); b.olc(1.35); perde(b, -60, 1260, -60, 900, LAL, cintemani(LAL), .15, 0., 9, 1., w=6, tohum=7); b.restore(); b.save(); b.tasi(1310, 0); b.olc(1.1, 1.35); perde(b, 0, 700, -60, 900, LAL, cintemani(LAL), .15, 0., 7, 2., w=6, tohum=9); b.restore()
    b.yika(dik(-100, -100, 1180, H+100), rgb('1a0c12'), .74, 190); b.yika(dik(-100, 860, W+100, H+100), rgb('1a0c12'), .55, 90); isik_(b, 1440, 560, 720, rgb('ffdf9c'), .55); b.save(); b.tasi(1440, 640); b.olc(1.62); sirt(b, 0, 0, 1., alt='yok'); b.restore()
    metin(b, 'GİTME', 84, 720, 600); return b, dict(isik=1500, doy=1.)
def B(S):
    """Yüzü; çadırın bezine saplanmış, kâğıtlı ok."""
    b = Tuval(S); sakla(b, 'cadirb', _cadirb, 1.3); b.yika(dik(-100, -100, 1120, H+100), rgb('1a0c12'), .74, 220); b.yika(tum(), rgb('3a2430'), .30); isik_(b, 1520, 420, 760, rgb('ffdf9c'), .5)
    kisi(b, 1500, 500, 1.85, -1, 'mus', dict(bak=(.30, -.25), goz=1.12, kas=.55, gul=-.15, huz=.45, agiz=.05), egil=.05, golge=(50, 34, .5, 34))
    b.save(); b.tasi(96, 200); b.don(.10); ok_(b, 0, 0, 2.6, 1.); b.restore(); metin(b, 'HERKES', 84, 660, 400); metin(b, 'UYARDI', 84, 1030, 400, KIZ); return b, dict(isik=1500, doy=1.)
def C(S):
    """Çocuk ve kırdığı kaşık."""
    import s_a; o = s_a.kamera; s_a.kamera = lambda b, x, y, z, *q, **k: o(b, x-330, y-30, 1.32); b, L = kirma(kel('A06', 'Kırdı')+.18+.08, S); s_a.kamera = o
    b.yika(dik(-100, -100, 900, H+100), rgb('1a0c12'), .72, 200); metin(b, 'KUL MUL', 84, 560, 372); metin(b, 'BİLMEM', 84, 915, 372, KIZ); return b, dict(isik=1500, doy=1.)
if __name__ == '__main__':
    S = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; SAAT[0] = 0.; KIYAFET[0] = 'sonperde' if sys.argv[1] == 'A' else ''; b, L = {'A': A, 'B': B, 'C': C}[sys.argv[1]](S); im = np.ascontiguousarray(bas_(b, **L))[..., ::-1]; im = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA) if S >= .667 else im; cv2.imwrite(sys.argv[2], im, [1, 94])
