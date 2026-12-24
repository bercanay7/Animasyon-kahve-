"""H: yılanlar ve üçüncü donma (ikinci tur).
OYUN (kim ne istiyor, ne yapıyor, ne tepki alıyor)
 H01 Laokoon sunuyu ateşe döker, alev kabarır; çelenkli boğa sunağın yanında bekler. Büyük oğul altın topunu atıp tutar, küçüğü sıkılmıştır: taşını denize fırlatır. Göz taşın ardından kıyının üstünden denize süzülür.
 H02 Deniz gerçekten çarşaf gibidir. Adanın önünde çizgiler şişer, suyun altından iki uzun gölge gelir; boyunlar enseden kıvrılarak dikilir: biri yandan, öteki bize döner (İMZA AN). Gövdeleri üstümüzden geçer.
 H03 Top düşer, yuvarlanır; çocukların başı babaya döner, ağızları açılır, elleri halkayı iter. Laokoon şapkasız koşar, halka göğsünden geçer, iki eliyle açmaya çalışır, bağırır. Sonra kenetlenen eller, kapanan pullar. Isırık, kan yok.
 H04 Kalabalık peş peşe kaçar; boşalan yerde yalnız çocukların topu yuvarlanıp durur. Fısıltı: altın iplik kulaktan kulağa, ucundaki iğne mızrak olur, sunağa fırlar.
 H05 Mızrak sunaktaki sahipsiz şapkaya saplanır, toz olur. Biri elini kaldırır, ağzını aralar; yanındaki ona döner; şapka sunaktan kayar.
     DONMA 3 ("ya haklıysa," ile "demedi." arasında): el havada, ağız aralık, şapka düşerken asılı; bir tek önde duran genç adam bize bakar, bir kez göz kırpar. "demedi": şapka yere iner, ağız kapanır, el iner."""
from motor import *
import motor as M, oyun as O, portre
from zaman import A, Z
import s_H_yilan as V, s_H_deniz as N, s_H_baba as BB, s_H_kol as KL
B = Z.get('SAHNE') or {}; T0 = B.get('H', A('H01')-.58); T1 = B.get('I', A('H05$')+.42)
# ---------- anlar (sıra korunur)
tLA0 = A('H01@Laokon'); tDOK = A('H01@kurban'); tIKI = A('H01@İki'); tAT = A('H01@yanındaydı')+.10; tPL = min(A('H01$')-.02, tAT+.62); tSU = tPL+.20                      # taş suya değer; göz suya iner
tCAR = A('H02@çarşaf'); tKAR = A('H02@karşı'); tKAB = A('H02@su'); tIKY = A('H02@İki'); tBAS = A('H02@başlarında'); tKAN = A('H02@kan'); tKIR = A('H02@kırmızısı'); tIBI = A('H02@ibikler'); tGEC = min(A('H02$')+.55, A('H03')-.62); tKIY = A('H03')-.12
tCOC = A('H03@çocuklara'); tDOL = A('H03@dolandılar'); tLAO = A('H03@Laokon')-.06; tKOS = A('H03@koştu'); tONA = A('H03@ona'); tDO2 = A('H03@dolandılar#2'); tSUS = A('H03$')
tHER = A('H04')-.10; tKAC = A('H04@kaçıştı'); tSON = A('H04@Sonra'); tFIS = A('H04@fısıldaşmaya'); tBSL = A('H04@başladılar'); tMIZ = A('H04@mızrağı'); tATM = A('H04@atmayacaktı'); tDED = A('H04@dediler'); tONL = A('H05')-.12
tADA = A('H05@adam'); tOLM = A('H05@ölmüştü'); tKIM = A('H05@Kimse'); tCIK = A('H05@çıkıp'); tHAK = A('H05@haklıysa'); tDEM = A('H05@demedi'); tDON = next((d for d, s in Z.get('DURMA', []) if T0 < d < T1), T1-.2)
tSAP = tONL+.10; tATIS = min(max(tDED+.30, tSAP-.46), tSAP-.34)                                                                                      # mızrak ağızdan fırlar; şapkaya saplanır
tGL = tAT+.05; tGS = max(tCAR-.10, tGL+.9); tEL = min(tDO2+.98, tHER-1.2)                                                        # göz denize süzülür (tGL..tGS); babanın yakın planı (tLAO..tEL), sonra eller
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
# ====================================================== SAHNE: kıyı kesiği + ufuklu, çizgili deniz + iki tepeli ada
XA, YH, ZR, GZ0 = 345., 338., 2.98, 2.3               # adanın yeri, ufuk (levha birimi), denizin zz=1 olduğu yakınlık, göğün ölçeği
def kilit(k): x, y, z = k; return dict(yh=540+(YH-y)*z, zz=z/ZR, sx=(x-322.)*ZR, gokz=GZ0, ada_x=560-(XA-x)*ZR/GZ0)      # levhaya kilitli deniz kamerası
@functools.lru_cache(1)
def pen_():
    im = cv2.imread(f'{KLASOR}/sH_pencere.png', 0); o = [(4., im)]
    for _ in range(2): im = cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); o.append((o[-1][0]/2, im))
    return o
def pencere(k): x, y, z = k; z *= S; c, im = next((q for q in reversed(pen_()) if q[0] >= z*.8), pen_()[0]); return cv2.warpAffine(im, np.array([[z/c, 0, W/2-(x+4)*z], [0, z/c, H/2-(y-186)*z]], f32), (W, H), flags=cv2.INTER_LINEAR).astype(f32)*f32(1/255)
def sahne(k, t, d=None, **kw):
    """levhanın kıyısı, arkasında canlı deniz. d: ön kattan ayrılan deniz kamerası (süzülme)"""
    F, E = levha(AD).ciz(k); w = pencere(k)[..., None]
    if w.max() > .01: G, Eg = N.deniz(t=t, yeni=True, **{**(d or kilit(k)), **kw}); F *= 1-w; F += G*w; E *= 1-w; E += Eg*w
    koy((F, E), 'sH_kiyi', kam=k); return F, E
SX, SY = 222, 457                                     # sunağın üstünün ortası
def yer_golge(K, k, x, y, rx, ry=None, g=.6):
    """ayağın, tabanın altındaki temas gölgesi"""
    ry = ry or rx*.2; X, Y = ek_(k, x, y); a, b = rx*k[2]*S, ry*k[2]*S; x0, y0, x1, y1 = max(0, int(X-2*a)), max(0, int(Y-2*b)), min(W, int(X+2*a)+1), min(H, int(Y+2*b)+1)
    if x1-x0 > 1 and y1-y0 > 1: d = ((xx[y0:y1, x0:x1]-X)/a)**2+((yy[y0:y1, x0:x1]-Y)/b)**2; K[0][y0:y1, x0:x1] *= (1-g*np.clip(1.35*np.exp(-d*1.5), 0, 1))[..., None]
def altar(K, k, t, g=0., par=0.):
    """basamaklı yuvarlak sunak (Marco Dente), üstünde yalnız ateş. g: alevin boyu (0: sönük)"""
    yer_golge(K, k, 226, 592, 66, 10, .75); koy(K, 'sH_sunak', 222, 592, k, sc=.0952, ton=(1+.10*par, 1+.12*par, 1+.16*par))
    if g <= .02: return
    p = parca('sH_alev'); P, Q = [], []
    for i, u in enumerate(np.linspace(.04, .96, 7)):
        for j, v in enumerate((.98, .66, .33, .02)): e = (1-v)**1.2; P.append((p.x0+u*p.en, p.y0+v*p.boy)); Q.append((P[-1][0]+(46*math.sin(t*7.1+i*1.9-j*1.1)+24*math.sin(t*12.7+i*3.1-j))*e, P[-1][1]-(g-1)*p.boy*e+44*math.sin(t*9.3+i*2.3+j)*e))
    koy(K, p, SX, SY+5, k, sc=.080, kukla=(P, Q), ton=(1+.2*par,)*3)
