"""J'nin tek kendi parçası: Kassandra'nın uzanan kolu ve kıvrık parmakları. Mil (0,0) orta parmağın ucu; kol sola uzanır. python s_J_parca.py kur
UC: dört tırnağın ucu (parça birimi, 164v ölçeği)"""
import sys, numpy as np, math
UC = [(-.6, -13.4), (2.6, -4.6), (1.4, 4.4), (-5.4, 12.2)]
def kur():
    import kass_kes as KS, kass_cizim as KC
    from motor import egri
    E_ = lambda P, n=90: egri(np.array(P, float), n)
    def kol(C):
        S = E_([(-150, -20), (-120, -24), (-96, -19), (-80, -15), (-78, 0), (-81, 16), (-98, 21), (-122, 27), (-152, 34), (-156, 6), (-150, -20)], 120); C.dolu('yen', 'turkuaz', S, 1.5)
        C.kivrim([(-150, -8), (-118, -11), (-84, -6)], 1.2, 1, 7, 2.4); C.kivrim([(-150, 10), (-120, 7), (-84, 5)], 1.2, 1, 8, 2.4); C.kivrim([(-140, 24), (-112, 18), (-88, 12)], 1., 1, 6, 2.4)
        P = E_([(-84, -14), (-74, -18), (-62, -16.5), (-51, -11), (-45, -8.6), (-44, 0), (-45, 9.4), (-52, 13), (-63, 17.4), (-75, 18.6), (-84, 14.6), (-86, 0), (-84, -14)], 120); C.dolu('kolluk', 'beyaz', P, 1.4)
        for L in ([(-82, -8), (-70, -12), (-52, -7)], [(-83, 0), (-68, -2), (-49, -1)], [(-82, 8), (-68, 9), (-50, 5)], [(-76, 14), (-64, 13), (-52, 9.6)], [(-66, -8), (-60, -7), (-54, -4.6)]): C.firca(L, [.4, 1., .4], (.2, .15), n=40)
        # parmaklar: eklem, orta boğum, uç; bükük
        BP = KC.boru([(-32, 9), (-24, 16.4), (-14, 19.6)], [8, 7.2, 5.2], 50, .3); C.dolu('bp', 'ten', BP, 1.15); C.firca([(-22.6, 14.4), (-20.6, 18.6)], .7, (.3, .3), n=10)
        K_ = [(-18, -8.4), (-15.6, -3), (-16, 3), (-19, 8.4)]; O_ = [(-8.4, -15.6), (-6.2, -6.4), (-7.2, 4.6), (-12.6, 12.6)]
        for i in (3, 0, 2, 1):
            t = UC[i]; w = [6.8, 6.5, 5.9, 4.5] if i != 3 else [5.9, 5.6, 5., 3.9]; k, o = K_[i], O_[i]; C.dolu(f'p{i}', 'ten', KC.boru([k, ((k[0]+o[0])/2, (k[1]+o[1])/2-1), o, (t[0]-1.6, t[1])], w, 60, .25), 1.15); d = np.array(t)-o; d = d/np.hypot(*d); n = np.array((-d[1], d[0])); o = np.array(o)
            C.firca([o-n*2.6-d*.6, o+d*.8, o+n*2.4-d*.6], [.4, .95, .4], (.2, .2), n=16); C.firca([o-n*2.2+d*1.4, o+d*2.4, o+n*2.0+d*1.4], [.3, .6, .3], (.2, .2), n=16); u = np.array(t)-d*2.2; C.firca([u-n*1.7+d*1.8, u-n*1.6-d*1.0, u-d*2.0, u+n*1.6-d*1.0, u+n*1.7+d*1.8], [.4, .6, .65, .6, .4], (.4, .4), n=30)
        EL = E_([(-40, -8.6), (-31, -11.6), (-21, -12.4), (-15.4, -9), (-13.6, -3), (-14, 3), (-16.6, 9), (-22, 12), (-31, 11.4), (-40, 8.6), (-41, 0), (-40, -8.6)], 110); C.dolu('el', 'ten', EL, 1.2)
        for a, b in (((-19, -7.4), (-33, -5.6)), ((-17.6, -2), (-34, -1.6)), ((-18, 3.4), (-34, 2.6)), ((-20.6, 8), (-33, 6))): C.firca([a, ((a[0]+b[0])/2, (a[1]+b[1])/2-.8), b], [1.0, .6, .25], (.8, .1), n=24)
        for x, y in ((-17.4, -7.6), (-15.6, -2.4), (-16.2, 3.4), (-19.4, 8.6)): C.firca([(x+1.4, y-2.2), (x-.4, y), (x+1.2, y+2.2)], [.3, .8, .3], (.2, .2), n=14)
        M = E_([(-49, -11.4), (-43, -10.6), (-37, -9.8), (-36, 0), (-37, 10), (-43, 11), (-49.4, 11.8), (-50, 0), (-49, -11.4)], 70); C.dolu('manset', 'altin', M, 1.3)
        for x in (-46.6, -39.4): C.firca([(x, -10), (x+.8, 0), (x, 10.4)], .8, (.9, .9), n=30)
        for y in (-6.4, 0, 6.4): D = np.array([(-46, y), (-43, y-2.6), (-40, y), (-43, y+2.6), (-46, y)]); [C.firca([p, q], .7, (.9, .9), n=8) for p, q in zip(D, D[1:])]
    KS.KESIK['sJ_kol'] = dict(fig=[], mil=(0, 0), ek=kol, kutu=(-164, -36, 16, 44), olcek=10, delik=200, ada=80, kontur=1.1); KS.yap('sJ_kol')
