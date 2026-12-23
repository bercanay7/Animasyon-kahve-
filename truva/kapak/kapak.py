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
def A_():                                              # atın yüzü, göz bize; sağda karanlık ve söz
    kam = (1890, 2352, 2.62); K = levha('levha').ciz(kam); F, E = K; Y, m = yakin('at_yuz', *kam); F[:] = F*(1-m)+Y*m; isikla(K, 0, -.7, -.6, .55, 1.); s = lambda x, y: ((x-kam[0])*kam[2]+960, (y-kam[1])*kam[2]+540)
    F *= (1-.80*sg(uu, .02, .42)*1.)[..., None]; F = ton(F, (1.04, 1., .98), 1.12); K = (F, E)
    x, y = s(1702, 2362); goz(K, x, y, 178, (.10, .22), 0, .20, .0); F = parla(F, .86, 20, .25)
    yazi(F, 'SES', 1150, 380, 430); yazi(F, 'GELDİ', 1150, 760, 430, (.20, .74, 1.)); yaz_('A', F)
def B_():                                              # atın içi: bütün gözler bize
    import ic; F = ic.ic(3.1, olay=[(0, 'dinle'), (1.62, 'suclu'), (2.35, 'biz')], ses=1.62, isik=2.1); F = np.clip(F, 0, None)**.80; F *= (1-.55*sg(-vv, .52, .95))[..., None]; F = ton(F, (1, 1, 1), 1.10, 1.15); yazi(F, 'DUYDUN MU?', 960, 128, 268, (.20, .74, 1.), 'mm'); yaz_('B', F)
def C_():                                              # atın yüzü ve içerideki gözler
    kam = (1890, 2352, 2.62); K = levha('levha').ciz(kam); F, E = K; Y, m = yakin('at_yuz', *kam); F[:] = F*(1-m)+Y*m; isikla(K, 0, -.7, -.6, .55, 1.); F *= (1-.80*sg(uu, .02, .42))[..., None]; F = parla(ton(F, (1.04, 1., .98), 1.12), .86, 20, .25); yazi(F, 'İÇERİDE', 1130, 360, 330); yazi(F, 'BİRİ VAR', 1130, 690, 330, (.20, .74, 1.)); yaz_('C', F)
if __name__ == '__main__':
    for a in (sys.argv[1:] or 'ABC'): globals()[a+'_']()
