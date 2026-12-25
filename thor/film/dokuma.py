"""Dokuma motoru: düz bir resmi yün dokumaya çevirir. Kumaş yerinde durur, resim ipliklerin renk değiştirmesiyle hareket eder.
Yapı gerçek örtüden (Nasjonalmuseet OK-08318): yatay çözgü sırtları, her sırtta yan yana eğik yün ilmekler, sıra atladıkça yarım kayma.
  K = Kumas(1920, 1080, sira=9.)          # sira: bir çözgü sırtının ekrandaki boyu (px)
  F = K.doku(resim, isik=None)            # resim: BGR float32 0..1, her boyda; çıktı 1080p BGR float32"""
import numpy as np, cv2
f32 = np.float32
def gurultu(h, w, olcek, tohum):
    r = np.random.default_rng(tohum); return cv2.resize(r.random((max(2, int(h/olcek)+2), max(2, int(w/olcek)+2)), f32), (w, h), interpolation=cv2.INTER_CUBIC)
class Kumas:
    def __init__(s, w, h, sira=9., oran=.46, egim=.34, tohum=3, eski=1.):
        s.w, s.h, s.sira = w, h, sira; il = sira*oran; r = np.random.default_rng(tohum); y, x = np.mgrid[0:h, 0:w].astype(f32)
        y2 = y+(gurultu(h, w, 260, tohum)-.5)*sira*1.5; x2 = x+(gurultu(h, w, 180, tohum+1)-.5)*sira*1.3          # el dokuması: sırtlar hafif dalgalı
        j = np.floor(y2/sira); v = y2/sira-j-.5; u0 = x2/il+.5*(j % 2)+v*egim*(sira/il)*np.where(j % 2 == 0, 1, 1); i = np.floor(u0); u = u0-i-.5
        ji, ii = j.astype(np.int32), i.astype(np.int32); R = r.random((ji.max()-ji.min()+2, ii.max()-ii.min()+2), f32); R2 = r.random(R.shape, f32); a, b = ji-ji.min(), ii-ii.min(); s.R = R[a, b]
        cx = (i+.5-.5*(j % 2))*il; cy = (j+.5)*sira; s.mx = np.clip(cx-(x2-x)*0+(R2[a, b]-.5)*il*.35, 0, w-3).astype(f32); s.my = np.clip(cy+(s.R-.5)*sira*.18, 0, h-3).astype(f32)
        # ilmek: ortası kabarık, kenarı çukur; lif çizgileri ilmek boyunca
        ku, kv = np.abs(u)*2, np.abs(v)*2; H = np.sqrt(np.clip(1-ku**2.2, 0, 1))*np.clip(1-kv**5., 0, 1)**.5; lif = gurultu(h, w, 1.1, tohum+5)*.6+gurultu(h, w, 2.2, tohum+6)*.4
        lx, ly = -.55, -.75; gx = -np.sign(u)*ku**1.6; gy = -np.sign(v)*kv**2.4; D = np.clip(.5+.5*(-(gx*lx+gy*ly)), 0, 1)
        g = np.clip(sira/9., .35, 1.6)                                              # iplik küçükken gölge yumuşar (moire olmasın)
        s.golge = ((.62+.40*H)*(.82+.36*D)*(1+(lif-.5)*.34*min(1, g))).astype(f32); s.golge = 1+(s.golge/s.golge.mean()-1)*min(1., .55+.45*g)
        s.ton = (1+(s.R-.5)*.16+(gurultu(h, w, sira*7, tohum+8)-.5)*.10*eski).astype(f32)                 # her ilmek biraz başka boyanmış
        ab = (np.sin(j*1.7+gurultu(h, w, 400, tohum+9)*9)*.5+.5)*.05*eski; s.ton *= (1-ab).astype(f32)     # abraj: boya partisi şeritleri
        s.kiv = (H**3*D).astype(f32)
        s.esik = (((ji+ii) % 2)*.5+((ji//2+ii) % 2)*.25+R2[a, b]*.25).astype(f32)                       # saydam örtü: ilmek ilmek seçilir
        s.satir, s.ix = (j-j.min()).astype(np.int32), x2.astype(f32); s.atki = r.random(int(j.max()-j.min())+3).astype(f32)      # sökülme: satır numarası, yatay yer
        kv2 = np.abs(v-.18*np.sin(x2/260+j*2.1))*2; tel = np.clip(1-(kv2/.62)**2, 0, 1); s.cozgu = ((.15+.85*tel**.7*(.84+.16*np.sin(x2*.8+v*6)))*(tel > 0)*(.72+.42*r.random(int(j.max()-j.min())+3)[(j-j.min()).astype(int)])).astype(f32)
        k = gurultu(h, w, 420, tohum+11)*.65+gurultu(h, w, 150, tohum+12)*.35; k = cv2.GaussianBlur(k, (0, 0), 14); ky, kx = np.gradient(k); s.dalga = np.clip(1+(-kx*.7-ky*1.0)*34, .72, 1.22).astype(f32)
    def doku(s, im, ortu=None, dalga=1., yas=.0, sok=None, cozuk=None):
        """ortu: (renk BGR, saydamsızlık 0..1) üstteki seyrek keten; yas: 0..1 solukluk"""
        h, w = im.shape[:2]; X, Y = s.mx*(w/s.w), s.my*(h/s.h); r = cv2.remap(im, X, Y, cv2.INTER_NEAREST)
        if ortu is not None: o_, al = ortu; al = cv2.remap(al, X, Y, cv2.INTER_NEAREST); r = np.where((al > s.esik)[..., None], cv2.remap(o_, X, Y, cv2.INTER_NEAREST), r)
        if yas: g_ = r@np.array([.114, .587, .299], f32); r = r*(1-.30*yas)+(g_[..., None]*np.array([.86, .97, 1.06], f32))*.30*yas; r = r*(1-.06*yas)+.035*yas
        G = s.golge*s.ton*(1+(s.dalga-1)*dalga); o = r*G[..., None]
        o += (s.kiv*.05)[..., None]*np.array([.80, .92, 1.], f32)*(1-r)                  # yün tüyünün ılık parlaması
        if sok is not None:                                                            # sok: her satırda ilmeklerin söküldüğü x sınırı (px); sağı çıplak çözgü teli
            m = s.ix > sok[np.minimum(s.satir, len(sok)-1)]; o = np.where(m[..., None], s.cozgu[..., None]*np.array([.42, .55, .64], f32)*.80+np.array([.030, .035, .050], f32), o)
        if cozuk is not None:                                                          # cozuk: 0..1 harita; ilmekler satır satır düşer, altında çözgü kalır
            c = cv2.remap(cozuk, X, Y, cv2.INTER_LINEAR); m = c > .12+.76*(s.atki[np.minimum(s.satir, len(s.atki)-1)]*.7+s.R*.3); o = np.where(m[..., None], s.tel(), o)
        return np.clip(o, 0, 1).astype(f32)
    def tel(s): return s.cozgu[..., None]*np.array([.42, .55, .64], f32)*.80+np.array([.030, .035, .050], f32)
if __name__ == '__main__':
    import sys, time
    T = '/tmp/claude-0/s/168265060195/scratchpad/thor/tam/'; a = cv2.imread(T+'OK-08318.jpg').astype(f32)/255; H, W = a.shape[:2]; O = []
    for (x, y, w, sr) in ((.05, .10, 2400, 7.), (.37, .16, 700, 10.), (.40, .185, 300, 16.)):
        h = int(w*9/16); X, Y = int(x*W), int(y*H); c = a[Y:Y+h, X:X+w]; c = cv2.GaussianBlur(c, (0, 0), max(1.2, w/500)); c = cv2.resize(c, (1920, 1080), interpolation=cv2.INTER_CUBIC); t = time.time(); K = Kumas(1920, 1080, sr); t1 = time.time(); F = K.doku(c); print(sr, round(t1-t, 2), round(time.time()-t1, 3)); O.append(F)
    cv2.imwrite('/tmp/claude-0/s/168265060195/scratchpad/thor/film/d1.jpg', np.vstack([np.hstack([cv2.resize(O[0], (960, 540), interpolation=cv2.INTER_AREA), cv2.resize(O[1], (960, 540), interpolation=cv2.INTER_AREA)]), np.hstack([cv2.resize(O[2], (960, 540), interpolation=cv2.INTER_AREA), O[1][300:840, 500:1460]])])*255, [1, 92])
