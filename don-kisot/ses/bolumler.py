"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py -> metinler ve karakter sayısı.
Ton: arkadaşına anlatır gibi, sıcak, meraklı, telaşsız. e* Emrullah (anlatıcı), s* Sanço (beş replik)."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
_R = re.findall(r'^- ([A-I]\d\d) ([ES]) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)
SOZ = {a: c for a, b, c in _R}; KIM = {a: b for a, b, c in _R}; OKU = dict(SOZ)
BOL = dict(e1=('E', 'A', '[quietly]'), e2=('E', 'B', '[warmly]'), e3=('E', 'C D', '[calmly]'), e4=('E', 'E', '[warmly]'), e5=('E', 'F', '[calmly]'), e6=('E', 'G', '[quietly]'), e7=('E', 'H', '[softly]'), e8=('E', 'I', '[softly]'),
    s1=('S', 'A D E', '[excited]'), s2=('S', 'H', '[pleading]'))
def idler(k): return [i for i in SOZ if KIM[i] == BOL[k][0] and i[0] in BOL[k][1].split()]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(OKU[i] for i in idler(k))
if __name__ == '__main__':
    n = {}; assert sorted(sum((idler(k) for k in BOL), [])) == sorted(SOZ)
    for k in BOL: m = metin(k); n[BOL[k][0]] = n.get(BOL[k][0], 0)+len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', sum(n.values()), n, 'satır', len(SOZ), 'iki çekim ~', round(sum(n.values())*4362/4235))
