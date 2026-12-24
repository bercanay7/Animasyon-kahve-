"""H: yılanlar ve üçüncü donma.
OYUN (kim ne istiyor, ne yapıyor, ne tepki alıyor)
 H01 Laokoon sunuyu ateşe döker, alev kabarır. Küçük oğul sıkılmıştır: taşını havaya atıp tutar, sonra denize fırlatır. Göz taşla suya iner.
 H02 Taşın halkası söner; "çarşaf" sözünde ustanın bütün dalga çizgileri gerilir, dümdüz olur. Sonra halka TAŞSIZ gelir: adanın önünde çizgiler iki yerde kabarır, iki iz üstümüze açılır. Boyunlar suyu yarar;
     "kan kırmızısı"nda ibikler yelpaze gibi açılır, "ibikler"de iki baş üstümüze eğilir (İMZA AN). Karınları üstümüzden geçer.
 H03 İki kardeş el ele; halkalar dışarıdan dolanır. Laokoon kâseyi düşürür, şapkası uçar, koşar; yumruğu küçük ellerin üstüne kapanır; pulların arasındaki son aralık da kapanır. Yüz, ısırık, kan yok.
 H04 Kalabalık kaçar, kıyı boşalır. Fısıltı: altın iplik iğne gibi bir ağızdan ötekinin kulağına girer, onun ağzından çıkar; iğnenin ucu küçük altın bir mızraktır, büyür, sunağa fırlar.
 H05 Mızrak sunaktaki sahipsiz şapkaya saplanır, toz olur. Kalabalık sokulur. Biri elini kaldırır, ağzını açacak olur; yanındaki dönüp ona bakar; eli iner, başını eğer; gözler sırayla kaçar.
     DONMA 3: herkes başka yere bakarken arkadaki genç adam bize bakar, bir kez göz kırpar."""
from motor import *
import motor as M, oyun as O, portre
from zaman import A, Z
import s_H_yilan as V, s_H_deniz as N
B = Z.get('SAHNE') or {}; T0 = B.get('H', A('H01')-.58); T1 = B.get('I', A('H05$')+.42)
# ---------- anlar (sıra korunur)
tLA0 = A('H01@Laokon'); tDOK = A('H01@kurban'); tIKI = A('H01@İki'); tAT = A('H01@yanındaydı')+.10; tPL = min(A('H01$')-.02, tAT+.62); tSU = tPL+.20                      # taş suya değer; göz suya iner
tCAR = A('H02@çarşaf'); tKAR = A('H02@karşı'); tKAB = A('H02@su'); tIKY = A('H02@İki'); tBAS = A('H02@başlarında'); tKAN = A('H02@kan'); tKIR = A('H02@kırmızısı'); tIBI = A('H02@ibikler'); tGEC = min(A('H02$')+.55, A('H03')-.62); tKIY = A('H03')-.12
tCOC = A('H03@çocuklara'); tDOL = A('H03@dolandılar'); tLAO = A('H03@Laokon')-.06; tKOS = A('H03@koştu'); tONA = A('H03@ona'); tDO2 = A('H03@dolandılar#2'); tSUS = A('H03$')
tHER = A('H04')-.10; tKAC = A('H04@kaçıştı'); tSON = A('H04@Sonra'); tFIS = A('H04@fısıldaşmaya'); tBSL = A('H04@başladılar'); tMIZ = A('H04@mızrağı'); tATM = A('H04@atmayacaktı'); tDED = A('H04@dediler'); tONL = A('H05')-.12
tADA = A('H05@adam'); tOLM = A('H05@ölmüştü'); tKIM = A('H05@Kimse'); tCIK = A('H05@çıkıp'); tHAK = A('H05@haklıysa'); tDEM = A('H05@demedi'); tDON = next((d for d, s in Z.get('DURMA', []) if T0 < d < T1), T1-.2)
tSAP = tONL+.10; tATIS = min(max(tDED+.30, tSAP-.46), tSAP-.34)                                                                                      # mızrak ağızdan fırlar; şapkaya saplanır
AD = '162v_b'
# ---------- hafif parça: 4x düzeyi bellekte tutmaz
@functools.lru_cache(None)
def hp(ad, enb=2.6):
    p = Parca(ad)
    while len(p.d) > 1 and p.d[0][0] > enb and p.d[1][0] >= 1.4: p.d.pop(0)
    return p
@functools.lru_cache(None)
def var(ad): return os.path.exists(f'{KLASOR}/{ad}.png')
def duzen(ad, t, x=None, y=None, sc=.3, ayna=False, rot=0., egil=0., bas=0., yuk=0., zip_=0., ek=(), nefes=1., hx=None, hy=None, basad=None, enb=2.6, th=None):
    """yalnız geometri. hx,hy verilirse BAŞIN mili oraya gelir (ayak hesaplanır). yr((px,py)): parçanın kendi noktasının dünyadaki yeri ve dönüşü"""
    p = hp(ad, enb); b_ = basad or ad+'_bas'; b = hp(b_, enb) if var(b_) else None; X0, Y0 = p.mil; m = -1 if ayna else 1
    if hx is not None: x, y = hx-(b.mil[0]-X0)*sc*m, hy-(b.mil[1]-Y0)*sc
    P, Q = O.omurga(p, t, egil*m, bas*m, nefes, O.hash_(ad) if th is None else th, yuk=yuk*m, ek=ek); Y = y-zip_; c, s = math.cos(rot), math.sin(rot)
    def yr(pt): ax, ay, ha = O.tasi(P, Q, *pt); dx, dy = (ax-X0)*sc*m, (ay-Y0)*sc; return x+dx*c-dy*s, Y+dx*s+dy*c, rot+ha*m
    return p, b, x, Y, P, Q, yr, m
def fig(K, ad, kam, t, x=None, y=None, sc=.3, ayna=False, rot=0., egil=0., bas=0., bas_rot=0., bas_ayna=False, bas_sx=1., yuk=0., zip_=0., ek=(), nefes=1., golge=.45, ton=None, a=1., bul=0., gbul=0., goz_=None, basad=None, enb=2.6, th=None, hx=None, hy=None, **kw):
    """oyun.kisi'nin hafif eşi: gövde + baş. bas_rot: sola bakan başta + yukarı, sağa bakanda + aşağı"""
    p, b, x, Y, P, Q, yr, m = duzen(ad, t, x, y, sc, ayna, rot, egil, bas, yuk, zip_, ek, nefes, hx, hy, basad, enb, th); koy(K, p, x, Y, kam, sc=sc, rot=rot, ayna=ayna, a=a, ton=ton, golge=golge, bul=max(bul, gbul), kukla=(P, Q), **kw)
    if b is None: return x, Y, rot, yr
    HX, HY, r = yr(b.mil); r = r+bas_rot*m+nefes*.012*gur(t, O.hash_(ad)+5, .7)
    if goz_: goz_(K, HX, HY, sc, r)
    else: koy(K, b, HX, HY, kam, sc=sc, rot=r, sx=bas_sx*kw.get('sx', 1.), ayna=ayna != bas_ayna, a=a, ton=ton, golge=golge*.6, bul=bul)
    return HX, HY, r, yr
def nokta(ad, pt, hx, hy, r, sc, ayna=False):
    """başın üstündeki bir nokta (ağız, kulak) dünyada nerede"""
    b = hp(ad); dx, dy = (pt[0]-b.mil[0])*sc*(-1 if ayna else 1), (pt[1]-b.mil[1])*sc; c, s = math.cos(r), math.sin(r); return hx+dx*c-dy*s, hy+dx*s+dy*c
