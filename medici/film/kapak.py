"""Kapaklar. python kapak.py [ABC] -> ../kapak/kapak_A.jpg (1280x720)"""
import os, sys; SEC = sys.argv[1] if len(sys.argv) > 1 else 'ABC'; sys.argv = ['film.py']; os.environ.setdefault('OLC', '1')
import film, s_ab; from s_ab import *; from canli import *; _S = s_ab._S
BB = skia.Typeface.MakeFromFile([os.path.join(d, f) for d, _, F in os.walk(os.path.dirname(os.path.abspath(__file__))+'/../..') for f in F if 'ebas' in f and f.endswith('.ttf') and 'node_modules' not in d][0])
FIL = (243, 234, 215); ALT = (255, 184, 64); KIR = (240, 78, 48); DK = os.environ.get('MED', '/tmp/claude-0/s/591165240433/scratchpad/med')
def yazi_(im, L, x=66, y=300, boy=310, ara=.93):
    s = skia.Surface(1920, 1080); c = s.getCanvas(); c.clear(0); f = skia.Font(BB, boy); f.setSubpixel(True)
    for i, (q, r) in enumerate(L): c.drawString(q, x, y+i*boy*ara, f, skia.Paint(AntiAlias=True, Color=skia.Color(*r)))
    a = s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType).astype(f32); m = a[..., 3:]/255; g = cv2.GaussianBlur(m[..., 0], (0, 0), 26)[..., None]; g2 = cv2.GaussianBlur(m[..., 0], (0, 0), 7)[..., None]
    im = im.astype(f32)*(1-np.clip(g*.70+g2*.55, 0, .88)); return np.clip(im*(1-m)+a[..., 2::-1]*m, 0, 255).astype(np.uint8)
def A():
    """Fatih ve önünde sökülüp alınmış bir adamın boşluğu"""
    O = duvar(-60, -60, 1980, 1140, 'lapis', 330, 150, 901, -.50); S_ = uygula(tasi(1010, 1090)@olc(-.80, .80)@tasi(0, -738), _S)
    O += [Parca(S_+A_, 'altin', 700+i, ton=.25, dikis=0, a=.9, parla=0) for i, A_ in enumerate([np.array([[-5., 0]]), np.array([[5., 0]]), np.array([[0., -5]])])]+[Parca(S_, 'kara', 710, .3, 1.2, -.55, dikis=0, parla=0)]
    return yazi_(kare(O+fatih_bas(0., 1500, 420, 3.15, bak=-.55, kas=.45, egik=.04)), [('NEDEN', FIL), ('VERDİ?', ALT)], y=325, boy=345)
def B():
    """aralık kapı, ışıkta bekleyen adam, içeri uzanan mektup"""
    O = duvar(-60, -60, 1980, 1140, 'porfir', 300, 136, 903, -.62)+doseme(960, 1140, 1400, 760, 'gri', 'karanlik', 3, 18, 330, 904, -.5)
    O += kapi(1430, 966, 520, 860, .82, .82, 1., s=905, kton=-.1)+T(golge(tam('katil'), .95, 'karanlik'), tasi(1430, 966)@olc(.86)@tasi(0, -738))+kapi_isigi(1430, 966, 520, .85, 300, 1.)
    return yazi_(kare(O), [('BU ADAMI', FIL), ('BİZE VER', ALT)], y=330, boy=270)
def C():
    """Fatih, elinde o mektup: tek kelime"""
    O = duvar(-60, -60, 1980, 1140, 'malakit', 330, 150, 907, -.55)+yari('fatih', 0., 1440, 330, 2.7, egik=.05, bak=-.2, kas=.4)
    O += T(zarf(), tasi(1010, 850)@don(-.08)@olc(.85))+uzan((1272, 700), (1190, 880), 'kizil', (190, 172, 116), 170, elo=3.0, tut=.9, manset='altin')
    return yazi_(kare(O), [('KATİLİ', KIR), ('GERİ VERDİ', FIL)], y=300, boy=290)
if __name__ == '__main__':
    os.makedirs('../kapak', exist_ok=True)
    for ad in SEC: im = cv2.resize(globals()[ad](), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(f'../kapak/kapak_{ad}.jpg', im, [1, 94]); cv2.imwrite(f'{DK}/kucuk_{ad}.png', cv2.resize(im, (168, 94), interpolation=cv2.INTER_AREA))
