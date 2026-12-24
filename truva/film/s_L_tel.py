"""Sesin telleri. Anlatıcının (ve genç adamın) sesi 2:15'teki ince altın tel; rahibinki köşeli kızıl, kralınki burgulu gümüş ve turkuaz, Kassandra'nınki saçaklı mor.
  tel(K, P, t, tur, ses, u0, u1, kal, gen, ...)   P: 1080p noktaları (ağızdan dışarı). ses(t) 0..1: o sesin ağzı; titreşim tel boyunca yürür.
  hece(kayit)                                      eski kaydın dokuz hecesinin bu sahnedeki (başı, sonu)
  kivrim(p, w, h)                                  "Ne olduysa anlatacağım": dokuz ilmekli tek kıvrım (sağdan sola). İki kayıtta da AYNI dizi."""
from motor import *
from zaman import C, Z
import portre
TEL = {'altin': dict(ana=np.array(ALTIN)*1.05, koyu=(.05, .06, .10)), 'kizil': dict(ana=np.array((.20, .16, .80)), koyu=(.04, .02, .13)), 'gumus': dict(ana=np.array((.88, .86, .82)), koyu=(.12, .07, .05)), 'mor': dict(ana=np.array((.80, .48, .64)), koyu=(.12, .04, .08))}
def boylu(P, adim=4.):
    """eşit aralıklı noktalar (1080p) ve yol boyu"""
    Q = egri(np.asarray(P, np.float64), 40*len(P)); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; n = max(6, int(s[-1]/adim)); d = np.linspace(0, s[-1], n); return np.stack([np.interp(d, s, Q[:, i]) for i in (0, 1)], 1), d
def dik(Q): T = np.gradient(Q, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-6); return np.stack([-T[:, 1], T[:, 0]], 1), T
def titret(Q, d, t, ses, gen, boy=150., hiz=7.5, sabit=140., cok=4200.):
    """ses telden dışarı doğru yürür: dalganın genliği o anki ağız açıklığı"""
    if ses is None or gen <= 0: return Q
    n = max(3, int(d[-1]/120)+2); g = np.linspace(0, d[-1], n); e = np.interp(d, g, [ses(t-v/cok) for v in g])*(1-np.exp(-d/sabit))*np.clip((d[-1]-d)/90, .15, 1); N, _ = dik(Q); return Q+N*(gen*e*(np.sin(2*math.pi*(d/boy-t*hiz))*.8+np.sin(2*math.pi*(d/boy*2.3-t*hiz*1.4)+1)*.3))[:, None]
def tel(K, P, t, tur='altin', ses=None, u0=0., u1=1., kal=4., gen=14., a=1., parlak=1., uc_isik=1., duz=False):
    """P ya kontrol noktaları ya da (duz=True) hazır yol"""
    if a <= .01 or u1 <= u0+.002: return None
    F, E = K; Q, d = boylu(P) if not duz else (np.asarray(P, np.float64), np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.asarray(P, np.float64), axis=0), axis=1))]); Q = titret(Q, d, t, ses, gen); L = d[-1]; i = (d >= u0*L) & (d <= u1*L)
    if i.sum() < 4: return None
    Q, d = Q[i], d[i]; q = TEL[tur]; k = kal*S; N, T = dik(Q); ana, koyu = q['ana']*parlak, q['koyu']; uc = (.4, .4)
    if tur == 'altin': cizgi(F, Q*S, k*1.75, koyu, a*.55, golge=.35, uc=uc); cizgi(F, Q*S, k, ana, a, E=E, uc=uc); cizgi(F, (Q-np.array((0, kal*.18)))*S, max(.7, k*.30), np.array((.74, .93, 1.))*parlak, a*.65, uc=uc)
    if tur == 'kizil':                                    # köşeli, dikenli: bağırış
        z = np.abs(((d/19.) % 2)-1)*2-1; z = np.sign(z)*np.abs(z)**.8; R = Q+N*(z*kal*1.15)[:, None]; cizgi(F, R*S, k*1.9, koyu, a*.8, golge=.40, uc=uc); cizgi(F, R*S, k*1.05, ana, a, uc=uc); cizgi(F, (R-np.array((0, kal*.2)))*S, max(.7, k*.32), (.62, .60, .98), a*.7, uc=uc); E_sil(E, R*S, k, a)
    if tur == 'gumus':                                    # iki telli burgu
        f = d/17.; A_, B_ = Q+N*(np.sin(f)*kal*.95)[:, None], Q-N*(np.sin(f)*kal*.95)[:, None]; cizgi(F, Q*S, k*2.5, koyu, a*.8, golge=.40, uc=uc); cizgi(F, B_*S, k*.95, np.array((.74, .60, .16))*parlak, a, uc=uc); cizgi(F, A_*S, k*.85, ana, a, uc=uc); ust = np.cos(f) < 0; ks = np.flatnonzero(np.diff(ust.astype(int)))+1
        for s in np.split(np.arange(len(Q)), ks):
            if len(s) > 2 and ust[s[0]]: cizgi(F, B_[s]*S, k*.95, np.array((.80, .66, .20))*parlak, a, uc=(.8, .8))
        E_sil(E, Q*S, k*2, a)
    if tur == 'mor':                                      # saçaklı, incecik: kopmaya hazır
        r = np.random.default_rng(7); g = lambda b, s: np.interp(d, np.linspace(0, max(1, L), max(4, int(L/b))), np.random.default_rng(s).normal(size=max(4, int(L/b)))); R1, R2 = Q+N*(g(26, 2)*kal*.50)[:, None], Q+N*(g(17, 3)*kal*.95+kal*.4)[:, None]; cizgi(F, Q*S, k*1.9, koyu, a*.75, golge=.40, uc=uc); cizgi(F, R2*S, k*.45, (.86, .80, .86), a*.9, uc=uc); cizgi(F, R1*S, k*.95, ana, a, uc=uc)
        for j in range(4, len(Q)-3, 7): b = r.uniform(5, 13)*kal/4; s_ = r.choice((-1, 1)); p = Q[j]; e = p+T[j]*b*.8+N[j]*s_*b; cizgi(F, np.array([p, (p+e)/2+N[j]*s_*b*.12, e])*S, max(.7, k*.28), ana*1.1, a*.8, uc=(1, .2))
        E_sil(E, Q*S, k*2, a)
    if uc_isik > 0: isik_noktasi(F, *Q[-1], 11, .75*a*uc_isik, tuple(np.clip(ana*1.2, 0, 1)))
    return Q
