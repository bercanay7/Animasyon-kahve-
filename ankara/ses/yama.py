"""Eski çekimle yeni okunan cümleyi tek çekimde birleştirir (v7h). SES=klasör python yama.py -> vo/i3_c, vo/b_b (ses + sözcük zamanları).
i3_c: I13 ve "Ama ilk savaşta…" i3_a'dan, arası i4_b'den. b_b: L01'in "O gün orada Bayezid'in…" cümleleri b4_b'den, gerisi b_a'dan."""
import os, json, subprocess, numpy as np
V = os.environ['SES']+'/vo'; SR = 48000
def dalga(k): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{V}/{k}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def soz(k): return json.load(open(f'{V}/{k}.json'))['soz']
def dizi(cikis, L):
    """L: (çekim, ilk sözcük sırası, son sözcük sırası, önceki sus, kazanç dB)"""
    Y, W, t = [], [], 0.
    for k, i, j, sus, db in L:
        x, w = dalga(k), soz(k); a = 0. if i == 0 else max((w[i-1][2]+w[i][1])/2, w[i][1]-.12); b = len(x)/SR if j == len(w)-1 else min((w[j][2]+w[j+1][1])/2, w[j][2]+.30)
        y = x[int(a*SR):int(b*SR)]*10**(db/20); n = int(.015*SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); Y += [np.zeros(int(sus*SR), np.float32), y.astype(np.float32)]; t += int(sus*SR)/SR
        W += [[s, round(u-a+t, 3), round(v-a+t, 3)] for s, u, v in w[i:j+1]]; t += len(y)/SR
    p = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '320k', f'{V}/{cikis}.mp3'], input=np.concatenate(Y).tobytes(), check=True); json.dump(dict(sure=round(t, 3), soz=W, fark=[]), open(f'{V}/{cikis}.json', 'w'), ensure_ascii=False); print(cikis, round(t, 2), len(W))
def yer(k, s, n=0): return [i for i, w in enumerate(soz(k)) if w[0] == s][n]
if __name__ == '__main__':
    a = yer('i3_a', 'Derken'); c = yer('i3_a', 'Ama'); dizi('i3_c', [('i3_a', 0, a-1, 0, 0), ('i4_b', 0, len(soz('i4_b'))-1, .35, 0), ('i3_a', c, len(soz('i3_a'))-1, .12, 0)])
    a = yer('b_a', 'geçti.'); c = yer('b_a', 'Oğulları'); i = yer('b4_b', 'O'); dizi('b_b', [('b_a', 0, a, 0, 0), ('b4_b', i, len(soz('b4_b'))-1, .12, 0), ('b_a', c, len(soz('b_a'))-1, .10, 0)])
def cumle_degis(vo, cikis, k, a, b, t0):
    """Bitmiş ses yolunda tek cümleyi başka çekimden koyar: k çekiminin a..b saniyesi, filmin t0'ına. Bayezid'in adı F01'de f_b'den gelir ("Ba-"; f_a "Be-" diyordu): cumle_degis(vo_son, vo_son2, 'f_b', .03, 2.95, 208.99)"""
    import wave; w = wave.open(vo); p = w.getparams(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, p.nchannels).copy(); y = dalga(k)[int(a*SR):int(b*SR)].copy(); n = int(.012*SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); i = int(t0*SR)
    x[i:i+len(y)] = np.clip(y[:, None]*32767, -32768, 32767).astype('<i2'); w = wave.open(cikis, 'wb'); w.setparams(p); w.writeframes(x.tobytes()); w.close()
