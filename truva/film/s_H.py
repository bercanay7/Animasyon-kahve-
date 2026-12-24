"""H: yılanlar ve üçüncü donma.
OYUN (kim ne istiyor, ne yapıyor, ne tepki alıyor)
 H01 Laokoon sunağa eğilir, sunuyu döker, alev kabarır. Küçük oğul sıkılmıştır: denize bir taş atar. Halka yayılır, göz onunla suya iner.
 H02 Taşın halkası söner; "çarşaf" sözünde ustanın bütün dalga çizgileri gerilir, dümdüz olur. Sonra halka TAŞSIZ gelir: adanın önünde çizgiler kabarır, iki iz açılır, batar. Sessizlik. Boyunlar suyu yarar;
     "kan kırmızısı"nda ibikler yelpaze gibi açılır, "ibikler"de iki baş üstümüze eğilir (İMZA AN). Karınları üstümüzden geçer.
 H03 İki kardeş el ele; halkalar ellerin çevresinde daralır. Laokoon sununun kâsesini düşürür, şapkası uçar, koşar; yumruğu küçük ellere ulaşır; pullar arasındaki son aralık kapanır. Yüz, ısırık, kan yok.
 H04 Kalabalık kaçar, kıyı boşalır. Sonra fısıltı: altın iplik iğne gibi bir ağızdan ötekinin kulağına, oradan bir sonrakine geçer; iğnenin ucu küçük altın bir mızraktır, sonunda sunağa fırlar.
 H05 Mızrak yerdeki şapkanın yanına saplanır, toz olur. Sunak sönmüş, kâse devrik. Bir çocuk şapkaya bakar, ağzını açacak olur, yüzler sırayla kaçar. DONMA 3: bütün gözler kaçmışken yalnız genç adam bize bakar."""
from motor import *
import motor as M, oyun as O, portre, kukla_ince
from zaman import A, Z
import s_H_yilan as V, s_H_deniz as N
B = Z.get('SAHNE') or {}; T0 = B.get('H', A('H01')-.58); T1 = B.get('I', A('H05$')+.42)
# ---------- anlar (sıra korunur)
tDOK = A('H01@kurban'); tIKI = A('H01@İki'); tAT = A('H01@yanındaydı')+.10; tPL = min(A('H01$')-.02, tAT+.62); tSU = tPL+.20                      # taş suya değer; göz suya iner
tCAR = A('H02@çarşaf'); tKAR = A('H02@karşı'); tKAB = A('H02@su'); tIKY = A('H02@İki'); tBAS = A('H02@başlarında'); tKAN = A('H02@kan'); tKIR = A('H02@kırmızısı'); tIBI = A('H02@ibikler'); tGEC = min(A('H02$')+.55, A('H03')-.62); tKIY = A('H03')-.12
tCOC = A('H03@çocuklara'); tDOL = A('H03@dolandılar'); tLAO = A('H03@Laokon')-.06; tKOS = A('H03@koştu'); tONA = A('H03@ona'); tDO2 = A('H03@dolandılar#2'); tSUS = A('H03$')
tHER = A('H04')-.10; tKAC = A('H04@kaçıştı'); tSON = A('H04@Sonra'); tFIS = A('H04@fısıldaşmaya'); tBSL = A('H04@başladılar'); tMIZ = A('H04@mızrağı'); tATM = A('H04@atmayacaktı'); tDED = A('H04@dediler'); tONL = A('H05')-.12
tADA = A('H05@adam'); tOLM = A('H05@ölmüştü'); tKIM = A('H05@Kimse'); tCIK = A('H05@çıkıp'); tHAK = A('H05@haklıysa'); tDEM = A('H05@demedi'); tDON = next((d for d, s in Z.get('DURMA', []) if T0 < d < T1), T1-.2)
AD = '162v_b'
# ---------- hafif parça: 4x düzeyi bellekte tutmaz
@functools.lru_cache(None)
def hp(ad, enb=2.6):
    p = Parca(ad)
    while len(p.d) > 1 and p.d[0][0] > enb and p.d[1][0] >= 1.4: p.d.pop(0)
    return p
def var(ad): return os.path.exists(f'{KLASOR}/{ad}.png')
def fig(K, ad, kam, t, x, y, sc=.3, ayna=False, rot=0., egil=0., bas=0., bas_rot=0., bas_ayna=False, bas_sx=1., yuk=0., zip_=0., ek=(), nefes=1., golge=.45, ton=None, a=1., bul=0., arka=None, on=None, goz_=None, basad=None, enb=2.6, th=None, **kw):
    """oyun.kisi'nin hafif eşi: gövde + baş; arka/on(yr): gövdeden önce/sonra çizilecek kol, kâse. yr((px,py)) parçanın kendi noktasının dünyadaki yeri ve dönüşü"""
    p = hp(ad, enb); X0, Y0 = p.mil; m = -1 if ayna else 1; P, Q = O.omurga(p, t, egil*m, bas*m, nefes, O.hash_(ad) if th is None else th, yuk=yuk*m, ek=ek); Y = y-zip_
    def yr(pt): hx, hy, ha = O.tasi(P, Q, *pt); dx, dy = (hx-X0)*sc*m, (hy-Y0)*sc; c, s = math.cos(rot), math.sin(rot); return x+dx*c-dy*s, Y+dx*s+dy*c, rot+ha*m
    if arka: arka(yr)
    koy(K, p, x, Y, kam, sc=sc, rot=rot, ayna=ayna, a=a, ton=ton, golge=golge, bul=bul, kukla=(P, Q), **kw)
    if on: on(yr)
    b_ = basad or ad+'_bas'
    if var(b_):
        b = hp(b_, enb); HX, HY, r = yr(b.mil); r = r+bas_rot*m+nefes*.012*gur(t, O.hash_(ad)+5, .7)
        if goz_: goz_(K, HX, HY, sc, r)
        else: koy(K, b, HX, HY, kam, sc=sc, rot=r, sx=bas_sx, ayna=ayna != bas_ayna, a=a, ton=ton, golge=golge*.6, bul=bul)
        return HX, HY, r, yr
    return x, Y, rot, yr
