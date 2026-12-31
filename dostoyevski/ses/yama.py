"""Yeniden okunan cümleleri çekimlere diker. SES=klasör python yama.py -> vo/{a,k,g,g2,l}_c (ses + sözcük zamanları). x, y: 31 Aralık'ta okutulan düzeltme parçaları.
Neden: "karlı" iki çekimde de "kârlı" okunmuştu (k'nin patlaması 2,8 kHz, "kar"da 1,6); "Budala'da" bağlaç gibi vurgulanıyordu; [quietly]/[softly] ilk cümleyi fısıltıya düşürüp sonra sıçrıyordu (13 dB)."""
import os, json, subprocess, numpy as np
V = os.environ['SES']+'/vo'; SR = 48000
def dalga(k): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{V}/{k}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def soz(k): return json.load(open(f'{V}/{k}.json'))['soz']
def sessiz(x, a, b):
    n = int(.02*SR); L = np.arange(int(max(0, a)*SR), max(int(max(0, a)*SR)+1, int(b*SR)-n), 240); return (L[np.argmin([(x[i:i+n]**2).mean() for i in L])]+n/2)/SR
def dizi(cikis, L):
    """L: (çekim, ilk sözcük, son sözcük (dahil), önceki sus)"""
    Y, W, t = [], [], 0.
    for k, i, j, sus in L:
        x, w = dalga(k), soz(k); j = len(w)-1 if j is None else j; a = 0. if i == 0 else sessiz(x, w[i-1][2]-.02, w[i][1]+.02); b = len(x)/SR if j == len(w)-1 else sessiz(x, w[j][2]-.02, w[j+1][1]+.02)
        y = x[int(a*SR):int(b*SR)].copy(); n = int(.012*SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); Y += [np.zeros(int(sus*SR), np.float32), y]; t += int(sus*SR)/SR; W += [[s, round(u-a+t, 3), round(v-a+t, 3)] for s, u, v in w[i:j+1]]; t += len(y)/SR
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '320k', f'{V}/{cikis}.mp3'], input=np.concatenate(Y).astype('<f4').tobytes(), check=True); json.dump(dict(sure=round(t, 3), soz=W, fark=[]), open(f'{V}/{cikis}.json', 'w'), ensure_ascii=False); print(cikis, round(t, 2), len(W))
def yer(k, s, n=0): return [i for i, w in enumerate(soz(k)) if w[0].strip('":.,?') == s][n]
if __name__ == '__main__':
    dizi('a_c', [('a_a', 0, yer('a_a', 'Fyodor')-1, 0), ('x_a', 0, yer('x_a', 'yaşındaydı'), .12), ('a_a', yer('a_a', 'Ölecekti'), None, .12)])
    k = yer('k_b', 'İkisi'); i = [q for q in range(k) if soz('k_b')[q][0] == 'İki'][-1]; dizi('k_c', [('k_b', 0, i-1, 0), ('x_a', yer('x_a', 'İki'), yer('x_a', 'anlatır'), .10), ('k_b', k, None, .15)])
    dizi('g_c', [('y_b', 0, 2, 0), ('g_b', yer('g_b', 'Yakınında'), None, .10)])
    dizi('g2_c', [('y_b', 3, yer('y_b', 'olacağım'), 0), ('g2_b', yer('g2_b', 'Biri'), None, .12)])
    dizi('l_c', [('y_b', yer('y_b', 'Sana'), None, 0), ('l_a', yer('l_a', 'Kolunda'), None, .10)])
