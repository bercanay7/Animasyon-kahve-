"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py [--yaz] -> metinler ve karakter sayısı.
Ton: bir aile hikâyesini bilen, acele etmeyen biri. Ses yükselmez; ağırlaştıkça sakinleşir. Fısıltı yok: [quietly] ve [softly] bölümün ilk cümlesini düşürüp sonra sıçratıyor (Dostoyevski)."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = {a: c.strip() for a, c in re.findall(r'^- ([A-K]\d\d) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)}
SAY = {}                                                                                    # metinde rakam yok; altyazıda yıllar rakama çevrilir (altyazi.py)
# yalnız okunan metin: tırnak, emir kipindeki vurguyu (GİTme) doğru heceye çeker; altyazıda tırnak yoktur
OZEL = {'A22': 'Annesi de "gitme" demişti. Dostları da.', 'E03': 'Annesi "gitme" dedi. Zaten onu her gün zehre karşı uyarırdı.', 'E04': 'Dostları da "gitme" dedi. Babam ne derse onu yaparım, dedi Mustafa.', 'E02': 'Yıllarca izin istemişti. Şimdi babası "gel" diyordu.', 'D05': 'Bence o gün elini çekmeliydi. Çekmedi. Babası "gel" demiyordu. Asker kendiliğinden gelmişti.', 'K01': 'Herkes "gitme" derken baban "gel" dese, sen gider miydin?', 'D08': "Padişahın ilk sözünü bir tarihçi yazmış: Hâşâ! Benim Mustafam böyle bir şey yapmaz."}
OKU = {k: ' '.join(SAY.get(w, w) for w in v.split()) for k, v in SOZ.items()}; assert all(len(v.split()) == len(SOZ[k].split()) for k, v in OZEL.items()); OKU.update(OZEL)
BOL = dict(k0=('A20', 'A24', '[calmly]'), a=('A01', 'A09', '[warmly]'), a2=('A10', 'A11', '[warmly]'), b=('B01', 'B09', '[warmly]'), b2=('B10', 'C05', '[warmly]'), d=('D01', 'D06', '[calmly]'), d2=('D07', 'D17', '[calmly]'), d3=('D11', 'D13', '[calmly]'), e=('E01', 'E08', '[calmly]'), f=('F01', 'F04', '[calmly]'), f2=('F05', 'F11', '[calmly]'), g=('G01', 'G09', '[calmly]'), h=('G10', 'I10', '[calmly]'), i=('I01', 'I04', '[calmly]'), j=('J02', 'K02', '[warmly]'))
def idler(k): L = list(SOZ); return L[L.index(BOL[k][0]):L.index(BOL[k][1])+1]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(OKU[i] for i in idler(k))
if __name__ == '__main__':
    import sys
    assert sum((idler(k) for k in BOL), []) == list(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', n, 'iki çekim', 2*n)
    if len(sys.argv) > 1: [print('\n=== '+k+'\n'+metin(k)) for k in BOL]
