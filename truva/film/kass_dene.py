"""oynayan parçaların denemesi: python kass_dene.py [1..]"""
import sys, time, numpy as np, cv2
from motor import *
import kass_oyna as KO
O_ = '/tmp/claude-0/s/168265060195/scratchpad/truva/b164'
def yaz(K, n): F, E = K; cv2.imwrite(f'{O_}/{n}.jpg', bitir(F.copy()), [1, 92])
for k in sys.argv[1:]:
    t0 = time.time()
    if k == '1':      # figürsüz zeminde herkes yerinde (soldaki levha, sağdaki parçalardan kurulan)
        from cerceve import genis
        kam = (527, 760, .62); K0 = genis('164v', kam); K = genis('164v_z', kam); KO.kalabalik(K, kam, 0, salla=0); [KO.kisi(K, a, kam, 0, nefes=0) for a in ('c_borazan_1', 'c_borazan_2', 'c_adam_3', 'c_adam_2', 'c_adam_1')]; KO.at_arabali(K, kam); [KO.kisi(K, a, kam, 0, nefes=0) for a in ('c_sarayli_4', 'c_sarayli_3', 'c_sarayli_2', 'c_sarayli_1', 'c_kassandra', 'c_priamos')]; [koy(K, a, kam=kam) for a in ('c_halat', 'c_serit_troya', 'c_serit_priamos', 'c_serit_kassandra', 'c_kassandra_el')]; cv2.imwrite(f'{O_}/d1.jpg', np.hstack([bitir(K0[0].copy())[:, 500:1420], bitir(K[0].copy())[:, 500:1420]]), [1, 92])
    if k == '2':      # at + araba, kapak açılırken, baş bize
        T = []
        for ac, bk, ba, yol in ((0, None, 0, 0), (KO.AR, KO.BIZ, 0, 20), (.55, (-.6, .4), -.08, 45), (1., (.6, .6), .08, 80)):
            kam = (300, 1010, 1.5); K = levha('164v_z').ciz(kam); KO.at_arabali(K, kam, t=1., bakis=bk, bas=ba, ac=ac, yol=yol, gozler=max(0, ac-.2)); T.append(bitir(K[0].copy())[:, 420:1500])
        cv2.imwrite(f'{O_}/d2.jpg', cv2.resize(np.vstack([np.hstack(T[:2]), np.hstack(T[2:])]), None, fx=.8, fy=.8, interpolation=cv2.INTER_AREA), [1, 90])
    if k == '3':      # Kassandra yakın: üç hâl
        T = []
        for kw in (dict(), dict(bakis=(0, -.1), agiz=.85, kas=1.6), dict(kirp=1., agiz=.0)):
            K = levha('164v_z').ciz((770, 1000, 4.)); K[0][:] *= .55; KO.kassandra(K, 960, 600, 980, **kw); T.append(bitir(K[0].copy())[:, 460:1460])
        cv2.imwrite(f'{O_}/d3.jpg', cv2.resize(np.hstack(T), None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA), [1, 92])
    if k == '4':      # levha üstünde yüzler bize bakar, şarkı söyler
        T = []
        for ad, kam, kw in (('c_cocuk_1_bas', (548, 846, 9.5), dict(bakis=KO.BIZ)), ('c_cocuk_4_bas', (512, 752, 9.), dict(bakis=KO.BIZ, agiz=.7)), ('c_priamos_bas', (870, 1010, 9.4), dict(bakis=KO.BIZ)), ('c_kassandra_bas', (764, 1036, 10.), dict(bakis=KO.BIZ, agiz=.9, kas=1.5))):
            K = levha('164v').ciz(kam); KO.yuz(K, ad, kam, **kw); T.append(bitir(K[0].copy()))
        cv2.imwrite(f'{O_}/d4.jpg', cv2.resize(np.vstack([np.hstack(T[:2]), np.hstack(T[2:])]), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), [1, 92])
    if k == '5':      # şarkı söyleyen, sallanan çocuklar ve yürüyen Kassandra
        T = []
        for t in (0., .35, .7, 1.05):
            kam = (600, 900, 2.2); K = levha('164v_z').ciz(kam); [KO.kisi(K, f'c_cocuk_{i}', kam, t, 380+j*58, 1010+(j % 2)*26, bakis=(.4*math.sin(j), .1), agiz=KO.sarki(t, j), egil=.06*math.sin(t*5+j), bas_rot=.10*math.sin(t*4+j*2)) for j, i in enumerate((4, 5, 9, 2, 7))]; KO.kassandra_yuru(K, kam, t, 860-60*t, 1130, sc=.9, agiz=.5); T.append(bitir(K[0].copy()))
        cv2.imwrite(f'{O_}/d5.jpg', cv2.resize(np.vstack([np.hstack(T[:2]), np.hstack(T[2:])]), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), [1, 92])
    print(k, f'{time.time()-t0:.1f}s', flush=True)
