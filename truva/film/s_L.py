"""L: İTİRAF. Numara ağır çekimde yeniden yapılır; anlatıcı resmin önüne çıkar.
L01-L02  Resim kararır; TROIA ve PRIAMVS büyüyüp sırayla yanar, üçüncü şerit tam ortaya gelirken arkasını döner. Kamera onun yanına iner: SVNON tutuşur, şerit kopup doğrulur, V kapanıp I olur: SINON. (s_L_ad.py)
L03      Tek kare, dört kişi karanlıkta yan yana; ışık sırayla geçer. Rahip, kral, Kassandra kendi telleri ve kendi sözleriyle; en sağdaki genç adamın dudağı baştan beri anlatıcıyla oynar. (s_L_hafiza.py)
İKİ KAYIT filmin 0:21'i ile 2:05'i yan yana: aynı söz, aynı ağız, aynı telin aynı kıvrımı; sonra yalnız ağız. (s_L_kayit.py)
L04      Çayır: çobanlar uyukluyor; o yürüye yürüye önlerine gelir, durur, sırtını döner, bileklerini kendisi uzatır. Altın Odysseus; lacivert mine dökülür, atın içinde aynı adam. (s_L_cayir.py)
L05-L06  O resmin önünde. Yılanlar arkasından tanrıçanın kalkanına gider; on çentik, altın donanma, mızraklı altın Akhilleus sura çarpıp dökülür. Ağlar; Truvalılar duvarı kendileri yıkar; atın gözü. (s_L_sur.py)"""
import kukla_ince
from motor import *
from zaman import A, Z
T0, T1 = Z['SAHNE']['L'], Z['SAHNE']['M']
tIS = A('L01@üç'); tSI = A('L02@Sinon')                 # ses bu ikisini adıyla okur
import s_L_ad as AD, s_L_hafiza as HF, s_L_kayit as KY, s_L_cayir as CY, s_L_sur as SR
_bol = [None]
def bolum(b):                                          # bölüm değişince önceki bölümün parçaları bellekten atılır
    if _bol[0] not in (None, b):
        import gc, sys, masal as MS
        for ad, m in list(sys.modules.items()):          # parça, yüz, masal ve komşu sahne önbellekleri
            if ad.startswith(('s_E', 's_B', 's_L', 's_H', 's_I', 'masal', 'kass', 'ic2', 'portre', 'tugla', 'yilan', 'at')) or ad == 'motor':
                for n, f in list(vars(m).items()):
                    if callable(getattr(f, 'cache_clear', None)) and n not in ('levha', 'font', '_keskin'): f.cache_clear()
        MS._Z.clear(); gc.collect()
    _bol[0] = b
def kare(t, don=None):
    i = int(t*30)
    if t < AD.tKOP: bolum(0); (F, E), k = AD.levha_kare(t); F = parla(F, .84, 16, .34); return bitir(yolbul(F, AD.kam_lev, t, 30, .5), i)
    if t < KY.tBAS: bolum(0 if t < AD.tKOP+.5 else 1); return bitir(HF.kare(t), i)
    if t < KY.tSON: bolum(2 if t < KY.tK2-.2 else 7); return bitir(KY.kare(t), i)
    if t < SR.tBAS: bolum(3 if t < CY.tKUZ+1.6 else 4); return bitir(CY.kare(t), i)
    bolum(5 if t < SR.tTIK-.1 else 8 if t < SR.tGOZ else 6); return bitir(SR.kare(t), i)
