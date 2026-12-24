"""Dört donmayı uzatır. Dilimler ve karışım değişmez: aynı donmuş kareden ve tam sessizlikten eklenir, demir vuruşu ve göz kırpma ekten sonra gelir.
Neden: kör izleyici 1,5 saniyelik donmada "internetim gitti" demedi; ilki 2,6 saniye sürsün ki M03 tutsun.
    python uzat.py ses GIRIS.wav CIKIS.wav    |    from uzat import suzgec, ekle, EK, DON"""
import json, os, sys
Z = json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../zaman.json')); FPS = 30
EK = [33, 15, 12, 12]; IC = 6                          # eklenen kare; donmanın kaçıncı karesinden sonra (orada ses tam sıfır, göz henüz açık)
def video(t): return t+sum(s for d, s in Z['DURMA'] if d < t-1e-6)      # hikâye -> video (eksiz)
DON = [(video(d), s, e/FPS) for (d, s), e in zip(Z['DURMA'], EK)]        # (videodaki yeri, süresi, eki)
def ekle(v): return v+sum(e for d, _, e in DON if v > d+IC/FPS)      # eksiz video sn -> son video sn
SURE = Z['VDUR']+sum(EK)/FPS
def suzgec():
    """ffmpeg -vf parçası: donmuş kareyi yerinde çoğaltır"""
    o, k = [], 0
    for (d, _, _), e in zip(DON, EK): o.append(f'loop=loop={e}:size=1:start={round(d*FPS)+IC+k}'); k += e
    return ','.join(o+[f'setpts=N/{FPS}/TB'])
def ses(a, b):
    import numpy as np, scipy.io.wavfile as W
    sr, x = W.read(a); P, i0 = [], 0
    for (d, _, _), e in zip(DON, EK):
        i = round((d+IC/FPS)*sr); assert abs(x[i-sr//50:i+sr//50].astype(np.float64)).max() < 2**31*1e-5, f'{d}: donmanın içi sessiz değil'
        P += [x[i0:i], np.zeros((round(e*sr/FPS), x.shape[1]), x.dtype)]; i0 = i
    y = np.vstack(P+[x[i0:]]); W.write(b, sr, y); print(b, round(len(y)/sr, 2), 'sn')
if __name__ == '__main__': ses(*sys.argv[2:4]) if sys.argv[1:2] == ['ses'] else print(suzgec(), '|', round(SURE, 2), 'sn')