def top_(K, k, x, y, r, don=0., a=1.):
    """çocukların altın topu: kızıl deri, altın dilim; don: yuvarlanma açısı"""
    F, E = K; X, Y = ek_(k, x, y); R_ = r*k[2]*S
    if R_ < 1.2 or not -R_ < X < W+R_ or not -R_ < Y < H+R_: return
    q = int(R_*1.25)+3; x0, y0 = int(X)-q, int(Y)-q; n = 2*q; gy, gx = np.mgrid[0:n, 0:n].astype(f32); u, v = (gx+x0-X)/R_, (gy+y0-Y)/R_; rr = np.sqrt(u*u+v*v); z = np.sqrt(np.clip(1-rr*rr, 0, 1)); c, s = math.cos(don), math.sin(don); a_, b_ = u*c+v*s, -u*s+v*c; bo = np.arctan2(z*.8+a_*.6, a_*.8-z*.6); dl = np.abs(((bo*3/np.pi) % 1)-.5)*2; w = 3./max(3., R_)
    lam = np.clip(.42-.42*u-.52*v+.42*z, .16, 1.2)[..., None]; C = np.array((.10, .11, .56), f32)*lam; al_ = np.clip((dl-.62)/(w+.06), 0, 1)[..., None]*(np.abs(b_) < .93)[..., None]; C = C*(1-al_)+np.array((.36, .70, .90), f32)*lam*1.05*al_; ln = np.clip(1-np.abs(dl-.62)/(w*1.1), 0, 1)[..., None]; C *= 1-.75*ln; ke = np.clip((rr-1+.13+w)/(w+.04), 0, 1)[..., None]; C = C*(1-ke)+np.array((.085, .07, .075), f32)*ke; pr = np.exp(-((u+.36)**2+(v+.42)**2)/.03)[..., None]; C += pr*.55; m = np.clip((1-rr)*R_+.5, 0, 1)[..., None]*a
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0+n), min(H, y0+n); sl = (slice(Y0-y0, Y1-y0), slice(X0-x0, X1-x0)); f = F[Y0:Y1, X0:X1]; f *= 1-m[sl]; f += C[sl].astype(f32)*m[sl]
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
# ====================================================== H01: sunak, sonra tek nefeste denize süzülüş
BABA, KUC, BUY, TAS = (62, 640), (466, 642, .25), (536, 632, .30), (396, 436)      # baba, küçük oğul (bordo), büyük oğul (turkuaz), taşın düştüğü yer
def kam_a(t):
    return sigdir(sal(yol(t, [(T0, (354, 459, 2.72)), (tDOK-.10, (354, 458, 2.78), io), (tDOK+.95, (352, 457, 2.86), io), (max(tDOK+1.5, tIKI+.30), (440, 494, 3.60), io), (tGL+.02, (440, 492, 3.62), io), (tGS+1, (440, 492, 3.62))]), t, 1.6, 3))
YS0 = dict(yh=560., zz=1.30, sx=20., gokz=2.85, ada_x=548.)      # süzülüşün vardığı deniz kadrajı
def suz(t):
    """(ön kat kamerası, deniz kamerası): kıyı altımızdan kayar, ufuk iner"""
    k = kam_a(min(t, tGL)); d = kilit(k); u = kis((t-tGL)/(tGS-tGL)); e = u*u*(3-2*u); d = {a: d[a]+(YS0[a]-d[a])*e for a in d}; z = k[2]*(10.5/k[2])**(u**1.7); return (k[0]+(345-k[0])*e, YH-(d['yh']-540)/z, z) if u > 0 else k, d
def kuc_el(t):
    """küçük oğulun havadaki eli: taşı atıp tutar, geriye gerer, fırlatır (özgün yön: + denize doğru)"""
    g = t-tAT; hop = abs(math.sin((t-tIKI)*5.4))*float(1-sg(g, -.62, -.48)); return kf(g, [(-.60, .12), (-.14, -.62), (.05, .62), (.24, .95), (1.1, .40)])+.05*hop, hop
def kuc_duz(t): g = t-tAT; return dict(egil=-kf(g, [(-.5, 0.), (-.12, -.11), (.08, .13), (.8, .03)]), zip_=6*O.zarf(t, tAT-.05, .08, .02, .18))
@functools.lru_cache(1)
def birak():
    q = tAT+.05; return ogul(None, 'x_kisi_01', None, q, *KUC, ayna=True, sag=kuc_el(q)[0], ciz=False, **kuc_duz(q))((1481, 3037))[:2]
def tas_(F, k, x, y, r): sx, sy = ek_(k, x, y); rr = k[2]*S*r; [cv2.circle(F, (int((sx-o*rr)*16), int((sy-o*rr)*16)), int(rr*b*16), c, -1, cv2.LINE_AA, 4) for o, b, c in ((0, 1.4, (.08, .07, .07)), (.12, 1., (.66, .63, .64)), (.32, .42, (.95, .94, .95)))]
def topu(t): h = abs(math.sin((t-T0)*3.05)); return h, .9*t      # top havada: 0 elde .. 1 tepede
def sunak(t):
    k, dz = suz(t); K = sahne(k, t, dz, dal=.35*float(1-sg(t, tGL, tGS-.15)), olay=halkasi, aks=.8); par = O.zarf(t, tDOK+.12, .16, .25, .7); kal = 1+.06*math.sin(t*2.2)+.30*par; F, E = K
    if k[2] > 9.5: return bitis(K, None, t, .1, -.55, .95, lif=.16*float(1-sg(t, tGL, tGS)))
    duman(K, k, SX, 384, t, 74, 3, .7*float(1-sg(k[2], 3.4, 4.2))); altar(K, k, t, kal, par); yer_golge(K, k, 392, 588, 96, 11, .7); q = 14*math.sin(t*1.3)+20*O.zarf(t, tDOK+.15, .15, .2, .5); koy(K, 'sH_boga', 392, 588, k, sc=.132, ayna=True, kukla=([(190, 1690), (980, 1690), (560, 1690), (1190, 1690), (400, 1000), (850, 900), (1180, 760), (1420, 640), (1520, 720)], [(190, 1690), (980, 1690), (560, 1690), (1190, 1690), (400, 996), (850, 898), (1180, 760+.3*q), (1420, 640+q), (1520, 720+q)]))
    aci = kf(t, [(T0, -.12), (tLA0+.3, .10), (tDOK-.30, .56), (tDOK+.10, .48), (tDOK+.9, .42), (tIKI+.3, .05)]); dk = kf(t, [(tDOK-.22, 0.), (tDOK+.16, 1.), (tDOK+.85, 1.), (tDOK+1.4, .10)]); q = dict(egil=.04+.04*math.sin(t*.9)-.05*float(sg(t, tDOK-.4, tDOK+.1)), bas_rot=.05*math.sin(t*.8), golge=.15); yer_golge(K, k, 70, 640, 62, 9)
    pr = duzen('l_laokoon_govde', t, *BABA, .28, True, egil=q['egil'], basad='l_laokoon_bas', enb=4.1)[6]; ex, ey = kol(K, k, pr, aci=aci, kase=dk, golge=.2)
    if dk > .3:                                        # sununun altın akışı ateşe iner
        e = min(1, (dk-.3)*2); P = np.array([ek_(k, ex+21+9*u, ey-13+(SY-6-ey+10)*u*u) for u in np.linspace(0, 1, 12)]); cizgi(F, P, 3.4*k[2]*S*e, (.06, .11, .20), 1.); cizgi(F, P, 2.2*k[2]*S*e, (.42, .74, .94), 1., E=E)
    baba(K, k, t, *BABA, **q); tk = t-tAT; h, dn = topu(t); yer_golge(K, k, BUY[0]-4, BUY[1], 30, 6); yer_golge(K, k, KUC[0]+2, KUC[1], 25, 5)
    rb = ogul(K, 'sH_ogul', k, t, *BUY, bas_ayna=True, egil=.02*math.sin(t*1.1), bas_rot=kf(t, [(tIKI+.2, -.04), (tIKI+.5, -.13), (tAT+.05, -.10), (tAT+.30, .13)])+.03*math.sin(t*1.3), sag=.10+.16*(1-h)**2, sol=(10, 6), golge=.2); bx, by, _ = rb[3]((1481, 3037)); top_(K, k, bx-1, by-11-27*h, 8.2, dn)
    sag, hop = kuc_el(t); r2 = ogul(K, 'x_kisi_01', k, t, *KUC, ayna=True, bas_rot=kf(tk, [(-.4, .03), (.1, -.08)]), sag=sag, sol=(0, 24), golge=.2, **kuc_duz(t))
    if tk <= .05: x, y, _ = r2[3]((1481, 3037)); tas_(F, k, x-1, y-9-13*hop, 3.2)
    elif t < tPL+.02: u = (tk-.05)/(tPL-tAT-.05); (x0, y0), (x1, y1) = birak(), TAS; tas_(F, k, x0+(x1-x0)*u, y0+(y1-y0)*u-46*4*u*(1-u), 3.2*(1-.45*u))
    nokta_isik(F, k, SX, 412, 46+40*par, .10+.40*par, (.10, .42, 1.)); return bitis(K, None, t, kf(t, [(T0, .5), (tDOK, -.45), (tIKI, .2)]), -.5, 1.+.4*par, lif=.34)
