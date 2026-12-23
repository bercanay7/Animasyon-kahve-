"""C sahnesinin kalabalığı: 156v ailesinden (k_, y_, c_) tam boy kesikleri ayakta, yürürken, koşarken, yukarı bakarken canlı tutan tek işlev.
  insan(K, kam, 'k_truvali_4', x, y, boy, t, kos=0..1, faz=, egil=, bas=, bak=, kirp=, ayna=, ton=, bul=)   (x,y) ayağın yeri, boy: dünya biriminde baştan ayağa boy
  gozleri k_goz ile boyananlar bak alır; y_ogul* oğlanların gözü burada boyanır (oglan_goz)"""
from motor import *
from k_goz import gozler, SAHIP, mls
import oyun as O
BACAK = {'k_truvali_1', 'k_truvali_2', 'k_truvali_4', 'k_truvali_5', 'k_truvali_7', 'k_truvali_8', 'y_seyirci_5', 'y_seyirci_6', 'y_kadin', 'y_adam_1', 'y_adam_2', 'y_genc', 'y_ogul1_ayakta', 'y_ogul2_ayakta', 'y_ogul1_govde', 'y_ogul2_govde'}
KAT = (0., .14, .30, .48, .64, .78, .93)
@functools.lru_cache(None)
def iskelet(ad):
    """[(yükseklik oranı, orta x, yarı en)] ayaktan başa; parçanın alfasından ölçülür"""
    p = parca(ad); k, R, _ = p.d[min(2, len(p.d)-1)]; a = R[..., 3].astype(f32)/255; ys = np.where(a.max(1) > .5)[0]; y0, y1 = ys[0], ys[-1]; L = []
    for u in KAT:
        y = y1-(y1-y0)*u; q = a[max(0, int(y-(y1-y0)*.035)):int(y+(y1-y0)*.035)+1].sum(0); c = (q*np.arange(len(q))).sum()/max(q.sum(), 1e-6); s = math.sqrt(max(1., (q*(np.arange(len(q))-c)**2).sum()/max(q.sum(), 1e-6))); L.append((u, c/k+p.x0, 1.25*s/k))
    return L, y1/k+p.y0, (y1-y0)/k
def kukla_(ad, t, egil=0., bas=0., kos=0., faz=0., nefes=1., otur=0.):
    """iğneler: ayak yerde, bel, göğüs, baş sırayla gecikir. kos: adım; faz: adımın yeri (radyan); otur: diz kırma 0..1"""
    L, yt, h = iskelet(ad); P, Q = [], []; X, Y = L[0][1], yt; oc, ou = L[0][1], 0.; bc = ad in BACAK
    for i, (u, cx, hw) in enumerate(L):
        th = egil*(.25+1.0*u)+kos*.055*math.sin(faz+.6-u*2.0)+bas*float(sg(u, .70, .86))+nefes*.007*gur(t, faz*.7+3, .8); dx, dy = cx-oc, -(u-ou)*h*(1-(.42*otur if u <= .5 else .06*otur)); c, s = math.cos(th), math.sin(th); X += dx*c-dy*s; Y += dx*s+dy*c; oc, ou = cx, u; sol = 1+(nefes*.012*math.sin(t*2.0+faz) if .5 < u < .8 else 0.)
        for j in (-1, 1):
            P.append((cx+j*hw, yt-u*h)); qx, qy = X+j*hw*c*sol, Y+j*hw*s
            if kos > 0 and i < 2:                       # ayaklar sırayla kalkar, etek savrulur
                w = 1. if i == 0 else .55; f = faz+(0 if j > 0 else math.pi)
                if bc: qx += kos*w*h*.055*math.sin(f); qy -= kos*w*h*.075*max(0., math.cos(f))
                else: qx += kos*w*h*.045*math.sin(faz-.5); qy -= kos*w*h*.030*max(0., math.cos(f))
            Q.append((qx, qy))
    return P, Q
OGLAN_GOZ = ((-23., 286., 9.4), (-8., 286., 9.4))
def oglan_goz(K, ad, kam, bak, kirp, x, y, sc, rot, ayna, kk, ac=1.):
    p = parca(ad); c, s = math.cos(rot), math.sin(rot); F = K[0]; X, Y, z = kam; q = sc*z
    for i, (gx, gy, en) in enumerate(OGLAN_GOZ):
        v, da = mls((gx, gy), *kk) if kk is not None else (np.array((gx, gy)), 0.); dx, dy = (v[0]-p.mil[0])*(-1 if ayna else 1)*sc, (v[1]-p.mil[1])*sc; wx, wy = x+dx*c-dy*s, y+dx*s+dy*c; ex, ey = (wx-X)*z+960, (wy-Y)*z+540
        if en*q < 3.5: continue
        r = rot+(-da if ayna else da); _leke(F, ex, ey-.4*q, en*q*.62, en*q*.50, (.835, .80, .815)); goz(K, ex, ey, en*q*1.02, bak, kirp, r, acik=.56*ac, ustkapak=(.835, .80, .815), cizgi_=.95, iris=(.20, .17, .17)); goz_kas(F, ex, ey, en*q, r, .0 if ac <= 1 else .10*(ac-1)/.3)
