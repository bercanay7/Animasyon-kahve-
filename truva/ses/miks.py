"""Anlatım + müzik + efekt + demir -> ana ses. Tek komut:  /root/.venv-buyut/bin/python3 miks.py
  Önce muzik.py'yi çalıştırır (zaman.json'ı ve film/s_*.py'deki anları okur; değişmeyen bölüm önbellekten gelir), sonra karıştırır, ölçer. python3 miks.py yalniz : yalnız karıştırma.
Çıktı (VERI/ses): ana.wav (48 kHz stereo, -14 LUFS, tepe en çok -1,5 dBTP), fon.wav (aynı miksin anlatımsız hâli), olcum.txt
Kural: söz varken müzik ve efekt sözün ALT dB altına oturtulur (satır satır ölçülüp ayarlanır, konuşma bandı ayrıca açılır); boşlukta kendi düzeyine kabarır. Ani vuruşlar (mızrak, toynak, düşüş) müzikle birlikte aşağı çekilmez: sözün VURUS_ALT dB altında kalır, duyulur. Demir hiç kısılmaz: hep aynı ses, anlatıcının DEMIR_ALT dB altında.
Donma: söz, müzik, ortam ve bütün kuyrukları aynı örnekte kesilir; demire kadar sayısal sessizlik (sustur). KAYIT: itiraftaki iki eski kayıt filmin kendi miksinden (söz + altındaki lir) alınır, üçü de aynı dar bant ve küçük odadan geçer."""
import os, sys, re, subprocess, time
import scipy.signal as _sg
from calgi import *
import muzik as M
ALT = 17.                                                # söz varken müzik+efekt kaç dB altta (istenen 16-18)
ALT_I = {'I': 16.}                                       # şarkının kendisi anlatılırken bir parça daha yakın
ALT_EN, VURUS_ALT = 16., 8.5                            # vuruşlar sayılınca da satır ortalaması en az 16 dB altta; tek vuruş (0,2 sn) sözün en çok 8 dB altına çıkar
TAVAN = 5.                                               # boşlukta müzik sözden en az bu kadar altta kalır
DEMIR_ALT, VO_LUFS, HEDEF, TEPE = 4., -15., -14., -1.5
KAYIT_ALT, KAYIT_LIR = 1., -1.                          # kayıtlar anlatıcının kaç dB altında; altlarındaki lirin filmdeki düzeyine eki (dB)
KISI = dict(L=('acik', -7.), K=('acik', -7.5), P=('acik', -13.))      # anlatıcı dışında konuşanlar o yerde duruyor: (mekân, yankı dB). İki kör dinleme de bağırışları "stüdyo mikrofonu gibi kuru" buldu
KIM = {q['id']: q['kim'] for q in __import__('json').load(open(f'{KOK}/../senaryo.json'))}
SOZ_KAZANC = {'A01': 4., 'E04': 6., 'N01': 2.5, 'G08': 2.5, 'F12': 1.5, 'K06': 2., 'E06': 1.5, 'L02': 1.5, 'F02': 1.5}      # ortancadan 4 dB'den çok kısık sözler (fısıltı, tek sözcük): telefonda kaybolmasın
VZ = 'highpass=f=75,equalizer=f=230:t=q:w=1.1:g=-1.5,equalizer=f=3600:t=q:w=1.2:g=1.8,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=160:makeup=2,deesser=i=0.25'
def ff(giris, af, cik=None, kanal=2):
    """float32 dizi -> ffmpeg süzgeci -> dizi (ya da dosya)"""
    c = ['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(1 if giris.ndim == 1 else 2), '-i', '-', '-af', af]; c += ['-c:a', 'pcm_s24le', cik] if cik else ['-f', 'f32le', '-ac', str(kanal), '-ar', str(SR), '-']; o = subprocess.run(c, input=giris.astype(f32).tobytes(), capture_output=True, check=True).stdout
    return None if cik else np.frombuffer(o, f32).reshape(-1, kanal) if kanal > 1 else np.frombuffer(o, f32)
def ebur(f):
    s = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; k = s[s.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)', k)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', k)[1]), float(re.search(r'LRA:\s+(-?[\d.]+)', k)[1])
