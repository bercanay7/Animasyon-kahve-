"""Filmin saati. python zamanla.py -> DK/veri/zaman.json, vo.wav   (--tahmin: ses yokken harf sayısından)
Z[id]=[t0,t1], W[id]=[[söz,t0,t1],..], B: bölüm başları, AN: bölüm sonları ve adlı anlar"""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU, KIM; AYNI = {}
S = os.environ.get('DK', '/tmp/claude-0/s/591165240433/scratchpad/dk'); VO = S+'/vo'; VERI = S+'/veri'; os.makedirs(VERI, exist_ok=True); SR = 48000
SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')) if os.path.exists(D+'/secim.json') else {})
BAS = dict(A=2.4, B=3.0, C=2.0, D=2.6, E=2.0, F=3.4, G=2.8, H=2.8, I=5.2)     # bölüm başındaki nefes (dönüşüm burada olur)
ONCE = dict(A02=1.0, A03=1.5, A04=1.5, A05=1.2, A06=2.8,  B02=1.3, B03=1.0, B04=1.7, B05=1.1, B06=1.0, B07=1.3, B08=1.5, B09=1.3,
    C02=1.5, C03=2.0, C04=3.2, C05=1.2, C06=1.9,  D02=1.6, D03=2.4, D04=1.9, D05=1.1, D06=1.6, D07=1.3,
    E02=1.0, E03=2.4, E04=1.2, E05=.8, E06=1.3, E07=1.5, E08=1.4,  F02=1.2, F03=2.4, F04=.8, F05=1.0,
    G02=1.4, G03=1.3, G04=2.4, G05=2.4, G06=1.8, G07=1.7,  H02=1.2, H03=2.8, H04=1.2, H05=1.2, H06=1.2, H07=.7, H08=1.0, H09=1.5, H10=1.7, H11=1.7,
    I02=1.4, I03=3.6, I04=1.2, I05=1.4, I06=1.5, I07=2.8, I08=4.2)
ORAN = 1.0; SONU = 8.5
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def parcalar():
    P = {}
    for k, c in [(k, SEC[k]) for k in BOL]+[(k, SEC[q]) for k in BOL for q in idler(k) if q in SEC]:          # E03 gibi tek cümle öteki çekimden gelebilir
        J = json.load(open(f'{VO}/{k}_{c}.json'))['soz']; x = dalga(f'{VO}/{k}_{c}.mp3'); i = 0; U = []
        for q in idler(k): n = len(OKU[q].split()); assert [w[0] for w in J[i:i+n]] == OKU[q].split(), q; U.append((q, J[i:i+n])); i += n
        for j, (q, w) in enumerate(U):
            if SEC.get(q, SEC[k]) != c: continue
            a = max(0., w[0][1]-.12) if j == 0 else max((U[j-1][1][-1][2]+w[0][1])/2, w[0][1]-.12); b = len(x)/SR if j == len(U)-1 else min((w[-1][2]+U[j+1][1][0][1])/2, w[-1][2]+.30)
            y = x[int(a*SR):int(b*SR)].copy(); n = int(.012*SR); y[:n] *= np.linspace(0, 1, n); m = int(.05*SR); y[-m:] *= np.linspace(1, 0, m); P[q] = (y, [[s, round(u-a, 3), round(v-a, 3)] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
    return P
def tahmin():
    P = {}
    for q in SOZ:
        W, t = [], 0.
        for w in OKU[q].split(): u = .115+.054*len(w); W.append([w, round(t, 3), round(t+u, 3)]); t += u+(.38 if w[-1] in '.?!' else .2 if w[-1] in ',:' else .03)
        P[q] = (np.zeros(int(t*SR), np.float32), W, 0., W[-1][2])
    return P
if __name__ == '__main__':
    P = tahmin() if '--tahmin' in sys.argv else parcalar(); t = 0.; Z, W, B, AN, YER = {}, {}, {}, {}, []
    for a, b in AYNI.items(): P[a] = P[b]
    onceki = None
    for q in SOZ:
        if q[0] != onceki:
            if onceki: AN[onceki+'son'] = round(float(t), 3)
            B[q[0]] = round(float(t), 3); t += BAS[q[0]]; onceki = q[0]
        else: t += ONCE.get(q, .65)*ORAN
        y, w, a, b = P[q]; YER.append((t-a, y)); G = SOZ[q].split(); assert len(G) == len(w), q; W[q] = [[s, round(float(t-a+u), 3), round(float(t-a+v), 3)] for s, (_, u, v) in zip(G, w)]; Z[q] = [round(float(t), 3), round(float(t-a+b), 3)]; t += b-a
    AN['Ison'] = round(float(t), 3); D_ = round(t+SONU, 2); vo = np.zeros(int((D_+1)*SR), np.float32)
    for a, y in YER: i = max(0, int(a*SR)); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(VERI+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(D=D_, B=B, AN=AN, Z=Z, W=W, SOZ=SOZ), open(VERI+'/zaman.json', 'w'), ensure_ascii=False, indent=0); print('süre', D_, f'{int(D_//60)}:{D_%60:04.1f}', B)
