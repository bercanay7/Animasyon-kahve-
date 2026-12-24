"""L05-L06: o resmin önünde, sırtı olaya dönük; arkasında 164v: tanrıçanın heykeli ve sur. Bütün dünya konumları 164v birimi."""
from motor import *
from zaman import A, Z
import oyun as O, portre, masal as MS, yilan as Y, tugla as TG, kass_oyna as KO, at_goz
from at import at
T1 = Z['SAHNE']['M']; t5 = A('L05'); tBAS = min(A('L04$')+.42, t5-.30); tGON = A('L05@göndermedim'); tONL = A('L05@onlar'); tTAN = A('L05@tanrıların'); tAMA = A('L05@Ama'); tYAR = A('L05@yaradılar'); t5S = A('L05$')
t6 = A('L06'); tY1 = A('L06@yetmedi'); tGE = A('L06@bin'); tY2 = A('L06@yetmedi#2'); tAS = A('L06@Aşil'); tY3 = A('L06@yetmedi#3'); t3S = A('L06@yetmedi#3$'); tBE = A('L06@Ben'); tAG = A('L06@ağladım'); tAGS = A('L06@ağladım$'); tDU = A('L06@duvarı'); tKE = A('L06@kendileri'); tYI = A('L06@yıktılar'); tYS = A('L06$')
tKOP = max(tAG+.34, tAGS-.10); tTIK = max(tKOP+.30, tDU-.05); tDUV = tTIK+.10; tATG = min(tYI-.05, T1-1.75); tGOZ = max(tATG+.62, T1-1.15)        # damla çeneden kopar, yere değer, duvar başlar, at girer, göze dalınır
DAM = (646., 676.)                                                                               # damlanın düştüğü yer: surun dibi
def sig(k): x, y, z = k; return max(960/z+.5, min(1055-960/z-.5, x)), max(540/z+.5, min(1415-540/z, y)), z
ATX = 196.; KGZ = (451.2+ATX+.95, 693.2, 14.8)                                                  # baskıdaki atın gözleri gerçek levhadakiyle aynı ekran yerine gelir
def kam(t):
    y = [(tBAS, (735, 790, 6.5)), (t5+.22, (634, 742, 2.36), cik), (tONL-.10, (640, 740, 2.40), io), (tONL+.38, (728, 744, 2.98), git), (tAMA-.12, (733, 742, 3.05), io), (tAMA+.40, (690, 730, 2.80), io), (t6-.34, (688, 728, 2.84), io), (t6+.02, (578, 566, 3.42), git), (t3S, (584, 566, 3.52), io), (tKOP, (590, 568, 3.6), io),
         (tTIK-.02, (644, 640, 4.0), gir), (tDUV+.35, (646, 628, 3.86), cik), (tATG+.02, (640, 616, 3.60), io), (tGOZ-.10, (648, 640, 4.1), io), (tGOZ+.34, KGZ, git)]
    x, y_, z = yol(t, y); a, b = el(t, 2.*(1-float(sg(t, tGOZ-.2, tGOZ+.2))), 41); s = O.sars(t, [(tY1-.02, 5.), (tY2, 13.), (tY3, 17.), (tTIK, 5.), (tDUV+.05, 9.), (tDUV+.40, 16.), (tDUV+.72, 13.)]); x, y_, z = sig((x, y_, z)); return x+(a+s[0])/z, y_+(b+s[1])/z, z
# ---------- önde duran portre
def yer_por(t):
    """x, y, boy (1080p)"""
    y = [(tBAS, (-420., 860., 700.)), (tBAS+.12, (-420., 860., 700.)), (t5+.16, (344., 712., 716.), lambda u: cik(u)*(1+.10*math.sin(math.pi*u))), (tAMA-.05, (344., 712., 716.)), (tAMA+.35, (430., 690., 800.), io), (t6-.30, (434., 690., 806.)), (t6+.05, (330., 716., 706.), git), (t3S+.05, (334., 716., 712.)), (tBE+.16, (760., 560., 1010.), git), (tKOP, (752., 566., 1030.), io)]
    x, yy_, b = kf(t, y)
    if t > tKOP: u = (t-tKOP)/max(.2, tTIK-tKOP); w_ = u**1.8; yy_ -= 560*w_; x -= 1560*w_
    return x, yy_, b
