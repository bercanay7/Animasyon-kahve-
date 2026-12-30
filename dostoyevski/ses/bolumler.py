"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py [--yaz] -> metinler ve karakter sayısı.
Ton: gece, bir masanın başında, elindeki kutuyu önüne koymuş biri. Acele yok, vurgu yok; cümleler birbirine bağlanır. Beş dakikanın içinde ses alçalır."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = {a: c.strip() for a, c in re.findall(r'^- ([A-M]\d\d) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)}
SAY = {'1849.': 'bin sekiz yüz kırk dokuz.', '22': 'yirmi iki', '1866,': 'bin sekiz yüz altmış altı,'}     # sayılar yazıyla okutulur; altyazıda rakam kalır
OKU = {k: ' '.join(SAY.get(w, w) for w in v.split()) for k, v in SOZ.items()}
OKU = {k: re.sub(r'(^|[.!?] )([a-zçğıöşü])', lambda m: m[1]+{'i': 'İ', 'ı': 'I'}.get(m[2], m[2].upper()), v) for k, v in OKU.items()}
BOL = dict(a=('A01', 'A06', '[warmly]'), b=('B01', 'C04', '[calmly]'), d=('D01', 'D06', '[warmly]'), e=('E01', 'E10', '[warmly]'), f=('F01', 'F10', '[calmly]'), g=('G01', 'G11', '[quietly]'), g2=('G12', 'G21', '[quietly]'), h=('H01', 'I06', '[calmly]'), j=('J01', 'J05', '[warmly]'), k=('K01', 'K13', '[calmly]'), l=('L01', 'L07', '[softly]'), m=('M01', 'M01', '[warmly]'))
YUM = {}
def idler(k): L = list(SOZ); return L[L.index(BOL[k][0]):L.index(BOL[k][1])+1]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(YUM.get(i, '')+OKU[i] for i in idler(k))
if __name__ == '__main__':
    import sys
    assert sum((idler(k) for k in BOL), []) == list(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', n)
    if len(sys.argv) > 1: [print('\n=== '+k+'\n'+metin(k)) for k in BOL]
