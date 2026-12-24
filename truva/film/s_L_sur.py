"""L05-L06: o resmin önünde, solda; bütün olay sağında, tek sabit kadrajda. Bütün dünya konumları 164v birimi.
L05  iki yılan (H sahnesinin yılanı) arkasından geçip tanrıça heykelinin kalkanının ardına girer; ikincisi durup ona bakar, omuz silker: benim değil. "İşime yaradılar": kalkanın üstünden baş uzanır.
L06  kararır; sura on altın çentik, altın donanma, mızraklı altın Akhilleus çarpar, üçü de dökülür. O dönmez, her çarpışta gözünü kırpar. Öne gelir, bir damla ağlar, ışığı söner; damla yere değince ortalık aydınlanır:
     surun önünde tek sıra Truvalılar, ellerinde kazma, birlikte vururlar. Gedikte beyaz at. Düz kesme: aynı atın gözü (M'nin ilk karesi)."""
from motor import *
from zaman import A, Z
import oyun as O, portre, masal as MS, s_H_yilan as Y, tugla as TG, at_goz, s_I_insan as IN
from at import at, AYAK
T1 = Z['SAHNE']['M']; t5 = A('L05'); tBAS = min(A('L04$')+.42, t5-.30); tGON = A('L05@göndermedim'); tONL = A('L05@onlar'); tTAN = A('L05@tanrıların'); tAMA = A('L05@Ama'); tYAR = A('L05@yaradılar'); t5S = A('L05$')
t6 = A('L06'); tY1 = A('L06@yetmedi'); tGE = A('L06@bin'); tY2 = A('L06@yetmedi#2'); tAS = A('L06@Aşil'); tY3 = A('L06@yetmedi#3'); t3S = A('L06@yetmedi#3$'); tBE = A('L06@Ben'); tAG = A('L06@ağladım'); tAGS = A('L06@ağladım$'); tDU = A('L06@duvarı'); tKE = A('L06@kendileri'); tYI = A('L06@yıktılar'); tYS = A('L06$')
tKOP = max(tAG+.34, tAGS-.10); tTIK = max(tKOP+.30, tDU-.05); tDUV = tTIK+.10; tATG = tYI-.02; tGOZ = max(tYS, T1-1.12)        # damla çeneden kopar, yere değer, kazmalar iner (tDUV+.05, +.40, +.72), at belirir, göze kesilir
DAM = (563., 800.); YB = Y.Y                                                                     # damlanın düştüğü yer: surun dibi; YB: yol işlevleri
def sig(k): x, y, z = k; return max(960/z+.5, min(1055-960/z-.5, x)), max(540/z+.5, min(1415-540/z, y)), z
def kam(t):
    z = 2.62*(1+.035*kis((t-tBAS)/(tGOZ-tBAS))); a, b = el(t, 2., 41); s = O.sars(t, [(tY1-.02, 4.), (tY2, 11.), (tY3, 14.), (tTIK, 4.), (tDUV+.05, 10.), (tDUV+.40, 13.), (tDUV+.72, 16.)]); x, y_, z = sig((688, 688, z)); return x+(a+s[0])/z, y_+(b+s[1])/z, z
def gecelik(t): return kf(t, [(t6-.36, 0.), (t6+.02, .60), (tBE-.1, .60), (tBE+.3, .74), (tTIK, .74), (tTIK+.14, .0)])       # L06'nın karanlığı: yalnız altın ve yüz okunur
# ---------- önde duran portre
def yer_por(t):
    """x, y, boy (1080p)"""
    y = [(tBAS, (-420., 760., 640.)), (tBAS+.12, (-420., 760., 640.)), (t5+.16, (262., 690., 640.), lambda u: cik(u)*(1+.08*math.sin(math.pi*u))), (tAMA-.05, (262., 690., 640.)), (tAMA+.35, (318., 672., 700.), io), (t6-.30, (320., 672., 704.)), (t6+.10, (236., 700., 620.), io), (t3S+.05, (236., 700., 622.)), (tBE+.24, (700., 498., 890.), io), (tKOP, (698., 500., 906.), io)]
    x, yy_, b = kf(t, y)
    return x, yy_, b
