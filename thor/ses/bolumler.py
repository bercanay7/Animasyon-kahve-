"""Seslendirme bölümleri: senaryo.md'den okunur, adlar Türkçe okunuşuyla yazılır. python bolumler.py -> metinler ve karakter sayısı"""
import re, os, json
Y = os.path.dirname(os.path.abspath(__file__)); OKU = {'Thor': 'Tor', 'Freyja': 'Freya', 'Heimdall': 'Heymdal', 'Thrym': 'Trim', 'Loki verdi': 'Loki verdi'}
SOZ = dict(re.findall(r'^- ([A-I]\d\d) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M))
BOL = dict(s1=('A', '[calmly]'), s2=('B', '[calmly]'), s3=('C', '[calmly]'), s4=('D01 D02 D03 D04 D05', '[calmly]'), s5=('D06 D07 D08 D09 D10 D11', '[calmly]'), s6=('E', '[warmly]'), s7=('F', '[warmly]'), s8=('G H', '[softly]'), s9=('I', '[softly]'))
CIFT = ('s1', 's3', 's5', 's8', 's9')                 # iki çekim: açılış, Freyja, yasa, çekiç, son
def idler(k): return [i for i in SOZ if any(i == u or (len(u) == 1 and i[0] == u) for u in BOL[k][0].split())]
def oku(m):
    for a, b in OKU.items(): m = m.replace(a, b)
    return m
def metin(k): return BOL[k][1]+' '+'\n\n'.join(oku(SOZ[i]) for i in idler(k))
if __name__ == '__main__':
    n = 0
    for k in BOL: m = metin(k); c = 2 if k in CIFT else 1; n += len(m)*c; print('=====', k, len(m), 'x', c); print(m)
    print('toplam', n)
