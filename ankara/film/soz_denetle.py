"""Yeni saate bağlı her sözün metinde hâlâ durduğunu denetler: python soz_denetle.py (metin değişince çalıştırılır)."""
import re, glob
from saat import YSOZ
kotu = 0
for f in sorted(glob.glob('*.py')+glob.glob('../ses/film_ses.py')):
    s = open(f, encoding='utf8').read(); L = {m[1]: m[2] for m in re.finditer(r"^(\w+)\s*=\s*lambda [^:]*: ykel\('([A-Y]\d\d)'", s, re.M)}; L.update({m[1]: m[2] for m in re.finditer(r"^def (\w+)\([^)]*\): return ykel\('([A-Y]\d\d)', s", s, re.M)})
    q = [(m[1], m[2] or m[3], m.start()) for m in re.finditer(r"ykel\('([A-Y]\d\d)',\s*(?:'([^']*)'|\"([^\"]*)\")", s)]
    if f in ('kurgu.py', '../ses/film_ses.py'): q += [(m[1], m[2] or m[3], m.start()) for m in re.finditer(r"\bK\('([A-Y]\d\d)',\s*(?:'([^']*)'|\"([^\"]*)\")", s)]
    for n, i in L.items(): q += [(i, m[1] or m[2], m.start()) for m in re.finditer(r"\b%s\((?:'([^']*)'|\"([^\"]*)\")" % n, s)]
    for i, w, p in q:
        if w is not None and (i not in YSOZ or w not in YSOZ[i]): kotu += 1; print(f'{f}:{s[:p].count(chr(10))+1}', i, repr(w))
print('kötü', kotu)
