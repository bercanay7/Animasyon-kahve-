"""İKİ KAYIT (L03 ile L04 arası): aynı söz, aynı ağız. Genç adam altın çerçeveli bir levhaya girer; dudağındaki tel komşu levhanın içine, filmin ilk karesindeki resme uzanır.
Y1  filmin başındaki anlatıcı konuşur: "Ne olduysa anlatacağım." Soldaki levha aydınlık; ama kıpırdayan dudak sağda, karanlıktaki genç adamınki. Her hece telde bir ilmek olur, alttaki şeride harfleri yazılır; telin ucu resimdeki küçücük adama varır, o ışır.
Y2  aynı cümleyi genç adam kralın adamlarına söyler: sağdaki levha aydınlanır (E05'in kendisi), aynı ağız aynı dokuz ilmeği, aynı şeride aynı sözü çizer; sonunda ikisi birlikte parlar. Köşelerde anın saati: 0:21, 2:05.
Y3  düz kesme: yalnız ağız. "Yalan söylemem." Tel gergin.
Eski kareler yeniden çizilir, dosyadan okunmaz: s_B.kare ve s_E.kare kendi zamanlarıyla çağrılır."""
from motor import *
from zaman import A, Z
import oyun as O, portre, s_L_tel as TL, s_L_ad as AD, s_L_hafiza as HF, s_L_yazi as YZ, zaman as ZM
KY = Z['KAYIT']; tK1, tK2, tK3 = KY['Y1']['s'], KY['Y2']['s'], KY['Y3']['s']; tBAS = A('L03$')+.02; tCER = tBAS+.10; tESIT = KY['Y2']['e']-.07; tAG = tK3-.05; tSON = KY['Y3']['e']+.27     # tCER: çerçeveler çizilir; tESIT: iki kıvrım birlikte parlar; tAG: ağza kesme; tSON: çayıra kesme
SOL, SAG_ = (60., 42., 930., 636.), (990., 42., 1860., 636.); YUZ_ = (1612., 374., 440.)                 # levhalar; genç adamın sağdaki yeri (x, y, boy)
KW, KH, KY0 = 338., 176., 302.; KX = {'Y1': 902., 'Y2': 1470.}                                           # kıvrımın eni, boyu, taban çizgisi; sağ uçları
def ic_yuv(R, r=26.): x0, y0, x1, y1 = [v*S for v in R]; r = r*S; dx, dy = np.abs(xx-(x0+x1)/2)-(x1-x0)/2+r, np.abs(yy-(y0+y1)/2)-(y1-y0)/2+r; return np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))+np.minimum(np.maximum(dx, dy), 0)-r
@functools.lru_cache(2)
def alan(sag):
    """levhanın içi (0..1), çerçeve bandı, ışık yönü, çizilme sırası"""
    R = SAG_ if sag else SOL; d = ic_yuv(R); ic = np.clip(.5-d, 0, 1); b = d/(8.5*S); gx, gy = cv2.Sobel(d, cv2.CV_32F, 1, 0)/8, cv2.Sobel(d, cv2.CV_32F, 0, 1)/8; cx, cy = (R[0]+R[2])/2*S, (KY0+0.)*S; an = np.abs(np.arctan2(yy-cy, (cx-xx) if sag else (xx-cx)))/math.pi; return ic.astype(f32), b.astype(f32), (gx*-.6+gy*-.8).astype(f32), an.astype(f32)
def cerceve(F, E, sag, u, isk):
    """altın pervaz: yuvarlak sırtlı ince çubuk; telin değdiği yerden başlayıp iki yandan dolanır"""
    if u <= 0: return
    _, b, yon, an = alan(sag); m = np.clip((1-np.abs(b))*8.5*S*.8+.5, 0, 1); dis = np.clip((1.45-np.abs(b))*8.5*S*.6+.5, 0, 1); g = np.clip((u*1.04-an)*60, 0, 1); q = np.clip(1-b*b, 0, 1)**.5; C = np.array((.17, .43, .66), f32)*(.50+.55*q+.55*yon*b)[..., None]+(np.exp(-((b+.25)/.26)**2)*np.clip(.55+.45*yon, 0, 1))[..., None]*np.array((.30, .42, .42), f32)
    d_ = (dis*g)[..., None]; F *= 1-d_*.92; w = (m*g)[..., None]; F *= 1-w; F += C*w*(.55+.45*isk); E[..., 0] = E[..., 0]*(1-w[..., 0])+w[..., 0]*.55
    if u < 1: uc_ = np.exp(-((an-u)/.012)**2)*np.exp(-(b/2.2)**2); F += uc_[..., None]*np.array((.5, .8, 1.), f32)
