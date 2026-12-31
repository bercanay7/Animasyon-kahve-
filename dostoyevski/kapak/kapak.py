"""Kapaklar. python kapak.py A|B|C cikti.jpg [S]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from s_l import *; from s_k import *; from s_f import *; from s_i import *; from meydan import gbust, gomlekli, meydan_arka, direk; import cv2
FIL = rgb('f7efdf'); KIR = rgb('ff4a2c'); SAR = rgb('ffc64a')
def metin(b, m, x, y, boy, c=FIL, sag=False):
    f1, f0 = [skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, 'font', n)), boy) for n in ('Bebas0.ttf', 'Bebas1.ttf')]; q = x; P = []
    for ch in m:
        f = f1 if f1.textToGlyphs(ch)[0] or ch == ' ' else f0; g = f.textToGlyphs(ch); p = f.getPath(g[0]); w = f.getWidths(g)[0]
        if p is not None and ch != ' ': r = skia.Path(p); r.offset(q, y); P.append(r)
        q += w+boy*.012
    if sag: [p.offset(x-q, 0) for p in P]
    t = topla(P); g = skia.Path(t); g.offset(boy*.02, boy*.035); b.sis(g, (4, 2, 8), .95, boy*.05); b.sis(t, (4, 2, 8), .8, boy*.09); b.boya(t, c, doku=None, h=0); return q-x
def gom(b, x, y, s, yon, k, **q):
    """Kapakta gömlek: arkasındaki başlık küçük boyda kapüşonlu kazak gibi okunuyordu; burada yırtmaçlı yaka ve bağcık."""
    bust(b, x, y, s, yon, KETEN, KETEN, None, KISI[k]['ten'], yaka='gomlek', uz=900); b.save(); b.tasi(x, y); b.olc(s*yon, s)
    T0, T1, T2, T3 = KISI[k]['ten']; v = egri([(-44, 150, 's'), (-26, 168), (6, 178), (40, 166), (54, 146, 's'), (34, 204), (10, 262, 's'), (-20, 206)]); b.boya(v, kar(T1, T2, .2), h=0, kab=0, doku=None); b.save(); b.kirp(v); b.sis(egri([(-60, 140), (0, 186), (64, 138), (60, 176), (4, 208), (-56, 180)]), kar(T0, T1, .2), .7, 8); b.restore()
    [b.boya(egri(P), rgb('f8f2ea'), h=6, kab=12, doku='duz') for P in ([(-46, 146, 's'), (-24, 204), (8, 264, 's'), (-26, 236), (-62, 190), (-70, 158)], [(56, 142, 's'), (38, 202), (12, 264, 's'), (44, 236), (76, 186), (74, 152)])]
    L_ = rgb('6a5c60'); [b.cizgi(egri([(-22+9*q, 206+20*q), (28-7*q, 214+20*q)], False), L_, 3.6) for q in range(2)]; b.cizgi(egri([(24, 214), (-6, 228)], False), L_, 3.6); b.cizgi(egri([(-24, 206), (-52, 226), (-46, 290)], False), L_, 3.6); b.cizgi(egri([(30, 214), (58, 236), (50, 300)], False), L_, 3.6); b.restore()
def A(S):
    """Çerçevenin teli beşte bire inmiş; beyaz gömlekli adam bize bakar."""
    b = Lake(S); arka_s(b, 3., 1260, 420, 1.7, kub=-900, gx=-900); b.sis(dik(-60, -60, 1180, H+60), (8, 8, 26), .72, 160); X = 1530
    [(direk(b, 930+125*i, 1010, 1.75)) for i in range(3)]; gom(b, X, 560, 2.05, -1, 'dos'); bas_(b, X-10, 566, 2.05, -1, .02, 'dos', golge=.18, isik=1, goz=1.12, bak=(-.15, -.05), kas=.75, agiz=.06); b.isik(daire(X+170, 470, 240, 330), (255, 180, 90), .28, 110)
    kar_yag(b, 5., 90, 47, 40, (3, 9), -20, .9); metin(b, '5 DAKİKA', 80, 490, 400, SAR); metin(b, 'KALDI', 80, 880, 420); cerceve(b, .2, 1., 22); return b, dict(ASKER_L, kr=(1.12, 1.0, .86), ort=(.40, .42, .54))
def B(S):
    """Söz veren genç, on yedi yıl sonraki yaşlı; arada dökülen altın dakikalar."""
    b = Lake(S); b.boya(tum(), LAKE, doku='duz'); b.sis(daire(960, 560, 900, 520), rgb('43201a'), .9, 200); X1, X2 = 420, 1500
    gom(b, X1, 640, 1.85, 1, 'dos'); bas_(b, X1+10, 646, 1.85, 1, -.02, 'dos', golge=.2, goz=1.1, bak=(.7, -.2), kas=.5)
    bust(b, X2, 640, 1.85, -1, CEKETY, SUT, None, KISI['yasli']['ten'], uz=900); bas_(b, X2-10, 646, 1.85, -1, .10, 'yasli', golge=.3, goz=.75, bak=(.4, .7), kas=.4)
    x, y, R = 960, 690, 210; b.isik(daire(x, y, R*1.7, R*1.7), (255, 176, 80), .5, 120); b.sis(daire(x+12, y+20, R, R), (0, 0, 0), .6, 20); b.boya(daire(x, y, R), LAKE, h=10, kab=30, doku='duz'); b.altin(daire(x, y, R), 16); b.altin(daire(x, y, R-26), 3, .7)      # beş dakikanın saati: dördü gitmiş, biri duruyor
    for i in range(60): a = i*math.pi/30; r0 = R-(62 if i % 5 == 0 else 46); b.altin(kalem([(x+r0*math.sin(a), y-r0*math.cos(a)), (x+(R-34)*math.sin(a), y-(R-34)*math.cos(a))], 9 if i % 5 == 0 else 3, 9 if i % 5 == 0 else 3), dolu=True)
    a5 = [-math.pi/6*u/24 for u in range(25)]; b.altin(topla([skia.Path()]) if False else egri([(x, y)]+[(x+(R-72)*math.sin(a), y-(R-72)*math.cos(a)) for a in a5]), dolu=True, h=6); b.altin(kalem([(x, y), (x, y-R+66)], 20, 7), dolu=True, h=8); b.altin(kalem([(x, y), (x-(R-84)*math.sin(math.pi/6), y-(R-84)*math.cos(math.pi/6))], 15, 6), dolu=True, h=8); b.altin(daire(x, y, 17), dolu=True, h=10)
    metin(b, 'SÖZÜNÜ TUTTU MU?', 200, 300, 250, SAR) if False else (metin(b, 'SÖZÜNÜ', 190, 270, 262), metin(b, 'TUTTU MU?', 860, 270, 262, SAR)); cerceve(b); return b, dict(MASA_L, noktalar=[(960, 690, 260, 1100, (1.5, 1.05, .5))])
def C(S):
    """Sırada biri sonunu biliyor."""
    b = Lake(S); arka_s(b, 3., 1080, 500, 1.6, kub=-900, gx=-900); b.sis(dik(-60, -60, W+60, 520), (8, 8, 26), .7, 140)
    for i, (x, k, s, g) in enumerate(((250, 'durov', 1.15, .7), (640, 'ple', 1.15, .7), (1060, 'dos', 1.2, .8), (1560, 'kas', 1.75, 0.))):
        y = 830 if i < 3 else 690; gom(b, x, y, s, 1 if i < 3 else -1, k); bas_(b, x+5, y+4, s, 1 if i < 3 else -1, .03, k, golge=.15 if i < 3 else .1, goz=.8 if i < 3 else .92, bak=(.3, .6) if i < 3 else (.8, .1), kas=.2 if i < 3 else .4, agiz=0 if i < 3 else .06)
        if i < 3: b.sis(daire(x, y+60, 300, 420), (96, 108, 158), .46, 80)
    b.isik(daire(1600, 660, 260, 330), (255, 186, 90), .34, 110); kar_yag(b, 5., 90, 47, 40, (3, 8), -20, .9); metin(b, 'BİRİ', 90, 318, 300, SAR); metin(b, 'BİLİYORDU', 90, 600, 320) ; cerceve(b); return b, dict(ASKER_L)
if __name__ == '__main__':
    S = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; b, L = {'A': A, 'B': B, 'C': C}[sys.argv[1]](S); im = np.ascontiguousarray(isla(b, **L))[..., ::-1]; cv2.imwrite(sys.argv[2], im, [1, 94])
