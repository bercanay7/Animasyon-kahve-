"""Kapak denemeleri: python kapak.py -> VERI/k/*.jpg (1280x720, 2 kat çizilip küçültülür)"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); os.environ['BOY'] = '1440'
from motor import *
T = '/tmp/claude-0/s/168265060195/scratchpad/truva/'; os.makedirs(T+'k', exist_ok=True)
def yazi(F, s, x, y, b, renk=(1, 1, 1), hiza='lm', golge=.75, ad='bebas', gen=1.):
    """x,y,b 1080p birimi"""
    f = font(ad, int(b*S)); im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).text((x*S, y*S), s, font=f, fill=255, anchor=hiza); m = np.asarray(im).astype(f32)/255
    if gen != 1.: M = np.array([[gen, 0, x*S*(1-gen)], [0, 1, 0]], f32); m = cv2.warpAffine(m, M, (W, H))
    for r, g in ((30, .55), (7, .9)): d = cv2.GaussianBlur(m, (0, 0), r*S); F *= 1-np.clip(d*1.6, 0, 1)[..., None]*golge*g
    F *= 1-m[..., None]; F += m[..., None]*np.array(renk, f32); return F
def yaz_(ad, F): o = cv2.resize(bitir(F, 1, .55, .008), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(T+f'k/{ad}.jpg', o, [1, 95])
def yakin(ad, x, y, z, ayna=False):                      # 8x yakın plan resminden kare
    j = json.load(open(T+'yakin/yer.json'))[ad]; im = cv2.imread(T+f'yakin/{ad}.png'); k = j['olcek']; q = z*S/k; M = np.array([[q, 0, W/2-(x-j['x0'])*k*q], [0, q, H/2-(y-j['y0'])*k*q]], f32); F = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA if q < .7 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT).astype(f32)/255; m = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), M, (W, H)).astype(f32)/255; return F, cv2.GaussianBlur(cv2.erode(m, np.ones((41, 41))), (0, 0), 24)[..., None]
def at_(kam, bakis, kar=(.02, .42), g=.82):                # atın yüzü: 8x baş + yeniden boyanmış gözler (at_goz.py)
    import at_goz; K = levha('levha').ciz(kam); at_goz.at_yuz(K, kam, bakis=bakis); isikla(K, 0, -.7, -.6, .6, 1.); F, E = K
    if kar: F *= (1-g*sg(uu, *kar))[..., None]
    return parla(ton(F, (1.0, 1., 1.0), 1.16), .88, 20, .22)
def A_():                                              # atın yüzü, göz bize; altta tek söz (başlık soruyu sorar, kapak cevabı fısıldar)
    F = at_((1880, 2372, 2.75), (-.28, .05)); yazi(F, 'DUYDU', 1130, 400, 420); yazi(F, 'LAR', 1130, 775, 420, (.20, .74, 1.)); yaz_('A', F)
def A2_():
    F = at_((1720, 2360, 2.9), (-.28, .05), None); F *= (1-.88*sg(vv, .22, .62))[..., None]; yazi(F, 'DUYDULAR', 960, 850, 400, hiza='mm', renk=(.20, .74, 1.)); yaz_('A2', F)
def D_():                                              # tek göz, dev; altında söz
    F = at_((1712, 2392, 7.6), (-.28, .05), None); F *= (1-.72*sg(vv, .15, .75))[..., None]; yazi(F, 'İÇERİDEN SES GELDİ', 960, 905, 265, hiza='mm'); yaz_('D', F)
def E_():                                              # göz solda, sağda tek sözcük üstüne iki satır
    F = at_((1795, 2370, 4.1), (-.28, .05), (.10, .5), .88); yazi(F, 'DÖRT KEZ', 1130, 400, 300); yazi(F, 'DUYDULAR', 1130, 690, 300, (.20, .74, 1.)); yaz_('E', F)
def B_():                                              # atın içi: bütün gözler bize
    import ic2; F = ic2.ic(3.15, olay=[(0, 'dinle'), (1.62, 'suclu'), (2.0, 'biz')], ses=1.62, isik=1.7, aci=-.12, salla=0., kam=(985, 470, 1.16)); F = np.clip(F, 0, None)**.84; F = parla(ton(F, (1, 1, 1), 1.10, 1.08), .9, 20, .2); F *= (1-.80*sg(vv, .30, .82))[..., None]; yazi(F, 'DUYDUN MU?', 960, 900, 300, hiza='mm', renk=(.20, .74, 1.)); yaz_('B', F)
def C_():                                              # atın yüzü ve içerideki gözler
    kam = (1890, 2352, 2.62); K = levha('levha').ciz(kam); F, E = K; Y, m = yakin('at_yuz', *kam); F[:] = F*(1-m)+Y*m; isikla(K, 0, -.7, -.6, .55, 1.); F *= (1-.80*sg(uu, .02, .42))[..., None]; F = parla(ton(F, (1.04, 1., .98), 1.12), .86, 20, .25); yazi(F, 'İÇERİDE', 1130, 360, 330); yazi(F, 'BİRİ VAR', 1130, 690, 330, (.20, .74, 1.)); yaz_('C', F)
def ic_delik(K, kam, x, y, sc, merkez=(1500, 480), gen=985, guc=2.35, isik=.35, aci=-.2, goz_isik=.85):      # açık kapağın ardında gerçekten atın içi: sus işareti yapan ihtiyar, ağzı kapatılan asker
    import ic2, at_kapak as ak; F, E = K; Q = ak._ekran(ak._yer(ak.DELIK, x, y, sc, 0), kam); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(Q*8).astype(np.int32)], 255, cv2.LINE_AA, 3); (x0, y0), (x1, y1) = Q.min(0), Q.max(0)
    z = 1920/gen*.62; I = ic2.ic(3.15, olay=[(0, 'dinle'), (1.62, 'suclu'), (2.0, 'biz')], ses=1.62, isik=isik, aci=aci, goz_isik=goz_isik, salla=0., kam=(merkez[0], merkez[1], z)); I = np.clip(I*guc, 0, None)**.88; k = (x1-x0)/(gen*z*S); M = np.array([[k, 0, (x0+x1)/2-k*W/2], [0, k, (y0+y1)/2-k*H/2]], f32); I = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_AREA if k < .7 else cv2.INTER_LINEAR)
    m = m.astype(f32)/255; ic = np.clip(cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/(26*S), 0, 1)[..., None]; m = m[..., None]; F *= 1-m; F += I*m*(.25+.75*ic); return K
def F_(ad='F', soz=('DÖRT KEZ', 'DUYDULAR'), b=(246, 246), kam=(2240, 2690, 1.09), sc=2.12, L=(2105, 2960), ac=.70, **kw):    # atın başı, böğründe açılan kapak, içeride askerler; sağda habersiz kalabalık
    import at_goz, at_kapak as ak; K = levha('levha').ciz(kam); x, y = L[0]-200*sc, L[1]+830*sc; koy(K, 'l_at', kam=kam); ak.kapak(K, kam, ac=ac, x=x, y=y, sc=sc); D = K[0].copy(); ic_delik(K, kam, x, y, sc, **kw)
    q, _ = ak.acik(ac); P = ak._ekran(ak._yer(np.asarray(q), x, y, sc, 0), kam); u = np.zeros((H, W), np.uint8); cv2.fillPoly(u, [np.round((P+np.array([[0, 0], [0, 0], [0, 26*S*sc*.6], [0, 26*S*sc*.6]]))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); u = u.astype(f32)[..., None]/255; K[0][:] = K[0]*(1-u)+D*u      # kanat ve kalınlığı önde kalır
    at_goz.at_yuz(K, kam, bakis=(-.28, .05)); isikla(K, 0, -.7, -.6, .55, 1.); F, E = K
    F *= (1-.93*sg(uu, .06, .40)*(1-.70*sg(vv, .34, .62)))[..., None]; F = parla(ton(F, (1, 1, 1), 1.16), .9, 20, .2); yazi(F, soz[0], 1102, 178, b[0]); yazi(F, soz[1], 1102, 408, b[1], (.20, .74, 1.)); yaz_(ad, F)
def mentese(F, x, y, boy, aci, en=30.):                # yalın altın menteşe: kayış + üç çivi (1080p birimi). Levhanın kendi halkaları bu boyda karalama gibi duruyordu
    c, n = math.cos(aci), math.sin(aci); T = lambda P: np.round((np.array(P, np.float64) @ np.array([[c, n], [-n, c]])+(x, y))*S*8).astype(np.int32)
    def dolu(P, renk, bul=0.):
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [T(P)], 255, cv2.LINE_AA, 3); m = m.astype(f32)/255; m = cv2.GaussianBlur(m, (0, 0), bul*S) if bul else m; F[:] = F*(1-m[..., None])+m[..., None]*np.asarray(renk, f32)
    def kayis(e, u0, u1): t = np.linspace(0, math.pi, 14); a = [(u0, -e), (u1-e, -e*.78)]; a += [(u1-e+e*.9*math.sin(q), -e*.78*math.cos(q)) for q in t]; return a+[(u1-e, e*.78), (u0, e)]
    dolu(kayis(en*.62+7, -en*.9, boy+7), (.03, .03, .035), 1.2); dolu(kayis(en*.62, -en*.7, boy), (.10, .27, .42)); dolu([(q[0], q[1]*.30-en*.26) for q in kayis(en*.62, -en*.4, boy-10)], (.20, .44, .62), 1.6)
    t = np.linspace(0, 2*math.pi, 24); dolu([(-en*.7+en*.62*math.cos(q), en*.95*math.sin(q)) for q in t], (.03, .03, .035), 1.); dolu([(-en*.7+en*.40*math.cos(q), en*.72*math.sin(q)) for q in t], (.13, .33, .50))
    for u in (.22, .50, .76): dolu([(boy*u+4.6*math.cos(q), 4.6*math.sin(q)) for q in t], (.05, .06, .08), .6)
    return F
def H_(ad='H', merkez=(1650, 592), gen=520, guc=2.9, isik=.45, aci=-.35, soz=('DÖRT KEZ', 'DUYDULAR'), kam=(2240, 2690, 1.09), sc=2.12, L=(2105, 2960), ac=.70, dene=False, halka=False):
    """F'nin son hali (kör test): delik simsiyah, içinden tek büyük yüz: parmağı dudağında. Göğüs gölgede, menteşeler yalın, kapağın ucu karanlıkta kaybolmuyor"""
    import at_goz, ic2, at_kapak as ak; K = levha('levha').ciz(kam); x, y = L[0]-200*sc, L[1]+830*sc; koy(K, 'l_at', kam=kam); koy0 = ak.M.koy; ak.M.koy = lambda K, p, *a, **k: K if p == 'l_halka' and not halka else koy0(K, p, *a, **k); ak.kapak(K, kam, ac=ac, x=x, y=y, sc=sc); ak.M.koy = koy0; D = K[0].copy(); F, E = K
    Q = ak._ekran(ak._yer(ak.DELIK, x, y, sc, 0), kam); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(Q*8).astype(np.int32)], 255, cv2.LINE_AA, 3); (x0, y0), (x1, y1) = Q.min(0), Q.max(0); z = 1920/gen*.62
    I = ic2.ic(3.15, olay=[(0, 'dinle'), (1.62, 'suclu'), (2.0, 'biz')], ses=1.62, isik=isik, aci=aci, goz_isik=1., salla=0., kam=(merkez[0], merkez[1], z)); I = np.clip(I*guc, 0, None)**.92
    wx, wy = (xx/S-960)/z+merkez[0], (yy/S-540)/z+merkez[1]
    if dene: return yaz_(ad, I)
    yuz_ = np.clip(np.exp(-(((wx-1676)/150)**2+((wy-590)/215)**2)**1.9)*1.2, 0, 1); I = I*(yuz_)[..., None]
    pd = sg(wy, 640, 660)*(1-sg(wy, 790, 830)); par = np.exp(-((wx-1632)/19)**4)*pd; cev = np.exp(-((wx-1632)/62)**2)*pd*(1-par); I = I*(1-.62*cev)[..., None]*(1+.62*par)[..., None]                                # parmak sakaldan ayrılır
    k = (x1-x0)/(gen*z*S); M = np.array([[k, 0, (x0+x1)/2-k*W/2], [0, k, (y0+y1)/2-k*H/2]], f32); I = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_AREA if k < .7 else cv2.INTER_LINEAR); m = m.astype(f32)[..., None]/255; F *= 1-m; F += (I+np.array((.014, .010, .010), f32))*m
    q, _ = ak.acik(ac); P = ak._ekran(ak._yer(np.asarray(q), x, y, sc, 0), kam); u = np.zeros((H, W), np.uint8); cv2.fillPoly(u, [np.round((P+np.array([[0, 0], [0, 0], [0, 26*S*sc*.6], [0, 26*S*sc*.6]]))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); u = u.astype(f32)[..., None]/255; go = np.clip(cv2.distanceTransform((u[..., 0] < .5).astype(np.uint8), cv2.DIST_L2, 5)/(74*S), 0, 1); K[0][:] = K[0]*(1-m*(1-(.06+.94*go*go*(3-2*go)))[..., None]); K[0][:] = K[0]*(1-u)+D*u      # kapağın gölgesi alna düşer
    F = K[0]
    a0, b0, c0, d0 = [int(v*S) for v in (604, 512, 648, 660)]; g = np.clip(F[b0:d0, a0:c0]*255, 0, 255).astype(np.uint8); ko = cv2.dilate((g.max(2) < 135).astype(np.uint8), np.ones((7, 7), np.uint8)); ko[int((640-512)*S):] = 0; F[b0:d0, a0:c0] = cv2.inpaint(g, ko, 7, cv2.INPAINT_TELEA).astype(f32)/255      # menteşesiz: çizilen her menteşe küçük boyda flüt ya da adamcık sanıldı; halkadan artan boş çizgi de silinir
    at_goz.at_yuz(K, kam, bakis=(-.28, .05)); isikla(K, 0, -.7, -.6, .55, 1.); F, E = K
    F *= (1-.90*sg(vv, -.22, .62)*(1-sg(uu, -.44, -.36)))[..., None]                                                    # göğüs gölgeye iner (küçük boyda insan bedeni sanılıyordu)
    F *= (1-.93*sg(uu, .06, .40)*(1-.72*sg(vv, -.04, .22)))[..., None]; F = parla(ton(F, (1, 1, 1), 1.16), .9, 20, .2); yazi(F, soz[0], 1102, 178, 246); yazi(F, soz[1], 1102, 408, 246, (.20, .74, 1.)); yaz_(ad, F)
def F2_(): F_('F2', ('İÇİNDE', 'BİRİ VAR'), (268, 268))
def F3_(): F_('F3', ('SES', 'GELDİ'), (290, 330))
def G_():                                              # yalnız kapak: karanlıkta gözler, kocaman
    import at_kapak as ak; from delik import delik_goz; kam = (2010, 3040, 3.55); K = levha('levha').ciz(kam); ak.kapak(K, kam, ac=.60); x, y = ak.AYAK; delik_goz(K, kam, [(1968, 3012, 40, .06, 46), (1925, 3095, 31, .12, 36), (2046, 3050, 30, -.06, 36)]); isikla(K, 0, -.7, -.6, .6, 1.); F, E = K; F = parla(ton(F, (1, 1, 1), 1.12), .9, 20, .2); yazi(F, 'DUYDULAR', 960, 175, 300, hiza='mm', renk=(.20, .74, 1.)); yaz_('G', F)
if __name__ == '__main__':
    for a in (sys.argv[1:] or 'ABC'): globals()[a+'_']()
