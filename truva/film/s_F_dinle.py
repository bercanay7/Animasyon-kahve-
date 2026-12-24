"""F: masalı dinleyen üç Truvalı (E sahnesinin alaycıları: sakallı 18, külahlı 04, taklitçi çocuk c1). Karanlıkta, masalın altın ışığı yüzlerine vurur.

  from s_F_dinle import dinleyen, dinle_plan
  dinleyen(K, t, hal, isik=1.)            K=(kare, ek) üstüne çizer; kamera yok, yerleşim ekranda sabittir (1080p birimi). Zemini sen verirsin: K=zemin(kam,t) ya da kara()
  F = dinle_plan(t, hal, isik=1.)         zemin + üç yüz + altın parıltısı: bitmiş BGR float kare; bitir(F, int(t*30)) ile yaz. İki ekip de bunu çağırırsa plan birebir aynı olur

  hal    0 alaycı sırıtış · 1 susmuş, dalmış · 2 gözü dolu. Ara değerler yumuşak geçer; önce çocuk değişir, sonra sakallı, en son külahlı (tam sayılarda üçü de yerindedir)
  isik   altının yüzlere vuruşu 0..1.3 (kendi titremesi var). 0'da yalnız lacivert karanlık
  damla  0..1: çocuğun gözünden inen tek yaş (hal 2'de; verilmezse yalnız dolu durur)
  bakis  (bx, by) ekranda -1..1: baktıkları yer. Hazır değeri sol önleri (masal orada); bize (0, 0)
  t0     planın başladığı an: verilirse sakallı t0+.35'te göz ucuyla çocuğa bakıp döner (yalnız hal 0'a yakınken)
  yaklas 1..1.35: üçüne birden ağır yaklaşma (kendi kameran yerine)
Yaşlar gerçektir (saydam), altın değil: altın gözyaşı yalnız Sinon'undur."""
from motor import *
import oyun as O, portre as P, s_E_yuz as Y
# ---------- kim nerede: yz yüz tarifi, gv gövde, by boynun gövdedeki yeri, (x, y) boynun ekran yeri, q px/birim, sb başın oranı, ga/ba ayna, d dönüş gecikmesi 0..1, rot duruş
UC = dict(kulah=dict(yz='04', gv='sF1_kulah', by='l_kisi_07_bas', x=505, y=610, q=4.05, sb=1., ga=0, ba=1, d=1., rot=-.02, tz=2.1),
          sakal=dict(yz='18', gv='l_kisi_18', by='l_kisi_18_bas', x=1405, y=600, q=3.30, sb=1., ga=1, ba=1, d=.5, rot=.03, tz=.4),
          cocuk=dict(yz='c1', gv='sF1_cocuk', by='x_kisi_01_bas', x=905, y=850, q=3.45, sb=1.12, ga=1, ba=1, d=0., rot=-.02, tz=3.7))
D_ = Y.DUZ
HAL = dict(sakal=({**D_, 'ac': .60, 'mut': .28, 'kas': .35, 'ic': -.10, 'ag': .34, 'gul': 1.}, {**D_, 'ac': .95, 'kas': .30, 'ic': .25, 'ag': .05, 'gul': -.05}, {**D_, 'ac': .90, 'kas': .15, 'ic': 1.05, 'ag': .08, 'gul': -.45}),
           kulah=({**D_, 'ac': .58, 'mut': .05, 'kas': .20, 'ic': -.45, 'ag': .10, 'gul': 1.}, {**D_, 'ac': 1.02, 'kas': .45, 'ic': .25, 'ag': .10, 'gul': -.05}, {**D_, 'ac': .92, 'kas': .20, 'ic': 1.15, 'ag': .05, 'gul': -.60}),
           cocuk=({**D_, 'ac': .45, 'mut': .45, 'kas': .45, 'ag': .55, 'gul': 1.}, {**D_, 'ac': 1.12, 'kas': .50, 'ic': .20, 'ag': .16, 'gul': -.05}, {**D_, 'ac': 1.02, 'kas': .25, 'ic': 1.15, 'ag': .12, 'gul': -.70}))
