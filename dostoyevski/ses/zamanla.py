"""Filmin saati. SES=klasör python zamanla.py -> film/zaman.json (yalnız sayılar) ve SES/vo.wav. Kayıt depoya girmez.
Z[id]=[t0,t1]; KEL[id]=[[harf konumu, t0, t1], ..]; ARA: satırdan önceki nefes (dönüşümler burada olur); IC: satır içi nefes."""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU, SAY
S = os.environ['SES']; VO = S+'/vo'; SR = 48000; SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')) if os.path.exists(D+'/secim.json') else {})
ARA = {'A01': 2.4, 'A02': 1.4, 'A03': 1.5, 'A04': 1.3, 'A05': 1.8, 'A06': 1.4, 'B01': 2.4, 'B02': 1.5, 'B03': 1.8, 'B04': 1.8, 'B05': 2.0, 'B06': 1.8, 'B07': 2.0, 'C01': 2.8, 'C02': 1.7, 'C03': 1.7, 'C04': 2.6,
    'D01': 2.6, 'D02': 1.3, 'D03': 1.5, 'D04': 1.8, 'D05': 1.5, 'D06': 1.8, 'E01': 1.8, 'E02': 1.4, 'E03': 2.2, 'E04': 1.4, 'E05': 1.6, 'E06': 1.5, 'E07': 1.4, 'E08': 1.4, 'E09': 1.6, 'E10': 2.0,
    'F01': 1.8, 'F02': 1.4, 'F03': 1.4, 'F04': 2.0, 'F05': 1.6, 'F06': 1.8, 'F07': 1.6, 'F08': 1.8, 'F09': 1.8, 'F10': 1.4, 'H02': 1.8, 'H03': 1.8, 'H04': 2.0, 'I01': 2.6, 'I02': 2.0, 'I03': 2.8, 'I04': 2.6, 'I05': 2.3, 'I06': 2.7,
    'J01': 3.0, 'J02': 2.0, 'J03': 1.4, 'J04': 2.6, 'J05': 1.8, 'K01': 3.4, 'K02': 2.9, 'K03': 2.4, 'K04': 2.5, 'K05': 1.8, 'K06': 1.6, 'K07': 2.6, 'K08': 1.4, 'K09': 2.6, 'K10': 1.4, 'K11': 1.8, 'K12': 2.0, 'K13': 2.6,
    'L01': 3.0, 'L02': 1.6, 'L03': 2.0, 'L04': 2.0, 'L05': 2.0, 'L06': 2.0, 'L07': 2.6, 'M01': 5.2}; SONU = 10.
sys.path.insert(0, D+'/../film'); from saat import GP                                          # beş dakika: sözlerin T0'a göre yeri; T0 = F10'un sonu
IC = json.load(open(D+'/nefes.json')) if os.path.exists(D+'/nefes.json') else {}                   # {id: [[söz, saniye] ya da [söz, önce, araya giren satır, sonra], ..]}
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def esle(q, w):
    """Okunan sözcük zamanlarını altyazı sözcüklerine bağlar (sayılar yazıyla okunur)."""
    o = []; i = 0
    for s in SOZ[q].split(): n = len(SAY.get(s, s).split()); o.append([s, w[i][1], w[i+n-1][2]]); i += n
    assert i == len(w), (q, i, len(w)); return o
