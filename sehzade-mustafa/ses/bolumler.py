"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py [--yaz] -> metinler ve karakter sayısı.
Ton: bir aile hikâyesini bilen, acele etmeyen biri. Ses yükselmez; ağırlaştıkça sakinleşir. Fısıltı yok: [quietly] ve [softly] bölümün ilk cümlesini düşürüp sonra sıçratıyor (Dostoyevski)."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = {a: c.strip() for a, c in re.findall(r'^- ([A-K]\d\d) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)}
SAY = {}                                                                                    # metinde rakam yok; altyazıda yıllar rakama çevrilir (altyazi.py)
OKU = {k: ' '.join(SAY.get(w, w) for w in v.split()) for k, v in SOZ.items()}
BOL = dict(a=('A01', 'A14', '[warmly]'), b=('B01', 'B08', '[warmly]'), c=('B09', 'C05', '[warmly]'), d=('D01', 'D07', '[calmly]'), d2=('D08', 'D13', '[calmly]'), e=('E01', 'E07', '[calmly]'), f=('F01', 'F11', '[calmly]'), g=('G01', 'G12', '[calmly]'), h=('G13', 'H04', '[calmly]'), i=('H05', 'I04', '[calmly]'), j=('J01', 'K02', '[warmly]'))
def idler(k): L = list(SOZ); return L[L.index(BOL[k][0]):L.index(BOL[k][1])+1]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(OKU[i] for i in idler(k))
if __name__ == '__main__':
    import sys
    assert sum((idler(k) for k in BOL), []) == list(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', n, 'iki çekim', 2*n)
    if len(sys.argv) > 1: [print('\n=== '+k+'\n'+metin(k)) for k in BOL]
