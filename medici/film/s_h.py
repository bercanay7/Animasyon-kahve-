"""H: Avuç içi kadar bir teşekkür. 1480"""
from canli import *; from figur import _p; from esya import _kanat
from s_ab import golge, _duv, haliclik
from s_c import nokta, defter, bos_, acan, tuy_kalem
from s_ef import yarif, sutun1, df_lorenzo, df_savas, karart, SD, _cd, sutunlar, muhur, _h2, NAP2, IST2
def fbas(ters=True, **k): return T(tek(boyun()+govde('kizil', 'agac', 1.12, 'lapis', 'altin')+yuz(burun=.9, kemer_=.75, **k)+sakal('agac', .35, .04)+ad_(kavuk(), 'yelken', ('kalsedon',)), 'K|fatih|yari'), olc(-1 if ters else 1, 1))
def bos_madalya(r=300): return [p for p in madalyon(r)]
def fatih_madalya(r=300, ton=.0): return madalyon(r, T(doktur(fbas(False), 'altin', ton), tasi(0, -r*.12)@olc(r/300*1.55)))
def s_istek(t):
    O = _cd+sutunlar((140, 1790)); a = b('H01'); O += T(bos_madalya(270), tasi(1210, 470)); q = sz('H01', 'Floransa')-.2; return O+kolla(yarif(t, 520, 400, 2.05, True, bak=-.1+.3*math.sin((t-a)*.9), kas=.2, agiz=0), uzan((652, 690), (910, 800+6*math.sin(t*1.5)), 'kizil', (152, 140, 98), 130, elo=2.6, tut=.1, manset='altin'))
