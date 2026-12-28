"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py [--yaz] -> metinler ve karakter sayısı.
Ton: masal anlatan yakın bir arkadaş; sıcak, telaşsız, bahanelerde hafif gülümseyen, vadilerde alçalan. Bütün kuşları o konuşturur."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = {a: c.strip() for a, c in re.findall(r'^- ([A-H]\d\d) E (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)}; OKU = dict(SOZ)
BOL = dict(e1=('A01', 'A05', '[softly]'), e2=('B01', 'B03', '[warmly]'), e3=('C01', 'C05', '[warmly]'), e4=('D01', 'D05', '[amused]'), e5=('D06', 'E03', '[warmly]'), e6=('F01', 'F04', '[calmly]'), e7=('F05', 'F10', '[quietly]'), e8=('G01', 'G07', '[quietly]'), e9=('H01', 'H05', '[softly]'), e10=('H06', 'H11', '[softly]'))
def idler(k): L = list(SOZ); return L[L.index(BOL[k][0]):L.index(BOL[k][1])+1]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(OKU[i] for i in idler(k))
if __name__ == '__main__':
    assert sum((idler(k) for k in BOL), []) == list(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', n, 'iki çekim ~', round(n*4362/4235))
    import sys
    if len(sys.argv) > 1: [print('\n=== '+k+'\n'+metin(k)) for k in BOL]