def portre_koy(K, t):
    x, y, b = yer_por(t)
    so = float(sg(t, tKOP+.10, tKOP+.36))                # damla kopunca üstündeki ışık söner, o çekilir
    if x < -.95*b or so >= 1: return
    bak = O.gec(t, [(0, (-1., .1)), (t5+.08, (0., 0.)), (tONL+.10, (-.25, -1.)), (tTAN+.62, (0., 0.)), (tY3+.34, (-.2, -.9)), (tBE-.06, (0., 0.)), (tKOP+.02, (-1., .1))], .14, 0, .05)
    kp = max([O.zarf(t, q-.01, .03, .06, .11) for q in (tY1-.03, tY2, tY3)]+[O.zarf(t, tGON+.55, .06, .02, .1), .22*float(sg(t, tBE, tAG)), O.zarf(t, tAG+.02, .08, .02, .14)*.8]); om = O.zarf(t, tGON+.10, .14, .26, .3); irk = .5*O.zarf(t, tY1, .04, .02, .2)+O.zarf(t, tY2, .04, .02, .2)+1.3*O.zarf(t, tY3, .04, .02, .25)
    ya = .10*float(sg(t, tBE-.05, tAG+.05)) if t < tAG+.06 else .10+.90*kis((t-tAG-.06)/max(.1, tKOP-tAG-.06))**1.25; gu = .65*float(sg(t, tAMA, tAMA+.35))*(1-float(sg(t, t6-.2, t6+.1))); ag = portre.soz_agzi(t, ['L05', 'L06'])*.7
    portre.sinon(K, x, y+7*irk, b, bakis=bak, kirp=kp, agiz=ag, omuz=om+.35*irk, gulus=gu, yas=ya if tBE-.05 < t < tKOP+.02 else 0., bas=.35*float(sg(t, tBE, tAG))+.10*irk, nefes=.5+.5*math.sin(t*1.6), golge=.55*(1-so), gx=16, gy=10, gb=18, ton=tuple(v*(1-.8*so) for v in (.97, .96, .95)), a=1-so)
# ---------- L05: iki yılan tanrıçanın ayağına, kalkanının ardına
YOL = np.array([(290, 846), (390, 806), (470, 778), (548, 788), (626, 806), (700, 790), (766, 774), (822, 786), (858, 776), (882, 748), (906, 734), (928, 748), (938, 786), (938, 830)], float)
def yilanlar(K, k, t, hangi):
    """1. önden gider, kalkanın ardına süzülür; 2. yolda durup dönüp genç adama bakar, sonra o da gider"""
    n = YB.yol_boyu(YOL); D = np.zeros(len(YOL)); D[-3:] = (-1., -1., -1.); D[-4] = -.4
    u = kis((t-tBAS)/(tTAN+.45-tBAS)); h1 = 240+(n-250)*(u*u*(3-2*u)); P, d = YB.yol_uzerinde([(x, y-8) for x, y in YOL], h1, 330, D); Y.yilan(K, P, k, t, 14.5, derin=d, hangi=hangi, renk='mavi', dil=.5+.5*math.sin(t*9), tohum=2, golge=.35)
    g = float(io((t-tONL+.12)/.40)); s = O.vur(t, t5+.18, .30, 0, .08); v = kis((t-tONL-.05)/(tYAR-tONL+.2)); h2 = 420+(n-470)*(v*v*(3-2*v)); Q, d2 = YB.yol_uzerinde([(x, y+12) for x, y in YOL], h2, 360, D)
    if g < 1:                                          # dönüp bakan duruş: boyun yukarı, baş geriye (sola)
        m = len(Q); sal = 5*math.sin(t*2.3); kal = O.zarf(t, tGON+.16, .12, .3, .3); C = np.array([(612+sal-6*kal, 640-4*kal), (642+sal, 628), (678+sal*.8, 638), (700+sal*.5, 674), (690, 716), (656, 752), (638, 784), (660, 810), (638, 826), (580, 822), (518, 820), (446, 840), (360, 868)]); C[:8, 1] += (1-s)*150*np.linspace(1, 0, 8); R = YB.egri(C, 60); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1))]; q = np.linspace(0, min(L[-1], 500), m); R = np.stack([np.interp(q, L, R[:, 0]), np.interp(q, L, R[:, 1])], 1); Q = R*(1-g)+Q*g; d2 = d2*g
    Y.yilan(K, Q, k, t, 17., derin=d2, hangi=hangi, renk='yesil', dil=float(O.zarf(t, tGON-.55, .08, .2, .1)+O.zarf(t, tGON+.5, .08, .2, .1)+(.5+.5*math.sin(t*10))*(t > tTAN)), tohum=1, golge=.35)