def nokta(ad, pt, hx, hy, r, sc, ayna=False):
    """başın üstündeki bir nokta (ağız, kulak) dünyada nerede"""
    b = hp(ad); dx, dy = (pt[0]-b.mil[0])*sc*(-1 if ayna else 1), (pt[1]-b.mil[1])*sc; c, s = math.cos(r), math.sin(r); return hx+dx*c-dy*s, hy+dx*s+dy*c
def ek2(kam, x, y): X, Y, z = kam; return (x-X)*z+960, (y-Y)*z+540          # dünya -> 1080p px
def sal(kam_, t, g=2., tohum=1, sars=()):
    x, y, z = kam_; a, b = el(t, g, tohum); s = O.sars(t, list(sars)) if sars else (0, 0); return x+(a+s[0])/z, y+(b+s[1])/z, z
def sigdir(k):                                        # pencere levhanın dışına taşmasın (162v: 1069x1405)
    x, y, z = k; z = max(z, 1.80); hw, hh = 960/z+.3, 540/z+.3; return kis(x, hw, 1069-hw), kis(y, hh, 1405-hh), z
# ---------- Laokoon, oğullar
def baba(K, kam, t, x, y, sc=.30, ayna=True, kol=0., kase=None, sapkasiz=False, etek=0., **kw):
    """sağa bakan (aynalı) Laokoon. kol: yumruklu kolun dönmesi (+ yukarı); kase: 0..1 döküşte eğilme, None: elinde yok"""
    m = -1 if ayna else 1; O_ = {}
    def kol_(yr):
        ax, ay, ar = yr((2946, 2300)); r = ar+(kol)*m; c, s = math.cos(r), math.sin(r); dx, dy = (2768-2946)*sc*m, (2183-2300)*sc; hx, hy = ax+dx*c-dy*s, ay+dx*s+dy*c; O_['el'] = (hx, hy)
        if kase is not None: koy(K, 'sH_kap', hx+4*sc/.3, hy+2*sc/.3, kam, sc=.70*sc/.3, rot=.85*kase*(1 if ayna else -1), golge=.3)
        koy(K, 'l_laokoon_kol_bos', ax, ay, kam, sc=sc, rot=r, ayna=ayna, golge=.4)
    ek = kw.pop('ek', ()); ek = list(ek)+([((3470, 2850), (etek*70, -abs(etek)*46)), ((3400, 2700), (etek*40, -abs(etek)*20))] if etek else [])
    r = fig(K, 'l_laokoon_govde', kam, t, x, y, sc, ayna=ayna, ek=ek, arka=kol_, basad='l_laokoon_bas', enb=4.1, **kw); return O_.get('el'), r
def ogul(K, ad, kam, t, x, y, sc=.30, ayna=False, el_sag=(0, 0), el_sol=(0, 0), **kw):
    """x_kisi_01 gövdesi; el_sag: havadaki elin, el_sol: uzanan elin kayması (levha birimi, özgün yöne göre)"""
    ek = [((1481, 3037), el_sag), ((1505, 3128), (el_sag[0]*.55, el_sag[1]*.55)), ((1166, 3145), el_sol), ((1229, 3177), (el_sol[0]*.5, el_sol[1]*.5)), ((1405, 3110), (0, 0)), ((1290, 3110), (0, 0))]; return fig(K, ad, kam, t, x, y, sc, ayna=ayna, ek=ek, enb=4.1, **kw)
# ---------- alev, duman
def ates(K, kam, t, g=1., parlak=0.):
    """sunağın alevi ve boğa: alev uçları kıvranır; g 0..1.4 boy"""
    koy(K, 'y_sunak_bos', None, None, kam)
    if g <= .02: return
    p = parca('y_alev'); x0, y0, w, h = p.x0, p.y0, p.en, p.boy; P, Q = [], []
    for i, u in enumerate(np.linspace(.04, .96, 7)):
        for j, v in enumerate((.98, .62, .28, .02)): k = (1-v)**1.3; dx = (9*math.sin(t*7.1+i*1.9-j*1.1)+5*math.sin(t*12.7+i*3.1-j))*k; dy = -(g-1)*h*k*.9+(8*math.sin(t*9.3+i*2.3+j)*k); P.append((x0+u*w, y0+v*h)); Q.append((x0+u*w+dx, y0+v*h+dy))
    koy(K, p, 212, 452, kam, kukla=(P, Q), ton=(1+.25*parlak,)*3); koy(K, 'y_boga', None, None, kam, golge=.3)
def duman(K, kam, x, y, t, boy=120., n=3, a=1., genis=9., kop=None, renk=(.80, .77, .79)):
    """ince duman telleri: ak mine çizgi, siyah kenar. kop: 0..1 alttan kopar"""
    F, E = K
    for i in range(n):
        u = np.linspace(0, 1, 46); f = i*2.1; dx = genis*(np.sin(u*5.2-t*1.5+f)*u**.8+.55*np.sin(u*11-t*2.3+f*1.7)*u)+(i-(n-1)/2)*3.2*(1+u*1.6); P = np.stack(ek_(kam, x+dx, y-u*boy), 1); k = kam[2]*S*(1.9*(1-u)**.6+.35)*(1+.35*np.sin(u*9-t*2+f)); al = a*(.95-.25*i/n)
        if kop is not None: q = u >= kop; P, k = P[q], k[q]
        if len(P) < 4: continue
        cizgi(F, P, k*1.55, (.12, .10, .11), al*.75, uc=(.2, .05)); cizgi(F, P, k, renk, al, uc=(.2, .05))
def nokta_isik(F, kam, x, y, r, g, renk=(.25, .55, 1.)): sx, sy = ek2(kam, x, y); isik_noktasi(F, sx, sy, r*kam[2], g, renk)
def bitis(K, kam_f, t, lx=0., ly=-.5, guc=1., altin=1.05, cam=.7, b=.5, vin=1., esik=.84, ilik=.32):
    isikla(K, t, lx, ly, guc=guc, altin=altin, cam=cam); F = parla(K[0], esik, 16, ilik); return yolbul(F, kam_f, t, 30, b) if kam_f else F
