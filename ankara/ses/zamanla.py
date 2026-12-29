"""Filmin saati. SES=klasör python zamanla.py -> film/zaman.json (yalnız sayılar) ve SES/vo.wav. Kayıt depoya girmez.
Z[id]=[t0,t1]; KEL[id]=[[harf konumu, t0, t1], ..]; ARA: satırdan önceki nefes (dönüşümler burada olur); IC: satır içi nefes."""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU, SAY
S = os.environ['SES']; VO = S+'/vo'; SR = 48000; SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')) if os.path.exists(D+'/secim.json') else {})
ARA = dict(Y01=1.7, Y02=.8, A02=1.5, A03=1.2, A04=1.1, A05=1.0, C01=3.8, L01=1.5, C04=2.6, C09=.9, C06=1.3, C05=1.4, C08=2.4,
    D01=3.6, D02=1.2, E01=2.6, E02=1.5, E03=1.6, E04=2.0, E05=2.4, E06=2.2, E07=2.6, E08=2.2,
    F01=3.6, F07=1.7, F08=2.2, F02=2.2, F09=2.8, F10=1.3, F03=1.8, F05=1.8, F11=4.4,
    G01=3.4, G04=1.8, H01=2.4, H06=2.6, H05=2.6, H07=2.6, H02=4.0, H03=5.6,
    I01=2.4, I11=3.0, I02=2.6, I15=1.6, I13=3.2, I14=3.0, I03=3.4, I07=1.3, I04=1.7, I05=2.4, I06=6.2,
    J12=2.4, J13=1.8, J14=1.8, J10=2.6, J15=1.4, J01=1.8, J02=1.6, J03=1.6, J25=2.8,
    J17=3.0, J18=2.2, J19=1.6, J23=2.6, J20=3.2,
    J04=3.0, J21=1.6, J22=2.0, J24=2.8, J11=2.6, J05=4.4, J06=7.4, J07=2.2, J08=3.4, J09=2.0,
    K01=2.8, K02=1.5, K03=2.8, K04=1.9, K05=3.6, K06=1.4, K07=2.8, K09=2.0, K11=1.7,
    M02=3.8, O01=2.8, O04=3.2, O08=3.4, O09=1.7, O10=1.9, O05=2.8, O11=2.8, O06=3.2); SONU = 14.
IC = json.load(open(D+'/nefes.json')) if os.path.exists(D+'/nefes.json') else {}                   # {id: [[söz, saniye] ya da [söz, önce, araya giren satır, sonra], ..]}
FIL_KES = .13                                                                                  # E04: son sözün "a"sından sonra kesilir, boru oradan girer
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def esle(q, w):
    """Okunan sözcük zamanlarını altyazı sözcüklerine bağlar (sayılar yazıyla okunur)."""
    o = []; i = 0
    for s in SOZ[q].split(): n = len(SAY.get(s, s).split()); o.append([s, w[i][1], w[i+n-1][2]]); i += n
    assert i == len(w), (q, i, len(w)); return o
def sessiz(x, a, b):
    """İki sözcük arasındaki en sessiz an. Kesim buradan yapılır: ortadan kesince son ünsüz sonraki satırın başına düşüyordu (“gönderdile … r”)."""
    n = int(.02*SR); L = np.arange(int(max(0, a)*SR), max(int(max(0, a)*SR)+1, int(b*SR)-n), 240); E = np.array([(x[i:i+n]**2).mean() for i in L]); i = L[np.where(E <= max(E.min()*1.5, 1e-7))[0]]; k = 1
    while k < len(i) and i[k]-i[k-1] <= 240: k += 1
    return (i[:k][k//2]+n/2)/SR          # ilk sessizliğin ortası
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
            if q == 'E04': b = w[-1][1]+FIL_KES; w = w[:-1]+[[w[-1][0], w[-1][1], b]]
            s0 = max(a, giris(x, a, w[0][2])-.08) if j == 0 else sessiz(x, U[j-1][1][-1][2]-.02, w[0][2]); s1 = b if j == len(U)-1 or q == 'E04' else sessiz(x, w[-1][2]-.02, U[j+1][1][0][2]); a_, b = max(a, s0), max(b, min(s1, b+.5)) if s1 > b else min(b, max(s1, w[-1][2]+.02))
            y = x[int(a*SR):int(b*SR)].copy(); y[:int((a_-a)*SR)] = 0; n = int(.012*SR); i_ = int((a_-a)*SR); y[i_:i_+n] *= np.linspace(0, 1, n); m = int((.03 if q == 'E04' else .05)*SR); y[-m:] *= np.linspace(1, 0, m); w = esle(q, w); P[q] = (y, [[s, u-a, v-a] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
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
        t += ARA[q]; y, w, a, b = P[q]; p = 0; KEL[q] = []; G = [(SOZ[q].index(g[0]), g[1:]) for g in IC.get(q, [])]; top = bas = onc = 0.
        for s, u, v in w:
            p = SOZ[q].index(s, p)
            for g, x in G:
                if g != p: continue
                k = sessiz(y, onc-.02, u); YER.append((t-a+top+bas, parca(y, bas, k))); bas = k; e = t-a+top+onc; top += x[0]
                if len(x) > 1: _araya(P, x[1], e+x[0], Z, KEL, YER); top += Z[x[1]][1]-Z[x[1]][0]+x[2]
            KEL[q].append([p, round(t-a+u+top, 3), round(t-a+v+top, 3)]); p += len(s); onc = v
        YER.append((t-a+top+bas, parca(y, bas, None))); Z[q] = [round(t, 3), round(t+b-a+top, 3)]; t += b-a+top
    son = round(t+SONU, 2); vo = np.zeros(int((son+1)*SR), np.float32)
    for a, y in YER: i = int(a*SR); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(S+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(Z=Z, KEL=KEL, son=son), open(D+'/../film/zaman.json', 'w')); print('süre', son, f'{int(son//60)}:{son%60:04.1f}'); print(' '.join(f'{k}:{a:.1f}-{b:.1f}' for k, (a, b) in Z.items()))
