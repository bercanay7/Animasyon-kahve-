"""Filmin saati. python zamanla.py -> MED/veri/zaman.json, vo.wav   (--tahmin: ses yokken harf sayısından)
Z[id]=[t0,t1], W[id]=[[söz,t0,t1],..], B: bölüm başları, AN: bölüm sonları ve adlı anlar"""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU, AYNI
S = os.environ.get('MED', '/tmp/claude-0/s/591165240433/scratchpad/med'); VO = S+'/vo'; VERI = S+'/veri'; os.makedirs(VERI, exist_ok=True); SR = 48000
SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')) if os.path.exists(D+'/secim.json') else {})
BAS = dict(A=1.2, B=1.5, C=2.4, D=2.6, E=1.8, F=2.2, G=2.4, H=2.4, I=1.8, J=2.4, K=2.4, L=3.2, M=2.4, N=2.4, O=2.8, P=3.4)     # bölüm başındaki nefes (dönüşüm burada olur)
ONCE = dict(A02=.6, A03=.7, A04=.9, A05=1.2, A06=2.2, B03=.8, B05=1.0, C04=.9, C07=.9, C12=1.2, C13=1.1, C15=1.3, D06=1.2, D08=1.1, D09=1.4, D11=.9, D13=1.1, D14=1.3, E02=1.2, E04=1.3, E05=1.6, E06=1.4, F03=1.1, F05=1.0, F07=1.2, F08=1.3, F09=2.0, G04=1.1, G05=1.2, G07=1.6, G08=1.0, G09=1.4, G10=1.3,
    H04=1.4, H05=1.6, I02=1.0, I03=1.1, I05=1.2, I06=1.2, I07=1.4, I08=1.3, J03=1.0, J05=1.3, J07=1.1, J09=1.3, J11=1.2, J12=1.3, J13=1.4, K02=1.1, K04=1.1, L02=.6, L03=.7, L04=1.6, L05=1.6, L06=2.2, L07=1.8, L08=1.1, L10=1.4, L11=1.8, M02=1.6, M03=1.5, N02=1.2, N03=1.2, N05=1.5, O02=1.3, O03=1.5, O04=1.3, O05=1.8, P02=1.6, P03=1.5, P04=2.0)     # cümle öncesi sessizlik; yoksa .65
ORAN = 1.0; SONU = 7.0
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
    AN['Pson'] = round(float(t), 3); D_ = round(t+SONU, 2); vo = np.zeros(int((D_+1)*SR), np.float32)
    for a, y in YER: i = max(0, int(a*SR)); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(VERI+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(D=D_, B=B, AN=AN, Z=Z, W=W, SOZ=SOZ), open(VERI+'/zaman.json', 'w'), ensure_ascii=False, indent=0); print('süre', D_, f'{int(D_//60)}:{D_%60:04.1f}', B)
