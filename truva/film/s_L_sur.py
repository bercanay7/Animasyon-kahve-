"""L05-L06: o resmin önünde, sırtı olaya dönük; arkasında 164v: tanrıçanın heykeli ve sur. Bütün dünya konumları 164v birimi."""
from motor import *
from zaman import A, Z
import oyun as O, portre, masal as MS, yilan as Y, tugla as TG, kass_oyna as KO, at_goz
from at import at, mizrak
T1 = Z['SAHNE']['M']; t5 = A('L05'); tBAS = min(A('L04$')+.42, t5-.30); tGON = A('L05@göndermedim'); tONL = A('L05@onlar'); tTAN = A('L05@tanrıların'); tAMA = A('L05@Ama'); tYAR = A('L05@yaradılar'); t5S = A('L05$')
t6 = A('L06'); tY1 = A('L06@yetmedi'); tGE = A('L06@bin'); tY2 = A('L06@yetmedi#2'); tAS = A('L06@Aşil'); tY3 = A('L06@yetmedi#3'); t3S = A('L06@yetmedi#3$'); tBE = A('L06@Ben'); tAG = A('L06@ağladım'); tAGS = A('L06@ağladım$'); tDU = A('L06@duvarı'); tKE = A('L06@kendileri'); tYI = A('L06@yıktılar'); tYS = A('L06$')
tKOP = max(tAG+.34, tAGS-.10); tTIK = max(tKOP+.30, tDU-.05); tDUV = tTIK+.10; tATG = min(tYI-.05, T1-1.75); tGOZ = max(tATG+.62, T1-1.15)        # damla çeneden kopar, yere değer, duvar başlar, at girer, göze dalınır
DAM = (646., 676.)                                                                               # damlanın düştüğü yer: surun dibi
def sig(k): x, y, z = k; return max(960/z+.5, min(1055-960/z-.5, x)), max(540/z+.5, min(1415-540/z, y)), z
ATX = 196.; GZ = (464.5+ATX, 689.); KGZ = (GZ[0], GZ[1]+1., 14.6)                                # baskıdaki atın iki gözünün ortası
def kam(t):
    y = [(tBAS, (735, 790, 6.5)), (t5+.22, (634, 742, 2.36), cik), (tONL-.10, (640, 740, 2.40), io), (tONL+.38, (728, 744, 2.98), git), (tAMA-.12, (733, 742, 3.05), io), (tAMA+.40, (690, 730, 2.80), io), (t6-.34, (688, 728, 2.84), io), (t6+.02, (578, 566, 3.42), git), (t3S, (584, 566, 3.52), io), (tKOP, (590, 568, 3.6), io),
         (tTIK-.02, (644, 640, 4.0), gir), (tDUV+.35, (646, 628, 3.86), cik), (tATG+.02, (640, 616, 3.60), io), (tGOZ-.10, (648, 640, 4.1), io), (tGOZ+.34, KGZ, git)]
    x, y_, z = yol(t, y); a, b = el(t, 2.*(1-float(sg(t, tGOZ-.2, tGOZ+.2))), 41); s = O.sars(t, [(tY1-.02, 5.), (tY2, 13.), (tY3, 17.), (tTIK, 5.), (tDUV+.05, 9.), (tDUV+.40, 16.), (tDUV+.72, 13.)]); x, y_, z = sig((x, y_, z)); return x+(a+s[0])/z, y_+(b+s[1])/z, z
# ---------- önde duran portre
def yer_por(t):
    """x, y, boy (1080p)"""
    y = [(tBAS, (-420., 860., 700.)), (tBAS+.12, (-420., 860., 700.)), (t5+.16, (344., 712., 716.), lambda u: cik(u)*(1+.10*math.sin(math.pi*u))), (tAMA-.05, (344., 712., 716.)), (tAMA+.35, (430., 690., 800.), io), (t6-.30, (434., 690., 806.)), (t6+.05, (330., 716., 706.), git), (t3S+.05, (334., 716., 712.)), (tBE+.16, (760., 560., 1010.), git), (tKOP, (752., 566., 1030.), io)]
    x, yy_, b = kf(t, y)
    if t > tKOP: u = (t-tKOP)/.36; yy_ -= 1500*u**2.1; x -= 60*u
    return x, yy_, b
