"""L04: çayır ve dökülen altın masal. Tek sabit kadraj. Çobanlar ayakta uyukluyor; genç adam soldan yürüyerek gelir (elleri arkasında, gezer gibi), önlerinde durur, bize bakar, sırtını döner, bileklerini KENDİSİ uzatır; çoban sıçrayıp uyanır, ip dolanır.
Yürüyüş: 12 evreli gerçek adım (s_L_yuru_yap.py); evre gidilen yoldan okunur, basan ayak yerinden oynamaz. Sonra ışık söner: altın Odysseus; "Kuzenimdi": lacivert mine pul pul dökülür, altından atın içi ve parmağı dudağında aynı adam çıkar."""
from motor import *
from zaman import A
import oyun as O, portre, masal as MS, ic2 as IC, s_L_pul as PUL, s_L_ad as AD, s_E_yuz as YUZ, s_L_yuru_yap as YY
import s_L_kayit as KYT
YY.taze()
t4 = A('L04'); tBAS = KYT.tSON; tBEN1 = A('L04@beni'); tYAK = A('L04@yakalamadı'); tON = A('L04@önlerine'); tBUM = A('L04@ben#2')+.02; tCIK = A('L04@çıktım'); tOD = A('L04@Odisseus'); tHIC = A('L04@hiç'); tDEM = A('L04@demiştim'); tKUZ = A('L04@Kuzenimdi'); tAT = A('L04@Atın'); tVAR = A('L04@vardı'); tSON = A('L04$'); tDIS = min(tSON+.42, A('L05')-.30)
tDUR = tYAK+.46; tDON = min(tON-.02, tBUM-.44); tKAR = max(tCIK+.62, tOD-.34)                    # durur; sırtını döner; dünya kararır
KAM = (1690., 2361., .975); KOD = (1225+(960-430)/3.3, 1955-(672-540)/3.3, 3.3)                  # çayır kadrajı (ayaklar alt beşte birin üstünde); Odysseus karesi: portre solda
XA, XB, XC = 752., 1264., 1308.; YER_ = 2694.
def kam(t): z = KAM[2]*(1+.012*(t-tBAS)); a, b = el(t, 2., 31); s = O.sars(t, [(tBUM, 8.)]); return KAM[0]-6*(t-tBAS)+(a+s[0])/z, KAM[1]+(b+s[1])/z, z
def temas(F, k, x, y, en, a=.55, boy=17.):               # ayak dibinde temas karanlığı
    X, Y, z = k; q = z*S; cx, cy = (x-X)*q+W/2, (y-Y)*q+H/2; r = en*q*1.7; x0, y0, x1, y1 = max(0, int(cx-r)), max(0, int(cy-boy*q*2.4)), min(W, int(cx+r)), min(H, int(cy+boy*q*2.4))
    if x1 > x0 and y1 > y0: d = ((xx[y0:y1, x0:x1]-cx)/(en*q*.62))**2+((yy[y0:y1, x0:x1]-cy)/(boy*q))**2; F[y0:y1, x0:x1] *= (1-a*np.exp(-d*1.1))[..., None]
# ---------- genç adam
def genc_x(t):
    u = kis((t-tBAS+.02)/(tDUR-tBAS+.02)); x = XA+(XB-XA)*(1-(1-u)**1.32); g = O.vur(t, tBUM-.03, .15, 0., .10); return x+(XC-XB)*g
def evre(t):
    """yürüyüş evresi gidilen yoldan: sağa giderken ileri, çarparken iki ayakla küçük bir geri sekiş"""
    x = genc_x(t); return .5-(XB-min(x, XB))/(2*YY.ADIM)