@functools.lru_cache(1)
def tas_yeri():
    """taşın denizde düştüğü yer: (X, D) su birimi; desenle birlikte kayar"""
    k, d = suz(tPL); sx, sy = ek2(k, *TAS); D = N.FO*d['zz']/max(20., sy-d['yh']); return ((sx-960)/d['zz']+d['sx'])*D/N.FO, D
def halkasi(X, D, t):
    u = t-tPL; x, d = tas_yeri(); return N.halka(X, D, x, d, u, A=.060, hiz=.75, k=11., en=.40, som=2.6) if 0 < u < 1.15 else None      # küçük halka, "çarşaf"tan önce söner
# ====================================================== H02: deniz (imza an)
#   X: su yolunun ekseni, d: uzaklık, kip: baş yandan mı önden mi
YS = [dict(x=-1.36, hx=-.92, d=3.9, kip='yan', renk='yesil', t=tBAS-.02, faz=0., ac=tKAN-.04, yuk=1.62), dict(x=1.62, hx=1.02, d=4.3, kip='on', renk='mavi', t=tBAS+.34, faz=2.1, ac=tKIR+.02, yuk=1.80)]
def kam_s(t):
    a, b = el(t, 2.2, 8); f = float(sg(t, tGS, tGS+.8)); s = O.sars(t, [(q['t'], 11.) for q in YS]+[(tIBI+.1, 6.)]); y = kf(t, [(tGS, 560.), (tKAR, 561., io), (tKAR+.9, 590., io), (tIKY, 596., io), (tBAS-.15, 640., io), (tKAN, 700., io), (tIBI+.4, 730., io), (tGEC, 745.), (tKIY, 1000.)]); z = kf(t, [(tGS, 1.30), (tKAR, 1.305, io), (tKAR+.9, 1.46, io), (tIKY+.2, 1.50, io), (tBAS-.10, 1.33, io), (tGEC, 1.36)]); g = kf(t, [(tGS, 2.85), (tKAR, 2.85), (tKAR+.9, 2.95, io), (tBAS, 3.25, io)]); return y+(b+s[1])*f, z, (a+s[0])*f, g
def yuzer(t, i):
    """gölgenin/kabartının yeri: (X, D, kabarma, gölge gücü)"""
    s = i*.14; e = YS[i]; T_ = [tKAB+s, tKAB+.62+s, tIKY+.10, e['t']-.04, e['t']+.30]; X = float(np.interp(t, T_, [(-1.55, 1.75)[i], (-1.35, 1.6)[i], (-1.75, 1.45)[i], e['x'], e['x']])); D = float(np.exp(np.interp(t, T_, np.log([13.5, 11.8, 7.6, e['d']+.15, e['d']])))); A_ = kf(t, [(tKAB+s-.05, 0.), (tKAB+s+.40, 1.0), (tKAB+.95, .62), (tIKY+.10, .30), (e['t']-.12, .34), (e['t']+.25, 0.)]); return X, D, A_, float(sg(t, tKAB+.34+s, tKAB+.90+s))*(1-.55*float(sg(t, e['t'], e['t']+.6)))
def govde_golge(t):
    L = []
    for i in (0, 1):
        x, d, _, g = yuzer(t, i)
        if g > .02: u = np.linspace(0, 1, 34); D = d+u*min(9.5, 3.+1.05*d); L.append((np.stack([x+(.30+.030*D)*np.sin(u*8.6-t*4.4+i*2.2)*np.clip(u*4, 0, 1), D], 1), (.34+.012*d)*np.interp(u, [0, .06, .5, 1], [.45, 1., .92, .25]), 1.*g))
    return L
def olay(X, D, t):
    h = 0.
    for i in (0, 1):
        x, d, a, g = yuzer(t, i); q = t-YS[i]['t']
        if a > .003: h = h+N.kabarti(X, D, x, d, a*.78, .85+.02*d, 1.1)+(N.iz(X, D, x, d, .10*g, .24, 10., .30) if g > .01 else 0.)
        if 0 < q < 2.6: h = h+N.halka(X, D, YS[i]['x'], YS[i]['d'], q, A=.085, hiz=1.25, k=6., en=.7, som=.9)
    return h
def sirt_(K, t, i, yh, zz, dx, v):
    """boynun arkasında sudan çıkan iki kıvrım"""
    q = YS[i]; kb = (960., 540., 1.); yon = -1 if i == 0 else 1
    for kk in (1, 0):
        sx, sy, pb = N.yer(q['x']+yon*(.62+.72*kk), q['d']+.55+.75*kk, yh, zz); h = v*(.52-.10*kk)*(1+.10*math.sin(t*2.6-kk*1.3+i))*pb; w = (.42-.05*kk)*pb; th = np.linspace(-.34, math.pi+.34, 24)
        if h > 5: P = np.stack([sx+dx-w*np.cos(th), sy-h*np.sin(th)], 1); V.yilan(K, P, kb, t, (.165-.02*kk)*pb, bat=P[:, 1]-sy, renk=q['renk'], bas_=False, ibik=0., golge=.2, prof=lambda u: np.ones_like(u), kuyruk=.99, roll=np.full(24, -.15))
def deniz_(t):
    yh, zz, dx, gz = kam_s(t); dal = kf(t, [(tKAB, 0.), (tKAB+.9, .10), (tBAS, .20), (tIBI, .26)]); K = N.deniz(yh, zz, t, olay if t > tKAB-.06 else None, dal=dal, ada_x=YS0['ada_x']-dx/gz/zz, gokz=gz, sx=YS0['sx']-dx/zz, yeni=True, golge=govde_golge(t) if t > tKAB else None, bul=3.2*float(sg(t, tBAS+.2, tIBI+.2))); kb = (960., 540., 1.); F = K[0]
    for i in (1, 0):                                  # adanın önünde kabaran suyun ak sırtı
        X, D, a, g = yuzer(t, i); a *= float(1-sg(t, YS[i]['t']-.5, YS[i]['t']-.1))
        if a > .05:
            r = .85+.02*D; xs = np.linspace(-1.4*r, 1.4*r, 54); h0 = N.kabarti(X+xs, D, X, D, a*.78, r, 1.1); w0 = np.clip(h0/h0.max(), 0, 1)**1.3*(1.6+6.*min(1, a))*S
            for j, (kat, en, al) in enumerate(((1., 1., .95), (.74, .55, .75), (.50, .36, .5))): h = h0*kat*(1+.05*np.sin(xs*6.3/r+t*7+j*2+i)); P = np.array([(lambda q: (q[0]+dx, q[1]))(N.yer(X+x_, D, yh, zz, y=float(h_))) for x_, h_ in zip(xs, h)])*S; w = w0*en*(1. if j == 0 else np.clip(.6+1.6*np.sin(xs*(5+3*j)/r+j*2.3+i), .05, 1)); cizgi(F, P+(0, float(w.max())*.8), w*.85, (.10, .085, .09), .8*al); cizgi(F, P, w, (.96, .95, .97), al)
    egl = float(sg(t, tIBI-.12, tIBI+.55)); gec = float(np.clip((t-tGEC)/(tKIY-tGEC), 0, 1))**1.8
    for i in (0, 1):                                  # önce yandan olan, üstüne bize dönen
        q = YS[i]
        if t < q['t']-.02: continue
        sirt_(K, t, i, yh, zz, dx, float(sg(t, q['t']+.25, q['t']+.85))*(1-gec)); sx, sy, pb = N.yer(q['x'], q['d'], yh, zz); hx0, _, _ = N.yer(q['hx'], q['d'], yh, zz); u = O.vur(t, q['t'], .66, 0, .09); sal_ = math.sin(t*1.7+q['faz']); en = .205*pb; hx = hx0+dx+sal_*13+(1 if i == 0 else -1)*egl*(.16, .34)[i]*pb; hy = sy-q['yuk']*pb*u+math.sin(t*1.3+q['faz'])*8+egl*(.10, .44)[i]*pb-gec*2.6*pb; bz = 1+(.06, .42)[i]*egl+(.25, .7)[i]*gec
        ac = 0. if t < q['ac']-.2 else max(0., O.vur(t, q['ac'], .34, .10, .16)); ag = kf(t, [(q['ac']-.05, .10), (q['ac']+.25, .70), (tIBI, .34), (tIBI+.32, 1.), (tGEC, .85)]); dl = float(sg(t, q['ac']+.30, q['ac']+.50))*(.75+.25*math.sin(t*9+i)); aci = (.10+.10*sal_+.22*egl-.5*(1-min(1, u)), .05*sal_-.10*egl)[i]
        V.dik(K, q['kip'], hx, hy, en, sx+dx, sy+6, kb, t+i*1.7, q['renk'], aci, ag, dl, ac, sal_, bz, don=.4*sal_); N.sicrat(K, sx+dx, sy+8, en*1.35, (t-q['t']+.02)/.80, tohum=i*7+3, n=16, yuk=1.35, ince=.62)
    isikla(K, t, kf(t, [(tGS, .3), (tKAB, .1), (tBAS, -.4), (tIBI, .2)]), -.6, guc=.95, altin=1.0, cam=.6); return parla(K[0], .86, 14, .28)
