"""Görüntünün anları. film/s_*.py dosyalarının başındaki an tanımlarını (tS = min(tF+.27, d6-.5) gibi) sahneyi çizmeden hesaplar; ses o kareye oturur.
  G('s_D', 'tS', yedek)      hikâye zamanı. Dosya yoksa, bozuksa ya da ad kalkmışsa yedek kullanılır (yedekler sözcüğe bağlıdır, film/zaman.py)
  python3 goruntu.py         görüntüdeki her sarsıntının (O.sars) karşısında anlar.json'da bir ses anı var mı, ne kadar kaçık
  python3 goruntu.py ses     aynı denetim dalgada: bitmiş mikste (fon.wav) o anda gerçekten duyulur bir vuruş var mı
Yalnız modül düzeyindeki atamalar ve küçük yardımcı işlevler (sira, sirala, dz) çalıştırılır; resim yüklenmez, dosya yazılmaz."""
import ast, os, sys, json, math, functools, glob, types
import numpy as np
KOK = os.path.dirname(os.path.abspath(__file__)); FILM = f'{KOK}/../film'
if FILM not in sys.path: sys.path.insert(0, FILM)
import zaman as Z
YOK = object(); YEDEK = {}                              # YEDEK: yedeğe düşen anlar (rapora)
def _ortam(): return dict(__builtins__={k: __builtins__[k] if isinstance(__builtins__, dict) else getattr(__builtins__, k) for k in ('min', 'max', 'range', 'enumerate', 'float', 'int', 'abs', 'sum', 'len', 'sorted', 'zip', 'dict', 'list', 'tuple', 'next', 'KeyError', 'IndexError', 'Exception', 'isinstance', 'reversed', 'map', 'round', 'str', 'any', 'all', 'set', 'print')}, math=math, np=np, functools=functools, A=Z.A, Z=Z.Z, C=Z.C, DURMA=Z.DURMA, DUR=Z.DUR)
_SURER = {}                                              # o sırada hesaplanan sahneler (birbirini çağıran dosyalar için)
def _alt(ad): return _SURER[ad] if ad in _SURER else sahne(ad)[0]
@functools.lru_cache(None)
def sahne(ad):
    """(değişkenler, sarsıntı anları)"""
    y = f'{FILM}/{ad}.py'
    try: agac = ast.parse(open(y, encoding='utf8').read())
    except (OSError, SyntaxError): return {}, []
    o = _SURER[ad] = _ortam()
    def calis(d):
        try: exec(compile(ast.Module([d], []), ad, 'exec'), o)
        except Exception: pass
    for d in agac.body:
        if isinstance(d, ast.ImportFrom) and d.module == 'zaman':
            for q in d.names: o[q.asname or q.name] = dict(Z=Z.Z, C=Z.C).get(q.name, getattr(Z, q.name, None))
        elif isinstance(d, ast.Import):
            for q in d.names:
                if q.name.startswith('s_'): o[q.asname or q.name] = types.SimpleNamespace(**{k: v for k, v in _alt(q.name).items() if k[0] != '_'})
        elif isinstance(d, ast.ImportFrom) and (d.module or '').startswith('s_'):
            v = _alt(d.module)
            for q in d.names: o.update({k: w for k, w in v.items() if k[0] != '_'} if q.name == '*' else {q.asname or q.name: v[q.name]} if q.name in v else {})
        elif isinstance(d, ast.FunctionDef) and not d.decorator_list and d.name in ('sira', 'sirala', 'dz'): calis(d)
        elif isinstance(d, ast.Assign): calis(d)
    s = []
    for d in ast.walk(agac):
        if isinstance(d, ast.Call) and getattr(d.func, 'attr', getattr(d.func, 'id', '')) == 'sars' and len(d.args) > 1:
            try: s += [(float(q[0]), float(q[1])) for q in eval(compile(ast.Expression(d.args[1]), ad, 'eval'), o)]
            except Exception: pass
    _SURER.pop(ad, None); return o, s
