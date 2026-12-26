"""zaman.json'dan sehrazat.tr.srt üretir. python3 altyazi.py  (SEH: seslendirme klasörü)"""
import json, os, re
K = os.path.dirname(os.path.abspath(__file__)); Y = os.environ.get('SEH', '/tmp/claude-0/s/591165240433/scratchpad/seh')+'/veri/zaman.json'; Z = json.load(open(Y))
BAGLI = set('ki da de için gibi kadar var yok eder etti edip ederdi oldu olur olmuş mi mı mu mü mıydı miydi muydu bile ile diye dedi dediler ise ne kenarında'.split()); ACIK = set('bir ya en daha o bu şu her hiç çok iki üç dört on ne ilk tek ve ama kendi bütün eski sana seni beni'.split())      # önünden, ardından bölünmez
AD = {'?': '[Kadın] ', 'Ş': '[Şehrazat] ', 'D': '[kız kardeşi] ', 'E': ''}
def ikiye(x):
    """42 harften uzunsa iki satır: ortaya yakın, tercihen virgülden sonra; söz öbeğinin içinden bölmez"""
    if len(x) <= 42: return x
    t = lambda w: w.strip('.,?!…“”:"').lower()
    def bedel(k): l, r = x[:k].split()[-1], x[k+1:].split()[0]; return abs(k-len(x)/2)+(14 if t(r) in BAGLI else 0)+(12 if t(l) in ACIK else 0)-(8 if l[-1] in ',.:?!' else 0)+(6 if l[-1].isalpha() and re.search('(n[ıiuü]n|[ıiuü]n)$', l) else 0)+(200 if max(k, len(x)-k-1) > 42 else 0)+(12 if min(k, len(x)-k-1) < 20 else 0)
    k = min((q.start() for q in re.finditer(' ', x)), key=bedel); return x[:k]+'\n'+x[k+1:]
def parcala(m):
    """cümle sonunda, uzunsa virgülde keser"""
    P, b = [], 0
    for j, q in enumerate(m):
        u = len(' '.join(m[b:j+1])); kal = len(' '.join(m[j+1:])); c = q.rstrip('"”')
        if j == len(m)-1 or (c[-1] in '.?!…' and (u > 14 or kal > 40)) or (c[-1] in ',:' and u > 34 and kal > 12 and not m[j+1].startswith('demiş')) or (u > 66 and kal > 14): P.append((b, j)); b = j+1
    return P
ts = lambda t: (lambda q: f'{q//3600000:02d}:{q//60000 % 60:02d}:{q//1000 % 60:02d},{q % 1000:03d}')(int(round(max(0, t)*1000)))
def srt():
    L = []; onceki = 'Ş'                                                  # açılışta ad verilmez, yalnız [Kadın] denir: kim olduğunu film söyler
    for i in Z['Z']:
        m = Z['SOZ'][i].replace('ve...', 've…').replace('Demiş ki...', 'Demiş ki…').split(); w = Z['W'][i]; assert len(m) == len(w), (i, len(m), len(w)); ki = Z['KIM'][i]
        for n, (a, e) in enumerate(parcala(m)): x = ' '.join(m[a:e+1]).replace(' "', ' “').replace('" ', '” ').replace(',"', ',”').replace('."', '.”'); x = re.sub(r'^"', '“', x); L.append([w[a][1], w[e][2], ikiye((AD['?'] if not L else AD[ki] if n == 0 and ki != onceki else '')+x)])
        onceki = ki
    o = []
    for i, (a, b, x) in enumerate(L):
        n = L[i+1][0] if i+1 < len(L) else Z['D']; b = max(min(max(b+.3, a+1.1, a+len(x)/16.), n-.06), a+.5); o.append(f'{i+1}\n{ts(a-.04)} --> {ts(b)}\n{x}\n')
    open(K+'/sehrazat.tr.srt', 'w').write('\n'.join(o)); return L
if __name__ == '__main__':
    L = srt(); print(len(L), 'satır; en uzun', max(len(q) for x in L for q in x[2].split('\n'))); [print(ts(a)[3:8], round(b-a, 1), x.replace('\n', ' / ')) for a, b, x in L]
