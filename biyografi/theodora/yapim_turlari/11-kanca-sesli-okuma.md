# Yapım turu 11: sesli kancanın Neon okuması ve düzeltmeler

Tarih: 13 Aralık 2026. Neon, sesli kancayı (v2, 31,9 sn) 1 kare/sn okudu; merkez kararlarını verdi.
- **En güçlü an (Neon):** 11–16 sn: perde, mor ve damga.
- Düzeltmeler bu turda; tam liste `cekim.md` "Yapımdan gelen değişiklikler"de.

## Bulgular ve yapılanlar
1. **Söz–görüntü çelişkisi (kritik, 27–31 sn).** Anlatım "oturuyor… oturtulmuşlar" derken ortanca kız ayaktaydı.
   - P009 ve P010'da üç ayrı oturuş: taşta, dizler karnında (`dizKarin`), yana bacaklı (yeni `yanBacak`: gövde dik, bacaklar bir yana katlı, karşı el yere dayalı).
   - Theodora yana bacaklı olan; kurdele onda.
   - Baş, omuz ve diz kâğıt konturla ayrı; diz çökme ya da secde okunmasın diye.
   - P019a'da `Theodora`da ayağa kalkacak; tam film animatiğinde kurulacak.
2. **"Ben o gün ölenlere bakıyorum" boştaydı.**
   - **P007a:** `ölecek`teki bulanık kaldırma kalktı; yerine kümenin gölgesi kuma uzuyor.
   - **P007b:** kamera tek kümeye yaklaşıyor (z 1,3 → 1,9). `ölenlere`de küme kâğıdı tabanına yatıyor (net, saydamsız), yerinde tek parça açık taban izi kalıyor; yanındaki kümeler dolu.
   - İlk denemede iz üst üste elipslerden oluşuyordu ve tur 05'teki "olimpiyat halkası" okumasına dönüyordu; `HIPO.tabanIz` ile tek parçaya çevrildi.
   - Bulanık kum örtüsü kalktı.
   - `KAGIT.kaldir`'a `golgeBlur` seçeneği eklendi.
3. **Zamanlama:**
   - P005'in kesmesi `sahne` sözcüğüne alındı (0,25 sn önce; sayfada `KESME_SOZ`).
   - P003'te `söz`de Theodora yarım adım (150 px) öne çıkıyor, danışmanların başları ona dönüyor.
4. **Renk:**
   - Pencere ve su yansımaları `okre()` ile krem ton + zayıf ateş.
   - Ateş katmanı (`yanginY` dil ve kıvılcım) ~%35 kısıldı.
   - Ölçüm (p98 S·V, turuncu ton): P001 0,30 → 0,27; P002 0,26 → 0,23; P008 0,20 → 0,20.
   - Doygun alan, sıcak tonda S·V > 0,2 (`d_*`; aynı anda alınmış eski kare yok, karşılaştırma ölçülmedi):
     - P001 %11,8;
     - P002 %4,7;
     - P008 %1,3.
   - Kalan doruk alevin iç kısmında; pencereler ve su artık eşiğin altında.
5. **Dikilitaş:**
   - kalın taş gövde, gölgeli yüz;
   - küçük sivri piramidyon (Theodosius dikilitaşı gibi orta yol);
   - iki kademeli geniş kaide.
6. **Tribün:** basamak kenarı kalın (koyu gölge + açık kâğıt kenarı); sıralar kavis boyunca kırık parçalı.
7. **Damga:** P009'un sayfa çevrilmesinde sol üstte küçük "OTUZ YIL ÖNCE" (0,3–2,2 sn), 532 damgasıyla simetrik.
8. **Ret (merkez):** kadının sözünü kancada sezdirmek. Merak bilerek açık; cevap G'de.

## Ölçüm (v3, `gorsel/tools/olc.py`)
- **Render:** 31,85 sn, 372 ms/kare (tek işçi eşdeğeri).
- **Senkron:** ±0,2 sn içinde 8/13.
- **P007a `ölecek`:** önce +0,43 sn geç ölçüldü; gölge artık `E.out2` ile 0,9 sn'de uzuyor, ölçüm +0,09 sn.
- **"Erken" çıkanlar ölçüm yanılgısı:**
  - P005 `sahne` −0,27 ve P007b `ölenlere` −0,28: kesme artık sözcüğe 0,25–0,5 sn yakın, ölçüm kesmeyi eylem sanıyor.
  - P006 −0,40 ve P009 −0,48: kamera itişi ve plan girişi; v2'de de aynıydı.
- **"Görünmedi" çıkanlar:**
  - P003 `bir`, P007a `hipodrom`, P008 `gemiye`: küçük ve yavaş eylemler (v2'de de görünmemişti).
  - P007a `binlerce`: sıralar doluyor (bölgede iki kare arası ortalama fark 22, bütün karede 9,5), ama kamera hareketi taban eşiğini yükseltiyor.
  - P010 `kız`: çelenk ışığı küçük.
- **Donma ve eylemsizlik:** donma yok; eylemsiz en uzun aralık 2,08 sn.

## Kareler
`kareler/11/`: kontrol kareleri ve iz yakını.
