"""Musa'nın beyleri: J10'dan J20'ye kadar aynı yüzler. Boş yer: gidenin teyelli dış çizgisi."""
from ortak import *
from s_j import BEY
def _k(yk, kaf, tepe): return dict(y=yk, sar=dict(en=118, boy=84, col=rgb('f0e6d0'), tepe=tepe, tepeh=46, n=5), kaf=kaf, kusak=HARDAL)
for i_, (_, _, _, k_) in enumerate(BEY): KIM['bey%d' % i_] = _k(k_['yk'], k_['kaf'], k_['sar'])
for i_, (kf_, tp_, sk_, st_, sb_, tn_, en_, bu_) in enumerate((('2f5a7a', 'c98a2e', '3a2a20', 'top', .5, 'd2a07a', 1.05, 1.1), ('7a5a2a', '7a2a34', '7a6a5a', 'uzun', .6, 'b98058', .92, 1.3), ('5a6a3a', '3a4a7a', '1f1612', 'kisa', .5, 'e0b48c', 1.1, .85))): KIM['bey%d' % (i_+3)] = _k(dict(sakal=rgb(sk_), sakalt=st_, sboy=sb_, biyik=1.1, ten=rgb(tn_), en=en_, burun=bu_, tohum=131+i_), rgb(kf_), rgb(tp_))
def bos_yer(b, x, y, s, u=1., col=rgb('f0dfb4'), uz=430, kal=1.):
    """Oturanın dış çizgisi, yalnız teyel."""
    if u <= .01: return
    b.save(); b.tasi(x, y); b.olc(s); b.kat(min(1, u)) if u < 1 else b.save(); P = egri([(-262, uz, 's'), (-250, 230), (-190, 132), (-78, 84), (-66, 34), (-78, -30), (-104, -76), (-72, -140), (0, -178), (72, -140), (104, -76), (78, -30), (66, 34), (78, 84), (190, 132), (250, 230), (262, uz, 's')], False); b.dikis(P, SIYAH, 20*kal, 15*kal, 11*kal, .35, .8); b.dikis(P, col, 20*kal, 15*kal, 7.5*kal, 1., 2.6); b.restore(); b.restore()
def bey(b, kim, x, y, s, yon, t, renk_=None, a=0., **k):
    """Beyi başka bir kaftan rengiyle çizebilir."""
    K = KIM[kim]; e = K['kaf']
    if renk_ is not None: K['kaf'] = renk_
    try: yarim(b, kim, x, y+3*math.sin(t*1.4+x), s, yon, a, uz=520, **k)
    finally: K['kaf'] = e
def _genis(b):
    """Musa'nın otağı, uzun duvar: 1536'lık dilimler yan yana."""
    from s_j import _j_oda
    for i in range(4): b.save(); b.tasi(1536*i, 0); b.kirp(dik(0, -10, 1537, 1090)); _j_oda(b); b.restore()
    from mekan import sacakli
    b.parca(dik(-60, -60, 6204, 104), kar(rgb('3a4a3c'), SIYAH, .15), 'kadife', 0, 1, 0); sacakli(b, 92, 62, 44, kar(rgb('3a4a3c'), SIYAH, .15), x0=-80, x1=6224)
def oda(b):
    from s_e1 import gen
    b.parca(dik(-2400, -1000, 4300, 6), rgb('241d1a'), 'kadife', 0, 1, 0); b.parca(dik(-2400, 1070, 4300, 2200), rgb('2a1216'), 'kece', 0, 1, 0); gen(b, 'uzunoda', _genis, 6144, 1080, .9, -1536*1.375, 0)
ATLI_P = [(-150, 0), (-140, -120), (-190, -90), (-176, -210), (-120, -262), (-66, -262), (-70, -400), (-30, -440), (-56, -500), (-22, -590), (20, -500), (4, -440), (46, -404), (110, -350), (150, -400), (206, -420), (276, -330), (240, -300), (190, -300), (160, -200), (150, -90), (160, 0)]
def bos_atli(b, x, y, s, yon, u, col=rgb('f0dfb4')):
    """Yerinde olmayan atlının teyelli dış çizgisi."""
    if u <= .01: return
    b.save(); b.tasi(x, y); b.olc(s*yon, s); b.kat(min(1, u)) if u < 1 else b.save(); P = egri(ATLI_P, False); [b.dikis(q, c, 24, 18, w, a, 2.) for q in (P, yol([(-96, 0), (-70, -120), (60, -120), (104, 0)])) for c, w, a in ((SIYAH, 12, .3), (col, 8, 1.))]; b.restore(); b.restore()
_KEP = lambda c: kulah(c, -4, -44, rgb('7a5c40'), rgb('5a4230'), uc=.50, en=112)
KIM['musak'] = dict(KIM['musa'], sar=None, bas=lambda c: (c.save(), c.tasi(0, -15), c.parca(egri([(-88, -34, 's'), (0, -58), (88, -34, 's'), (84, -8, 's'), (0, -26), (-84, -8, 's')]), MUS, 'bez', 16, 12, 10), _KEP(c), c.restore()), kaf=rgb('6b523c'), kusak=rgb('4a3a2e'))
KIM['saruca'] = dict(y=dict(sakal=rgb('4a3a30'), sakalt='yok', sboy=.4, biyik=.8, ten=rgb('d2a47c'), en=.86, burun=1.15, goz=.95, tohum=77), bas=lambda c: (c.parca(egri([(-84, -26, 's'), (-70, -92), (0, -122), (70, -92), (84, -26, 's'), (0, -46)]), rgb('8e3b46'), 'kadife', 18, 22, 16), [c.dikis(egri([(-60+30*i, -40), (-40+20*i, -108)], False), KEMIK, 9, 7, 3) for i in range(5)]), kaf=rgb('a99a80'), kusak=rgb('6a4a5a'))
