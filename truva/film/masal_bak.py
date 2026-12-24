"""Altın masala bakış: python masal_bak.py CIKTI 'ifade' ['ifade'...]   ifade: K,t değişkenleriyle masal işlevleri; en=... ortamdan. Her ifade bir kare; yan yana yazar.
Örnek: BOY=540 python masal_bak.py x.jpg "kam=KAM['m_kiz'];K=zemin(kam,1);ciz(K,'m_kiz',kam,.5)" """
import sys, time; from masal import *
def isik(K, t, lx=-.2, ly=-.6, guc=.6): F = isikla(K, t, lx, ly, guc=guc, altin=.8, cam=.8)[0]; return parla(F, .72, 16, .42)
def kare(s, t=1.):
    g = dict(globals()); g['t'] = t; t0 = time.process_time(); exec(s, g); K = g['K']; t1 = time.process_time(); F = isik(K, g['t']); k = bitir(F, int(g['t']*30)); return k, (t1-t0, time.process_time()-t1)
if __name__ == '__main__':
    o = sys.argv[1]; T = []; n = int(os.environ.get('N', 2)); w = int(os.environ.get('EN', 0)) or W
    for s in sys.argv[2:]: k, d = kare(s); print(f'masal {d[0]:.2f} sn, ışık+bitiriş {d[1]:.2f} sn (işlemci)'); T.append(cv2.resize(k, (w, w*9//16), interpolation=cv2.INTER_AREA) if w != W else k)
    while len(T) % n and len(T) > 1: T.append(np.zeros_like(T[0]))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]) if len(T) > 1 else T[0], [1, 90])