def portre_koy(K, t):
    x, y, b = yer_por(t)
    if y < -b*1.0 or x < -400: return None
    bak = O.gec(t, [(0, (-1., .1)), (t5+.08, (0., 0.)), (tONL+.10, (-.25, -1.)), (tTAN+.62, (0., 0.)), (tY1-.10, (-.9, -.1)), (tY1+.24, (0., 0.)), (tY2-.30, (-.9, 0.)), (tY2+.26, (0., 0.)), (tY3+.30, (-.2, -.9)), (tBE-.06, (0., 0.))], .14, 0, .05)
    kp = max([O.zarf(t, q-.01, .03, .05, .10) for q in (tY1-.03, tY2, tY3)]+[O.zarf(t, tGON+.55, .06, .02, .1), .22*float(sg(t, tBE, tAG)), O.zarf(t, tAG+.02, .08, .02, .14)*.8]); om = O.zarf(t, tGON+.10, .14, .26, .3); irk = O.zarf(t, tY2, .04, .02, .2)+1.3*O.zarf(t, tY3, .04, .02, .25)
    ya = .10*float(sg(t, tBE-.05, tAG+.05)) if t < tAG+.06 else .10+.90*kis((t-tAG-.06)/max(.1, tKOP-tAG-.06))**1.25; gu = .65*float(sg(t, tAMA, tAMA+.35))*(1-float(sg(t, t6-.2, t6+.1))); ag = portre.soz_agzi(t, ['L05', 'L06'])*.7
    portre.sinon(K, x, y+7*irk, b, bakis=bak, kirp=kp, agiz=ag, omuz=om+.35*irk, gulus=gu, yas=ya if t > tBE-.05 else 0., bas=.35*float(sg(t, tBE, tAG))+.10*irk, nefes=.5+.5*math.sin(t*1.6), golge=.55, gx=16, gy=10, gb=18, ton=(.97, .96, .95)); return x, y, b
# ---------- L05: iki yılan tanrıçanın ayağına, kalkanının altına
YOL = np.array([(300, 960), (395, 930), (470, 905), (545, 912), (620, 896), (690, 908), (760, 892), (826, 900), (868, 884), (900, 868), (926, 880), (952, 892), (980, 884)], float)
def yilanlar(K, k, t, hangi):
    """1. (mavi) önden gider, kalkanın ardına süzülür; 2. (yeşil) yolda durup dönüp genç adama bakar, sonra o da gider"""
    n = Y.yol_boyu(YOL); D = np.zeros(len(YOL)); D[-4:] = (-.6, -1., -1., -1.)
    u = kis((t-tBAS)/(tTAN+.45-tBAS)); h1 = 250+(n-262)*(u*u*(3-2*u)); P, d = Y.yol_uzerinde([(x, y-10) for x, y in YOL], h1, 300, D); Y.yilan(K, P, k, t, 11.5, derin=d, hangi=hangi, renk='mavi', dil=.5+.5*math.sin(t*9), tohum=2, golge=.35)
    g = float(io((t-tONL+.12)/.40)); s = O.vur(t, t5+.18, .30, 0, .08); v = kis((t-tONL-.05)/(tYAR-tONL+.2)); h2 = 372+(n-430)*(v*v*(3-2*v)); Q, d2 = Y.yol_uzerinde([(x, y+14) for x, y in YOL], h2, 330, D)
    if g < 1:                                          # dönüp bakan duruş: boyun yukarı, baş geriye (sola)
        m = len(Q); sal = 5*math.sin(t*2.3); kal = O.zarf(t, tGON+.16, .12, .3, .3); C = np.array([(566+sal-6*kal, 742-4*kal), (594+sal, 730), (628+sal*.8, 738), (650+sal*.5, 772), (640, 812), (606, 846), (588, 880), (610, 908), (588, 924), (530, 920), (468, 918), (396, 940), (310, 968)]); C[:8, 1] += (1-s)*150*np.linspace(1, 0, 8); R = Y.egri(C, 60); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1))]; q = np.linspace(0, min(L[-1], 470), m); R = np.stack([np.interp(q, L, R[:, 0]), np.interp(q, L, R[:, 1])], 1); Q = R*(1-g)+Q*g; d2 = d2*g
    Y.yilan(K, Q, k, t, 13., derin=d2, hangi=hangi, renk='yesil', dil=float(O.zarf(t, tGON-.55, .08, .2, .1)+O.zarf(t, tGON+.5, .08, .2, .1)+(.5+.5*math.sin(t*10))*(t > tTAN)), tohum=1, golge=.35)
def kalkan_bas(K, k, t):
    """"işime yaradılar": kalkanın üstünden yeşil baş uzanır, göz kırpar gibi dilini çıkarır"""
    u = O.vur(t, tAMA+.10, .30, 0, .12)
    if u <= 0: return
    P = [(858-10*u, 742-34*u), (872-4*u, 734-34*u), (888, 744-26*u), (896, 772-10*u), (894, 812), (890, 846)]; R = Y.egri(P, 40); Y.yilan(K, R, k, t, 12.5, derin=-np.ones(len(R)), hangi='arka', renk='yesil', dil=float(O.zarf(t, tYAR+.02, .08, .30, .15)), agiz=.12, tohum=1, golge=.3)