def ek2(kam, x, y): X, Y, z = kam; return (x-X)*z+960, (y-Y)*z+540          # dünya -> 1080p px
def sal(kam_, t, g=2., tohum=1, sars=()):
    x, y, z = kam_; a, b = el(t, g, tohum); s = O.sars(t, list(sars)) if sars else (0, 0); return x+(a+s[0])/z, y+(b+s[1])/z, z
def sigdir(k):                                        # pencere levhanın dışına taşmasın (162v: 1069x1405)
    x, y, z = k; z = max(z, 1.80); hw, hh = 960/z+.3, 540/z+.3; return kis(x, hw, 1069-hw), kis(y, hh, 1405-hh), z
def bezier(u, *P): P = np.array(P, np.float64); n = len(P)-1; c = np.array([math.comb(n, i)*u**i*(1-u)**(n-i) for i in range(n+1)]); return c@P
def ac_(F, g): F += g*F*np.clip(1-F, 0, 1); return F  # koyuları açar, beyazı patlatmaz
def bitis(K, kam_f, t, lx=0., ly=-.5, guc=1., altin=1.05, cam=.7, b=.5, esik=.84, ilik=.32, lif=0.):
    if lif > 0: ac_(K[0], lif)
    isikla(K, t, lx, ly, guc=guc, altin=altin, cam=cam); F = parla(K[0], esik, 16, ilik); return yolbul(F, kam_f, t, 30, b) if kam_f else F
# ---------- Laokoon, oğullar
def baba(K, kam, t, x, y, sc=.28, etek=0., kel=False, **kw):
    """sağa bakan Laokoon: gövde ve baş; mızraksız yumruklu kolu ayrı çizilir (kol)"""
    ek = [((3470, 2850), (etek*70, -abs(etek)*46)), ((3400, 2700), (etek*40, -abs(etek)*20))] if etek else []; return fig(K, 'l_laokoon_govde', kam, t, x, y, sc, ayna=True, ek=ek, basad='sH_rahip_bas' if kel else 'l_laokoon_bas', enb=4.1, **kw)
def kol(K, kam, yr, sc=.28, aci=0., hedef=None, w=0., kase=None, golge=.4):
    """aci: + yukarı; hedef: yumruğun gideceği yer (w 0..1); kase: 0..1 döküş, None: elinde yok. Döner: yumruğun yeri"""
    ax, ay, ar = yr((2946, 2300)); r = ar-aci; bx, by = 178*sc, -117*sc
    if hedef is not None and w > 0: d = math.atan2(hedef[1]-ay, hedef[0]-ax)-math.atan2(by, bx); r = r+(d-r)*w
    c, s = math.cos(r), math.sin(r); hx, hy = ax+bx*c-by*s, ay+bx*s+by*c
    if kase is not None: koy(K, 'sH_kap', hx+4, hy-1, kam, sc=.72*sc/.28, rot=1.0*kase, golge=.3)
    koy(K, 'l_laokoon_kol_bos', ax, ay, kam, sc=sc, rot=r, ayna=True, golge=golge); return hx, hy
def don_(E_, aci, L, dx=0., dy=0.): c, n = math.cos(aci), math.sin(aci); return [((x, y), ((x-E_[0])*c-(y-E_[1])*n+E_[0]-x+dx, (x-E_[0])*n+(y-E_[1])*c+E_[1]-y+dy)) for x, y in L]      # önkol katı döner
def ogul(K, ad, kam, t, x, y, sc=.30, ayna=False, elh=None, sag=0., sol=(0, 0), ciz=True, **kw):
    """x_kisi_01 gövdesi (özgünü sağa bakar). sag: havadaki önkolun dirsekten dönmesi (radyan; - başa doğru, + dışa); elh: alttaki elin dünyada gideceği yer"""
    if elh is not None: sol = ((elh[0]-x)/sc*(-1 if ayna else 1)+164, (elh[1]-y)/sc+415)
    ek = don_((1508, 3152), sag, [(1481, 3037), (1492, 3085), (1508, 3152)])+[((1166, 3145), sol), ((1192, 3158), sol), ((1255, 3196), (sol[0]*.45, sol[1]*.45)), ((1405, 3110), (0, 0)), ((1290, 3110), (0, 0))]
    if not ciz: return duzen(ad, t, x, y, sc, ayna, ek=ek, enb=4.1, **{k: v for k, v in kw.items() if k in ('egil', 'rot', 'zip_')})[6]
    return fig(K, ad, kam, t, x, y, sc, ayna=ayna, ek=ek, enb=4.1, **kw)
# ---------- sunak, alev, duman
SX, SY = 218, 457                                     # sunağın üstünün ortası
def ates(K, kam, t, g=1., parlak=0., olc=.75):
    """sunak: özgün alev ve boğa silinir, sunağa sığan ölçüde yeniden konur; alev uçları kıvranır. g 0..1.4 boy"""
    koy(K, 'y_sunak_bos', None, None, kam)
    if g <= .02: return
    p = parca('y_alev'); x0, y0, w, h = p.x0, p.y0, p.en, p.boy; P, Q = [], []
    for i, u in enumerate(np.linspace(.04, .96, 7)):
        for j, v in enumerate((.98, .62, .28, .02)): k = (1-v)**1.3; dx = (9*math.sin(t*7.1+i*1.9-j*1.1)+5*math.sin(t*12.7+i*3.1-j))*k; dy = -(g-1)*h*k*.9+(8*math.sin(t*9.3+i*2.3+j)*k); P.append((x0+u*w, y0+v*h)); Q.append((x0+u*w+dx, y0+v*h+dy))
    koy(K, p, SX-1, SY+1, kam, sc=olc, kukla=(P, Q), ton=(1+.25*parlak,)*3); koy(K, 'y_boga', SX-2, SY-1, kam, sc=olc*.94, golge=.3)
def duman(K, kam, x, y, t, boy=120., n=3, a=1., genis=9., kop=None, renk=(.80, .77, .79), kal=1.):
    """ince duman telleri: ak mine çizgi, siyah kenar. kop: 0..1 alttan kopar"""
    F, E = K
    for i in range(n):
        u = np.linspace(0, 1, 46); f = i*2.1; dx = genis*(np.sin(u*5.2-t*1.5+f)*u**.8+.55*np.sin(u*11-t*2.3+f*1.7)*u)+(i-(n-1)/2)*3.2*(1+u*1.6); P = np.stack(ek_(kam, x+dx, y-u*boy), 1); k = kam[2]*S*(1.9*(1-u)**.6+.35)*(1+.35*np.sin(u*9-t*2+f))*kal; al = a*(.95-.25*i/n)
        if kop is not None: q = u >= kop; P, k = P[q], k[q]
        if len(P) < 4: continue
        cizgi(F, P, k*1.55, (.12, .10, .11), al*.75, uc=(.2, .05)); cizgi(F, P, k, renk, al, uc=(.2, .05))
def nokta_isik(F, kam, x, y, r, g, renk=(.25, .55, 1.)): sx, sy = ek2(kam, x, y); isik_noktasi(F, sx, sy, r*kam[2], g, renk)
def halka2(F, k, x, y, u, r, yas=.34):
    """levhanın koyunda sönen su halkası; u 0..1"""
    if not 0 < u < 1: return
    an = np.linspace(0, 2*np.pi, 70); q = np.stack(ek_(k, x+np.cos(an)*u*r, y+np.sin(an)*u*r*yas), 1); e = k[2]*S*.62*max(.25, 1-u); cizgi(F, q, e, (.10, .09, .10), .9*(1-u)); cizgi(F, q+(0, k[2]*S*.6), e*.75, (.96, .95, .96), .85*(1-u))
