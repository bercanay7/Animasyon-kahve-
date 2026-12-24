"""F2 (F11 "Biraz önce alay edenler şimdi ona acıyordu"): gözyaşı mine damlasıdır; içinde az önce gülen üç yüz baş aşağı durur.
  "şimdi"de damlanın kenarı halka olup açılır, aynı üç yüz bu kez doğrudur ve gözleri doludur; çocuk yaşını kendi eliyle siler"""
from motor import *
from zaman import A
import sys, oyun as O, masal as M, s_F_dinle as D, s_F2_sarilma as SA
tBI, tAL, tSI, tAC, tKR = A('F11'), A('F11@alay'), A('F11@şimdi'), A('F11@acıyordu'), A('F11@Kral'); tAG = A('F10')
tDM = min(tBI-.35, tAG+1.75); tVR = tSI-.06; f32 = np.float32
MX, MY = 960., 652.                                   # büyümüş damlanın ortası (1080p)
def boy_(t): return kf(t, [(tDM, 6.4), (tDM+.16, 13., gir), (tDM+.60, 322., io), (tVR-.10, 338., lambda u: u), (tVR, 350., gir)])
def kontur(R, n=260):                                 # gözyaşının kenarı: ucu sivri, altı dolgun (0,0: karnının ortası)
    a = np.linspace(0, 2*math.pi, n); x = np.sin(a)*np.abs(np.sin(a/2))**1.55/.692; y = -np.cos(a)*1.38-.38; return np.stack([x*R, -y*R*(-1)], 1)
@functools.lru_cache(1)
def taramalar(): r = np.random.default_rng(12); return r.uniform(.55, 1.05, 400), r.uniform(-.3, .3, 400), r.uniform(.6, 1.2, 400)
def cizgiler(F, t, guc):                              # damlayla düşerken yukarı kaçan altın çizgiler
    if guc <= 0: return
    r = np.random.default_rng(5)
    for i in range(34):
        x, h, v, f = r.uniform(20, 1900), r.uniform(60, 230), r.uniform(1500, 2700), r.uniform(0, 1); y = 1180-((t*v+f*1500) % 1500); d = kis(abs(x-MX)/330-.75); d > 0 and cizgi(F, np.array([(x*S, y*S), ((x+3)*S, (y+h*.5)*S), (x*S, (y+h)*S)]), max(.8, 2.2*S*r.uniform(.6, 1.4)), (.20, .46, .66), .55*guc*d, uc=(.1, 1.))
def ic_resim(t):                                      # damlanın içi: üç alaycı, kahkahanın ortasında
    K = M.zemin((960., 540., 1.), t, guc=.55, yildiz=0.); K[0][:] = K[0]*.55+np.array((.050, .040, .036), f32); D.dinleyen(K, t, .0, 1.12, bakis=(-.35, .5)); return isikla(K, t, -.7, -.2, guc=.6, altin=.8, cam=.3)[0]