# ---------- soldaki levha: filmin ilk karesi (B01)
@functools.lru_cache(1)
def _b_kare(tb): import s_B; return s_B.kare(tb)
RESIM = (306., 339., .50)                                # filmin ilk karesindeki resmin bu levhadaki ortası ve ölçeği: sağında duvarın karanlığı kalır, kıvrım orada okunur
def sol_kare(t):
    import s_B
    tb = min(round((21.30+max(0., t-tCER-.1)*.62)*30)/30, 22.50); I = _b_kare(tb).astype(f32)/255; X, Y_, z = s_B.kam_(tb); q = lambda x, y: ((x-X)*z+960, (y-Y_)*z+540); cx, cy = q(2217, 2365); ax, ay = q(1225, 1948); mx, my, sc = RESIM; M = np.array([[sc, 0, (mx-cx*sc)*S], [0, sc, (my-cy*sc)*S]], f32); I = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT); return np.minimum(I, .90)*.86, (mx+(ax-cx)*sc, my+(ay-cy)*sc)
# ---------- sağdaki levha: E05'in kendisi, genç adamın yüzü hep aynı yerde dursun diye sabitlenir
def sag_kare(t):
    import s_E as SE
    te = TL.eski('Y2', t); esk = SE.iplik_ciz, SE.yolbul
    try: SE.iplik_ciz, SE.yolbul = (lambda *a, **k: None), (lambda F, *a, **k: F); I = SE.kare(te).astype(f32)/255
    finally: SE.iplik_ciz, SE.yolbul = esk
    px, py, w = SE.yuz_yeri(te, SE.kam_(te)); sc = YUZ_[2]/200*74/w; gx, gy = YUZ_[0]+(1216-1225)*YUZ_[2]/200, YUZ_[1]+(1950-1955)*YUZ_[2]/200; M = np.array([[sc, 0, (gx-px*sc)*S], [0, sc, (gy-py*sc)*S]], f32); I = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_AREA if sc < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    q = np.clip((xx/S-(YUZ_[0]-150))/110, 0, 1); return I*(.40+.60*q)[..., None]                        # dinleyenler alaca karanlıkta: kıvrım okunsun
# ---------- söz ve saat: iki levhanın altında aynı şerit; söylendikçe harf harf yazılır. Köşede o anın filmdeki yeri.
HECE = (2, 4, 7, 9, 11, 13, 15, 17, 20)                 # Ne ol-duy-sa an-la-ta-ca-ğım: her hecenin sonunda yazılmış harf sayısı
SERQ = 858./YZ.dizgi('kayit')[1]; SERY = 654.+YZ.boy_('kayit')*SERQ/2; ORTA = {'Y1': (SOL[0]+SOL[2])/2, 'Y2': (SAG_[0]+SAG_[2])/2}; SBAS = {'Y1': tK1-.24, 'Y2': tK2-.24}
def yazili(n): return float(np.interp(n, range(10), (0,)+HECE))
def soz_serit(K, kay, t, n, isk, esit):
    u = float(cik(kis((t-SBAS[kay])/.24)))
    if u <= 0: return
    m = yazili(n); x0 = ORTA[kay]-429.
    def harf(i, c):
        v = m-i
        if v <= 0: return None
        w = kis(v); return dict(a=min(1., v*2.5), dy=-9*math.sin(math.pi*w), sc=1+.16*math.sin(math.pi*w), dolu=((.20, .56, .95), .85*(1-w)))
    if esit > 0: K[0][:] += (np.exp(-(((xx/S-ORTA[kay])/500)**2+((yy/S-SERY)/150)**2)**1.6)*.42*esit)[..., None]*np.array((.20, .56, 1.), f32)      # iki şerit birlikte altın gibi parlar; harfler koyu kalır, okunur
    ton_ = tuple(isk*(1+(v-1)*esit) for v in (.52, .84, 1.04)); YZ.serit(K, 'kayit', x0, SERY, SERQ, u, t, dal=.22, hiz=1.8, ton=ton_, harf=harf, golge=.4*(1-esit))
    if 0 < m < HECE[-1]: i = min(int(m), HECE[-1]-1); hx, hy = YZ.yer('kayit', i); isik_noktasi(K[0], x0+hx*SERQ, SERY+(hy-YZ.boy_('kayit')/2)*SERQ, 40, .20, (.45, .80, 1.))