# ====================================================== H01: sunak
BABA, KUC, BUY, TAS = (62, 640), (462, 644, .25), (532, 632, .30), (376, 446)      # baba, küçük oğul (bordo), büyük oğul (turkuaz), taşın düştüğü yer
def kam_a(t):
    y = [(T0, (534.5, 418, 1.82)), (T0+.80, (534.5, 420, 1.84), io), (max(T0+.95, tLA0+.42), (322, 456, 2.98), git), (tDOK-.10, (322, 455, 3.03), io), (tDOK+.45, (322, 453, 2.96), cik), (tIKI-.10, (322, 454, 3.02), io), (tIKI+.42, (512, 532, 4.9), git), (tAT+.05, (508, 529, 5.0), io), (tPL-.03, (462, 490, 5.3), io), (tPL+.20, (TAS[0], TAS[1]-3, 19.), git)]
    return sigdir(sal(yol(t, y), t, 2.2, 3))
def kuc_el(t):
    """küçük oğulun havadaki eli: taşı atıp tutar, geriye gerer, fırlatır (özgün yön: + denize doğru)"""
    g = t-tAT; hop = abs(math.sin((t-tIKI)*5.4))*float(1-sg(g, -.62, -.48)); return kf(g, [(-.60, .12), (-.14, -.62), (.05, .62), (.24, .95), (1.1, .40)])+.05*hop, hop
def kuc_duz(t): g = t-tAT; return dict(egil=-kf(g, [(-.5, 0.), (-.12, -.11), (.08, .13), (.8, .03)]), zip_=6*O.zarf(t, tAT-.05, .08, .02, .18))
@functools.lru_cache(1)
def birak():
    q = tAT+.05; return ogul(None, 'x_kisi_01', None, q, *KUC, ayna=True, sag=kuc_el(q)[0], ciz=False, **kuc_duz(q))((1481, 3037))[:2]
def tas_(F, k, x, y, r): sx, sy = ek_(k, x, y); rr = k[2]*S*r; [cv2.circle(F, (int((sx-o*rr)*16), int((sy-o*rr)*16)), int(rr*b*16), c, -1, cv2.LINE_AA, 4) for o, b, c in ((0, 1.4, (.08, .07, .07)), (.12, 1., (.66, .63, .64)), (.32, .42, (.95, .94, .95)))]
def sunak(t):
    k = kam_a(t); K = levha(AD).ciz(k); par = O.zarf(t, tDOK+.12, .16, .25, .7); kal = 1+.07*math.sin(t*2.2)+.24*par; F, E = K; duman(K, k, SX, 336, t, 90, 3, .75*float(1-sg(k[2], 3.3, 4.2))); ates(K, k, t, kal, par)
    aci = kf(t, [(T0, -.12), (tLA0+.3, .10), (tDOK-.30, .56), (tDOK+.10, .48), (tDOK+.9, .42), (tIKI+.3, .05)]); dk = kf(t, [(tDOK-.22, 0.), (tDOK+.16, 1.), (tDOK+.85, 1.), (tDOK+1.4, .10)]); q = dict(egil=.04+.04*math.sin(t*.9)-.05*float(sg(t, tDOK-.4, tDOK+.1)), bas_rot=.05*math.sin(t*.8), golge=.5)
    pr = duzen('l_laokoon_govde', t, *BABA, .28, True, egil=q['egil'], basad='l_laokoon_bas', enb=4.1)[6]; ex, ey = kol(K, k, pr, aci=aci, kase=dk)
    if dk > .3:                                        # sununun altın akışı ateşe iner
        e = min(1, (dk-.3)*2); P = np.array([ek_(k, ex+21+9*u, ey-13+(SY-ey+10)*u*u) for u in np.linspace(0, 1, 12)]); cizgi(F, P, 3.4*k[2]*S*e, (.06, .11, .20), 1.); cizgi(F, P, 2.2*k[2]*S*e, (.42, .74, .94), 1., E=E)
    baba(K, k, t, *BABA, **q); tk = t-tAT
    ogul(K, 'sH_ogul', k, t, *BUY, bas_ayna=True, egil=.02*math.sin(t*1.1), bas_rot=kf(t, [(tIKI+.2, -.04), (tIKI+.5, -.13), (tAT+.05, -.10), (tAT+.30, .13)])+.03*math.sin(t*1.3), sag=.10+.06*math.sin(t*1.7), sol=(10, 6), golge=.5)
    sag, hop = kuc_el(t); r2 = ogul(K, 'x_kisi_01', k, t, *KUC, ayna=True, bas_rot=kf(tk, [(-.4, .03), (.1, -.08)]), sag=sag, sol=(0, 24), golge=.5, **kuc_duz(t))
    if tk <= .05: x, y, _ = r2[3]((1481, 3037)); tas_(F, k, x-1, y-9-13*hop, 3.2)
    elif t < tPL+.02: u = (tk-.05)/(tPL-tAT-.05); (x0, y0), (x1, y1) = birak(), TAS; tas_(F, k, x0+(x1-x0)*u, y0+(y1-y0)*u-44*4*u*(1-u), 3.2*(1-.45*u))
    for i in range(3): halka2(F, k, *TAS, (t-tPL)*1.7-i*.14, 34)
    nokta_isik(F, k, SX, 405, 50+40*par, .10+.40*par, (.10, .42, 1.)); return bitis(K, kam_a, t, kf(t, [(T0, .5), (tDOK, -.45), (tIKI, .2)]), -.5, 1.+.4*par, lif=.34)
# ====================================================== H02: deniz (imza an)
YS = [dict(x=-1.55, d=3.9, renk='yesil', t=tBAS-.02, faz=0., ac=tKAN-.04, en=.200, yuk=1.93, ayna=False), dict(x=1.42, d=4.5, renk='mavi', t=tBAS+.34, faz=2.1, ac=tKIR+.02, en=.205, yuk=2.08, ayna=True)]
def kam_s(t):
    """(ufuk y, yakınlık, yatay kayma)"""
    a, b = el(t, 3., 8); s = O.sars(t, [(q['t'], 13.) for q in YS]+[(tIBI, 7.)]); y = kf(t, [(tSU, -520., io), (tCAR-.05, 380., io), (tCAR+.42, 640., io), (tKAR, 652.), (tKAR+.55, 620.), (tIKY, 610.), (tBAS, 640.), (tKAN, 770.), (tIBI, 800.), (tGEC, 830.), (tKIY, 1180.)]); z = kf(t, [(tSU, 1.9), (tCAR+.4, 1.), (tKAR-.05, 1.03), (tKAR+.55, 1.36), (tIKY, 1.40), (tBAS-.1, 1.06), (tKAN, 1.), (tGEC, 1.05), (tKIY, 1.3)]); return y+b+s[1], z, a+s[0]
def yuzer(t, i):
    """kabartının yeri ve gücü: (X, D, A, iz)"""
    s = i*.16; X = kf(t, [(tKAB+s, (-3.4, 4.1)[i]), (min(tKAB+1.15, tIKY+.05), (-2.9, 3.3)[i]), (tIKY+.1, (-2.4, 2.6)[i]), (YS[i]['t'], YS[i]['x'])]); D = kf(t, [(tKAB+s, 17.), (tKAB+.55, 15.5), (tIKY+.1, 8.2), (YS[i]['t'], YS[i]['d'])], lambda u: u); A_ = kf(t, [(tKAB+s-.05, 0.), (tKAB+s+.42, 1.05), (min(tKAB+.95, tIKY-.22), .80), (tIKY-.18, .10), (tIKY+.25, .42), (YS[i]['t']-.10, .34), (YS[i]['t']+.25, 0.)]); return X, D, A_, float(sg(t, tKAB+.45, tKAB+.8))*(1-float(sg(t, YS[i]['t'], YS[i]['t']+1.4)))
