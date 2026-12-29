"""Bütün kadro: pilotta olmayan kişiler. Her kişinin yüzü, rengi, başlığı BURADA durur; sahne yeniden yazmaz.
İşaretler: Mustafa'nın gözü yeşildir (çocukken de), Yakub hep hafif gülümser, Schiltberger sarı saçlıdır."""
from mekan import *
def bork(c, tas=True, col=rgb('e9dfca'), kurk=rgb('4a2c1c'), en=92, uc=.80):
    kulah(c, -4, -62, col, kurk, uc=uc, en=en)
    if tas: c.parca(daire(18, -78, 13), ALTIN, 'sirma', 24, 9, 8); c.parca(daire(18, -78, 8), NAR, 'atlas', 30, 6, 6)
def sac(b, col=rgb('d9b060'), uz=1., perc=True, tohum=13, yan=True):
    """Baş önünde: yanlara inen saç ve kâhkül."""
    T = ton4(col)
    if yan: [(b.parca(egri([(z*52, -98), (z*96, -88), (z*(118), -20), (z*(112), 60*uz), (z*84, 96*uz), (z*78, 20), (z*70, -50)]), T[0], 'iplik', 14, 18, 9, aci=1.5), killar(b, np.array(ornek([(z*44, -98), (z*90, -90), (z*108, -30)], 20)), np.array(ornek([(z*80, 70*uz), (z*104, 100*uz), (z*126, 70*uz)], 20)), T, 84, tohum+z, 3.0, .02, (.7, 1.08), 6)) for z in (-1, 1)]
    if perc: g = egri([(-86, -40), (-94, -84), (-62, -122), (0, -138), (64, -124), (94, -84), (84, -46), (50, -72), (0, -80), (-48, -70)]); b.parca(g, T[0], 'iplik', 16, 24, 14, aci=1.2); killar(b, [(-60, -118), (0, -134), (60, -120)], [(-88, -40), (-6, -70), (86, -46)], T, 128, tohum+5, 3.0, .03, (.7, 1.05), 5)
def arka_sac(col=rgb('d9b060'), uz=1.):
    return lambda b, s, a: (b.save(), b.olc(s), b.don(a), b.parca(egri([(-100, -90), (-126, 0), (-128, 90*uz), (-92, 146*uz), (0, 130*uz), (92, 146*uz), (128, 90*uz), (126, 0), (100, -90)]), kar(col, (60, 30, 10), .40), 'iplik', 7, 40, 12, aci=1.57), b.restore())
def kece_sapka(b, c=rgb('9c3b2c'), tuy=True):
    b.parca(egri([(-80, -58), (-74, -120), (-30, -156), (34, -152), (74, -112), (80, -58), (0, -44)]), c, 'kece', 22, 40, 26); p = egri([(-104, -66, 's'), (-60, -92), (0, -98), (62, -90), (104, -62, 's'), (60, -44), (0, -38), (-60, -46)]); b.parca(p, kar(c, SIYAH, .25), 'kece', 30, 18, 12); b.dikis(egri([(-92, -66), (0, -86), (92, -64)], False), KEMIK, 9, 7, 3.)
    if tuy: [b.parca(yaprak(62, -110, -1.1-.16*i, 96-14*i, 11), (FIL, KIREM)[i % 2], 'atlas', 38+i, 6, 5) for i in range(2)]
def kalpak(b, col=rgb('6f7278'), kurk=rgb('3a2216'), boy=1.):
    """Kürklü yüksek kalpak: Karaman beyi."""
    p = egri([(-82, -78), (-92, -150*boy), (-40, -196*boy), (34, -200*boy), (88, -156*boy), (86, -76), (0, -66)]); b.parca(p, col, 'kadife', 16, 40, 26); [b.kivrim([(-54+36*i, -90), (-50+34*i, -150*boy), (-10+8*i, -192*boy)], 12, 8, p) for i in range(4)]; T = ton4(kurk); g = egri([(-98, -52), (-104, -92), (-50, -112), (0, -116), (54, -112), (104, -90), (98, -50), (50, -62), (0, -66), (-50, -62)]); b.parca(g, T[0], 'iplik', 24, 26, 18, aci=1.5); killar(b, [(-98, -96), (0, -114), (98, -94)], [(-104, -50), (0, -60), (104, -48)], T, 170, 5, 4.6, .03, (.7, 1.1), 5); gunes_(b, 10, -148*boy, 22, ALTIN, col, 10, 34)
def bizans(b):
    """İmparatorun kubbeli, dilimli başlığı (sade; üstünde yalnız inci)."""
    p = egri([(-86, -64), (-94, -120), (-52, -176), (0, -192), (54, -176), (94, -120), (86, -62), (0, -50)]); b.parca(p, rgb('c9a24a'), 'sirma', 18, 40, 28, ol=.8); [b.kordon(egri([(z*70, -66), (z*66, -130), (0, -188)], False), SAFRAN, 5) for z in (-1, -.35, .35, 1)]; g = egri([(-92, -50), (-94, -80), (0, -90), (94, -80), (92, -48), (0, -40)]); b.parca(g, rgb('7a2036'), 'kadife', 24, 14, 9); b.kordon(g, ALTIN, 5); [b.parca(daire(-72+36*i, -66-6*math.cos((i-2)*.7), 8), FIL, 'atlas', 34, 7, 8) for i in range(5)]; b.parca(daire(0, -196, 11), FIL, 'atlas', 30, 9, 9)
