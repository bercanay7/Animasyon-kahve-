"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py -> metinler ve karakter sayısı.
Ton: arkadaşına anlatır gibi, sıcak, meraklı, telaşsız. e* Emrullah, s* Şehrazat, d* kız kardeşi. E04 = A01'in aynı sesi."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
_R = re.findall(r'^- ([A-K]\d\d) ([EŞD]) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)
SOZ = {a: c for a, b, c in _R}; KIM = {a: b for a, b, c in _R}; AYNI = dict(E04='A01'); OKU = dict(SOZ)
OKU['A05'] = 'Masalı bitirseydi... o sabah ölecekti.'
BOL = dict(e1=('E', 'A B', '[quietly]'), e2=('E', 'C', '[calmly]'), e3=('E', 'D', '[warmly]'), e4=('E', 'E F', '[softly]'), e5=('E', 'G H', '[warmly]'), e6=('E', 'I', '[calmly]'), e7=('E', 'J K', '[softly]'),
    s1=('Ş', 'A E', '[softly]'), s2=('Ş', 'G', '[softly]'), s3=('Ş', 'I K', '[softly]'), d1=('D', 'E', '[softly]'))
def idler(k): return [i for i in SOZ if KIM[i] == BOL[k][0] and i[0] in BOL[k][1].split() and i not in AYNI]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(OKU[i] for i in idler(k))
if __name__ == '__main__':
    n = {}; assert sorted(sum((idler(k) for k in BOL), [])+list(AYNI)) == sorted(SOZ)
    for k in BOL: m = metin(k); n[BOL[k][0]] = n.get(BOL[k][0], 0)+len(m); print('=====', k, len(m)); print(m)
    print('toplam', sum(n.values()), n, 'satır', len(SOZ))
