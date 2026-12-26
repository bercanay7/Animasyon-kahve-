"""zaman.json'dan medici.tr.srt üretir. python3 altyazi.py  (MED: seslendirme klasörü). Yıllar ve büyük sayılar rakamla yazılır: telefonda daha çabuk okunuyor."""
import json, os, re
K = os.path.dirname(os.path.abspath(__file__)); Z = json.load(open(os.environ.get('MED', '/tmp/claude-0/s/591165240433/scratchpad/med')+'/veri/zaman.json')); D = float(Z['D'])
BAGLI = set('ki da de için gibi kadar var yok eder etti edip ederdi oldu olur olmuş mi mı mu mü mıydı miydi muydu bile ile diye dedi ise ne'.split()); ACIK = set('bir ya en daha o bu şu her hiç çok iki üç dört on ne ilk tek ve ama kendi bütün eski sana seni beni son yeni'.split())
SAYI = [('Bin dört yüz otuz üç', '1433'), ('Yirmi altı nisan bin dört yüz yetmiş sekiz', '26 Nisan 1478'), ('Bin dört yüz yetmiş dokuzun aralık ayı', '1479 yılının aralık ayı'), ('Bin dört yüz yetmiş dokuz baharında', '1479 baharında'), ('Bin dört yüz seksen yazında', '1480 yazında'), ('Bin dört yüz seksen dokuz martında', '1489 martında')]
def rakam(x):
    for a, b in SAYI: x = x.replace(a, b)
    return x
def ikiye(x):
    if len(x) <= 42: return x
    t = lambda w: w.strip('.,?!…“”:"').lower()
    def bedel(k): l, r = x[:k].split()[-1], x[k+1:].split()[0]; return abs(k-len(x)/2)+(14 if t(r) in BAGLI else 0)+(12 if t(l) in ACIK else 0)-(8 if l[-1] in ',.:?!' else 0)+(6 if l[-1].isalpha() and re.search('(n[ıiuü]n|[ıiuü]n)$', l) else 0)+(200 if max(k, len(x)-k-1) > 42 else 0)+(12 if min(k, len(x)-k-1) < 20 else 0)
    k = min((q.start() for q in re.finditer(' ', x)), key=bedel); return x[:k]+'\n'+x[k+1:]
def parcala(m):
    """önce cümleler; 82 harften uzun cümle ortasına en yakın virgülden ya da söz arasından bölünür; çok kısa cümle komşusuna katılır"""
    boy = lambda a, e: len(rakam(' '.join(m[a:e+1]))); C, b = [], 0
    for j, q in enumerate(m):
        if j == len(m)-1 or q.rstrip('"”')[-1] in '.?!…': C.append((b, j)); b = j+1
    P = []
    def bol(a, e):
        if boy(a, e) <= 78: P.append((a, e)); return
        t = lambda w: w.strip('.,?!…“”:;"').lower()
        k = min(range(a+1, e-1), key=lambda k: abs(boy(a, k)-boy(k+1, e))-(26 if m[k][-1] in ',:;' else 0)+(30 if t(m[k]) in ACIK else 0)+(30 if t(m[k+1]) in BAGLI else 0)+(60 if min(boy(a, k), boy(k+1, e)) < 18 else 0)+(12 if re.search('(n[ıiuü]n|[ıiuü]n)$', m[k]) else 0)+(60 if t(m[k]) in RAKAM and t(m[k+1]) in RAKAM else 0)); bol(a, k); bol(k+1, e)
    for a, e in C: bol(a, e)
    O = []
    for a, e in P:
        if O and boy(O[-1][0], O[-1][1]) < 13 and boy(O[-1][0], e) <= 42 and Z['W'][_I][a][1]-Z['W'][_I][O[-1][1]][2] < .5: O[-1] = (O[-1][0], e)
        else: O.append((a, e))
    return O
RAKAM = set('bin yüz dört otuz üç yirmi altı nisan yetmiş sekiz dokuz dokuzun aralık ayı seksen on beş yedi iki doksan'.split()); _I = None
ts = lambda t: (lambda q: f'{q//3600000:02d}:{q//60000 % 60:02d}:{q//1000 % 60:02d},{q % 1000:03d}')(int(round(max(0, t)*1000)))
def srt():
    global _I; L = []
    for i in Z['Z']:
        m = Z['SOZ'][i].split(); w = Z['W'][i]; assert len(m) == len(w), (i, len(m), len(w))
        _I = i
        for a, e in parcala(m): L.append([w[a][1], w[e][2], ikiye(re.sub(r' "([^"]*)"', r' “\1”', rakam(' '.join(m[a:e+1]))))])
    o = []
    for i, (a, b, x) in enumerate(L): n = L[i+1][0] if i+1 < len(L) else D; b = max(min(max(b+.3, a+1.1, a+len(x)/16.), n-.06), a+.5); a = a if len(x)/(b-a) < 17 else max(a-.25, (L[i-1][1]+.08) if i else 0); L[i][:2] = [a, b]; o.append(f'{i+1}\n{ts(a-.04)} --> {ts(b)}\n{x}\n')
    open(K+'/medici.tr.srt', 'w').write('\n'.join(o)); return L
if __name__ == '__main__':
    L = srt(); print(len(L), 'satır; en uzun', max(len(q) for x in L for q in x[2].split('\n')), '; en hızlı', sorted(((round(len(x)/(b-a), 1), x) for a, b, x in L), reverse=True)[:3]); [print(ts(a)[3:8], round(b-a, 1), x.replace('\n', ' / ')) for a, b, x in L]
