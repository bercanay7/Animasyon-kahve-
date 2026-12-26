"""Filmin saati. python zamanla.py -> VERI/zaman.json, VERI/vo.wav   (--tahmin: ses yokken harf sayısından)
Z[id]=[t0,t1], W[id]=[[söz,t0,t1],..], AN: adlı anlar, B: bölüm başları"""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU, KIM, AYNI
S = os.environ.get('SEH', '/tmp/claude-0/s/591165240433/scratchpad/seh'); VO = S+'/vo'; VERI = S+'/veri'; os.makedirs(VERI, exist_ok=True); SR = 48000
SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')) if os.path.exists(D+'/secim.json') else {})
# (önceki cümlenin bitişinden sonra kaç sn, ne). '@ad' = adlı an, 'X' = bölüm başı
AKIS = [('X', 'A'), (1.1, 'A01'), (.45, 'A02'), (.55, 'A03'), (1.3, '@sabah1'), (1.0, 'A04'), (.8, 'A05'), (.7, '@ad'), (2.7, '@Ason'),
 ('X', 'B'), (.7, 'B01'), (.6, 'B02'), (.8, 'B03'), (.7, '@Bson'),
 ('X', 'C'), (.9, 'C01'), (.8, 'C02'), (1.0, 'C03'), (1.0, 'C04'), (1.6, '@Cson'),
 ('X', 'D'), (.6, 'D01'), (.6, 'D02'), (.6, 'D03'), (.6, 'D04'), (.8, 'D05'), (.7, 'D06'), (1.3, '@Dson'),
 ('X', 'E'), (1.0, 'E01'), (1.2, 'E02'), (.8, 'E03'), (.3, '@evet'), (1.7, 'E04'), (.3, 'E05'), (.6, 'E06'), (.4, 'E07'), (.9, 'E08'), (1.4, '@Eson'),
 ('X', 'F'), (.8, 'F01'), (1.6, 'F02'), (1.7, '@Fson'),
 ('X', 'G'), (.6, 'G01'), (.7, 'G02'), (.7, 'G03'), (.7, 'G04'), (1.3, 'G05'), (1.2, 'G06'), (1.4, 'G07'), (.5, 'G08'), (1.0, 'G09'), (1.4, '@Gson'),
 ('X', 'H'), (.6, 'H01'), (1.0, 'H02'), (1.2, 'H03'), (1.0, 'H04'), (1.8, '@Hson'),
 ('X', 'I'), (.8, 'I01'), (.7, 'I02'), (.8, 'I03'), (.9, 'I04'), (1.0, 'I05'), (1.1, 'I06'), (3.2, 'I07'), (1.4, 'I08'), (.8, 'I09'), (1.7, 'I10'), (3.6, '@Ison'),
 ('X', 'J'), (.8, 'J01'), (.9, 'J02'), (1.0, 'J03'), (1.2, 'J04'), (1.3, 'J05'), (5.5, '@Json'),
 ('X', 'K'), (.3, 'K01'), (1.4, 'K02'), (.7, 'K03'), (1.0, 'K04'), (.9, '@sabah2'), (.5, 'K05'), (9.0, '@bit')]
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def parcalar():
    P = {}
    for k in BOL:
        J = json.load(open(f'{VO}/{k}_{SEC[k]}.json'))['soz']; x = dalga(f'{VO}/{k}_{SEC[k]}.mp3'); i = 0; U = []
        for q in idler(k): n = len(OKU[q].split()); U.append((q, J[i:i+n])); assert [w[0] for w in J[i:i+n]] == OKU[q].split(), q; i += n
        for j, (q, w) in enumerate(U):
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
    for r in AKIS:
        if r[0] == 'X': B[r[1]] = round(float(t), 3); continue
        t += r[0]
        if r[1][0] == '@': AN[r[1][1:]] = round(float(t), 3); continue
        y, w, a, b = P[r[1]]; YER.append((t-a, y)); W[r[1]] = [[s, round(float(t-a+u), 3), round(float(t-a+v), 3)] for s, u, v in w]; Z[r[1]] = [round(float(t), 3), round(float(t-a+b), 3)]; t += b-a
    assert set(Z) == set(SOZ), set(SOZ)-set(Z); D_ = round(t+.2, 2); vo = np.zeros(int((D_+1)*SR), np.float32)
    for a, y in YER: i = max(0, int(a*SR)); vo[i:i+len(y)] += y[:len(vo)-i]
    w = wave.open(VERI+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(D=D_, B=B, AN=AN, Z=Z, W=W, SOZ=SOZ, KIM=KIM), open(VERI+'/zaman.json', 'w'), ensure_ascii=False, indent=0); print('süre', D_, B)
