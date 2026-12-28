"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py [--yaz] -> metinler ve karakter sayısı.
Ton: ateş başında iyi hikâye anlatan biri; rahat, hafif alaycı. Örtük sözleri HİÇ belli etmeden, öteki cümlelerle aynı tonda söyler. K'da sesi alçalır, L'den sonra oyun biter."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = {a: c.strip() for a, _, c in re.findall(r'^- ([A-O]\d\d) (E|BAYEZID) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)}
# Okunuş: yalnız söylenişte değişen satırlar (kelime sayısı değişebilir; dinlet.py altyazı sözüne eşler)
SAY = {'1402': 'bin dört yüz iki', '1402.': 'bin dört yüz iki.', '1396.': 'bin üç yüz doksan altı.', '28': 'yirmi sekiz', '1411': 'bin dört yüz on bir', '5': 'beş', "1413'te,": 'bin dört yüz on üçte,', '1389,': 'bin üç yüz seksen dokuz,', "1427'de": 'bin dört yüz yirmi yedide'}     # sayılar yazıyla okutulur; altyazıda rakam kalır
OKU = {k: ' '.join(SAY.get(w, w) for w in v.split()) for k, v in SOZ.items()}; OKU = {k: re.sub(r'(^|[.!?] )([a-zçğıöşü])', lambda m: m[1]+{'i': 'İ', 'ı': 'I'}.get(m[2], m[2].upper()), v) for k, v in OKU.items()}
OKU['E04'] = 'Adam fil getirmiş abi!'        # filin borusu "a"dan sonrasını bastırır; kayıt orada kesilir
BOL = dict(a=('A01', 'A05', '[calmly]'), b1=('B01', 'B06', '[calmly]'), c=('C01', 'C05', '[warmly]'), d=('D01', 'E03', '[calmly]'), fil=('E04', 'E04', '[astonished] [breathless]'), e=('E05', 'E07', '[seriously]'), f=('F01', 'G03', '[calmly]'), h=('H01', 'H03', '[warmly]'), i=('I01', 'I06', '[warmly]'), j=('J01', 'J08', '[warmly]'), k1=('K01', 'K04', '[calmly]'), k2=('K05', 'K09', '[quietly]'), l=('L01', 'M04', '[calmly]'), n=('N01', 'O02', '[calmly]'), o=('O03', 'O06', '[softly]'), yeni=(None, None, '[warmly]'), y2=(None, None, '[warmly]'), y3=(None, None, '[quietly]'))
YENI = ['C06', 'C07', 'C08', 'F05', 'F06', 'H04', 'I07', 'J09', 'L06', 'M05', 'N04']     # 29 Aralık'ta eklenen soluk satırları: ayrı tek çekim, I07'den önce [softly]
EK = dict(yeni=YENI, y2=['B07', 'C09', 'F07', 'F08', 'H05', 'I08', 'I11', 'I12', 'I10', 'J10', 'J11'], y3=['K10', 'N06', 'N05', 'N07', 'N08', 'O07'])     # v5: kardeşlere yakından bakış
def idler(k): L = [i for i in SOZ if i not in sum(EK.values(), [])]; return EK[k] if k in EK else L[L.index(BOL[k][0]):L.index(BOL[k][1])+1]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(('[softly] ' if i in ('I07', 'F08', 'I10', 'J11', 'N08') else '')+OKU[i] for i in idler(k))
if __name__ == '__main__':
    assert sorted(sum((idler(k) for k in BOL), [])) == sorted(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', n, 'iki çekim ~', round(n*6674/6684))
    import sys
    if len(sys.argv) > 1: [print('\n=== '+k+'\n'+metin(k)) for k in BOL]