def karin(F, t):
    """yılanların karnı üstümüzden geçer, denizden kıyıya perde olur"""
    c = kf(t, [(tKIY-.30, -1080.), (tKIY, 540.), (tKIY+.30, 2160.)], lambda u: u)
    if not -700 < c < 1780: return F
    G = F.copy(); K = (G, None)
    for i, (d, en, renk, hz) in enumerate(((-325, 345, 'yesil', 1500.), (325, 352, 'mavi', -1100.))):
        q = (t-tGEC)*hz; P = np.array([(-1700+q*.5+j*620, c+d+40*math.sin(j*.9+i*2+t*.8)) for j in range(8)] if hz > 0 else [(3300+q*.5-j*620, c+d+40*math.sin(j*.9+i*2+t*.8)) for j in range(8)], np.float64); V.yilan(K, P, (960, 540, 1.), t, en, renk=renk, bas_=False, ibik=0., golge=.5, roll=np.full(8, .60), prof=lambda v: np.ones_like(v), sirt=1, kuyruk=.99)
    G = hareket(G, 10, 120, 1., .34); y = yy[:, :1]/S; m = sg(y, c-715, c-625)*(1-sg(y, c+632, c+722)); return F+(G-F)*m[..., None].astype(f32)      # yalnız geçen gövdeler bulanık
# ====================================================== H03: çocuklar, baba, eller
EL = (497, 536)                                       # iki kardeşin tutuşan elleri
def kam_k(t):
    if t < tLAO: q = yol(t, [(tKIY-.05, (512, 556, 4.15)), (tCOC-.02, (510, 555, 4.25), io), (tDOL+.75, (500, 552, 4.75), io), (tLAO, (500, 552, 4.82), io)])
    else: q = yol(t, [(tEL, (EL[0], EL[1]-3, 8.6)), (tHER, (EL[0], EL[1]-1, 10.4), io)])
    return sigdir(sal(q, t, 2.4, 21, [(tEL, 7.)]))
YOL0 = np.vstack([[(372, 470), (398, 506), (410, 562), (402, 620), (426, 650)], V.sarma((464, 640), (463, 548), r=33, tur=2., faz=math.pi-.15, egim=.61, r2=28, n=90)[0], [(428, 538), (416, 536), (405, 544)]]); DER0 = np.r_[np.full(5, .3), V.sarma((464, 640), (463, 548), r=33, tur=2., faz=math.pi-.15, egim=.61, r2=28, n=90)[1], np.full(3, .3)]
YOL1 = np.vstack([[(424, 474), (474, 500), (556, 516), (600, 560), (602, 618), (574, 644)], V.sarma((535, 638), (534, 474), r=39, tur=-2., faz=.15, egim=.61, r2=31, n=90)[0], [(570, 462), (582, 457), (594, 464)]]); DER1 = np.r_[-.4, -.4, -.4, .2, .3, .3, V.sarma((535, 638), (534, 474), r=39, tur=-2., faz=.15, egim=.61, r2=31, n=90)[1], np.full(3, .3)]
SAP = (232, 456)                                      # şapkanın durduğu yer: sunağın üstü
TOP0 = [(tKIY-.10, 566, 470), (tKIY+.42, 580, 634), (tKIY+.66, 566, 616), (tKIY+.90, 552, 636), (tKIY+1.04, 542, 630), (tKIY+1.18, 532, 638)]
def top_yolu(t):
    """elden düşer, iki kez seker, küçüğün ayağının önünden sola yuvarlanır"""
    if t < TOP0[-1][0]:
        i = max(0, min(len(TOP0)-2, sum(1 for q in TOP0 if t >= q[0])-1)); (a, x0, y0), (b, x1, y1) = TOP0[i], TOP0[i+1]; u = kis((t-a)/(b-a)); return x0+(x1-x0)*u, y0+(y1-y0)*(u*u if y1 > y0 else 1-(1-u)**2), t*5
    u = float(cik((t-TOP0[-1][0])/1.3)); return 532-118*u, 638+16*u, -118*u/8.2+TOP0[-1][0]*5
def cocuk(K, k, t, kim, sik, e2, bas_=True, kollar=True, golge=.35, ton=None):
    """gövde (kolsuz), baş ve tek parça yeni kollar: dıştaki el açık avuçla halkayı iter, içteki kardeşinin elinde"""
    ad, B_, ay = (('sH_ogul', BUY, False), ('x_kisi_01', KUC, True))[kim]; d = float(sg(t, tCOC-.04, tCOC+.10)); tit = (1.0+1.2*sik)*math.sin(t*(19, 23)[kim]+kim)*float(sg(t, tCOC, tCOC+.3)); kiv = math.sin(t*(4.1, 4.9)[kim]+kim)*sik; eg = ((-.05-.13*d*(.6+.4*sik)+.05*kiv), (.05+.15*d*(.5+.5*sik)+.05*kiv))[kim]; ro = (-.03*d-.035*kiv, .05*d+.045*kiv)[kim]; kw = dict(egil=eg, rot=ro, zip_=(0, 3*d*sik)[kim]); X, Y, sc = B_[0]+tit*.5, B_[1], B_[2]; gv = ('sH_ogul_kolsuz', 'sH_kisi01_kolsuz')[kim]; m = -1 if ay else 1; z = k[2]; tn = ton or (1., 1., 1.)
    yr = fig(K, gv, k, t, X, Y, sc, ayna=ay, basad='yok', golge=golge, enb=4.1, ton=ton, **kw)[3]; ren = ('turkuaz', 'bordo')[kim]; E_ = lambda p: ek2(k, *p)
    if kollar:
        So = yr((1404, 3124))[:2]; he = ((571+2.2*kiv, 505-3*kiv), (423-2*kiv, 524+3*kiv))[kim]; yk = ((566, 470), (430, 478))[kim]; W_ = tuple(a+(b-a)*sik+tit*.5*(i == 0) for i, (a, b) in enumerate(zip(yk, he))); D_, W_ = KL.dirsek(So, W_, 30*sc/.3, 33*sc/.3, (1, -1)[kim]); yo = KL.yen(K, E_(So), E_(D_), E_(W_), (25*sc*z, 22*sc*z, 14*sc*z), ren, t, golge=.3, ton=ton); el_yon = yo+(-.55, .55)[kim]*(1-sik)+(.35, -.35)[kim]*sik; KL.el_koy(K, 'avuc', *E_(W_), el_yon, 58*sc*z, ayna=kim == 1, ton=tn, golge=.25)
        So = yr((1276, 3124))[:2]; W_ = (e2[0]+(9, -8)[kim], e2[1]+(-2, 3)[kim]); D_, W_ = KL.dirsek(So, W_, 30*sc/.3, 33*sc/.3, (-1, 1)[kim]); yo = KL.yen(K, E_(So), E_(D_), E_(W_), (25*sc*z, 22*sc*z, 14*sc*z), ren, t, golge=.3, ton=ton); KL.el_koy(K, ('yumruk', 'uzan')[kim], *E_(W_), yo, (40, 50)[kim]*sc*z, ayna=(math.cos(yo) > 0) if kim == 0 else math.cos(yo) < 0, ton=tn, golge=.25)
    if bas_: ob = ad+'_bas'; HX, HY, r = yr(hp(ob, 4.1).mil); koy(K, hp(ob if d < .5 else ('sH_ciglik_buyuk', 'sH_ciglik_kucuk')[kim], 7.2 if d >= .5 else 4.1), HX, HY, k, sc=sc, rot=r+(-.05, .05)[kim]+(-.10, .02)[kim]*d+.04*math.sin(t*13+kim*2)*d, ayna=True, golge=.25, ton=ton)      # aynı baş: yalnız ağız açılır, göz büyür
