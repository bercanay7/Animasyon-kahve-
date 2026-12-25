"""Kapaklar: python kapak.py A|B|C cikti.jpg (1280x720)"""
import sys; from ortak import *; from s_d import R9, R9B, SAC9
BB = skia.Typeface.MakeFromFile(os.path.dirname(os.path.abspath(__file__))+'/../../truva/font/bebas.ttf')
def iri(v, s, x, y, boy, renk='FFF6DC', w=34, orta=False):
    f = skia.Font(BB, boy); g = f.textToGlyphs(s); W_ = f.getWidths(g); q = skia.Path(); xx = 0.
    for a, b in zip(g, W_):
        p = f.getPath(a)
        if p: q.addPath(p, xx, 0)
        xx += b
    q.offset(x-(xx/2 if orta else 0), y); v.K.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kClear, Style=skia.Paint.kStroke_Style, StrokeWidth=w))
    v.C.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, Color=R('050506'))); v.C.drawPath(q, skia.Paint(AntiAlias=True, Color=R(renk))); return xx
def A():
    v = Vit(); v.koy(gokyuzu(14, 1960, 1120, KOBALT, 1, 30), 0, 0); v.kur = 13
    with v.yer(1330, 470+792*1.72, 1.72): kavalci(v, 2.2, goz=(-.75, .1), ac=.3)
    q = egri(FARE_B.tolist(), True, .3)
    with v.yer(480, 800, 3.7): v.kur = 5; v.cam(q, 'FFFFFF', 6, 1, oyna=0); v.boya(elips(62, -8, 5), 255)
    iri(v, 'FARE?', 60, 500, 520, SARI, 40)
    return v, [(1350, 420, 460, .5), (500, 820, 300, .9)]
def B_():
    v = Vit(); v.koy(gokyuzu(14, 1960, 1120, GECE, 1, 30), 0, 0); n = 5; x0, w = 760, 250; sr = [4, 5, 1, 0, 6]
    P_ = [[(1310+(i-2.5)*k, y) for k, y in ((60, 250), (150, 470), (232, 760), (262, 1130))] for i in range(6)]
    for i in range(5): c = R9[sr[i]]; q = egri([ara(P_[i], j/8) for j in range(9)]+[ara(P_[i+1], j/8) for j in range(8, -1, -1)], True, .5); v.cam(q, c, 17, 10+i, yon=0); bezekli(v, q, .5, al=.5)
    for i in range(5):
        j = sr[i]
        with v.yer(1310+(i-2)*243, 800+(i % 2)*50, 1.12): yuz(v, SAC9[j], ten=TEN, agiz='sas' if i % 2 else 'kapali', goz=(-.5, 0), kur=10, cocuk=True, sacbicim='uzun' if j % 2 else 'kase', tohum=j+3)
    with v.yer(1310, 300, 1.62): v.kur = 9; yuz(v, SARI, agiz='kapali', goz=(-.7, .1), kur=9, tohum=140); v.cam(egri([(-104, -62), (-88, -120), (-60, -176), (-108, -206), (-150, -214), (-120, -238), (-40, -236), (40, -176), (98, -66), (0, -86)], True, .6), YAKUT, 9, 150); v.cam(egri([(-60, -176), (-20, -196), (12, -200), (44, -160), (70, -112), (20, -132), (-50, -128), (-80, -118)], True, .4), ZUMRUT, 8, 151); v.cam(egri([(-126, -48), (-120, -78), (0, -104), (112, -78), (120, -50), (0, -74)], True, .6), AK, 8, 152); v.cam(egri([(-130, 118), (-70, 92), (0, 108), (70, 92), (134, 118), (110, 176), (50, 150), (0, 182), (-50, 150), (-110, 176)], True, .4), KEHRI, 9, 130)
    iri(v, '130', 60, 470, 470, SARI, 40); iri(v, 'ÇOCUK', 66, 740, 268); iri(v, 'KAYIP', 66, 990, 268)
    return v, [(1310, 640, 560, .55)]
if __name__ == '__main__':
    v, o = dict(A=B_, B=A)[sys.argv[1]](); im = isik(v, 2., E=1.3, odak=o, bulut=.12); im = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA) if OLC >= .66 else im; im = cv2.addWeighted(im, 1.25, cv2.GaussianBlur(im, (0, 0), 1.2), -.25, 0); cv2.imwrite(sys.argv[2], im, [1, 94])