if __name__ == '__main__' and sys.argv[1:] == ['kur']: kur()
# ---------------------------------------------------------------- Kassandra'nın eklemli bedeni (s_I_insan.insan(giysi='kas')) ve sütunlu kapı.  python s_J_parca.py beden
def beden(yalniz=()):
    import cv2, s_I_beden_yap as BY, kass_kes as KS, kass_cizim as KC
    from motor import egri
    E_ = lambda P, n=90: egri(np.array(P, float), n)
    def govde(C):
        C.beden('turkuaz', (-27, -106, 27, -106), (0, -24, 17), (3, 160, 54), 9, 17, boyun=(0, -105, 9.4, 26), ayak=True, yaka=None, bant=6.)
        C.dolu('gomlek', 'serit', E_([(-8, -108), (0, -84), (8, -108), (5, -99), (0, -96), (-5, -99), (-8, -108)], 60), .9); C.dolu('yaka', 'altin', E_([(-13, -110), (-9, -111), (0, -86), (9, -111), (13, -110), (1.6, -77), (-1.6, -77), (-13, -110)], 80), 1.1)
    BY.kes('sI_u_kas', (0, 0), govde, (-78, -150, 80, 182), olcek=6, delik=300)
    def yen(C):
        r = np.random.default_rng(3); P = KC.boru([(-6, 0), (20, -.4), (44, 0), (66, .4)], [22, 25, 25, 31], 60, -.7); q = np.linspace(-math.pi/2, -3*math.pi/2, 16)[1:-1]; P = np.vstack([P, np.stack([-6+11*np.cos(q), 11*np.sin(q)], 1)])
        B = E_([(56, -9), (66, -12.4), (78, -12.2), (90, -9.6), (100, -7.2), (102, 0), (100, 7.2), (90, 10), (78, 12.8), (66, 12.6), (56, 9.6), (54, 0), (56, -9)], 110); C.dolu('kolluk', 'beyaz', B, 1.25)
        for L in ([(60, -7), (76, -8.6), (97, -4.4)], [(60, 0), (78, -1.4), (98, -.4)], [(60, 6.4), (78, 7.6), (97, 4.4)], [(72, 3), (82, 3.6), (90, 2.8)]): C.firca(L, [.4, .9, .4], (.2, .15), n=40)
        C.dolu('kol', 'turkuaz', P, 1.3); C.kivrim([(0, 4), (28, 6), (62, 9)], .9, 1, 6, 2.2, r); C.kivrim([(6, -5), (34, -4), (62, -7)], .8, 1, 5, 2.4, r); C.dolu('yen_k', 'altin', E_([(62, -15.4), (66.4, -15.8), (69, 0), (66.4, 15.8), (62, 15.4), (64.6, 0), (62, -15.4)], 60), .95)
    def manset(C): C.dolu('manset', 'altin', E_([(97.6, -8.6), (105.4, -7.4), (106, 0), (105.4, 7.4), (97.6, 8.6), (98, 0), (97.6, -8.6)], 60), 1.1); [C.firca([(x, -6), (x+.5, 0), (x, 6)], .7, (.8, .8), n=20) for x in (99.6, 103.6)]
    T = lambda x, y: (105+(x+40)*.78, y*.78)
    def pence(C):      # bükülmüş parmaklar: hem omuz kavrar hem tırmalar. Tırnak uçları UCP
        yen(C); C.dolu('bp', 'ten', KC.boru([T(-32, 9), T(-24, 16.4), T(-14, 19.6)], [6.4, 5.8, 4.2], 50, .3), 1.05); K_ = [(-18, -8.4), (-15.6, -3), (-16, 3), (-19, 8.4)]; O_ = [(-8.4, -15.6), (-6.2, -6.4), (-7.2, 4.6), (-12.6, 12.6)]
        for i in (3, 0, 2, 1):
            t = UC[i]; w = [5.5, 5.2, 4.7, 3.6] if i != 3 else [4.8, 4.5, 4., 3.2]; k, o = K_[i], O_[i]; C.dolu(f'p{i}', 'ten', KC.boru([T(*k), T((k[0]+o[0])/2, (k[1]+o[1])/2-1), T(*o), T(t[0]-1.6, t[1])], w, 60, .25), 1.05); u = np.array(T(t[0]-2.6, t[1])); C.firca([u+(1.6, -1.3), u+(-.6, 0), u+(1.6, 1.3)], [.4, .6, .4], (.3, .3), n=16)
        C.dolu('el', 'ten', E_([T(*q) for q in [(-40, -8.6), (-31, -11.6), (-21, -12.4), (-15.4, -9), (-13.6, -3), (-14, 3), (-16.6, 9), (-22, 12), (-31, 11.4), (-40, 8.6), (-41, 0), (-40, -8.6)]], 110), 1.1)
        for a, b in (((-19, -7.4), (-33, -5.6)), ((-17.6, -2), (-34, -1.6)), ((-18, 3.4), (-34, 2.6)), ((-20.6, 8), (-33, 6))): C.firca([T(*a), T((a[0]+b[0])/2, (a[1]+b[1])/2-.8), T(*b)], [.9, .5, .2], (.8, .1), n=24)
        manset(C)
    def goster(C):      # gevşek açık el: bilek dışa düşer, parmaklar yelpaze gibi kıvrık, başparmak ayrı (ne yumruk, ne düz avuç, ne tek parmak)
        yen(C); c_, n_ = math.cos(.52), math.sin(.52); G = lambda u, v: (104+u*c_-v*n_, u*n_+v*c_)
        C.dolu('bas', 'ten', KC.boru([G(4, -4), G(9, -10.4), G(15, -14.4), G(21, -16.4)], [6.2, 5.6, 4.9, 3.7], 50, .3), 1.05)
        for i, (P, w) in enumerate((([(11, 5.4), (17.6, 9.4), (22, 14), (24, 19.4)], [4.6, 4.3, 3.9, 3.]), ([(13, 2.6), (20.6, 5.6), (26.6, 10), (29.6, 15.8)], [5.1, 4.8, 4.3, 3.3]), ([(14, -1.2), (22, .4), (29, 4), (33.4, 9.4)], [5.3, 5., 4.5, 3.4]), ([(13.4, -5), (21, -5.6), (28.6, -3.8), (34.6, .2)], [5.2, 4.9, 4.4, 3.4]))): C.dolu(f'g{i}', 'ten', KC.boru([G(*q) for q in P], w, 60, .25), 1.05); a, b = P[1], P[2]; C.firca([G(a[0]-.4, a[1]-1.6), G(a[0]+.5, a[1]+1.4)], [.5, .3], (.3, .3), n=10); C.firca([G(b[0]-.2, b[1]-1.4), G(b[0]+.5, b[1]+1.2)], [.45, .3], (.3, .3), n=10)
        C.dolu('el', 'ten', E_([G(*q) for q in [(-2, -6), (4, -7.6), (11, -7.8), (16, -6.6), (17.4, -2.6), (17, 2), (15.4, 6), (11.6, 8.6), (5, 8), (-1, 6.4), (-3, 0), (-2, -6)]], 110), 1.1); C.firca([G(5, -6.6), G(9.4, -2.4), G(9.8, 3.4), G(7, 7)], [.3, .8, .7, .3], (.3, .3), n=24); C.firca([G(14.8, -4.6), G(12.6, .4), G(13, 5)], [.3, .6, .3], (.3, .3), n=18); manset(C)
    def el(C, tut): yen(C); C.el_('el', 103.6, 0, 0, 23. if tut else 31., -1, tut); manset(C)
    for ad, f in (('pence', pence), ('avuc', lambda C: el(C, False)), ('tut', lambda C: el(C, True)), ('goster', goster)): BY.kes(f'sI_k_kas_{ad}', (0, 0), f, (-24, -34, 156, 34), olcek=9, delik=200, ada=80, kontur=1.1)
    def tapinak(C):
        """sütunlu küçük tapınak kapısı: iki yivli altın sütun, kiriş, üçgen alınlık; mil eşiğin ortası"""
        C.dolu('duvar', 'tugla', np.array([(-96, 0), (96, 0), (96, -262), (-96, -262)]), 1.4, ton=[.72, .70, .74]); C.dolu('ic', 'koyu', np.array([(-50, 0), (50, 0), (50, -214), (-50, -214)]), 1.4, ton=[.5, .5, .6], altin=.05)
        for i in range(3): C.dolu(f'bas{i}', 'altin', np.array([(-112-i*8, 10+i*9), (112+i*8, 10+i*9), (112+i*8, 1+i*9), (-112-i*8, 1+i*9)]), 1.2, ton=[.62, .66, .74])
        for s_ in (-1, 1):
            x = s_*72; C.dolu(f's{s_}', 'altin', np.array([(x-15, -12), (x+15, -12), (x+12.6, -212), (x-12.6, -212)]), 1.5, ton=[.80, .84, .90]); [C.firca([(x+u*12.4, -14), (x+u*11.6, -110), (x+u*10.6, -210)], [.7, 1., .7], (.6, .6), n=60) for u in (-.72, -.36, 0, .36, .72)]; C.dolu(f't{s_}', 'altin', np.array([(x-21, 1), (x+21, 1), (x+18, -13), (x-18, -13)]), 1.3, ton=[.74, .78, .86]); C.dolu(f'b{s_}', 'altin', E_([(x-13, -211), (x-22, -218), (x-22, -230), (x+22, -230), (x+22, -218), (x+13, -211), (x-13, -211)], 50), 1.3, ton=[.86, .90, .96])
        C.dolu('kiris', 'altin', np.array([(-110, -230), (110, -230), (110, -256), (-110, -256)]), 1.5, ton=[.74, .78, .86]); [C.firca([(x, -236), (x, -250)], 1.2, (.8, .8), n=10) for x in range(-100, 104, 12)]; C.dolu('alinlik', 'altin', np.array([(-124, -256), (124, -256), (0, -318)]), 1.7, ton=[.80, .84, .92]); C.dolu('alinlik_ic', 'lacivert', np.array([(-88, -263), (88, -263), (0, -306)]), 1.2, altin=.4)
    BY.kes('sJ_tapinak', (0, 0), tapinak, (-140, -330, 140, 44), olcek=4, delik=100)
    for a in yalniz or ('sI_k_kas_goster', 'sI_u_kas', 'sI_k_kas_pence', 'sI_k_kas_avuc', 'sI_k_kas_tut', 'sJ_tapinak'): BY.yap(a)