def olay(X, D, t):
    h = 0.; u = t-tPL
    if u < 2.2: h = h+N.halka(X, D, 0., 2.45, u, A=.085, hiz=.95, k=9.5)
    for i in (0, 1):
        x, d, a, iz = yuzer(t, i)
        if a > .003: h = h+N.kabarti(X, D, x, d, a*1.10, 1.05+.02*d, 1.2)
        if iz > .003: h = h+N.iz(X, D, x, d, .13*iz, .24, 10., .30)
        q = t-YS[i]['t']
        if 0 < q < 2.8: h = h+N.halka(X, D, YS[i]['x'], YS[i]['d'], q, A=.10, hiz=1.3, k=6., en=.8, som=.7)
    return h
def boy_(q, t, k):
    """yılanın boynu ve başı: ekran noktaları"""
    yh, zz, dx = k; sx, sy, pb = N.yer(q['x'], q['d'], yh, zz); sx += dx; u = O.vur(t, q['t'], .62, 0, .10); dal = math.sin(t*1.75+q['faz']); d2 = math.sin(t*1.75+q['faz']-1.0); en = q['en']*pb; yon = 1 if q['x'] < 0 else -1; egl = float(sg(t, tIBI-.12, tIBI+.50)); gec = float(np.clip((t-tGEC)/(tKIY-tGEC), 0, 1))**2.2
    h = q['yuk']*pb*u; hx = sx+yon*(.10+.46*egl)*pb*u+dal*16; hy = sy-h+egl*.42*pb-gec*3.0*pb+d2*7; kv = .34*pb*u*yon; P = [(hx, hy), (hx-yon*.02*pb, hy+.22*h+20), (sx-kv*1.15+d2*10, hy+.46*(sy-hy)), (sx-kv*.55, hy+.70*(sy-hy)), (sx+kv*.35, hy+.92*(sy-hy)), (sx+kv*.25, sy+.55*pb)]; return P, en, u, egl, gec, sx, sy, pb, dal, d2
def deniz_(t):
    k = yh, zz, dx = kam_s(t); dal = kf(t, [(tSU, .85), (tCAR-.04, .95), (tCAR+.30, -.10), (tCAR+.44, 0.), (tKAB, 0.), (tKAB+.9, .10), (tBAS, .22), (tIBI, .30)]); gz = kf(t, [(tBAS-.25, 4.6), (tKAN, 5.3), (tIBI+.3, 5.9), (tKIY, 6.4)]); K = N.deniz(yh, zz, t, olay, dal=dal, ada_x=560-dx/gz/zz, gokz=gz, bul=5.*float(sg(t, tBAS+.1, tIBI+.2))); kb = (960, 540, 1.)
    for i in (1, 0):                                  # kabartının sırtı: ak köpük çizgisi, altı siyah (telefonda da okunsun)
        X, D, a, _ = yuzer(t, i)
        if a > .04:
            r = 1.05+.02*D; xs = np.linspace(-1.45*r, 1.45*r, 60); h0 = N.kabarti(X+xs, D, X, D, a*1.10, r, 1.2); w0 = np.clip(h0/h0.max(), 0, 1)**1.3*(2.5+8.*min(1, a))*S
            for j, (kat, en, al) in enumerate(((1., 1., .95), (.80, .60, .80), (.61, .42, .62), (.43, .30, .45))): h = h0*kat*(1+.055*np.sin(xs*6.3/r+t*7+j*2+i)+.035*np.sin(xs*15/r-t*9+j)); P = np.array([(lambda q: (q[0]+dx, q[1]))(N.yer(X+x_, D, yh, zz, y=float(h_))) for x_, h_ in zip(xs, h)])*S; w = w0*en*(1. if j == 0 else np.clip(.6+1.6*np.sin(xs*(5+3*j)/r+j*2.3+i), .05, 1)); cizgi(K[0], P+(0, float(w.max())*.8), w*.85, (.10, .085, .09), .8*al); cizgi(K[0], P, w, (.96, .95, .97), al)
    for i in (1, 0):                                  # yüzen sırtlar: suyun üstünde art arda üç kubbe, uzaktaki küçük
        X, D, a, _ = yuzer(t, i); v = float(sg(t, tIKY-.02, tIKY+.32))*(1-float(sg(t, YS[i]['t']-.18, YS[i]['t']+.06)))
        for kk in (2, 1, 0):
            sx, sy, pb = N.yer(X+(.30+.10*kk)*math.sin(kk*1.7-t*4.2+i), D+.5+1.35*kk, yh, zz); h = v*(.62+.38*math.sin(t*6.2-kk*1.5+i))*(.62-.08*kk)*pb
            if h > 6: th = np.linspace(-.30, math.pi+.30, 22); w = (.58-.06*kk)*pb; P = np.stack([sx+dx-w*np.cos(th), sy-h*np.sin(th)], 1); V.yilan(K, P, kb, t, (.172-.02*kk)*pb, bat=P[:, 1]-sy, renk=YS[i]['renk'], bas_=False, ibik=0., golge=.15, prof=lambda u: np.ones_like(u), kuyruk=.99)
    for i in (1, 0):
        q = YS[i]
        if t < q['t']-.02: continue
        P, en, u, egl, gec, sx, sy, pb, dal_, d2 = boy_(q, t, k); ac = 0. if t < q['ac']-.2 else max(0., O.vur(t, q['ac'], .34, .10, .16)); ag = kf(t, [(q['ac']-.05, .08), (q['ac']+.25, .62), (tIBI, .30), (tIBI+.32, 1.), (tGEC, .85)]); dl = float(sg(t, q['ac']+.30, q['ac']+.50))*(.75+.25*math.sin(t*9+i)); bz = 1+.34*egl+1.5*gec
        V.boyun(K, P, kb, t, en, su_y=sy+6, renk=q['renk'], roll=-1.5, kuyruk=.99); V.bas_on(K, P[0][0], P[0][1]-en*.35, kb, en*1.02*bz, .05*dal_*(1 if i == 0 else -1)+(.07-.16*egl)*(1 if i == 0 else -1), ag, dl, t=t+i*1.7, ac=ac, don=.5*d2, ayna=q['ayna'], golge=.25, ton=None if i == 0 else (1.18, .93, .88)); N.sicrat(K, sx, sy+10, en*1.9, (t-q['t']+.02)/.95, tohum=i*7+3, n=30, yuk=1.6)
    isikla(K, t, kf(t, [(tSU, .3), (tKAB, .1), (tBAS, -.4), (tIBI, .2)]), -.6, guc=.95, altin=1.0, cam=.6); return parla(K[0], .86, 14, .28)