def takke(b, col=rgb('c8b89a')): p = egri([(-80, -66), (-78, -112), (-34, -142), (30, -142), (76, -110), (80, -64), (0, -54)]); b.parca(p, col, 'kece', 16, 36, 22); b.dikis(egri([(-78, -78), (0, -70), (78, -76)], False), KAHVE, 9, 7, 3)
SARI = rgb('d9b060')
KIM.update(
 timur=dict(y=dict(sakal=rgb('8c4a2c'), sakalt='kisa', sboy=.75, biyik=1.3, ten=rgb('c98f64'), en=1.14, burun=.9, goz=.72, cat=.4, yas=.8, tohum=9), bas=bork, kaf=rgb('1d3a44'), kusak=ALTIN, kurk=rgb('4a2c1c')),
 yakub=dict(y=dict(sakal=rgb('7a4a28'), sakalt='kisa', sboy=.34, biyik=.7, ten=rgb('e6b892'), en=.98, burun=.95, goz=1.12, gul=.55, kas=.2, tohum=21), sar=dict(en=138, boy=92, col=rgb('f3e6cc'), tepe=YAK, tepeh=58, n=4), kaf=YAK, kusak=rgb('2f6f7a')),
 mustafa=dict(y=dict(sakal=rgb('2e1e1c'), sakalt='kisa', sboy=.42, biyik=.8, ten=rgb('dcb08c'), en=.90, burun=1.15, goz=1.05, gozr=rgb('5f9a48'), yas=.3, tohum=22), sar=dict(en=134, boy=90, col=rgb('e4d8dc'), tepe=MTF, tepeh=62, n=4), kaf=MTF, kusak=rgb('c9a24a')),
 murad=dict(y=dict(sakal=rgb('e2dccf'), sakalt='uzun', sboy=.55, ten=rgb('d9a884'), en=1.02, burun=1.2, goz=.85, yas=1., tohum=23), sar=dict(en=176, boy=120, tas=rgb('4aa0a0'), seritr=ALTIN, col=rgb('fbf5e6'), tepe=rgb('8f8a7c')), kaf=rgb('9a917c'), kusak=ALTIN, kurk=rgb('cfc4ae')),
 karaman=dict(y=dict(sakal=rgb('4e2c1a'), sakalt='catal', sboy=.8, biyik=1.3, ten=rgb('c8906a'), en=1.06, burun=1.3, goz=.95, cat=.3, tohum=24), bas=kalpak, kaf=rgb('8b8e94'), kusak=rgb('a8502c'), kurk=rgb('3a2216')),
 sisman=dict(y=dict(sakal=rgb('8a5a30'), sakalt='top', sboy=.30, biyik=1.35, ten=rgb('e6a888'), en=1.34, burun=.85, goz=.95, kas=.4, tohum=25), bas=lambda c: takke(c, rgb('d8c49a')), kaf=rgb('9a6a4a'), kusak=rgb('b4483a'), kalin=1.75, en=1.35),
 evrenos=dict(y=dict(sakal=rgb('ebe6da'), sakalt='uzun', sboy=.75, biyik=1.2, ten=rgb('c99a72'), en=.94, burun=1.35, goz=.9, yas=1., tohum=26), bas=lambda c: bork(c, True, rgb('f1ead9'), rgb('b08a4a'), 88, 1.), kaf=rgb('4b5a50'), kusak=rgb('9c3b2c')),
 aga=dict(y=dict(sakal=rgb('b9b1a4'), sakalt='uzun', sboy=.62, ten=rgb('d3a07a'), en=1.0, burun=1.1, yas=.8, kas=.5, tohum=27), bas=lambda c: bork(c, False, rgb('e9dfca'), rgb('7a5a3a'), 88, .7), kaf=rgb('7a5a3a'), kusak=rgb('3f6f6a')),
 hoca=dict(y=dict(sakal=rgb('d8d2c6'), sakalt='sivri', sboy=.75, ten=rgb('d9a782'), en=.92, burun=1.25, yas=1., goz=.85, tohum=28), sar=dict(en=164, boy=116, tepeh=0, tepe=KEMIK, col=rgb('fbf6ea')), kaf=rgb('3d4a58'), kusak=rgb('8a7a58')),
 eflak=dict(y=dict(sakal=rgb('5a3424'), sakalt='uzun', sboy=.7, biyik=1.25, ten=rgb('e6b896'), en=1.02, burun=1.1, goz=1., kas=.35, yas=.4, tohum=31), bas=lambda c: kalpak(c, rgb('9a4a58'), rgb('6a4a34'), .92), kaf=rgb('9a4a58'), kusak=ALTIN, kurk=rgb('6a4a34')),
 imparator=dict(y=dict(sakal=rgb('d2ccc0'), sakalt='catal', sboy=.9, ten=rgb('e2b490'), en=.92, burun=1.3, goz=.8, yas=.7, kas=.3, tohum=29), bas=bizans, kaf=rgb('e2d4b4'), kusak=rgb('7a2036'), desen=None),
 oglan=dict(y=dict(sakal=SARI, sakalt='yok', biyik=0, ten=rgb('f0c9a6'), en=.90, burun=.78, goz=1.18, kas=.5, tohum=12, kasr=rgb('7a4f22'), gozr=rgb('4a6a8a'), dudak=(206, 128, 100)), bas=lambda c: sac(c, SARI, .12), kaf=rgb('8a7a48'), kusak=rgb('6a4a30'), mat='kece', cap=KEMIK),
 schilt=dict(y=dict(sakal=SARI, sakalt='kisa', sboy=.45, biyik=.7, ten=rgb('efc8a4'), en=.93, burun=.85, goz=1.05, tohum=12, kasr=rgb('9a6a30'), gozr=rgb('4a6a8a')), bas=lambda c: (sac(c, SARI, .9, False), kece_sapka(c)), arkasac=arka_sac(SARI, .8), kaf=rgb('8a7a48'), kusak=KIZIL, mat='kece', cap=KEMIK),
 schilt2=dict(y=dict(sakal=rgb('e0d6bc'), sakalt='top', sboy=.8, biyik=1., ten=rgb('e8bd98'), en=.94, burun=.95, goz=.9, yas=1., tohum=12, kasr=rgb('c8b890'), gozr=rgb('4a6a8a')), bas=lambda c: (sac(c, rgb('e0d6bc'), .9, False), kece_sapka(c, rgb('7a3a30'))), arkasac=arka_sac(rgb('e0d6bc'), .8), kaf=rgb('8a7a48'), kusak=KIZIL, mat='kece', cap=KEMIK))