ekle(b('H01', -.95), s_istek, 1.7, kam=[(b('H01'), 1130, 480, 1.35), (sz('H01', 'adam')+.6, 900, 540, 1.08), (sz('H01', 'değil'), 920, 540, 1.12)])
# --- Venedik
def saray(x, y, w, h, tas, s, kat=3):
    n = max(2, int(w//78)); O = [Parca(kutu(x, y-h, w, h), tas, 5200+s, .1, 1., -.10, (.1, .4, .12), dikis=1.), Parca(kutu(x-8, y-h-18, w+16, 24), 'fildis', 5201+s, ton=-.1, dikis=.9)]+[Parca(kutu(x+8+i*30, y-h-40, 14, 24), 'fildis', 5202+s+i, ton=-.05, dikis=.5) for i in range(int(w//30))]
    for j in range(kat):
        yy = y-h+(j+1)*h/kat-16; O += [Parca(kutu(x+4, yy+6, w-8, 8), 'fildis', 5230+s+j, ton=-.12, dikis=.5)]
        for i in range(n): xx = x+w*(i+.5)/n; O += [Parca(kemer(xx, yy, 46, h/kat*.66, 1.), 'fildis', 5240+s+j*9+i, ton=-.02, dikis=.8), Parca(kemer(xx, yy-2, 30, h/kat*.54, 1.), 'gece' if (i*3+j) % 4 else 'altin', 5270+s+j*9+i, ton=.0, dikis=.6)]
    return O
def _ven():
    O = ufuk([('gok', .05), ('gok', .15), ('kalsedon', .05), ('mercan', -.05)], -20, 760, 261); 
    for i, (x, w, h, ts) in enumerate(((-60, 330, 520, 'mercan'), (290, 300, 440, 'fildis'), (1290, 290, 480, 'siena'), (1600, 380, 540, 'mercan'))): O += saray(x, 800, w, h, ts, i*100)
    return O+saray(610, 800, 660, 580, 'fildis', 500, 2)+[Parca(kutu(-60, 796, 2040, 46), 'boz', 5700, ton=-.15, dikis=1.)]
_vn = _ven()
def firca(k=1.): return T([Parca(serit([(0, 60), (0, -90)], (8, 11), 3), 'agac', 5710, ton=.1, dikis=.7), Parca(kutu(-9, -118, 18, 32), 'gri', 5711, dikis=.6), _p([(-10, -116), (-14, -150), (0, -186), (14, -150), (10, -116)], 'kizil', 5712, .05, (1.4, .5, .3), n=5, dikis=.6)], olc(k))
def s_venedik(t):
    a = sz('H01', "Venedik'e"); u = ss((t-a+.4)/1.7); ac = ara(t, sz('H01', 'bilen')-.3, sz('H01', 'ressam')); bi = b('H02'); git = ss((t-bi-.5)/2.6); O = list(_vn)+kapi(940, 800, 250, 400, ac, ac, 1., s=6100, kton=-.05)+(kapi_isigi(940, 800, 250, ac*.7, 120, 1.))
    BL = lambda x, y, k, yr=0, te=False: tasin(tam('bellini', t, yr, kollar=[((-80, 210), (-150, 170), .9), ((-70, 230), (-130, 260), .7)], bk=yuz_k(t, 'bellini', agiz=.0, bak=-.1))+T(firca(.72), tasi(-150, 160)@don(-.25)), x, y, k, te)
    yu = ara(git, 0, .34)
    if git < .36: O += gorun(BL(940+440*yu, 806-738*.50+44*yu, .50, 1.*(git > 0), git > 0), ac*(1-ara(git, .32, .36)))
    if u < 1 or ac < .9: O += gorun(T(zarf(620, 400, 'altin'), tasi(1900-960*u, 330+300*u-130*math.sin(math.pi*u))@don(-.2*(1-u))@olc(.30-.10*u)), 1-ara(t, sz('H01', 'yapmayı'), sz('H01', 'bilen')))
    O += dalga(t, 836, 1140, 5); gx = 2300-970*ara(t, bi-.6, bi+.8)-1700*ara(git, .46, 1.); return O+(T(gemi(1.6)+gorun(T(tam('bellini', t), tasi(66, -273)@olc(.30)), ara(git, .34, .40)), tasi(gx, 1000+7*math.sin(t*1.7))) if t > bi-.7 else [])
ekle(sz('H01', "Venedik'e")-.55, s_venedik, 1.5, kam=[(sz('H01', 'yazdı'), 1000, 560, 1.0), (sz('H01', 'ressam'), 940, 660, 1.75), (s('H01', .1), 940, 660, 1.8), (b('H02', 1.1), 1060, 640, 1.15), (b('H02', 3.2), 800, 620, 1.12)])
# --- tuval
_TV = (650, 470, 640, 780)
def _fatih_tuval(): x, y, w, h = _TV; return kirp(T(fbas(True), tasi(x-20, y-60)@olc(1.62)), kutu(x-w/2, y-h/2, w, h))
_ft = _fatih_tuval()
def tuval(u, zem='yesil'):
    """u: taşların kaçta kaçı yerinde"""
    x, y, w, h = _TV; O = [Parca(serit([(x-230, 1180), (x-60, -40)], 24, 3), 'agac', 5720, 1.5, dikis=.9), Parca(serit([(x+230, 1180), (x+60, -40)], 24, 3), 'agac', 5721, 1.5, dikis=.9), Parca(kutu(x-w/2-60, y+h/2+16, w+120, 34), 'agac', 5722, ton=-.1, dikis=1.)]+[Parca(kutu(x-w/2-18, y-h/2-18, w+36, h+36), 'agac', 5723, ton=-.3, dikis=1.), Parca(kutu(x-w/2, y-h/2, w, h), 'fildis', 5724, .1, .9, .02, dikis=.8), Parca(kutu(x-w/2, y-h/2, w, h), zem, 5725, .1, 1., -.4, dikis=0, a=min(1, u*3))]
    n = len(_ft); O += [p.kop(tas='fildis', ton=p.ton*.35-.30, ad=None, parla=.5) for i, p in enumerate(_ft) if u*1.25-i/n < .125]          # önce bütün taslak boyasız durur; renkli taşlar üstüne oturur
    for i, p in enumerate(_ft): v = min(1, max(0, (u*1.25-i/n)*8)); O += [p] if v >= 1 else [p.t(tasi(420*(1-otur(v)), 120*(1-otur(v)))).kop(a=p.a*min(1, v*2), kalk=1-v, kes=None)] if v > 0 else []
    return O
_ist_oda = pencereler_ = None
def s_tuval(t):
    a = sz('H02', "Fatih'in"); u = min(1, max(0, (t-a+.3)/2.9)); O = _cd+tuval(u); f = 1 if u < 1 else 0; hx, hy = 1090+60*math.sin(t*5)*f, 560+90*math.sin(t*3.1)*f
    return O+kolla(yari('bellini', t, 1500, 360, 2.1, bak=-.1, egik=.03), uzan((1366, 652), (hx+20, hy+20), 'kara', (138, 128, 90), 110, elo=2.4, tut=.9, manset='fildis', ton=.12))+T(firca(1.2), tasi(hx-8, hy+10)@don(-.9))
ekle(sz('H02', "Fatih'in")-.7, s_tuval, 1.4, kam=[(sz('H02', 'bugün'), 1040, 540, 1.0), (sz('H02', 'yüzünü'), 900, 500, 1.12), (s('H02', .4), 800, 480, 1.25)])
# --- döküm
MX, MY = 1010, 500
_atl = duvar(-60, -60, 1980, 860, 'tugla', 240, 112, 271, -.55)+[Parca(kutu(-60, 850, 2040, 340), 'agac', 272, .1, 1.3, -.30, (1.57, .4, .1), dikis=1.1)]
def s_dokum(t):
    d0 = sz('H03', 'yüzünü')-.6; d1 = sz('H03', 'döktü')+.3; u = ara(t, d0, d1); O = list(_atl); lo = ara(t, sz('H03', 'Muhtemelen')-.2, sz('H03', 'ısmarladı')+.2)
    # maden ocağı ışığı
    O += [Parca(kemer(1690, 850, 330, 420, .5), 'boz', 5730, ton=-.25, dikis=1.), Parca(kemer(1690, 850, 250, 350, .5), 'mercan', 5731, ton=.05+.1*math.sin(t*9), dikis=.8), Parca(egri([(1590, 850), (1610, 740+20*math.sin(t*7)), (1660, 780), (1690, 660+26*math.sin(t*8+1)), (1730, 770), (1770, 720+20*math.sin(t*6+2)), (1790, 850)], n=6), 'altin', 5732, .3, dikis=0)]
    if lo > 0: O += gorun(yari('lorenzo', t, 1560, 400, 2.0, ton=.05), .62*lo)
    M = T(bos_madalya(300), tasi(MX, MY)); O += M+[Parca(daire(MX, MY, 262, n=60), 'kara', 5733, ton=-.2, dikis=.8)]
    if u > 0: y0 = MY+300-600*u; O += kirp(T(fatih_madalya(300), tasi(MX, MY)), egri([(MX-20*(1-u)+330*u**.7*(1+.05*math.sin(q*3+t*5)*(1-u))*math.cos(q), MY-60*(1-u)+330*u**.7*(1+.05*math.sin(q*4-t*4)*(1-u))*math.sin(q)) for q in np.linspace(0, 6.2832, 15)[:-1]], n=5))
    if 0 < u < 1: O += [Parca(serit([(MX-40, 70), (MX-30, 200), (MX-30+4*math.sin(t*20), MY-60)], (15, 12, 8), 6), 'altin', 5734, ton=.35, dikis=.3)]
    dk = ara(t, d0-.5, d0+.1)*(1-ara(t, d1, d1+.6)); O += T([_p([(-90, -60), (90, -60), (76, 40), (0, 74), (-76, 40)], 'gri', 5735, -.2, (.8, .5, .3), n=6, sert=(0, 1), dikis=1.), Parca(kutu(-84, -66, 168, 18), 'altin', 5736, ton=.3, dikis=.5)], tasi(MX-120, 50+60*(1-dk)-200*(1-dk))@don(.55*dk))
    H_ = A(700, 372+70*(1-dk)); C_ = A(MX-196, 62-150*(1-dk)); O += [Parca(serit([H_+A(-60, 40+q*9), (H_+C_)/2+A(q*16, q*10), C_+A(4, q*30)], (11, 13, 9), 6), 'gri', 5737+q, ton=-.25, dikis=.7) for q in (-1, 1)]          # uzun maşa
    O += [Parca(A((MX-190, 858), (MX-150, 770), (MX+150, 770), (MX+190, 858)), 'agac', 5740, ton=-.1, dikis=1.)]                                                                    # kalıbın sehpası
    return O+kolla(yari('usta', t, 330, 420, 2.0, True, bak=-.1, renk='siena'), uzan((464, 690), tuple(H_), 'siena', (132, 122, 84), 120, elo=2.5, tut=.95, manset='agac', ton=-.12, ten='ten2'))
ekle(b('H03', -.75), s_dokum, 1.6, kam=[(b('H03'), 760, 520, 1.06), (sz('H03', 'döktü'), MX-60, MY, 1.35), (sz('H03', 'Muhtemelen'), 1120, 500, 1.12), (sz('H03', 'teşekkürdü')+.5, 1080, 500, 1.3)])
# --- defter 3
def df_medal(): x = goz_yer(2); return T(fatih_madalya(66), tasi(x, 696))
def sutun2(): return df_lorenzo()+df_savas()+acan(1, 'halk')+ad_yaz(1, 'LORENZO')
def df_katil(): return kirp(oyuk(uygula(tasi(goz_yer(2)+14, 256)@olc(.88), siluet(tam('katil'))), kenar=.6, ad='bosluk2'), goz_ic(2))
def taban(n): return karart(list(defter_sayfa()), 1, goz_yer(1))+[p for i in range(7) if i >= n for p in bos_(i)]+(sutun1() if n > 0 else [])+(sutun2() if n > 1 else [])
def s_d3(t):
    f = kon(t, sz('H04', 'avuç')+.05, .55); v = ara(t, b('H04', -.2), b('H04', .4)); return taban(3)+df_katil()+dus(df_medal(), f, -170)+acan(2, 'fatih')+gorun(ad_yaz(2, 'KATİL'), v)
ekle(b('H04', -.85), s_d3, 1.6, sinir=SD, kam=[(b('H04'), 1330, 430, 1.35), (sz('H04', 'yazılır'), 1330, 440, 1.5), (sz('H04', 'avuç')-.1, 1330, 556, 1.08), (s('H04', .5), 1330, 566, 1.0)])
# --- topuk
_h4 = Har(17.75, 40.45, 215); OTR, AVL = _h4.B(18.49, 40.15), _h4.B(19.45, 40.45)
def s_topuk(t):
    a = sz('H05', "Fatih'in"); O = list(_h4.parca()); c = sz('H05', 'düştü')-.2
    for i in range(9):
        u = ss((t-a-.1*i)/2.4); P0, P1 = AVL+A(-60+(i % 3)*52, -20+(i//3)*60), OTR+A(34+(i % 3)*46, -62+(i//3)*52); P = P0+(P1-P0)*u; O += T(gemi(.24, arma='kizil'), tasi(P[0], P[1]+3*math.sin(t*3+i))) if t > a-.4 else []
    r = R(4)
    for i in range(26): q, d = r.random()*6.28, 10+215*r.random()**.8; e = r.random(); P = OTR+A(-60+d*math.cos(q)*.8, -20+d*math.sin(q)); v = ara(t, c+d*.008+e*.2, c+d*.008+e*.2+.35); O += oyuk(P+A(*[0, 0])+T_kes(i, 24+16*e), kenar=.5, a=v) if v > 0 and _h4_ic(P) else []
    return O
def T_kes(i, r): q = np.linspace(0, 6.28, 7)[:-1]+i; return np.stack([r*np.cos(q)*(1+.2*np.sin(q*3+i)), r*np.sin(q)], -1)
def _h4_ic(P):
    from harita import _bolge
    try:
        import shapely.geometry as g; B_ = _bolge(); it = [q for q in B_ if q[0] == 'italya'][0]; geo = [x for x in it if hasattr(x, 'contains')][0]; bo = _h4.bo+(P[0]-960)/_h4.k; me = _h4.en-(P[1]-540)/_h4.k; en = math.degrees(2*math.atan(math.exp(math.radians(me)))-math.pi/2); return geo.contains(g.Point(bo, en))
    except Exception: return P[0] < OTR[0]-6
yerde(b('H05', -.1), sz('H05', 'öldü')+.2, 'İtalya', _h4.B(16.35, 40.95), 0, 72); yerde(b('H05', -.1), sz('H05', 'öldü')+.2, 'Osmanlı', _h4.B(20.05, 41.35), 0, 72)
ekle(b('H05', -.75), s_topuk, 1.6, kam=[(b('H05'), 960, 540, 1.0), (sz('H05', 'çıktı'), 1080, 580, 1.3), (sz('H05', 'öldü')+.3, 1100, 590, 1.55)])
def s_onbes(t):
    a = sz('H05', 'Papa'); O = ufuk([('gok', -.1), ('kalsedon', -.05), ('mercan', -.15)], -20, 640, 281)+dalga(t, 600, 1140, 7); af = sz('H05', 'bağışladı'); ac = ara(t, af-.9, af-.2); g0 = sz('H05', 'karşı')-.5; g1 = sz('H05', 'gemisi')+.2
    korku = ara(t, a-.1, a+.4)*(1-ara(t, af-1.2, af-.4)); O += yari('papa', t, 1590+8*math.sin(t*26)*korku*.4, 360, 1.9, kas=.8*korku-.3*(1-korku), bak=-.3, agiz=.3*korku+.4*(konusur(t, 'H05') if t > sz('H05', 'istedi') else 0))
    X, Y = 900, 470; w = ara(t, a+.3, a+1.3); W_, H__ = 560, 350
    if w > 0:
        Z_ = [Parca(kutu(-W_/2, -H__/2, W_, H__), 'fildis', 5800, .1, .8, -.10, dikis=1.)]; kap = [Parca(A((-W_/2, -H__/2), (W_/2, -H__/2), (0, -H__/2+(H__*.62)*(1-2*ac))), 'fildis', 5801, .4, .8, .02+.1*ac, (1.57, .3, .1), dikis=.9)]
        on = [Parca(A((-W_/2, H__/2), (W_/2, H__/2), (W_/2, -H__/2), (0, H__*.10), (-W_/2, -H__/2)), 'fildis', 5802, .2, .8, .04, (-1.57, .2, .1), dikis=.9)]; mh = muhur(44, 40) if ac < .1 else T(muhur(44, 40), tasi(70*ac, 180*ac))
        M = tasi(X+500*(1-w), Y+3*math.sin(t*1.6))@don(-.06); G_ = []; D_ = []
        for i in range(15):
            u = ss((t-g0-(g1-g0)*i/15)/1.1)
            if u <= 0: continue
            hx, hy = 150+(i % 5)*250+(i//5)*70, 760+(i//5)*130; P = A(X, Y-60)*(1-u)+A(hx, hy)*u+A(0, -170*math.sin(math.pi*u)); q = T(gemi(.12+.32*u, arma='altin'), tasi(P[0], P[1]+4*math.sin(t*2+i))); G_ += q if u < .35 else []; D_ += [(hy, q)] if u >= .35 else []
        O += (T(kap, M) if ac > .5 else [])+T(Z_, M)+G_+T(on, M)+(T(kap, M) if ac <= .5 else [])+(gorun(T(mh, M@tasi(0, 26)), 1-ara(ac, .5, 1)))+[p for _, q in sorted(D_, key=lambda z: z[0]) for p in q]
    return O
ekle(sz('H05', 'Papa')-.6, s_onbes, 1.4, kam=[(sz('H05', 'Papa'), 1300, 480, 1.3), (sz('H05', 'bağışladı'), 1200, 500, 1.2), (sz('H05', 'karşı'), 1000, 560, 1.05), (s('H05', .6), 960, 600, 1.0)])
