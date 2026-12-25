"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py -> metinler ve karakter sayısı.
Ton: arkadaşına anlatır gibi, sıcak, meraklı, telaşsız. Sayılar okunsun diye yazıyla verilir (OKU)."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = dict(re.findall(r'^- ([A-I]\d\d) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M))
def oku(s): return s.replace('1284 yazında', 'Bin iki yüz seksen dört yazında').replace('26 Haziran', 'Yirmi altı Haziran')
OKU = {k: oku(v) for k, v in SOZ.items()}
BOL = dict(s1=('A', '[quietly]'), s2=('B', '[warmly]'), s3=('C', '[calmly]'), s4=('D01 D02 D03 D04', '[warmly]'), s5=('D05 D06 D07 D08 D09', '[warmly]'), s6=('E', '[softly]'), s7=('F G', '[calmly]'), s8=('H', '[softly]'), s9=('I', '[softly]'))
def idler(k): return [i for i in SOZ if any(i == u or (len(u) == 1 and i[0] == u) for u in BOL[k][0].split())]
def metin(k): return BOL[k][1]+' '+'\n\n'.join(OKU[i] for i in idler(k))
if __name__ == '__main__':
    n = 0
    for k in BOL: m = metin(k); n += len(m); print('=====', k, len(m)); print(m)
    print('toplam', n)