def kalkan_bas(K, k, t):
    """"işime yaradılar": kalkanın üstünden baş uzanır, dilini çıkarır"""
    u = O.vur(t, tAMA+.10, .30, 0, .12)
    if u <= 0: return
    P = [(846-14*u, 742-42*u), (864-8*u, 730-44*u), (886, 738-36*u), (898, 768-14*u), (896, 812), (892, 846)]; R = YB.egri(P, 40); Y.yilan(K, R, k, t, 16., derin=-np.ones(len(R)), hangi='arka', renk='yesil', dil=float(O.zarf(t, tYAR+.02, .08, .30, .15)), agiz=.12, tohum=1, golge=.3)
# ---------- L06: üç altın saldırı, sağdan gelir; genç adamın sırtının ardında
def maske_sur(k): X, Y_, z = k; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((np.array(TG.SUR, np.float64)-(X, Y_))*z*S+(W/2, H/2))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(f32)/255
CEN = [(566+i*20.4+(i % 3)*1.6, 566+3*math.sin(i*2.2), 62+5*math.sin(i*3.1), .10+.05*math.sin(i*1.7)) for i in range(10)]
def yillar(K, k, t):
    """on altın çentik: tak tak tak; sonra yaldızı pul pul dökülür"""
    F, E = K; X, Y_, z = k
    for i, (x, y, b, eg) in enumerate(CEN):
        t0 = t6-.02+i*max(.030, (tY1-.10-t6)/10); u = (t-t0)/.05
        if u <= 0: continue
        u = min(1, u); d = tY1+.34+.05*((i*7) % 10); v = max(0., t-d); P = np.array([(x+eg*b*(q-.5), y+b*(q-.5)) for q in np.linspace(0, u, 9)]); a = 1-float(sg(v, .25, .62)); n = 6
        if v == 0: e = (P-(X, Y_))*z*S+(W/2, H/2); cizgi(F, e+(1.1*z*S, .8*z*S), 6.4*z*S*np.linspace(.5, 1.25, 9), (.05, .035, .05), .8, uc=(.2, .4)); cizgi(F, e, 5.2*z*S*np.linspace(.5, 1.25, 9), np.array(ALTIN)*.95, 1., E=E, uc=(.2, .4)); isik_noktasi(F, *(e[-1]/S), 9*z, .55*math.exp(-16*(t-t0)), (.55, .86, 1.))
        elif a > 0:                                    # dökülen parçalar
            for j in range(n): r = np.random.default_rng(i*17+j); c = (j+.5)/n; px, py = x+eg*b*(c-.5)+(r.random()-.5)*30*v, y+b*(c-.5)+.5*560*v*v*(.7+.6*r.random())-14*v; th = 1.5+(r.random()-.5)*9*v; q = b/n*.55; e = (np.array([(px-math.cos(th)*q, py-math.sin(th)*q), (px, py), (px+math.cos(th)*q, py+math.sin(th)*q)])-(X, Y_))*z*S+(W/2, H/2); cizgi(F, e, 5.2*z*S*abs(math.cos(v*11+j)), ALTIN, a, E=E)
        O.kivilcim(F, k, x, y+b*.5, t, t0+.04, n=7, hiz=150, sure=.35, r=2.4, tohum=i, guc=.8)