def portre_koy(K, t):
    x, y, b = yer_por(t)
    if x < -.62*b or t > tTIK: return None
    bak = O.gec(t, [(0, (-1., .1)), (t5+.08, (0., 0.)), (tONL+.10, (-.25, -1.)), (tTAN+.62, (0., 0.)), (tY1-.10, (-.9, -.1)), (tY1+.24, (0., 0.)), (tY2-.30, (-.9, 0.)), (tY2+.26, (0., 0.)), (tY3+.30, (-.2, -.9)), (tBE-.06, (0., 0.))], .14, 0, .05)
    kp = max([O.zarf(t, q-.01, .03, .05, .10) for q in (tY1-.03, tY2, tY3)]+[O.zarf(t, tGON+.55, .06, .02, .1), .22*float(sg(t, tBE, tAG)), O.zarf(t, tAG+.02, .08, .02, .14)*.8]); om = O.zarf(t, tGON+.10, .14, .26, .3); irk = O.zarf(t, tY2, .04, .02, .2)+1.3*O.zarf(t, tY3, .04, .02, .25)
    ya = .10*float(sg(t, tBE-.05, tAG+.05)) if t < tAG+.06 else .10+.90*kis((t-tAG-.06)/max(.1, tKOP-tAG-.06))**1.25; gu = .65*float(sg(t, tAMA, tAMA+.35))*(1-float(sg(t, t6-.2, t6+.1))); ag = portre.soz_agzi(t, ['L05', 'L06'])*.7
    portre.sinon(K, x, y+7*irk, b, bakis=bak, kirp=kp, agiz=ag, omuz=om+.35*irk, gulus=gu, yas=ya if t > tBE-.05 else 0., bas=.35*float(sg(t, tBE, tAG))+.10*irk, nefes=.5+.5*math.sin(t*1.6), golge=.55, gx=16, gy=10, gb=18, ton=(.97, .96, .95)); return x, y, b
# ---------- L05: iki yılan tanrıçanın ayağına, kalkanının altına
YOL = np.array([(300, 960), (395, 930), (470, 905), (545, 912), (620, 896), (690, 908), (760, 892), (826, 900), (868, 884), (900, 868), (926, 880), (952, 892), (980, 884)], float)
def yilanlar(K, k, t, hangi):
    """1. (mavi) önden gider, kalkanın ardına süzülür; 2. (yeşil) yolda durup dönüp genç adama bakar, sonra o da gider"""
    n = Y.yol_boyu(YOL); D = np.zeros(len(YOL)); D[-4:] = (-.6, -1., -1., -1.)
    u = kis((t-tBAS)/(tTAN+.45-tBAS)); h1 = 250+(n-262)*(u*u*(3-2*u)); P, d = Y.yol_uzerinde([(x, y-10) for x, y in YOL], h1, 300, D); Y.yilan(K, P, k, t, 13.5, derin=d, hangi=hangi, renk='mavi', dil=.5+.5*math.sin(t*9), tohum=2, golge=.35)
    g = float(io((t-tONL+.12)/.40)); s = O.vur(t, t5+.18, .30, 0, .08); v = kis((t-tONL-.05)/(tYAR-tONL+.2)); h2 = 372+(n-430)*(v*v*(3-2*v)); Q, d2 = Y.yol_uzerinde([(x, y+14) for x, y in YOL], h2, 330, D)
    if g < 1:                                          # dönüp bakan duruş: boyun yukarı, baş geriye (sola)
        m = len(Q); sal = 5*math.sin(t*2.3); kal = O.zarf(t, tGON+.16, .12, .3, .3); C = np.array([(566+sal-6*kal, 742-4*kal), (594+sal, 730), (628+sal*.8, 738), (650+sal*.5, 772), (640, 812), (606, 846), (588, 880), (610, 908), (588, 924), (530, 920), (468, 918), (396, 940), (310, 968)]); C[:8, 1] += (1-s)*150*np.linspace(1, 0, 8); R = Y.egri(C, 60); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1))]; q = np.linspace(0, min(L[-1], 470), m); R = np.stack([np.interp(q, L, R[:, 0]), np.interp(q, L, R[:, 1])], 1); Q = R*(1-g)+Q*g; d2 = d2*g
    Y.yilan(K, Q, k, t, 16., derin=d2, hangi=hangi, renk='yesil', dil=float(O.zarf(t, tGON-.55, .08, .2, .1)+O.zarf(t, tGON+.5, .08, .2, .1)+(.5+.5*math.sin(t*10))*(t > tTAN)), tohum=1, golge=.35)