UCP = [(105+(x+40)*.78, y*.78) for x, y in UC]           # pençenin dört tırnağı: kol parçası birimi (omuz 0,0)
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'beden': beden()
# ---------------------------------------------------------------- CASSANDRA şeridi, N'si düz (164v şeridinin kendi kopyası) ve kubbenin yerine mazgallı kule (164v'nin kendi kulesinden).  python s_J_parca.py serit | kule
def serit():
    import cv2, json, motor; D = motor.__dict__.get('PARCA') or __import__('os').path.join(__import__('os').path.dirname(__file__), '../parca'); im = cv2.imread(f'{D}/c_serit_kassandra.png', -1); js = json.load(open(f'{D}/c_serit_kassandra.json')); o = 8; h, w = im.shape[:2]; r = np.random.default_rng(5)
    x0, y0, x1, y1 = 400, 60, 540, 220; T = lambda P: ((np.array(P, float)-(x0, y0))*o).astype(np.int32); M = lambda: np.zeros(((y1-y0)*o, (x1-x0)*o), np.uint8)
    def cubuk(a, b, wa, wb, n=26):                       # levhanın kendi harfleri gibi: kenarı hafif oynak kalem
        a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.hypot(*(b-a)); m = np.array((-d[1], d[0])); u = np.linspace(0, 1, n)[:, None]; e = lambda: np.convolve(r.normal(0, 1.5, n+6), np.ones(7)/7, 'valid')[:, None]; C = a+(b-a)*u; W_ = (wa+(wb-wa)*u)/2; return np.vstack([C+m*(W_+e()), (C-m*(W_+e()))[::-1]])
    ic = M(); cv2.fillPoly(ic, [T([(440.5, 95), (478, 93.5), (508, 93), (512, 150), (516, 187), (508, 189), (480, 191.5), (453, 192), (451, 168), (447, 140), (443.5, 115)])], 255, cv2.LINE_AA); m = M(); cv2.fillPoly(m, [T(cubuk((501.5, 84), (508.5, 193), 11, 12.5))], 255, cv2.LINE_AA); cv2.fillPoly(m, [T(cubuk((434, 90), (505, 191), 12, 12))], 255, cv2.LINE_AA)
    k = lambda a: cv2.GaussianBlur(cv2.resize(a, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA), (0, 0), .8).astype(np.float32)[..., None]/255; Z = im[y0:y1, x0:x1, :3].astype(np.float32); ak = np.median(Z[Z.min(2) > 200], 0); mur = np.median(Z[Z.max(2) < 60], 0); Z = Z*(1-k(ic))+ak*k(ic); Z = Z*(1-k(m))+mur*k(m); im[y0:y1, x0:x1, :3] = np.clip(Z, 0, 255).astype(np.uint8)
    cv2.imwrite(f'{D}/sJ_serit.png', im); json.dump(js, open(f'{D}/sJ_serit.json', 'w'))
