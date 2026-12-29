"""Seslendirme bölümleri (v6): senaryo.md'den okunur. python bolumler.py [--yaz] -> metinler ve karakter sayısı.
Ton: ateş başında, acele etmeden, bir insanın hayatını anlatan biri. Paragraf paragraf okunur, cümleler birbirine bağlanır. Örtük sözleri HİÇ belli etmeden, öteki cümlelerle aynı tonda söyler. K05'ten sonra oyun biter, sesi alçalır."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = {a: c.strip() for a, _, c in re.findall(r'^- ([A-Y]\d\d) (E|BAYEZID) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)}
# Okunuş: yalnız söylenişte değişen satırlar (kelime sayısı değişebilir; dinlet.py altyazı sözüne eşler)
SAY = {"1403'te,": 'bin dört yüz üçte,', '1402,': 'bin dört yüz iki,', '28': 'yirmi sekiz', '1411': 'bin dört yüz on bir', '1413': 'bin dört yüz on üç', '1413,': 'bin dört yüz on üç,', '5': 'beş'}     # sayılar yazıyla okutulur; altyazıda rakam kalır
OKU = {k: ' '.join(SAY.get(w, w) for w in v.split()) for k, v in SOZ.items()}; OKU = {k: re.sub(r'(^|[.!?] )([a-zçğıöşü])', lambda m: m[1]+{'i': 'İ', 'ı': 'I'}.get(m[2], m[2].upper()), v) for k, v in OKU.items()}
OKU['E04'] = 'Adam fil getirmiş abi!'        # filin borusu "a"dan sonrasını bastırır; kayıt orada kesilir
BOL = dict(a=('Y01', 'A05', '[calmly]'), b=('C01', 'C06', '[warmly]'), b2=('C05', 'C08', '[warmly]'), c=('D01', 'E03', '[calmly]'), fil=('E04', 'E04', '[astonished] [breathless]'), e=('E05', 'E05', '[calmly]'), e2=('E06', 'E06', '[calmly]'), e3=('E07', 'E08', '[calmly]'), f=('F01', 'F07', '[calmly]'), f3=('F08', 'F02', '[softly]'), f2=('F09', 'F11', '[calmly]'),
    g=('G01', 'H06', '[warmly]'), g2=('H05', 'H07', '[calmly]'), g3=('H02', 'H03', '[calmly]'), i=('I01', 'I15', '[warmly]'), i3=('I13', 'I14', '[warmly]'), i2=('I03', 'I06', '[calmly]'), j=('J12', 'J25', '[warmly]'), h=('J17', 'J20', '[quietly]'), m=('J04', 'J08', '[calmly]'), k=('J09', 'K01', '[calmly]'), k3=('K02', 'K04', '[calmly]'), k2=('K05', 'K11', '[quietly]'), l0=('M02', 'M02', '[calmly]'), l=('O01', 'O04', '[calmly]'), o=('O08', 'O06', '[softly]'))
YUM = {'I07': '[softly] ', 'J23': '[softly] '}     # satır içi ton
def idler(k): L = list(SOZ); return L[L.index(BOL[k][0]):L.index(BOL[k][1])+1]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(YUM.get(i, '')+OKU[i] for i in idler(k))
if __name__ == '__main__':
    assert sum((idler(k) for k in BOL), []) == list(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', n)
    import sys
    if len(sys.argv) > 1: [print('\n=== '+k+'\n'+metin(k)) for k in BOL]