# ====================================================== H01: sunak
BABA, BUY, KUC = (56, 672), (412, 634, .30), (352, 650, .255)      # büyük oğul (turkuaz), küçük oğul (bordo)
TAS = (372, 432)                                      # taşın düştüğü yer (koy)
def kam_a(t):
    y = [(T0, (534.5, 420, 1.80)), (T0+.75, (534.5, 424, 1.82), io), (A('H01@Laokon')+.38, (304, 548, 3.18), git), (tDOK-.10, (298, 546, 3.30), io), (tDOK+.35, (300, 540, 3.42), cik), (tIKI-.10, (300, 541, 3.50), io), (tIKI+.42, (384, 548, 5.2), git), (tAT+.05, (382, 545, 5.35), io), (tPL-.02, (376, 470, 6.4), io), (tPL+.34, (TAS[0], TAS[1]+1, 17.), gir)]
    return sigdir(sal(yol(t, y), t, 2.2, 3))
def sunak(t):
    k = kam_a(t); K = levha(AD).ciz(k); par = O.zarf(t, tDOK+.10, .16, .25, .7); kal = 1+.16*math.sin(t*2.2)*.5+.62*par; ates(K, k, t, kal, par); F, E = K
    duman(K, k, 212, 300-55*(kal-1), t, 150, 3, .8*float(sg(k[2], 1.9, 2.6))+.2)
    kol = kf(t, [(T0, -.30), (A('H01@kıyıda'), -.30), (tDOK-.30, .10), (tDOK+.10, .02), (tDOK+.9, .0), (tIKI+.3, -.18)]); dk = kf(t, [(tDOK-.25, 0.), (tDOK+.18, 1.), (tDOK+.85, 1.), (tDOK+1.4, .15)])
    hz = [((2, 9), 0)]; e, _ = baba(K, k, t, *BABA, kol=kol, kase=dk, egil=.05+.05*math.sin(t*.9)-.05*float(sg(t, tDOK-.4, tDOK+.1)), bas_rot=.05*math.sin(t*.8), golge=.5)
    if dk > .3 and e:                                  # sununun altın akışı
        ex, ey = e[0]+15, e[1]+3; P = np.array([ek_(k, ex+7*u, ey+u*u*(30)) for u in np.linspace(0, 1, 12)]); cizgi(F, P, 2.6*k[2]*S*min(1, (dk-.3)*2), (.10, .16, .25), 1.); cizgi(F, P, 1.5*k[2]*S*min(1, (dk-.3)*2), (.45, .74, .92), 1., E=E)
    # oğullar: küçük kolunu geriye alır, atar; büyüğü önce babasına, sonra taşa bakar
    g = t-tAT; at_ = (0, 0) if g < -.42 else tuple(kf(g, [(-.42, (0., 0.)), (-.10, (62., 40.)), (.07, (-130., -64.)), (.34, (-96., 60.)), (1.2, (-40., 30.))]))
    r1 = ogul(K, 'sH_ogul', k, t, *BUY, ayna=True, egil=.02*math.sin(t*1.1), bas_rot=kf(t, [(tAT+.1, .06), (tAT+.32, -.16)])+.03*math.sin(t*1.3), el_sag=(0, 46), el_sol=(20, 30), golge=.5)
    r2 = ogul(K, 'x_kisi_01', k, t, *KUC, egil=kf(g, [(-.5, 0.), (-.12, .13), (.10, -.11), (.8, -.03)]), bas_rot=kf(g, [(-.4, 0.), (.1, -.10)]), el_sag=at_, el_sol=(0, 20), zip_=5*O.zarf(t, tAT-.05, .08, .02, .16), golge=.5)
    if g > .04 and t < tPL+.03:                       # taş
        u = (g-.04)/(tPL-tAT-.04); x0, y0, _ = r2[3]((1481, 3037)); x0, y0 = KUC[0]+12, KUC[1]-150; x = x0+(TAS[0]-x0)*u; y = y0+(TAS[1]-y0)*u-64*4*u*(1-u)*.5; sx, sy = ek_(k, x, y); rr = k[2]*S*2.5*(1-.35*u); cv2.circle(F, (int(sx*16), int(sy*16)), int(rr*1.45*16), (.08, .07, .07), -1, cv2.LINE_AA, 4); cv2.circle(F, (int((sx-rr*.15)*16), int((sy-rr*.2)*16)), int(rr*16), (.80, .78, .78), -1, cv2.LINE_AA, 4)
    if t > tPL:                                       # suya değince halka
        for i in range(3):
            u = (t-tPL)*1.6-i*.12
            if u > 0: an = np.linspace(0, 2*np.pi, 70); q = np.stack(ek_(k, TAS[0]+np.cos(an)*u*34, TAS[1]+np.sin(an)*u*12), 1); cizgi(F, q, k[2]*S*.55*max(.2, 1-u), (.10, .09, .10), .9*max(0, 1-u)); cizgi(F, q+(0, k[2]*S*.5), k[2]*S*.4, (.95, .94, .95), .8*max(0, 1-u))
    nokta_isik(F, k, 212, 400, 60+50*par, .10+.42*par, (.10, .42, 1.)); return bitis(K, kam_a, t, kf(t, [(T0, .5), (tDOK, -.45), (tIKI, .2)]), -.5, 1.+.5*par, vin=1.)
