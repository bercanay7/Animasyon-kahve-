"""Filmin saati: cümleler, kaval cümleleri, sessizlik. python zamanla.py -> VERI/zaman.json, VERI/vo.wav
Z[id] = [t0, t1], W[id] = [[söz, t0, t1], ..], AN: adlı anlar, NOTA: her kaval notasının zamanı"""
import sys, os, json, wave, numpy as np, subprocess
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU
S = '/tmp/claude-0/s/168265060195/scratchpad/kaval'; VO = S+'/vo'; VERI = S+'/veri'; os.makedirs(VERI, exist_ok=True); SR = 48000
SEC = dict(s1='a', s2='a', s3='a', s4='a', s5='a', s6='a', s7='a', s8='a', s9='a'); SEC.update(json.load(open(D+'/secim.json')) if os.path.exists(D+'/secim.json') else {})
EZGI = [0., .42, .84, 1.36, 1.9]                                       # beş nota
OY1, OY2 = 1.16, 1.0                                                  # oyunda notalar arası
AKIS = [('X', 'A'), (.2, '@k1'), (2.15, 'A01'), (.55, 'A02'), (.7, 'A03'), (1.5, '@Ason'),
 ('X', 'B'), (.35, 'B01'), (.4, 'B02'), (.4, 'B03'), (.5, 'B04'), (.55, 'B05'), (.5, 'B06'), (.8, 'B07'), (1.3, '@Bson'),
 ('X', 'C'), (.55, 'C01'), (.7, 'C02'), (.7, 'C03'), (1.0, 'C04'), (1.5, '@Cson'),
 ('X', 'D'), (.6, 'D01'), (.8, 'D02'), (.7, 'D03'), (.7, 'D04'), (1.1, '@meydan'), (3.3, 'D05'), (.8, '@oyun1'), (.35, 'D06'), (OY1*10, '@oyun1son', '@oyun1'), (1.3, 'D07'), (.9, 'D08'), (.8, '@oyun2'), (OY2*10+1.9, 'D09'), (1.5, '@Dson'),
 ('X', 'E'), (.7, 'E01'), (1.4, 'E02'), (1.7, 'E03'), (1.4, '@Eson'),
 ('X', 'F'), (.4, 'F01'), (.6, 'F02'), (.8, 'F03'), (.9, 'F04'), (1.6, '@Fson'),
 ('X', 'G'), (.3, 'G01'), (.8, 'G02'), (.9, 'G03'), (1.0, 'G04'), (.5, '@k5'), (3.2, '@Gson'),
 ('X', 'H'), (.4, 'H01'), (.7, 'H02'), (.35, '@sus'), (7.0, '@susson'), (.5, 'H03'), (1.7, '@Hson'),
 ('X', 'I'), (.5, 'I01'), (.8, 'I02'), (.9, 'I03'), (.8, 'I04'), (.8, 'I05'), (2.7, 'I06'), (.4, '@dur'), (4.9, 'I07'), (.3, '@geri'), (7.6, '@gerison'), (.4, 'I08'), (.9, '@kara'), (.7, '@k6'), (4.6, '@bit')]
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
if __name__ == '__main__':
    P = {}
    for k in BOL:
        J = json.load(open(f'{VO}/{k}_{SEC[k]}.json'))['soz']; x = dalga(f'{VO}/{k}_{SEC[k]}.mp3'); i = 0; U = []
        for q in idler(k): n = len(OKU[q].split()); U.append((q, J[i:i+n])); assert [w[0] for w in J[i:i+n]] == OKU[q].split(), q; i += n
        for j, (q, w) in enumerate(U):
            a = 0. if j == 0 else max((U[j-1][1][-1][2]+w[0][1])/2, w[0][1]-.12); b = len(x)/SR if j == len(U)-1 else min((w[-1][2]+U[j+1][1][0][1])/2, w[-1][2]+.25)
            y = x[int(a*SR):int(b*SR)].copy(); n = int(.012*SR); y[:n] *= np.linspace(0, 1, n); m = int(.05*SR); y[-m:] *= np.linspace(1, 0, m); P[q] = (y, [[s, round(u-a, 3), round(v-a, 3)] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
    t = 0.; Z, W, B, AN, YER = {}, {}, {}, {}, []
    for r in AKIS:
        if r[0] == 'X': B[r[1]] = round(float(t), 3); continue
        if r[1][0] == '@':
            t = (AN[r[2][1:]] if len(r) > 2 else t)+r[0] if not (len(r) > 2 and t > AN[r[2][1:]]+r[0]) else t; AN[r[1][1:]] = round(float(t), 3); continue
        t += r[0]; y, w, a, b = P[r[1]]; YER.append((t-a, y)); W[r[1]] = [[s, round(float(t-a+u), 3), round(float(t-a+v), 3)] for s, u, v in w]; Z[r[1]] = [round(float(t), 3), round(float(t-a+b), 3)]; t += b-a
    AN['k2'] = round(Z['B05'][0]+.2, 3); D_ = round(t+.3, 2)
    NOTA = dict(k1=[AN['k1']+e for e in EZGI], k2=[AN['k2']+e for e in EZGI], oyun1=[AN['oyun1']+OY1*i for i in range(10)], oyun2=[AN['oyun2']+OY2*i for i in range(10)], k5=[AN['k5']+e for e in EZGI], k6=[AN['k6']+e*1.12 for e in EZGI])
    vo = np.zeros(int((D_+1)*SR), np.float32)
    for a, y in YER: i = max(0, int(a*SR)); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(VERI+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(D=D_, B=B, AN=AN, Z=Z, W=W, NOTA=NOTA, SOZ=SOZ), open(VERI+'/zaman.json', 'w'), ensure_ascii=False, indent=0); print('süre', D_, B); print(AN); print({k: v for k, v in Z.items()})