def damla(K, x, y, R, t, sy=1., B=None):
    """mat mine damlası: siyah kontur, altın varak kenar, gravür taramaları; B: içindeki resim (baş aşağı girer)"""
    F, E = K; R_ = R*S; cx, cy = x*S, y*S
    if R_ < 14:                                       # küçükken sade
        C = kontur(R_); P = np.round((C*(1/sy**.5, sy)+(cx, cy))*16).astype(np.int32); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [P], 255, cv2.LINE_AA, 4); m = m.astype(f32)[..., None]/255; k = np.zeros((H, W), np.uint8); cv2.polylines(k, [P], True, 255, max(1, int(R_*.45)), cv2.LINE_AA, 4); k = k.astype(f32)[..., None]/255; F *= 1-.85*k; F *= 1-m; F += m*np.array((.30, .66, .92), f32); E *= 1-m; E += m*np.array((.8, .5, .5), f32); return K
    x0, y0, x1, y1 = int(cx-R_*1.35), int(cy-R_*2.0*sy), int(cx+R_*1.35)+1, int(cy+R_*1.35*sy)+1; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1); C = kontur(R_)*(1/sy**.5, sy)+(cx, cy); m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((C-(x0, y0))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5); u = R/338.; X_, Y_ = xx[y0:y1, x0:x1]-cx, yy[y0:y1, x0:x1]-cy; f, e = F[y0:y1, x0:x1], E[y0:y1, x0:x1]
    go = cv2.GaussianBlur(np.roll(m, (int(.05*R_), int(.03*R_)), (0, 1)).astype(f32)/255, (0, 0), .10*R_)[..., None]; f *= 1-.5*go
    kn = 1+.16*np.sin(np.arctan2(Y_, X_)*9+1.3)+.10*np.sin(np.arctan2(Y_, X_)*23); ink, alt = 7.*u*S*kn, 23*u*S          # konturun eli titrek
    a_m = m.astype(f32)[..., None]/255; f *= 1-a_m; f += a_m*np.array((.075, .060, .070), f32); e *= 1-a_m; e += a_m*np.array((0, .5, .5), f32); doku = gurultu_(y1-y0, x1-x0)
    nx, ny = X_/R_, Y_/R_; pm = np.clip((ny+.80)/.36, 0, 1); pm = pm*pm*(3-2*pm); i_ = np.clip(d-ink, 0, 1)
    al_ = np.array((.17, .385, .545), f32)*((.80+.34*np.clip(.5-nx*.9-ny*.18, 0, 1)+.16*doku)[..., None])        # mat altın varak
    ic = al_
    if B is not None:                                 # karnında baş aşağı yüzler; boynuna doğru altına karışır
        ol = 2.06/u/S; q = np.sqrt(nx**2+ny**2); bu = 1-.13*np.clip(1-q, 0, 1); sx = X_*bu*ol+955; sy_ = -(Y_-.31*R_)*bu*ol+430; b = cv2.remap(B, (sx*S).astype(f32), (sy_*S).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); pm = pm*np.clip((1075-sy_)/170, 0, 1); b = b*np.array((.90, .98, 1.05), f32)*(1.14-.24*np.clip(q-.5, 0, 1)[..., None])+np.array((.012, .02, .028), f32); ic = al_*(1-pm[..., None])+b*pm[..., None]
    f *= 1-i_[..., None]; f += ic*i_[..., None]
    ke = np.clip(d-ink, 0, 1)*np.clip(alt+ink-d, 0, 1)*pm; f *= 1-ke[..., None]; f += al_*1.12*ke[..., None]; se = np.clip(2.6*S*u-np.abs(d-ink-alt-1.5*S*u), 0, 1)*pm; f *= 1-.92*se[..., None]          # ince altın kenar ve iç kontur
    # gravür: boyunda enine kavisli taramalar, sağ kenarda içe kısa vuruşlar
    L_, k_, w_ = taramalar(); ph = (ny+.16*nx*nx/np.maximum(.12, .55+.3*ny+.4))/.0385+.10*np.sin(nx*9); j0 = np.floor(ph).astype(int) % 400; fr = ph-np.floor(ph)-.5; kl = (.10+.30*np.clip(nx*2.2+.45, 0, 1))*w_[j0]; bas_ = np.clip((nx+.34+.16*k_[j0])*7, 0, 1); t1 = np.clip((kl-np.abs(fr))*7, 0, 1)*bas_*(1-pm)*np.clip((d-ink-5*S*u)/(4*S*u), 0, 1)
    th = np.arctan2(Y_, X_); N = 170; n = (th+math.pi)/(2*math.pi)*N; j = np.clip(n.astype(int), 0, N-1); f2 = n-j-.5; gu = np.clip(np.cos(th-.55), 0, 1)**1.4; boy = 46*L_[j]*gu*u*S; din = d-ink-alt-3*S*u; t2 = (din > 0)*np.clip((boy-din)/(3*S), 0, 1)*np.clip((.34*w_[j]*np.clip(1-din/np.maximum(boy, 1e-3), 0, 1)**.6-np.abs(f2+k_[j]*.10))*8, 0, 1)*pm
    v = np.clip(t1*.86+t2*.88, 0, 1)[..., None]; f *= 1-v; f += v*np.array((.055, .050, .060), f32)
    e[..., 0] += .20*i_*(1-pm)*(1-v[..., 0]); return K
@functools.lru_cache(2)
def gurultu_b(): r = np.random.default_rng(4); a = cv2.resize(r.normal(0, 1, (90, 90)).astype(f32), (1400, 1400), interpolation=cv2.INTER_CUBIC); b = cv2.resize(r.normal(0, 1, (520, 520)).astype(f32), (1400, 1400), interpolation=cv2.INTER_LINEAR); return a*.5+b*.35
def gurultu_(h, w): return cv2.resize(gurultu_b(), (w, h), interpolation=cv2.INTER_AREA)
def dusus(t, aglayan_kare):
    """tDM..tVR: damla çeneden kopar, büyür; portre yukarıda kalır"""
    u = t-tDM; R = boy_(t); g = float(sg(t, tDM+.02, tDM+.40)); K = M.zemin((960., 540., 1.), t, guc=.55, yildiz=.4); F, E = K
    if g < 1: F0 = aglayan_kare(t, 1250*gir(kis((u-.03)/.42))); F *= g; F += F0*(1-g)
    cizgiler(F, t, float(sg(t, tDM+.15, tDM+.45))); x0, y0 = CENE(tDM); v = float(sg(t, tDM+.03, tDM+.52)); x, y = x0+(MX-x0)*v, y0+(MY-y0)*v+90*math.sin(math.pi*v)*(1-v); sy = 1+(.10*math.exp(-1.7*u)+.018)*math.sin(u*13)
    damla(K, x, y, R, t, sy, ic_resim(t) if R > 30 else None); return parla(isikla(K, t, -.3, -.5, guc=.7, altin=.95, cam=.35)[0], .84, 16, .35)