def kalkan_bas(K, k, t):
    """"işime yaradılar": kalkanın üstünden yeşil baş uzanır, göz kırpar gibi dilini çıkarır"""
    u = O.vur(t, tAMA+.10, .30, 0, .12)
    if u <= 0: return
    P = [(858-10*u, 742-34*u), (872-4*u, 734-34*u), (888, 744-26*u), (896, 772-10*u), (894, 812), (890, 846)]; R = Y.egri(P, 40); Y.yilan(K, R, k, t, 15., derin=-np.ones(len(R)), hangi='arka', renk='yesil', dil=float(O.zarf(t, tYAR+.02, .08, .30, .15)), agiz=.12, tohum=1, golge=.3)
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
        if v == 0: e = (P-(X, Y_))*z*S+(W/2, H/2); cizgi(F, e+(1.1*z*S, .8*z*S), 5.4*z*S*np.linspace(.5, 1.25, 9), (.05, .035, .05), .8, uc=(.2, .4)); cizgi(F, e, 4.4*z*S*np.linspace(.5, 1.25, 9), np.array(ALTIN)*.92, 1., E=E, uc=(.2, .4)); isik_noktasi(F, *(e[-1]/S), 9*z, .55*math.exp(-16*(t-t0)), (.55, .86, 1.))
        elif a > 0:                                    # dökülen parçalar
            for j in range(n): r = np.random.default_rng(i*17+j); c = (j+.5)/n; px, py = x+eg*b*(c-.5)+(r.random()-.5)*30*v, y+b*(c-.5)+.5*560*v*v*(.7+.6*r.random())-14*v; th = 1.5+(r.random()-.5)*9*v; q = b/n*.55; e = (np.array([(px-math.cos(th)*q, py-math.sin(th)*q), (px, py), (px+math.cos(th)*q, py+math.sin(th)*q)])-(X, Y_))*z*S+(W/2, H/2); cizgi(F, e, 4.4*z*S*abs(math.cos(v*11+j)), ALTIN, a, E=E)
        O.kivilcim(F, k, x, y+b*.5, t, t0+.04, n=7, hiz=150, sure=.35, r=2.4, tohum=i, guc=.8)
FILO = [('m_gemi_2', -150, -52, .150, .55, .72), ('m_gemi_1', -86, -50, .140, .55, .72), ('m_gemi_2', -26, -46, .155, .60, .78), ('m_gemi_2', -196, -4, .245, .85, .9), ('m_gemi_1', -112, 6, .235, 1., 1.), ('m_gemi_1', -6, 20, .285, 1., 1.)]      # ad, dx, dy, ölçek, arkasını örtme, parlaklık: arkadan öne
def donanma(K, k, t):
    """altın dalganın sırtında gemiler sura koşar, çarpınca köpük gibi toza döner"""
    a = tGE-.24; u = kis((t-a)/(tY2-a)); x0 = 236+(668-236)*(u**1.6); v = kis((t-tY2)/1.05); y0 = 640
    if t < a or v >= 1: return
    for i, (ad, dx, dy, sc, or_, pr) in enumerate(FILO):
        x, y = x0+dx*(1+.25*u)+10*math.sin(i*2.3), y0+dy+4*math.sin(t*7+i*1.9); kw = dict(x=x, y=y, sc=sc); gec_ = .05*(5-i)*.6; vi = kis((t-tY2-gec_)/(1.05-gec_))
        if vi <= 0: MS.ciz(K, ad, k, min(1., .45+u*2.4), rot=.09*math.sin(t*6+i*2)-.12*u, parlak=.90*pr, ortu=or_, kivilcim=0, **kw)
        elif vi < 1: MS.dagit(K, ad, k, .06+.94*vi**.75, ruzgar=(-520-70*i, -520-60*(i % 3)), tane=12000, dusme=760, rot=-.12+.30*vi, tohum=i, parlak=1.5*pr, **kw)
    if v < 1: X, Y_, z = k; wx, wy = (xx-W/2)/(z*S)+X, (yy-H/2)/(z*S)+Y_; mk = ((1-sg(wx+7*np.sin(wy*.11), x0+30, x0+104))*(1-sg(wy, y0+50, y0+84))).astype(f32)      # dalganın önü ve dibi yumuşak biter
    if v == 0: MS.ciz(K, 'm_firtina_orta', k, 1., x=x0-170, y=y0+44, sc=.215, rot=-.03, bukum=MS.dalgali(t*3, 5., 60., 1.4), a=min(1., u*4), ortu=.9, parlak=.9, maske=mk)
    elif v < 1: MS.dagit(K, 'm_firtina_orta', k, .04+.96*v**.8, x=x0-170, y=y0+44, sc=.215, ruzgar=(-260, -760), dusme=1100, tane=12000, tohum=11, parlak=1.1)
    O.kivilcim(K[0], k, x0+34, y0, t, tY2, n=34, hiz=330, sure=.7, r=3., aci=-2.2, yay_=1.1, tohum=4)
