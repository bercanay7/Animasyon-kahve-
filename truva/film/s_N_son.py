"""N04: kral. "bizdensin" derken bize bakar; sunağının ateşi kesilir, minesi çatlar, pul pul dökülür, altı siyahtır; asası devrilir, sarığı taşa düşer. adı kalır.
Sabah: K02'de kara gemilerin süzüldüğü koy. kendi kaftanıyla ıslak kumda; dalga eteğine değer; sarığı köpüğün kenarında. "başsız": adının bir ucu düşer; "isimsiz": harfleri gevşer, kuma dökülür. kamera yaklaşmaz."""
from s_N_gece import *
from zaman import A
import sb_oynat as SB, oyun as O, s_N_pul as PUL
from s_N import t4, tBZD, tKEN, tOLD, tCAT, tPUL, tASA, tSARIK, tGOV, tKUM, tBSZ, tISM, tDOK, tDON5, DUSS
KAM1 = (960., 540., 1.)
def titrek(t, s=0): return 1+.10*gur(t, 5+s, 6.)+.05*gur(t, 9+s, 13.)
def zrf(t, t0, a, b, c): return sg(t, t0, t0+a)*(1-sg(t, t0+a+b, t0+a+b+c))
# ---------- ad şeridi ve harfleri
def ser_yer(t): u = io((t-tOLD-.95)/max(.5, tGOV+.30-tOLD-.95)); return 1010+120*u, 182+18*u, 800-205*u      # şeridin ekrandaki yeri ve eni (1080p): kralın üstünden kumsala; gövdenin üstünde, denizin önünde asılı durur, yakayı örtmez
def ser_rot(t): return .01*math.sin(t*.8)+.085*O.vur(t, tBSZ+.05, .26, 0, .45)      # "Başsız": şeridin bir ucu düşer
def ser_koy(K, t, dus=None): x, y, en = ser_yer(t); SB.ad_seridi(K, KAM1, x, y+4*math.sin(t*.9), en/96., ser_rot(t), dus)
def serit_dus(t): return {i: (float(kis((t-tDOK-a)/.62)), x, y-20*math.exp(-9*max(0, t-tDOK-a-.62))*abs(math.sin(13*max(0, t-tDOK-a-.62))), r) for i, (a, x, y, r) in DUSS.items() if t > tDOK+a}
def harfler(K, t, D, sol=1.):
    """"isimsiz": harfler yerinde gevşer; sonra tek tek düşer, irileşir, siyahtan parlak altına döner, konunca bir kez seker. sol: yerdekilerin görünürlüğü"""
    X, Y, en = ser_yer(t); Y += 4*math.sin(t*.9); s = parca('s_serit_priamvs'); sc = en/96.; rt = ser_rot(t); c, n = math.cos(rt), math.sin(rt); g = float(sg(t, tISM, tISM+.6))
    for i in range(1, 8):
        u, xs, ys, rs = D.get(i, (0., 0., 0., 0.)); p = parca(f's_harf_{i}'); dx, dy = (p.mil[0]-s.mil[0])*sc, (p.mil[1]-s.mil[1])*sc; hx, hy = X+dx*c-dy*n, Y+dx*n+dy*c+9*g*abs(math.sin(t*4.6+i*1.3)); j = rt+g*.24*math.sin(t*(6.5+i*.6)+i*2.1)
        if u <= 0: koy(K, p, hx, hy, KAM1, sc, j)
        else: koy(K, p, hx+(xs-hx)*u, hy+(ys-hy)*u*u, KAM1, sc*(1+.42*u), j+(rs-j)*u, golge=.95*min(1, u*3)*sol, gx=4, gy=7, gb=5, a=sol if u >= 1 else 1., dolu=((.62, .88, 1.04), float(sg(u, .03, .5))))
