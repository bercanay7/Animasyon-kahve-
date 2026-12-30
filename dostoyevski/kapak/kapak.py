"""Kapaklar. python kapak.py A|B|C cikti.jpg [S]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from s_l import *; from s_k import *; from s_f import *; from s_i import *; from meydan import gbust, gomlekli, meydan_arka; import cv2
FIL = rgb('f7efdf'); KIR = rgb('ff4a2c'); SAR = rgb('ffc64a')
def metin(b, m, x, y, boy, c=FIL, sag=False):
    f1, f0 = [skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', n)), boy) for n in ('Bebas0.ttf', 'Bebas1.ttf')]; q = x; P = []
    for ch in m:
        f = f1 if f1.textToGlyphs(ch)[0] or ch == ' ' else f0; g = f.textToGlyphs(ch); p = f.getPath(g[0]); w = f.getWidths(g)[0]
        if p is not None and ch != ' ': r = skia.Path(p); r.offset(q, y); P.append(r)
        q += w+boy*.012
    if sag: [p.offset(x-q, 0) for p in P]
    t = topla(P); g = skia.Path(t); g.offset(boy*.02, boy*.035); b.sis(g, (4, 2, 8), .95, boy*.05); b.sis(t, (4, 2, 8), .8, boy*.09); b.boya(t, c, doku=None, h=0); return q-x
def A(S):
    """Çerçevenin teli beşte bire inmiş; beyaz gömlekli adam bize bakar."""
    b = Lake(S); arka_s(b, 3., 1260, 420, 1.7, kub=-900, gx=-900); b.sis(dik(-60, -60, 1180, H+60), (8, 8, 26), .72, 160); X = 1460
    gbust(b, X, 560, 2.05, -1, ten=KISI['dos']['ten'], uz=900); bas_(b, X-10, 566, 2.05, -1, .02, 'dos', golge=.18, isik=1, goz=1.12, bak=(-.15, -.05), kas=.75, agiz=.06); b.isik(daire(X+170, 470, 240, 330), (255, 180, 90), .28, 110)
    kar_yag(b, 5., 90, 47, 40, (3, 9), -20, .9); metin(b, '5 DAKİKA', 90, 500, 430, SAR); metin(b, 'KALDI', 90, 900, 430); cerceve(b, .2, 1., 22); return b, dict(ASKER_L, kr=(1.12, 1.0, .86), ort=(.40, .42, .54))
def B(S):
    """Söz veren genç, on yedi yıl sonraki yaşlı; arada dökülen altın dakikalar."""
    b = Lake(S); b.boya(tum(), LAKE, doku='duz'); b.sis(daire(960, 560, 900, 520), rgb('43201a'), .9, 200); X1, X2 = 420, 1500
    gbust(b, X1, 600, 1.85, 1, ten=KISI['dos']['ten'], uz=900); bas_(b, X1+10, 606, 1.85, 1, -.02, 'dos', golge=.2, goz=1.1, bak=(.7, -.2), kas=.5)
    bust(b, X2, 600, 1.85, -1, CEKETY, SUT, None, KISI['yasli']['ten'], uz=900); bas_(b, X2-10, 606, 1.85, -1, .10, 'yasli', golge=.3, goz=.75, bak=(.4, .7), kas=.4); r = rg(5, 5)
    for i in range(34): u = i/33; x, y = 960+r.uniform(-120, 120)*(.4+u), 420+660*u; R = r.uniform(24, 40); b.sis(daire(x+5, y+9, R, R*.8), (0, 0, 0), .5, 6); b.altin(daire(x, y, R, R*r.uniform(.45, .95)), dolu=True, h=10)
    metin(b, 'SÖZÜNÜ TUTTU MU?', 200, 300, 250, SAR) if False else (metin(b, 'SÖZÜNÜ', 190, 270, 262), metin(b, 'TUTTU MU?', 860, 270, 262, SAR)); cerceve(b); return b, dict(MASA_L, noktalar=[(960, 760, 260, 900, (1.2, .85, .42))])
def C(S):
    """Sırada biri sonunu biliyor."""
    b = Lake(S); arka_s(b, 3., 1080, 500, 1.6, kub=-900, gx=-900); b.sis(dik(-60, -60, W+60, 520), (8, 8, 26), .7, 140)
    for i, (x, k, s, g) in enumerate(((250, 'durov', 1.15, .7), (640, 'ple', 1.15, .7), (1060, 'dos', 1.2, .8), (1560, 'kas', 1.75, 0.))):
        y = 760 if i < 3 else 700; gbust(b, x, y, s, 1 if i < 3 else -1, ten=KISI[k]['ten'], uz=700); bas_(b, x+5, y+4, s, 1 if i < 3 else -1, .03, k, golge=.5 if i < 3 else .1, goz=.7 if i < 3 else 1.15, bak=(.3, .6) if i < 3 else (.95, .15), kas=.2 if i < 3 else .8, agiz=0 if i < 3 else .06)
        if i < 3: b.sis(daire(x, y+60, 300, 420), (10, 12, 34), .42, 80)
    b.isik(daire(1600, 660, 260, 330), (255, 186, 90), .34, 110); kar_yag(b, 5., 90, 47, 40, (3, 8), -20, .9); metin(b, 'BİRİ', 90, 300, 330, SAR); metin(b, 'BİLİYORDU', 90, 600, 330) ; cerceve(b); return b, dict(ASKER_L)
if __name__ == '__main__':
    S = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; b, L = {'A': A, 'B': B, 'C': C}[sys.argv[1]](S); im = np.ascontiguousarray(isla(b, **L))[..., ::-1]; cv2.imwrite(sys.argv[2], im, [1, 94])