def asil(K, k, t):
    """altın Akhilleus: soldan sıçrar, kalkanıyla sura çarpar, pul pul dökülür"""
    a = tAS-.26; u = kis((t-a)/(tY3-a)); v = kis((t-tY3)/1.15)
    if t < a or v >= 1: return
    x = 262+(672-262)*u**1.45; y = 712-46*math.sin(math.pi*u**1.2)-22*u; rt = -.12+.34*u; kw = dict(x=x, y=y, sc=.305)
    if v == 0: MS.ciz(K, 'sL_asil', k, min(1., .35+1.7*u), rot=rt, parlak=.94, ortu=1., kivilcim=0, **kw)
    else: MS.dagit(K, 'sL_asil', k, .03+.97*v, kip='pul', hucre=54, ruzgar=(-150, -60), dusme=900, rot=rt-.10*v, parlak=.95, tane=26000, ortu=.6, **kw)
    O.kivilcim(K[0], k, 738, 590, t, tY3, n=46, hiz=420, sure=.8, r=3.2, aci=-2.6, yay_=1.3, tohum=8)
# ---------- gözyaşı ve duvar
def damla_ciz(K, x, y, r, sivri=.5, a=1.):
    """altın gözyaşı (1080p ekran): yuvarlak, üstte kısa bir uç; metal gibi: koyu kenar, tek parlak nokta, altta yansıyan ışık"""
    F, E = K; R = r*3.2; X0, Y0, X1, Y1 = max(0, int((x-R)*S)), max(0, int((y-R)*S)), min(W, int((x+R)*S)+1), min(H, int((y+R)*S)+1)
    if X1-X0 < 3 or Y1-Y0 < 3: return
    u, v = (xx[Y0:Y1, X0:X1]/S-x)/r, (yy[Y0:Y1, X0:X1]/S-y)/r; ust = np.clip(-v, 0, None); dar = 1/np.clip(1-(ust/(1.+sivri*1.9))**1.7, .02, 1); d = np.sqrt((u*dar)**2+np.where(v < 0, v/(1+sivri*1.15), v)**2); al = np.clip((1-d)*r*S*.9+.5, 0, 1)[..., None]*a
    n = np.clip(1-d*d, 0, 1)**.5; il = np.clip(.42+.50*n-.42*u*.7-.30*v*.6, .10, 1.15); alt = np.exp(-((d-.80)/.13)**2)*np.clip(v*.8+u*.5, 0, 1); C = np.array((.20, .52, .78), f32)*il[..., None]+np.array((.34, .62, .80), f32)*(alt*.55)[..., None]; C *= (1-.62*np.clip((d-.74)/.26, 0, 1)**2)[..., None]; pr = np.exp(-(((u+.34)/.20)**2+((v+.26)/.26)**2)); C += pr[..., None]*np.array((.80, .95, 1.), f32)
    f = F[Y0:Y1, X0:X1]; go = np.exp(-np.clip(d-1, 0, None)*2.6)*(d > 1)*.35*a; f *= (1-go)[..., None]; f *= 1-al; f += al*C; e = E[Y0:Y1, X0:X1]; e *= 1-al; e += al*np.dstack([np.full_like(u, .22), np.clip(.5+u*.3, 0, 1), np.clip(.5+v*.3, 0, 1)]).astype(f32)