def kule():
    import cv2, json, os; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../parca'); V = '/tmp/claude-0/s/168265060195/scratchpad/truva/duzey/164v_z_4_r.npy'; A = np.load(V, mmap_mode='r'); k = 4; X0, Y0, X1, Y1 = 668, 0, 812, 160; H, W = (Y1-Y0)*k, (X1-X0)*k; f32 = np.float32
    al = lambda a, b, c, d: np.array(A[int(b*k):int(d*k), int(a*k):int(c*k)]).astype(f32); q = lambda v: int(round(v*k)); R = np.zeros((H, W, 3), f32); a = np.zeros((H, W), f32)
    # gök: levhanın soldaki açık göğü, fenerin ve kubbe tepesinin yerine
    g = al(441, 0, 521, 104); g = np.hstack([g, g[:, ::-1]])[:, :q(110)]; gx = q(705-X0); w = g.shape[1]; S_ = np.zeros((H, W, 3), f32); S_[:g.shape[0], gx-q(9):gx-q(9)+w] = g; P = np.array([(706, -9), (766, -9), (766, 70), (789, 82), (789, 101), (695.5, 101), (697.5, 84), (706, 72)], float); m = np.zeros((H+40, W), np.uint8); cv2.fillPoly(m, [((P-(X0, Y0))*k+(0, 40)).astype(np.int32)], 255); m = cv2.GaussianBlur(m, (0, 0), 1.3*k)[40:].astype(f32)/255; R = S_; a = m
    # kule: mazgal dişi 523.5-541 + boşluk 541-548.5; gövde sol yarı ve aynası
    o = 126/117.5; x_, y_ = 676., 84.; B = np.zeros((H, W, 3), f32); b = np.zeros((H, W), f32); sol = al(523.5, 64, 586.5, 128); gv = np.hstack([sol, sol[:, ::-1]]); gv = cv2.resize(gv, (q(126), q(64*o)), interpolation=cv2.INTER_AREA if o < 1 else cv2.INTER_CUBIC); yy = q(y_-2*o); xx = q(x_-X0); B[yy:yy+gv.shape[0], xx:xx+gv.shape[1]] = gv
    dis = al(523.5, 64, 548.5, 82); dis = cv2.resize(dis, (q(25*o), q(18*o)), interpolation=cv2.INTER_CUBIC); mb = np.zeros((H, W), np.uint8); cv2.rectangle(mb, (xx, q(y_+11.5*o)), (xx+q(126), yy+gv.shape[0]-1), 255, -1)
    for i in range(5):
        x = xx+q(25*o*i); n = min(dis.shape[1], xx+q(126)-x); B[yy:yy+dis.shape[0], x:x+n] = dis[:, :n]; cv2.rectangle(mb, (x, q(y_+.6)), (x+q(17.6*o)-1, q(y_+13*o)), 255, -1)
    b = cv2.GaussianBlur(mb, (0, 0), 1.2).astype(f32)/255; alt = yy+gv.shape[0]; mur = np.array((22, 20, 22), f32)
    for y, kl in ((alt-q(7.5), q(1.5)), (alt-q(1.6), q(3.2))): cv2.line(B, (xx, y), (xx+q(126), y), mur.tolist(), kl, cv2.LINE_AA)
    for i in range(22): x = xx+q(3+i*5.75); cv2.line(B, (x, alt-q(7)), (x, alt-q(1.5)), mur.tolist(), q(1.1), cv2.LINE_AA)
    for x in (xx+q(1.1), xx+q(126-1.1)): cv2.line(B, (x, q(y_+1)), (x, alt), mur.tolist(), q(2.4), cv2.LINE_AA)
    T = b+a*(1-b); C = (B*b[..., None]+R*(a*(1-b))[..., None])/np.maximum(T, 1e-4)[..., None]; cv2.imwrite(f'{D}/sJ_kule.png', np.dstack([np.clip(C, 0, 255), T*255]).astype(np.uint8)); json.dump(dict(olcek=k, x0=float(X0), y0=float(Y0), mil=[739., 120.], kaynak='164v_z'), open(f'{D}/sJ_kule.json', 'w'))
if __name__ == '__main__' and sys.argv[1:] == ['serit']: serit()
if __name__ == '__main__' and sys.argv[1:] == ['kule']: kule()
if __name__ == '__main__' and sys.argv[1:] == ['goster']: beden(('sI_k_kas_goster',))