def saat(kay): v = int(round(ZM.video(KY[kay]['a']))); return f'{v//60}:{v % 60:02d}'                  # sözün videodaki yeri
@functools.lru_cache(2)
def _etiket(yazi):
    """küçük altın levha, üstüne kazınmış saat (önçarpımlı BGRA, gerçek piksel)"""
    o = 2; w, h = int(168*S*o), int(70*S*o); pay = int(8*S*o); yy_, xx_ = np.mgrid[0:h+2*pay, 0:w+2*pay].astype(f32); r = 15*S*o; dx, dy = np.abs(xx_-pay-w/2)-w/2+r, np.abs(yy_-pay-h/2)-h/2+r; d = np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))+np.minimum(np.maximum(dx, dy), 0)-r; al = np.clip(.5-d, 0, 1); v = (yy_-pay)/h; n = cv2.GaussianBlur(np.random.default_rng(3).normal(size=al.shape).astype(f32), (0, 0), 2.2*o*S+.6)*2.2*o*S; C = np.array((.24, .56, .80), f32)*(1.10-.34*v+.05*n)[..., None]; ke = np.clip(1-np.abs(d+6*S*o)/(2.0*S*o), 0, 1); C = C*(1-.55*ke[..., None]); C = C+(np.clip(1-np.abs(d+2.6*S*o)/(2.*S*o), 0, 1)*np.clip(1.1-v*1.6, 0, 1)*.35)[..., None]*np.array((.6, .9, 1.), f32); C *= (1-.85*np.clip(1+(d+1.6*S*o)/(1.6*S*o), 0, 1))[..., None]
    L = Image.new('L', (al.shape[1], al.shape[0]), 0); ImageDraw.Draw(L).text((al.shape[1]/2, al.shape[0]/2-1*S*o), yazi, font=font('serit', int(56*S*o)), fill=255, anchor='mm', stroke_width=max(1, int(1.1*S*o)), stroke_fill=255); T = (np.asarray(L).astype(f32)/255)[..., None]; pr = np.clip(np.roll(T, int(1.6*S*o), 0)-T, 0, 1); C = C*(1-T)+np.array((.055, .050, .085), f32)*T+pr*np.array((.35, .55, .62), f32)*.5; I = np.dstack([C*al[..., None], al]); return cv2.resize(I, None, fx=1/o, fy=1/o, interpolation=cv2.INTER_AREA)
def etiket(K, kay, a, isk):
    if a <= 0: return
    I = _etiket(saat(kay)); h, w = I.shape[:2]; cx = (SOL if kay == 'Y1' else SAG_)[0]+112; x0, y0 = int((cx)*S-w/2), int((SOL[1]+7)*S-h/2); y1 = max(0, -y0); F, E = K; f = F[y0+y1:y0+h, x0:x0+w]; J = I[y1:]; al = J[..., 3:]*a; f *= 1-al; f += J[..., :3]*a*isk; e = E[y0+y1:y0+h, x0:x0+w]; e *= 1-al; e += al*np.array((.30, .5, .5), f32)
# ---------- tel: dudak -> sağdaki kıvrım -> iki levhanın arası -> soldaki kıvrım -> resimdeki küçük adam
def parca_(kay, n, nefes):
    """dokuz ilmekten n'i söylenmiş; gerisi daha düz tel"""
    p = np.array((KX[kay], KY0)); G = TL.kivrim(p, KW, KH*(1+.02*nefes)); j = TL.kiv_say(n); son = p+np.array((-KW, 0.)); a = G[:j]
    if n >= 9: return G
    b = a[-1]; u = np.linspace(0, 1, 24)[1:]; return np.vstack([a, np.stack([b[0]+(son[0]-b[0])*u, b[1]+(son[1]-b[1])*u*u*(3-2*u)], 1)])