def E_sil(E, P, k, a): x0, y0 = np.maximum(0, (P.min(0)-k*2)).astype(int); x1, y1 = np.minimum((W, H), P.max(0)+k*2+1).astype(int); m = np.zeros((max(0, y1-y0), max(0, x1-x0)), np.uint8); m.size and (cv2.polylines(m, [np.round((P-(x0, y0))*16).astype(np.int32)], False, 255, max(1, int(k)), cv2.LINE_8, 4), E[y0:y1, x0:x1, 0].__imul__(1-m.astype(f32)/255*a))
# ---------- iki kayıt, aynı kıvrım
KAY = Z['KAYIT']
def eski(kay, t): q = KAY[kay]; return q['a']+(t-q['s']-.05)                       # bu sahnenin zamanından kaydın filmdeki eski yerine
def yeni(kay, te): q = KAY[kay]; return te-q['a']+q['s']+.05
def soz_(kay): q = KAY[kay]; return [w for w in C[q['id']]['w'] if q['a']-.03 <= w[1] < q['b']-.03]
def hece(kay, say=(1, 3, 5)):
    o = []
    for w, n in zip(soz_(kay), say): o += [(yeni(kay, w[1]+(w[2]-w[1])*i/n), yeni(kay, w[1]+(w[2]-w[1])*(i+1)/n)) for i in range(n)]
    return o
def agiz(kay, t): return portre.soz_agzi(eski(kay, t), KAY[kay]['id']) if KAY[kay]['s'] <= t <= KAY[kay]['e'] else 0.
def ilerle(kay, t):
    """kaç hece söylendi (0..9, ara değerli): kıvrım bununla çizilir"""
    n = 0.
    for a, b in hece(kay):
        if t >= b: n += 1
        elif t > a: n += float(sg(t, a, b)); break
        else: break
    return n
BOYLAR = (.50, .96, .62, .84, .56, 1., .66, .90, .44)                                # Ne ol-duy-sa an-la-ta-ca-ğım: her hecenin ilmek boyu
ENLER = (.8, 1.1, .8, 1.15, .85, 1.2, .9, 1.1, .8)
@functools.lru_cache(4)
def _kiv(adim=26):
    x = np.r_[0, np.cumsum(ENLER)]; x = x/x[-1]; o = []
    for i, (h, e) in enumerate(zip(BOYLAR, ENLER)):
        f = np.linspace(0, 2*math.pi, adim, endpoint=False); u = f/(2*math.pi); w = x[i+1]-x[i]; o.append(np.stack([-(x[i]+w*u)+w*.62*np.sin(f), -h*(1-np.cos(f))/2+.05*np.sin(f*.5+i)], 1))
    o.append([(-1., .0)]); return np.vstack(o)
def kivrim(p, w, h): return np.asarray(p, np.float64)+_kiv()*np.array((w, h))          # p: sağ ucu; sola w, yukarı h
def kiv_say(n, adim=26): return int(round(kis(n, 0, 9)*adim))+1                        # n heceye gelen nokta sayısı