ADIM = .05
GECIK = 144                                              # alimiter'ın ileri bakışı (attack=3 ms), örnek
def guc(x, on=None):
    """K ağırlıklı güç, 50 ms'lik kutular (LUFS değil, doğrusal). 60 sn'lik parçalarla, 1 sn örtüşmeyle: bellek az tutulsun. on: önce uygulanacak süzgeç"""
    x = x if x.ndim == 2 else x[:, None]; h = int(ADIM*SR); n = len(x)//h; p = np.zeros(n)
    for a in range(0, n, 1200):
        i0, b = max(0, a-20), min(n, a+1200); q = x[i0*h:b*h].astype(np.float64); y = kagir(on(q) if on else q); p[a:b] = (y**2).sum(1).reshape(-1, h).mean(1)[a-i0:]
    return p
L_ = lambda p: -.691+10*np.log10(np.maximum(p, 1e-14))
def entegre(p):
    """BS.1770 bütünleşik gürlük: 400 ms bloklar, -70 ve göreli -10 eşiği"""
    b = np.convolve(p, np.ones(8)/8, 'valid')[::2]; b = b[L_(b) > -70]; return float(L_(b[L_(b) > L_(b.mean())-10].mean()))
def tarak(x, z, D):
    """zamanla açılan süzgeç: z (0..1, 50 ms ızgara) ölçüsünde D(f) dB kısar. 2048'lik pencere, yarı örtüşme"""
    nf, h = 2048, 1024; w = np.sqrt(.5-.5*np.cos(2*np.pi*np.arange(nf)/nf)).astype(f32); f = np.fft.rfftfreq(nf, 1/SR); d = D(f).astype(f32); o = np.zeros_like(x)
    for c in range(x.shape[1]):
        q = np.concatenate([np.zeros(h, f32), x[:, c], np.zeros(nf, f32)]); n = (len(q)-nf)//h; y = np.zeros(len(q), f32); zz = np.interp((np.arange(n)*h)/SR, np.arange(len(z))*ADIM+ADIM/2, z).astype(f32)
        for a in range(0, n, 4096):
            b = min(n, a+4096); i = np.arange(nf)[None]+h*np.arange(a, b)[:, None]; F = sfft.rfft(q[i]*w, axis=1, workers=2); F *= np.power(f32(10), -zz[a:b, None]*d[None]/f32(20)); Y = sfft.irfft(F, nf, axis=1, workers=2)*w
            for k in (0, 1): T = Y[k::2]; s = (a+k)*h; y[s:s+T.size] += T.reshape(-1)
        o[:, c] = y[h:h+len(x)]
    return o
def sustur(x, a, b, f=.002):
    """a..b (video sn) arası sayısal sessizlik; uçlarda f sn'lik iniş ve çıkış"""
    q = int(f*SR); i, j = int(round(a*SR)), min(len(x), int(round(b*SR))); w = np.linspace(1, 0, q).astype(f32); w = w if x.ndim == 1 else w[:, None]; x[i-q:i] *= w; x[i:j] = 0; e = x[j:j+q]; e *= w[::-1][:len(e)]
def parcala(k, a, b):
    """donma satırın içindeyse satır iki parçadır: donma sürerken söz yoktur, müzik söze göre kısılmaz"""
    L = []
    for v, s_ in zip(M.DV, M.SD):
        if a < v-.02 and b > v+s_+.02: L.append((k+'a', a, v)); a = v+s_
    return L+[(k+'b' if L else k, a, b)]