def tutan(K, k, t):
    """yakın plan: babanın iri eli (turuncu yen, altın manşet) küçüğün bileğini kavrar; çocuğun parmakları açık"""
    z = k[2]; q = lambda x, y: ek2(k, EL[0]+x, EL[1]+y); g = t-tEL; ti = .45*math.sin(t*23)+.35*math.sin(t*17.3); ce = 1.6*math.sin(t*5.2); a = math.radians(26); ek = a-math.pi/2+.05*math.sin(t*5.2+.6); c, n = math.cos(ek), math.sin(ek); mx, my = 5+ti*.4+ce*.5, 8+ce*.3      # mx,my: kavrayan elin ortası
    R_ = lambda d_, y_=0.: q(mx+c*d_-n*y_, my+n*d_+c*y_); KL.yen(K, R_(-92, 14), R_(-58, 6), R_(-22), (13*z, 12.5*z, 8.4*z), 'bordo', t, golge=.5); KL.yen(K, R_(-24), R_(-10), R_(9), (6.7*z, 6.4*z, 6.8*z), 'ten', t, manset=False, kiris=False, golge=.2); KL.el_koy(K, 'avuc', *R_(7), ek+.05*math.sin(t*9), (50+1.5*math.sin(t*7))*z, golge=.45)
    wx, wy = mx-26*math.cos(a), my-26*math.sin(a); yo = KL.yen(K, q(wx-96, wy-22), q(wx-62, wy-31), q(wx, wy), (18*z, 17*z, 11.2*z), 'turuncu', t, golge=.5); KL.el_koy(K, 'yumruk', *q(wx, wy), a, 53*z, ayna=True, golge=.5)
def kiyi(t):
    if tLAO <= t < tEL: return baba_plan(t)
    k = kam_k(t); el_ = t >= tEL; K = sahne(k, t, dal=.3); F, E = K; altar(K, k, t, .8); sik = float(sg(t, tDOL, tDOL+.7)); tit = .6*math.sin(t*21)*float(sg(t, tDOL, tDOL+.4)); Q = []
    for i, (YOL, D, en) in enumerate(((YOL0, DER0, 7.6), (YOL1, DER1, 8.8))):
        n = V.yol_boyu(YOL); u = io((t-(tKIY-.60+.12*i))/(tDOL+.62-tKIY+.60)); h = 60+(n-60)*u; L = 470; P, dd = V.yol_uzerinde(YOL, h, L, D); q = np.linspace(h, h-L, len(P)); Q.append((P, dict(derin=dd, bat=np.interp(q, [0, 16], [16., -40.]), renk=('yesil', 'mavi')[i], ibik=0., agiz=.30+.12*math.sin(t*3+i), dil=.6, tohum=i, golge=.45), en*(1-.04*sik)))
    yer_golge(K, k, BUY[0]-4, BUY[1], 32, 6); yer_golge(K, k, KUC[0]+2, KUC[1], 27, 5); tx, ty, dn = top_yolu(t); yer_golge(K, k, tx, 645 if t < TOP0[-1][0] else ty+6, 8, 2.4, .7*float(sg(ty, 560, 636)))
    for P, kw, en in Q: V.yilan(K, P, k, t, en, hangi='arka', ton=(.60, .60, .66), **kw)
    e2 = (EL[0]+tit, EL[1]+1.5*math.sin(t*6)*(1-sik)); [cocuk(K, k, t, i, sik, e2, kollar=not el_, ton=(.62, .62, .66) if el_ else None) for i in (0, 1)]
    if t < tLAO: top_(K, k, tx, ty-1.6, 8.2, dn)
    for P, kw, en in Q: V.yilan(K, P, k, t, en, hangi='on', ton=(.72, .72, .76) if el_ else None, **kw)
    if el_: F[:] = cv2.GaussianBlur(F, (0, 0), 2.2*S); tutan(K, k, t); sarga(K, k, t)
    F = bitis(K, None, t, kf(t, [(tKIY, .4), (tLAO, -.5), (tSUS, 0.)]), -.5, .95, lif=.30); F *= 1-.95*float(sg(t, tHER-.42, tHER-.02)); return karin(F, t)
def baba_plan(t):
    """tek sürekli yakın plan: kâse elinden düşer, şapkası uçar, koşar; halka belinden ve göğsünden geçer; iki eliyle çeker, bağırır"""
    s = kf(t, [(tLAO, 1.86), (tKOS+.1, 1.95, io), (tONA+.1, 2.08, io), (tDO2+.25, 2.34, io), (tEL+.3, 2.42, io)]); kos = float(sg(t, tKOS-.16, tKOS+.04))*(1-float(sg(t, tONA+.02, tONA+.20))); ad_ = (t-tKOS)*math.pi*3.1; x = kf(t, [(tLAO, 780.), (tKOS-.12, 730., io), (tONA+.04, 985., io), (tONA+.24, 1010., cik), (tDO2+.25, 935., io), (tEL, 940.)]); y = 372-24*abs(math.sin(ad_))*kos-16*float(sg(t, tDO2-.1, tDO2+.3)); tut = float(sg(t, tONA+.16, tONA+.50)); cek = math.sin(t*6.6)*tut
    fi = -.03+.15*kos+.02*math.sin(ad_)*kos-.05*float(sg(t, tONA+.04, tONA+.3))+.025*cek; hal = float(np.interp(t, [tONA-.30, tONA+.10, tDO2+.05, tDO2+.42], [0., .40, .80, 1.])) if t > tONA-.30 else None; bx = kf(t, [(tLAO, 214.), (tKOS-.12, 220., io), (tONA+.04, 352., serbest(lambda u: u*u*(3-2*u))), (tEL, 366., io)])
    kb = sigdir((bx, 404+.10*(y-372), 4.35)); K = sahne(kb, t, dal=.3); F, E = K
    if bx < 330: altar(K, kb, t, .9)
    F[:] = cv2.GaussianBlur(F, (0, 0), 1.7*S); F *= .80; hiz = float(sg(t, tKOS-.1, tKOS+.05)*(1-sg(t, tONA, tONA+.1))); ag = kf(t, [(tLAO, .30), (tLAO+.16, .85, cik), (tKOS, 1., io), (tONA, .80, io), (tONA+.22, 1., cik), (tEL, .96)])
    yer = BB.ciz(K, t, x, y, s, fi=fi, bas=.3*kos-.25*tut+.12*cek, agiz=ag, bakis=(.85, .30 if t < tONA else .10), kirp=max(0., 1-abs(t-tKOS+.30)/.07), tut=tut, cek=cek, sal=math.sin(ad_)*kos, halka=hal, sik=tut, acik=t > tLAO+.07 and tut < .5)
    u = (t-tKOS+.06)/.55; p = hp('sH_sapka', 4.1); hx, hy = yer(*p.mil)                                     # şapka: başta, sonra rüzgârla arkaya uçar
    if u <= 0: koy(K, p, hx, hy, BB.EKR, sc=s, ayna=True, rot=fi, golge=.3)
    elif u < 1: koy(K, p, hx-900*u*u-260*u, hy-420*u+330*u*u, BB.EKR, sc=s*(1-.12*u), ayna=True, rot=fi-3.1*u, golge=.2)
    v = max(0., t-tLAO-.07); (kx, ky), yo_ = BB.ELI[0] or (yer(2768, 2160), -1.); kx, ky = kx+62*s*math.cos(yo_), ky+62*s*math.sin(yo_)
    if v < .55: koy(K, 'sH_kap', kx+60*v, ky-20+1900*v*v, BB.EKR, sc=2.45*s, rot=.2+5.5*v, golge=.3)      # kâse
    return bitis(K, None, t, .35, -.5, 1., lif=.22)