FILO = [('m_gemi_2', 150, -58, .165, .55, .72), ('m_gemi_1', 84, -54, .155, .55, .72), ('m_gemi_2', 24, -48, .170, .60, .78), ('m_gemi_2', 196, -2, .27, .85, .9), ('m_gemi_1', 110, 8, .26, 1., 1.), ('m_gemi_1', 0, 22, .31, 1., 1.)]      # ad, dx, dy, ölçek, arkasını örtme, parlaklık: arkadan öne
def donanma(K, k, t):
    """altın dalganın sırtında gemiler sura koşar, çarpınca köpük gibi toza döner"""
    a = tGE-.30; u = kis((t-a)/(tY2-a)); x0 = 1130+(742-1130)*(u**1.5); v = kis((t-tY2)/1.0); y0 = 694
    if t < a or v >= 1: return
    for i, (ad, dx, dy, sc, or_, pr) in enumerate(FILO):
        x, y = x0+dx*(1+.25*u)+10*math.sin(i*2.3), y0+dy+4*math.sin(t*7+i*1.9); kw = dict(x=x, y=y, sc=sc, sx=-1.); gec_ = .05*(5-i)*.6; vi = kis((t-tY2-gec_)/(1.-gec_))
        if vi <= 0: MS.ciz(K, ad, k, min(1., .45+u*2.4), rot=.09*math.sin(t*6+i*2)+.12*u, parlak=.95*pr, ortu=or_, kivilcim=0, **kw)
        elif vi < 1: MS.dagit(K, ad, k, .06+.94*vi**.75, ruzgar=(520+70*i, -520-60*(i % 3)), tane=9000, dusme=760, rot=.12-.30*vi, tohum=i, parlak=1.5*pr, **kw)
    X, Y_, z = k; wx, wy = (xx-W/2)/(z*S)+X, (yy-H/2)/(z*S)+Y_; mk = (sg(wx+7*np.sin(wy*.11), x0-104, x0-30)*(1-sg(wy, y0+56, y0+92))).astype(f32)      # dalganın önü ve dibi yumuşak biter
    if v == 0: MS.ciz(K, 'm_firtina_orta', k, 1., x=x0+170, y=y0+48, sc=.235, sx=-1., rot=.03, bukum=MS.dalgali(-t*3, 5., 60., 1.4), a=min(1., u*4), ortu=.9, parlak=.9, maske=mk)
    elif v < 1: MS.dagit(K, 'm_firtina_orta', k, .04+.96*v**.8, x=x0+170, y=y0+48, sc=.235, sx=-1., ruzgar=(260, -760), dusme=1100, tane=9000, tohum=11, parlak=1.1)
    O.kivilcim(K[0], k, x0-30, y0-10, t, tY2, n=34, hiz=330, sure=.7, r=3., aci=-.95, yay_=1.1, tohum=4)
def asil(K, k, t):
    """altın Akhilleus: mızrağı önde sura atılır; ucu sura değer, kendisi pul pul dökülür"""
    a = tAS-.62; u = kis((t-a)/(tY3-a)); v = kis((t-tY3-.26)/1.0)
    if t < a or v >= 1: return
    g = u**1.9 if u < 1 else 1.; geri = 9*math.exp(-9*max(0., t-tY3))*(t > tY3); x = 1090+(899-1090)*g+geri; y = 794-24*abs(math.sin(math.pi*2*u))*(1-u*.4); rt = .05-.05*g+.04*(t > tY3)*math.exp(-6*max(0., t-tY3)); kw = dict(x=x, y=y, sc=.40)
    if v == 0: MS.ciz(K, 'sL_asil', k, min(1., .55+1.9*u), rot=rt, parlak=1., ortu=1., kivilcim=0, **kw)
    else: MS.dagit(K, 'sL_asil', k, .03+.97*v, kip='pul', hucre=54, ruzgar=(150, -60), dusme=900, rot=rt+.08*v, parlak=1., tane=24000, ortu=.6, **kw)
    O.kivilcim(K[0], k, UCU[0], UCU[1], t, tY3, n=44, hiz=400, sure=.8, r=3.2, aci=-.6, yay_=1.3, tohum=8)
