"""A: kaval. Karanlıkta cam cam yanan kavalcı; sonra notalardan doğan çocuklar; sonra renk gider."""
from ortak import *
def _portre(t, donuk=False):
    v = Vit(); v.koy(gokyuzu(14, 1960, 1120, KOBALT, 1, 46), 0, 0); v.kur = 9
    for x, y, r in ((60, 1000, 7), (330, 940, 8), (470, 1010, 9)): cali(v, x, 1090, 230-(x % 90), (ZUMRUT, YOSUN)[x % 4 == 2], r)
    for x, h, w in ((-10, 560, 62), (420, 640, 66), (560, 470, 56)): v.cam(egri([(x-w, 1100), (x-w, 1080-h+w), (x, 1080-h-30), (x+w, 1080-h+w), (x+w, 1100)], True, .3), ton(SUT, .8), 9, x); v.cz(egri([(x, 1080-h+20), (x+4, 1080)]), 5, a=120)
    with v.yer(KX, KY, .92): kiz(v)
    v.kur = 12; tt = 2.2 if donuk else t
    e = Z['A01']; g = (.55, .15)
    if not donuk: a = yumusak(t, sz('A01', 'Dinle')-.1, sz('A01', 'Dinle')+.15)*(1-yumusak(t, sz('A01', 'Sağdan')-.1, sz('A01', 'Sağdan')+.25)); g = (.55-.62*a, .15-.1*a)
    with v.yer(1085+18*math.sin(t*.6)*(not donuk), 438+792*1.5, 1.5): kavalci(v, tt, goz=g, ac=.2)
    return v
@bellek
def _yer(): 
    v = _portre(0, True); L, st, ce = parcalar(v); d = np.hypot((ce[:, 0]-1740)*1.0, (ce[:, 1]-610)*1.15); d[st[:, 4] < 6] = 9999; return L, d, ce
def A1(t):
    k = NOTA['k1']; yan = t < k[4]+.75
    if yan:
        L, d, ce = _yer(); e = [0, 190, 420, 640, 860, 1150]; g = np.zeros(len(d), f32)
        for i in range(5):
            if t >= k[i]: u = t-k[i]; m = (d >= e[i]) & (d < e[i+1]); g[m] = min(1., u/.06)*(1+1.3*math.exp(-u*5))
        g += .035*yumusak(t, k[1], k[4]); kz = (abs(ce[:, 0]-KX) < 90) & (abs(ce[:, 1]-700) < 170); g[kz] = np.maximum(g[kz], .30*yumusak(t, k[3], k[3]+.5)); g[0] = 0; v = _portre(0, True); s0 = parca_isik(L, g)
    else: v = _portre(t); s0 = np.full((PH//4, PW//4), .035, f32)
    X, Y = izgara(); d2 = np.hypot(X-1740, (Y-610)*1.15); y = 1080+1500*yumusak(t, k[4]+.7, k[4]+3.4); w = 1/(1+np.exp((d2-y)/90)); w = w*yumusak(t, k[4]+.3, k[4]+.75); sol = 1-.62*np.exp(-((X-60)/560)**2)
    return dict(v=v, sus=np.maximum(s0*(1-w*.0), w*sol), odak=[(1500, 380, 420, .5*yumusak(t, k[4], k[4]+1)), sagdan(t, 1.1)], E=1.2, kenar_=False)
T2 = Z['A02'][0]-.45; SURE = Z['A03'][1]+1.5-T2
def _dogum(i): return .5+i*.115
def A2(t):
    u = t-T2; v = Vit(); kay = 16*(u-4.5); sup = -300+2500*yumusak(t, Z['A03'][0]-.1, Z['A03'][1]+.9)       # rengin gittiği sınır
    def dunya_(rs):
        v.koy(gokyuzu(4 if not rs else 5, 2600, 780, KOBALT if not rs else 'C9D0CC', 1, 100, None if not rs else ('D4DAD2', 'C3CBC6', 'DDE2DA', 'B7C2C4')), -kay*.4-60, 0); v.koy(sokak(6, 3000, 742, .93*rs), -kay*.9-100, 0); v.koy(yer_(5, 3000, 735, 1090, .9*rs), -kay-90, 0)
    dunya_(0)
    if sup > -250:
        with v.icinde(cok([(-50, 0), (sup+90*math.sin(1), 0), (sup-60, 400), (sup+40, 800), (sup-40, 1080), (-50, 1080)])): dunya_(1)
    v.kur = 8
    with v.yer(KX-kay, KY-40, .92): kiz(v)
    px = 900+75*u+1000*yumusak(t, Z['A02'][1]-1.1, Z['A03'][0]+.7)
    K = []
    for i in range(130):
        b = _dogum(i); a = u-b
        if i > 46: b = 5.0+(i-47)*.028; a = u-b
        if a < 0: continue
        r = R_(i*7+3); y = 800+r.uniform(0, 210); s = .62+.42*(y-800)/210; hz = 250*r.uniform(.85, 1.25)
        if i <= 46:
            x0 = r.uniform(330, 860); bx, by = px+430*.72, 1000-640*.80
            if a < .62: q = a/.62; X_, Y_ = kar(bx, x0, q), kar(by, y-60, q*q)-1500*q*(1-q); K.append((y, 'd', X_, Y_, i, 1.)); continue
            x = x0+hz*.42*(a-.62)+700*max(0, u-(Z['A02'][1]-T2)-.2+r.uniform(-.3, .3))**1.35
            K.append((y, 'k', x, y, i, s*min(1., .3+esnek((a-.62)/.3)*.7)))
        else: K.append((y, 'k', -120+hz*3.1*a, y, i, s))
    K.append((948, 'p', px, 1000, 0, .80)); K.sort(key=lambda q: q[0])
    for y, ne, x, yy, i, s in K:
        if x > 2150 or x < -200: continue
        if ne == 'p':
            v.kur = 10
            with v.yer(x, yy, s): kavalci(v, t, yuru=t*5.2, ac=.5)
        elif ne == 'd': v.kur = 7; v.cam(elips(x, yy, 24, 27), COC[i % 10][0], 6, i)
        else:
            c = COC[(i*7) % 10]; v.kur = 7.5
            with v.yer(x, yy, s): kosan(v, t, *c[:3], tohum=i, etek=c[3], hiz=10+i % 3, yuzlu=s > .8 and i < 60)
    ren = yumusak(t, Z['A03'][0], Z['A03'][1]+1.)
    return dict(v=v, kay=kay, odak=[(1500, 330, 460, .6*(1-ren)), sagdan(t)], E=1.2-.12*ren, kenar_renk=0)