def sarga(K, k, t):
    """son halkalar: iri gövdeler kareyi köşelerden örer, ellerin çevresindeki aralık kapanır"""
    X, Y = EL; L = [((-150, 56), (0, 37), (150, 50), 18., 'yesil', tONA-.06, 1, (0, 1)), ((150, -62), (0, -40), (-150, -50), 18., 'mavi', tONA+.22, -1, (0, -1)), ((-104, -96), (-70, 0), (-100, 96), 18., 'mavi', tDO2+.10, 1, (-1, 0)), ((112, 96), (76, 2), (102, -96), 18., 'yesil', tDO2+.42, -1, (1, 0)), ((-160, 26), (0, 1), (160, -22), 27., 'yesil', tSUS+.95, -1, (0, 1))]
    for i, (a, b, c, en, renk, t0, s, (nx, ny)) in enumerate(L):
        u = float(cik((t-t0)/(1.0 if i < 4 else 1.15)))
        if u <= 0: continue
        of = (1-u)*(84 if i < 4 else 74)+(29*(1-float(sg(t, tEL+.50, tSUS+1.35))) if i < 4 else 0.); kay = (t-t0)*(26 if i < 4 else 34); a, b, c = (np.array(p, np.float64)+(X+nx*of, Y+ny*of) for p in (a, b, c)); d0, d1 = a-b, c-b; P = np.vstack([a+d0*(1.6+kay/160), a+d0*.7, a, (a+b)/2+(0, -4*s), b, (b+c)/2+(0, 4*s), c, c+d1*.7, c+d1*1.6]); V.yilan(K, P, k, t, en*(1+.02*math.sin(t*5+i)), renk=renk, bas_=False, ibik=0., golge=.6, prof=lambda v: np.ones_like(v), sirt=s, kuyruk=.99, tohum=i, roll=np.full(len(P), .28))
# ====================================================== H04: kaçış ve fısıltı
#   parça, başlangıç x, ayak y (düz toprak: çalıların önü), ölçek, gecikme, hız (birim/sn), evre, (kol duruşu, başı geriye mi)
KAC = [('sH_kacan_kadin2', 940, 704, .092, .00, 560., 2.2, None), ('sH_kacan_adam2', 772, 716, .098, .02, 560., 1.1, ('ortun', False)), ('sH_kacan_kadin', 632, 734, .106, .10, 640., 0., None), ('sH_kacan_adam', 468, 748, .113, .30, 720., .6, ('bak', True))]
ADIM = dict(adam=([(700, 1900), (900, 1500), (1060, 1150), (1060, 1350), (1090, 1470), (480, 1040), (300, 1800), (960, 2150), (860, 2720), (440, 2200), (75, 2570)], [(700, 1900), (900, 1500), (1060, 1150), (1060, 1350), (1090, 1470), (480, 1040), (300, 1800), (905, 2215), (640, 2690), (600, 2290), (330, 2590)]), kadin=([(1760, 1980), (1960, 1500), (2010, 1300), (2560, 1160), (1700, 1300), (1100, 2060), (2010, 2130), (1850, 2710), (1400, 2230), (930, 2430)], [(1760, 1980), (1960, 1500), (2010, 1300), (2560, 1160), (1700, 1300), (1100, 2060), (1930, 2190), (1610, 2690), (1560, 2330), (1190, 2560)]))
#   ad, başın yeri, ölçek, ağız, kulak, aynalı mı; hepsi sola bakar, iplik sağdan sola gider
ZIN = [('l_kisi_21', 802, 990, .34, (3160, 3138), (3252, 3100), False), ('l_kisi_20', 733, 988, .36, (2972, 3136), (3064, 3112), False), ('x_kisi_03', 669, 990, .47, (2179, 2893), (2250, 2888), False), ('l_kisi_23', 622, 988, .38, (3437, 3082), (3503, 3090), False), ('l_kisi_17', 551, 990, .37, (2459, 3056), (2522, 3042), False), ('l_kisi_18', 486, 990, .37, (2742, 3118), (2722, 3048), True)]
ZA = [tFIS+.10, tBSL-.02, tMIZ-.30, tATM-.10, tATM+.46, tDED+.06]
for _i in range(1, 6): ZA[_i] = max(ZA[_i], ZA[_i-1]+.42)
ZA[5] = min(ZA[5], tATIS-.30); KS, KE0 = (466, 986, 7.8), (232, 428, 5.0); MH = (238, 440)
def puruz(t, L):                                       # anahtarların içinden duraksamadan geçen yol
    T = np.array([q[0] for q in L]); P = np.array([q[1] for q in L], np.float64); t = kis(t, T[0], T[-1]); i = int(np.clip(np.searchsorted(T, t)-1, 0, len(T)-2)); d = np.gradient(P, T, axis=0); d[0] = d[-1] = 0; h = T[i+1]-T[i]; u = (t-T[i])/h; return tuple((1+2*u)*(1-u)**2*P[i]+u*(1-u)**2*h*d[i]+u*u*(3-2*u)*P[i+1]+u*u*(u-1)*h*d[i+1])
def kam_f(t):
    if t >= tATIS: u = (t-tATIS)/(tSAP-tATIS); q = (KS[0]-16*u*u, KS[1], KS[2]) if u < .42 else (KE0[0]+5*(1-u), KE0[1], KE0[2]*(1+.02*u))      # mızrak kareden çıkar, düz kesmeyle sunağa girer
    elif t >= tFIS+.06: q = puruz(t, [(tFIS+.06, (768, 988, 8.0)), (ZA[1]+.15, (706, 987, 8.2)), (ZA[2]+.12, (650, 986, 8.4)), (ZA[3]+.15, (592, 986, 8.4)), (ZA[4]+.2, (522, 986, 8.3)), (max(ZA[5]+.12, ZA[4]+.34), (478, 986, 8.0)), (tATIS+.001, KS)])
    else: q = yol(t, [(tHER-.05, (806, 598, 3.25)), (tSON-.04, (800, 602, 3.36), io), (tSON+.02, (770, 988, 7.8), kesme), (tFIS+.06, (768, 988, 8.0), io)])
    return sigdir(sal(q, t, 2.6, 33, [(tKAC+.05, 9.)]))
