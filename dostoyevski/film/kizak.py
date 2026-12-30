"""Kızak: kapaktaki altın kızak ve Noel gecesinin açık kızağı."""
from kisi import *
from at import at
from esya import sus
KIZ = rgb('9c2b26')
def kizak(b, x, y, s=1., t=0., yol_=0., col=KIZ, yolcu=None, atcol=(rgb('6b3f28'),), tohum=1, adim=1., koc=True, kos=0.):
    """Açık kızak, sağa gider. (x,y) kızağın orta altı. yolcu(b): (0,0) oturma yeri."""
    b.save(); b.tasi(x, y); b.olc(s); sl = 3*math.sin(yol_*.03+tohum)*adim; b.sis(daire(60, 8, 300, 16), rgb('33466a'), .55, 10)
    for i, c in enumerate(atcol): at(b, 520-34*i, -4-12*i, .92, 1, yol_/46.+i*.8, col=c, yur=adim, t=t, tohum=tohum+i, dizgin=rgb('8c2a22'), kos=kos)
    b.cizgi(kalem([(150, -70), (320, -96), (560, -120)], 9, 6), rgb('4a2a1c'), 1, 1, 1); b.save(); b.tasi(0, sl*.4)
    K = egri([(-190, -6), (40, -4), (190, -8), (262, -44), (268, -104), (232, -124), (212, -98)], False); b.cizgi(K, rgb('2a1610'), 15, 1, 2); b.altin(K, 8, 1., h=4)                       # kızak ayağı
    for q in (-120, 20, 140): b.boya(kalem([(q, -10), (q+8, -58)], 9, 9), rgb('3a2018'), h=3, kab=4, doku=None)
    if yolcu: yolcu(b)
    g = egri([(-206, -196, 's'), (-196, -110), (-150, -58), (60, -50), (150, -62), (196, -108), (216, -160, 's'), (150, -120), (90, -104), (-40, -106), (-110, -150)]); b.boya(g, col, h=10, kab=40, doku='kumas', aci=.05, ton=(0, -200, 0, -50, kar(col, (20, 6, 14), .6))); b.altin(g, 4, .95)
    b.altin(egri([(-186, -176), (-176, -112), (-140, -72), (60, -64), (144, -76), (184, -112)], False), 1.8, .8); sus(b, -60, -84, .55, .05, 1, 2.6, .9); sus(b, 20, -84, .5, math.pi-.05, -1, 2.6, .9)
    if koc:
        b.save(); b.tasi(150, -196); b.olc(.34); bust(b, 0, 0, 1., col=rgb('6a4630'), ic=rgb('8a6a4a'), yaka='dik', uz=330, apolet=False); bas_(b, 4, 4, 1., 1, .05, 'gard', golge=.4); b.boya(egri([(-104, -84), (-120, -150), (-70, -230), (30, -236), (110, -190), (112, -92), (0, -110)]), rgb('3a2820'), h=10, kab=40, doku='kumas'); b.boya(egri([(-112, -78), (-118, -120), (0, -140), (114, -116), (112, -78), (0, -98)]), rgb('8a6a4a'), h=8, kab=16, doku='kuru'); b.restore(); b.boya(egri([(104, -140, 's'), (190, -150), (214, -100), (190, -70, 's'), (110, -66, 's')]), rgb('4a2018'), h=6, kab=18, doku='kumas'); b.cizgi(egri([(186, -130), (360, -150), (560, -240), (712, -330)], False), rgb('7a2a22'), 4, 1, .5)
    b.restore(); b.restore()
