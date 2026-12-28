"""Filmin saati. python zamanla.py -> film/zaman.json (yalnız sayılar) ve DZ/veri/vo.wav. Kayıt depoya girmez.
Z[id]=[t0,t1]; KEL[id]=[[harf konumu, t0, t1], ..]; ARA: satırdan önceki nefes (dönüşümler burada olur)."""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU
S = os.environ.get('DZ', '/tmp/claude-0/s/591165240433/scratchpad/dz'); VO = S+'/vo'; VERI = S+'/veri'; os.makedirs(VERI, exist_ok=True); SR = 48000
SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')))
ARA = dict(A01=1.3, A02=1.1, A03=1.5, B01=5.2, B02=1.2, B03=1.6, B04=2.6, C01=2.2, C02=1.4, C03=1.6, C04=1.4, C05=1.5, C06=1.9, D01=2.2, D02=2.0, D03=7.4, D04=1.9, D05=1.6, D06=2.2, D07=2.6, D08=1.4,
    E01=2.6, E02=1.6, E03=1.8, F01=2.0, F02=8.6, F03=3.4, F04=1.4, F05=1.6, F06=1.8, F07=1.4, F08=2.2, G01=5.2, G02=2.6, G03=3.8, G04=3.6, H01=2.8, H02=1.4, H03=8.2, H04=2.2, H05=2.0, H06=2.6, H07=1.9, I01=3.8, I02=2.4, I03=1.3, I04=1.7, I05=2.8,
    J01=4.8, J02=1.7, J03=1.5, J04=2.6, J05=1.7, J06=5.2, J07=2.2, K01=7.2, K02=2.0, K03=1.5, K04=2.1, K05=2.6, K06=2.8, K07=1.7, L01=3.6, L02=1.7, L03=1.5, L04=1.7, L05=9.4, L06=1.9); SONU = 21.
IC = dict(B03=[('Pencere', .5), ('Üfleyen', .6)], C04=[('kuğular', .5), ('buz', 1.2)], D06=[('Sonra hatırladı', .4), ('Bütün', 1.0)], H05=[('Bir gece', .9), ('El salladı', .6)], J04=[('Uykusunda', .6)], K02=[('"Kimlere', .5)], L03=[('Belki', .5)], L04=[('Ama', .5)], L05=[('Sormuştum', .5)])   # satır içi nefes: (söz, saniye)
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
def parca(y, a, b):
    z = y[int(a*SR):(None if b is None else int(b*SR))].copy(); n = int(.012*SR)
    if a > 0: z[:n] *= np.linspace(0, 1, n)
    if b is not None: z[-n:] *= np.linspace(1, 0, n)
    return z
if __name__ == '__main__':
    P = parcalar(); t = 0.; Z, KEL, YER = {}, {}, []
    for q in SOZ:
        t += ARA[q]; y, w, a, b = P[q]; p = 0; KEL[q] = []; G = [(SOZ[q].index(s), x) for s, x in IC.get(q, [])]; top = 0.; bas = 0.; onc = 0.
        for s, u, v in w:
            p = SOZ[q].index(s, p)
            for g, x in G:
                if g == p: k = (onc+u)/2; YER.append((t-a+top+bas, parca(y, bas, k))); bas = k; top += x
            KEL[q].append([p, round(t-a+u+top, 3), round(t-a+v+top, 3)]); p += len(s); onc = v
        YER.append((t-a+top+bas, parca(y, bas, None))); Z[q] = [round(t, 3), round(t+b-a+top, 3)]; t += b-a+top
    son = round(t+SONU, 2); vo = np.zeros(int((son+1)*SR), np.float32)
    for a, y in YER: i = int(a*SR); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(VERI+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(Z=Z, KEL=KEL, son=son), open(D+'/../film/zaman.json', 'w')); print('süre', son, f'{int(son//60)}:{son%60:04.1f}'); print(' '.join(f'{k}:{a:.1f}-{b:.1f}' for k, (a, b) in Z.items()))