def kosan(K, k, t):
    """gerçek koşu: iki bacak pozu arasında adım, her adımda hop, öne eğik gövde, savrulan pelerin; peş peşe kopar, kareden çıkar"""
    for ad, x0, y0, sc, d, hiz, ev, duru in sorted(KAC, key=lambda q: q[2]):
        u = max(0., t-tHER-.10-d); x = x0+hiz*(u-.10*(1-math.exp(-u*10))); f = ev+t*13.5; p_ = .5-.5*math.cos(f); hop = max(0., math.sin(f*1.+.9)); ka = 'kadin' in ad; P, Q = ADIM['kadin' if ka else 'adam']; Q = [(a[0]+(b[0]-a[0])*p_, a[1]+(b[1]-a[1])*p_) for a, b in zip(P, Q)]; Q[5] = (Q[5][0]-20*math.sin(f), Q[5][1]+46*math.sin(f*.9+1))
        if abs(x-k[0]) > 960/k[2]+130: continue
        yer_golge(K, k, x-10*sc/.1, y0+1, 58*sc/.1, 6*sc/.1, .78*(1-.35*hop)); y = y0-5*hop*sc/.1; ro = .035+.03*math.sin(f)
        if duru is None: koy(K, ad, x, y, k, sc=sc, rot=ro, kukla=(P, Q), golge=.12); continue
        mil = hp(ad+'_govde').mil; c, n = math.cos(ro), math.sin(ro); yr = lambda p: (x+((p[0]-mil[0])*c-(p[1]-mil[1])*n)*sc, y+((p[0]-mil[0])*n+(p[1]-mil[1])*c)*sc); s_ = math.sin(f*.5+ev)
        a1, a2 = dict(ortun=(-1.95+.10*s_, .75+.35*s_), bak=(1.05+.45*s_, .10-.55*s_))[duru[0]]      # biri kolunu başının üstüne kaldırır, ötekinin kolları koşuyla sallanır ve arkasına bakar
        koy(K, ad+'_kol2', *yr((1092, 1466)), k, sc=sc, rot=ro+a2, golge=.1); koy(K, ad+'_govde', x, y, k, sc=sc, rot=ro, kukla=(P, Q), golge=.12); koy(K, ad+'_kafa', *yr((1046, 1286)), k, sc=sc, rot=ro+(.10 if duru[1] else .16)+.05*s_, ayna=duru[1], golge=.2); koy(K, ad+'_kol1', *yr((1064, 1352)), k, sc=sc*(.84 if duru[0] == 'ortun' else .94), rot=ro+a1, golge=.25)
def kacis(t):
    k = kam_f(t); K = levha(AD).ciz(k); koy(K, 'sH_kiyi', kam=k); F, E = K; lif = .34
    if k[1] < 700 and k[0] < 560: K = sahne(k, t, dal=.3); F, E = K
    if k[0] < 520: altar(K, k, t, 0.)
    if t < tSON:
        [O.toz(F, k, x, 726, t, tHER+.25+.10*i, en=100, yuk=34, n=9, sure=1.1, guc=.36, renk=(.60, .70, .66), tohum=i, yon=60) for i, x in enumerate((690, 780, 870, 960))]; v = t-tHER-.62
        if v > 0: q = float(cik(v/.95)); x = 610+196*q; y = 742-20*abs(math.sin(min(v*7.5, 2*math.pi)))*math.exp(-3*v); yer_golge(K, k, x, 749, 9, 2.6, .75); top_(K, k, x, y-2, 9.4, x/9.4)      # boşalan yerde yalnız çocukların topu
        kosan(K, k, t)
    yk = float(sg(k[2], 4.6, 6.6))*(k[1] > 700)
    if yk > 0: F[:] = odak(F, 0, 0, -.6, 7., yk); F *= 1-.42*yk
    M_ = None
    if t > tSON-.02:
        M_ = zincir(K, k, t)
        if t < tATIS or k[1] > 700: F += .60*np.clip(F-cv2.GaussianBlur(F, (0, 0), 1.7*S), -.10, .12)      # büyütülmüş yüzlerin çizgisi keskinleşir
    if t > tATIS: koy(K, 'sH_sapka', *SAP, k, sc=.30, rot=-.10, ayna=True, golge=.5)
    F = bitis(K, kam_f, t, kf(t, [(tHER, .5), (tFIS, .2), (tDED, -.4)]), -.5, 1., lif=lif); F *= .05+.95*float(sg(t, tHER-.02, tHER+.12))
    if M_ is not None: mizrak_((F, np.zeros_like(F)), *M_)      # uçan mızrak keskin kalır
    return F
def zincir(K, k, t):
    """kulaktan kulağa: iğne ağızdan çıkar, komşunun kulağına girer. Döner: uçan mızrağın ekran yeri ya da None"""
    Y = {}; gel = float(cik((t-tSON+1.)/.5)); F, E = K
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
    """ağızdan sola fırlar, kareden çıkar; sunak planında sağ üstten girip şapkaya iner"""
    u = kis((t-tATIS)/(tSAP-tATIS)); a = ek2(KS, *bas); b = ek2(KE0, *MH)
    if u < .42: e = (u/.42)**1.6; return a[0]-(a[0]+420)*e, a[1]-46*e, math.pi+.10+.05*e, 13.5*KS[2]*(1+.8*e), 1., 0
    e = kis((u-.42)/.58); return 2080+(b[0]-2080)*e, b[1]-832*(1-e), math.atan2(71, -93), 50*KE0[2]*(1+.45*(1-e)), 1., 0
def mizrak_(K, x, y, yon, boy, a=1., isik=1.):
    """küçük altın mızrak, ucu (x,y)'de (1080p px), boy: ucun uzunluğu px"""
    if a <= .01: return
    F, E = K; c, s = math.cos(yon), math.sin(yon); q = lambda b, u: ((x+(b*c-u*s)*boy)*S, (y+(b*s+u*c)*boy)*S); sap = np.array([q(-.20, 0), q(-.7, 0), q(-1.45, 0)]); kn = min(boy, 260)
    for g, rk in ((.100, (.05, .07, .10)), (.062, ALTIN if isik else (.22, .50, .74)), (.018, (.75, .94, 1.) if isik else (.50, .80, .94))): cizgi(F, sap, g*kn*S, rk, a, E=E if g == .062 and isik else None)
    U = egri(np.array([q(0, 0), q(-.15, .085), q(-.30, .012), q(-.30, -.012), q(-.15, -.085), q(0, 0)]), 40); V.Y.poly(F, None, U, (.05, .07, .10), a, max(1., .022*kn*S)); V.Y.poly(F, None, U, (.46, .80, .97) if isik else (.24, .54, .78), a); V.Y.poly(F, None, np.array([q(-.02, 0), q(-.15, .02), q(-.28, 0), q(-.15, -.055)]), (.80, .96, 1.) if isik else (.56, .84, .96), a)
    if isik: isik_noktasi(F, x-.12*boy*c, y-.12*boy*s, 16, .5*a)
# ====================================================== H05: boş sunak, konuşacak olan, donma
#   ad, ayak x, ayak y, ölçek, aynalı (sağa bakar) mı, geliş sırası, ton
SON = [('l_kisi_07', 578, 596, .235, False, 4, .72), ('l_kisi_18', 616, 604, .235, True, 5, .78), ('YANDAKI', 345, 604, .243, False, 0, .95), ('KONUSAN', 448, 611, .245, False, 2, 1.04), ('GENC', 0, 0, .50, False, 3, 1.10)]
GENYER = (526, 428); GEN = dict(sc=.50)      # genç adamın baş mili (dünya); portredeki Sinon, elleri çözülmüş
tKES = max(tOLM+.40, tKIM-.30); tKAY = max(tDON-.24, tHAK+.10); tYER = tDON+.21; tSN = tDEM+.12        # şapka sunaktan kayar; yere değer; başlar eğilir
def kam_e(t):
    y = [(tSAP, KE0), (tADA, (234, 430, 5.2), io), (tKES, (236, 432, 5.32), io), (tKES+.05, (393, 478, 3.86), kesme), (tDON, (396, 478, 3.94), io), (T1+.6, (397, 478, 3.98), io)]
    return sigdir(sal(yol(t, y), t, 1.6, 41, [(tSAP, 13.), (tYER, 4.)]))
