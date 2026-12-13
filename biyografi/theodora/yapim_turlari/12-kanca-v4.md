# Yapım turu 12: kanca v4 (Neon v3 okuması)

Tarih: 13 Aralık 2026. Neon v3'ü okudu, merkez karede doğruladı. Neon'a göre tutanlar:
- üç oturan kız;
- bulanığın kalkması;
- `söz` ve `sahne` zamanlaması;
- okre ışıklar;
- dikilitaş ("artık minare değil dikilitaş");
- kavisli tribün;
- OTUZ YIL ÖNCE damgası.

## Bulgular ve yapılanlar
1. **Kritik: yana bacaklı oturuş küçük boyda diz çökme ya da teşehhüd okunuyordu.**
   - Yeni poz `dizKalkik` (eklenti.js): bacaklar öne, biri yerde uzanır, öteki dizden kalkık; el dizde; ayak ucu yukarı ve öne (taban izleyiciye dönük değil).
   - Theodora artık böyle oturuyor (P009, P010, film B'de P011, P016, P019a).
   - `yanBacak` kullanılmıyor, kitaplıkta duruyor.
   - Dizleri karnında oturan kız inceldi: sırt kavsi daraldı, baş büyüdü (çocuk oranı).
2. **19 sn `ölecek` gölgesi kalktı:** çatlak okunuyordu. `ölecek`te kamera kümeye doğru iter (5,4 sn'de z 1,18).
3. **Yatmadan sonra iz:** P007b'de yatma `ölenlere`+0,5 sn'de bitiyor, iz kesmeye kadar 1,09 sn boş görünüyor (ölçüt ≥ 0,8).
   - Yatma eğrisi `E.in2` → `E.io2`: görünür başlangıç +0,25 → +0,18 sn.
4. **OTUZ YIL ÖNCE:** damga sayfa çevrilirken geliyor (plan başı +0,12 sn); kuşbakışından yakına itme ~0,3 sn gecikti. Kesme anı gerçek zamanda sabit, plan süresi 1,76 sn.
5. **P003 `söz` sonrası:** kamera kadına doğru yavaş itmeyi sürdürüyor (z 1,32 → 1,46).
6. **İz kenarı (merkez):** `HIPO.tabanIz` 30 köşeli, sivri ve düzensiz; yırtık kâğıt. Bulut ya da su birikintisi okunmasın diye. Bütün izler değişti.

## Ölçüm (v4)
- **Senkron:** ±0,2 sn içinde 6/12.
- **Tasarımdan gelen sapmalar:**
  - P007a `ölecek` +0,29: eylem artık kamera itişi.
  - P009 `önce` +0,32: merkezin istediği gecikme.
  - P003 `karısı` görünmedi: süren itme taban eşiğini yükseltiyor.
- **Ölçüm yanılgısı:** P005, P006, P009 `otuz` erken çıkıyor (kesme ya da itme); v3'te de böyleydi.
- **Görünmedi:** P003 `bir`, P007a `hipodrom` ve `binlerce`, P008 `gemiye`, P010 `kız`. Küçük ve yavaş eylemler.
- **Donma ve eylemsizlik:** donma yok, eylemsiz en uzun aralık 2,08 sn.

## Eleştiri
- **Benim gördüğüm:**
  - P009'da yakına itme plan sonuna sıkıştı (son 0,2 sn). Kesme gecikmesi ancak plan uzatılarak verilebilir: kesmeyi kaydırmak P010'u kısaltır. Merkezin seçimi: damga erken geldi, itme kısa kaldı.
  - P010'da dizi kalkık kızın eli ve dizi orta planda net, ama ayak ucu küçük.
- **Neon'un gördüğü:** yukarıdaki 6 madde.
- **İkimizin kaçırdığı (şüphe):** P007a'da artık `ölecek`te görünür bir olay yok, yalnız itme var. Söz "ölecek" diyor, görüntü bekliyor. Bu bir sonraki okumada "boşta" bulunabilir.

## Neon v4 okuması → v5 (13 Aralık)
- **Tutanlar:** beş değişikliğin beşi de tuttu. Neon: "namaz oturuşu çağrışımı tamamen kaybolmuş". Simge, donuk an ve ikinci renkte yeni bulgu yok.
- **İki yeni bulgu (merkez karede doğruladı):**
  1. **Süreklilik:** P007a'da yalnız üst sıra ve ortadaki küme vardı; P007b'de alt sırada yeni kümeler beliriyordu. P007a artık bütün kümeleri çiziyor, alt sıra genişte de dolu.
  2. **Spinadaki oval havuz** izle aynı açık tondaydı. Havuz koyu su tonu oldu (.40/.32), iz krem kaldı. Kare: `kareler/12/v5.jpg`.
- **Durma ölçütü (merkez):** v5 ve v6 temiz geçerse kanca kapanır.

## Neon v5 okuması → v6 (13 Aralık)
- **Tutan:** havuz. Neon: "delik değil, spina üstünde mimari bir oyuk gibi doğal". Simge, renk, donuk an ve söz–görüntüde yeni bulgu yok.
- **İki süreklilik bulgusu (merkez doğruladı):**
  1. **Kümeler P007a → P007b arasında zıplıyordu.**
     - Neden: P007a kümeleri `R.kat(4, .62)` paralaksıyla, kumu ise `.55` ile çiziyordu; P007b ikisini de 1 ile. Kamera değişince kümeler kum üstünde kayıyordu.
     - Çözüm: P007a da `p1: true` ve kümeler `p 1`. Tek dünya koordinatı.
     - Üst sıranın gri tonu sabit .55'lik ikinci duman perdesinden geliyordu; artık plan başından 1–4 sn içinde çekiliyor, kesmede ton sıçraması yok.
     - Kareler: `kareler/12/v6_sureklilik.jpg`, 20,9 ve 21,3 sn aynı kümeler.
  2. **P009 kuşbakışında tribün boştu.** Kaynağa göre kızlar halkın önüne çıkarılıyor; artık seyrek (ek sıra yok) ve soluk (.30) ama görünür kalabalık var. Kare: `kareler/12/v6_tribun.jpg`.
- **Durma sayacı (merkez):** sıfırlandı; v6 ve v7 temiz geçmeli.