def zuluf(c, kim): sac(c, kar(KIM[kim]['y'].get('sakal', KAHVE), SIYAH, .10), .06, False, KIM[kim]['y']['tohum'])      # sarığın altından çıkan çocuk saçı; yoksa kel duruyorlar
def cocuk(b, kim, x, y, s=.62, yon=1, ifade=None, t=0., **k):
    """Aynı kişi, sekiz on yaşında: sakalsız, iri başlı, kısa gövdeli."""
    K = KIM[kim]; o = dict(K['y']); o.update(sakalt='yok', biyik=0, yas=0, cat=0, en=1.17, burun=.58, goz=1.3, kasr=kar(K['y'].get('sakal', KAHVE), SIYAH, .2)); o.update(ifade or {}); q = dict(K['sar']); adam(b, x, y, s, yon, K['kaf'], kusak=K['kusak'], yuzk=o, baslik=lambda c: (zuluf(c, kim), sarik(c, -4, -76, 92, 58, q.get('col', KEMIK), q.get('tepe', KIZIL), tepeh=44, n=4, tohum=o['tohum'])), tohum=o['tohum'], bb=.66, omuz=.86, t=t, **k)
def cocuk_bas(b, kim, s=1., a=0., **k):
    K = KIM[kim]; o = dict(K['y']); o.update(sakalt='yok', biyik=0, yas=0, cat=0, en=1.17, burun=.58, goz=1.3, kasr=kar(K['y'].get('sakal', KAHVE), SIYAH, .2)); o.update(k); yuz(b, 0, 0, s, a=a, **o); b.save(); b.olc(s); b.don(a); zuluf(b, kim); b.restore(); q = K['sar']; sarik(b, -4*s, -76*s, 96*s, 60*s, q.get('col', KEMIK), q.get('tepe', KIZIL), tepeh=44*s, n=4, a=a, tohum=o['tohum'])
__all__ = [n for n in globals() if not n.startswith('__')]
def _kadro(t, S):
    b = Bez(S); b.parca(tum(), rgb('6a7a6a'), 'keten', 0, 1, 0); A = ['timur', 'yakub', 'mustafa', 'murad', 'karaman', 'sisman', 'evrenos', 'aga', 'hoca', 'imparator', 'oglan', 'schilt', 'schilt2']
    if t < 1: [yarim(b, k, 150+270*(i % 7), 250+540*(i//7), .82, 1, uz=330) for i, k in enumerate(A)]
    elif t < 2: [boydan(b, k, 100+145*i, 1000-(i % 2)*30, .98, 1) for i, k in enumerate(A)]
    else: [cocuk(b, k, 200+300*i, 900, 1.3) for i, k in enumerate(('mehmed', 'musa', 'mustafa', 'suleyman', 'isa'))]
    return b
def kare(t, S=1.): return isikla(_kadro(t, S), OGLE, 0.)
