# Yapım turu 01: karar noktaları 3, 19, 20 (ön sınama)

Tarih: 12 Aralık 2026. Sessiz, kredisiz. Sayfa: `test/karar/kolaj.html` (12 sınama planı, 60 sn; sahne `test/karar/sahne.js`). Eklenti: `lib/eklenti.js` (HIPO, KAGIT, SAYFA). Ortak kitaplık `gorsel/lib/` değişmedi.
Kareler: `yapim_turlari/kareler/01/` (`karar_480.jpg` 480 px'te 12 an; `asil_yedek.jpg` asıl/yedek yan yana; `kaldirma_ve_p115_480.jpg`; `P019b.jpg`; `P015_480.jpg`).
Üç tur render → bak → düzelt yapıldı (k1–k6, karalama klasöründe).

## Hüküm
| Sınama | Sonuç | Uygulanan |
|---|---|---|
| **3 Hipodrom setleri** | **Geçti** (yedek yok). | TEPE yüksek eğik bakış: U pist, spina, dikilitaş (sivri uç, tepede kütle yok), kathisma, tribünde baş dokusu. 480'de Hipodrom okunuyor. |
| **19 Sayfa dili** | P019b **geçti**; **P125 yedeğe geçti**. | P125: gölge kâğıdı yerine kandil söner, figür karanlığa gömülür; `yerine`de kandil yeniden yanar (C5 #8; çapalar aynı). |
| **20 Kaldırma, iz, boşluk** | Kaldırma **geçti**. İz ve P115 boşluğu **yedeğe geçti**, yedek genişletildi. | İz figürün biçiminde değil, **figürün kuma değdiği tabanın biçiminde**. P115'te figür biçimli boşluk yok, yalnız kum dokusu. |

## Sınama 3: ayrıntı
- **Tribün:**
  - İlk turda dolu tribün kara bir şerit okunuyordu: baş ve gövde birleşip U biçimli siyah bant.
  - Düzeltme: yalnız baş ve omuz, sıralar arasında boşluk, koyu kahve ton. 480'de kalabalık dokusu okunuyor.
  - Film şeridi yok: parapet dolu taş.
- **Soluk tribün (P009, P010, P019b):** tek tonlu, `R.sis`, kıpırtısız. Üç küçük figür tek odak kalıyor; boş tribün okunmuyor.
- **İki araba (P014):** baştaki 34 px boyda 480'de nokta kalıyordu. 58 px'e çıktı; at ve araba ayrılıyor.
- **Şehir çatıları (P014):**
  - Eşit kırma çatı dizisi testere dişi fabrika çatısı okunuyordu (dönem hatası).
  - Düzeltme: kırma ve düz çatılar karışık, aralıklar eşit değil.
- **Tepeden kaldırma:**
  - İlk biçimde kalkan küme 1100 px yükselip üst tribünün üstünden geçiyordu: "yükselen ruh" okunur.
  - Düzeltme: kâğıt 380 px kalkar, büyür ve kameraya yaklaşırken söner (`solar`).
- **Sınanmadı:** sayaç çentikleri (P053), P007a'daki sıra ekleme (`binlerce`).
  - Sıra ekleme yalnız kodda var (`ekSira`); kare ölçeğinde fark küçük. Animatikte bakılacak.

## Sınama 19: ayrıntı
- **P019b:**
  - Kum sahnesine belge zemini siniyor; geri çekilmede koyu, lekeli, ip dikişli kodeks kenarı ve dışında masa görünüyor.
  - Kalem ucu sağ üstte satır çekiyor. "Sayfaya yapıştırılmış kesik" okunuyor.
- **Belge malzemesi bulgusu (merkeze; `gorsel/VARLIKLAR.md`):** `yazi_ornegi.jpg`'nin özgün sayfasında iki şey var:
  - çizilmiş bir **el** (tüy kalem tutan; "el yok" kuralı);
  - **okunur Almanca satır** ("Lust und Lieb…"; belge zemini okunmaz olmalı).
  - Theodora'da yalnız alt-sol kıvrım bölgesi kırpılarak kullanılıyor (`YAZI_KIRP`).
  - Tam sayfa kullanan eski karelere de bakılmalı (Tur 9 belge karesi).
- **P125:**
  - Gölge kâğıdı başın üstünde opak koyu bir tabela gibi duruyor. Altında başsız beden okunuyor; "söylenti" değil "sansür bandı".
  - Yedek (kandil söner): oda kararır, figür kenar ışığını yitirir, kesik ya da başsız beden yok.
  - **Liste değişikliği (`cekim.md` P125):**
    - `kaybolmuş`ta kandil söner, figür karanlığa gömülür;
    - `yerine`de kandil yeniden yanar.
    - `başı`ndaki alev yatması aynı kalır. Eylem sayısı ve çapalar aynı.

## Sınama 20: ayrıntı
- **Kaldırma:** koyu kâğıt büyür, gölgesi açılır ve bulanır, sonra çekilir. Patlama ya da düşen beden okunmuyor.
- **İz (asıl, figür biçimli):**
  - P012'de (yandan, tam boy) ayakta açık bir insan biçimi kalıyor: **hayalet**.
  - Kenarı yumuşatınca da (bir ton açık, bulanık) okuma değişmedi.
  - P007b'de (ayrıntı, büyütülmüş) açık figür kümesi aynı biçimde hayalet okunuyor.
  - Sorun ölçek değil, ayakta insan biçimi.
- **Yedek (genişletilmiş; Sabit 4 "İz" tanımını değiştirir):** iz figürün kuma değdiği yerin biçimindedir.
  - Tepeden: kümedeki her figürün ayağının altında açık leke. Kümenin ayak izi dağılımı; 480'de "kumda açık lekeler".
  - Yandan: figür tabanı genişliğinde yatık, kenarı düzensiz açık leke. İnsan biçimi değil, yatan siluet değil.
  - "Burada biri vardı, gitti" okuması kaldırma hareketiyle birlikte geliyor. Durağan karede tek başına zayıf.
  - P007b'nin yedeği (yatık flama sopası) bu yüzden **gerekebilir**; kancanın animatiğinde ve kör okumasında bakılacak.
- **P115:**
  - Noktalı kenarlı figür biçimli boşluklar 480'de "hayalet ya da kayıp kişi taslağı" okunuyor. Yedek uygulanır: boşluk yok, kümenin aralarında yalnız kum dokusu.
  - Ayrıca bel üstü üç erkek figürde iki sorun var (Ön sınama 25'in konusu; ayrı turda bakılacak):
    - büyük yüzsüz baş "boş kütle" okunuyor;
    - iç kesik çizgiler göğüste çapraz (X) kuruyor.

## Listeye işlenecek değişiklikler (merkez onayı; `cekim.md` merkezin dalında)
1. Sabit 4 "İz": "figürün biçiminde" yerine "figürün kuma (zemine) değdiği tabanın biçiminde; tepeden kümenin ayak izi dağılımı, yandan taban genişliğinde yatık leke". Bu, P007a-b, P012, P018, P039, P104, P106-P108 ve P148'i etkiler.
2. P125: Ön sınama 19 yedeği (kandil).
3. P115: Ön sınama 20 yedeği (boşluk yok, kum dokusu).

## Yeni simgeler (merkez `kanal/HASSASIYET.md`'ye taşır)
- **Ayakta insan biçiminde açık leke (kaldırılan kâğıdın izi):** hayalet okunur. Kenar yumuşatma ve düşük kontrast okumayı değiştirmiyor; iz tabanın biçiminde olur.
- **Tepeden kaldırılan kâğıt sahnenin üstünden uzun yol alırsa** "yükselen ruh" okunur. Kâğıt kısa kalkar ve kameraya yaklaşırken söner.
- **Eşit kırma çatı dizisi (testere dişi):** fabrika çatısı okunur (532'de dönem hatası).
- **Başın üstünde opak koyu dikdörtgen (gölge kâğıdı):** sansür bandı ya da başsız beden okunur.
- **Noktalı kenarlı figür taslağı:** kayıp kişi ya da hayalet okunur.

## Ölçüm
- Render 12 plan, plan başına 1 kare + eylem anları (`gorsel/tools/planlar.js`).
- Bu sınamada mp4 ve senkron ölçümü yok: sınama kareyle yapıldı. Senkron ölçümü animatikte.

## Merkezin hükmü (12 Aralık)
Sabit 4 değişikliği, P125 ve P115 yedekleri onaylandı; `cekim.md` Sabit 4 güncellendi. Not: üç oturan kadın siluetinin gövdesi çan ya da çuval gibi kapanıyor; oturuş pozuna Ön sınama 7'de tam boy ve 480'de ayrıca bakılacak (diz çıkıntısı ya da etek kıvrımı; secde ya da diz çökme okunmasın).