UCU = (738., 648.)                                       # mızrağın sura değdiği yer
# ---------- gözyaşı
def damla_ciz(K, x, y, r, sivri=.5, a=1.):
    """altın gözyaşı (1080p ekran): yuvarlak, üstte kısa bir uç; metal gibi: koyu kenar, tek parlak nokta, altta yansıyan ışık"""
    F, E = K; R = r*3.2; X0, Y0, X1, Y1 = max(0, int((x-R)*S)), max(0, int((y-R)*S)), min(W, int((x+R)*S)+1), min(H, int((y+R)*S)+1)
    if X1-X0 < 3 or Y1-Y0 < 3: return
    u, v = (xx[Y0:Y1, X0:X1]/S-x)/r, (yy[Y0:Y1, X0:X1]/S-y)/r; ust = np.clip(-v, 0, None); dar = 1/np.clip(1-(ust/(1.+sivri*1.9))**1.7, .02, 1); d = np.sqrt((u*dar)**2+np.where(v < 0, v/(1+sivri*1.15), v)**2); al = np.clip((1-d)*r*S*.9+.5, 0, 1)[..., None]*a
    n = np.clip(1-d*d, 0, 1)**.5; il = np.clip(.42+.50*n-.42*u*.7-.30*v*.6, .10, 1.15); alt = np.exp(-((d-.80)/.13)**2)*np.clip(v*.8+u*.5, 0, 1); C = np.array((.20, .52, .78), f32)*il[..., None]+np.array((.34, .62, .80), f32)*(alt*.55)[..., None]; C *= (1-.62*np.clip((d-.74)/.26, 0, 1)**2)[..., None]; pr = np.exp(-(((u+.34)/.20)**2+((v+.26)/.26)**2)); C += pr[..., None]*np.array((.80, .95, 1.), f32)
    f = F[Y0:Y1, X0:X1]; go = np.exp(-np.clip(d-1, 0, None)*2.6)*(d > 1)*.35*a; f *= (1-go)[..., None]; f *= 1-al; f += al*C; e = E[Y0:Y1, X0:X1]; e *= 1-al; e += al*np.dstack([np.full_like(u, .22), np.clip(.5+u*.3, 0, 1), np.clip(.5+v*.3, 0, 1)]).astype(f32)
# ---------- duvar: tek sıra Truvalılar, ellerinde kazma, birlikte vururlar
HIZ = 1.75; VUR = [(0., (612, 628)), (.05, (742, 676)), (.60, (652, 612)), (.66, (706, 616)), (1.10, (676, 546)), (1.16, (590, 540)), (1.20, (752, 520)), (1.26, (672, 470)), (1.30, (560, 470))]
HIT = [tDUV+.05, tDUV+.40, tDUV+.72]
ADAM = [dict(g='lacivert', b='sI_bas_s3', k='bordo', hx=606, hy=628, s=1, y=742, sc=.55), dict(g='bordo', b='sI_bas_a2', k='lacivert', hx=657, hy=655, s=1, y=770, sc=.57), dict(g='zeytin', b='c_cocuk_1_bas', k='kahve', hx=699, hy=664, s=-1, y=782, sc=.59), dict(g='kahve', b='sI_bas_a2', k='zeytin', hx=751, hy=688, s=-1, y=809, sc=.61)]
def iner(t):
    """kazma 0 havada .. 1 duvarda: hepsi için tek ritim"""
    o = 0.
    for i, h in enumerate(HIT): o = max(o, float(gir(kis((t-h+.12)/.12))) if t < h else 1-float(sg(t, h+.05, h+.19)) if i < 2 else 1-.8*float(sg(t, h+.16, h+.46)))
    return o
