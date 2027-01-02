"""film/saat.py'nin saatinden sehzade-mustafa.tr.srt üretir: python3 altyazi.py [çıktı]. Ses yokken tahmini saatle çalışır (deneme için)."""
import os, re, sys
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K+'/film'); import saat as A
def _soz(i):
    """Satırın sözcükleri: [söz, başlangıç, bitiş]."""
    m = A.SOZ[i]; p = 0; o = []; T = lambda x: A.s0(i)+(A.s1(i)-A.s0(i))*x/len(m)
    for j, w in enumerate(m.split()): p = m.index(w, p); g = A.KEL.get(i); o.append([w, g[j][1], g[j][2]] if g else [w, T(p), T(p+len(w))]); p += len(w)
    return o
D = A.SONU; Z = dict(Z=list(A.Z), W={i: _soz(i) for i in A.Z}, SOZ=A.SOZ)
BAGLI = set('ki da de için gibi kadar var yok eder etti edip ederdi oldu olur olmuş mi mı mu mü mıydı miydi muydu bile ile diye dedi ise ne işte'.split()); ACIK = set('yirmi beş altı yedi sekiz elli kırk dokuz yüz bin bir ya en daha o bu şu her hiç çok iki üç dört on ne ilk tek ve ama kendi bütün eski sana seni beni son yeni küçük genç güzel keskin'.split())
SAYI = [('bin beş yüz elli üçte', '1553\'te'), ('Bin beş yüz yirmi altıda', '1526\'da'), ('bin beş yüz yirmi altıda', '1526\'da'), ('Bin beş yüz kırk sekizde', '1548\'de'), ('Bin beş yüz elli iki', '1552'), ('Bin beş yüz elli üç', '1553')]
def rakam(x):
    for a, b in SAYI: x = x.replace(a, b)
    return x
def ikiye(x):
    if len(x) <= 42: return x
    t = lambda w: w.strip('.,?!…“”:"').lower()
    def bedel(k): l, r = x[:k].split()[-1], x[k+1:].split()[0]; return abs(k-len(x)/2)+(14 if t(r) in BAGLI else 0)+(12 if t(l) in ACIK else 0)-(30 if l[-1] in ':.?!' else 12 if l[-1] == ',' and min(k, len(x)-k-1) > 12 else 0)+(6 if l[-1].isalpha() and re.search('(n[ıiuü]n|[ıiuü]n)$', l) else 0)+(200 if max(k, len(x)-k-1) > 42 else 0)+(12 if min(k, len(x)-k-1) < 20 else 0)+(16 if min(k, len(x)-k-1) < 13 and l[-1] not in ':.?!' else 0)
    k = min((q.start() for q in re.finditer(' ', x)), key=bedel); return x[:k]+'\n'+x[k+1:]
def parcala(m):
    """önce cümleler; 82 harften uzun cümle ortasına en yakın virgülden ya da söz arasından bölünür; çok kısa cümle komşusuna katılır"""
    boy = lambda a, e: len(rakam(' '.join(m[a:e+1]))); C, b = [], 0
    for j, q in enumerate(m):
        if j == len(m)-1 or q.rstrip('"”')[-1] in '.?!…' and not m[j+1][0].islower(): C.append((b, j)); b = j+1
    P = []
    def bol(a, e):
        if boy(a, e) <= 78: P.append((a, e)); return
        t = lambda w: w.strip('.,?!…“”:;"').lower()
        k = min(range(a+1, e-1), key=lambda k: abs(boy(a, k)-boy(k+1, e))-(26 if m[k][-1] in ',:;' else 0)+(30 if t(m[k]) in ACIK else 0)+(30 if t(m[k+1]) in BAGLI else 0)+(60 if min(boy(a, k), boy(k+1, e)) < 18 else 0)+(12 if re.search('(n[ıiuü]n|[ıiuü]n)$', m[k]) else 0)+(60 if t(m[k]) in RAKAM and t(m[k+1]) in RAKAM else 0)); bol(a, k); bol(k+1, e)
    for a, e in C: bol(a, e)
    O = []
    for a, e in P:
        if O and boy(O[-1][0], O[-1][1]) < 16 and boy(O[-1][0], e) <= 42 and Z['W'][_I][a][1]-Z['W'][_I][O[-1][1]][2] < .5: O[-1] = (O[-1][0], e)
        else: O.append((a, e))
    return O
# elle bölünen cümleler: ekran | ekran, satır / satır
ELLE = {}
RAKAM = set('üç yüz iki'.split()); _I = None
def tirnak(x): return re.sub(r'"([^"]*)"', '“\\1”', x)
ts = lambda t: (lambda q: f'{q//3600000:02d}:{q//60000 % 60:02d}:{q//1000 % 60:02d},{q % 1000:03d}')(int(round(max(0, t)*1000)))
def srt():
    global _I; L = []
    for i in Z['Z']:
        m = tirnak(Z['SOZ'][i]).split(); w = Z['W'][i]; assert len(m) == len(w), (i, len(m), len(w))
        _I = i
        if i in ELLE:
            E_ = [q.split('/') for q in ELLE[i].split('|')]; assert ' '.join(' '.join(q).replace('  ', ' ').strip() for q in E_).split() == m, (i, m); a = 0
            for q in E_: n = sum(len(u.split()) for u in q); L.append([w[a][1], w[a+n-1][2], '\n'.join(u.strip() for u in q)]); a += n
            continue
        P = parcala(m)
        for j in range(len(P)-1, 0, -1):
            if w[P[j][1]][2]-w[P[j][0]][1] < .8 and P[j][0] and len(rakam(' '.join(m[P[j-1][0]:P[j][1]+1]))) <= 78 and w[P[j][0]][1]-w[P[j-1][1]][2] < .7: P[j-1:j+1] = [(P[j-1][0], P[j][1])]
        for j, (a, e) in enumerate(P): x = rakam(' '.join(m[a:e+1])); L.append([w[a][1], w[e][2], ikiye(x)])
    L.sort(key=lambda q: q[0]); o = []
    for i, (a, b, x) in enumerate(L): n = L[i+1][0] if i+1 < len(L) else D; b = max(min(max(b+.3, a+1.1, a+len(x)/16.), n-.06), a+.5); a = a if len(x)/(b-a) < 17 else max(a-.25, (L[i-1][1]+.08) if i else 0); L[i][:2] = [a, b]; o.append(f'{i+1}\n{ts(a-.04)} --> {ts(b)}\n{x}\n')
    open(sys.argv[1] if len(sys.argv) > 1 else K+'/sehzade-mustafa.tr.srt', 'w').write('\n'.join(o)); return L
if __name__ == '__main__':
    L = srt(); print(len(L), 'satır; en uzun', max(len(q) for x in L for q in x[2].split('\n')), '; en hızlı', sorted(((round(len(x)/(b-a), 1), x) for a, b, x in L), reverse=True)[:3]); [print(ts(a)[3:8], round(b-a, 1), x.replace('\n', ' / ')) for a, b, x in L]
