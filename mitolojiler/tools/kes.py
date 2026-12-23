"""Kamu malı eserden kâğıt parça keser: maske + ince düzensiz kesim payı → saydam WebP. Parçaların dayanak noktaları varlik/parca.json'a yazılır.
/root/.venv-buyut/bin/python3 mitolojiler/tools/kes.py HAM_KLASORU   (ham görseller depoda durmaz; kaynaklar VARLIKLAR.md'de)"""
import cv2, numpy as np, json, os, sys
H = sys.argv[1]; C = os.path.join(os.path.dirname(__file__), '..', 'varlik'); J = {}
def oku(a): return cv2.imread(os.path.join(H, a))
def yumusak(p, n=6):                                    # Catmull-Rom: köşeli poligon makas izi gibi durmasın
    p = np.array(p, float); o = []
    for i in range(len(p)):
        a, b, c, d = p[i-1], p[i], p[(i+1) % len(p)], p[(i+2) % len(p)]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
def maske(sekil, pol, keskin=False):
    m = np.zeros(sekil[:2], np.uint8); cv2.fillPoly(m, [np.round(np.array(pol, float) if keskin else yumusak(pol)).astype(np.int32)], 255); return m
def yaz(ad, im, m, pay=5, kagit=(214, 228, 236), gen=None, dayanak=None, butun=None):
    """pay: kâğıt kesim payı (px). dayanak: {ad:(x,y)} kaynak koordinatında."""
    P = pay*3+4; im = cv2.copyMakeBorder(im, P, P, P, P, cv2.BORDER_REPLICATE); m = cv2.copyMakeBorder(m, P, P, P, P, cv2.BORDER_CONSTANT)
    dm = cv2.distanceTransform(255-(m > 127).astype(np.uint8)*255, cv2.DIST_L2, 5); rs = np.random.RandomState(len(ad)*7+3)
    g = cv2.resize(rs.rand(max(2, m.shape[0]//26), max(2, m.shape[1]//26)).astype(np.float32), m.shape[::-1], interpolation=cv2.INTER_CUBIC)
    dis = np.clip(pay*(.55+.9*g)-dm+.5, 0, 1); ic = cv2.GaussianBlur(m, (0, 0), .8).astype(np.float32)/255
    k = np.array(kagit, np.float32)*(.94+.08*rs.rand(*m.shape, 1).astype(np.float32)); r = im*ic[..., None]+k*(1-ic[..., None]); al = np.maximum(dis, ic)
    if butun is not None:                                  # parça ayrılınca iç dikişte kâğıt çizgisi kalmasın: pay yalnız bütün kuşun dışında
        b = cv2.copyMakeBorder(butun, P, P, P, P, cv2.BORDER_CONSTANT); al = np.where(cv2.dilate(b, np.ones((3,3))) > 127, ic, al)
    if pay == 0: r, al = im.astype(np.float32), ic
    ys, xs = np.where(al > .02); x0, x1, y0, y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1
    o = np.dstack([r, al*255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8); s = (gen/o.shape[1]) if gen else 1
    if s != 1: o = cv2.resize(o, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    cv2.imwrite(os.path.join(C, ad+'.webp'), o, [cv2.IMWRITE_WEBP_QUALITY, 90]); J[ad] = dict(w=o.shape[1], h=o.shape[0], x=(x0-P)*s, y=(y0-P)*s, s=s)
    for a, (u, v) in (dayanak or {}).items(): J[ad][a] = [round((u+P-x0)*s, 1), round((v+P-y0)*s, 1)]
# ── 1. Gümüş güvercin (Sikyon hemidrahmisi) ──
g = cv2.resize(oku('sikke_guvercin.jpg'), (1382, 1262), interpolation=cv2.INTER_AREA)
G_UST = [(492,655),(502,560),(488,520),(450,472),(407,430),(391,380),(400,328),(440,283),(490,248),(560,224),(700,207),(850,190),(955,172),(978,164),(984,182),(1014,205),(1010,240),(1000,262),(993,312),(930,350),(910,372),(842,406),(846,440),(828,482),(825,530),(812,560),(808,600),(805,646),(700,668),(600,676),(505,680)]
G_GOV = [(172,552),(232,532),(238,500),(262,472),(300,461),(340,472),(372,510),(412,572),(442,612),(480,645),(560,600),(780,600),(850,652),(912,634),(958,580),(1020,534),(1060,524),(1096,544),(1132,610),(1141,660),(1136,720),(1141,762),(1085,797),(1020,797),(970,772),(910,747),(840,737),(760,772),(695,799),(728,842),(757,852),(712,874),(640,838),(590,853),(500,848),(440,822),(413,780),(393,720),(368,660),(333,607),(290,577),(185,571)]
G_ALT = [(400,770),(480,810),(590,830),(660,835),(712,872),(752,858),(772,828),(880,829),(886,846),(962,882),(990,930),(1002,970),(968,985),(970,1010),(987,1032),(900,1016),(700,1010),(500,997),(420,962),(358,917),(333,862),(348,810)]
yaz('guvercin_ust', g, maske(g.shape, G_UST), 5, dayanak={'kok': (560,650)}); yaz('guvercin_govde', g, maske(g.shape, G_GOV), 5, dayanak={'ust': (560,650), 'alt': (470,800), 'orta': (650,690), 'gaga': (175,553)}); yaz('guvercin_alt', g, maske(g.shape, G_ALT), 5, dayanak={'kok': (470,800)})
# sikkenin tamamı ve güvercinin yeri boş hâli: kesik kuş uçup gerçek nesnedeki yerine oturur
SK = [(500,90),(560,78),(700,76),(800,78),(920,92),(1010,110),(1100,145),(1200,235),(1240,290),(1290,400),(1318,520),(1310,620),(1290,740),(1240,860),(1200,930),(1130,1020),(1000,1095),(850,1145),(720,1165),(560,1140),(400,1080),(310,1010),(230,890),(190,815),(130,805),(80,795),(48,760),(60,725),(118,700),(125,640),(150,550),(160,400),(180,310),(240,230),(330,175),(430,110)]
sm = maske(g.shape, SK); yaz('sikke', g, sm, 0, dayanak={'kus': (650,690)}); km = np.maximum(np.maximum(maske(g.shape, G_UST), maske(g.shape, G_GOV)), maske(g.shape, G_ALT))
bos = g.copy(); bos[:] = (g*.0+np.array([44,42,40])).astype(np.uint8); a = cv2.GaussianBlur(km, (0,0), 1.5)[..., None]/255.; dg = np.clip(cv2.distanceTransform((km > 127).astype(np.uint8), cv2.DIST_L2, 5)/26, 0, 1)[..., None]
yaz('sikke_bos', (g*(1-a)+bos*(.35+.65*dg)*a).astype(np.uint8), sm, 0, dayanak={'kus': (650,690)})
# ── 2. Kuzgun (Manet) ──
i = oku('kuzgun_manet.jpg')[582:976, 151:1517]; a = cv2.GaussianBlur(255-cv2.cvtColor(i, cv2.COLOR_BGR2GRAY), (0,0), .7); m = np.clip((a.astype(float)-70)*2.4, 0, 255).astype(np.uint8)
n, l, s, _ = cv2.connectedComponentsWithStats((m > 60).astype(np.uint8)); m[~np.isin(l, [k for k in range(1, n) if s[k][4] > 900])] = 0
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5,5))); SOL = maske(m.shape, [(-5,-5),(640,-5),(705,120),(690,175),(600,185),(500,186),(445,186),(330,170),(-5,170)], True); SAG = maske(m.shape, [(696,-5),(1370,-5),(1370,300),(905,300),(868,238),(842,190),(790,150),(700,140)], True)
KO = maske(m.shape, [(540,120),(700,90),(800,95),(880,160),(872,235),(830,250),(700,260),(480,230),(440,190)], True)
kz = np.full_like(i, 0); kz[:] = np.clip(i.astype(float)*.5+np.array([10,8,8]), 0, 255)
kz[(m < 128)] = (12, 10, 10)
yaz('kuzgun_sol', kz, np.minimum(m, SOL), 3, dayanak={'kok': (640,165)}, butun=m); yaz('kuzgun_sag', kz, np.minimum(m, SAG), 3, dayanak={'kok': (770,150)}, butun=m)
gv = np.maximum(np.minimum(m, 255-np.maximum(SOL, SAG)), np.minimum(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((41,41))), KO)); yaz('kuzgun_govde', kz, gv, 3, dayanak={'sol': (640,165), 'sag': (770,150), 'orta': (650,190)}, butun=np.maximum(m, KO))
yaz('kuzgun_butun', kz, m, 3, dayanak={'orta': (650,190)})
# ── 3. Kırlangıç (Bracquemond) ──
i = oku('kirlangic_1882.jpg'); s = i.shape[1]/460; i = i[int(5*s):int(145*s), int(300*s):int(395*s)]; i = cv2.resize(i, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); d2 = lambda p: [(x*2, y*2) for x, y in p]
K_K = [(172,380),(178,345),(200,310),(250,252),(325,168),(385,115),(433,80),(438,90),(395,130),(345,190),(300,250),(268,305),(258,360),(256,410),(262,470),(262,510),(220,530),(185,500),(197,460),(188,425)]
K_G = [(66,435),(85,430),(118,432),(145,450),(166,478),(190,500),(215,490),(255,505),(268,545),(305,560),(350,574),(430,606),(510,640),(589,682),(586,690),(510,656),(430,622),(368,606),(350,622),(372,658),(392,705),(404,745),(396,748),(375,705),(350,655),(328,618),(290,622),(255,630),(222,622),(190,606),(150,580),(122,554),(106,528),(80,540),(48,552),(58,530),(92,512),(88,490),(76,462)]
yaz('kirlangic_kanat', i, maske(i.shape, d2(K_K)), 6, dayanak={'kok': (440,980)}); yaz('kirlangic_govde', i, maske(i.shape, d2(K_G)), 6, dayanak={'kok': (440,990), 'orta': (420,1060)})
yaz('kirlangic_arka', i, maske(i.shape, d2([(240,452),(262,436),(330,412),(405,390),(505,367),(506,376),(410,402),(335,425),(270,452),(250,475)])), 5, dayanak={'kok': (490,920)})
# ── 4. Gemi (Currier & Ives) ──
i = oku('gemi_1857.jpg'); q = i.shape[1]/650; i = i[int(15*q):int(260*q), int(25*q):int(480*q)]
lt = cv2.resize(oku('gemi_1857.jpg'), (1800, int(1800*oku('gemi_1857.jpg').shape[0]/3400)), interpolation=cv2.INTER_AREA); yaz('tasbaski', lt, np.full(lt.shape[:2], 255, np.uint8), 0, dayanak={'gemi': ((130+1100)*1800/3400, (78+930)*1800/3400)})
GM = [(92,322),(120,300),(378,66),(400,72),(700,132),(800,150),(890,158),(1000,190),(1110,208),(1205,212),(1262,235),(1330,258),(1430,282),(1490,286),(1630,288),(1672,288),(1735,304),(1790,312),(1832,392),(1900,398),(2060,446),(2125,482),(2292,544),(2278,562),(2276,725),(2150,790),(2110,800),(2200,900),(1650,1010),(1500,1105),(1100,1105),(700,1108),(330,1142),(230,1112),(120,1022),(46,942),(46,882),(88,836),(132,818),(131,332)]
yaz('gemi', i, maske(i.shape, GM, True), 6, gen=2000, dayanak={'kapi': (1768,440), 'su': (1100,930), 'cati1': (450,85), 'cati2': (1000,200)})
kutu = i[330:800, 135:685]; # ── 4b. Kuzgun başı (Manet, 1875) ──
i = oku('kuzgun_bas_cma.jpg'); q = i.shape[1]/443; i = i[int(90*q):int(500*q), int(40*q):int(400*q)]; i = cv2.resize(i, (1080, int(1080*i.shape[0]/i.shape[1])), interpolation=cv2.INTER_AREA)
a = (cv2.cvtColor(i, cv2.COLOR_BGR2GRAY) < 70).astype(np.uint8)*255; a = cv2.morphologyEx(cv2.copyMakeBorder(a, 80,80,80,80, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61,61)))[80:-80, 80:-80]
ct = max(cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); m = np.zeros(a.shape, np.uint8); cv2.fillPoly(m, [ct], 255); yaz('kuzgun_bas', i, m, 6)
# ── 5. Bulutlar ve deniz (Huys, Bruegel'den; araclar/buyut ile 4 kat büyütülmüş gok4.png, deniz4.png) ──
gk = oku('../gok4.png') if os.path.exists(os.path.join(H, '../gok4.png')) else cv2.resize(oku('../gok_ham.png'), None, fx=2.27, fy=2.27, interpolation=cv2.INTER_CUBIC)
if gk is not None:
    f = gk.shape[1]/1320; b = lambda p: [((x-5)*f, (y-15)*f) for x, y in p]
    B = {'bulut_a': [(905,400),(960,330),(985,240),(1010,130),(1080,90),(1160,95),(1215,170),(1225,280),(1290,340),(1270,440),(1240,520),(1130,545),(1010,520),(930,480)],
         'bulut_b': [(228,215),(240,175),(285,145),(340,135),(400,142),(455,150),(478,185),(470,230),(455,275),(440,320),(395,345),(340,350),(290,340),(250,315),(230,265)],
         'bulut_c': [(18,440),(60,400),(75,360),(125,345),(180,352),(192,398),(228,420),(215,470),(190,500),(180,548),(120,560),(60,545),(20,520)]}
    def kabarik(pl, tohum):                               # bulut kenarı: çevre boyunca değişik boyda yarım daireler (yapboz parçası değil, kesilmiş bulut)
        rs = np.random.RandomState(tohum); q = np.array(pl, float); mr = q.mean(0); m = maske(gk.shape, b([tuple(mr+(p-mr)*.86) for p in q])); c = yumusak([tuple(mr+(p-mr)*.88) for p in q], 40); i = 0
        while i < len(c):
            r = rs.choice([10, 15, 22, 30], p=[.25,.35,.25,.15])*rs.uniform(.85, 1.15); x, y = c[i]; cv2.circle(m, (int((x-5)*f), int((y-15)*f)), int(r*f), 255, -1, cv2.LINE_AA); yol = 0
            while i < len(c)-1 and yol < r*1.35: yol += np.hypot(*(c[i+1]-c[i])); i += 1
            i += 1
        return m
    for n, (ad, pl) in enumerate(B.items()): yaz(ad, gk, kabarik(pl, n+4), 7, gen=int(1000*(max(p[0] for p in pl)-min(p[0] for p in pl))/375))