YOK = lambda D: {i: (1., 0, 9000, 0) for i in D}
# ---------- kral ve sunağı
KX, KY, KB = 640., 560., 620.; KSC = KB/284.; SUN = 948.  # portrenin yeri, boyu; sunağın üst yüzü
def ek_yer(P, n=0., bas=0.):
    """portre levha biriminden ekrana (başla birlikte)"""
    r, dx, dy = portre._donus('priamos', bas); r += .006*n; c, s = math.cos(r), math.sin(r); u, v = P[0]-893, P[1]-1992; X, Y = 893+dx+u*c-v*s, 1992+dy-1.1*n+u*s+v*c; return KX+(X-912)*KSC, KY+(Y-1905)*KSC, r
def duman_ip(F, t, t0, x, y):
    for i in range(4):
        v = (t-t0-.05*i)/1.5
        if 0 < v < 1: q = np.linspace(0, 1, 26); P = np.stack([x+(i-1.5)*13+26*q*np.sin(q*6+i*1.9+t*1.4), y-(40+330*v)*q-10], 1)*S; cizgi(F, P, np.linspace(2.6, 8., 26)*S*(.6+v), (.44, .40, .40), .30*(1-v), uc=(.15, .1))
def kral(t):
    a = float(sg(t, t4-.30, t4+.20)); K = kara(); F, E = K; yan = 1-float(sg(t, tOLD+.03, tOLD+.10)); fl = titrek(t, 2); n = math.sin(2*math.pi*t/3.6)*yan; kor_ = float(sg(t, tKEN-.1, tKEN+.4)); X = xx/S
    F[:] = np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]*(.45+.55*yan); isig = np.exp(-(((X-1430)/760)**2+((yy/S-720)/620)**2))*fl*yan*(.55+.45*kor_); F += isig[..., None]*np.array((.010, .045, .125), f32)
    ag = max(O.zarf(t, tBZD+q, .05, .05, .09) for q in (.02, .22, .42))*.55; b = O.gec(t, [(t4-1, (.55, .05)), (tBZD-.16, (0., .08)), (tKEN-.02, (.95, .10)), (tCAT-.02, (.5, 1.))], .15, 0, .05); bs = .55*O.gec(t, [(t4-1, 0.), (tKEN+.02, .5), (tCAT, 1.)], .3, .05, .05)
    if t < tPUL+1.7:
        G = kara(); portre._kur(G, 'priamos', [('sN_kral_govde', None, (893, 1992-1.7*n), 0., {}), portre._bas('priamos', 'sN_kral_bas', portre.yuz_priamos(b, max(O.zarf(t, tBZD+.80, .06, .02, .10), .8*float(sg(t, tCAT+.22, tCAT+.40))), ag, 0., 1., 0.), bs, n, None)], KX, KY, KB, None, 0., False, {}); al = np.clip(G[0].max(2)*16, 0, 1); isikla(G, t, .45, -.4, guc=1., altin=1., cam=0.)
        L = np.array((.90, .84, .82), f32)*(1-.35*kor_*yan)+(np.clip((X-260)/760, 0, 1.15)*(.35+.65*kor_)*fl*yan)[..., None]*np.array((.10, .46, 1.02), f32); A_ = G[0]*L; PUL.dok(F, A_, al, t, tPUL, tCAT, merkez=(760, 660), sure=.52, isk=.62+.38*yan)
    tut = L if t < tPUL+1.7 else np.array((.66, .60, .58), f32); w = t-(tASA-.52); th = -1.133*gir(kis(w/.52))**.8; wb = t-tASA; th += .05*math.exp(-9*wb)*abs(math.sin(17*wb)) if wb > 0 else 0.; q = kara(); ax, ay_ = KX+(835-912)*KSC+50*kis(w/.52), KY+(1977-1905)*KSC; ay_ += (SUN-22-ay_)*kis(w/.52)-1.7*n*KSC*(w < 0); ca, sa = math.cos(th)*KSC, math.sin(th)*KSC
    koy(q, 'sF2_asa2', ax+70*ca-173*sa, ay_+70*sa+173*ca, KAM1, KSC, rot=th, maske=np.clip(SUN+1+15*kis((w-.34)/.18)-yy/S, 0, 1))      # nar başlı asa (F2'nin parçası, bütün filmde aynı) ortasından döner, taşa boylu boyunca düşer
    alq = np.clip(q[0].max(2)*16, 0, 1)[..., None]; asa_, asa_al = q[0]*tut, alq
    if w <= 0: F *= 1-asa_al; F += asa_*asa_al
    s_ = kara(); koy(s_, 'sN_sunak', 960, SUN-18, KAM1, 1.16); al_ = np.clip(s_[0].max(2)*16, 0, 1)[..., None]; Ls = np.array((.72, .64, .60), f32)*(.55+.65*(1-yan))+(np.exp(-((X-1400)/640)**2)*fl*yan)[..., None]*np.array((.10, .62, 1.55), f32); F *= 1-al_; F += s_[0]*Ls*al_      # sunak
    if w > 0: go = cv2.GaussianBlur(asa_al[..., 0], (0, 0), 5*S)*kis(w/.52); F *= 1-.6*np.roll(go, int(9*S), 0)[..., None]*al_; F *= 1-asa_al; F += asa_*asa_al
    if yan > .02: ates.hale(K, KAM1, 1432, SUN-78, 150, .55*yan*fl); [ates.mesale(K, KAM1, 1432+dx, SUN-6, t+dx*.01, boy=b_*(.3+.7*yan), a=yan, isik=0., tohum=th_) for dx, b_, th_ in ((-52, 120, 3), (46, 134, 7), (0, 205, 4))]
    else: duman_ip(F, t, tOLD+.05, 1432, SUN-4)
    # sarık: bir an havada kalır, düşer, seker, yuvarlanır
    tD = tSARIK-.40; w = t-tD; gx, gy, r = ek_yer((915.7, 1822.8), n, bs); yb = SUN-162.
    if w > 0:
        u = kis(w/.40); wy = t-tSARIK; gy = gy+(yb-gy)*u*u if wy <= 0 else yb-(46*math.exp(-3.2*wy)*abs(math.sin(math.pi*wy/.30)) if wy < .9 else 0.); yu = 1-math.exp(-2.6*max(0, wy)); gx += 26*u+190*yu; r += .10*u+.52*yu+.10*math.sin(wy*5)*math.exp(-2.2*wy)*(wy > 0)
        rx = 165*S; m = np.exp(-(((xx-gx*S)/rx)**2+((yy-(SUN+3)*S)/(20*S))**2)*1.2)*(.25+.65*u*u)*(1-.5*kis((yb-gy)/60)); F *= (1-m)[..., None]
    q = kara(); koy(q, 'sN_sarik', gx, gy, KAM1, KSC, rot=r); alq = np.clip(q[0].max(2)*16, 0, 1)[..., None]
    if w > 0: D = kara(); koy(D, 'sN_sarik', gx, gy, KAM1, KSC, rot=r, dolu=((1., 1., 1.), 1.)); alq = np.maximum(alq, np.clip(D[0][..., :1], 0, 1)*kis(w/.12))      # düşerken içinin karası taşı göstermesin
    F *= 1-alq; F += q[0]*(np.array((.84, .78, .76), f32)*(1+.42*(1-yan))+(np.clip((X-gx+270)/520, 0, 1.1)*fl*yan*(.35+.65*kor_))[..., None]*np.array((.10, .46, 1.02), f32))*alq
    q = kara(); ser_koy(q, t); alq = np.clip(q[0].max(2)*16, 0, 1)[..., None]; F *= 1-alq*a; F += q[0]*alq*(.86+.14*yan)      # adı kalır
    F *= a; E *= a; return K
