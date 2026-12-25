import sys, time; from sahne import *; t0 = time.time()
def zemin(c, a='0C2E44', b='0B5B4C'): q = skia.Path(); q.addRect(skia.Rect(0, 0, W, H)); c.gecis(q, (0, 0), (0, H), R(a), R(b))
def dallar(c, u=1., t=0.):
    D = [([(70, 1010), (170, 860), (120, 700), (230, 600), (200, 470)], KIRMIZI), ([(80, 80), (240, 150), (300, 270), (190, 340), (150, 260)], AK), ([(860, 70), (980, 170), (1120, 150), (1190, 260), (1090, 330)], PEMBE), ([(1840, 80), (1690, 130), (1560, 100), (1500, 210), (1600, 270)], NARC), ([(1840, 1010), (1800, 860), (1850, 720), (1780, 600), (1840, 480)], PEMBE), ([(900, 560), (1010, 470), (1150, 480), (1210, 590), (1120, 640)], NARC), ([(330, 1010), (420, 930), (380, 840)], AK)]
    [dal(c, P, u, cic=r, faz=t+i) for i, (P, r) in enumerate(D)]
if __name__ == '__main__':
    c = Cam(); zemin(c); dallar(c)
    o = Omurga([(610, 590), (560, 730), (690, 860), (960, 880), (1240, 800), (1500, 830), (1660, 700), (1600, 500), (1430, 450)], [(0, 56), (.12, 104), (.45, 118), (.75, 74), (1, 30)])
    for a in (.24, .36, .50, .62): P = o.nok(o.L*a, .8); b = Omurga([P, P+np.array([-10, 50]), P+np.array([26, 84]), P+np.array([70, 88])], [(0, 38), (1, 18)], 60); govde(c, b, 24, 3); yilanbasi(c, *(P+np.array([84, 86])), .56, .05, dil=1.)
    govde(c, o); E = o.P[-1]; yilanbasi(c, E[0]-20, E[1]-4, 1.15, .12, -1, tac=True, dil=1.); yuz(c, 610, 420, .98); cerceve(c)
    im = isle(c, (.25, -.2)); print('kare', round(time.time()-t0, 2)); yaz(im, sys.argv[1]+'_1.jpg')
    c = Cam(); zemin(c, '3A0D1C', '7A1420'); [dal(c, [(s*a+960, 1080), (s*(a+90)+960, 860), (s*(a-20)+960, 640), (s*(a+70)+960, 420), (s*(a-10)+960, 260)], 1., cic=r, faz=a) for s in (1, -1) for a, r in ((520, AK), (760, PEMBE))]; yuz(c, 960, 620, 1.55, kirp=.0); cerceve(c); yaz(isle(c, (-.2, -.3)), sys.argv[1]+'_2.jpg')