# ====================================================== H02: deniz (imza an)
YS = [dict(x=-1.55, d=3.9, renk='yesil', t=tBAS-.02, faz=0., ac=tKAN-.04, en=.200, yuk=1.93, ayna=False), dict(x=1.42, d=4.5, renk='mavi', t=tBAS+.34, faz=2.1, ac=tKIR+.02, en=.205, yuk=2.08, ayna=True)]
def kam_s(t):
    """(ufuk y, yakınlık, yatay kayma)"""
    a, b = el(t, 3., 8); s = O.sars(t, [(q['t'], 13.) for q in YS]+[(tIBI, 7.)]); y = kf(t, [(tSU, -300., io), (tCAR-.05, 380., io), (tCAR+.42, 640., io), (tKAR, 652.), (tKAR+.55, 620.), (tIKY, 610.), (tBAS, 640.), (tKAN, 770.), (tIBI, 792.), (tGEC, 820.), (tKIY, 1180.)]); z = kf(t, [(tSU, 1.9), (tCAR+.4, 1.), (tKAR-.05, 1.03), (tKAR+.55, 1.36), (tIKY, 1.40), (tBAS-.1, 1.06), (tKAN, 1.), (tGEC, 1.05), (tKIY, 1.3)]); return y+b+s[1], z, a+s[0]
def yuzer(t, i):
    """kabartının yeri ve gücü: (X, D, A, iz)"""
    s = i*.16; X = kf(t, [(tKAB+s, (-3.4, 4.1)[i]), (tKAB+1.15, (-2.9, 3.3)[i]), (tIKY+.1, (-2.4, 2.6)[i]), (YS[i]['t'], YS[i]['x'])]); D = kf(t, [(tKAB+s, 17.), (tKAB+.55, 15.5), (tIKY+.1, 10.5), (YS[i]['t'], YS[i]['d'])], lambda u: u); A_ = kf(t, [(tKAB+s-.05, 0.), (tKAB+s+.42, 1.05), (tKAB+.95, .80), (tIKY-.18, .10), (tIKY+.25, .50), (YS[i]['t']-.10, .42), (YS[i]['t']+.25, 0.)]); return X, D, A_, float(sg(t, tKAB+.45, tKAB+.8))*(1-float(sg(t, YS[i]['t'], YS[i]['t']+1.4)))
def olay(X, D, t):
    h = 0.; u = t-tPL
    if u < 2.2: h = h+N.halka(X, D, 0., 2.45, u, A=.085, hiz=.95, k=9.5)
    for i in (0, 1):
        x, d, a, iz = yuzer(t, i)
        if a > .003: h = h+N.kabarti(X, D, x, d, a*.80, 1.05+.02*d, 1.2)
        if iz > .003: h = h+N.iz(X, D, x, d, .16*iz, .26, 10., .30)
        q = t-YS[i]['t']
        if 0 < q < 2.8: h = h+N.halka(X, D, YS[i]['x'], YS[i]['d'], q, A=.11, hiz=1.3, k=6., en=.8, som=.7)
    return h
def boy_(q, t, k):
    """yılanın boynu ve başı: ekran noktaları"""
    yh, zz, dx = k; sx, sy, pb = N.yer(q['x'], q['d'], yh, zz); sx += dx; u = O.vur(t, q['t'], .62, 0, .10); dal = math.sin(t*1.75+q['faz']); d2 = math.sin(t*1.75+q['faz']-1.0); en = q['en']*pb; yon = 1 if q['x'] < 0 else -1; egl = float(sg(t, tIBI-.12, tIBI+.50)); gec = float(np.clip((t-tGEC)/(tKIY-tGEC), 0, 1))**2.2
    h = q['yuk']*pb*u; hx = sx+yon*(.10+.52*egl)*pb*u+dal*16; hy = sy-h+egl*.42*pb-gec*3.0*pb+d2*7; kv = .34*pb*u*yon; P = [(hx, hy), (hx-yon*.02*pb, hy+.22*h+20), (sx-kv*1.15+d2*10, hy+.46*(sy-hy)), (sx-kv*.55, hy+.70*(sy-hy)), (sx+kv*.35, hy+.92*(sy-hy)), (sx+kv*.25, sy+.55*pb)]; return P, en, u, egl, gec, sx, sy, pb, dal, d2
def deniz_(t):
    k = yh, zz, dx = kam_s(t); dal = kf(t, [(tSU, .85), (tCAR-.04, .95), (tCAR+.30, -.10), (tCAR+.44, 0.), (tKAB, 0.), (tKAB+.9, .10), (tBAS, .22), (tIBI, .30)]); K = N.deniz(yh, zz, t, olay, dal=dal, ada_x=560-dx/4.6/zz); F, E = K
    for i in ((1, 0)):                                # yüzen kıvrımlar: sırt suyun üstünde kubbe kubbe görünür
        X, D, a, _ = yuzer(t, i); v = float(sg(t, tIKY-.02, tIKY+.30))*(1-float(sg(t, YS[i]['t']-.16, YS[i]['t']+.12)))
        if v > .02:
            n = 60; s = np.linspace(0, 1, n); Dd = D+.2+s*7.5; Xx = X+.75*np.sin(s*8.2-t*5.2+i*1.7)*(.25+s); yk = (np.sin(s*17.5-t*7.4+i)*.40+.10)*v*(1-s**2)-.30*(1-v); pr = [N.yer(x, d, yh, zz) for x, d in zip(Xx, Dd)]; q = np.array([p[2] for p in pr]); P = np.stack([np.array([p[0] for p in pr])+dx, np.array([p[1] for p in pr])-yk*q], 1); V.yilan(K, P, (960, 540, 1.), t, .155*q[0], bat=-yk*q, enler=q/q[0], renk=YS[i]['renk'], bas_=False, ibik=0., golge=.2, prof=lambda u: np.interp(u, [0, .12, .5, 1], [.55, .9, 1., .35]))
    for i in (1, 0):
        q = YS[i]
        if t < q['t']-.02: continue
        P, en, u, egl, gec, sx, sy, pb, dal_, d2 = boy_(q, t, k); ac = 0. if t < q['ac']-.2 else max(0., O.vur(t, q['ac'], .34, .10, .16)); ag = kf(t, [(q['ac']-.05, .08), (q['ac']+.25, .62), (tIBI, .30), (tIBI+.32, 1.), (tGEC, .85)]); dl = float(sg(t, q['ac']+.30, q['ac']+.50))*(.75+.25*math.sin(t*9+i)); bz = 1+.34*egl+1.5*gec; kb = (960, 540, 1.)
        V.boyun(K, P, kb, t, en, su_y=sy+6*S, renk=q['renk'], roll=-1.5*(1 if i == 0 else 1), kuyruk=.99); V.bas_on(K, P[0][0], P[0][1]-en*.35, kb, en*1.02*bz, .05*dal_*(1 if i == 0 else -1)+(.07-.16*egl)*(1 if i == 0 else -1), ag, dl, t=t+i*1.7, ac=ac, don=.5*d2, ayna=q['ayna'], golge=.25, ton=None if i == 0 else (1.18, .93, .88)); N.sicrat(K, sx, sy+10, en*1.9, (t-q['t']+.02)/.95, tohum=i*7+3, n=17, yuk=1.5)
    c = float(sg(t, tGEC+.05, tKIY-.02)); lx = kf(t, [(tSU, .3), (tKAB, .1), (tBAS, -.4), (tIBI, .2)]); isikla(K, t, lx, -.6, guc=.95, altin=1.0, cam=.6); F = parla(K[0], .86, 14, .28); return F