def genc(K, k, t):
    x = genc_x(t); du = kis((t-tDON)/.23); ay = du < .5; sx = 1-.38*math.sin(math.pi*du); f = -1 if ay else 1; i = int(math.floor(evre(t)*YY.N+.5)) % YY.N; al = parca(f'sL_yuru_{i:02d}'); ty = al.j['ty']; y = YER_-24*math.sin(math.pi*du)-13*math.sin(math.pi*kis((t-tBUM+.03)/.15)); yur = float(t < tDUR); uz = O.vur(t, tBUM-.05, .13, 0., .15)*(1-.35*float(sg(t, tCIK+.2, tCIK+.5))); bag = t > tCIK+.16
    eg = f*(-.035*yur*(1-float(sg(t, tDUR-.3, tDUR)))-.02*math.sin(4*math.pi*evre(t))*yur)-.075*uz+.006*math.sin(t*1.9); temas(K[0], k, x-20*f, YER_, 170)
    kw = dict(ayna=ay, sx=sx); koy(K, al, x, y, k, **kw); c, s = math.cos(eg), math.sin(eg); bx, by = x, y-368+ty
    P = [(1110, 2010), (1400, 2010), (1105, 2140), (1400, 2140), (1180, 2322), (1350, 2322), (1262, 2100), (1236, 2286), (1292, 2284)]; Q = [(a+(26*uz if a in (1236, 1292) else 0), b-(12*uz if a in (1236, 1292) else 0)) for a, b in P]; koy(K, 'sL_ust_bag' if bag else 'sL_ust_bos', bx, by, k, rot=eg, kukla=(P, Q), **kw)
    n = 1.3*math.sin(t*2.2); dx, dy = -6*f*sx, -314.; hx, hy = bx+dx*c-dy*s, by+dx*s+dy*c-n
    if ay: bk = O.gec(t, [(0, (-1., .1)), (tDUR+.02, (0., 0.)), (tDON-.14, (-1., .1))], .14, 0, .05)       # yürürken önüne, durunca bize, sonra çobana
    else: bk = O.gec(t, [(0, (-1., .1)), (tBUM+.16, (0., 0.))], .12, 0, .05)
    kp = max(O.zarf(t, tDUR+.02, .05, .02, .09), O.zarf(t, tDON+.09, .05, .04, .08), O.zarf(t, tCIK+.44, .06, .02, .10)); gu = .5*O.zarf(t, tDUR+.10, .1, .3, .2)+.45*float(sg(t, tCIK+.15, tCIK+.4)); hr = eg*.5+f*(-.05*O.zarf(t, tDUR+.05, .12, .22, .2))+.05*uz
    portre._koy(K, 'p_sinon_bas', portre.yuz_sinon(bk, kp, portre.soz_agzi(t, 'L04')*.7, 0., gu, 1.), hx, hy, k, 1., hr, kw); return bx+(1264-1262+26*uz)*c-(2290-2322)*s, by+(1264-1262)*s+(2290-2322)*c-12*uz
# ---------- çobanlar: ayakta uyuklar, çarpınca uyanırlar
def ifade(t, uy, ev):
    """uyuklama: göz kapalı, baş ağır ağır düşer, toplanır; uy: uyandığı an"""
    f = dict(YUZ.IF['duz']); u = O.vur(t, uy, .10, 0., .1); s = (t*.55+ev) % 1.; dus = s**1.6 if s < .86 else (1-s)/.14; g = YUZ.kar({**f, 'ac': .0, 'kas': -.15, 'ag': .10+.08*dus}, YUZ.IF['irkil'], kis(u)); m = float(sg(t, uy+.42, uy+.75)); return YUZ.kar(g, YUZ.IF['merak'], m), dus*(1-kis(u)), u
