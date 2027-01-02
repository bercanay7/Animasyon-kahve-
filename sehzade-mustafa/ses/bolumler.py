"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py [--yaz] -> metinler ve karakter sayısı.
Ton: bir aile hikâyesini bilen, acele etmeyen biri. Ses yükselmez; ağırlaştıkça sakinleşir. Fısıltı yok: [quietly] ve [softly] bölümün ilk cümlesini düşürüp sonra sıçratıyor (Dostoyevski)."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = {a: c.strip() for a, c in re.findall(r'^- ([A-K]\d\d) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M)}
SAY = {}                                                                                    # metinde rakam yok; altyazıda yıllar rakama çevrilir (altyazi.py)
# yalnız okunan metin: tırnak, emir kipindeki vurguyu (GİTme) doğru heceye çeker; altyazıda tırnak yoktur
OZEL = {
    'A20': 'Babanın yanına "gitme", seni öldürtecek.',
    'A22': 'Annesi de "gitme" demişti. Dostları da.',
    'B09': 'Yıllar geçti, babası Mustafa\'yı daha da uzağa, Amasya\'ya gönderdi. Oradan da izin istedi, yine "olmaz".',
    'C01': 'Sonra bir gün, beklediği kelime geldi: "Gel". Padişah ordusuyla Sivas\'tan geçiyordu, oğlunu yanına çağırdı.',
    'D08': 'Padişahın ilk sözü şu olmuş: Hâşâ! Benim Mustafam böyle bir şey yapmaz.',
    'D18': 'Mustafa\'ya o kelimeyi yazan da oydu. Özleyen baba da, öldürecek baba da aynı kelimeyi yazar: "Gel".',
    'E01': 'Beş yıl sonra, bin beş yüz elli üçte, babası bir daha yazdı: "Gel". Sefere çıkıyordu, oğlunu yanında istiyordu.',
    'E03': 'Annesi onu her gün uyarırdı: Yediğine dikkat et, zehirlerler. Bu kez "gitme" dedi.',
    'E04': 'Dostları da "gitme" dedi. Mustafa cevap verdi: Babam ne derse onu yaparım.',
    'F03': 'Çadır yeni kurulmuştu ki karşıdan, babasının ordusundan bir ok geldi. Ucundaki kâğıdı açtı: Babanın yanına "gitme", seni öldürtecek.',
    'F09': 'Ama alacağına inanmıyordu. Babam bana bunu yapmaz, dedi. Bir kış önce babası da böyle demişti: Benim Mustafam yapmaz.',
    'F14': 'Gece oldu. Elinde iki kâğıt vardı. Biri imzasızdı: "Gitme". Öbürü babasındandı: "Gel".',
    'F15': 'Öbür çadırda Mustafa, belki hâlâ o kelimeye bakıyordu: "Gel". Arkasında başka bir şey var mı diye.',
    'F17': '"Gitme" diyen kâğıdı katladı, kesesine koydu.',
    'I01': 'Haber Amasya\'ya da vardı. Annesi "gitme" demişti.',
    'K01': 'Herkes "gitme" derken baban "gel" dese, sen gider miydin?',
}
TON = {'J03': '[warmly] '}                                                                  # bölüm içinde ton değişen yer
OKU = {k: ' '.join(SAY.get(w, w) for w in v.split()) for k, v in SOZ.items()}; assert all(len(v.split()) == len(SOZ[k].split()) for k, v in OZEL.items()); OKU.update(OZEL)
BOL = dict(k0=('A20', 'A24', '[calmly]'), a=('A01', 'A11', '[warmly]'), b=('B01', 'B15', '[warmly]'), b2=('B13', 'B12', '[calmly]'), c=('C01', 'C05', '[warmly]'), e=('E01', 'E08', '[calmly]'), f=('F01', 'D21', '[calmly]'), d=('D07', 'D09', '[calmly]'), d2=('D16', 'D25', '[calmly]'), d3=('D12', 'D18', '[calmly]'), f2=('F04', 'F19', '[calmly]'), g=('G02', 'G12', '[calmly]'), h=('G13', 'I10', '[calmly]'), i=('I01', 'H06', '[calmly]'), j=('J01', 'K02', '[calmly]'))
def idler(k): L = list(SOZ); return L[L.index(BOL[k][0]):L.index(BOL[k][1])+1]
def metin(k): return BOL[k][2]+' '+'\n\n'.join(TON.get(i, '')+OKU[i] for i in idler(k))
if __name__ == '__main__':
    import sys
    assert sum((idler(k) for k in BOL), []) == list(SOZ); n = 0
    for k in BOL: m = metin(k); n += len(m); print(k, len(m), idler(k)[0], '..', idler(k)[-1])
    print('toplam', n, 'iki çekim', 2*n)
    if len(sys.argv) > 1: [print('\n=== '+k+'\n'+metin(k)) for k in BOL]