def karin(F, E, t, u):
    """yılanın karnı üstümüzden geçer: u 0..1"""
    if u <= 0: return
    K = (F, E); kb = (960, 540, 1.)
    for i, (y0, y1, en, renk, hz) in enumerate(((-420, 250, 330, 'yesil', 900.), (-900, 760, 360, 'mavi', -700.))):
        y = y0+(y1-y0)*float(cik(u*(1.25-.2*i))); P = np.array([(-420+j*340+((t*hz) % 400)*0, y+90*math.sin(j*.8+i*2+t*.8)) for j in range(9)], np.float64)
        if hz < 0: P = P[::-1]
        V.yilan(K, P, kb, t, en, renk=renk, bas_=False, ibik=0., golge=.55, roll=np.full(9, -1.1), prof=lambda v: np.ones_like(v), sirt=1, kuyruk=.99)
# ====================================================== H03: kıyı, halkalar
def kam_k(t):
    y = [(tKIY-.05, (384, 560, 5.0)), (tCOC-.02, (382, 566, 5.35), io), (tDOL, (380, 572, 6.6), git), (tLAO-.10, (380, 573, 7.0), io), (tLAO+.24, (140, 545, 4.6), git), (tKOS+.02, (150, 548, 4.7), io), (tKOS+.42, (330, 560, 4.9), git), (tDO2, (356, 566, 5.6), io), (tDO2+.55, (372, 570, 9.5), git), (tHER, (373, 571, 11.), io)]
    return sigdir(sal(yol(t, y), t, 2.6, 21, [(tKOS+.40, 9.), (tDO2+.1, 7.)]))
IKI = [('sH_ogul', 334, 640, .30, True), ('x_kisi_01', 416, 646, .275, False)]      # büyük solda (eli sağa), küçük sağda (eli sola): elleri ortada
def kiyi(t):
    k = kam_k(t); K = levha(AD).ciz(k); F, E = K; koy(K, 'y_sunak_bos', None, None, k); ates(K, k, t, .9); sik = float(sg(t, tDOL, tSUS+1.2)); tit = 2.2*math.sin(t*21)*float(sg(t, tDOL, tDOL+.4))*.3; Q = []
    for i, (ad, x, y, sc, a) in enumerate(IKI):
        yer_ = [(392+20*i, 470), (430-150*i, 520), (x+(70 if i else -70), y-22), (x+(46 if i else -46), y+8), (x+(10 if i else -10), y+12)]; C, d = V.sarma((x+2, y-10), (x+2, y-128*sc/.3), r=39-7*sik, tur=2.35, faz=.2 if i else 2.9, r2=33-6*sik, n=70); YOL, D = np.vstack([yer_, C]), np.r_[np.full(len(yer_), .3), d]; n = V.yol_boyu(YOL); u = io((t-(tKIY-.75+.10*i))/(tDOL+.55-tKIY+.75)); P, dd = V.yol_uzerinde(YOL, 90+(n-90)*u, 620, D); Q.append((P, dict(derin=dd, renk=('yesil', 'mavi')[i], ibik=0., agiz=.35, dil=.5, tohum=i, golge=.45), 8.6))
    for P, kw, en in Q: V.yilan(K, P, k, t, en, hangi='arka', ton=(.60, .60, .66), **kw)
    # Laokoon: kâse düşer, şapka uçar, koşar
    g = kis((t-tKOS)/.55); hzr = O.zarf(t, tLAO+.02, .10, .08, .14); bx = 56+(300-56)*float(cik(g))-10*hzr; ad_ = math.sin(g*math.pi*3.2); varis = float(sg(t, tKOS+.5, tONA+.2))
    if tLAO-.2 < t:
        for (ad, x, y, sc, a) in IKI[:0]: pass
    kos = float(sg(t, tKOS-.02, tKOS+.10))*(1-varis)
    def oglanlar():
        for i, (ad, x, y, sc, a) in enumerate(IKI): ogul(K, ad, k, t, x+tit, y, sc, ayna=a, egil=(-.05 if i else .05)+.02*math.sin(t*9+i)*sik, bas_rot=-.10+.05*math.sin(t*3+i), el_sol=(-34, 40-8*i), el_sag=(-40*sik, 70+20*sik), golge=.45)
    if t < tKOS+.2: oglanlar()
    if t > tLAO-.35: baba(K, k, t, bx, 664-6*varis, kol=kf(t, [(tLAO, -.15), (tLAO+.2, .25), (tKOS+.4, -.35), (tDO2+.6, -.62)]), kase=None, egil=.03+.16*kos-.10*hzr, rot=.05*kos, zip_=11*abs(ad_)*kos, etek=1.2*kos*(1+.3*math.sin(t*22)), golge=.5)
    if t >= tKOS+.2: oglanlar()
    for P, kw, en in Q: V.yilan(K, P, k, t, en, hangi='on', **kw)
    if tLAO-.3 < t: u = kis((t-tLAO)/.55); kx, ky = 196+14*u, 470+(566-470)*(u*u); koy(K, 'sH_kap', kx, ky-22*abs(math.sin(math.pi*kis((t-tLAO-.55)/.3)))*(t > tLAO+.55), k, sc=.70, rot=.3+2.0*min(1.05, u*1.1), golge=.4)
    if t > tKOS+.04: u = (t-tKOS-.04); sx_, sy_ = 116+70*u, 420-190*u+430*u*u; koy(K, 'sH_sapka', sx_, min(sy_, 640), k, sc=.30, rot=-u*7., ayna=True, golge=.35)
    sarga(K, k, t); F = bitis(K, kam_k, t, kf(t, [(tKIY, .4), (tLAO, -.5), (tSUS, 0.)]), -.5, .95); return F