def G(s, ad, yedek=None, i=None):
    """s sahnesindeki ad değişkeni (i: listenin i. öğesi)"""
    v = sahne(s)[0].get(ad, YOK)
    try:
        v = float(v if i is None else v[i])
        if yedek is None or abs(v-yedek) < 3.: return v   # yedekten çok uzaksa ad başka bir şeye verilmiştir
    except (TypeError, ValueError, IndexError): pass
    if yedek is None: raise KeyError(f'{s}.{ad}')
    YEDEK[f'{s}.{ad}'] = round(yedek, 2); return yedek
def GL(s, ad, yedek):
    """liste ya da sözlük değişkeni: öğelerin anı (sayı, (an, ..) ya da {'t': an}), sıralı"""
    try:
        v = sahne(s)[0][ad]; v = sorted(float(q['t'] if isinstance(q, dict) else q[0] if isinstance(q, (tuple, list)) else q) for q in (v.values() if isinstance(v, dict) else v))
        if v and abs(v[0]-yedek[0]) < 3.: return v
    except (KeyError, TypeError, ValueError, IndexError): pass
    YEDEK[f'{s}.{ad}'] = round(yedek[0], 2); return list(yedek)
def karsilastir():
    a = json.load(open(f'{KOK}/anlar.json')); L = sorted((v, k) for k, v in a.items()); T = np.array([v for v, _ in L]); n = 0
    for y in sorted(glob.glob(f'{FILM}/s_*.py')):
        ad = os.path.basename(y)[:-3]
        for t, g in sorted(set(sahne(ad)[1])):
            j = int(np.abs(T-t).argmin()); f = T[j]-t; n += 1; print(f'{"  " if abs(f) <= .07 else "!!"} {ad:14s} {t:8.2f}  şiddet {g:4.0f}   ses {L[j][1]:28s} {f:+.2f} sn')
    print(n, 'sarsıntı')
def dinle(dosya='/tmp/claude-0/s/168265060195/scratchpad/truva/ses/fon.wav'):
    """dalgada denetim: bitmiş miksin anlatımsız hâlinde her sarsıntının +-0,07 sn çevresinde ani bir yükseliş var mı, kaç dB; vuruşun tepesi sözün (-14 LUFS dolayı) kaç dB altında"""
    import scipy.io.wavfile as w, scipy.signal as sig
    sr, x = w.read(dosya, mmap=True); h = int(.005*sr); B, T, DZ = [], [], []; kac = 0
    for y in sorted(glob.glob(f'{FILM}/s_*.py')): T += [(t, g, os.path.basename(y)[:-3]) for t, g in sorted(set(sahne(os.path.basename(y)[:-3])[1]))]
    for t, g, ad in sorted(T):
        v = Z.video(t); i = int((v-.40)*sr); q = np.asarray(x[max(0, i):i+int(.8*sr)], np.float64).mean(1); q = q/(2**31 if np.abs(q).max() > 40000 else 32768 if np.abs(q).max() > 2 else 1); q = np.pad(q, (max(0, -i), 0)); q = sig.sosfilt(sig.butter(2, 90, 'high', fs=sr, output='sos'), q); n = len(q)//h
        e = 10*np.log10((q[:n*h].reshape(n, h)**2).mean(1)+1e-8); k0 = 80; r = np.array([e[k:k+6].max()-e[k-12:k-2].mean() for k in range(k0-30, k0+31)]); j = 16+int(r[16:45].argmax()); f = (j-30)*.005; ok = r[j] >= 4; kac += not ok; DZ.append(e[k0-6:k0+24].max())
        if not ok: B.append(f'{ad} {t:.2f} (şiddet {g:.0f}): çevresinde belirgin vuruş yok (en çok {r[j]:.0f} dB, {f:+.2f} sn)')
    print('vuruş tepesi (10 ms, dBFS): ortanca', round(float(np.median(DZ)), 1), ' en zayıf on:', '  '.join(f'{ad} {t:.1f}: {d:.0f}' for d, (t, g, ad) in sorted(zip(DZ, sorted(T)))[:10])); print(f'{len(T)} sarsıntı, {len(T)-kac} tanesinde ses vuruşu aynı anda (+-0,07 sn içinde en az 4 dB ani yükseliş)'); print('\n'.join('  !! '+b for b in B))
if __name__ == '__main__': dinle() if sys.argv[1:] == ['ses'] else karsilastir()
