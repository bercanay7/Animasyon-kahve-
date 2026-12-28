"""Filmin saati. SES=klasör python zamanla.py -> film/zaman.json (yalnız sayılar) ve SES/vo.wav. Kayıt depoya girmez.
Z[id]=[t0,t1]; KEL[id]=[[harf konumu, t0, t1], ..]; ARA: satırdan önceki nefes (dönüşümler burada olur); IC: satır içi nefes."""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU, SAY
S = os.environ['SES']; VO = S+'/vo'; SR = 48000; SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')) if os.path.exists(D+'/secim.json') else {})
ARA = dict(A01=1.4, A02=.9, A03=.5, A04=1.1, A05=.9, B01=3.6, B02=1.5, B03=1.6, B04=1.2, B05=2.4, B06=1.0, C01=1.8, C02=1.0, C03=.9, C04=2.0, C05=1.4, D01=2.4, D02=1.2, D03=1.6, E01=2.2, E02=1.3, E03=1.5, E04=2.0, E05=2.4, E06=2.4, E07=3.2,
    F01=2.4, F02=1.5, F03=2.2, F04=1.4, G01=2.0, G02=1.1, G03=1.3, H01=1.8, H02=1.3, H03=6.2, I01=2.4, I02=1.3, I03=1.4, I04=.9, I05=1.3, I06=6.2, J01=2.2, J02=1.1, J03=2.0, J04=1.4, J05=1.6, J06=7.4, J07=2.2, J08=3.4,
    K01=2.8, K02=1.4, K03=2.0, K04=1.6, K05=3.8, K06=1.2, K07=1.8, K08=1.1, K09=1.7, L01=3.0, L02=1.3, L03=1.1, L04=1.4, L05=5.2, M01=2.4, M02=1.1, M03=1.3, M04=1.4, N01=2.0, N02=1.1, N03=1.1, O01=4.4, O02=1.3, O03=2.2, O04=1.9, O05=2.4, O06=2.8); SONU = 6.
IC = json.load(open(D+'/nefes.json')) if os.path.exists(D+'/nefes.json') else {}                   # {id: [[söz, saniye], ..]}
FIL_KES = .13                                                                                  # E04: son sözün "a"sından sonra kesilir, boru oradan girer
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def esle(q, w):
    """Okunan sözcük zamanlarını altyazı sözcüklerine bağlar (sayılar yazıyla okunur)."""
    o = []; i = 0
    for s in SOZ[q].split(): n = len(SAY.get(s, s).split()); o.append([s, w[i][1], w[i+n-1][2]]); i += n
    assert i == len(w), (q, i, len(w)); return o
def parcalar():
    P = {}
    for k in BOL:
        J = json.load(open(f'{VO}/{k}_{SEC[k]}.json'))['soz']; x = dalga(f'{VO}/{k}_{SEC[k]}.mp3'); i = 0; U = []
        for q in idler(k): n = len(OKU[q].split()); assert [w[0] for w in J[i:i+n]] == OKU[q].split(), q; U.append((q, J[i:i+n])); i += n
        for j, (q, w) in enumerate(U):
            a = max(0., w[0][1]-.12) if j == 0 else max((U[j-1][1][-1][2]+w[0][1])/2, w[0][1]-.12); b = len(x)/SR if j == len(U)-1 else min((w[-1][2]+U[j+1][1][0][1])/2, w[-1][2]+.30)
            if q == 'E04': b = w[-1][1]+FIL_KES; w = w[:-1]+[[w[-1][0], w[-1][1], b]]
            y = x[int(a*SR):int(b*SR)].copy(); n = int(.012*SR); y[:n] *= np.linspace(0, 1, n); m = int((.03 if q == 'E04' else .05)*SR); y[-m:] *= np.linspace(1, 0, m); w = esle(q, w); P[q] = (y, [[s, u-a, v-a] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
    return P
def parca(y, a, b):
    z = y[int(a*SR):(None if b is None else int(b*SR))].copy(); n = int(.012*SR)
    if a > 0: z[:n] *= np.linspace(0, 1, n)
    if b is not None: z[-n:] *= np.linspace(1, 0, n)
    return z
if __name__ == '__main__':
    P = parcalar(); t = 0.; Z, KEL, YER = {}, {}, []
    for q in SOZ:
        t += ARA[q]; y, w, a, b = P[q]; p = 0; KEL[q] = []; G = [(SOZ[q].index(s), x) for s, x in IC.get(q, [])]; top = bas = onc = 0.
        for s, u, v in w:
            p = SOZ[q].index(s, p)
            for g, x in G:
                if g == p: k = (onc+u)/2; YER.append((t-a+top+bas, parca(y, bas, k))); bas = k; top += x
            KEL[q].append([p, round(t-a+u+top, 3), round(t-a+v+top, 3)]); p += len(s); onc = v
        YER.append((t-a+top+bas, parca(y, bas, None))); Z[q] = [round(t, 3), round(t+b-a+top, 3)]; t += b-a+top
    son = round(t+SONU, 2); vo = np.zeros(int((son+1)*SR), np.float32)
    for a, y in YER: i = int(a*SR); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(S+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(Z=Z, KEL=KEL, son=son), open(D+'/../film/zaman.json', 'w')); print('süre', son, f'{int(son//60)}:{son%60:04.1f}'); print(' '.join(f'{k}:{a:.1f}-{b:.1f}' for k, (a, b) in Z.items()))
