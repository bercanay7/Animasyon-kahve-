"""Derleme birleştiricisi: kurgu.json'daki parçaları tek görüntü, tek ses ve tek altyazıya çevirir.
Bölüm kopyaları is/<bölüm>/ altında (video.mp4: NOAUDIO render, bölüm zamanıyla 0'dan; audio/mix.wav).
Levhalar is/levha/levha_<n>.mp4 (levha/levha.js).

  python3 birlestir.py ses   [--parca 0-4]   -> is/derleme_ses.wav (−14 LUFS, TP −1,5) + ölçüm
  python3 birlestir.py srt                    -> filozoflarin-hayati.tr.srt + damgalar.txt (çıkan satırlar listelenir)
  python3 birlestir.py video [--parca 0-4] [--cikti is/x.mp4] [--preset medium]
                                              -> görüntü + ses tek kodlama (H.264 CRF 18, BT.709, AAC 256k tur)
Kesimler kareye (30 fps) oturur; ses örnek sayısı kareyle aynı sınırdan kesilir (1 kare = 1600 örnek, 48 kHz)."""
import json, sys, os, re, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); IS = os.path.join(HERE, 'is'); FIL = os.path.dirname(HERE)
K = json.load(open(os.path.join(HERE, 'kurgu.json')))
FPS, SR, SPF = 30, 48000, 1600
fr = lambda t: int(round(t * FPS))

args = sys.argv[1:]
mode = args[0] if args else 'ses'
def opt(name, default=None):
    return args[args.index(name) + 1] if name in args else default
P = K['parcalar']
if opt('--parca'):
    a, b = map(int, opt('--parca').split('-')); P = P[a:b + 1]

if opt('--uclar'):  # deneme kesiti: seçimin ilk parçasının son N sn'si ve son parçasının ilk N sn'si
    n = float(opt('--uclar')); P = [dict(x) for x in P]
    if 'bolum' in P[0]: P[0]['a'] = max(P[0]['a'], P[0]['b'] - n)
    if 'bolum' in P[-1]: P[-1]['b'] = min(P[-1]['b'], P[-1]['a'] + n); P[-1].pop('son_sonme', None)

def plen(p):  # kare
    return fr(p['sure']) if 'levha' in p else fr(p['b']) - fr(p['a'])

def zaman_cizelgesi():
    t, out = 0, []
    for p in P:
        out.append((t, p)); t += plen(p)
    return out, t

# ---------------- ses ----------------
_cache = {}
def mixwav(b):
    if b not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(IS, b, 'audio', 'mix.wav'), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        _cache[b] = np.frombuffer(raw, np.float32).reshape(-1, 2)
    return _cache[b]