def sarga(K, k, t):
    """son halkalar: iri gövdeler kareyi köşelerden örer, aralık kapanır"""
    X, Y = 372, 571; L = [((-1.6, .9), (0., .42), (1.6, .05), 15., 'yesil', tONA-.06, 1), ((1.7, -.75), (.1, -.42), (-1.6, -.10), 16., 'mavi', tONA+.22, -1), ((-1.5, -.9), (-.55, 0.), (-1.0, 1.2), 17., 'mavi', tDO2+.10, 1), ((1.5, 1.0), (.62, .1), (1.1, -1.2), 17., 'yesil', tDO2+.42, -1), ((-1.7, .15), (0., .02), (1.7, .30), 19., 'yesil', tSUS+1.10, -1)]
    for i, (a, b, c, en, renk, t0, s) in enumerate(L):
        u = float(cik((t-t0)/(1.0 if i < 4 else .85)))
        if u <= 0: continue
        gx, gy = 960/k[2], 540/k[2]; sp = 1.9-1.0*u if i < 4 else 1.; f = lambda p: (X+p[0]*88*(1. if i < 4 else 1.05), Y+p[1]*52*(1. if i < 4 else 1.)); of = (1-u)*(130 if i < 4 else 90); nx, ny = ((0, 1), (0, -1), (-1, 0), (1, 0), (0, 1))[i]; kay = s*(t-t0)*26; P = np.array([f(a), ((f(a)[0]+f(b)[0])/2, (f(a)[1]+f(b)[1])/2-6*s), f(b), ((f(b)[0]+f(c)[0])/2, (f(b)[1]+f(c)[1])/2+6*s), f(c)], np.float64)+(nx*of, ny*of); P = P[::s]; d0, d1 = P[0]-P[1], P[-1]-P[-2]; P = np.vstack([P[0]+d0*1.2, P, P[-1]+d1*1.2]); C = V.egri(P, 30); L_ = V.Y.uzunluk(C); q = np.linspace(0, L_[-1]-60, 90)+30+20*math.sin(kay*.05); C = np.stack([np.interp(q, L_, C[:, 0]), np.interp(q, L_, C[:, 1])], 1); V.yilan(K, C, k, t, en*(1+.02*math.sin(t*5+i)), renk=renk, bas_=False, ibik=0., golge=.6, prof=lambda v: np.ones_like(v), sirt=s, kuyruk=.99, tohum=i)
# ====================================================== H04: kaçış ve fısıltı
KACAN = [('l_kisi_03', 455, 640, .24, True, .00, 330), ('l_kisi_08', 520, 655, .24, True, .06, 300), ('l_kisi_17', 600, 668, .25, True, .02, 310), ('l_kisi_12', 470, 735, .28, False, .05, 420), ('l_kisi_20', 560, 748, .29, True, .00, 400), ('l_kisi_18', 660, 742, .29, False, .09, 380), ('l_kisi_15', 420, 850, .37, False, .04, 620), ('l_kisi_21', 640, 872, .39, True, .00, 640)]
def kam_f(t):
    y = [(tHER-.05, (520, 690, 2.55)), (tKAC, (522, 690, 2.62), io), (tKAC+.55, (560, 700, 2.40), cik), (tSON-.05, (575, 702, 2.42), io), (tFIS-.02, (842, 738, 7.6), git), (tBSL, (812, 738, 7.7), io), (tMIZ, (752, 739, 7.6), io), (tATM, (700, 740, 7.4), io), (tDED, (640, 742, 7.2), io), (tDED+.26, (596, 742, 7.0), io), (tONL+.06, (330, 600, 3.4), lambda u: git(u, 2.4))]
    return sigdir(sal(yol(t, y), t, 2.6, 33, [(tKAC+.05, 9.)]))
#   ad, x, y, ölçek, ağız, kulak, dudak sırası; hepsi aynalı: sola bakar, iplik sağdan sola gider
ZIN = [('l_kisi_12', 868, 928, .30, (1087, 3048), (1018, 3058)), ('l_kisi_15', 812, 932, .30, (2378, 3118), (2315, 3095)), ('l_kisi_11', 762, 812, .30, (1250, 2782), (1180, 2760)), ('l_kisi_18', 708, 930, .30, (2742, 3118), (2718, 3050)), ('l_kisi_09', 656, 928, .30, (950, 2806), (900, 2795)), ('x_kisi_02', 604, 928, .31, (1920, 2832), (1880, 2790))]
def zinc_an(i): return kf(i, [(0, tFIS-.02), (1, tBSL-.05), (2, tMIZ-.10), (3, tATM-.06), (4, tATM+.52), (5, tDED+.10)], lambda u: u)
def kosan(K, k, t, L=KACAN):
    for ad, x, y, sc, a, d, hz in L:
        u = max(0., t-tKAC-d); ur = O.zarf(t, tHER+.05+d*.6, .10, tKAC-tHER-.1, .1); e = min(1., u*7); yon = -1 if x < 430 else 1; xx_ = x+yon*hz*(u*u*2.2 if u < .28 else .1725+(u-.28)*1.25); ad_ = math.sin(u*17+d*40)
        if abs(xx_-k[0]) > 960/k[2]+150: continue
        fig(K, ad, k, t, xx_, y, sc, ayna=(yon < 0) == (ad in ('l_kisi_12', 'l_kisi_15', 'l_kisi_18')), egil=yon*(.20*e-.09*ur), rot=.05*ad_*e, zip_=13*abs(ad_)*e*sc/.3, bas_rot=.10*ur, golge=.5, bul=0.)
