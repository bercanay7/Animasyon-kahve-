"""Filmin saati. SES=klasör python zamanla.py -> film/zaman.json (yalnız sayılar) ve SES/vo.wav. Kayıt depoya girmez.
Z[id]=[t0,t1]; KEL[id]=[[harf konumu, t0, t1], ..]; ARA: satırdan önceki nefes (dönüşümler burada olur); IC: satır içi nefes."""
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from bolumler import BOL, idler, SOZ, OKU, SAY
S = os.environ['SES']; VO = S+'/vo'; SR = 48000; SEC = {k: 'a' for k in BOL}; SEC.update(json.load(open(D+'/secim.json')) if os.path.exists(D+'/secim.json') else {})
sys.path.insert(0, D+'/../film'); from saat import ARA; SONU = 10.                                # satır önü nefesler filmin saatindedir (sözsüz yerler)
KES = json.load(open(D+'/kesik.json')) if os.path.exists(D+'/kesik.json') else {}                  # {kayıt: [[t0, t1], ..]}: kelimenin içine düşmüş nefes ("Hürrem … 'deydi") kesilir
IC = json.load(open(D+'/nefes.json')) if os.path.exists(D+'/nefes.json') else {}                   # {id: [[söz, saniye] ya da [söz, önce, araya giren satır, sonra], ..]}
KAZ = json.load(open(D+'/kazanc.json')) if os.path.exists(D+'/kazanc.json') else {}               # {id: [[söz, dB], ..]}: satır içinde parçadan parçaya sıçrayan düzey; sözden bir sonraki söze kadar
YAMA = json.load(open(D+'/yama.json')) if os.path.exists(D+'/yama.json') else {}                   # tonu oturmayan satırlar ek kayıttan; "Gel" her yerde aynı ses (aynı kelime): {satir: {id: [kayıt, ilk, son]}, soz: {id: [söz sırası, kayıt, söz sırası, kazanç dB]}}
def dalga(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def esle(q, w):
    """Okunan sözcük zamanlarını altyazı sözcüklerine bağlar (sayılar yazıyla okunur)."""
    o = []; i = 0
    for s in SOZ[q].split(): n = len(SAY.get(s, s).split()); o.append([s, w[i][1], w[i+n-1][2]]); i += n
    assert i == len(w), (q, i, len(w)); return o
def sessiz(x, a, b):
    """İki sözcük arasındaki EN UZUN sessizliğin ortası; kesim buradan yapılır. İlk sessizlik alınınca "gitti"nin iki t'si arasından kesiyordu ("git … ti")."""
    n = int(.02*SR); L = np.arange(int(max(0, a)*SR), max(int(max(0, a)*SR)+1, int(b*SR)-n), 240); E = np.array([(x[i:i+n]**2).mean() for i in L]); V = E <= max(E.min()*4, 1e-6); en = (0, int(E.argmin()), int(E.argmin())); i = 0
    while i < len(V):
        j = i
        while j < len(V) and V[j]: j += 1
        if j-i > en[0]: en = (j-i, i, j-1)
        i = j+1
    return (L[(en[1]+en[2])//2]+n/2)/SR
def giris(x, a, b):
    """Kaydın başındaki tıkırtıyı atlar: 60 ms süren ilk sesin başı."""
    n = 240; E = [np.sqrt((x[i:i+n]**2).mean()) > .0025 for i in range(int(a*SR), int((b+.6)*SR), n)]; return next((a+i*n/SR for i in range(len(E)-12) if all(E[i:i+12])), a)
def duyulan(y, u):
    """Sözcüğün gerçekten duyulduğu an. Hizalayıcı "çocuk"un son k'sini sonraki sözcüğe yazmıştı; araya konan nefes k'yi sözcüğünden koparıyordu."""
    n = 240; E = [np.sqrt((y[i:i+n]**2).mean()) > .012 for i in range(int(u*SR), min(len(y)-n, int((u+.9)*SR)), n)]; return next((u+i*n/SR for i in range(len(E)-6) if all(E[i:i+6])), u)
def parcalar():
    P = {}
    for k in BOL:
        J = json.load(open(f'{VO}/{k}_{SEC[k]}.json'))['soz']; x = dalga(f'{VO}/{k}_{SEC[k]}.mp3'); i = 0; U = []
        for c0, c1 in sorted(KES.get(f'{k}_{SEC[k]}', []), reverse=True):
            m, u0, u1 = int(.008*SR), int(c0*SR), int(c1*SR); r = np.linspace(0, 1, m); x = np.concatenate([x[:u0], x[u0:u0+m]*(1-r)+x[u1:u1+m]*r, x[u1+m:]]); J = [[w, u-(c1-c0)*(u >= c1), v-(c1-c0)*(v >= c1)] for w, u, v in J]
        for q in idler(k): n = YAMA.get('eski', {}).get(q) or len(OKU[q].split()); assert q in YAMA.get('satir', {}) or [w[0] for w in J[i:i+n]] == OKU[q].split(), q; U.append((q, J[i:i+n])); i += n
        for j, (q, w) in enumerate(U):
            a = max(0., w[0][1]-.12) if j == 0 else max((U[j-1][1][-1][2]+w[0][1])/2, w[0][1]-.12); b = len(x)/SR if j == len(U)-1 else min((w[-1][2]+U[j+1][1][0][1])/2, w[-1][2]+.30)
            s0 = max(a, giris(x, a, w[0][2])-.08) if j == 0 else sessiz(x, U[j-1][1][-1][2]-.02, w[0][2]); s1 = b if j == len(U)-1 else sessiz(x, w[-1][2]-.02, U[j+1][1][0][2]); a_, b = max(a, s0), max(b, min(s1, b+.5)) if s1 > b else min(b, max(s1, w[-1][2]+.02))
            y = x[int(a*SR):int(b*SR)].copy(); y[:int((a_-a)*SR)] = 0; n = int(.012*SR); i_ = int((a_-a)*SR); y[i_:i_+n] *= np.linspace(0, 1, n); m = int((.05)*SR); y[-m:] *= np.linspace(1, 0, m); w = esle(q, w) if q not in YAMA.get('satir', {}) else w; P[q] = (y, [[s, u-a, v-a] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
    return yamala(P)
def kes(x, W, i, j, on=.10, son=.42):
    """Kayıttan i..j sözcükleri, iki yanındaki sessizliğin ortasından."""
    a = sessiz(x, W[i-1][2]-.02, W[i][1]+.05) if i else 0.; b = sessiz(x, W[j][2]-.02, W[j+1][2]) if j < len(W)-1 else len(x)/SR; a = max(a, W[i][1]-on-.05); b = min(b, W[j][2]+son); y = x[int(a*SR):int(b*SR)].copy(); n, m = int(.012*SR), int(.05*SR); y[:n] *= np.linspace(0, 1, n); y[-m:] *= np.linspace(1, 0, m); return y, a, b
def yamala(P):
    oku = lambda r: (dalga(f'{VO}/{r}.mp3'), json.load(open(f'{VO}/{r}.json'))['soz'])
    for q, (r, i, j, kz) in YAMA.get('satir', {}).items():
        x, W = oku(r); y, a, b = kes(x, W, i, j); assert [w[0].strip('.,?!:;') for w in W[i:j+1]] == [w.strip('.,?!:;"') for w in OKU[q].split()], (q, W[i:j+1]); w = esle(q, W[i:j+1]); P[q] = (y*10**(kz/20), [[s, u-a, v-a] for s, u, v in w], w[0][1]-a, w[-1][2]-a)
    for q, (k, r, i, kz) in YAMA.get('soz', {}).items():
        x, W = oku(r); g, a, _ = kes(x, W, i, i, .06, .40); g = g*10**(kz/20); y, w, a0, b0 = P[q]; u0 = sessiz(y, w[k-1][2]-.02, w[k][1]+.05); sn = k == len(w)-1; u1 = len(y)/SR if sn else sessiz(y, w[k][2]-.02, w[k+1][1]+.05); z = y[int(u1*SR):]; ilk = y[:int(u0*SR)].copy(); m = int(.02*SR); ilk[-m:] *= np.linspace(1, 0, m); o = W[i][1]-a; n_ = len(g)/SR; dl = u0+n_-u1; w = w[:k]+[[w[k][0], u0+o, u0+o+W[i][2]-W[i][1]]]+[[s_, u+dl, v+dl] for s_, u, v in w[k+1:]]; P[q] = (np.concatenate([ilk, g, z]), w, a0, w[-1][2])
    return P
def parca(y, a, b):
    z = y[int(a*SR):(None if b is None else int(b*SR))].copy(); n = int(.012*SR)
    if a > 0: z[:n] *= np.linspace(0, 1, n)
    if b is not None: z[-n:] *= np.linspace(1, 0, n)
    return z
def _araya(P, q, t, Z, KEL, YER):
    """Başka satırın nefesine konan satır."""
    y, w, a, b = P[q]; p = 0; KEL[q] = []; YER.append((t-a, y)); Z[q] = [round(t, 3), round(t+b-a, 3)]
    for s, u, v in w: p = SOZ[q].index(s, p); KEL[q].append([p, round(t-a+u, 3), round(t-a+v, 3)]); p += len(s)
if __name__ == '__main__':
    P = parcalar(); t = 0.; Z, KEL, YER = {}, {}, []
    KON = {g[2] for G in IC.values() for g in G if len(g) > 2}
    for q in SOZ:
        if q in KON: continue
        t += ARA.get(q, .8)
        y, w, a, b = P[q]; p = 0; KEL[q] = []; G = [(SOZ[q].index(g[0]), g[1:]) for g in IC.get(q, [])]; top = bas = onc = 0.
        for s, u, v in w:
            p = SOZ[q].index(s, p)
            for g, x in G:
                if g != p: continue
                k = sessiz(y, onc-.02, max(u, duyulan(y, u)-.03)); YER.append((t-a+top+bas, parca(y, bas, k))); bas = k; e = t-a+top+onc; top += x[0]
                if len(x) > 1: _araya(P, x[1], e+x[0], Z, KEL, YER); top += Z[x[1]][1]-Z[x[1]][0]+x[2]
            KEL[q].append([p, round(t-a+u+top, 3), round(t-a+v+top, 3)]); p += len(s); onc = v
        YER.append((t-a+top+bas, parca(y, bas, None))); Z[q] = [round(t, 3), round(t+b-a+top, 3)]; t += b-a+top
    son = round(t+SONU, 2); vo = np.zeros(int((son+1)*SR), np.float32)
    for a, y in YER: i = int(a*SR); vo[i:i+len(y)] += y[:len(vo)-i]
    zr = np.zeros(len(vo)//480+2, np.float32)
    for q, G in KAZ.items():
        N = [next(u for p_, u, v in KEL[q] if p_+len(SOZ[q][p_:].split()[0]) > SOZ[q].index(g)) for g, _ in G]+[Z[q][1]+.5]
        for (g, db), a, b in zip(G, N, N[1:]): zr[int((a-.06)*100):int((b-.06)*100)] = db
    ke = np.hanning(11)[1:-1]; zr = np.convolve(zr, ke/ke.sum(), 'same'); vo *= (10**(np.interp(np.arange(len(vo))/480., np.arange(len(zr)), zr)/20)).astype(np.float32)
    w = wave.open(S+'/vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(Z=Z, KEL=KEL, son=son), open(D+'/../film/zaman.json', 'w')); print('süre', son, f'{int(son//60)}:{son%60:04.1f}'); print(' '.join(f'{k}:{a:.1f}-{b:.1f}' for k, (a, b) in Z.items()))
