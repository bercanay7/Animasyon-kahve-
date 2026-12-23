"""zaman.js → SRT. Cümle sınırına saygılı; satır ≤ 42 karakter, en çok 2 satır, okuma hızı ≤ 17 kr/sn hedefi. python srt.py CIKTI.srt"""
import json, re, sys
t = open('zaman.js').read(); C = json.loads(re.search(r'CUES=(\{.*?\});', t)[1]); S = json.loads(re.search(r'SOZ=(\{.*?\});', t)[1]); W = json.loads(re.search(r'WORDS=(\[.*?\]);', t, re.S)[1]); K = list(C)
def sar(s, n=42):
    if len(s) <= n: return s
    w = s.split(); en = None
    for i in range(1, len(w)): a, b = ' '.join(w[:i]), ' '.join(w[i:]); p = max(len(a), len(b))-(4 if a[-1] in ',;:' else 0)+(100 if max(len(a), len(b)) > n else 0); en = min(en or (1e9,), (p, a+'\n'+b))
    return en[1]
def parca(k):
    q = [x for x in W if x['id'] == k]; w = S[k].split()
    def bol(i, j):   # kelime aralığı i..j; iki satıra sığana kadar virgülden ortaya yakın böl
        s = ' '.join(w[i:j])
        if max(map(len, sar(s).split('\n'))) <= 42: return [(C[k]['s'] if i == 0 else q[i]['s'], C[k]['e'] if j == len(w) else q[j-1]['e'], s)]
        m = min(range(i+2, j-1), key=lambda n: abs(len(' '.join(w[i:n]))-len(s)/2)-(18 if w[n-1][-1] in ',;:' else 0)); return bol(i, m)+bol(m, j)
    return bol(0, len(w))
P = [p for k in K for p in parca(k)]; B = []; i = 0
while i < len(P):                                     # çok kısa komşu cümleler tek blokta (arada ≤ .7 sn varsa)
    a, b, s = P[i]
    if i+1 < len(P) and P[i+1][0]-b < .7 and len(s)+len(P[i+1][2]) < 40 and b-a < 1.3: B.append([a, P[i+1][1], s+' '+P[i+1][2]]); i += 2
    else: B.append([a, b, s]); i += 1
f = lambda x: f'{int(x//3600):02d}:{int(x//60)%60:02d}:{int(x)%60:02d},{int(round(x%1*1000))%1000:03d}'; o = []
for i, (a, b, s) in enumerate(B): son = B[i+1][0]-.11 if i+1 < len(B) else b+1.5; e = min(son, max(b+.35, a+len(s)/16, a+1.0)); o.append(f'{i+1}\n{f(max(0, a-.05))} --> {f(e)}\n{sar(s)}\n')
open(sys.argv[1], 'w').write('\n'.join(o)); hiz = [(len(s)/max(.1, (min(B[i+1][0] if i+1 < len(B) else 1e9, max(b+.35, a+len(s)/16))-a)), s) for i, (a, b, s) in enumerate(B)]; print(len(B), 'blok; en hızlı', sorted(hiz)[-3:])