HIZ = 1.75; VUR = [(0., (640, 604)), (.42, (604, 520)), (.62, (694, 560)), (.95, (654, 470))]
def duvar(K, k, t):
    F, E = K; q = tDUV+(t-tDUV)*HIZ; m = maske_sur(k); V = [(tDUV+a, b) for a, b in VUR]
    if t > tDUV-.02:                                    # gediğin ardında çelenkli Truvalılar, ellerinde sopalar: duvarı onlar söküyor
        koy(K, 'c_kalabalik_arka', 640, 884+3*math.sin(t*9), k, maske=m, ton=(.80, .79, .78))
        for ad, x, y, sc, f in (('c_kalabalik_on', 722, 842, 1., 0.), ('c_cocuk_5', 612, 900, .95, 1.3), ('c_cocuk_4', 668, 920, .98, 2.1)):
            KO.kisi(K, ad, k, t, x, y+5*math.sin(t*11+f), sc=sc, egil=.05*math.sin(t*10+f), bakis=(-.2, .1), agiz=.25+.6*abs(math.sin(t*9+f)), maske=m, ton=(.80, .79, .78))
        for i, (x, y, r0) in enumerate(((604, 640, -.5), (700, 610, .15), (652, 652, .55))): a_ = r0+.55*math.sin(t*13+i*2.1); koy(K, f'l_sopa_{i+1}', x, y, k, .30, rot=a_, maske=m, golge=.3, ton=(.85, .85, .85))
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
        else: duvar(K, k, t)
        F *= 1.30
        if t < t6+.05: yilanlar(K, k, t, 'arka'); kalkan_bas(K, k, t); koy(K, 'c_heykel', kam=k); yilanlar(K, k, t, 'on')
        g = .30*ko+.36*float(sg(t, t6-.3, t6+.05))*ko; F[:] = gece(F, g); E[..., 0] *= 1-.6*g
        if t < t6: s = float(sg(t, tONL+.1, tTAN+.2))*(1-float(sg(t, tAMA, tAMA+.5))*.5); hx, hy = (950-X)*z*S+W/2, (740-Y_)*z*S+H/2; q = np.exp(-(((xx-hx-(yy-hy)*-.10)/(118*z*S))**2)*1.4)*np.clip(1.25-(yy/H)*.35, 0, 1); F += F*(q*.72*s)[..., None]*np.array((.62, .92, 1.1), f32)+(q*.045*s)[..., None]*np.array((.55, .85, 1.), f32)      # tanrının ışığı yukarıdan
        if t6-.1 < t < tBE+.6: yillar(K, k, t); donanma(K, k, t); asil(K, k, t); np.minimum(E[..., 0], .40, out=E[..., 0])
        if t > tY3+.30 and t < tDUV: TG.tugla_ucur(K, k, t, tY3+.34, 700, 560, -46, -40, 3, 1.)
        if tTIK < t < tTIK+1.: O.halka(K, k, *DAM, t, tTIK, hiz=460, en=30, bukme=11, altin=3.2, ak=.35, omur=.9, sik=2)
        if t > tATG: at_girer(K, k, t)
        isikla(K, t, kf(t, [(tBAS, .5), (t6, -.3), (tDUV, .1)]), -.55, guc=.85, altin=.85, cam=.35)
        p = portre_koy(K, t)
        O.kivilcim(K[0], k, *DAM, t, tTIK, n=20, hiz=170, sure=.55, r=2.6, tohum=5)
        F = parla(K[0], .84, 16, .34)
        if tKOP < t < tTIK: p0, p1 = yer_por(t-.5/30), yer_por(t+.5/30); F = hareket(F, p1[0]-p0[0], p1[1]-p0[1], 1., .55) if t > tKOP+.03 else F      # göz damlayla birlikte savrulur
        else: F = yolbul(F, kam, t, 30, .5)
        if tKOP < t < tTIK+.03:                         # damla: çeneden kopar, kare onunla iner, surun dibine değer
            u = kis((t-tKOP)/(tTIK-tKOP)); cx, cy, _ = portre.yeri('sinon', (1207.6, 2004.6), *yer_por(tKOP), bas=.35); gx, gy = (DAM[0]-X)*z+960, (DAM[1]-Y_)*z+540; px, py = kf(u, [(0., (cx, cy)), (.22, (cx+26., cy+46.), gir), (.62, (900., 600.), io), (1., (gx, gy), gir)]); damla_ciz((F, E), px, py, 13+17*float(sg(u, 0, .6)), sivri=.25+.45*u)
    if ug > 0:
        G = levha('levha').ciz(kg); at(G, kg, bakis=at_goz.SAG, ac=.13, gozler=0., t=t); isikla(G, t, .5*math.sin(t*.7), -.5, guc=.95, altin=.55, cam=.55); G = parla(G[0], .86, 14, .30); F = G if ug >= 1 else F*(1-ug)+G*ug
    return O.ortu(F, 1-float(sg(t, tBAS-.02, tBAS+.30)), (.93, .95, .97))