def ekip(K, k, t):
    ind = iner(t); tn = (1-.93*min(1., gecelik(t)/.74),)*3; son = float(sg(t, HIT[2]+.22, HIT[2]+.5))
    for i, q in sorted(enumerate(ADAM), key=lambda v: v[1]['y']):
        s_ = q['s']; sc = q['sc']; th = math.radians(-150 if s_ < 0 else -30); ust = math.radians(-80 if s_ < 0 else -100); a = ust+(th-ust)*ind; e_ = 1 if s_ < 0 else -1
        v = lambda a_: np.array((88*math.cos(a_)+60*math.sin(a_)*e_, 88*math.sin(a_)-60*math.cos(a_)*e_))*sc; b1 = np.array((q['hx'], q['hy']))-v(th); X = b1[0]-s_*27; b0 = np.array((X-s_*15, q['y']-172*sc/.5)); b = b0+(b1-b0)*ind; d = np.array((math.cos(a), math.sin(a)))*sc; yat = (.26-.46*ind if s_ < 0 else -.26+.46*ind)*(1-.5*son); X_, Y_, z = k
        ex, ey = (X-X_)*z*S+W/2, (q['y']-Y_)*z*S+H/2; K[0][:] *= (1-.55*np.exp(-(((xx-ex)/(46*sc*z*S))**2+((yy-ey)/(9*sc*z*S))**2)))[..., None]; e1, e2 = b+d*6, b+d*42; koy(K, 'sI_kazma', b[0], b[1], k, sc=sc, rot=a, sy=1. if s_ < 0 else -1., golge=.25, ton=tn)
        B = IN.insan(K, k, t, X, q['y'], q['g'], q['b'], q['k'], sc=sc, yat=yat, cok=6+10*ind, ayak=((-26, 0), (26, 0)), diz=s_, sol=tuple(e1 if s_ > 0 else e2), sag=tuple(e2 if s_ > 0 else e1), dirsek=(-s_, -s_) if ind > .34 else (1, -1), yon=s_, bakis=(.8*s_, -.25+.65*ind-.5*son), agiz=.15+.55*ind*(1-son)+.25*son, kas=1.45, tohum=i*1.7, golge=.2, ton=tn, sira='ard' if ind < .34 else 'on'); IN.yumruklar(K, k, [B['sol'], B['sag']] if ind > .34 else [B['sag' if s_ > 0 else 'sol']], sc, tn)      # kalkıkken alttaki yumruk başın ardında
ATK, ATY = .40, (676., 604.)                             # gedikte görünen gerçek at: ölçeği, gözlerinin yeri
def duvar(K, k, t):
    F, E = K; m = maske_sur(k)[..., None]; g = float(sg(t, HIT[1], HIT[2]+.30)); T_ = (np.zeros_like(F)+np.array((.075, .036, .028), f32)*(1.1-.5*np.clip(np.abs(uu), 0, 1))[..., None], np.zeros_like(E)+f32(.5)); T_[1][..., 0] = 0
    at(T_, k, ATY[0]+(AYAK[0]-1700)*ATK, ATY[1]+(AYAK[1]-2368)*ATK, ATK, bakis=at_goz.BIZ if t > HIT[2]+.30 else at_goz.SAG, ac=0., t=t); T_[0][:] *= .10+.60*g; F *= 1-m; F += T_[0]*m; E *= 1-m; E += T_[1]*m
    TG.gedik(K, k, tDUV+(t-tDUV-.05)*HIZ, [(tDUV+a, b) for a, b in VUR], toz=.8); on = float(sg(t, HIT[2]+.16, HIT[2]+.36))
    if on > 0: al = m*np.clip((T_[0].min(2, keepdims=True)-.20)/.10, 0, 1)*on; r_ = max(3, int(46*S)) | 1; al = cv2.morphologyEx((al[..., 0]*255).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r_, r_))); al = (cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3))), (0, 0), 1.1*S+.3).astype(f32)/255)[..., None]*m; F *= 1-al; F += T_[0]*al; E *= 1-al; E += T_[1]*al      # at öne çıkar: düşen tuğlalar artık yüzünün ardında
    return K