# ---------- L06: üç altın saldırı
def maske_sur(k): X, Y_, z = k; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.array(TG.SUR, np.float64)-(X, Y_))*z*S+(W/2, H/2))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(f32)/255
CEN = [(566+i*18.4+(i % 3)*1.6, 512+3*math.sin(i*2.2), 50+5*math.sin(i*3.1), .10+.05*math.sin(i*1.7)) for i in range(10)]
def yillar(K, k, t):
    """on altın çentik: tak tak tak; sonra yaldızı pul pul dökülür"""
    F, E = K; X, Y_, z = k
    for i, (x, y, b, eg) in enumerate(CEN):
        t0 = t6-.02+i*max(.030, (tY1-.10-t6)/10); u = (t-t0)/.05
        if u <= 0: continue
        u = min(1, u); d = tY1+.10+.05*((i*7) % 10); v = max(0., t-d); P = np.array([(x+eg*b*(q-.5), y+b*(q-.5)) for q in np.linspace(0, u, 9)]); a = 1-float(sg(v, .25, .62)); n = 6
        if v == 0: e = (P-(X, Y_))*z*S+(W/2, H/2); cizgi(F, e, 4.6*z*S*np.linspace(.5, 1.25, 9), ALTIN, 1., E=E, golge=.5, uc=(.2, .4))
        elif a > 0:                                    # dökülen parçalar
            for j in range(n): r = np.random.default_rng(i*17+j); c = (j+.5)/n; px, py = x+eg*b*(c-.5)+(r.random()-.5)*30*v, y+b*(c-.5)+.5*560*v*v*(.7+.6*r.random())-14*v; th = 1.5+(r.random()-.5)*9*v; q = b/n*.55; e = (np.array([(px-math.cos(th)*q, py-math.sin(th)*q), (px, py), (px+math.cos(th)*q, py+math.sin(th)*q)])-(X, Y_))*z*S+(W/2, H/2); cizgi(F, e, 4.4*z*S*abs(math.cos(v*11+j)), ALTIN, a, E=E)
        O.kivilcim(F, k, x, y+b*.5, t, t0+.04, n=7, hiz=150, sure=.35, r=2.4, tohum=i, guc=.8)
FILO = [('m_gemi_3', -118, -34, .27, 1), ('m_gemi_2', -78, -16, .26, 0), ('m_gemi_1', -28, -4, .27, 0), ('m_gemi_2', -160, 10, .30, 0), ('m_gemi_1', -112, 22, .32, 0), ('m_gemi_1', 18, 26, .25, 0), ('m_gemi_2', -44, 40, .33, 0)]
def donanma(K, k, t):
    """altın dalganın sırtında gemiler sura koşar, çarpınca toza döner"""
    a = tGE-.22; u = kis((t-a)/(tY2-a)); x0 = 250+(640-250)*(u**1.7); v = kis((t-tY2)/.95); y0 = 640
    if t < a or v >= 1: return
    for i, (ad, dx, dy, sc, ay) in enumerate(FILO):
        x, y = x0+dx, y0+dy+5*math.sin(t*7+i*1.9); kw = dict(x=x, y=y, sc=sc)
        if v == 0: MS.ciz(K, ad, k, min(1., .35+u*2.2), rot=.10*math.sin(t*6+i*2)-.10*u, sx=-1 if ay else 1, parlak=1.05, ortu=.75, kivilcim=0, **kw)
        else: MS.dagit(K, ad, k, .04+.96*v**.8, ruzgar=(-420-60*i, -330-50*(i % 3)), tane=5200, dusme=500, rot=-.10+.25*v, tohum=i, parlak=1.1, **kw)
    if v == 0: MS.ciz(K, 'm_firtina_orta', k, 1., x=x0-150, y=y0+44, sc=.215, rot=-.03, bukum=MS.dalgali(t*3, 5., 60., 1.4), a=min(1., u*4), ortu=0., parlak=1.05)
    elif v < 1: MS.dagit(K, 'm_firtina_orta', k, .04+.96*v**.8, x=x0-150, y=y0+44, sc=.215, ruzgar=(-260, -560), dusme=900, tane=9000, tohum=11)
    O.kivilcim(K[0], k, x0+30, y0, t, tY2, n=34, hiz=330, sure=.7, r=3., aci=-2.2, yay_=1.1, tohum=4)