PEL = np.array([(1509, 2080), (1520, 2120), (1514, 2180), (1518, 2230), (1520, 2262), (1517, 2300), (1511, 2350), (1505, 2438)], np.float64)      # çobanın pelerininin iç kenarı (parçanın kendi yeri)
def bekci(K, k, t, el_, on):
    x = 1506.; uy = tBUM+.03; f, dus, u = ifade(t, uy, .15); it = O.zarf(t, tBUM, .05, .05, .5); r = .05*it+.012*math.sin(t*1.3)*(1-kis(u)); y = YER_+8
    if not on: temas(K[0], k, x+10, y, 180); koy(K, 'sE_bekci', x, y, k, rot=r); f['bx'], f['by'] = -.8, .55; c, s = math.cos(r), math.sin(r); koy(K, YUZ.yuz('bk', f, k[2]*S), x+44*c+678*s, y+44*s-678*c+10*dus, k, rot=r-.17*dus+.07*it); return
    fx, fy = x-80-26*O.vur(t, tCIK, .12, .1, .1)+20*it, y-416+7*dus-8*it; ar = -.51+.10*it; ru = lambda a, b, s=.8: (fx+(a*math.cos(ar)-b*math.sin(ar))*s, fy+(a*math.sin(ar)+b*math.cos(ar))*s); q = dict(kalin=5.8, t=t, renk=(.30, .52, .67), koyu=(.07, .08, .11)); sl = 6*math.sin(t*1.9); g = kis((t-tCIK-.02)/.14); a = ru(0, 30)
    O.ip(K, k, [a, ru(6, 52), (ru(6, 52)[0]+3+sl*.5, ru(6, 52)[1]+44), (ru(6, 52)[0]-2+sl, ru(6, 52)[1]+104)], gergin=1., **q)      # elindeki halat
    if g > 0: b = ru(-2, -46); O.ip(K, k, [b, (b[0]+(el_[0]+8-b[0])*g, b[1]+(el_[1]-b[1])*g-70*math.sin(math.pi*g)*(g < 1))], gergin=float(kis(.35+.65*sg(t, tCIK+.14, tCIK+.30))), titre=6*math.exp(-6*max(0, t-tCIK-.2)), sark=110, **q); O.ip(K, k, [b, ru(0, 0)], gergin=1., **q)
    # kol pelerinin altından çıkar: pelerinin iç kenarından ötesi çizilmez, yen gövdenin kumaşı kadar koyudur, kenarda pelerinin gölgesi
    X, Y, z = k; q = z*S; dx, dy = x-1440., y-2700.; Yd = (yy-H/2)/q+Y; Xd = (xx-W/2)/q+X; ke = np.interp(Yd[:, 0], PEL[:, 1]+dy, PEL[:, 0]+dx).astype(f32)[:, None]; ic_ = np.clip((ke-Xd)*q+.5, 0, 1); yol_ = (Xd-fx)*math.cos(ar)+(Yd-fy)*math.sin(ar); yen = np.clip((yol_-40.)*q*.5+.5, 0, 1); gol = .50*np.exp(-np.clip(ke-Xd, 0, None)/11.)
    koy(K, 'sE_coban_el', fx, fy, k, sc=.8, rot=ar, maske=(ic_*(1-yen)).astype(f32), ton=(.86, .85, .85), golge=.35, gx=1, gy=8, gb=6); koy(K, 'sE_coban_el', fx, fy, k, sc=.8, rot=ar, maske=(ic_*yen).astype(f32), ton=(.60, .56, .54)); b0, b1 = max(0, int((fy-75-Y)*q+H/2)), min(H, int((fy+60-Y)*q+H/2)); a0, a1 = max(0, int((fx+40-X)*q+W/2)), min(W, int((x+90-X)*q+W/2)); m = (gol*ic_)[b0:b1, a0:a1]; K[0][b0:b1, a0:a1] *= 1-m[..., None]; K[1][b0:b1, a0:a1, 0] *= .45
def arkadaki(K, k, t, no, x, y, sc, uy, ev, by):
    ad = f'l_kisi_{no}'; f, dus, u = ifade(t, uy, ev); p = parca(ad); it = O.zarf(t, uy, .06, .06, .5); P, Q = O.omurga(p, t, .03*it+.008*math.sin(t*1.1+ev), 0., 1., ev*9); n = parca(ad+'_bas').mil; nx, ny, na = O.tasi(P, Q, *n); temas(K[0], k, x, y, 190); koy(K, p, x, y, k, sc=sc, kukla=(P, Q)); hx, hy = x+(nx-p.mil[0])*sc, y+(ny-p.mil[1])*sc+9*dus
    if by: f['bx'], f['by'] = -.9, .35; koy(K, YUZ.yuz(by, f, k[2]*S*sc), hx, hy, k, sc=sc, rot=na-.14*dus+.05*it)
    else: koy(K, ad+'_bas', hx, hy, k, sc=sc, rot=na-.10*dus+.06*it)
