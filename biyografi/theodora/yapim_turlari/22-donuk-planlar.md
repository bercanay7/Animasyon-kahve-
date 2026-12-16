# Yapım turu 22: sarkan ve yavaş planlar (16 Aralık; alt ajan, kontrolü ana oturum yaptı)

Liste `test/donuk_kare.json`'dan alındı. Bilinçli üç duruşa (P086, P113, P142) dokunulmadı. Her düzeltme planın kendi eylemine bağlı ikinci bir hareket ya da kamera sürmesi; ışık ya da rüzgâr dolgusu kullanılmadı.

## Planlar
- **P084** (`sahne_g.js:255–256, 268`): `gemiler`den sonra penceredeki gemiler pruva yönüne yol alıyor. Kamera itmesi pencereye doğru sürüyor (z 1,04 → 1,15).
- **P085** (`sahne_g.js:281–289, 294`):
  - dalga izleri sildikten sonra geri çekiliyor;
  - karaya oturmuş gemi yalpalamayı sürdürüyor;
  - kamera sola kayıp hafifçe itiyor (z 1,04 → 1,10).
- **P123** (`sahne_j.js:216–227`):
  - gölgeler `insan` ile `iblisti` arasında büyümeyi sürdürüyor;
  - mumla birlikte ~0,27 Hz'te ağır salınıyorlar; salınım `iblisti`de sönüyor;
  - kamera 1,12'ye itiyor.
- **P130** (`sahne_k.js:131–139`):
  - dalganın çekilişi 3,3 sn'ye yayıldı;
  - kamera üç adımda ilerliyor: `manastıra` noktasında z 1,05, `kadınlar` noktasında 1,13, plan sonunda 1,05.
- **P138/P139** (`sahne_k.js:308`): geri çekilme plan sonuna kadar sürüyor (z 1,2 → 1,0). `taç`ta baş ve diadem kadrajın içinde.
- **P140** (`sahne_k.js:328`): ilk kareden hareket var; yanal kayma ve itme (x 840 → 1000, z 1,0 → 1,27).

## Ölçüm
- Ölçüm koşulları: rs 0,5, CRF 26; aynı ayarla kilitli sürüm (8fd01813) ve yeni sürüm karşılaştırıldı.
- `donuk_kare.py` artık altı planda 1,5 sn'yi aşan durgun aralık bulmuyor.
- Ayrıca sıçramaları süzerek en uzun eşik altı aralığa bakıldı:

| Plan | önce | sonra |
|---|---|---|
| P084 | 1,70 | 0,57 |
| P085 | 1,90 | 0 |
| P123 | 1,47 | 1,10 |
| P130 | 2,67 | 1,37 |
| P139 | 1,83 | 0,07 |
| P140 | 1,70 | 0,63 |

- CRF 26'nın anahtar kareleri tek başına durgun aralığı bölebiliyor. Bu yüzden asıl sınama teslim render'ında `donuk_kare.py` ile yapılacak.

## Kontrol (ana oturum)
- Tam boy karelerde simge taraması yapıldı (P084, P140 ve mozaik); yeni şekil yok.
- P140'ın açılışı Y1'deki kullanım düştüğü için yalnız K01'de; diadem ilk karede merkezin ~120 px sağında, plan ilerledikçe ortaya geliyor.

## Riskler
- P084: gemiler sola kaydıkça soldaki yelken sandığın kenarına yaklaşıyor ama değmiyor.
- P130 → P131 kesmesinde ölçek sıçraması %5.