def kacis(t):
    k = kam_f(t); K = levha(AD).ciz(k); F, E = K; koy(K, 'y_sunak_bos', None, None, k); ates(K, k, t, .7*(1-float(sg(t, tKAC, tSON))))
    if t < tFIS: kosan(K, k, t)
    for i, x in enumerate((430, 520, 600, 690)): O.toz(F, k, x+60, 740+40*(i % 2), t, tKAC+.10+.07*i, en=90, yuk=44, n=9, sure=1.1, guc=.42, renk=(.55, .66, .62), tohum=i, yon=60)
    yk = float(sg(k[2], 3.4, 6.2))
    if yk > 0: F[:] = odak(F, 0, 0, -.6, 7., yk); F *= 1-.45*yk
    if t > tSON-.25: zincir(K, k, t)
    return bitis(K, kam_f, t, kf(t, [(tHER, .5), (tFIS, .2), (tDED, -.4)]), -.5, 1.)
def zincir(K, k, t):
    Y = []; gel = float(cik((t-tSON+.20)/.55))
    for i in range(len(ZIN)-1, -1, -1):
        ad, x, y, sc, ag, ku = ZIN[i]; ti, tj = zinc_an(i), zinc_an(i-1) if i else -9; soy = O.zarf(t, ti-.22, .20, .30, .35); din = O.zarf(t, tj+.12, .14, .34, .3) if i else 0.; hay = math.sin((t-tATM)*13)*O.zarf(t, tATM+.02*i, .08, .62, .3)*.09; r = fig(K, ad, k, t, x+(1-gel)*(60+18*i)*1., y, sc, ayna=True, egil=-.10*soy+.05*din, bas_rot=(.13*soy-.10*din)+hay, golge=.55); m = nokta(ad+'_bas', ag, r[0], r[1], r[2], sc, True); q = nokta(ad+'_bas', ku, r[0], r[1], r[2], sc, True); Y.append((i, m, q))
    Y.sort(); P = []; IS = []
    for i, m, q in Y:
        if i: P += [((P[-1][0]+q[0])/2, (P[-1][1]+q[1])/2+5), q]; IS.append((len(P)-1, zinc_an(i-1)+.42))
        P += [m]; IS.append((len(P)-1, zinc_an(i)))
    son = P[-1]; ucus = kis((t-zinc_an(5)-.06)/.30); P += [(son[0]-16, son[1]+2)]; IS.append((len(P)-1, zinc_an(5)+.08)); pts = [ek2(k, *p) for p in P]; ix = float(np.interp(t, [a for _, a in IS], [n for n, _ in IS], left=-1)); 
    if ix < 0: return
    Q = egri(np.array(pts), 40*(len(pts)-1)); C = egri(np.array(pts), 40*(len(pts)-1)); n = len(C)-1; u1 = kis(ix/(len(pts)-1)); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; h = L[int(u1*n)]/L[-1]; iplik(K, pts, 0., max(.004, h), 5.2, t, uc_isik=0.); j = int(u1*n); p0, p1 = C[max(0, j-6)], C[j]; yon = math.atan2(p1[1]-p0[1], p1[0]-p0[0]) if j > 0 else math.pi; mz = .8+.9*float(sg(t, tMIZ-.1, tMIZ+.3))
    mizrak_(K, p1[0]+(-1500*ucus**1.6), p1[1]-40*ucus, yon if ucus <= 0 else math.pi+.06, 62*mz*(1+1.6*ucus), 1.)
def mizrak_(K, x, y, yon, boy, a=1.):
    """iğne: küçük altın mızrak, ucu (x,y)'de (1080p px)"""
    F, E = K; c, s = math.cos(yon), math.sin(yon); q = lambda b, u: ((x+(b*c-u*s)*boy)*S, (y+(b*s+u*c)*boy)*S); sap = np.array([q(-.22, 0), q(-1.35, 0)]); cizgi(F, sap, .085*boy*S, (.05, .07, .10), a); cizgi(F, sap, .050*boy*S, ALTIN, a, E=E); U = np.array([q(0, 0), q(-.16, .085), q(-.30, 0), q(-.16, -.085), q(0, 0)])
    for g, rk in ((1, (.05, .07, .10)), (0, (.50, .82, .98))):
        m = np.zeros((H, W), np.uint8); pt = np.round(U*16).astype(np.int32); cv2.fillPoly(m, [pt], 255, cv2.LINE_AA, 4)
        if g: cv2.polylines(m, [pt], True, 255, max(1, int(.05*boy*S)), cv2.LINE_AA, 4)
        w = m.astype(f32)[..., None]*f32(a/255); F *= 1-w; F += w*np.array(rk, f32)
    isik_noktasi(F, x-.1*boy*c, y-.1*boy*s, 15, .55*a)
# ====================================================== H05: boş sunak, kaçan yüzler, donma
SAP = (352, 612)                                      # şapkanın durduğu yer
#   ad, x, y, ölçek, ayna, baş kaçışı (dönme), baş aynası var mı, kaçış sırası
SON = [('l_kisi_08', 470, 598, .235, False, .14, False, 3), ('l_kisi_17', 556, 600, .235, False, .13, True, 1), ('l_kisi_03', 512, 604, .24, False, .10, False, 5),
       ('l_kisi_12', 428, 640, .27, False, -.12, True, 0), ('l_kisi_07', 598, 630, .27, False, .14, True, 4), ('l_kisi_20', 484, 650, .28, False, .14, True, 2), ('l_kisi_18', 545, 656, .28, True, .12, True, 6), ('l_kisi_21', 646, 662, .28, False, .15, True, 7)]
