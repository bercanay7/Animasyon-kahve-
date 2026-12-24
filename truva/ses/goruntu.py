"""Görüntünün anları. film/s_*.py dosyalarının başındaki an tanımlarını (tS = min(tF+.27, d6-.5) gibi) sahneyi çizmeden hesaplar; ses o kareye oturur.
  G('s_D', 'tS', yedek)      hikâye zamanı. Dosya yoksa, bozuksa ya da ad kalkmışsa yedek kullanılır (yedekler sözcüğe bağlıdır, film/zaman.py)
  python3 goruntu.py         görüntüdeki her sarsıntının (O.sars) karşısında anlar.json'da bir ses anı var mı, ne kadar kaçık
Yalnız modül düzeyindeki atamalar ve küçük yardımcı işlevler (sira, sirala, dz) çalıştırılır; resim yüklenmez, dosya yazılmaz."""
import ast, os, sys, json, math, functools, glob
import numpy as np
KOK = os.path.dirname(os.path.abspath(__file__)); FILM = f'{KOK}/../film'
if FILM not in sys.path: sys.path.insert(0, FILM)
import zaman as Z
YOK = object(); YEDEK = {}                              # YEDEK: yedeğe düşen anlar (rapora)
def _ortam(): return dict(__builtins__={k: __builtins__[k] if isinstance(__builtins__, dict) else getattr(__builtins__, k) for k in ('min', 'max', 'range', 'enumerate', 'float', 'int', 'abs', 'sum', 'len', 'sorted', 'zip', 'dict', 'list', 'tuple', 'next', 'KeyError', 'IndexError', 'Exception', 'isinstance', 'reversed', 'map', 'round', 'str', 'any', 'all', 'set', 'print')}, math=math, np=np, functools=functools, A=Z.A, Z=Z.Z, C=Z.C, DURMA=Z.DURMA, DUR=Z.DUR)
@functools.lru_cache(None)
def sahne(ad):
    """(değişkenler, sarsıntı anları)"""
    y = f'{FILM}/{ad}.py'
    try: agac = ast.parse(open(y, encoding='utf8').read())
    except (OSError, SyntaxError): return {}, []
    o = _ortam()
    def calis(d):
        try: exec(compile(ast.Module([d], []), ad, 'exec'), o)
        except Exception: pass
    for d in agac.body:
        if isinstance(d, ast.ImportFrom) and d.module == 'zaman':
            for q in d.names: o[q.asname or q.name] = dict(Z=Z.Z, C=Z.C).get(q.name, getattr(Z, q.name, None))
        elif isinstance(d, ast.FunctionDef) and not d.decorator_list and d.name in ('sira', 'sirala', 'dz'): calis(d)
        elif isinstance(d, ast.Assign): calis(d)
    s = []
    for d in ast.walk(agac):
        if isinstance(d, ast.Call) and getattr(d.func, 'attr', getattr(d.func, 'id', '')) == 'sars' and len(d.args) > 1:
            try: s += [(float(q[0]), float(q[1])) for q in eval(compile(ast.Expression(d.args[1]), ad, 'eval'), o)]
            except Exception: pass
    return o, s
def G(s, ad, yedek=None, i=None):
    """s sahnesindeki ad değişkeni (i: listenin i. öğesi)"""
    v = sahne(s)[0].get(ad, YOK)
    try:
        v = float(v if i is None else v[i])
        if yedek is None or abs(v-yedek) < 3.: return v   # yedekten çok uzaksa ad başka bir şeye verilmiştir
    except (TypeError, ValueError, IndexError): pass
    if yedek is None: raise KeyError(f'{s}.{ad}')
    YEDEK[f'{s}.{ad}'] = round(yedek, 2); return yedek
def karsilastir():
    a = json.load(open(f'{KOK}/anlar.json')); L = sorted((v, k) for k, v in a.items()); T = np.array([v for v, _ in L]); n = 0
    for y in sorted(glob.glob(f'{FILM}/s_*.py')):
        ad = os.path.basename(y)[:-3]
        for t, g in sorted(set(sahne(ad)[1])):
            j = int(np.abs(T-t).argmin()); f = T[j]-t; n += 1; print(f'{"  " if abs(f) <= .07 else "!!"} {ad:14s} {t:8.2f}  şiddet {g:4.0f}   ses {L[j][1]:28s} {f:+.2f} sn')
    print(n, 'sarsıntı')
if __name__ == '__main__': karsilastir()