def sessiz(x, a, b):
    """İki sözcük arasındaki EN UZUN sessizliğin ortası; kesim buradan yapılır. İlk sessizlik alınınca "gitti"nin iki t'si arasından kesiyordu ("git … ti")."""
    n = int(.02*SR); L = np.arange(int(max(0, a)*SR), max(int(max(0, a)*SR)+1, int(b*SR)-n), 240); E = np.array([(x[i:i+n]**2).mean() for i in L]); V = E <= max(E.min()*4, 1e-6); en = (0, int(E.argmin()), int(E.argmin())); i = 0
    while i < len(V):
        j = i
        while j < len(V) and V[j]: j += 1
        if j-i > en[0]: en = (j-i, i, j-1)
        i = j+1
    return (L[(en[1]+en[2])//2]+n/2)/SR
def giris(x, a, b):
    """Kaydın başındaki tıkırtıyı atlar: 60 ms süren ilk sesin başı."""
    n = 240; E = [np.sqrt((x[i:i+n]**2).mean()) > .0025 for i in range(int(a*SR), int((b+.6)*SR), n)]; return next((a+i*n/SR for i in range(len(E)-12) if all(E[i:i+12])), a)
def parcalar():
    P = {}
    for k in BOL:
        J = json.load(open(f'{VO}/{k}_{SEC[k]}.json'))['soz']; x = dalga(f'{VO}/{k}_{SEC[k]}.mp3'); i = 0; U = []
        for q in idler(k): n = len(OKU[q].split()); assert [w[0] for w in J[i:i+n]] == OKU[q].split(), q; U.append((q, J[i:i+n])); i += n
        for j, (q, w) in enumerate(U):
            a = max(0., w[0][1]-.12) if j == 0 else max((U[j-1][1][-1][2]+w[0][1])/2, w[0][1]-.12); b = len(x)/SR if j == len(U)-1 else min((w[-1][2]+U[j+1][1][0][1])/2, w[-1][2]+.30)
            s0 = max(a, giris(x, a, w[0][2])-.08) if j == 0 else sessiz(x, U[j-1][1][-1][2]-.02, w[0][2]); s1 = b if j == len(U)-1 else sessiz(x, w[-1][2]-.02, U[j+1][1][0][2]); a_, b = max(a, s0), max(b, min(s1, b+.5)) if s1 > b else min(b, max(s1, w[-1][2]+.02))
            y = x[int(a*SR):int(b*SR)].copy(); y[:int((a_-a)*SR)] = 0; n = int(.012*SR); i_ = int((a_-a)*SR); y[i_:i_+n] *= np.linspace(0, 1, n); m = int((.05)*SR); y[-m:] *= np.linspace(1, 0, m); w = esle(q, w); P[q] = (y, [[s, u-a, v-a] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
    return P
def parca(y, a, b):
    z = y[int(a*SR):(None if b is None else int(b*SR))].copy(); n = int(.012*SR)
    if a > 0: z[:n] *= np.linspace(0, 1, n)
    if b is not None: z[-n:] *= np.linspace(1, 0, n)
    return z
def _araya(P, q, t, Z, KEL, YER):
    """Başka satırın nefesine konan satır."""
    y, w, a, b = P[q]; p = 0; KEL[q] = []; YER.append((t-a, y)); Z[q] = [round(t, 3), round(t+b-a, 3)]
    for s, u, v in w: p = SOZ[q].index(s, p); KEL[q].append([p, round(t-a+u, 3), round(t-a+v, 3)]); p += len(s)
if __name__ == '__main__':
    P = parcalar(); t = 0.; Z, KEL, YER = {}, {}, []
    KON = {g[2] for G in IC.values() for g in G if len(g) > 2}
    for q in SOZ:
        if q in KON: continue
        if q in GP:
            yer = T0+GP[q]; print('SIKIŞIK', q, round(yer-t, 2)) if yer < t+.6 else None; t = yer
        else: t += ARA[q]
        y, w, a, b = P[q]; p = 0; KEL[q] = []; G = [(SOZ[q].index(g[0]), g[1:]) for g in IC.get(q, [])]; top = bas = onc = 0.
        for s, u, v in w:
            p = SOZ[q].index(s, p)
            for g, x in G:
                if g != p: continue
                k = sessiz(y, onc-.02, u); YER.append((t-a+top+bas, parca(y, bas, k))); bas = k; e = t-a+top+onc; top += x[0]
                if len(x) > 1: _araya(P, x[1], e+x[0], Z, KEL, YER); top += Z[x[1]][1]-Z[x[1]][0]+x[2]
            KEL[q].append([p, round(t-a+u+top, 3), round(t-a+v+top, 3)]); p += len(s); onc = v
        YER.append((t-a+top+bas, parca(y, bas, None))); Z[q] = [round(t, 3), round(t+b-a+top, 3)]; t += b-a+top
        if q == 'F10': T0 = Z[q][1]
    son = round(t+SONU, 2); vo = np.zeros(int((son+1)*SR), np.float32)
    for a, y in YER: i = int(a*SR); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(S+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(Z=Z, KEL=KEL, son=son), open(D+'/../film/zaman.json', 'w')); print('süre', son, f'{int(son//60)}:{son%60:04.1f}'); print(' '.join(f'{k}:{a:.1f}-{b:.1f}' for k, (a, b) in Z.items()))