GENC = (604, 612, .27)
def kam_e(t):
    y = [(tONL-.02, (330, 600, 3.4)), (tONL+.42, (296, 560, 4.3), cik), (tADA, (300, 562, 4.5), io), (tOLM+.35, (340, 590, 5.2), git), (tKIM-.12, (346, 594, 5.4), io), (tCIK, (470, 588, 3.05), git), (tHAK, (480, 590, 3.12), io), (tDEM+.2, (486, 590, 3.05), io), (T1+1, (488, 590, 3.0), io)]
    return sigdir(sal(yol(t, y), t, 2.0, 41, [(tONL+.16, 12.)]))
def genc(K, k, t, don):
    x, y, sc = GENC; kirp = max(0., 1-abs(don-.55)/.09) if don is not None else O.kirpma(t, 3, 2.9, .15, [(tDON-.6, tDON+.1)]); bk = (0., .05) if don is not None else tuple(kf(t, [(tKIM, (-.9, .55)), (tHAK, (-.6, .8)), (tDEM+.1, (-.35, .9)), (tDON, (-.35, .85)), (tDON+.12, (-.6, .7))]))
    return fig(K, 'l_sinon_govde', k, t, x, y, sc, egil=.0, basad='l_sinon_bas', bas_rot=.03, golge=.45, goz_=lambda K_, hx, hy, s_, r: portre.bas(K_, 'sinon', hx, hy, k, s_, r, bk, kirp))
def bos(t, don=None):
    k = kam_e(t); K = levha(AD).ciz(k); F, E = K; koy(K, 'y_sunak_bos', None, None, k); F *= .93; sn = 1-float(sg(t, tOLM-.05, tOLM+.5)); nokta_isik(F, k, 205, 452, 16, .28*sn*(.8+.2*math.sin(t*17)), (.06, .22, .95)); duman(K, k, 206, 452, t, 120, 1, .85*float(1-sg(t, tOLM+.5, tKIM+.3)), 10., kop=float(sg(t, tOLM+.05, tKIM)))
    for i in range(3):                                # koyda son halka
        u = ((t-tONL)*.42-i*.28)
        if 0 < u < 1: an = np.linspace(0, 2*np.pi, 70); q = np.stack(ek_(k, 366+np.cos(an)*u*52, 446+np.sin(an)*u*17), 1); cizgi(F, q, k[2]*S*.7*(1-u), (.10, .09, .10), .8*(1-u)); cizgi(F, q+(0, k[2]*S*.7), k[2]*S*.5, (.95, .94, .95), .7*(1-u))
    if t > tKIM-.35:
        L = sorted([(q[2], q) for q in SON]+[(GENC[1], None)], key=lambda q: q[0])
        for _, q in L:
            if q is None: genc(K, k, t, don); continue
            ad, x, y, sc, a, kac, yan, sr = q; tk = kf(sr, [(0, tKIM+.30), (7, tDEM+.10)], lambda u: u); u = O.vur(t, tk, .30, .16, .10); ka = bool(yan) and u > .5; sx = 1. if not yan else max(.40, abs(1-2*kis(u))**.6); fig(K, ad, k, t, x, y, sc, ayna=a, egil=.03*u*(1 if sr % 2 else -1), bas_rot=kac*kis(u, -.2, 1.15), bas_ayna=ka, bas_sx=sx, golge=.45)
    koy(K, 'sH_kap', 262, 596, k, sc=.75, rot=1.85, golge=.5); w = .20*math.exp(-1.5*max(0, t-tONL-.1))*math.sin((t-tONL)*8.); koy(K, 'sH_sapka', *SAP, k, sc=.30, rot=-.10+w, ayna=True, golge=.55)
    v = t-tONL-.10                                    # altın mızrak saplanır, titrer, toz olur
    if v < 1.1:
        g = kis(v/.12); tx, ty = SAP[0]-26, SAP[1]+4; x, y = tx+(1-g)*180, ty-(1-g)*60; toz_ = float(sg(v, .45, 1.05)); sx, sy = ek2(k, x, y); ay = math.pi-.62+.10*math.exp(-5*max(0, v-.12))*math.sin(v*55); mizrak_(K, sx, sy, ay, 58*k[2]/3.4*1.25, 1-toz_); O.kivilcim(F, k, tx+20, ty-26, t, tONL+.10+.42, n=26, hiz=40, sure=.8, r=2.6, aci=-1.2, yay_=1.6, guc=.8*(v > .4))
    return bitis(K, kam_e, t, kf(t, [(tONL, -.4), (tKIM, 0.), (T1, .35)]), -.5, .92, altin=.9)
# ======================================================
@functools.lru_cache(1)
def onceki():
    try:
        import film; return film.modul('G').kare(T0-.001).astype(f32)/255
    except BaseException: return np.zeros((H, W, 3), f32)+np.array((.045, .03, .022), f32)
def kare(t, don=None):
    if t < tSU:
        F = sunak(t)
        if t < T0+.75: F = eri(onceki(), F, (t-T0+.02)/.77, 8, (0, 1))
    elif t < tKIY: 
        F = deniz_(t); g = 1-float(sg(t, tSU-.02, tSU+.16)); F = O.ortu(F, g*.55, (.86, .82, .84)); u = kis((t-tGEC)/(tKIY-tGEC-.02))
        if u > 0: E = np.zeros_like(F)+.5; karin(F, E, t, u)
    elif t < tHER: F = kiyi(t)
    elif t < tONL: F = kacis(t)
    else: F = bos(t, don)
    return bitir(F, int(t*30), ken=1.)
_k = kam_e(tDON); _g = (GENC[0]+(1212-1262)*GENC[2]-_k[0])*_k[2]+960, (GENC[1]+(1949-2690)*GENC[2]-_k[1])*_k[2]+540
DON_YUZ = (round(_g[0]), round(_g[1]), round(90*GENC[2]*_k[2]))