def ses():
    segs, prev_src = [], None
    for p in P:
        n = plen(p) * SPF
        if 'levha' in p:
            if 'ses_kaynak' in p:
                b, t0 = p['ses_kaynak']; s0 = fr(t0) * SPF; x = mixwav(b)[s0:s0 + n].copy(); src = (b, s0, s0 + n)
            elif p.get('devam_sonme') and prev_src:  # önceki bölümün müziği levhanın altında söner
                b, _, s0 = prev_src; x = mixwav(b)[s0:s0 + n].copy(); x = np.vstack([x, np.zeros((max(0, n - len(x)), 2), np.float32)])
                k = int(p['devam_sonme'] * SR); env = np.zeros(n); env[:k] = 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, k)); x *= env[:, None]; src = None
            else:
                x = np.zeros((n, 2), np.float32); src = None
        else:
            s0 = fr(p['a']) * SPF; x = mixwav(p['bolum'])[s0:s0 + n].copy(); src = (p['bolum'], s0, s0 + n)
        if len(x) < n: x = np.vstack([x, np.zeros((n - len(x), 2), np.float32)])
        # bitişik değilse (ortadan kesim) iki yanda 20 ms yumuşatma
        if src and prev_src and not (prev_src[0] == src[0] and prev_src[2] == src[1]):
            k = int(.02 * SR); x[:k] *= np.linspace(0, 1, k)[:, None]
            if segs and segs[-1][1]: y = segs[-1][0]; y[-k:] *= np.linspace(1, 0, k)[:, None]
        if p.get('son_sonme'):
            k = int(p['son_sonme'] * SR); x[-k:] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, k)))[:, None]
        segs.append((x, src)); prev_src = src
    y = np.concatenate([s for s, _ in segs])
    pre = os.path.join(IS, '_derleme_ham.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', pre], input=y.astype(np.float32).tobytes(), check=True)
    # 16 Aralık: loudnorm (linear=true istense de hedef tepeye sığmayınca "dynamic" kipe düşer ve anlatımsız yerleri
    # 4–5 dB kaldırır; bölümlerde cızırtı/uğultu dersi). Yerine sabit kazanç + sınırlayıcı: kazanç video boyunca aynı.
    # Bölüm miksleri zaten −14 LUFS olduğu için kazanç küçüktür; hedefe birkaç turda oturtulur.
    oku = lambda f: float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
    out = os.path.join(IS, 'derleme_ses.wav')
    ham = oku(pre); kaz = -14.0 - ham
    for _ in range(4):
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', pre, '-af', f'volume={kaz:.3f}dB,alimiter=limit=-3.2dB:attack=5:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', out], check=True)
        o = oku(out)
        if abs(o + 14.0) < 0.05: break
        kaz += -14.0 - o
    os.remove(pre)
    print(f"ham: {ham:.2f} LUFS -> sabit kazanç {kaz:+.2f} dB + sınırlayıcı -> {out}")
    print(olc(out)); print(f'süre {len(y) / SR:.3f} sn ({len(y) // SPF} kare)')

def olc(f):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]; tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]
    return f'{os.path.basename(f)}: {I} LUFS, gerçek tepe {tp} dBTP'

# ---------------- altyazı ----------------
def srt_oku(p):
    t = open(p, encoding='utf-8-sig').read().replace('\r', '')
    out = []
    for blk in re.split(r'\n\s*\n', t.strip()):
        L = blk.split('\n')
        m = re.match(r'(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)', L[1])
        g = list(map(int, m.groups()))
        out.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, '\n'.join(L[2:])))
    return out
def ts(s):  # milisaniyeye önce yuvarla (724,99999 → 12:04,000 hatası, 16 Aralık)
    m = int(round(s * 1000)); return f'{m // 3600000:02d}:{m % 3600000 // 60000:02d}:{m % 60000 // 1000:02d},{m % 1000:03d}'
def mmss(s):
    s = int(s); return f'{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}' if s >= 3600 else f'{s // 60}:{s % 60:02d}'

def srt():
    tl, toplam = zaman_cizelgesi()
    cues, cikan = [], []
    for b, d in K['bolumler'].items():
        for (s, e, txt) in srt_oku(os.path.join(FIL, d['srt'])):
            mid, yer = (s + e) / 2, None
            if any(x <= mid < y for x, y in d.get('sessiz', [])):
                cikan.append(f'{b} {ts(s)} (sessiz) {txt!r}'); continue
            for t0, p in tl:
                if p.get('bolum') == b and p['a'] <= mid < p['b']:
                    yer = (t0, p); break
            if not yer:
                cikan.append(f'{b} {ts(s)} {txt!r}'); continue
            t0, p = yer; off = t0 / FPS - fr(p['a']) / FPS
            s2, e2 = max(s, p['a']) + off, min(e, p['b']) + off
            cues.append((s2, e2, txt))
    cues.sort()
    def sar(t):  # 42 karakteri aşan satır: iki satıra en dengeli sözcük sınırından yeniden bölünür (teslim denetimi srt_bicim)
        if all(len(x) <= 42 for x in t.split('\n')): return t
        w = t.replace('\n', ' ').split(); en = None
        for i in range(1, len(w)):
            a, b = ' '.join(w[:i]), ' '.join(w[i:])
            if len(a) <= 42 and len(b) <= 42 and (en is None or abs(len(a) - len(b)) < en[0]): en = (abs(len(a) - len(b)), a + '\n' + b)
        return en[1] if en else t
    cues = [(s, e, sar(t)) for s, e, t in cues]
    o = '\n'.join(f'{i}\n{ts(s)} --> {ts(e)}\n{t}\n' for i, (s, e, t) in enumerate(cues, 1))
    open(os.path.join(HERE, 'filozoflarin-hayati.tr.srt'), 'w', encoding='utf-8').write(o)
    print(f'{len(cues)} satır; çıkanlar ({len(cikan)}):'); [print('  ', c) for c in cikan]
    dam = [f'{mmss(t0 / FPS)} {p["damga"]}' for t0, p in tl if p.get('damga')]
    open(os.path.join(HERE, 'damgalar.txt'), 'w').write('\n'.join(dam) + '\n'); print('\n'.join(dam))
    # damgadan sonraki ilk altyazı satırı (DERLEME kural 7)
    for t0, p in tl:
        if p.get('damga'):
            ilk = next((c for c in cues if c[0] >= t0 / FPS), None)
            print(f'  {mmss(t0 / FPS)} sonrası ilk satır: {ts(ilk[0]) if ilk else "-"} {ilk[2].splitlines()[0] if ilk else ""}')
    print(f'toplam {toplam / FPS:.3f} sn = {mmss(toplam / FPS)}')

