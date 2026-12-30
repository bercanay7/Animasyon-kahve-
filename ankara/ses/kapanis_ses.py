"""Kapanış kartının sesi: python kapanis_ses.py SOZ.wav FILM_MIKS.wav FILM_SOZ.wav CIKIS.wav
Söz filmdekiyle aynı yükseklikte durur: kazanç, film miksinin sözlü yerleriyle ölçülür. FILM_MIKS + kart = ana ses."""
import sys, os, wave
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from efekt import *
import calgi
T, VO = 17.5, 3.15; W_ = lambda x: VO+x; T_DUG, T_SEN, T_ZK, T_AB, T_SO = W_(.80), W_(1.84), W_(3.12), W_(4.08), W_(4.96); T_GIR, T_DUR = T_AB-.1, W_(6.1)      # film/n_kapanis.py ile aynı
def oku(p, ka=None): w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32)/32768; return x.reshape(-1, w.getnchannels())
def rms(x, e=.02): x = x[np.abs(x) > e]; return float(np.sqrt((x**2).mean()))
if __name__ == '__main__':
    soz, miks, fsoz, cik = sys.argv[1:5]; kur(T); q = .235
    dem(('A2', 'E3', 'A3'), .5, 7.2, .075, 1.8, .3); akor(('A2', 'E3', 'A3', 'C4', 'E4'), 1.55, .085, .11)                       # karanlıktan yavaş çıkar: filmin sonundaki sessizlik bozulmaz
    fis(T_DUG-1.3, .8, .05, .5, 300, 2600); cirp(T_DUG+.32, .20, .25); def_(T_DUG+.33, .18, 0, .2)                                   # düğme yerine oturur
    for i, n in enumerate(('E4', 'G4', 'A4', 'C5')): dikis_s(T_SEN+.02+.24*i, .26, .25); kopuz(n, T_SEN+.10+.24*i, .10, .25, 1.4, .6, False)      # dört iplik, dört nota
    fis(T_SEN+1.0, .5, .07, .6, 700, 5200)
    b = ezgi(T_ZK+.02, q, 0, 5, .20, .05); usul(T_ZK+.02, q, 5, .15, .7); dem(('A2', 'E3', 'C4'), T_ZK, b-T_ZK+3.2, .10, .2, .35)
    [dikis_s(T_AB+.35+.22*i, .07, -.5+.05*i) for i in range(7)]                                                                # boş yerin teyeli
    kosu(T_GIR, T_DUR-T_GIR-.35, .20, -.85, .05, .11); nal(T_DUR-.35, .5, .17, .12, .05, .1)
    fis(T_DUR+.02, .62, .13, -.1, 700, 6000); cirp(T_DUR+.68, .16, -.45); [cin(n, T_DUR+1.0+.13*i, .055, 2.6, -.4) for i, n in enumerate(('A4', 'C5', 'E5'))]
    akor(('A2', 'E3', 'A3', 'C4', 'E4', 'A4'), b+.02, .24, .06); cin('A5', b+.45, .035, 2.4, .2)
    akor(('A2', 'E3', 'A3', 'C4', 'E4'), T-4.3, .13, .10); cin('E5', T-3.3, .03, 2.6, -.2)                                  # bitiş ekranı dururken sönen son akor
    v = oku(soz)[:, 0]; y = np.zeros(int(T*SR), np.float64); i0 = int(VO*SR); y[i0:i0+len(v)] = v[:len(y)-i0]; ky = np.arange(len(y))/SR; zz = 10**(-2.5*(1-np.clip((ky-T_ZK+.45)/.4, 0, 1))/20)      # ilk cümle bir tık alçak: önünde sessizlik var
    X = bitir(cik, -13.8, y*zz*(.135/rms(y)), .9, .85, .40)
    F, G, K = oku(miks), oku(fsoz)[:, 0], oku(cik); n = min(len(F), len(G)); m = np.abs(G[:n]) > .05*np.abs(G).max(); hed = float(np.sqrt((F[:n].mean(1)[m]**2).mean())); s = np.abs(y[:len(K)]) > .05*np.abs(y).max(); var = float(np.sqrt((K.mean(1)[:len(s)][s]**2).mean())); g = hed/var; K = K*g; t = np.arange(len(K))/SR; K *= (np.clip((T-.05-t)/.7, 0, 1)**1.3)[:, None]; tepe = np.abs(K).max(); K *= min(1, .74/tepe)
    w = wave.open(cik, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((K*32767).astype('<i2').tobytes()); w.close(); print('kazanç dB', round(20*np.log10(g), 2), 'tepe', round(20*np.log10(min(tepe, .74)), 2), 'süre', len(K)/SR)