def asil(K, k, t):
    """altın Akhilleus: soldan sıçrar, kalkanıyla sura çarpar, pul pul dökülür"""
    a = tAS-.26; u = kis((t-a)/(tY3-a)); v = kis((t-tY3)/1.15)
    if t < a or v >= 1: return
    x = 268+(655-268)*u**1.45; y = 706-92*math.sin(math.pi*u**1.2)*(1-.25*u)-26*u; rt = -.10+.34*u; kw = dict(x=x, y=y, sc=.345)
    if v == 0: MS.ciz(K, 'sL_asil', k, min(1., .30+1.5*u), rot=rt, parlak=1.12, ortu=.85, kivilcim=0, **kw)
    else: MS.dagit(K, 'sL_asil', k, .03+.97*v, kip='pul', hucre=54, ruzgar=(-150, -60), dusme=900, rot=rt-.10*v, parlak=1.12, tane=26000, ortu=.5, **kw)
    O.kivilcim(K[0], k, 716, 600, t, tY3, n=46, hiz=420, sure=.8, r=3.2, aci=-2.6, yay_=1.3, tohum=8)
# ---------- gözyaşı ve duvar
def damla_ciz(K, x, y, r, dy=1., a=1.):
    """altın damla (1080p ekran): altı yuvarlak, üstü sivri"""
    F, E = K; th = np.linspace(0, 2*math.pi, 40); P = np.stack([np.sin(th)*r*(1-.0*np.cos(th)), -np.cos(th)*r], 1); u = np.clip(-P[:, 1]/r, 0, 1); P[:, 0] *= 1-u**1.2*.92; P[:, 1] = np.where(P[:, 1] < 0, P[:, 1]*(1.5+1.2*dy), P[:, 1]); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round((P+(x, y))*S*16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    X0, Y0, X1, Y1 = [int(v) for v in (max(0, (x-r*5)*S), max(0, (y-r*6)*S), min(W, (x+r*5)*S), min(H, (y+r*5)*S))]
    if X1-X0 < 3 or Y1-Y0 < 3: return
    al = m[Y0:Y1, X0:X1].astype(f32)[..., None]/255*a; g = cv2.GaussianBlur(al[..., 0], (0, 0), r*.35*S); nx, ny = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1); q = max(1e-3, float(np.abs(nx).max())); il = np.clip((nx*.6+ny*.8)/q, -1, 1); f = F[Y0:Y1, X0:X1]; f *= 1-al; f += al*(np.array((.26, .58, .82), f32)*(1+.75*il[..., None])); e = E[Y0:Y1, X0:X1]; e *= 1-al; e += al*np.dstack([np.full_like(nx, .7), .5+nx/q*.3, .5+ny/q*.3]); isik_noktasi(F, x-r*.32, y+r*.1, r*.26, 1.*a, (.85, .97, 1.)); isik_noktasi(F, x, y, r*2.1, .30*a, (.30, .66, .95))
HIZ = 1.75; VUR = [(0., (640, 604)), (.42, (604, 520)), (.62, (694, 560)), (.95, (654, 470))]
def duvar(K, k, t):
    F, E = K; q = tDUV+(t-tDUV)*HIZ; m = maske_sur(k); V = [(tDUV+a, b) for a, b in VUR]
    if t > tDUV-.02:                                    # gediğin ardında çelenkli Truvalılar, ellerinde sopalar: duvarı onlar söküyor
        s = min(1., (t-tDUV)*3); c = F[...]; koy(K, 'c_kalabalik_arka', 640, 884+3*math.sin(t*9), k, maske=m); 
        for ad, x, y, sc, f in (('c_kalabalik_on', 722, 842, 1., 0.), ('c_cocuk_5', 612, 900, .95, 1.3), ('c_cocuk_4', 668, 920, .98, 2.1)):
            KO.kisi(K, ad, k, t, x, y+5*math.sin(t*11+f), sc=sc, egil=.05*math.sin(t*10+f), bakis=(-.2, .1), agiz=.25+.6*abs(math.sin(t*9+f)), maske=m)
        for i, (x, y, r0) in enumerate(((604, 640, -.5), (700, 610, .15), (652, 652, .55))): a_ = r0+.55*math.sin(t*13+i*2.1); koy(K, f'l_sopa_{i+1}', x, y, k, .30, rot=a_, maske=m, golge=.3)
    TG.gedik(K, k, q, V, toz=1.)
    return K