# ---------- kıyı
KAMK = (852., 420., 2.7); KIYI = [(860, 324), (800, 369), (764, 398), (751, 414.5), (782, 429), (836, 438), (909, 443.6), (981, 447), (1036, 449)]
PX = lambda x, y: ((x-960)/2.7+852., (y-540)/2.7+420.)   # ekran pikselinden (kamera durağan) dünyaya
BED = (1066., 596.)                                      # bedenin ortası (ekran)
def kumsal(t):
    a, b = el(t, 1.0, 21); X, Y, z = k = (KAMK[0]+a/KAMK[2], KAMK[1]+b/KAMK[2], KAMK[2]); K = levha('178r_z').ciz(k); dz = _deniz(KAMK); dalga(K, k, t, dz, 1.3, 90., .30); F, E = K; L = (F @ np.array([.114, .587, .299], f32))[..., None]; ex, ey = xx/S+a, yy/S+b
    F[:] = L+(F-L)*.74; F *= np.array((1.30, 1.22, 1.16), f32); F += (dz*(.04+.035*np.sin((yy/S)*.17+np.sin(xx/S*.011+t*.5)*2+t*1.1)))[..., None]*np.array((1., .95, .9), f32)
    gun = np.exp(-(((ex-1060)/760)**2+((ey-690)/190)**2))*(1-dz); F *= 1+(.80*gun-.42*np.exp(-((ey-850)/80)**2)*(1-gun*.6))[..., None]                      # bedenin çevresindeki ıslak kum ışığı tutar; harflerin düşeceği yer koyu
    vur_ = float(zrf(t, tKUM+.05, .95, .15, 1.9)); hat = lambda o: egri(np.array(KIYI, np.float64)+np.array((.75, -1.))*o*np.linspace(1., .55, len(KIYI))[:, None], 90)
    for j in range(4): P = hat(1.5+5.5*j+3.4*math.sin(t*1.25-j*.85)); P = P+np.stack([0*P[:, 0], .9*np.sin(np.linspace(0, 26, len(P))+t*1.6+j*2)], 1); cizgi(F, (P-(X, Y))*z*S+(W/2, H/2), (2.6-.4*j)*S, (.93, .92, .92), .62-.13*j, uc=(.1, .1))      # kıyıya vuran köpük
    # beden: alt kenarı kuma gömülü (siluetin alt şeridini kum örter), altında temas karanlığı, kenarında kabarık kum
    q = kara(); koy(q, 'sN_beden', BED[0]-a, BED[1]-b, KAM1, 1.); D = kara(); koy(D, 'sN_beden', BED[0]-a, BED[1]-b, KAM1, 1., dolu=((1., 1., 1.), 1.)); al = np.clip(D[0][..., 0], 0, 1); kay = lambda i, dy: cv2.warpAffine(i, np.array([[1, 0, 0], [0, 1, dy*S]], f32), (W, H)); gom_ = (30+9*np.sin(ex*.021+1.)+5*np.sin(ex*.063))*np.clip((ex-735)/90, 0, 1); yuk_ = al.copy()      # kol ve el kumun üstünde, gövde gömülü
    F *= (1-.80*np.clip(cv2.GaussianBlur(kay(al, 12), (0, 0), 8*S)*1.25, 0, 1))[..., None]      # koyu temas gölgesi
    va = al > .5; alt_ = np.where(va.any(0), H-1-np.argmax(va[::-1], 0), 0).astype(f32)[None]; alt_ = cv2.GaussianBlur(np.maximum(alt_, 1), (0, 0), 16*S)[0]/S; yuk_ = al*np.clip((alt_[None]-gom_-yy/S)*S*np.where(ex > 735, 1., 0.)+np.where(ex > 735, .5, 1.), 0, 1)      # kum çizgisi: gövdenin alt kenarını izler
    F *= (1-.62*np.clip(cv2.GaussianBlur(np.maximum(kay(al, 10), al), (0, 0), 13*S)*1.15, 0, 1)*(1-dz*.4))[..., None]; ic = cv2.GaussianBlur(al, (0, 0), 24*S); isk = .80+.55*np.clip((740-ey)/330, 0, 1); C = q[0]*isk[..., None]*np.array((1.22, 1.16, 1.12), f32)*(1-.45*np.clip(1-(yuk_-kay(yuk_, -20))*0-np.clip(kay(yuk_, -26), 0, 1), 0, 1))[..., None]; yuk_ = cv2.GaussianBlur(yuk_, (0, 0), .7*max(.7, S)); sil = np.clip(yuk_-kay(yuk_, 4), 0, 1); F *= (1-yuk_)[..., None]; F += C*(yuk_/np.maximum(al, .02)*(al > .02))[..., None]*1.+(sil*.5)[..., None]*np.array((1.0, .97, .94), f32); E[..., 0] *= 1-yuk_
    ke = np.clip(kay(yuk_, 5)-yuk_, 0, 1)*al; F *= (1-.55*ke)[..., None]; ke2 = np.clip(kay(yuk_, 9)-kay(yuk_, 5), 0, 1); F += (ke2*.55)[..., None]*np.array((.30, .46, .56), f32)      # kumun bedene yaslandığı çizgi
    # su eteğine değer: sağdan gelen ince film ve köpüğü
    g_ = .30+.70*vur_+.05*math.sin(t*1.3); xk = lambda y: 1905-(300*g_+90)*np.exp(-((y-716)/128.)**2)-150*g_*np.exp(-((y-806)/62.)**2)+15*np.sin(y*.045+t*1.1)+6*np.sin(y*.12-t*.8); su = np.clip((ex-xk(ey))/6+.5, 0, 1)*np.clip((ey-606)/40, 0, 1)*np.clip((880-ey)/60, 0, 1); F *= (1-.52*su)[..., None]; F += (su*(.31+.07*np.sin(ey*.22+ex*.012+t*2.)))[..., None]*np.array((.92, .85, .80), f32)
    y = np.linspace(622, 866, 70); P = np.stack([xk(y)-a, y-b], 1)*S; cizgi(F, P, 5.*S, (.96, .95, .95), .85, uc=(.1, .1)); cizgi(F, P+(9*S, 0), 2.*S, (.90, .88, .88), .5, uc=(.1, .1))
    # sarığı yakanın bir karış ötesinde, kuma oturmuş; içi boş yakaya dönük
    sx_, sy_ = 398., 668.; F *= (1-.55*np.exp(-(((ex-sx_-6)/150)**2+((ey-sy_-62)/30)**2)))[..., None]; F *= (1-.6*np.exp(-(((ex-sx_)/118)**2+((ey-sy_-58)/15)**2)))[..., None]; koy(K, 'sN_sarik', *PX(sx_-a, sy_-b), KAMK, .66*KSC/2.7, rot=-.34, ton=(1.12, 1.08, 1.05), maske=np.clip((sy_+60+4*np.sin(ex*.05)-ey)*S, 0, 1).astype(f32))
    F += (np.exp(-((yy/S-300)/120)**2)*(.09+.05*np.sin(xx/S*.004+t*.25+np.sin(yy/S*.02)*.8)))[..., None]*np.array((1., .97, .93), f32); return K      # denizden gelen sis
@functools.lru_cache(4)
def _deniz(k): X, Y, z = k; m = np.zeros((H, W), np.uint8); P = np.array(KIYI+[(1012, 440), (1000, 396), (1002, 350), (1040, 286), (1064, 261), (1090, 330), (1110, 364), (1250, 440), (1250, 214), (780, 214), (850, 262), (872, 300)], np.float64); cv2.fillPoly(m, [np.round(((P-(X, Y))*z*S+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), 2.5*S)
def ad_kare(t):
    """kraldan kıyıya; harfler dökülür. şerit hiç kaybolmaz: N05'te aynı şerit bize yaklaşır (s_N_serit.gecis)"""
    g = float(sg(t, tGOV-.06, tGOV+.40))
    if g <= 0: return kral(t)
    son = 1-float(sg(t, tDON5-.40, tDON5+.25)); K = kumsal(t); F, E = K; F *= son
    if g < 1: q = kral(t); F *= g; F += q[0]*(1-g)
    if t < tISM: ser_koy(K, t)
    else: ser_koy(K, t, YOK(range(1, 8))) if t < tDON5 else None; harfler(K, t, serit_dus(t), son) if t < tDON5+.25 else None
    return K