def karin(F, t):
    """yılanların karnı üstümüzden geçer, denizden kıyıya perde olur"""
    c = kf(t, [(tGEC, -1080.), (tKIY, 540.), (tKIY+.42, 2160.)], lambda u: u)
    if not -700 < c < 1780: return F
    G = F.copy(); K = (G, None)
    for i, (d, en, renk, hz) in enumerate(((-325, 345, 'yesil', 1500.), (325, 352, 'mavi', -1100.))):
        q = (t-tGEC)*hz; P = np.array([(-1700+q*.5+j*620, c+d+40*math.sin(j*.9+i*2+t*.8)) for j in range(8)] if hz > 0 else [(3300+q*.5-j*620, c+d+40*math.sin(j*.9+i*2+t*.8)) for j in range(8)], np.float64); V.yilan(K, P, (960, 540, 1.), t, en, renk=renk, bas_=False, ibik=0., golge=.5, roll=np.full(8, -.85), prof=lambda v: np.ones_like(v), sirt=1, kuyruk=.99)
    G = hareket(G, 26, 95, 1., .55); y = yy[:, :1]/S; m = sg(y, c-715, c-625)*(1-sg(y, c+632, c+722)); return F+(G-F)*m[..., None].astype(f32)      # yalnız geçen gövdeler bulanık
# ====================================================== H03: kıyı, halkalar
EL = (497, 536)                                       # iki kardeşin tutuşan elleri
def kam_k(t):
    y = [(tKIY-.05, (520, 560, 4.3)), (tCOC-.02, (512, 558, 4.6), io), (tDOL, (496, 546, 5.7), git), (tLAO-.10, (496, 545, 6.0), io), (tLAO+.26, (276, 474, 3.48), git), (tKOS+.02, (276, 474, 3.52), io), (tKOS+.45, (488, 540, 4.3), git), (tDO2, (484, 541, 5.0), io), (tDO2+.60, (EL[0], EL[1], 9.3), git), (tHER, (EL[0], EL[1], 10.8), io)]
    return sigdir(sal(yol(t, y), t, 2.6, 21, [(tKOS+.44, 9.), (tDO2+.1, 7.)]))
YOL0 = np.vstack([[(372, 470), (398, 506), (410, 562), (402, 620), (426, 650)], V.sarma((464, 640), (463, 548), r=33, tur=2., faz=math.pi-.15, egim=.61, r2=28, n=90)[0], [(428, 538), (416, 536), (405, 544)]]); DER0 = np.r_[np.full(5, .3), V.sarma((464, 640), (463, 548), r=33, tur=2., faz=math.pi-.15, egim=.61, r2=28, n=90)[1], np.full(3, .3)]
YOL1 = np.vstack([[(424, 474), (474, 500), (556, 516), (600, 560), (602, 618), (574, 644)], V.sarma((535, 638), (534, 474), r=39, tur=-2., faz=.15, egim=.61, r2=31, n=90)[0], [(570, 462), (582, 457), (594, 464)]]); DER1 = np.r_[-.4, -.4, -.4, .2, .3, .3, V.sarma((535, 638), (534, 474), r=39, tur=-2., faz=.15, egim=.61, r2=31, n=90)[1], np.full(3, .3)]
KBAS = (452, 497)                                     # küçük oğlun başının ortası
SAP = (232, 456)                                      # şapkanın durduğu yer: sunağın üstü
def kiyi(t):
    k = kam_k(t); K = levha(AD).ciz(k); F, E = K; ates(K, k, t, .95); sik = float(sg(t, tDOL, tSUS+1.2)); tit = .6*math.sin(t*21)*float(sg(t, tDOL, tDOL+.4)); Q = []
    for i, (YOL, D, en) in enumerate(((YOL0, DER0, 7.6), (YOL1, DER1, 8.8))):
        n = V.yol_boyu(YOL); u = io((t-(tKIY-.60+.12*i))/(tDOL+.62-tKIY+.60)); h = 60+(n-60)*u; L = 470; P, dd = V.yol_uzerinde(YOL, h, L, D); q = np.linspace(h, h-L, len(P)); Q.append((P, dict(derin=dd, bat=np.interp(q, [0, 16], [16., -40.]), renk=('yesil', 'mavi')[i], ibik=0., agiz=.30+.12*math.sin(t*3+i), dil=.6, tohum=i, golge=.45), en*(1-.04*sik)))
    g = kis((t-tKOS)/.52); hzr = O.zarf(t, tLAO+.10, .12, .10, .16); bx = BABA[0]+(368-BABA[0])*float(cik(g))-11*hzr; ad_ = math.sin(g*math.pi*3.2); varis = float(sg(t, tKOS+.42, tONA+.10)); kos = float(sg(t, tKOS-.02, tKOS+.10))*(1-varis); pr = None
    if t > tLAO-.12: pr = baba(K, k, t, bx, BABA[1]-2*varis, egil=.02+.17*kos-.10*hzr+.05*varis, rot=.05*kos, zip_=11*abs(ad_)*kos, etek=1.2*kos*(1+.3*math.sin(t*22)), golge=.5, kel=t > tKOS+.04, bas_rot=.08*varis)[3]
    for P, kw, en in Q: V.yilan(K, P, k, t, en, hangi='arka', ton=(.60, .60, .66), **kw)
    e2 = (EL[0]+tit, EL[1]+1.5*math.sin(t*6)*(1-sik)); ogul(K, 'sH_ogul', k, t, BUY[0]+tit, BUY[1], BUY[2], bas_ayna=True, egil=-.04+.02*math.sin(t*9)*sik, bas_rot=.05*math.sin(t*3), elh=(e2[0]+3, e2[1]-1), sag=-.12+.10*math.sin(t*7), golge=.45); kucuk = lambda **e: ogul(K, 'x_kisi_01', k, t, KUC[0]+tit, KUC[1], KUC[2], ayna=True, egil=.05+.02*math.sin(t*9+1)*sik, bas_rot=-.06+.05*math.sin(t*3+1), elh=(e2[0]-3, e2[1]+1), sag=.10+.10*math.sin(t*7.7+1), **e); kucuk(golge=.45)
    if pr is not None: kol(K, k, pr, aci=kf(t, [(tLAO, .05), (tLAO+.2, .45), (tKOS+.2, .25)]), hedef=(EL[0]-1, EL[1]-3), w=float(sg(t, tKOS+.22, tKOS+.56)), golge=.5)
    if pr is not None:                                # babanın yeni küçüğün yüzünü örtmesin: figürün yalnız başı yeniden, yenin önüne
        cx, cy = (KBAS[0]+tit-k[0])*k[2]*S+W/2, (KBAS[1]-k[1])*k[2]*S+H/2; q = np.sqrt(((xx-cx)/(17*k[2]*S))**2+((yy-cy)/(20*k[2]*S))**2); kucuk(golge=0., maske=np.clip((1-q)*17*k[2]*S*.5+.5, 0, 1).astype(f32))
    for P, kw, en in Q: V.yilan(K, P, k, t, en, hangi='on', **kw)
    if t > tLAO-.02: u = kis((t-tLAO)/.30); v = kis((t-tLAO-.30)/.24); koy(K, 'sH_kap', 178+4*u+9*v, 434+(SY-1-434)*u*u-9*math.sin(math.pi*v), k, sc=.72, rot=2.0*u-.10*math.sin(v*9)*(1-v), golge=.4)      # kâse düşer
    if t > tKOS+.04: u = kis((t-tKOS-.04)/.62); koy(K, 'sH_sapka', 118+(SAP[0]-118)*u, 404+(SAP[1]-404)*u-4*70*u*(1-u), k, sc=.30, rot=-6.28*u-.10, ayna=True, golge=.35)      # şapka sunağa konar
    sarga(K, k, t); F = bitis(K, kam_k, t, kf(t, [(tKIY, .4), (tLAO, -.5), (tSUS, 0.)]), -.5, .95, lif=.30); F *= 1-.95*float(sg(t, tHER-.42, tHER-.02)); return karin(F, t)
