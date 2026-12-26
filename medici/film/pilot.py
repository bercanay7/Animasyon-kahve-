"""Pilot: bir mektup Floransa'dan çıkar, Fatih'e varır. python pilot.py KLASOR ISCI ; ya da: python pilot.py kare 12.5 23 cikti.png"""
import sys, subprocess
from yer import *
FPS = int(os.environ.get('FPS', '30')); SON = 45.
def zarf(k=1.): return ad_(mektup(620, 400), 'zarf')
def s_mektup(t):
    u = ara(t, -.3, 1.5); q = T(zarf(), tasi(960+(1-u)*700, 500+(1-u)*820)@don(-.06-(1-u)*.9)); return [p.kop(kalk=(1-u)) for p in q]
def s_flo(t): return floransa()
_gemi = ad_(gemi(1.), 'yelken', ('fildis',))
def _g(t, x, y, k): return T(_gemi, tasi(x, y+7*math.sin(t*1.5))@don(.035*math.sin(t*1.15))@olc(k))
def s_acik(t): return ufuk([('gece', .0), ('porfir', .02), ('mercan', -.08), ('siena', .06)], -20, 700, 41)+[Parca(daire(1500, 520, 74), 'altin', 5, dikis=.8, ton=.15)]+dalga(t, 640, 1080, 6)+_g(t, 1240-(t-10)*22, 860, 1.35)
def s_ist(t): return istanbul()+dalga(t, 800, 1080)+_g(t, 1240-(t-10)*22, 905, 1.0)
def goz_(t, L): return 1-max([math.exp(-((t-x)/.085)**2) for x in L]+[0])
_duv = cinili(-40, -20, 1980, 1100)
def s_fatih(t):
    W_ = kemer(450, 800, 470, 620, .9); M = T(istanbul()+dalga(t, 800, 1080)+T(gemi(.8), tasi(1330-(t-24)*9, 884+4*math.sin(t*1.5))), tasi(-350, 180)@olc(.72)); by = 3*math.sin(t*1.3)
    bak = -1.1*ara(t, 27, 27.6)+1.1*ara(t, 30.6, 31.2); kas = .5*ara(t, 30.8, 31.4)-.35*ara(t, 27.4, 28.2)*(1-ara(t, 30.6, 31.2)); egik = .055*ara(t, 27, 27.8)*(1-ara(t, 30.5, 31.4)); kaf = yuz(burun=.9, kemer_=.75, goz=goz_(t, (26.3, 28.9, 32.2))*(1-.28*ara(t, 27, 27.5)*(1-ara(t, 30.6, 31.1))), bak=bak, kas=kas)+sakal('agac', .35, .04)+ad_(kavuk(), 'yelken', ('kalsedon',))
    F = boyun()+govde('kizil', 'agac', 1.12, 'lapis', 'altin')+T(kaf, don(-egik, 16, 60)); F = T(etiket(F, 'fatih') if t > 30 else F, tasi(1290, 470+by)@olc(2.25)); b = A(705, 838+by*1.4-26*ara(t, 26.6, 27.6)+20*ara(t, 31, 32)); in_ = ss((t-31.8)/1.6); b = b*(1-in_)+A(1250, 1390)*in_; K = kol((1190+50*in_, 760+by), (930+320*in_, 1070+20*in_), b, 'kizil', (190, 168, 104), elo=2.6, tut=.75, manset='altin')
    return _duv+[Parca(kemer(450, 836, 560, 712, .9), 'fildis', 3, .1, 1., -.1, (.1, .3), dikis=1.1, ad='#pencere'), Parca(kemer(450, 818, 512, 664, .9), 'kizil', 4, .1, dikis=.8, ad='#pencere')]+kirp(M, W_)+T(mektup(250, 164), tasi(b[0]-62, b[1]-46)@don(-.12))+ad_(K, '#kol')+F
