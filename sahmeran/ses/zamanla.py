"""Filmin saati: cümleler, sessiz yazılar (EL), davul ızgarası. python zamanla.py -> VERI/zaman.json, VERI/vo.wav
Bölüm başları davulun vuruşuna oturur (V = 0,8 sn). Z[id] = [t0, t1], W[id] = [[söz, t0, t1], ..]"""
import sys, os, json, numpy as np, subprocess
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ
S = '/tmp/claude-0/s/168265060195/scratchpad/sahmeran'; VO = S+'/vo'; VERI = S+'/veri'; os.makedirs(VERI, exist_ok=True); V = .8; SR = 48000
SEC = dict(s1='a', s2='b', s3='a', s4='b', s5='a', s6='a', s7='a', s8='b', s9='b')
# (bölüm başı 'X:', cümle öncesi boşluk) ; ELn: sessiz yazı, süre ; '@ad': adlı an
AKIS = [('X', 'A'), (1.75, 'A01'), (2.1, 'A02'), (1.0, 'A03'), (2.0, '@Ason'),
 ('X', 'B'), (.5, 'B01'), (.75, 'B02'), (.55, 'B03'), (.6, 'B04'), (2.6, 'B05'), (1.6, '@Bson'),
 ('X', 'C'), (1.4, 'C01'), (1.2, 'C02'), (.7, 'C03'), (3.6, 'C04'), (.9, 'C05'), (1.7, 'C06'), (.8, 'C07'), (.9, 'C08'), (.75, 'C09'), (.8, 'C10'), (1.5, 'C11'), (1.5, '@Cson'),
 ('X', 'D'), (.4, 'D01'), (.8, 'D02'), (.6, 'D03'), (.8, 'D04'), (.8, 'D05'), (1.7, 'D06'), (.6, 'D07'), (.6, 'D08'), (.7, 'D09'), (1.2, 'EL1', 2.6), (.5, 'EL2', 3.0),
 ('X', 'E'), (.5, 'E01'), (.8, 'E02'), (1.9, 'E03'), (1.2, '@Eson'),
 ('X', 'F'), (.5, 'F01'), (1.5, 'F02'), (.8, 'F03'), (.7, 'EL3', 3.4), (.7, 'F04'), (1.6, '@Fson'),
 ('X', 'G'), (.5, 'G01'), (.7, 'G02'), (.7, 'G03'), (.8, 'G04'), (.9, 'G05'), (.7, 'EL4', 2.9), (.3, 'EL5', 3.0), (.6, 'G06'), (.7, 'G07'), (4.2, '@Gson'),
 ('X', 'H'), (.5, 'H01'), (.7, 'H02'), (.9, 'H03'), (.6, 'H04'), (.7, 'H05'), (2.4, '@Hson'),
 ('X', 'I'), (.6, 'I01'), (.8, 'I01b'), (1.0, 'I02'), (1.9, '@sus'), (2.6, '@uyan'), (8.6, '@don'), (3.4, 'EL6', 3.6), (.5, 'EL7', 3.8), (.6, '@Ison'),
 ('X', 'J'), (1.5, 'J01'), (.8, 'J02'), (.9, 'EL8', 3.6), (.8, 'J03'), (2.3, '@kart'), (3.9, 'EL9', 3.6), (1.0, '@bit')]
EL = dict(EL1='ONU GÖRENDE ÇIKAR.', EL2='SENDE DE ÇIKTI.', EL3='İLK YALANI O SÖYLEDİ.', EL4='İLK SUYU VEZİRE VER.', EL5='SONUNCUYU SEN İÇ.', EL6='DAVUL ÇALDIKÇA|DÜĞÜN SÜRÜYOR SANIYORLAR.', EL7='SUSTUĞU GÜN|ŞEHRE ÇIKACAKLAR.', EL8='ARTIK SEN DE BİLİYORSUN.|SÖYLEME.', EL9='VİDEO BİTİNCE|DAVUL SUSACAK.')
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
if __name__ == '__main__':
    P = {}                                                            # cümle -> (dalga parçası, sözcükler)
    for k in BOL:
        J = json.load(open(f'{VO}/{k}_{SEC[k]}.json'))['soz']; x = dalga(f'{VO}/{k}_{SEC[k]}.mp3'); i = 0; ids = idler(k); U = []
        for q in ids: n = len(SOZ[q].split()); U.append((q, J[i:i+n])); assert [w[0] for w in J[i:i+n]] == SOZ[q].split(), q; i += n
        for j, (q, w) in enumerate(U):
            a = 0. if j == 0 else max((U[j-1][1][-1][2]+w[0][1])/2, w[0][1]-.12); b = len(x)/SR if j == len(U)-1 else min((w[-1][2]+U[j+1][1][0][1])/2, w[-1][2]+.25)
            y = x[int(a*SR):int(b*SR)].copy(); n = int(.012*SR); y[:n] *= np.linspace(0, 1, n); m = int(.05*SR); y[-m:] *= np.linspace(1, 0, m); P[q] = (y, [[s, round(u-a, 3), round(v-a, 3)] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
    t = 0.; Z, W, B, AN, YER = {}, {}, {}, {}, []
    for r in AKIS:
        if r[0] == 'X': t = np.ceil(t/V-1e-6)*V; B[r[1]] = round(float(t), 3); continue
        t += r[0]
        if r[1][0] == '@': AN[r[1][1:]] = round(float(t), 3); continue
        if r[1].startswith('EL'): Z[r[1]] = [round(float(t), 3), round(float(t+r[2]), 3)]; t += r[2]; continue
        y, w, a, b = P[r[1]]; YER.append((t-a, y)); W[r[1]] = [[s, round(float(t-a+u), 3), round(float(t-a+v), 3)] for s, u, v in w]; Z[r[1]] = [round(float(t), 3), round(float(t-a+b), 3)]; t += b-a
    AN['sus'] = round(float(np.ceil(AN['sus']/V)*V), 3)-.0; D_ = float(np.ceil(t/V)*V); vo = np.zeros(int((D_+1)*SR), np.float32)
    for a, y in YER: i = max(0, int(a*SR)); vo[i:i+len(y)] += y[:len(vo)-i]
    import wave; w = wave.open(VERI+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(D=D_, V=V, B=B, AN=AN, Z=Z, W=W, EL=EL, SOZ=SOZ), open(VERI+'/zaman.json', 'w'), ensure_ascii=False, indent=0); print('süre', round(D_, 1), B, AN); print({k: v for k, v in Z.items() if k.startswith('EL')})
