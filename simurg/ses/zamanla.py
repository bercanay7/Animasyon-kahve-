"""Filmin saati. python zamanla.py -> film/zaman.json (yalnız sayılar) ve SI/veri/vo.wav. Kayıt depoya girmez.
Z[id]=[t0,t1]; KEL[id]=[[harf konumu, t0, t1], ..]; ARA: satırdan önceki nefes (dönüşümler burada olur)."""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU
S = os.environ.get('SI', '/tmp/claude-0/s/591165240433/scratchpad/si'); VO = S+'/vo'; VERI = S+'/veri'; os.makedirs(VERI, exist_ok=True); SR = 48000
SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')))
ARA = dict(A01=1.3, A02=.9, A03=1.0, A04=.9, A05=1.9, B01=2.6, B02=1.5, B03=1.2, C01=1.9, C02=1.1, C03=.7, C04=.9, C05=.8, D01=1.4, D02=1.9, D03=2.5, D04=2.4, D05=2.5, D06=2.8, D07=1.8, D08=1.2,
    E01=2.0, E02=1.6, E03=9.8, F01=2.8, F02=2.6, F03=2.4, F04=2.8, F05=2.4, F06=6.6, F07=2.8, F08=3.2, F09=2.8, F10=2.6, G01=6.9, G02=2.2, G03=1.8, G04=1.8, G05=3.2, G06=1.4, G07=1.6, H01=2.8, H02=2.2, H03=1.8, H04=1.5, H05=2.6, H06=3.2, H07=2.6, H08=6.4, H09=2.8, H10=3.6, H11=2.7); SONU = 12.5
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def parcalar():
    P = {}
    for k in BOL:
        J = json.load(open(f'{VO}/{k}_{SEC[k]}.json'))['soz']; x = dalga(f'{VO}/{k}_{SEC[k]}.mp3'); i = 0; U = []
        for q in idler(k): n = len(OKU[q].split()); assert [w[0] for w in J[i:i+n]] == OKU[q].split(), q; U.append((q, J[i:i+n])); i += n
        for j, (q, w) in enumerate(U):
            a = max(0., w[0][1]-.12) if j == 0 else max((U[j-1][1][-1][2]+w[0][1])/2, w[0][1]-.12); b = len(x)/SR if j == len(U)-1 else min((w[-1][2]+U[j+1][1][0][1])/2, w[-1][2]+.30)
            y = x[int(a*SR):int(b*SR)].copy(); n = int(.012*SR); y[:n] *= np.linspace(0, 1, n); m = int(.05*SR); y[-m:] *= np.linspace(1, 0, m); P[q] = (y, [[s, u-a, v-a] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
    return P
if __name__ == '__main__':
    P = parcalar(); t = 0.; Z, KEL, YER = {}, {}, []
    for q in SOZ:
        t += ARA[q]; y, w, a, b = P[q]; YER.append((t-a, y)); p = 0; KEL[q] = []
        for s, u, v in w: p = SOZ[q].index(s, p); KEL[q].append([p, round(t-a+u, 3), round(t-a+v, 3)]); p += len(s)
        Z[q] = [round(t, 3), round(t+b-a, 3)]; t += b-a
    son = round(t+SONU, 2); vo = np.zeros(int((son+1)*SR), np.float32)
    for a, y in YER: i = int(a*SR); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(VERI+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(Z=Z, KEL=KEL, son=son), open(D+'/../film/zaman.json', 'w')); print('süre', son, f'{int(son//60)}:{son%60:04.1f}'); print(' '.join(f'{k}:{a:.1f}-{b:.1f}' for k, (a, b) in Z.items()))
