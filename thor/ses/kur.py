"""Seçilen çekimlerden anlatımı kurar: cümleler kesilir, sahneye göre boşlukla dizilir. python kur.py -> VERI/filmveri/vo.wav, zaman.json (zaman.py ile aynı biçim)"""
import sys, os, json, wave, subprocess, numpy as np; Y = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, Y); sys.path.insert(0, Y+'/../film')
from bolumler import BOL, SOZ, idler; from zaman import ARA
V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; SR = 48000
CEKIM = dict(s1='b', s2='c', s3='c', s4='c', s5='c', s6='c', s7='c', s8='b', s9='c')
ARA = {**ARA, **dict(A01=1.55, A02=2.15, A03=.45, A04=1.75, A05=.45, A06=1.75, B01=.55, B02=1.1, B03=.7, B04=.9, B05=1.2, B06=.8, B07=.5, B08=1.5, C01=.5, C02=.8, C03=.8, C04=.9, C05=2.4, D01=.6, D02=.7, D03=.8, D04=.55, D05=1.3, D06=.7, D07=.8, D08=1.3, D09=.5, D10=1.1, D11=1.6, E01=.55, E02=.9, E03=1.0, E04=1.3, E05=2.2, F01=1.0, F02=.9, F03=.85, F04=1.5, F05=.5, F06=.9, F07=1.5, F08=.55, F09=1.0, F10=2.0, G01=.9, G02=.8, G03=1.8, H01=.8, H02=1.4, H03=1.9, H04=1.6, H05=1.8, H06=1.9, H07=2.7, I01=.9, I02=1.1, I03=1.8, I04=1.0, I05=2.3, I06=13.4)}
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
if __name__ == '__main__':
    t = .55; Z, W, P = {}, {}, []
    for k in BOL:
        f = f'{V}/vo/{k}_{CEKIM[k]}'; x = oku(f+'.mp3'); L = json.load(open(f+'.json'))['soz']; x *= .11/np.sqrt((x[np.abs(x) > .02]**2).mean()); j = 0
        for i in idler(k):
            H = SOZ[i].split(); q = L[j:j+len(H)]; assert len(q) == len(H), i; once = L[j-1][2] if j else 0.; sonra = L[j+len(H)][1] if j+len(H) < len(L) else len(x)/SR; j += len(H)
            a = max(once+.02, q[0][1]-.06); b = min(sonra-.02, q[-1][2]+.10); y = x[int(a*SR):int(b*SR)].copy(); n = int(.012*SR); y[:n] *= np.linspace(0, 1, n); n = int(.05*SR); y[-n:] *= np.linspace(1, 0, n)**1.5
            P.append((t, y)); d = t-a; Z[i] = [round(q[0][1]+d, 3), round(q[-1][2]+d, 3)]; W[i] = [[u, round(z[1]+d, 3), round(z[2]+d, 3)] for u, z in zip(H, q)]; t = Z[i][1]+ARA.get(i, .5)
    o = np.zeros(int((t+.5)*SR)); [o.__setitem__(slice(int(a*SR), int(a*SR)+len(y)), o[int(a*SR):int(a*SR)+len(y)]+y) for a, y in P]
    w = wave.open(V+'/filmveri/vo.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o, -1, 1)*32000).astype(np.int16).tobytes()); w.close()
    json.dump(dict(Z=Z, W=W, D=round(t, 2), kaynak='emrullah'), open(V+'/filmveri/zaman.json', 'w'), ensure_ascii=False); print('süre', round(t, 1)); print({k: v for k, v in Z.items()})