def egr(P): return egri(np.array(P, np.float64), 60)
def kare_iki(t):
    F, E = kara(); F[:] = AD.lac()*(1-.55*float(sg(t, tCER, tCER+.4))); K = (F, E); w = float(io((t-tBAS)/.46)); (x0, y0, b0) = HF.YER['sinon'][1]; F += (np.exp(-(((xx-x0*S)/(430*S))**2+((yy-(y0-20)*S)/(420*S))**2))*.7*(1-w))[..., None]*np.array((.105, .055, .034), f32); x, y, b = x0+(YUZ_[0]-x0)*w, y0+(YUZ_[1]-y0)*w, b0*(YUZ_[2]/b0)**w; uc_ = kis((t-tCER)/.46)
    n1, n2 = TL.ilerle('Y1', t), TL.ilerle('Y2', t); ly = float(sg(t, tCER+.10, tCER+.55)); g2 = float(sg(t, tK2-.20, tK2+.02)); g1 = ly*(1-.62*g2); gs = max(g2, .46+.54*(1-float(sg(t, tCER+.15, tCER+.55)))); esit = O.zarf(t, tESIT, .07, .08, .4)
    ics, icg = alan(False)[0]*float(sg(t, tCER+.12, tCER+.30)), alan(True)[0]
    if ly > 0: I, (ax, ay) = sol_kare(t); isk = float(sg(n1, 7.6, 9)); I += I*(np.exp(-(((xx/S-ax)/38)**2+((yy/S-ay)/52)**2))*2.2*isk)[..., None]; m = ics[..., None]; F *= 1-m; F += I*g1*m
    else: ax, ay = 183., 288.
    ag = max(TL.agiz('Y1', t), 0.)*.75
    if g2 < 1:                                            # Y1: karanlıktaki aynı ağız anlatıcının cümlesini söylüyor
        T_ = (F.copy(), E.copy()); m = icg[..., None]*float(sg(t, tCER+.12, tCER+.30)); T_[0][:] = T_[0]*(1-m)+AD.lac()*(1.15*m); tn = (gs,)*3; portre.sinon(T_, x, y, b, bakis=O.gec(t, [(0, (0., 0.)), (tK1-.10, (-1., .1))], .16, 0, .05), agiz=ag, kirp=O.zarf(t, tK1-.12, .06, .02, .10), nefes=.5+.5*math.sin(t*1.6), ton=tn, golge=.4, gx=8, gy=10, gb=14); kes_ = icg[..., None] if uc_ > .5 else np.maximum(icg, 1-uc_*2)[..., None]; F[:] = F*(1-kes_)+T_[0]*kes_; E[:] = E*(1-kes_)+T_[1]*kes_
    if g2 > 0: J = sag_kare(t); m = (icg*g2)[..., None]; F *= 1-m; F += J*m; E[..., 0] *= 1-m[..., 0]
    cerceve(F, E, False, uc_, g1); cerceve(F, E, True, uc_, max(g2, .5)); isikla(K, t, kf(t, [(tBAS, .5), (tK1, -.6), (tK2, .5)]), -.6, guc=.9, altin=.9, cam=.15)
    oy = float(sg(t, tCER+.38, tCER+.56)); etiket(K, 'Y1', oy, .85+.40*g1); etiket(K, 'Y2', oy, .85+.40*g2); soz_serit(K, 'Y1', t, n1, 1.-.34*g2*(1-esit), esit); soz_serit(K, 'Y2', t, n2, 1., esit)
    # tel
    lx, ly_ = portre.yeri('sinon', 'dudak', x, y, b)[:2]; nf = math.sin(t*2.1); P0 = egr([(lx-3, ly_), (lx-24, ly_-16), (KX['Y2']+34, KY0+74), (KX['Y2']+22, KY0+26), (KX['Y2'], KY0)]); R_, Q_ = parca_('Y2', n2, nf), parca_('Y1', n1, nf); ara_ = egr([R_[-1], (R_[-1][0]-30, KY0+9), (960, KY0+13), (Q_[0][0]+30, KY0+9), Q_[0]]); son = egr([Q_[-1], (Q_[-1][0]-50, KY0+16), ((Q_[-1][0]+ax)/2+20, (KY0+ay)/2+14), (ax+70, ay+10), (ax+4, ay)]); yo = np.vstack([P0[:-1], R_[:-1], ara_[:-1], Q_[:-1], son])
    w2 = float(sg(t, tK2-.30, tK2+.03))
    if w2 < 1:                                            # Y2'den önce sağdaki tel düz ve yumuşak akar
        def es(P, n): d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s_ = np.linspace(0, d[-1], n); return np.stack([np.interp(s_, d, P[:, i]) for i in (0, 1)], 1)
        n_ = len(P0)+len(R_)-1; B_ = es(egr([(lx-3, ly_), (lx-30, ly_-14), (lx-86, ly_-50), (1350, KY0+46), (1250, KY0+22), (1180, KY0+8), (R_[-1][0], R_[-1][1])]), n_); A_ = es(np.vstack([P0[:-1], R_]), n_); yo[:n_] = B_*(1-w2)+A_*w2; a0, a1 = n_-40, n_+40; q_ = cv2.GaussianBlur(yo[a0:a1].astype(f32)[:, None], (1, 61), 11, borderType=cv2.BORDER_REPLICATE)[:, 0]; w_ = (np.sin(np.linspace(0, math.pi, a1-a0))**.5*(1-w2))[:, None]; yo[a0:a1] = yo[a0:a1]*(1-w_)+q_*w_      # ek yerinde sivrilik kalmasın
    if t < tCER+.42: v = float(io((t-tBAS)/.52)); eski = TL.boylu(HF.altin_yol(t, lx-4, ly_))[0]; s = np.linspace(0, 1, 420); c = lambda P: (lambda d: np.stack([np.interp(s, d/d[-1], P[:, i]) for i in (0, 1)], 1))(np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); yo = c(eski)*(1-v)+c(yo)*v; TL.tel(K, yo, t, 'altin', None, kal=4., duz=True, uc_isik=0.)
    else:
        i0 = len(P0)+len(R_)+len(ara_)//2-2; ses = (lambda v: TL.agiz('Y1', v)) if t < tK2-.1 else (lambda v: TL.agiz('Y2', v)); gen = 5.
        a1 = np.clip(.62+.5*g1+.9*esit, 0, 1.6); a2 = np.clip(.60+.55*g2+.9*esit, 0, 1.6)
        for P, pr, kl in ((yo[i0:], a1, 4.6+1.2*esit), (yo[:i0+1], a2, 4.6+1.2*esit)): TL.tel(K, P, t, 'altin', ses if n1 < 9 or n2 < 9 else None, kal=kl, gen=gen*.0, parlak=pr, duz=True, uc_isik=0.)
        for kay, n, g in (('Y1', n1, 1.), ('Y2', n2, 1.)):
            if 0 < n < 9: j = TL.kiv_say(n)-1; q = TL.kivrim((KX[kay], KY0), KW, KH)[j]; isik_noktasi(F, q[0], q[1], 17, .95*g, (.45, .80, 1.))
        if 0 < n2 < 9: i = int(n2); q = TL.kivrim((KX['Y1'], KY0), KW, KH)[i*26:(i+1)*26+1]; cizgi(F, q*S, 7.*S, (.62, .90, 1.), .85*math.sin(math.pi*kis((n2-i)*.8+.2)), uc=(.3, .3)); m_ = q[13]; isik_noktasi(F, m_[0], m_[1]+20, 46, .32, (.40, .74, 1.))
        if esit > 0: [isik_noktasi(F, KX[k]-KW/2, KY0-80, 190, .30*esit, (.34, .66, 1.)) for k in KX]
        if n1 > 7.6: isik_noktasi(F, ax, ay, 15, .55*float(sg(n1, 7.6, 9))*(1-.5*g2), (.45, .80, 1.))
    return parla(F, .86, 14, .28)