def sarga(K, k, t):
    """son halkalar: iri gövdeler kareyi köşelerden örer, ellerin çevresindeki aralık kapanır"""
    X, Y = EL; L = [((-150, 56), (0, 37), (150, 50), 18., 'yesil', tONA-.06, 1, (0, 1)), ((150, -62), (0, -40), (-150, -50), 18., 'mavi', tONA+.22, -1, (0, -1)), ((-104, -96), (-70, 0), (-100, 96), 18., 'mavi', tDO2+.10, 1, (-1, 0)), ((112, 96), (76, 2), (102, -96), 18., 'yesil', tDO2+.42, -1, (1, 0)), ((-160, 26), (0, 1), (160, -22), 27., 'yesil', tSUS+.95, -1, (0, 1))]
    for i, (a, b, c, en, renk, t0, s, (nx, ny)) in enumerate(L):
        u = float(cik((t-t0)/(1.0 if i < 4 else 1.15)))
        if u <= 0: continue
        of = (1-u)*(84 if i < 4 else 74); kay = (t-t0)*(26 if i < 4 else 34); a, b, c = (np.array(p, np.float64)+(X+nx*of, Y+ny*of) for p in (a, b, c)); d0, d1 = a-b, c-b; P = np.vstack([a+d0*(1.6+kay/160), a+d0*.7, a, (a+b)/2+(0, -4*s), b, (b+c)/2+(0, 4*s), c, c+d1*.7, c+d1*1.6]); V.yilan(K, P, k, t, en*(1+.02*math.sin(t*5+i)), renk=renk, bas_=False, ibik=0., golge=.6, prof=lambda v: np.ones_like(v), sirt=s, kuyruk=.99, tohum=i)
# ====================================================== H04: kaçış ve fısıltı
#   ad, başın yeri, ölçek, özgün bakış sağa mı, nereye kaçar, gecikme
KAC = [('l_kisi_13', 742, 516, .27, None, 'kapi', .04), ('l_kisi_17', 690, 510, .28, False, 'sag', .10), ('l_kisi_12', 802, 520, .28, True, 'sag', .02), ('x_kisi_03', 862, 532, .36, False, 'sag', .07), ('l_kisi_20', 640, 540, .31, False, 'sag', .13), ('l_kisi_18', 925, 542, .30, True, 'sag', .00), ('l_kisi_21', 742, 580, .37, False, 'on', .05), ('l_kisi_15', 856, 596, .39, True, 'sag', .11)]
#   ad, başın yeri, ölçek, ağız, kulak, aynalı mı; hepsi sola bakar, iplik sağdan sola gider
ZIN = [('l_kisi_21', 802, 990, .34, (3160, 3138), (3252, 3100), False), ('l_kisi_20', 733, 988, .36, (2972, 3136), (3064, 3112), False), ('x_kisi_03', 669, 990, .47, (2179, 2893), (2250, 2888), False), ('l_kisi_23', 622, 988, .38, (3437, 3082), (3503, 3090), False), ('l_kisi_17', 551, 990, .37, (2459, 3056), (2522, 3042), False), ('l_kisi_18', 486, 990, .37, (2742, 3118), (2722, 3048), True)]
ZA = [tFIS+.10, tBSL-.02, tMIZ-.30, tATM-.10, tATM+.46, tDED+.06]
for _i in range(1, 6): ZA[_i] = max(ZA[_i], ZA[_i-1]+.42)
ZA[5] = min(ZA[5], tATIS-.30); KS, KE0 = (466, 986, 7.8), (232, 428, 5.0); MH = (238, 440)
def puruz(t, L):                                       # anahtarların içinden duraksamadan geçen yol
    T = np.array([q[0] for q in L]); P = np.array([q[1] for q in L], np.float64); t = kis(t, T[0], T[-1]); i = int(np.clip(np.searchsorted(T, t)-1, 0, len(T)-2)); d = np.gradient(P, T, axis=0); d[0] = d[-1] = 0; h = T[i+1]-T[i]; u = (t-T[i])/h; return tuple((1+2*u)*(1-u)**2*P[i]+u*(1-u)**2*h*d[i]+u*u*(3-2*u)*P[i+1]+u*u*(u-1)*h*d[i+1])
def kam_f(t):
    if t >= tATIS: u = float(git((t-tATIS)/(tSAP-tATIS), 1.8)); x, y = bezier(u, KS[:2], (330, 640), KE0[:2]); q = x, y, KS[2]*(KE0[2]/KS[2])**u
    elif t >= tFIS+.06: q = puruz(t, [(tFIS+.06, (768, 988, 8.0)), (ZA[1]+.15, (706, 987, 8.2)), (ZA[2]+.12, (650, 986, 8.4)), (ZA[3]+.15, (592, 986, 8.4)), (ZA[4]+.2, (522, 986, 8.3)), (max(ZA[5]+.12, ZA[4]+.34), (478, 986, 8.0)), (tATIS+.001, KS)])
    else: q = yol(t, [(tHER-.05, (800, 598, 3.62)), (tKAC, (800, 596, 3.72), io), (tKAC+.50, (792, 604, 3.55), cik), (tSON-.02, (790, 606, 3.5), io), (tFIS+.06, (768, 988, 8.0), git)])
    return sigdir(sal(q, t, 2.6, 33, [(tKAC+.05, 9.)]))
def kosan(K, k, t):
    for ad, hx, hy, sc, sag, mod, d in sorted(KAC, key=lambda q: q[2]):
        u = max(0., t-tKAC-d); ur = O.zarf(t, tHER+.05+d, .12, tKAC-tHER-.12, .10); e = min(1., u*7); ad_ = math.sin(u*17+d*40); dn = kis((t-tKAC-d+.05)/.13); sx = max(.32, abs(1-2*dn)**.6) if 0 < dn < 1 and sag is not None else 1.; sola = dn < .5; ay = False if sag is None else (sag if sola else not sag); hiz = u*u*2.0 if u < .25 else .125+(u-.25)*1.0
        if mod == 'kapi': v = kis(hiz/.80); X, Y, s = hx+(706-hx)*v, hy+(488-hy)*v, sc*(1-.62*v); eg = .02
        elif mod == 'on': X, Y, s = hx+470*hiz, hy+150*hiz, sc*(1+.9*hiz); eg = .16*e
        else: X, Y, s = hx+720*hiz, hy, sc; eg = .19*e
        if X-k[0] > 960/k[2]+130: continue
        fig(K, ad, k, t, hx=X, hy=Y, sc=s, ayna=ay, sx=sx, egil=(eg if not sola else 0)+.09*ur, rot=.05*ad_*e, zip_=13*abs(ad_)*e*s/.3, bas_rot=.06*ur, golge=.5, bul=2.2*min(1, u*4))
def kacis(t):
    k = kam_f(t); K = levha(AD).ciz(k); F, E = K; ates(K, k, t, 0.); lif = .34
    if t < tFIS: 
        kosan(K, k, t); [O.toz(F, k, x, 742, t, tKAC+.10+.06*i, en=110, yuk=40, n=9, sure=1.1, guc=.40, renk=(.60, .70, .66), tohum=i, yon=60) for i, x in enumerate((640, 730, 820, 910, 990))]
    yk = float(sg(k[2], 4.6, 6.6))
    if yk > 0: F[:] = odak(F, 0, 0, -.6, 7., yk); F *= 1-.42*yk
    M_ = None
    if t > tFIS-.18: M_ = zincir(K, k, t)
    if t > tATIS: koy(K, 'sH_kap', 191, SY-1, k, sc=.86, rot=1.9, golge=.4); koy(K, 'sH_sapka', *SAP, k, sc=.30, rot=-.10, ayna=True, golge=.5)
    F = bitis(K, kam_f, t, kf(t, [(tHER, .5), (tFIS, .2), (tDED, -.4)]), -.5, 1., lif=lif); F *= .05+.95*float(sg(t, tHER-.02, tHER+.20))
    if M_ is not None: mizrak_((F, np.zeros_like(F)), *M_)      # uçan mızrak keskin kalır
    return F