def _hal(ad, hal):
    """kişinin ifadesi: ara değerde gecikmeli (d), tam sayıda tam yerinde"""
    hal = kis(hal, 0., 2.); i = min(1, int(hal)); u = kis((hal-i)*1.7-.7*UC[ad]['d']); u = u*u*(3-2*u); a, b = HAL[ad][i], HAL[ad][i+1]; return {k: a[k]+(b[k]-a[k])*u for k in a}, i+u
# ---------- çocuğun gövdesi: E'deki kolları havada; burada omuzdan kesilir (bir kez üretilir: python s_F_dinle.py parca)
def _parca():
    im = cv2.imread(f'{KLASOR}/x_kisi_01.png', -1).astype(f32); j = json.load(open(f'{KLASOR}/x_kisi_01.json')); k = j['olcek']; h, w = im.shape[:2]
    G = [(172, 52), (158, 62), (146, 74), (137, 92), (133, 120), (133, 150), (138, 182), (143, 214), (136, 260), (120, 330), (110, 420), (300, 420), (296, 330), (284, 262), (280, 214), (288, 182), (293, 150), (294, 118), (289, 92), (280, 76), (264, 66), (250, 60), (250, 30), (172, 30)]
    m = np.zeros((h, w), np.uint8); q = np.round(np.array(P.egri(G+G[:1], 220))*k*16).astype(np.int32); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; d = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/k; yy_ = np.arange(h, dtype=f32)[:, None]/k; kn = np.clip(1.6-d, 0, 1)*(yy_ > 64)
    im[..., :3] = im[..., :3]*(1-kn[..., None]*.9)+np.array((24, 17, 22), f32)*kn[..., None]*.9; im[..., 3] *= m; im = im[:int(420*k)]; cv2.imwrite(f'{KLASOR}/sF1_cocuk.png', np.clip(im+.5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump(dict(olcek=k, x0=j['x0'], y0=j['y0'], mil=[1351., 3073.], kaynak='x_kisi_01'), open(f'{KLASOR}/sF1_cocuk.json', 'w')); print('sF1_cocuk', im.shape)
    # külahlının omzu: levha parçasının dolgusunda basamak basamak görünen yerler çevresinin rengi ve kumaşın kendi dokusuyla kapanır
    im = cv2.imread(f'{KLASOR}/l_kisi_07.png', -1)[:1500].astype(f32); j = json.load(open(f'{KLASOR}/l_kisi_07.json')); h, w = im.shape[:2]; m = np.zeros((h, w), f32)
    for x0, y0, x1, y1 in ((425, 318, 535, 425), (485, 215, 605, 325), (585, 95, 672, 215), (655, 40, 722, 118), (335, 125, 432, 236), (405, 415, 470, 475), (290, 255, 345, 305), (545, 95, 610, 165)): m[y0:y1, x0:x1] = 1
    al = im[..., 3]/255; yum = cv2.GaussianBlur(m, (0, 0), 9); m2 = np.clip(yum*1.9, 0, 1); g = (1-np.clip(yum*4, 0, 1))*(al > .9); b = lambda q: cv2.GaussianBlur(q, (0, 0), 26); alc = b(im[..., :3]*g[..., None])/(b(g)[..., None]+1e-4); in_ = im[..., :3]-cv2.GaussianBlur(im[..., :3], (0, 0), 14); D = np.zeros_like(in_); r = np.random.default_rng(5)
    kay = in_[470:640, 285:400]; D = np.tile(np.vstack([np.hstack([kay, kay[:, ::-1]]), np.hstack([kay[::-1], kay[::-1, ::-1]])]), (h//340+1, w//230+1, 1))[:h, :w]; im[..., :3] = im[..., :3]*(1-m2[..., None])+(alc+D*.75)*m2[..., None]; yy_, xx_ = np.mgrid[0:h, 0:w].astype(f32); kr = np.clip((im[..., 0]-88)/60, 0, 1)*np.clip(1-((xx_-178)/85)**4-((yy_-515)/250)**4, 0, 1)**.5; kr = cv2.GaussianBlur(kr, (0, 0), 3)[..., None]; im[..., :3] = im[..., :3]*(1-kr*np.array((.62, .46, .36), f32)); cv2.imwrite(f'{KLASOR}/sF1_kulah.png', np.clip(im+.5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump(dict(olcek=j['olcek'], x0=j['x0'], y0=j['y0'], mil=j['mil'], kaynak='l_kisi_07'), open(f'{KLASOR}/sF1_kulah.json', 'w')); print('sF1_kulah', im.shape)
# ---------- dolan göz: alt kapağın üstünde titreyen su, kızaran kenar; damla: yanaktan inen tek yaş
SU, KIZ = P.B3(.97, .965, .955), P.B3(.44, .40, .70)
@functools.lru_cache(60)
def _yasli(no, i, anahtar, dolu, damla, tit):
    b = Y._yuz(no, i, anahtar); k, R, E = b.d[0]; R, E = R.astype(f32), E.astype(f32); t_ = Y.T[no]; f = dict(zip(Y.DUZ, [v/20 for v in anahtar])); ac = f['ac']; yon = t_['yon']; d = dolu/20.; aci = float(sg(ac, .18, .62))
    for j, (ex, ey, ew, ea) in enumerate(t_['goz']):
        e1, e2 = np.array((math.cos(ea), math.sin(ea))), np.array((-math.sin(ea), math.cos(ea))); L = lambda u, v: np.array((ex, ey))+ew*(np.multiply.outer(np.atleast_1d(u), e1)+np.multiply.outer(np.atleast_1d(v), e2)); s = 1 if j == 0 else -1; dis = -yon*s; u = np.linspace(-.44, .44, 25); bb = np.cos(u*math.pi)**.8; kay = .07*u*dis; alt = .185*ac*bb+kay; S_ = P.Yuzey(b, k, (ex-ew*.8, ey-ew*.6, ex+ew*.8, ey+ew*.9), 3); g = lambda m, y: cv2.GaussianBlur(S_.kucult(m), (0, 0), max(.4, y*k))
        P.sur(R, E, S_, g(S_.cizgi(L(u, alt+.045), ew*.075*np.interp(u, (-.44, 0, .44), (.4, 1, .5))), .02*ew), KIZ, .62*d)                 # kızaran alt kapak
        su = .115*d*aci*(1+.10*math.sin(tit*.9+j)); aci < .02 or P.sur(R, E, S_, g(S_.alan(np.vstack([L(u, alt-su*bb**.7), L(u, alt+.012)[::-1]])), .012*ew), SU, .60*d)
        for x_, r_, a_ in ((-.17, .042, 1.), (.02, .026, .8), (.20, .034, .95)) if aci > .3 else (): q = L(x_+.012*math.sin(tit*1.3+x_*9), float(np.interp(x_, u, alt))-su*.55)[0]; P.sur(R, E, S_, g(S_.elips(*q, ew*r_*1.5, ew*r_*.85, math.degrees(ea)), .006*ew), P.B3(1., 1., 1.), a_*d*aci)
        q = L(.12*dis, -.10*ac)[0]; aci < .3 or P.sur(R, E, S_, g(S_.elips(*q, ew*.040, ew*.050), .006*ew), P.B3(1., 1., 1.), .85*d)                       # bebekte ikinci parıltı: ıslak göz
    if damla > 0:
        ex, ey, ew, ea = t_['goz'][0]; u = damla/20.; dy = ew*(.22+1.75*u**1.25); x0 = ex+ew*(.10*yon-.16*yon*u); y0 = ey+dy; r = ew*(.085+.050*min(1, u*3)); S_ = P.Yuzey(b, k, (ex-ew, ey, ex+ew, ey+ew*2.6), 3); g = lambda m, y: cv2.GaussianBlur(S_.kucult(m), (0, 0), max(.4, y*k)); iz = P.egri([(ex+ew*.10*yon, ey+ew*.22), (ex+ew*(.10-.05*u)*yon, ey+dy*.55), (x0, y0)], 30)
        P.sur(R, E, S_, g(S_.cizgi(iz, r*1.15*np.linspace(.25, 1, 30)), .02*ew), P.B3(.72, .72, .76), .55); q = P.egri([(x0, y0-r*2.3), (x0+r*.78, y0-r*.45), (x0+r*.92, y0+r*.35), (x0, y0+r*1.05), (x0-r*.92, y0+r*.35), (x0-r*.78, y0-r*.45), (x0, y0-r*2.3)], 60)
        P.sur(R, E, S_, g(S_.alan(np.array(q)+(0, r*.22)), .02*ew), P.B3(.34, .28, .33), .60); P.sur(R, E, S_, g(S_.alan((np.array(q)-(x0, y0))*1.10+(x0, y0)), .008*ew), P.B3(.20, .15, .20), .85); P.sur(R, E, S_, g(S_.alan(q), .01*ew), P.B3(.80, .82, .88), .96); P.sur(R, E, S_, g(S_.elips(x0+r*.10, y0+r*.42, r*.50, r*.30), .02*ew), P.B3(1., .93, .78), .85); P.sur(R, E, S_, g(S_.elips(x0-r*.30, y0-r*.22, r*.24, r*.42), .006*ew), P.B3(1., 1., 1.), 1.)
    return P.Gecici(b, (k, np.clip(R+.5, 0, 255).astype(np.uint8), np.clip(E+.5, 0, 255).astype(np.uint8)))
def _bas(no, f, q, dolu, damla, tit):
    p = parca('sE_y_'+no); i = 0
    for n, c in enumerate(p.d):
        if c[0] >= q*.98: i = n
    an = tuple(int(round(f[a]*20)) for a in Y.DUZ); dl, dm = int(round(kis(dolu)*20)), int(round(kis(damla)*20)); return Y._yuz(no, i, an) if dl == 0 else _yasli(no, i, an, dl, dm, int(tit*10) % 63)
# ---------- ışık: kişinin biçimi yastık gibi kabarık sayılır, soldan ve biraz alttan gelen altın ışık yüzeyde döner
AMB, ALT_ = np.array((.235, .150, .120), f32), np.array((.50, .86, 1.12), f32)
def _isikla(F, A, g, cx):
    """F: önçarpımlı kişi, A: örtü 0..1, g: ışık gücü; cx: kişinin ekran yeri (0..1)"""
    q = 6; h, w = H//q, W//q; a = cv2.resize(A, (w, h), interpolation=cv2.INTER_AREA); b1, b2 = cv2.GaussianBlur(a, (0, 0), 15*S/q*1.), cv2.GaussianBlur(a, (0, 0), 62*S/q); z = b1*.35+b2*1.; gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3)*(62*S/q)*.36, cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3)*(62*S/q)*.36; n = 1/np.sqrt(gx*gx+gy*gy+.55); lam = np.clip((-gx*-.80+-gy*.34)*n*1.15+.60, 0, 1.25)**1.4
    ks = np.clip((-gx*-.86+-gy*-.10)*n-.52, 0, 1)*2.2                # sol kenarda ince sıcak kenar ışığı
    od = 1-.62*sg(cv2.resize(vv, (w, h)), .16, .92).astype(f32); I = AMB*(.55+.45*od[..., None])+ALT_*((lam*(1.16-.22*cx)+ks*.45)*g*od)[..., None]; I = cv2.resize(I, (W, H), interpolation=cv2.INTER_LINEAR); F *= I; return F
def katman(K, ciz_, g, cx=.6, golge=.55, a_=1.):
    """ciz_(Q, ek) parçaları Q'ya koyar (ek: koy'a geçecek anahtarlar); bütünü altın ışıkla K'ye işlenir. cx: ekrandaki yeri 0..1 (ışığa uzaklık), a_: örtücülük"""
    F, E = K; L = (np.zeros((H, W, 3), f32), np.dstack([np.zeros((H, W), f32), np.full((H, W), .5, f32), np.full((H, W), .5, f32)])); A = (np.zeros((H, W, 3), f32), np.zeros((H, W, 3), f32)); ciz_(L, {}); ciz_(A, dict(dolu=((1., 1., 1.), 1.)))
    a = np.clip(A[0][..., 1], 0, 1); ys = np.nonzero(a.max(1) > .003)[0]; xs = np.nonzero(a.max(0) > .003)[0]
    if len(ys) == 0: return K
    _isikla(L[0], a, g, cx); s = (slice(ys[0], ys[-1]+1), slice(xs[0], xs[-1]+1)); go = cv2.GaussianBlur(cv2.resize(a, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 9*S); go = cv2.resize(cv2.warpAffine(go, np.float32([[1, 0, 7*S], [0, 1, 2*S]]), (W//4, H//4), borderMode=cv2.BORDER_REPLICATE), (W, H), interpolation=cv2.INTER_LINEAR); F *= 1-golge*a_*go[..., None]*(1-a[..., None])
    if a_ < 1: a = a*a_; L[0][s] *= a_
    F[s] = F[s]*(1-a[s][..., None])+L[0][s]; E[s] = E[s]*(1-a[s][..., None])+L[1][s]*a[s][..., None]; E[s][..., 0] *= .55+.45*min(1., g); return K
def dinleyen(K, t, hal=0., isik=1., damla=0., bakis=(-.80, .06), t0=None, yaklas=1.):
    """üç yüzü K'ye çizer (dosyanın başındaki açıklama)"""
    g = isik*(1+.055*math.sin(t*6.7)+.045*math.sin(t*11.3+1)+.03*math.sin(t*3.1+2)); C = (930., 560.)
    for ad, u in UC.items():
        f, h = _hal(ad, hal); al = kis(1-h); dol = kis(h-1); tz = u['tz']; n = math.sin(t*1.9+tz); gul = al*(.55+.45*math.sin(t*1.1+tz)); sars_ = abs(math.sin(t*math.pi*3.1+tz))*gul; qz = u['q']*yaklas; x = C[0]+(u['x']-C[0])*yaklas; y = C[1]+(u['y']-C[1])*yaklas+2.2*n-7*sars_+9*dol
        bx, by = bakis; bx += .10*gur(t, tz, .5); by += .06*gur(t, tz+3, .5)+.10*dol
        if t0 is not None and ad == 'sakal': v = O.zarf(t, t0+.35, .10, .34, .14)*al; bx, by = bx*(1-v)-.55*v, by*(1-v)+1.05*v
        if ad == 'kulah': bx -= .15*al; by += .25*al
        f['bx'], f['by'] = (-bx if u['ba'] else bx), by; kr = O.kirpma(t, tz, 2.9 if dol < .5 else 2.1); f['ac'] = f['ac']*(1-kr)
        if ad == 'cocuk' and dol > 0: f['ag'] += .05*dol*(.5+.5*math.sin(t*15.)); f['gul'] -= .10*dol*math.sin(t*15.+1)            # titreyen dudak
        r = u['rot']+.012*math.sin(t*.8+tz)+.020*sars_-(.045 if ad == 'sakal' else -.030)*dol+.018*al*math.sin(t*2.3+tz); b = _bas(u['yz'], f, qz*S*u['sb'], dol, damla if ad == 'cocuk' else 0., t); gp = parca(u['gv']); m = parca(u['by']).mil; k0 = (960., 540., 1.); fx = -1 if u['ga'] else 1; gx, gy = x+(gp.mil[0]-m[0])*qz*fx, y+(gp.mil[1]-m[1])*qz+3*n+10*dol; kk = O.omurga(gp, t, .0, 0., 1.2, tz)
        katman(K, lambda Q, ek: (koy(Q, gp, gx, gy, k0, sc=qz, ayna=bool(u['ga']), kukla=kk, **ek), koy(Q, b, x, y, k0, sc=qz*u['sb'], rot=r, ayna=bool(u['ba']), **ek)), g, x/1920)
    return K
def dinle_plan(t, hal=0., isik=1., **k):
    """bitmiş plan: koyu lacivert zemin, soldan vuran altın ışığın havadaki izi, üç yüz"""
    import masal as M
    K = M.zemin((960., 540., 1.), t, guc=.42, yildiz=.35); g = isik*(1+.06*math.sin(t*6.7)+.05*math.sin(t*11.3+1)); K[0][:] += (np.exp(-(((uu+1.25)/.95)**2+((vv-.35)/1.1)**2))*.085*g)[..., None]*np.array((.30, .72, 1.), f32); dinleyen(K, t, hal, isik, **k); return parla(isikla(K, t, -.75, -.1, guc=.55*min(1., isik), altin=.8, cam=.35)[0], .78, 16, .34)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'parca': _parca()
    else:                                            # python s_F_dinle.py CIKTI.jpg hal [hal..]   (BOY ortamdan)
        T = [cv2.resize(bitir(dinle_plan(3.+i*.4, float(v)), 90), (960, 540), interpolation=cv2.INTER_AREA) for i, v in enumerate(sys.argv[2:])]; T += [np.zeros_like(T[0])]*(len(T) % 2); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i+2]) for i in range(0, len(T), 2)]), [1, 90])