_mad = T([q if q.ad else q.kop(ad='yeni') for q in madalyon(430, T(etiket(doktur(fatih()), 'fatih'), tasi(20, 60)@olc(2.35)))], tasi(960, 440)@olc(.8))
def s_mad(t): return _mad
SAHNE = [(0, s_mektup, None), (4.4, s_flo, 7.2), (10.4, s_acik, 13.2), (16.2, s_ist, 18.8), (21.8, s_fatih, 25.0), (33.4, s_mad, 36.4)]     # (dönüşüm başı, sahne, dönüşüm sonu)
KAM = [(0, 960, 540, 1.10), (4.4, 960, 520, 1.0), (7.2, 960, 540, 1.0), (10.4, 850, 500, 1.22), (13.2, 960, 560, 1.0), (16.2, 960, 540, 1.04), (18.8, 960, 540, 1.0), (21.8, 1010, 640, 1.42), (25., 960, 540, 1.0), (33.4, 1010, 520, 1.13), (36.4, 960, 540, 1.0), (45, 960, 500, 1.06)]
SOZ = [(1.5, 4.7, 'Yıl 1479. Floransa’dan bir mektup yola çıkıyor.'), (13.0, 16.4, 'Mektupta bir adam isteniyor.'), (18.6, 21.8, 'İstenen adam İstanbul’da.'), (27.4, 32.2, 'Fatih onu neden versin?')]
_don = {}
def sahne(t):
    i = max(k for k, q in enumerate(SAHNE) if q[0] <= t+1e-6); a, f, b = SAHNE[i]
    if b is None or t >= b: return f(t)
    if i not in _don: _don[i] = Donus(SAHNE[i-1][1](a), f(b), tohum=i+20, yeni=(.58, .9) if f is s_mad else (.12, .6))
    return _don[i]((t-a)/(b-a))
def kam_(t):
    i = max(k for k, q in enumerate(KAM) if q[0] <= t+1e-6); i = min(i, len(KAM)-2); a, b = KAM[i], KAM[i+1]; u = ss((t-a[0])/(b[0]-a[0])); return kamera(a[1]+(b[1]-a[1])*u, a[2]+(b[2]-a[2])*u, a[3]*(b[3]/a[3])**u)
def kare_t(t):
    L = list(sahne(t))
    if t > 35.6:
        H_ = harfler('MEDICI', 960, 966, 150, font='Cinzel_900Black.ttf')
        for h in range(6): v = otur((t-35.8-h*.13)/.8); G_ = [q for q in H_ if q.ad == f'harf{h}']; c = np.vstack([q.P for q in G_]).mean(0) if G_ else A(0, 0); L += [q.t(tasi(0, (1-v)*260)@don((1-v)*.6*(-1)**h, *c)).kop(kalk=max(0, 1-v), a=min(1, v*3)) for q in G_] if v > 0 else []
    im = kare(L, kam_(t), isik=(t*.085) % 1.25-.1)
    for a, b, s in SOZ: im = yazi(im, s, 985, 72, min(ara(t, a, a+.45), 1-ara(t, b-.4, b)))
    k = ara(t, 0, .7)*(1-ara(t, SON-1.1, SON-.1)); return im if k > .995 else (im*k).astype(np.uint8)
def parca(a, b, y):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{PW}x{PH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', y], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(kare_t(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print(os.path.basename(y), flush=True); return y
if __name__ == '__main__':
    if sys.argv[1] == 'kare':
        T_ = [float(x) for x in sys.argv[2:-1]]; K = [cv2.resize(kare_t(t), (960, 540), interpolation=cv2.INTER_AREA) for t in T_]
        while len(K) % 2: K.append(np.zeros_like(K[0]))
        cv2.imwrite(sys.argv[-1], np.vstack([np.hstack(K[i:i+2]) for i in range(0, len(K), 2)]))
    else:
        from multiprocessing import Pool
        k, n = sys.argv[1], int(sys.argv[2]); os.makedirs(k, exist_ok=True); N_ = int(SON*FPS); A_ = 60*FPS//30; J = [(a, min(N_, a+A_), f'{k}/p{a:05d}.mp4') for a in range(0, N_, A_)]
        with Pool(n, maxtasksperchild=4) as p: Y = p.starmap(parca, J, chunksize=1)
        open(k+'/liste.txt', 'w').write(''.join(f"file '{os.path.abspath(y)}'\n" for y in Y)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', k+'/liste.txt', '-c', 'copy', k+'/film.mp4'], check=True); print('BITTI')