dz = oku('../deniz4.png')
if dz is not None:
    k = dz.shape[1]/1325; u, v = int(860*k), int(238*k); w, h = int(60*k), int(45*k); m = np.zeros(dz.shape[:2], np.uint8); m[v:v+h, u:u+w] = 255      # oymacının FH imzası: yandaki dalgayla örtülür
    dz = cv2.seamlessClone(dz[v:v+h, u-w-int(10*k):u-int(10*k)], dz, np.full((h, w), 255, np.uint8), (u+w//2, v+h//2), cv2.NORMAL_CLONE)
    # dikişsiz döşeme: ayna yok (aynalı deniz göz ya da mürekkep lekesi gibi okunuyordu). Sağ uç sola kıvrımlı dar bir kesikle eklenir; dalga sırtı tam sayılı dalgalardan
    ov = 420; Wd = dz.shape[1]-ov; yy = np.arange(dz.shape[0]); kes = ov/2+60*np.sin(yy/70.)+36*np.sin(yy/23.+1)+18*np.sin(yy/9.); a = np.clip((np.arange(ov)[None]-kes[:, None])/22+.5, 0, 1)[..., None]
    dd = dz[:, :Wd].astype(np.float32); dd[:, :ov] = a*dz[:, :ov]+(1-a)*dz[:, Wd:]; dd = dd.astype(np.uint8); X = np.arange(Wd)
    for n, (y0, y1, A, hz) in enumerate([(6, 130, 7, 13), (70, 215, 12, 8), (150, 300, 17, 5)]):
        fz = lambda h, p: 2*np.pi*h*X/Wd+p; s = (y0+A-A*(1-np.abs(np.sin(fz(hz, n*1.7)/2+.5*np.sin(fz(2, n)))))**1.3-A*.4*np.sin(fz(3, n))-A*.25*np.sin(fz(7, 2*n)))*k; s = np.maximum(s, 30)
        pad = 60; im2 = np.concatenate([dd[:, -pad:], dd, dd[:, :pad]], 1); s2 = np.concatenate([s[-pad:], s, s[:pad]]); m = np.zeros(im2.shape[:2], np.uint8)
        cv2.fillPoly(m, [np.array([(-40, y1*k+60)]+[(x, s2[x]) for x in range(0, im2.shape[1], 4)]+[(im2.shape[1]+40, s2[-1]), (im2.shape[1]+40, y1*k+60)], np.int32)], 255); m[int(y1*k):] = 0
        yaz('deniz%d' % (n+1), im2, m, 7); q = cv2.imread(os.path.join(C, 'deniz%d.webp' % (n+1)), -1); x0 = int(round(pad-J['deniz%d' % (n+1)]['x'])); q = q[:-24, x0:x0+Wd]; g3 = 3200; q = cv2.resize(np.concatenate([q[:, -8:], q, q[:, :8]], 1), None, fx=g3/Wd, fy=g3/Wd, interpolation=cv2.INTER_AREA); c8 = int(round(8*g3/Wd)); q = q[:, c8:c8+g3]
        cv2.imwrite(os.path.join(C, 'deniz%d.webp' % (n+1)), q, [cv2.IMWRITE_WEBP_QUALITY, 90]); J['deniz%d' % (n+1)] = dict(w=q.shape[1], h=q.shape[0], x=0, y=0, s=1)
# ── 6. Eski gemi (Hans Bol, yak. 1570; 4 kat büyütülmüş bol4.png) ──
bl = oku('../bol4.png')
if bl is not None:
    f = bl.shape[1]/720; BL = [(205,86),(222,78),(258,66),(330,66),(398,78),(410,90),(464,152),(452,160),(452,186),(500,213),(484,218),(488,274),(512,286),(512,330),(500,372),(470,392),(430,400),(300,400),(240,385),(190,362),(120,350),(62,348),(62,330),(76,322),(80,300),(100,279),(130,254),(137,232),(122,218),(142,204),(158,190),(156,156),(149,153)]
    yaz('eski_gemi', bl, maske(bl.shape, [(x*f, y*f) for x, y in BL], True), 7, dayanak={'kapi': (335*f, 112*f), 'su': (300*f, 345*f)})
json.dump(J, open(os.path.join(C, 'parca.json'), 'w'), indent=0, default=float)