def at_girer(K, k, t):
    """baskının beyaz atı gedikten başını uzatır"""
    u = cik((t-tATG)/.62); dx = ATX-330*(1-u); KO.at(K, k, 330+dx, 1262+5*abs(math.sin(t*9))*(1-u), bakis=(.55, .15), bas=.05*math.sin(t*6)*(1-u), t=t, golge=.5)
def at_gercek(t, k):
    """son: gerçek levhadaki atın gözü. Kamera baskıdaki atın gözüne yaklaştığı oranda buna da yaklaşır; M'nin ilk karesiyle aynı"""
    s = k[2]/KGZ[2]; u = float(sg(t, tGOZ+.18, tGOZ+.40)); a, b = el(t, 1.4*float(sg(t, tGOZ+.1, tGOZ+.6)), 11); z = 3.4*min(1.5, s)*(1.05-.05*float(io((t-tGOZ-.2)/(T1-.15-tGOZ-.2)))); kk = (1700+a/z, 2368+b/z, z); return kk, u
def kare(t):
    k = kam(t); X, Y_, z = k; kg = None
    if t > tGOZ+.16: kg, ug = at_gercek(t, k)
    else: ug = 0.
    if ug < 1:
        K = levha('164v_z').ciz(k); F, E = K; ko = float(1-sg(t, tDUV+.05, tDUV+.8)); koy(K, 'sL_ortu', kam=k, a=float(1-sg(t, tDUV+.35, tDUV+.75)))
        if t < tDUV: koy(K, 'c_sur', kam=k)
        F *= 1.18
        if t < t6+.05: yilanlar(K, k, t, 'arka'); kalkan_bas(K, k, t); koy(K, 'c_heykel', kam=k); yilanlar(K, k, t, 'on')
        g = .30*ko+.36*float(sg(t, t6-.3, t6+.05))*ko; F[:] = gece(F, g); E[..., 0] *= 1-.6*g
        if t < t6: s = float(sg(t, tONL+.1, tTAN+.2))*(1-float(sg(t, tAMA, tAMA+.5))*.5); hx, hy = (950-X)*z*S+W/2, (740-Y_)*z*S+H/2; q = np.exp(-(((xx-hx-(yy-hy)*-.10)/(118*z*S))**2)*1.4)*np.clip(1.25-(yy/H)*.35, 0, 1); F += F*(q*1.1*s)[..., None]*np.array((.62, .92, 1.1), f32)+(q*.045*s)[..., None]*np.array((.55, .85, 1.), f32)      # tanrının ışığı yukarıdan
        if t > t6-.1: yillar(K, k, t); donanma(K, k, t); asil(K, k, t)
        if t > tY3+.30 and t < tDUV: TG.tugla_ucur(K, k, t, tY3+.34, 700, 560, -46, -40, 3, 1.)
        if tTIK < t < tTIK+1.: O.halka(K, k, *DAM, t, tTIK, hiz=420, en=26, bukme=6, altin=2.2, omur=.9, sik=2)
        if t >= tDUV: duvar(K, k, t)
        if t > tATG: at_girer(K, k, t)
        isikla(K, t, kf(t, [(tBAS, .5), (t6, -.3), (tDUV, .1)]), -.55, guc=.85, altin=.85, cam=.35)
        p = portre_koy(K, t)
        if tKOP < t < tTIK+.03:                         # damla: portreden kopar, kamerayla birlikte iner
            u = kis((t-tKOP)/(tTIK-tKOP)); cx, cy, _ = portre.yeri('sinon', (1207.6, 2004.6), *yer_por(tKOP), bas=.35); gx, gy = (DAM[0]-X)*z+960, (DAM[1]-Y_)*z+540; w = u**3; px, py = cx+(960-cx)*float(sg(u, 0, .7)), cy+(560-cy)*math.sin(min(1., u*1.6)*math.pi/2); px, py = px*(1-w)+gx*w, py*(1-w)+gy*w; damla_ciz(K, px, py, 21+5*u, dy=.4+u)
        O.kivilcim(K[0], k, *DAM, t, tTIK, n=20, hiz=170, sure=.55, r=2.6, tohum=5)
        F = parla(K[0], .84, 16, .34); F = yolbul(F, kam, t, 30, .5)
    if ug > 0:
        G = levha('levha').ciz(kg); at(G, kg, bakis=at_goz.SAG, ac=.13, gozler=0., t=t); mizrak(G, kg); isikla(G, t, .5*math.sin(t*.7), -.5, guc=.95, altin=.55, cam=.55); G = parla(G[0], .86, 14, .30); F = G if ug >= 1 else F*(1-ug)+G*ug
    return O.ortu(F, 1-float(sg(t, tBAS-.02, tBAS+.30)), (.93, .95, .97))
