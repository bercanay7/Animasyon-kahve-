import sys; from oyun import *
L = levha('levha'); fs = []
kam = (3260, 3300, .95)
for i in range(8):
    t = 1+i*.09; K = L.ciz(kam); F, E = K; u = vur(t, 1.25, .3, .12, .15)
    F *= .5
    kisi(K, 'l_kisi_21', kam, t, egil=.10*u, bas=-.05*u, golge=.4); kisi(K, 'l_kisi_13', kam, t, x=2700, y=3900, egil=-.12*u, golge=.4)
    ip(K, kam, [(2100, 3100), (2700, 3300), (3150, 3400), (4000, 3250)], 26, gergin=min(1, max(0, u)), t=t, titre=10*max(0, 1-abs(t-1.5)*3), sark=70); toz(F, kam, 3200, 3950, t, 1.25, 700, 160, n=20)
    F = isikla((F, E), t)[0]; fs.append(bitir(parla(F), 0))
s = [cv2.resize(f, (960, 540)) for f in fs]; cv2.imwrite(sys.argv[1], np.vstack([np.hstack(s[i:i+2]) for i in range(0, 8, 2)]), [1, 88])