def _leke(F, x, y, rx, ry, renk):
    x, y, rx, ry = x*S, y*S, rx*S, ry*S; x0, y0, x1, y1 = max(0, int(x-rx*1.6)), max(0, int(y-ry*1.6)), min(W, int(x+rx*1.6)+2), min(H, int(y+ry*1.6)+2)
    if x1-x0 < 2 or y1-y0 < 2: return
    d = np.sqrt(((xx[y0:y1, x0:x1]-x)/rx)**2+((yy[y0:y1, x0:x1]-y)/ry)**2); m = np.clip((1.28-d)/.36, 0, 1)[..., None]; f = F[y0:y1, x0:x1]; f *= 1-m; f += m*np.asarray(renk, f32)
def goz_kas(F, x, y, en, rot, yuk=0.):
    c, s = math.cos(rot), math.sin(rot); v = np.linspace(-.62, .62, 14); P = np.stack([v, -.50-yuk-.13*np.cos(v*2.4)], 1)*en; cizgi(F, (np.stack([P[:, 0]*c-P[:, 1]*s+x, P[:, 0]*s+P[:, 1]*c+y], 1))*S, np.array([.05, .13, .12, .04]).repeat(4)[:14]*en*S+.5*S, (.10, .08, .09), .9, uc=(.4, .3))
def insan(K, kam, ad, x, y, boy, t, kos=0., faz=0., egil=0., bas=0., bak=None, kirp=None, ayna=False, ton=None, bul=0., golge=.35, zip_=0., sakal=0., nefes=1., otur=0., a=1., rot=0., ac=1., maske=None, sus=None):
    p = parca(ad); L, yt, h = iskelet(ad); sc = boy/h; X, Y, z = kam; q = sc*z
    ex, ey = (x-X)*z+960, (y-Y)*z+540; g = boy*z
    if ex < -g*.7 or ex > 1920+g*.7 or ey-g*1.25 > 1080 or ey < -30 or a <= 0: return None
    kk = kukla_(ad, t, egil*(-1 if ayna else 1), bas*(-1 if ayna else 1), kos, faz, nefes, otur) if g > 46 else None; mx, my = L[0][1], yt; y_ = y-zip_-(abs(math.sin(faz))*kos*boy*.030); ox, oy = (p.mil[0]-mx)*(-1 if ayna else 1)*sc, (p.mil[1]-my)*sc; c, s = math.cos(rot), math.sin(rot); px, py = x+ox*c-oy*s, y_+ox*s+oy*c
    gr = min(1.6, max(.25, g/420)); koy(K, p, px, py, kam, sc, rot, ayna=ayna, a=a, ton=ton, golge=golge, bul=bul, kukla=kk, gx=9*gr, gy=6*gr, gb=9*gr, maske=maske)
    if sakal > .02:
        s_ = parca('sC_sakal'); v, da = mls(s_.mil, *kk) if kk is not None else (np.array(s_.mil), 0.); dx, dy = (v[0]-p.mil[0])*(-1 if ayna else 1)*sc, (v[1]-p.mil[1])*sc; koy(K, s_, px+dx*c-dy*s, py+dx*s+dy*c, kam, sc, rot+(-da if ayna else da), sy=sakal, ayna=ayna, a=a, ton=ton, bul=bul, maske=maske)
    if g > 120 and bul < 2 and a > .5:
        if ad in SAHIP and (bak is not None or kirp is not None): gozler(K, ad, kam, bak, kirp or 0., px, py, sc, rot, ayna, kk)
        elif ad.startswith('y_ogul') and bak is not None: oglan_goz(K, ad, kam, bak, kirp or 0., px, py, sc, rot, ayna, kk, ac)
    if sus is not None: sus(K, kam, p, px, py, sc, rot, ayna, kk)
    return px, py, sc, kk
def nokta(ad, kk, P, px, py, sc, rot=0., ayna=False):
    """parçanın kendi noktası P şimdi dünyada nerede ve kaç radyan döndü"""
    p = parca(ad); v, da = mls(P, *kk) if kk is not None else (np.array(P, float), 0.); c, s = math.cos(rot), math.sin(rot); dx, dy = (v[0]-p.mil[0])*(-1 if ayna else 1)*sc, (v[1]-p.mil[1])*sc; return px+dx*c-dy*s, py+dx*s+dy*c, rot+(-da if ayna else da)
