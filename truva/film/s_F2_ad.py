"""F2'nin başı. ad: "Benim adımdı" (F07): kocaman beyaz mine şerit yüzünün önünde durur, biz arkasından görürüz (yazı okunmaz); bıçağın gölgesi yüzü ortadan keser.
dinle: masalı dinleyen üç yüz (s_F_dinle): "sunağa"dan önce gülüşleri söner, "bir daha göremeyeceğim"de gözleri dolar."""
from motor import *
from zaman import A
import sys, oyun as O, portre as P, masal as M, s_F_dinle as D
tBNM, tADI, eAD = A('F07@Benim'), A('F07@adımdı'), A('F07$')
tB0 = A('F07@aldı')+.40                               # F1'den düz kesme (s_F.SINIR bunu okur)
tD0 = eAD+.12; tD1 = A('F08')-.06                     # dinleyenler (gülüş söner)
tG0, tG1 = A('F09@bir')+.22, A('F09@göremeyeceğim')+.74      # dinleyenler (göz dolar)
tGLG = tADI+.10                                       # bıçağın gölgesi yüze oturur
k0 = (960., 540., 1.); f32 = np.float32; s_ = lambda t, a, b: float(sg(t, a, b))
def golge_bicak(t):
    """bıçağın gölgesi: ağır, geniş sırtlı kurban bıçağı; yukarıdan, sapından döner"""
    u = kis((t-tGLG+.17)/.19); u = u**2.2; a = -.66*(1-u)-.165+(.035*math.exp(-9*(t-tGLG-.02))*math.sin(34*(t-tGLG-.02)) if t > tGLG+.02 else 0.); B = [(0, -60), (6, 180), (2, 470), (-14, 690), (-46, 860), (-86, 980), (-96, 940), (-128, 800), (-158, 620), (-172, 420), (-166, 210), (-128, 60), (-118, -60)]; c, s = math.cos(a), math.sin(a); X0, Y0 = 1086., -150.
    Q = egri([(X0+x*c-y*s, Y0+x*s+y*c) for x, y in B], 160); m = np.zeros((H//2, W//2), np.uint8); cv2.fillPoly(m, [np.round(Q*S/2*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.resize(cv2.GaussianBlur(m, (0, 0), 1.5*S+.4), (W, H), interpolation=cv2.INTER_LINEAR).astype(f32)[..., None]/255*s_(t, tGLG-.20, tGLG-.12)
def ad(t):
    K = M.zemin(k0, t, guc=.62, yildiz=.6); F, E = K; F += (np.exp(-(((uu-.2)/.9)**2+((vv+.9)/1.1)**2))*.05)[..., None]*np.array((.36, .72, 1.), f32)
    ba = O.gec(t, [(0, .42), (tBNM-.08, .02), (tGLG, -.18)], .30, .05, .08); y_ = t-tBNM; gz = (-.55, .35) if y_ < -.02 else (-1.+.45*kis((y_)/.10)*(1-kis((y_-.02)/.34)), -.18+.06*math.sin(y_*19)) if t < tGLG-.04 else (-.72, -.62); ag = .04+.13*s_(t, tADI, tADI+.2); kp = max(O.zarf(t, tBNM-.16, .06, .02, .09), O.zarf(t, tGLG-.02, .05, .02, .10))
    x, y, b = 1150., 640., 1080.; P.sinon(K, x, y, b, bakis=gz, kirp=kp, agiz=ag, bas=ba, nefes=.5+.5*math.sin(t*2.6), golge=.35)
    F *= 1-golge_bicak(t)*np.array((.66, .74, .78), f32)
    u = cik(kis((t-tB0+.10)/(tBNM-tB0+.02))); sx, sy = -260+(520+260)*u, 250+178*u+7*math.sin(t*2.1); r = -.20*(1-u)-.045+.012*math.sin(t*1.7); koy(K, 'l_serit_bos', sx, sy, k0, sc=3.55, rot=r, sx=-.86, golge=.5, gx=14, gy=22, gb=16)
    c, s = math.cos(r), math.sin(r); L = np.zeros((H//4, W//4), np.uint8)                     # yazı arkadan: harf değil, minenin içinden görünen bulanık lekeler
    for i, (dx, eg, h) in enumerate(((-300, .3, 74), (-196, -.35, 82), (-150, .35, 82), (-52, 0, 78), (4, -.5, 84), (60, 0, 78), (150, .9, 70), (206, 0, 78), (296, 0, 80), (322, -.6, 84))): p = [(dx+eg*h*q, h*q) for q in (-.5, .5)]; q = [(int((sx+a*c-b_*s)*S*4), int((sy+a*s+b_*c)*S*4)) for a, b_ in p]; cv2.line(L, q[0], q[1], 255, max(1, int(17*S/4)), cv2.LINE_AA, 4)
    L = cv2.resize(cv2.GaussianBlur(L, (0, 0), 3.4*S), (W, H), interpolation=cv2.INTER_LINEAR).astype(f32)[..., None]/255; F *= 1-L*.50; return parla(isikla(K, t, .3, -.6, guc=.7, altin=.9, cam=.6)[0], .80, 16, .34)
def dinle(t):
    if t < tG0-1: return D.dinle_plan(t, .30+.70*s_(t, tD0+.05, tD0+.55), 1., t0=None, yaklas=1.02+.05*kis((t-tD0)/1.))
    return D.dinle_plan(t, 1.30+.70*s_(t, tG0+.02, tG0+.50), 1.12, yaklas=1.12+.06*kis((t-tG0)/1.))
if __name__ == '__main__':
    from s_F2_bak import yaz, O_
    a = sys.argv[1:]; yaz([(v, bitir(ad(float(v)) if float(v) < tD0 else dinle(float(v)), int(float(v)*30))) for v in a[3:]], O_+a[0], int(a[1]), int(a[2])); print('tB0 tD0 tD1 tG0 tG1', tB0, tD0, tD1, tG0, tG1)