def cayir(t):
    k = kam(t); K = levha('levha_z').ciz(k); F, E = K; F *= 1.42; arkadaki(K, k, t, '07', 2112., 2716., 1.17, tBUM+.26, .62, None); arkadaki(K, k, t, '03', 1806., 2700., 1.17, tBUM+.13, .40, '03'); bekci(K, k, t, None, False); el_ = genc(K, k, t); bekci(K, k, t, el_, True)
    O.toz(F, k, 1498., YER_+4, t, tBUM+.02, en=220, yuk=44, n=10, sure=.8, guc=.26, renk=(.46, .60, .58)); isikla(K, t, kf(t, [(t4, -.5), (tKAR, .1)]), -.6, guc=.8, altin=.9, cam=.35); return K
# ---------- Odysseus ve atın içi
KIC0 = (1500., 492., 2.0); ODX, ODY, ODS = 1547., 500., .98                                       # ic2'de reis'in yüzü ile altın yüz üst üste
def kam_ic(t):
    y = [(tKUZ-.1, KIC0), (tAT-.16, (1506, 490, 2.05), io), (tSON-.02, (1186, 548, 1.34), lambda u: .5-.5*math.cos(math.pi*kis(u))), (tDIS, (960, 807, 26.), gir)]; x, y_, z = yol(t, y); a, b = el(t, 2.4, 33); return x+a/z, y_+b/z, z
def masal(t):
    K = MS.zemin((KOD[0]*.3+960+(t-tOD)*7, 540, 1.), t); K = (K[0].copy(), K[1].copy()); u = .12+.88*kis((t-tOD+.20)/1.0); km = (960., 540., 1.+.02*kis((t-tOD)/3)); MS.ciz(K, 'm_odysseus', km, u, x=ODX, y=ODY, sc=ODS, ortu=1); isikla(K, t, .5, -.6, guc=.6, altin=.8, cam=.8); return K
def ic(t):
    k = kam_ic(t); F = IC.ic(t, olay=[(tKUZ-3, 'biz'), (tAT+.10, 'reis'), (tAT+.95, 'biz')], ses=None, salla=0., isik=.86+1.2*float(sg(t, tSON, tDIS)), kam=k); X, Y, z = k; r = 190*z*S; q = np.exp(-(((xx-((1712-X)*z*S+W/2))/r)**2+((yy-((560-Y)*z*S+H/2))/(r*1.15))**2)); return F*(1+(q*1.05*float(1-sg(t, tSON, tDIS)))[..., None]*np.array((.92, .98, 1.05), f32))      # Odysseus'un yüzüne ışık
def kare(t):
    g = float(sg(t, tKAR, tKAR+.34)); F = None
    if g < 1: F = cayir(t)[0]
    if g > 0: N = masal(t)[0]; F = N if g >= 1 else F*(1-g)**1.4+N*g
    if t > tKUZ-.06: F = PUL.dok(F, ic(t), t, tKUZ+.02, merkez=(1390, 620))
    cik_ = float(gir(kis((t-tAT+.02)/.46)))
    if g > .2 and cik_ < 1:                              # önde portre: masalı o anlatıyor
        K = (F, np.zeros((H, W, 3), f32)+np.array((0, .5, .5), f32)); b = O.gec(t, [(0, (0., 0.)), (tHIC, (-.2, -.9)), (tDEM-.05, (0., 0.))], .16, 0, .05); om = O.zarf(t, tDEM+.04, .12, .18, .3); w = float(cik(kis((t-tKAR-.08)/.42))); a, c = el(t, 2.2, 31); px, py = 430-70*(1-w)+a, 672+c
        portre.sinon(K, px-760*cik_, py+260*cik_, 660*(1+.02*kis((t-tKAR)/3)), bakis=b, agiz=portre.soz_agzi(t, 'L04')*.7, omuz=om, gulus=.6*float(sg(t, tKUZ+.1, tKUZ+.4)), kirp=O.zarf(t, tKUZ-.30, .06, .02, .1), nefes=.5+.5*math.sin(t*1.6), a=float(sg(g, .2, 1.)), golge=.5, gx=14, gy=10, gb=16); isikla(K, t, -.6, -.5, guc=.7, altin=.8, cam=.3); F = K[0]
    F = parla(F, .84, 16, .34)
    if t > tKUZ+1.2: F = yolbul(F, kam_ic, t, 30, .5)
    return O.ortu(F, float(sg(t, tDIS-.20, tDIS-.02)), (.93, .95, .97))