def gel_(t, i): u = float(cik((t-(tKES-.12+.07*i))/.90)); return 230*(1-u), 6*abs(math.sin(t*10+i*1.3))*(1-u)
def genc(K, k, t, don):
    dx, zp = gel_(t, 3); kirp = max(0., 1-abs(don-.55)/.09) if don is not None else max(0., 1-abs(t-tKIM-.62)/.07); b = float(sg(t, tHAK-.10, tHAK+.16)); bk = (.34, .02) if don is not None else (-.95*(1-b)+.34*b, .35*(1-b)+.02*b)
    X, Y, sc = GENYER[0]+dx, GENYER[1]-zp, GEN['sc']; q = lambda px, py: (X+(px-1256)*sc, Y+(py-2008)*sc); sl = .03*math.sin(t*1.6)*(don is None); kw = dict(kam=k, sc=sc, ton=(1.06,)*3)
    koy(K, 'sH_sin_ceket', *q(1262, 2200), golge=.3, **kw); koy(K, 'sH_sin_kol_sol', *q(1140, 2196), rot=.50+sl, golge=.35, **kw); koy(K, 'sH_sin_kol_sag', *q(1390, 2188), rot=-.50-sl, golge=.35, **kw); koy(K, 'sH_sin_pel', *q(1256, 2008), golge=.35, **kw)      # eller çözük, iki yanında; bileklerinde ipin izi
    portre._koy(K, 'p_sinon_bas', portre.yuz_sinon(bk, kirp, 0., 0.), X, Y-.4*math.sin(t*1.7)*(don is None), k, sc, .02, dict(ton=(1.08,)*3, golge=.2))
def konusan(K, k, t, x, y, sc, zp):
    """konuşacak olur, konuşmaz: el göğse kadar kalkar (donmada yarıda), ağız kapalı; 'demedi'de el iner, baş eğilir"""
    ist = float(io((t-tCIK)/(tDON-tCIK+.10))); iner = float(sg(t, tDEM+.02, tDEM+.42)); q = dict(egil=-.03*ist*(1-iner)+.05*iner, zip_=zp); h = ist*(1-iner)
    yr = fig(K, 'sH_kisi_20', k, t, x, y, sc=sc, golge=.25, basad='l_kisi_20_bas', th=O.hash_('l_kisi_20'), bas_rot=-.05*ist-.15*iner, **q)[3]; mil = hp('sH_kol20').mil; ex, ey, r = yr((mil[0]+78, mil[1]+150-74*h)); koy(K, hp('sH_kol20', 4.1), ex, ey, k, sc=sc, rot=r+.62-.34*h, golge=.35, gx=4, gy=7, gb=6)      # söyleyemez: dudakları sıkılı, eli yarım kalkıp göğsünde kalır, gözü şapkada
def sapka_(K, k, t):
    """sunaktaki sahipsiz şapka: mızrakla titrer, fısıltı susunca kenara kayar, düşer; donmada havada asılı"""
    v = t-tSAP; w = .17*math.exp(-2.6*max(0., v))*math.cos(v*15.) if v > 0 else 0.; a = float(sg(t, tHAK-.45, tKAY))**1.4; w += -.05*a*math.sin(t*17)
    if t < tKAY: x, y, r = SAP[0]+26*a, SAP[1]+3*a, -.10-w+.42*a
    else:
        u = t-tKAY; g = min(1., u/(tYER-tKAY)); x, y, r = 258+30*g, 459+(592-459)*g*g-12*math.sin(math.pi*g), .32+2.25*g
        if u > tYER-tKAY: e = t-tYER; x += 14*float(cik(e/.6)); y = 592-15*abs(math.sin(min(e*9, math.pi)))*float(e < .36); r = 2.57+.55*float(cik(e/.5))
    if t >= tKAY-.1: yer_golge(K, k, x, 604, 24, 5, .65*float(sg(y, 470, 590)))
    koy(K, 'sH_sapka', x, y, k, sc=.30, rot=r, ayna=True, golge=.35)
def bos(t, don=None):                              # m_: konuşanın ağzının önüne düşen altın kaya koyulaşır, ağızdan çıkan bir şey gibi okunmasın
    k = kam_e(t); K = sahne(k, t, dal=.12); F, E = K; sn = 1-float(sg(t, tOLM-.05, tOLM+.5)); altar(K, k, t, 0.); gx, gy = ek_(k, 440, 446); m_ = np.clip(1.25-((xx-gx)/(44*k[2]*S))**2-((yy-gy)/(74*k[2]*S))**2, 0, 1)*np.clip(E[..., 0]*2.2, 0, 1)*float(k[1] > 460); F *= (1-.74*m_)[..., None]; E[..., 0] *= 1-m_; arka_ = [q for q in SON if q[6] < .85]; on_ = [q for q in SON if q[6] >= .85]
    def biri(q):
        ad, x, y, sc, m, i, tn = q
        if t < tKES+.02: return
        if ad == 'GENC': return genc(K, k, t, don)
        dx, zp = gel_(t, i); yer_golge(K, k, x+dx, y, 34*sc/.3, 6*sc/.3, .6)
        if ad == 'KONUSAN': return konusan(K, k, t, x+dx, y, sc, zp)
        if ad == 'YANDAKI':                            # sırtı dönük, elleri arkasında kenetli; başı önce şapkada, sonra konuşacak olanda
            u = float(sg(t, tHAK+.34, tHAK+.56)); e = O.vur(t, tSN, .34, .10, .06); r = fig(K, 'l_kisi_13', k, t, x+dx, y, sc=sc, zip_=zp, golge=.22, ton=(tn,)*3, basad='yok', egil=.03*u*(1-e)); X_, Y_, a_ = r[3]((1222, 3128)); koy(K, 'l_kisi_23_bas', X_, Y_, k, sc=sc*.95, rot=a_-.10*math.sin(math.pi*u)+.15*e*(1 if u < .5 or e > .5 else -1), ayna=u > .5 and e < .5, ton=(tn,)*3, golge=.2); return
        u = float(sg(t, tHAK+.34, tHAK+.56)) if ad == 'l_kisi_23' else 0.; e = O.vur(t, tSN+.05*i, .34, .10, .06); fig(K, ad, k, t, x+dx, y, sc=sc, ayna=m, zip_=zp, golge=.22, ton=(tn,)*3, egil=(-.06*u*(1-e) if ad == 'l_kisi_23' else 0.), bas_ayna=u > .5 and e < .5, bas_rot=(-.10*math.sin(math.pi*u) if ad == 'l_kisi_23' else 0.)+(1 if m else -1)*.17*e)
    for q in arka_: biri(q)
    nokta_isik(F, k, SX, 452, 12, .34*sn*(.8+.2*math.sin(t*17)), (.06, .22, .95)); duman(K, k, SX-6, 450, t, 100, 1, .95*float(1-sg(t, tOLM+.5, tKIM+.3)), 9., kop=float(sg(t, tOLM+.05, tKIM)), kal=1.5)
    for q in on_[:1]: biri(q)
    sapka_(K, k, t); toz_ = float(sg(t, tADA, tADA+.45)); v = t-tSAP
    if toz_ < 1: sx, sy = ek2(k, *MH); mizrak_(K, sx, sy, math.atan2(71, -93)+.12*math.exp(-4.2*max(0., v))*math.sin(v*52), 50*k[2], 1-toz_, 0)
    altin_toz(F, k, t)
    if t > tYER: O.toz(F, k, 294, 604, t, tYER, en=60, yuk=22, n=7, sure=.8, guc=.4, renk=(.60, .70, .66), tohum=4)
    for q in on_[1:]: biri(q)
    return bitis(K, None, t, kf(t, [(tONL, -.4), (tKIM, 0.), (T1, .35)]), -.5, .85, altin=.85, lif=.42)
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
    if t < tGS:
        F = sunak(t)
        if t < T0+.60: F = eri(onceki(), F, (t-T0+.02)/.62, 8, (0, 1))
    elif t < tKIY: F = karin(deniz_(t), t)
    elif t < tHER: F = kiyi(t)
    elif t < tSAP: F = kacis(t)
    else: F = bos(t, don)
    return bitir(F, int(t*30), ken=1.)
def _don():                                           # donmuş karede genç adamın yüz ortası ve yüz eni (1080p px)
    dx, zp = gel_(tDON, 3); sc = GEN['sc']; x, y = nokta('p_sinon_bas', (1212, 1949), GENYER[0]+dx, GENYER[1]-zp, .02, sc); k = kam_e(tDON); sx, sy = ek2(k, x, y); return round(sx), round(sy), round(90*sc*k[2])
def __getattr__(ad):                                  # DON_YUZ ilk istendiğinde hesaplanır (parça yükler)
    if ad == 'DON_YUZ': return _don()
    raise AttributeError(ad)
