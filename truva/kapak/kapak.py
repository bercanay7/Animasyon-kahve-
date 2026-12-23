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
def F_(ad='F', soz=('DÖRT KEZ', 'DUYDULAR'), b=(258, 258)):    # atın başı, böğründe açılan kapak, karanlıkta gözler; sağda kalabalık
    import at_goz, at_kapak as ak; from delik import delik_goz; kam = (2300, 2672, 1.09); K = levha('levha').ciz(kam); sc = 1.74; L = (2072, 2912); x, y = L[0]-200*sc, L[1]+830*sc; ak.kapak(K, kam, ac=.64, x=x, y=y, sc=sc); delik_goz(K, kam, [(1967, 3010, 47, .06, 54), (1934, 3090, 38, .10, 45), (2052, 3046, 34, -.06, 41)], x=x, y=y, sc=sc); at_goz.at_yuz(K, kam, bakis=(-.28, .05)); isikla(K, 0, -.7, -.6, .55, 1.); F, E = K
    F *= (1-.93*sg(uu, -.02, .34)*(1-.62*sg(vv, .30, .62)))[..., None]; F = parla(ton(F, (1, 1, 1), 1.16), .9, 20, .2); yazi(F, soz[0], 1072, 200, b[0]); yazi(F, soz[1], 1072, 442, b[1], (.20, .74, 1.)); yaz_(ad, F)
def F2_(): F_('F2', ('İÇİNDE', 'BİRİ VAR'), (268, 268))
def F3_(): F_('F3', ('SES', 'GELDİ'), (290, 330))
def G_():                                              # yalnız kapak: karanlıkta gözler, kocaman
    import at_kapak as ak; from delik import delik_goz; kam = (2010, 3040, 3.55); K = levha('levha').ciz(kam); ak.kapak(K, kam, ac=.60); x, y = ak.AYAK; delik_goz(K, kam, [(1968, 3012, 40, .06, 46), (1925, 3095, 31, .12, 36), (2046, 3050, 30, -.06, 36)]); isikla(K, 0, -.7, -.6, .6, 1.); F, E = K; F = parla(ton(F, (1, 1, 1), 1.12), .9, 20, .2); yazi(F, 'DUYDULAR', 960, 175, 300, hiza='mm', renk=(.20, .74, 1.)); yaz_('G', F)
if __name__ == '__main__':
    for a in (sys.argv[1:] or 'ABC'): globals()[a+'_']()