def kayit_rengi(y, ref=None):
    """eski kayıt: dar bant, hafif doyma, küçük oda. ref: birinci kaydın uzun süreli spektrumu; ötekiler ona yaklaştırılır ki üçü aynı makineden çalsın -> (iki kanal ses, spektrum)"""
    y = yuk(alc(y.astype(np.float64), 3700, n=4), 240, n=3); y = y+.45*bant(y, 1000, 2100, n=1); F = np.geomspace(260, 3600, 13); q = np.abs(sfft.rfft(y, 1 << 17))**2; f = sfft.rfftfreq(1 << 17, 1/SR); S = np.array([10*np.log10(q[(f >= p/1.13) & (f < p*1.13)].mean()+1e-12) for p in F]); S -= S.mean()
    if ref is not None: X = sfft.rfft(y); y = sfft.irfft(X*10**(np.interp(np.log(np.maximum(sfft.rfftfreq(len(y), 1/SR), 1)), np.log(F), np.clip(.8*(ref-S), -7, 7))/20), len(y))
    p = np.sqrt((y**2).mean())*3.2; y = np.tanh(y/p*1.5)*p/1.5; return yankila(y*1.0, 'karin', -12), S if ref is None else ref
def main():
    t0 = time.time()
    if 'yalniz' not in sys.argv: subprocess.run([sys.executable, f'{KOK}/muzik.py'], check=True)
    vo = ff(oku(f'{VERI}/vo.wav').astype(f32), VZ, kanal=1); ca, ef_, dm = [oku(f'{M.CIK}/muzik_{q}.wav', SR, 2).astype(f32) for q in ('calgi', 'efekt', 'demir')]; n = len(ca); vo = np.pad(vo, (0, max(0, n-len(vo))))[:n]; ef_ = ef_-dm; ya = ca+ef_
    for k, g_ in SOZ_KAZANC.items(): c = M.Z.C[k]; tn = np.arange(len(vo))/SR; vo = vo*(10**(g_*np.interp(tn, [M.Z.video(c['s'])-.12, M.Z.video(c['s'])-.04, M.Z.video(c['e'])+.05, M.Z.video(c['e'])+.25], [0, 1, 1, 0])/20)).astype(f32)
    # anlatım: yalnız konuşulan yerlerin gürlüğü VO_LUFS
    for v, s_ in zip(M.DV, M.SD): sustur(vo, v, v+s_)
    ky = [(vo[int((M.Z.video(q['s'])-.004)*SR):int((M.Z.video(q['e'])+.02)*SR)].copy(), M.Z.video(q['s'])-.004, M.Z.video(q['a']-.05)-.004, M.Z.video(q['s']), M.Z.video(q['e'])) for q in M.KY]; [sustur(vo, a, b) for _, a, _, _, b in ky]          # kayıtlar ayrı yoldan gider
    pv = guc(vo); sv = pv > pv.max()*10**-4.2; satir = sum((parcala(k, M.Z.video(c['s']), M.Z.video(c['e'])) for k, c in M.Z.C.items()), [])+[(k, M.Z.video(q['s']), M.Z.video(q['e'])) for k, q in M.Z.Z['TEKRAR'].items()]; satir.sort(key=lambda q: q[1]); tt = np.arange(len(pv))*ADIM+ADIM/2
    ses_ = [k for k, a, b in satir if L_(pv[(tt > a) & (tt < b)].mean()) > -45]; tam = len(ses_)/len(satir); q = np.zeros(len(tt), bool)
    for k, a, b in satir: q |= (tt > a-.05) & (tt < b+.05)
    kv = 10**((VO_LUFS-L_(pv[q & sv].mean()))/20); vo *= f32(kv); pv *= kv*kv
    for k, a, b in satir:                                # donmadan sonra gelen iki hece ("…yordu", "uyudu") cümlenin sönen ucudur: kısıksa en çok 6 dB yükseltilir
        i = (tt > a) & (tt < b) & sv; g_ = float(np.clip(VO_LUFS-4.5-L_(pv[i].mean()), 0, 6)) if k[-1] == 'b' and i.any() else 0.
        if g_ > .1: j = slice(int(a*SR), int((b+.25)*SR)); vo[j] *= (10**(np.interp(np.arange(j.stop-j.start)/SR, [0, b-a+.05, b-a+.25], [g_, g_, 0])/20)).astype(f32); pv[(tt > a) & (tt < b)] *= 10**(g_/10); print(f'{k}: söz +{g_:.1f} dB')
    # söz zarfı: 120 ms önce kapanır, 0,55 sn'de açılır; 0,7 sn'den kısa arada açılmaz
    S_I = [M.Z.video(M.Z.Z['SAHNE'][q]) for q in 'IJ']; z = np.zeros(len(tt)); s0 = [(a, b) for k, a, b in satir]; B_ = []
    for a, b in s0: (B_ and a-B_[-1][1] < .70) and B_.__setitem__(-1, (B_[-1][0], b)) or B_.append((a, b))
    for a, b in B_:                                      # donmadan önceki sözün ardından müzik hemen açılır ki kesildiği duyulsun; çocuk şarkısında da çabuk
        c = (a-.22, a-.06, b, b+.01) if any(abs(v-b) < .02 for v in M.DV) else (a-.22, a-.06, b-.10, b+.06) if any(0 <= v-b < .5 for v in M.DV) else (a-.18, a-.05, b+.02, b+.32) if S_I[0] < a < S_I[1] else (a-.22, a-.06, b+.05, b+.60); c = (a-.42, a-.26, *c[2:]) if any(abs(v+s_-a) < .02 for v, s_ in zip(M.DV, M.SD)) else c; z = np.maximum(z, np.interp(tt, c, [0, 1, 1, 0], left=0, right=0))          # donmadan çıkan söz: müzik geri geldiğinde çoktan kısılmış olsun
    if 'B02_mine' in M.AN: a, b = M.Z.video(M.AN['B02_mine']), M.Z.video(M.A('B02@Üstünde')); z *= 1-.9*np.interp(tt, [a-.05, a+.06, b-.17, b-.03], [0, 1, 1, 0])          # mine donarken iki söz arasında müzik bir an açılır
    ko = lambda f: np.interp(np.log2(np.maximum(f, 20)), np.log2([20, 150, 320, 700, 3200, 5200, 9000, 24000]), [0, 1., 3., 3.8, 3.8, 3., 1.5, 1.5]); ca, ef_ = tarak(ca, z, ko), tarak(ef_, z, ko); ya = ca+ef_
    # satır satır düzey: müzik+efekt sözün ALT dB altına
    py, pm, pe = guc(ya), guc(ca), guc(ef_); G = []; V_ = {}; g = np.zeros(len(tt)); yl = {k: L_(py[(tt > a) & (tt < b)].mean()) for k, a, b in satir if ((tt > a) & (tt < b)).any()}; orta = float(np.median([q for q in yl.values() if q > -50]))
    for k, a, b in satir:
        i = (tt > a) & (tt < b); v = L_(pv[i & sv].mean()) if (i & sv).any() else VO_LUFS; v = V_[k] = float(np.clip(v, VO_LUFS-3, VO_LUFS+3)); p_ = np.sort(py[i])[len(py[i])//4:]; y = L_(np.minimum(p_, np.median(p_)*6.3).mean()) if i.any() else -99          # kısa vuruş bütün satırın müziğini aşağı çekmesin
        hd = v-(ALT_I.get(k[0], ALT)-float(np.clip(.25*(yl.get(k, orta)-orta), -1, 1)));                    # bestenin kabarışı bir desibellik payla sürer
        G.append((k, a, b, float(np.clip(hd-y, -24, 5)) if y > -60 else 0.))
    PAY = lambda k: .60 if k[-1] == 'b' else .30
    for j, (k, a, b, d) in enumerate(G): g += np.where((tt > a-PAY(k)) & (tt <= b+.30), d, 0)/np.maximum(1, sum(((tt > p-PAY(k2)) & (tt <= r+.30)).astype(int) for k2, p, r, _ in G[max(0, j-1):j+2]))
    ust = VO_LUFS-TAVAN; h = np.ones(8)/8; pk = L_(np.convolve(py, h, 'same')); bos = np.minimum(0, ust-pk); k_ = z*g+(1-z)*bos; w = np.hanning(9); k_ = np.convolve(np.pad(k_, 4, 'edge'), w/w.sum(), 'valid')
    # ani vuruşlar: efekt izinde 2 sn'lik ortancanın 5 dB'den çok üstüne sıçrayan yerler; satırın kısmasına uymaz, yalnız kendi tavanına iner
    Le = L_(pe); Lm = Le.copy()
    for v, s_ in zip(M.DV, M.SD): i, j = int(v/ADIM), int((v+s_)/ADIM)+1; Lm[i:j] = max(np.median(Le[i-20:i]), np.median(Le[j:j+20]))          # donmanın sessizliği ortancayı düşürmesin: ardındaki ortam vuruş sanılmasın
    tb = np.maximum(_sg.medfilt(Lm, 41), -50); w_ = np.clip((Le-tb-5)/4, 0, 1); Lt = Le.copy()
    for i in range(1, len(Le)): w_[i] = max(w_[i], w_[i-1]*.80); Lt[i] = max(Lt[i], Lt[i-1]-1.5)
    w_ = np.maximum(w_, np.roll(w_, -1)); Lt = np.maximum(Lt, np.roll(Lt, -1)); ke = k_+z*w_*np.maximum(0, np.minimum(0, VO_LUFS-VURUS_ALT-Lt)-k_); top = lambda: pm*10**(k_/10)+pe*10**(ke/10)
    fz = np.minimum(0, VO_LUFS-VURUS_ALT-L_(np.convolve(top(), np.ones(4)/4, 'same')))*z; fz = np.minimum(np.minimum(fz, np.roll(fz, 1)), np.roll(fz, -1)); w = np.hanning(7)[1:-1]; fz = np.convolve(np.pad(fz, 2, 'edge'), w/w.sum(), 'valid'); k_, ke = k_+fz, ke+fz
    t_ = top(); dz = np.zeros(len(tt))                  # vuruşlar sayılınca satır ortalaması ALT_EN'in altına düşmesin
    for k, a, b in satir:
        i = (tt > a) & (tt < b); u = (tt > a-.1) & (tt < b+.1); dz[u] = np.minimum(dz[u], -np.clip(ALT_EN+.2-(V_[k]-L_(t_[i].mean())), 0, 4)) if i.any() else dz[u]
    dz = np.convolve(np.pad(dz, 2, 'edge'), w/w.sum(), 'valid'); k_, ke = k_+dz, ke+dz; q = lambda k: np.interp((np.arange(n)+.5)/SR, tt, 10**(k/20)).astype(f32)[:, None]; ca *= q(k_); ef_ *= q(ke)
    for v, s_, u_ in zip(M.DV, M.SD, M.SUS): sustur(ca, v, v+u_); sustur(ef_, v, v+s_)
    # iki eski kayıt: filmin o anki sesi (söz + altındaki lir), üçü aynı renkte
    kz, ref, KO = np.zeros((n, 2), f32), None, []
    for x, a, b, a_, b_ in ky:
        i, j = int(a*SR), int(b*SR); lir = ca[j:j+len(x)].mean(1)/f32(.70711)*uclar(np.ones(len(x)), .03, .03); y, ref = kayit_rengi(x*f32(kv)+lir*10**(KAYIT_LIR/20), ref); p = kagir(y); p = (p**2).sum(1); h_ = int(.05*SR); p = p[:len(p)//h_*h_].reshape(-1, h_).mean(1); g_ = 10**((VO_LUFS-KAYIT_ALT-L_(p[p > p.max()*.02].mean()))/20)
        y = y[:int((b_-a_+.45)*SR)]; y = uclar(y*g_, .002, .06); kz[i:i+len(y)] += y[:n-i].astype(f32); KO.append((a_, b_, L_((kagir(x*f32(kv))**2).mean()) if len(x) else -99, L_((kagir(lir)**2).mean())))
    ya = ca+ef_; del ca, ef_
    # Laokoon, Priamos ve Kassandra'nın sesi: üst parlaklık biraz iner, bulundukları açıklıktan yansıma gelir; donmada kuyruk da aynı örnekte kesilir
    yk = np.zeros((n, 2), f32)
    for k, c in M.Z.C.items():
        if KIM.get(k) not in KISI: continue
        mek, dal = KISI[KIM[k]]; i, j = int((M.Z.video(c['s'])-.05)*SR), int((M.Z.video(c['e'])+.12)*SR); x = vo[i:j].astype(np.float64); y = x-.26*yuk(x[:, None], 4800, n=1)[:, 0]; vo[i:j] = y; y = uclar(y, .01, .05); w_ = yankila(y, mek, dal); w_[:len(y)] -= y[:, None]*.7071; w_ = w_[:n-i]; yk[i:i+len(w_)] += w_.astype(f32)
    for v, s_ in zip(M.DV, M.SD): sustur(yk, v, v+s_)
    kd = 10**((VO_LUFS-DEMIR_ALT-M.DEMIR_G)/20)/float(open(f'{M.CIK}/kazanc.txt').read()); dm *= f32(kd); mix = ya+dm+vo[:, None]*f32(.70711)+kz+yk
    # son düzey: sabit kazanç + sınırlayıcı (loudnorm yok: sessizliği kaldırmasın)
    f = f'{M.CIK}/ana.wav'; k = HEDEF-entegre(guc(mix))+.08 if tam >= .8 else HEDEF-VO_LUFS
    if tam < .8: print('UYARI anlatım eksik', round(tam, 2), '- düzey anlatımdan hesaplandı')
    for _ in range(3):
        ff(np.concatenate([mix*f32(10**(k/20)), np.zeros((GECIK, 2), f32)]), f'aresample=192000,alimiter=limit={10**((TEPE-.25)/20):.4f}:attack=3:release=70:level=false,aresample={SR},atrim=start_sample={GECIK}', f); I, P, R = ebur(f)          # sınırlayıcının 3 ms gecikmesi geri alınır
        if tam < .8 or abs(I-HEDEF) <= .1: break
        k += HEDEF-I
    yaz(f'{M.CIK}/fon.wav', (ya+dm)*f32(10**(k/20)))
    # ölçüm
    py, pd, o = guc(ya), guc(dm), []; o.append(f'ana.wav  {n/SR:.3f} sn  {I:.1f} LUFS  tepe {P:.1f} dBTP  LRA {R:.1f}  (son kazanç {k:+.1f} dB, söz {VO_LUFS:.0f})'); o.append('bölüm  söz    altındaki müzik+efekt  fark   en yakın satır     boşlukta müzik (ort / tepe)   telefonda (450 Hz üstü): fark, boşluk tepesi'); tfn = lambda x: guc(x, lambda q: yuk(q, 450, n=4)); pvt, pyt = tfn(vo), tfn(ya)
    for h_ in 'ABCDEFGHIJKLMN':
        S = [q for q in satir if q[0][0] == h_]; ic = np.zeros(len(tt), bool); F = []
        for k2, a, b in S: i = (tt > a) & (tt < b); ic |= i; F.append((L_(pv[i & sv].mean())-L_(py[i].mean()), k2))
        t1 = M.Z.video(M.Z.Z['SAHNE'][h_]); H = [q for q in 'ABCDEFGHIJKLMN' if q > h_]; t2 = M.Z.video(M.Z.Z['SAHNE'][H[0]]) if H else n/SR; bo = (tt > t1) & (tt < t2) & ~ic; kp = np.convolve(py, np.ones(8)/8, 'same'); o.append(f'{h_}     {L_(pv[ic & sv].mean()):6.1f}  {L_(py[ic].mean()):8.1f}             {L_(pv[ic & sv].mean())-L_(py[ic].mean()):5.1f}   {min(F)[1]} {min(F)[0]:5.1f}       {L_(py[bo].mean()):6.1f} / {L_(kp[bo].max()):6.1f}                {L_(pvt[ic & sv].mean())-L_(pyt[ic].mean()):5.1f}   {L_(np.convolve(pyt, np.ones(8)/8, "same")[bo].max()):6.1f}')
    kp = np.convolve(py, np.ones(8)/8, 'same'); W = sorted((L_(pv[(tt > a) & (tt < b) & sv].mean())-L_(kp[(tt > a+.1) & (tt < b-.1) & sv].max()), k2) for k2, a, b in satir if ((tt > a+.1) & (tt < b-.1) & sv).any()); o.append('söz sırasında en yüksek 0,4 sn (söz - müzik, en kötü on satır): '+'  '.join(f'{k2} {d:.0f}' for d, k2 in W[:10]))
    o.append('demir (video sn): demir / o andaki müzik+efekt (0,3 sn)'); o.append('  '.join(f"{v:.2f}: {L_(pd[(tt > v) & (tt < v+.3)].mean()):.1f}/{L_(py[(tt > v) & (tt < v+.3)].mean()):.0f}" for v in M.DEM))
    o.append('donma (bitmiş ana.wav): başladığı video sn | önündeki 0,4 sn | son duyulur örnek (-60 dB) | demire kadar sessizlik: süre, tepe | demirden sonra müzik ve söz')
    son = oku(f, SR, 2); T_ = lambda a, b: son[int(round(a*SR)):int(round(b*SR))]; tp = lambda x: 20*np.log10(np.abs(x).max()+1e-9)
    for v, s_, d_, u_ in zip(M.DV, M.SD, M.DO, M.SUS): q = np.abs(T_(v-.05, v+d_-.03)).max(1); j = np.nonzero(q > 1e-3)[0]; o.append(f'  {v:.3f} | {L_(guc(T_(v-.45, v)).mean()):.0f} LUFS | {(j[-1]/SR-.05)*1000 if len(j) else -50:+.1f} ms | {d_:.2f} sn, {tp(T_(v+.004, v+d_-.012)):.0f} dB | müzik demirden {u_-d_:.2f} sn sonra (toplam {u_:.2f}), söz ve ortam {s_-d_:.2f} sn sonra')
    if KO: a, b = M.Z.video(M.KY_A[0]), M.Z.video(M.KY_A[1]); o.append('kayıtlar (video sn, düzey; filmdeki lir sözün kaç dB altında): '+'  '.join(f'{p:.2f}-{q:.2f} {L_(guc(T_(p, q)).mean()):.1f} LUFS, lir {x-y:.0f}' for p, q, x, y in KO)+f' | öncesi {a+.45:.2f}..{KO[0][0]-.56:.2f}, sonrası {KO[-1][1]+.15:.2f}..{b-.15:.2f}: {tp(T_(KO[-1][1]+.15, b-.15)):.0f} dB')
    m3 = mix[int((M.Z.video(M.AN["M06_sessizlik"])+.10)*SR):int((M.Z.video(M.AN["M07_yuz_1"])-.03)*SR)]; q3 = int((M.AN["M06_yaldiz_dokulur"]-M.AN["M06_sessizlik"]-.12)*SR); db_ = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); o.append(f'M06 sorusundan sonra {len(m3)/SR+.13:.1f} sn: donan gemiler {db_(m3[:q3]):.0f} dB RMS, dökülen yaldız {db_(m3[q3:]):.0f} dB RMS   ·   geri sarma {L_(py[(tt > M.Z.video(M.AN["M_geri_baslar"])) & (tt < M.Z.video(M.AN["M_geri_biter"]))].mean()):.0f} LUFS')
    open(f'{M.CIK}/olcum.txt', 'w').write('\n'.join(o)+'\n'); print('\n'.join(o)); print(f'[{time.time()-t0:.0f} sn]')
if __name__ == '__main__': main()
