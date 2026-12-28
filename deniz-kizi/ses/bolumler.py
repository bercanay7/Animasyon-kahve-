"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py [--yaz] -> metinler ve karakter sayısı.
Ton: gece, masa başında, kâğıt kesilirken anlatan biri; sıcak ve sade. Acıyı büyütmez, söyler ve susar. Cadıyı da ablaları da o konuşturur, taklit etmeden."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = {a: c.strip() for a, c in re.findall(r'^- ([A-L]\d\d) E (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)}; OKU = dict(SOZ)
BOL = dict(e1=('A01', 'A03', '[softly]'), e2=('B01', 'B04', '[warmly]'), e3=('C01', 'C04', '[warmly]'), e4=('C05', 'D02', '[softly]'), e5=('D03', 'D06', '[warmly]'), e6=('D07', 'E03', '[calmly]'), e7=('F01', 'F05', '[calmly]'), e8=('F06', 'G04', '[quietly]'), e9=('H01', 'H05', '[softly]'), e10=('H06', 'I02', '[softly]'), e11=('I03', 'J02', '[quietly]'), e12=('J03', 'J07', '[quietly]'), e13=('K01', 'K05', '[softly]'), e14=('K06', 'L03', '[calmly]'), e15=('L04', 'L06', '[softly]'))
def idler(k): L = list(SOZ); return L[L.index(BOL[k][0]):L.index(BOL[k][1])+1]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(OKU[i] for i in idler(k))
if __name__ == '__main__':
    assert sum((idler(k) for k in BOL), []) == list(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', n, 'iki çekim ~', round(n*4546/4370))
    import sys
    if len(sys.argv) > 1: [print('\n=== '+k+'\n'+metin(k)) for k in BOL]