def at_kare(t):
    """son: gerçek levhadaki atın gözü; M'nin ilk karesiyle aynı"""
    a, b = el(t, 1.4, 11); z = 3.4*(1.045-.045*float(io((t-tGOZ)/(T1-.12-tGOZ)))); k = (1700+a/z, 2368+b/z, z); G = levha('levha').ciz(k); at(G, k, bakis=at_goz.SAG, ac=0., gozler=0., t=t); isikla(G, t, .5*math.sin(t*.7), -.5, guc=.95, altin=.55, cam=.55); return parla(G[0], .86, 14, .30)
def kare(t):
    if t >= tGOZ: return at_kare(t)
    k = kam(t); X, Y_, z = k; K = levha('164v_z').ciz(k); F, E = K; a_ = float(1-sg(t, tDUV+.45, tDUV+.85)); koy(K, 'sL_ortu', kam=k, a=a_)
    if t < tDUV: koy(K, 'c_sur', kam=k)
    else: duvar(K, k, t)
    koy(K, 'sL_ot', kam=k); F *= 1.30
    if t < t6+.05: yilanlar(K, k, t, 'arka'); kalkan_bas(K, k, t); koy(K, 'c_heykel', kam=k); yilanlar(K, k, t, 'on')
    else: koy(K, 'c_heykel', kam=k)
    g = gecelik(t)
    if g > 0: q = np.clip(1.12-.42*np.exp(-(((xx/S-880)/470)**2+((yy/S-470)/330)**2)), 0, 1); F[:] = gece(F, min(1, g*1.1))*(1-g*.72*q)[..., None]; E[..., 0] *= 1-.85*g
    if t < t6: s = float(sg(t, tONL+.1, tTAN+.2))*(1-float(sg(t, tAMA, tAMA+.5))*.5); hx, hy = (950-X)*z*S+W/2, (740-Y_)*z*S+H/2; q = np.exp(-(((xx-hx-(yy-hy)*-.10)/(118*z*S))**2)*1.4)*np.clip(1.25-(yy/H)*.35, 0, 1); F += F*(q*.40*s)[..., None]*np.array((.62, .92, 1.1), f32)+(q*.045*s)[..., None]*np.array((.55, .85, 1.), f32)      # tanrının ışığı yukarıdan
    if t6-.1 < t < tBE+.6: yillar(K, k, t); donanma(K, k, t); asil(K, k, t); np.minimum(E[..., 0], .40, out=E[..., 0])
    if tTIK < t < tTIK+.8: O.halka(K, k, *DAM, t, tTIK, hiz=520, en=30, bukme=9, altin=2.4, ak=.30, omur=.7, sik=2)
    if t > tTIK-.02: ekip(K, k, t)
    isikla(K, t, kf(t, [(tBAS, .5), (t6, -.3), (tDUV, .1)]), -.55, guc=.85, altin=.85, cam=.30); portre_koy(K, t); O.kivilcim(K[0], k, *DAM, t, tTIK, n=18, hiz=170, sure=.5, r=2.6, tohum=5); F = parla(K[0], .84, 16, .34)
    if tKOP < t < tTIK+.03:                              # damla: çeneden kopar, surun dibine düşer
        u = kis((t-tKOP)/(tTIK-tKOP)); cx, cy, _ = portre.yeri('sinon', (1207.6, 2004.6), *yer_por(tKOP), bas=.35); gx, gy = (DAM[0]-X)*z+960, (DAM[1]-Y_)*z+540; px, py = cx+(gx-cx)*u, cy+(gy-cy)*u**1.9; isik_noktasi(F, px, py, 46, .20, (.40, .74, 1.)); damla_ciz((F, E), px, py, 18., sivri=.25+.45*u)
    return O.ortu(F, 1-float(sg(t, tBAS-.02, tBAS+.30)), (.93, .95, .97))