# ---------------- görüntü ----------------
def video():
    srcs, fc, labels = [], [], []
    def inp(f, ss=0):
        srcs.append((f, ss)); return len(srcs) - 1  # her parça kendi girdisi (filtre çizgesinde bir akış bir kez kullanılır)
    BT = 'colorspace=all=bt709:iall=bt709:range=tv:irange=tv'
    for k, p in enumerate(P):
        if 'levha' in p:
            i = inp(os.path.join(IS, 'levha', f'levha_{p["levha"]}.mp4')); a, n = 0, plen(p)
            chain = f'[{i}:v]trim=start_frame=0:end_frame={n},setpts=PTS-STARTPTS'
        else:
            v0 = fr(p.get('v0', 0)); a, b = fr(p['a']) - v0, fr(p['b']) - v0
            # girişte doğru arama (-ss, yeniden kodlamada kareye kesin); baştan çözüp atmaktan çok hızlı
            i = inp(os.path.join(IS, p['bolum'], p.get('video', 'video.mp4')), a / FPS)
            chain = f'[{i}:v]trim=start_frame=0:end_frame={b - a},setpts=PTS-STARTPTS'
            renk = K['bolumler'][p['bolum']].get('renk')
            if renk:  # RGB'de eğri; YUV<->RGB dönüşümü açıkça BT.709 sınırlı aralık
                chain += f',scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=gbrp,{renk},scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p'
            if p.get('ust_levha'):  # saydam levha bindirme (alfalı .mov)
                j = inp(os.path.join(IS, 'levha', f'levha_{p["ust_levha"]}.mov'))
                fc.append(chain + f',format=yuv420p[b{k}]'); fc.append(f'[{j}:v]setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[l{k}]')
                chain = f'[b{k}][l{k}]overlay=0:0:eof_action=pass:format=yuv420'
        fc.append(chain + f',fps={FPS},format=yuv420p[v{k}]'); labels.append(f'[v{k}]')
    fc.append(''.join(labels) + f'concat=n={len(P)}:v=1:a=0[vo]')
    out = os.path.abspath(opt('--cikti', os.path.join(IS, 'derleme_master.mp4')))
    sesf = opt('--ses', os.path.join(IS, 'derleme_ses.wav'))
    cmd = ['ffmpeg', '-y', '-v', 'error', '-stats']
    for f, ss in srcs: cmd += (['-ss', f'{ss:.4f}'] if ss else []) + ['-i', f]
    cmd += ['-i', sesf, '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', f'{len(srcs)}:a',
            '-c:v', 'libx264', '-preset', opt('--preset', 'medium'), '-crf', opt('--crf', '18'), '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '60', '-bf', '3',
            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
            '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-metadata:s:a:0', 'language=tur', '-shortest', '-movflags', '+faststart', out]
    print(' '.join(cmd[:6]), '…', out); subprocess.run(cmd, check=True); print('hazır', out)

{'ses': ses, 'srt': srt, 'video': video}[mode]()