def zincir(K, k, t):
    """kulaktan kulağa: iğne ağızdan çıkar, komşunun kulağına girer. Döner: uçan mızrağın ekran yeri ya da None"""
    Y = {}; gel = float(cik((t-tFIS+.18)/.5)); F, E = K
    for i in range(len(ZIN)-1, -1, -1):
        ad, hx, hy, sc, ag, ku, ay = ZIN[i]; ad = 'sH_fis_'+ad if var('sH_fis_'+ad) else ad      # dikişi temizlenmiş kopya (s_H_fis_yap.py)
        if abs(hx-k[0]) > 960/k[2]+60: continue
        soy = O.zarf(t, ZA[i]-.26, .22, .26, .35); din = O.zarf(t, ZA[i-1]+.30, .10, .30, .3) if i else 0.; hay = math.sin((t-tATM)*12.5)*O.zarf(t, tATM-.02+.03*i, .08, .60, .3)*.07; r = fig(K, ad, k, t, hx=hx+(1-gel)*(30+8*i), hy=hy, sc=sc, ayna=ay, egil=-.055*soy, bas_rot=(-.09*soy+.11*din+hay)*(-1 if ay else 1), golge=.55, enb=4.2, gbul=2.6*float(sg(k[2], 6., 7.8))); Y[i] = nokta(ad+'_bas', ag, r[0], r[1], r[2], sc, ay), nokta(ad+'_bas', ku, r[0], r[1], r[2], sc, ay)
    bz = 7.5+5*float(sg(t, tMIZ-.2, tMIZ+.3))         # iğnenin boyu (dünya birimi)
    for i in range(5):
        u = (t-ZA[i])/.34
        if u <= 0 or i not in Y or i+1 not in Y: continue
        m, q = Y[i][0], Y[i+1][1]; sk = 9*(1-.45*kis((t-ZA[i]-.4)/1.2)); C = egri(np.array([m, ((m[0]*.55+q[0]*.45), max(m[1], q[1])+sk), q]), 80); L = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]/1.; n = max(3, int(np.searchsorted(L, L[-1]*kis(float(io(u)), 0, 1)))); pts = [ek2(k, *p) for p in C[:n]]
        iplik(K, pts[::max(1, len(pts)//14)]+[pts[-1]], 0., 1., 5.6, t, uc_isik=0.)
        if u < 1.12: d = C[min(n, len(C)-1)]-C[max(0, n-6)]; mizrak_(K, *pts[-1], math.atan2(d[1], d[0]), bz*k[2], float(1-sg(u, 1., 1.12)))
        elif t < ZA[i+1]+.05: v = kis((t-ZA[i]-.38)/max(.1, ZA[i+1]-ZA[i]-.38)); p, r = Y[i+1][1], Y[i+1][0]; x, y = ek2(k, p[0]+(r[0]-p[0])*v, p[1]+(r[1]-p[1])*v); isik_noktasi(F, x, y, 30, .20*math.sin(math.pi*v)+.05)
    if t < ZA[5] or 5 not in Y: return None if t < tATIS else ucan(t, k, (456, 990))
    m = Y[5][0]; w = float(cik((t-ZA[5])/.45)); titr = .5*math.sin(t*46)*w; tip = (m[0]-3-26*w, m[1]+1-3*w+titr)
    if t < tATIS: ge = 4*float(sg(t, tATIS-.16, tATIS)); tip = (tip[0]+ge, tip[1]); iplik(K, [ek2(k, *m), ek2(k, (m[0]+tip[0])/2+4, m[1]+3), ek2(k, tip[0]+8, tip[1])], 0., 1., 5.6, t, uc_isik=0.); mizrak_(K, *ek2(k, *tip), math.pi+.10, (bz+5*w)*k[2], 1.); return None
    return ucan(t, k, tip)
def ucan(t, k, bas):
    """ekranda uçar: zemin akarken mızrak karede kalır, önce sola yukarı, sonra tepeden sunağa iner"""
    u = kis((t-tATIS)/(tSAP-tATIS)); e = float(git(u, 1.6)); a = ek2(KS, *bas); b = ek2(KE0, *MH); x, y = bezier(e, a, (720, 430), (1190, 250), b); return x, y, kf(u, [(0, math.pi+.10), (.45, math.pi+.75), (1, math.atan2(71, -93))]), 13.5*KS[2]*(50*KE0[2]/(13.5*KS[2]))**e*(1+1.1*math.sin(math.pi*e)), 1., 0
def mizrak_(K, x, y, yon, boy, a=1., isik=1.):
    """küçük altın mızrak, ucu (x,y)'de (1080p px), boy: ucun uzunluğu px"""
    if a <= .01: return
    F, E = K; c, s = math.cos(yon), math.sin(yon); q = lambda b, u: ((x+(b*c-u*s)*boy)*S, (y+(b*s+u*c)*boy)*S); sap = np.array([q(-.20, 0), q(-.7, 0), q(-1.45, 0)]); kn = min(boy, 260)
    for g, rk in ((.100, (.05, .07, .10)), (.062, ALTIN if isik else (.22, .50, .74)), (.018, (.75, .94, 1.) if isik else (.50, .80, .94))): cizgi(F, sap, g*kn*S, rk, a, E=E if g == .062 and isik else None)
    U = egri(np.array([q(0, 0), q(-.15, .085), q(-.30, .012), q(-.30, -.012), q(-.15, -.085), q(0, 0)]), 40); V.Y.poly(F, None, U, (.05, .07, .10), a, max(1., .022*kn*S)); V.Y.poly(F, None, U, (.46, .80, .97) if isik else (.24, .54, .78), a); V.Y.poly(F, None, np.array([q(-.02, 0), q(-.15, .02), q(-.28, 0), q(-.15, -.055)]), (.80, .96, 1.) if isik else (.56, .84, .96), a)
    if isik: isik_noktasi(F, x-.12*boy*c, y-.12*boy*s, 16, .5*a)
# ====================================================== H05: boş sunak, kaçan gözler, donma
#   ad, başın yeri, ölçek, sıra; hepsi önce sola (şapkaya) bakar
SON = [('l_kisi_08', 318, 412, .33, 0), ('l_kisi_17', 388, 409, .275, 2), ('l_kisi_07', 456, 407, .34, 4), ('GENC', 523, 403, .245, 6), ('l_kisi_21', 335, 460, .29, 1), ('l_kisi_20', 430, 462, .30, 3), ('l_kisi_18', 494, 468, .29, 5), ('l_kisi_11', 583, 476, .39, 7)]
tYAN, tDUS = tHAK+.06, tHAK+.46; tSN = min(tDEM+.34, tDON-.30); TK = dict(l_kisi_08=min(tDEM-.02, tSN-.30), l_kisi_17=min(tDEM+.06, tSN-.22), l_kisi_18=min(tDEM+.14, tSN-.15), l_kisi_07=min(tDEM+.22, tSN-.08), l_kisi_11=tSN)
def kam_e(t):
    y = [(tSAP, KE0), (tADA, (234, 430, 5.2), io), (max(tADA+.1, tKIM-.34), (242, 430, 5.4), io), (tKIM+.40, (371, 437, 4.72), git), (tHAK, (373, 437, 4.82), io), (T1+.6, (377, 437, 4.96), io)]
    return sigdir(sal(yol(t, y), t, 2.0, 41, [(tSAP, 13.)]))
def gel_(t, i): u = float(cik((t-(tOLM+.26+.05*i))/.80)); return 205*(1-u), 5*abs(math.sin(t*11+i*1.3))*(1-u)
GEN = dict(sc=.245, basad='l_sinon_bas', enb=4.1); ARKA = (.90, .88, .88)      # arka sıra bir ton geride
def genc(K, k, t, don, hx, hy, sc, i):
    dx, zp = gel_(t, i); kirp = max(0., 1-abs(don-.55)/.09) if don is not None else O.kirpma(t, 3, 2.9, .15, [(tDON-.7, tDON+.3)]); bk = (0., .04) if don is not None else tuple(kf(t, [(tCIK, (-.95, .40)), (tHAK, (-.85, .30)), (tDEM+.1, (-.55, .80)), (tDON-.12, (-.55, .80)), (tDON+.10, (-.7, .55))]))
    fig(K, 'l_sinon_govde', k, t, hx=hx+dx, hy=hy, zip_=zp, bas_rot=.02, golge=.45, ton=ARKA, goz_=lambda K_, a, b, s_, r: portre.bas(K_, 'sinon', a, b, k, s_, r, bk, kirp, ton=ARKA), **GEN)
def el20(K, k, t, hx, hy, sc, zp, egil, ist, eg):
    """konuşacak olanın eli: kalkar, sonra kendi yeninin arkasına çekilir (gövdeden önce çizilir)"""
    mil = hp('sH_el').mil; yr = duzen('sH_kisi_20', t, hx=hx, hy=hy, sc=sc, zip_=zp, egil=egil, basad='l_kisi_20_bas', th=O.hash_('l_kisi_20'))[6]; x, y, r = yr(mil); koy(K, hp('sH_el', 4.1), x+(-9*ist+58*eg)*sc, y+(-38*ist+92*eg)*sc, k, sc=sc*1.04, rot=r-.10*ist+.55*eg, golge=.35)
def bos(t, don=None):
    k = kam_e(t); K = levha(AD).ciz(k); F, E = K; koy(K, 'y_sunak_bos', None, None, k); sn = 1-float(sg(t, tOLM-.05, tOLM+.5))
    for i in range(3): halka2(F, k, 392, 440, (t-tONL)*.40-i*.28, 46)
    nokta_isik(F, k, 176, 454, 12, .34*sn*(.8+.2*math.sin(t*17)), (.06, .22, .95)); duman(K, k, 172, 452, t, 104, 1, .95*float(1-sg(t, tOLM+.5, tKIM+.3)), 9., kop=float(sg(t, tOLM+.05, tKIM)), kal=1.5); koy(K, 'sH_kap', 191, SY-1, k, sc=.86, rot=1.9, golge=.4)
    v = t-tSAP; w = .17*math.exp(-2.6*max(0., v))*math.cos(v*15.) if v > 0 else 0.; koy(K, 'sH_sapka', *SAP, k, sc=.30, rot=-.10-w, ayna=True, golge=.5)
    toz_ = float(sg(t, tADA, tADA+.45))               # altın mızrak titrer, toz olur
    if toz_ < 1: sx, sy = ek2(k, *MH); mizrak_(K, sx, sy, math.atan2(71, -93)+.12*math.exp(-4.2*max(0., v))*math.sin(v*52), 50*k[2], 1-toz_, 0)
    altin_toz(F, k, t)
    for ad, hx, hy, sc, i in SON:
        if t < tOLM+.20: break
        if ad == 'GENC': genc(K, k, t, don, hx, hy, sc, i); continue
        dx, zp = gel_(t, i); q = {}; m = ad in ('l_kisi_18', 'l_kisi_11')
        if ad == 'l_kisi_20': ist = O.vur(t, tCIK, .30, .16, .10)*(1-O.vur(t, tDUS, .42, .0, .06)); eg = float(sg(t, tDUS, tDUS+.42)); q = dict(egil=-.045*ist, bas_rot=.10*ist-.155*eg); el20(K, k, t, hx+dx, hy, sc, zp, q['egil'], ist, eg)
        elif ad == 'l_kisi_21': u = kis((t-tYAN)/.20); q = dict(egil=-.045*float(sg(t, tYAN, tYAN+.35)), bas_ayna=u > .5, bas_sx=max(.36, abs(1-2*u)**.6), bas_rot=.04*float(sg(t, tYAN, tYAN+.3))+.12*float(sg(t, tSN, tSN+.28)))
        elif ad in ('l_kisi_17', 'l_kisi_08', 'l_kisi_11', 'l_kisi_07'): q = dict(bas_rot=(1 if m else -1)*.16*O.vur(t, TK[ad], .30, .14, .06))
        else: u = kis((t-TK[ad])/.20); q = dict(bas_ayna=u > .5, bas_sx=max(.36, abs(1-2*u)**.6), bas_rot=(-.09 if m else .09)*float(sg(t, TK[ad]+.1, TK[ad]+.4)))
        fig(K, 'sH_kisi_20' if ad == 'l_kisi_20' else ad, k, t, hx=hx+dx, hy=hy, sc=sc, ayna=m, zip_=zp, golge=.45, basad=ad+'_bas', th=O.hash_(ad), gbul=1.5 if ad == 'l_kisi_17' else 0., ton=ARKA if hy < 430 else None, **q)
    return bitis(K, kam_e, t, kf(t, [(tONL, -.4), (tKIM, 0.), (T1, .35)]), -.5, .85, altin=.85, lif=.42)
@functools.lru_cache(1)
def tozlar(): return np.random.default_rng(77).random((70, 6))
def altin_toz(F, k, t):
    """mızrak uçtan köke doğru dağılır; toz hafifçe savrulup söner"""
    if not tADA-.02 < t < tADA+1.5: return
    c, s = math.cos(math.atan2(71, -93)), math.sin(math.atan2(71, -93))
    for a, b, d, e, f, g in tozlar():
        u = (t-tADA-.38*a)/(.45+.65*b)
        if 0 < u < 1: x = MH[0]-c*72*a+16*u*(e-.2)+5*math.sin(u*5+f*6); y = MH[1]-s*72*a-13*u*(f-.25)+16*u*u*g; sx, sy = ek2(k, x, y); isik_noktasi(F, sx, sy, 2.2+3.2*d, .95*(1-u)**1.3)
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
    elif t < tKIY: F = deniz_(t); F = O.ortu(F, (1-float(sg(t, tSU-.02, tSU+.16)))*.55, (.86, .82, .84)); F = karin(F, t)
    elif t < tHER: F = kiyi(t)
    elif t < tSAP: F = kacis(t)
    else: F = bos(t, don)
    return bitir(F, int(t*30), ken=1.)
def _don():                                           # donmuş karede genç adamın yüz ortası ve yüz eni (1080p px)
    _, hx, hy, sc, i = next(q for q in SON if q[0] == 'GENC'); dx, zp = gel_(tDON, i); yr = duzen('l_sinon_govde', tDON, hx=hx+dx, hy=hy, zip_=zp, **GEN)[6]; X, Y, r = yr((1256, 2008)); x, y = nokta('l_sinon_bas', (1212, 1949), X, Y, r+.02, sc); k = kam_e(tDON); sx, sy = ek2(k, x, y); return round(sx), round(sy), round(90*sc*k[2])
def __getattr__(ad):                                  # DON_YUZ ilk istendiğinde hesaplanır (parça yükler)
    if ad == 'DON_YUZ': return _don()
    raise AttributeError(ad)
