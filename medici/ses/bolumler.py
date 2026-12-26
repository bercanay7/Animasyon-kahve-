"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py -> metinler ve karakter sayısı.
Tek ses: Emrullah. Ton: arkadaşına anlatır gibi, sakin, meraklı, telaşsız. L01-L03, A01-A03'ün aynı sesidir (filmin oyunu)."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = dict(re.findall(r'^- ([A-P]\d\d) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)); AYNI = dict(L01='A01', L02='A02', L03='A03')
OKUNUS = [('Medici', 'Mediçi'), ('Cosimo', 'Kozimo'), ('Michelangelo', 'Mikelanjelo'), ('da Vinci', 'da Vinçi')]     # altyazıda özgün yazım kalır
def oku_(c):
    for a, b in OKUNUS: c = c.replace(a, b)
    return c
OKU = {k: oku_(v) for k, v in SOZ.items()}
def ar(a, b=None): return [i for i in SOZ if i not in AYNI and a <= i <= (b or a[0]+'99')]
BOL = dict(m01=('[quietly]', ar('A00', 'B99')), m02=('[calmly]', ar('C00', 'C08')), m03=('[calmly]', ar('C09', 'C99')), m04=('[calmly]', ar('D00', 'D08')), m05=('[calmly]', ar('D09', 'E99')), m06=('[calmly]', ar('F00', 'F99')),
    m07=('[quietly]', ar('G00', 'G99')), m08=('[warmly]', ar('H00', 'I99')), m09=('[warmly]', ar('J00', 'J99')), m10=('[quietly]', ar('K00', 'L99')), m11=('[softly]', ar('M00', 'N99')), m12=('[quietly]', ar('O00', 'P99')))
def idler(k): return BOL[k][1]
def metin(k): return BOL[k][0]+' '+'\n\n'.join(OKU[i] for i in idler(k))
if __name__ == '__main__':
    assert sorted(sum((idler(k) for k in BOL), [])+list(AYNI)) == sorted(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print('=====', k, len(m)); print(m)
    print('toplam', n, 'satır', len(SOZ))