CENE = lambda t: (820., 900.)                         # gercek.py verir
def acima(t):
    """tVR'den sonra: üç yüz doğru, gözleri dolu"""
    a = float(sg(t, tVR+.02, tVR+.6)); is_ = 1.0+.45*math.exp(-5*max(0, t-tVR)); yk = 1.20+.10*kis((t-tVR)/1.7); dm = kis((t-tVR-.12)/.78)**.8*.72; sil = O.zarf(t, tAC-.10, .24, .42, .24); K = M.zemin((960., 540., 1.), t, guc=.42, yildiz=.3); F, E = K
    F += (np.exp(-(((uu+1.25)/.95)**2+((vv-.35)/1.1)**2))*.085*is_)[..., None]*np.array((.30, .72, 1.), f32); D.dinleyen(K, t, 2., is_, damla=dm*(1-kis((t-tAC-.24)/.12)), bakis=(-.85, .02), yaklas=yk)
    if sil > 0:                                       # çocuk yaşını kendi eliyle siler: bordo yen kendi omzundan gelir
        C = (930., 560.); X = lambda x, y: (C[0]+(x-C[0])*yk, C[1]+(y-C[1])*yk); gx, gy = X(*GZ); s = float(sg(t, tAC+.14, tAC+.46)); ux, uy = gx+22-40*s+150*(1-sil), gy+26-6*s+330*(1-sil); g_ = 1.35*is_*(1+.055*math.sin(t*6.7)); D.katman(K, lambda Q, ek: SA.el_koy(Q, 'sF2_els', (960., 540., 1.), ux, uy, 2.35*yk/1.25, .16-.10*s+.25*(1-sil), ayna=True, golge=0., **ek), g_, .47)
    return parla(isikla(K, t, -.75, -.1, guc=.55, altin=.8, cam=.35)[0], .78, 16, .34)
GZ = (854., 697.)                                     # çocuğun yanağındaki yaş (yaklas=1)
def acilis(t):
    """damlanın kenarı halka olup açılır: dışı karanlık, içi üç yüz"""
    F = acima(t); u = kis((t-tVR)/.34); R = 352+(1400-352)*(1-(1-u)**2.2)
    if u >= 1: return F
    K = M.zemin((960., 540., 1.), t, guc=.55, yildiz=.4); cizgiler(K[0], t, 1-u); G = isikla(K, t, -.3, -.5, guc=.7, altin=.95, cam=.35)[0]; r = np.sqrt((xx-MX*S)**2+(yy-MY*S)**2)/S; ti = np.arctan2(yy-MY*S, xx-MX*S); Rn = R*(1+.005*np.sin(ti*7+1)+.003*np.sin(ti*17)); m = np.clip((Rn-r)*S+.5, 0, 1)[..., None]; en = 34*(1-u)**.8+5; al = np.clip((Rn+en-r)*S+.5, 0, 1)*np.clip((r-Rn)*S+.5, 0, 1); si = np.clip((Rn+en+7-r)*S+.5, 0, 1)*np.clip((r-Rn+7)*S+.5, 0, 1); q = F*m+G*(1-m); q *= 1-.92*si[..., None]; q *= 1-al[..., None]; q += al[..., None]*np.array((.20, .46, .66), f32)*(1+.18*np.sin(ti*3-1))[..., None]*(1-.2*u)
    rg = np.random.default_rng(3)
    for i in range(16):                               # kenardan kopan altın zerreler
        a = i/16*2*math.pi+rg.uniform(-.15, .15); b = R+30+rg.uniform(20, 170)*u; x, y = (MX+math.cos(a)*b)*S, (MY+math.sin(a)*b+240*u*u)*S; z_ = rg.uniform(5, 13)*(1-.4*u)*S; cv2.circle(q, (int(x), int(y)), max(1, int(z_+2.5*S)), (.05, .05, .06), -1, cv2.LINE_AA); cv2.circle(q, (int(x), int(y)), max(1, int(z_)), (.28, .62, .88), -1, cv2.LINE_AA)
    return q
if __name__ == '__main__':
    from s_F2_bak import yaz, O_
    import s_F2_gercek as G
    CENE = G.cene
    def ag(t, kay): KK = G.MS.zemin((G.MS.EX, G.MS.EY, 1.), t); G.aglayan(KK, t, kay); return isikla(KK, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0]
    a = sys.argv[1:]; yaz([(v, bitir(dusus(float(v), ag) if float(v) < tVR else acilis(float(v)), int(float(v)*30))) for v in a[3:]], O_+a[0], int(a[1]), int(a[2])); print('tDM tVR tAC tKR', tDM, tVR, tAC, tKR)