def kare_agiz(t):
    """Y3: yalnız ağız; tel gergin, sözle titrer"""
    F, E = kara(); F[:] = AD.lac()*.9; K = (F, E); te = TL.eski('Y3', t); u = kis((t-tAG)/(tSON-tAG)); b = 2560*(1+.05*u); sc = b/200; dx, dy = 1206., 486.; x, y = dx+38*sc, dy-26*sc; ag = .72*portre.soz_agzi(te, 'E05') if t < KY['Y3']['e'] else 0.; gu = .55*float(sg(t, KY['Y3']['e']-.12, KY['Y3']['e']+.12)); portre.sinon(K, x, y, b, bakis=(-1., .1), agiz=ag, gulus=gu, nefes=.5+.5*math.sin(t*1.6), golge=.3); lx, ly_ = portre.yeri('sinon', 'dudak', x, y, b)[:2]
    F *= (.30+.78*np.exp(-(((xx-lx*S)/(980*S))**2+((yy-ly_*S)/(560*S))**2)))[..., None]; isikla(K, t, -.5, -.3, guc=.7, altin=.7, cam=.2); ses = lambda v: portre.soz_agzi(TL.eski('Y3', v), 'E05') if v < KY['Y3']['e'] else 0.; g = float(sg(t, A_yalan, A_yalan+.3)); TL.tel(K, [(lx-6, ly_-1), (lx-150, ly_+10+44*(1-g)), (lx-420, ly_+16+70*(1-g)), (lx-760, ly_+12+30*(1-g)), (lx-1130, ly_+6), (-60, ly_+2)], t, 'altin', ses, kal=8.5, gen=26., uc_isik=0.); return parla(F, .86, 14, .28)
A_yalan = TL.yeni('Y3', TL.soz_('Y3')[0][1])
def kare(t): return kare_iki(t) if t < tAG else kare_agiz(t)
