# Theodora: geriye bakış (13 Aralık 2026; yapım sohbeti)

Biyografi serisinin 1. bölümü. Yazım ana sohbette yapıldı (dal `biyografi-theodora-yazim`, `merkez_talimati.md`). Yapım bu sohbette, merkezin yönetiminde yürüdü.
- Kapılar: Neon okumaları, Fable son okuması ve Carbon teslim taraması.
- Son durum:
  - film 644,0 sn;
  - görüntü kilidi 084ad78a + c1185135;
  - ses kilidi ca3a64cf (−14,0 LUFS, −1,5 dBTP);
  - 172 öbek SRT;
  - kapak A "SÖZ ONDA" ve B v5 "SARAY / KALDI" kilitli.
- Yayın: 5 Ocak 2027, 18:00.

## Ne işe yaradı
- **Yazımı ve yapımı ayırmak.** `merkez_talimati.md` tek başına okunup işe başlanabilecek biçimde yazılmıştı. Çelişkide hangi kaynağın üstün olduğu belliydi (kullanıcı > KARAR.md > çekim listesi > talimat). Yapımda yazıma geri dönülmesi gereken bir soru çıkmadı.
- **Ortak kitaplık ve bölüm başına sahne dosyaları.** Motor `biyografi/gorsel/lib/` altındaydı; sahneler `test/film/sahne_b.js` … `sahne_k.js` dosyalarına ayrıldı.
  - Alt ajanlar sahne dosyalarını paralel yazdı, ortak dosyalara yalnız ana oturum dokundu.
  - Bu bölüm yeni motor yazmadı.
- **Kısmi render ile doğrulama.** `film.html?bas=&son=` ve `senkron.js` ile her mikro düzeltme yalnız ilgili aralıkta render edilip tam boy karede bakıldı (P143, P039, gemiler).
- **Ses yalnız numpy ile, belirlenimci.** Müzik, efekt ve miks betiklerle üretildi (`ses/`); her çıktının sha256'sı `ses/RAPOR.md`'de.
  - Ayar tek dosyada (`miks_ayar.json`); merkezin "NİKA +3 dB" isteği tek sayı oldu (`ONE_NIKA_DB` 12 → 15).
  - Dış varlık ve kredi yok.
- **Bitiş beklemesi.** Son soru 631,63'te bitiyor, film 644,0'da (`ortak.js` `DUR`; `vo.wav` 6,85 sn sessizlikle uzatıldı). Bitiş ekranı 10:31,6–10:44,0'a anlatımı kesmeden oturdu.

## Neyi geç fark ettik
- **Aynı nesnenin dört çizimi.** Gemi önce dört ayrı yerde doğdu: `L_gemi` (I), `J_gemi` (I), K ve C sahneleri.
  - Görüntü kilidinden önce tek `G_gemi`de birleştirildi (`sahne_g.js`; `yelken` 0..1, `serenDy`). Eski sürümler `yapim_turlari/eski_gemi/` altında.
  - Birleşince P147 ve P150b'de serenler paralel çizgi ya da çarpı okundu; `serenDy` ve yer değişimiyle düzeldi.
  - Ders: filmde birden çok bölümde geçen nesne ilk gün tek işlev olur ve ortak kitaplığa gider.
- **Yabancı adın büyük harfi.** `etiket` yazıyı `trBuyuk`tan geçiriyor; `YABANCI_AD` listesindeki adlar noktasız I alıyor.
  - Kaynakta 'HYPATİOS!' diye yazmak da sonucu değiştirmedi. Yazılan değil, listedeki ad belirliyor.
  - Merkez kararı: ekranda HYPATIOS!, anlatımda "Hipatyos".
- **Ad okunuşları seslendirme sonrası tek tek dinlenmedi.** 6:30'da "Hipatios'a" öteki dört okunuştan farklı duyuluyor. Kaynak çekimde, kesme ya da yama değil.
  - Kilitten sonra düzeltmek kredi ister; bırakıldı.
  - Ders: seslendirme gelince her özel adın bütün geçişleri yan yana dinlenir. Yama gerekiyorsa kredi onayı o turda tek seferde alınır.
- **Kapak B'nin vaadi geç karşılanıyor.** "SARAY" 0:05,3'te karşılanıyor (`sarayda`), ama bedelin yeri "Hipodrom" 0:17,7'de. 48. saatte B kolunun ilk 20 sn'si bu gözle okunur.

## Kapak: filmin dilinden çıkmak
- **v1:** iki kapak aynı fikrin iki yazılışıydı (Neon). İki ayrı vaate ayrıldı: A iktidar ve karar, B bedel.
- **v4:** B'deki izler okunsun diye açık dolgu ve koyu konturla çizildi. Sonuç tebeşirle çizilmiş olay yeri konturu oldu. Kullanılan siluet de 1920 kitinin pantolonlu figürüydü; 532 için yanlış dönem.
- **v5 (merkezin (b) kararı):** izler filmin kendi iz dili oldu: `H_cukur` gibi kontursuz koyu çöküntü, kumun tonunun .82'si. Siluet yarık etekli 532 tuniği, iki ayak ucu görünür. Neon: "kumdaki beden izi", engelleyici yok.
- **Ders:** kapak filmin görsel sözlüğünden çizilir. Kapak için yeni bir iz ya da ölüm dili icat etmek yeni çağrışım üretir; kit varlıklarının dönemi de ayrıca bakılır. Bedeli var: 120 px'te izler yalnız yatay koyu leke.
- **Türkçe çengeller ve satır aralığı.** Bebas'ta "HAZIR" kapağında Ç/Ş çengeli .86 satır aralığında alt satıra değdi; .98'e çıkıldı (`kapak.js`).

## Neon, Fable ve Carbon döngüsü ne kazandırdı
- **Neon** (kanca, animatik, tam film ve kapak okumaları): yapısal bulgular getirdi.
  - Kanca yedinci sürüme kadar yeniden kuruldu (`yapim_turlari/02`, `05`, `11`, `12`, `14`, `15`).
  - Kapakta iki vaat ayrıldı, B üç turda temizlendi.
  - Her bulgu karede doğrulandı; çoğu doğru çıktı.
- **Fable** (G–H ve tam film son okuması; `yapim_turlari/fable_gh/`, `fable_film/`): görüntü kilidinden önceki son tur. Kilitten önceki son iki mikro düzeltme (P039 krem çubuk, P143 yazı çakışması) karede doğrulanıp yapıldı.
- **Carbon teslim taraması:** dört bulgu verdi, dördü de engelleyici değildi (`yapim_turlari/teslim_carbon.md`).
  - P125 "başsız gövde" iddiası dördüncü kez geldi, 5 fps karede yine yanlıştı. Okuyucu 1 kare/sn örnekliyor; geçiş anındaki karışmayı başsızlık sanıyor.
  - Alt bant iddiası y ölçümüyle yanlış çıktı (836 ve ≈850; sınır 880).
  - Ders: saniyede bir kare okuyan okuyucunun hareket ve konum bulgusu 5 fps'te ve ölçümle doğrulanır. Yanlış çıkan bulgunun cevabı kayda yazılır; böylece sonraki tur aynı iddiayı yeniden açmaz.
- **Kazanç:** engelleyici bir şey teslime sızmadı. Bedeli tur sayısı ve dördüncü kez gelen aynı yanlış iddia oldu.

## Biyografi serisinin 2. bölümü için motor ve hat notları
- **Doğrudan kullanılacaklar:**
  - `gorsel/lib/` (kolaj motoru, `cekim.js`, `core.js` `trBuyuk`/`YABANCI_AD`);
  - `gorsel/tools/` (`render.js`, `kare.js`, `planlar.js`, `senkron.js`, `olc.py`);
  - `theodora/ses/` betikleri (ton ve kip bölüme göre değişir);
  - `theodora/kapak/kapak_bas.js` hattı.
- **Taşınması önerilenler:**
  - `G_gemi` ve `H_cukur` ortak kitaplığa;
  - `test/film/ortak.js`'deki `pf()` ve `DUR` uzatması kalıp olarak.
- **`senkron.js` düzeltmesi:** kısmi aralıkta kamera indeksi kayıyordu. Şimdi `SHOTS.findIndex(s => s.id === id)` ve `bas` eklemesi var. Ortak araçta düzeltildi; 2. bölüm bundan yararlanır.
- **Ölüm ve iz dili:** varsayılan yatma. Devrilme yalnız merkezin istisnasıyla (P108, P039). İz `H_cukur` diliyle; konturlu ya da açık dolgulu iz kullanılmaz.
- **Yeni bölüm `YABANCI_AD` listesini kendi adlarıyla genişletir.** Kapak yazısı da aynı listeden geçer (kapakta ad yoktu).
- **Ajanlar ve kullanım limiti:** sahne ajanları iki kez 5 saatlik limite takıldı ve `SendMessage` ile kaldıkları yerden sürdü. Uzun sahne işi limit sıfırlanmadan önce bitecek parçalara bölünür.

## Birden çok videoda doğrulananlar (merkezin `kanal/DERSLER.md` kararı için)
1. **Yabancı ad büyük harfte noktasız I** (`trBuyuk` + `YABANCI_AD`): merkezin 12 Aralık kuralını doğuran AURELİUS hatası ve Theodora'da HYPATIOS. Yazım listeden yönetilir, kaynaktaki harften değil.
2. **Düzeltme yeni okuma üretir:** Lale'de düzeltilen plan yeni simge üretti. Theodora'da kapak B'nin izleri okunsun diye yapılan düzeltme (v4) olay yeri konturu oldu. Var olan kural ("düzeltilen her plan tam boy karede yeniden bakılır") kapaklar için de geçerli.
3. **Dış okuyucunun bulgusu iddiadır:** Dorian, Mary Stuart ve Lale'de Fable doğru bulgu getirmişti. Theodora'da Carbon'un dört bulgusunun dördü karede ve ölçümde düştü. Yeni olan ayrım: 1 fps okuyucunun hareket bulgusu kare hızı yükseltilerek sınanır.

Tek videoluk (taşınmadan önce ikinci bir videoda görülmeli): gemi birleştirme dersi, kapak dilini filmden çekme, Türkçe çengel satır aralığı, ad okunuşlarını seslendirme sonrası tarama.

## Yeniden kurgu (16 Aralık): dersler
Kanca 0:26'da bittikten sonra 2,5 dk geri sarma vardı; isyan öne alındı, geri dönüş konseyde 53 sn'ye indi (`YENIDEN_KURGU.md`, `yapim_turlari/19`–`24`). Film 10:44 → 9:10.
- **Zaman eşlemesiyle yeniden kurgu, plan kodu değişmeden.**
  - Kilitli filmin verisi dondu (`zaman/eski/`). Yeni sıradaki her an, eski filmin karşılık gelen anına eşlendi (`tools/yeniden_diz.py` → `zaman/yeni.js`, `test/film/yeniden.js`).
  - Konuşma hız 1 eşlendiği için sözcüğe bağlı eylemler yerinde kaldı; yalnız boşluklar gerildi.
  - Yeni cümlelere ve araya sokulan kısa planlara (etiketli Jüstinyen, Prokopios'un kalemi) eski filmden pencere verildi.
  - Kesmede geçiş yeni sıradaki önceki kareden yapılıyor. Boşlukta erken başlayan eski geçiş bastırılıyor, yazı katmanı da aynı kurala uyuyor.
  - `?eski=1` eski teslimi aynen veriyor. Bir sonraki "kurguyu değiştir" isteğinde ilk araç bu.
- **Ses de aynı eşlemeyle taşındı, yeniden bestelenmedi** (`ses/yeniden_ses.py`).
  - Kilitli izler eski zamanla bit bit yeniden üretildi.
  - Müzik sıçrayan eklemde 0,45 sn çapraz geçişle birleşti. Kısa araya girişlerde müzik sıçramıyor; yeni cümlede tek parça sürüyor.
  - Efekt görüntüyle birebir taşındı.
  - Ses ve görüntü senkronu kendiliğinden korundu; miks hedefleri aynı çıktı (−14 LUFS, −1,5 dBTP).
- **Etiket, ad geçen planın üstüne konmaz.** E12'de Jüstinyen yoktu, üç görevli vardı; etiket yanlış kişiyi adlandırırdı. Çözüm adın sahibini gösteren kısa bir araya giriş oldu.
  - Ama 1–1,5 sn'lik araya giriş "flaş" okundu (Neon). Etiketli araya giriş ≥ 2,5 sn ve bir cümleye bağlı olmalı; değilse etiket kişinin zaten göründüğü plana konur.
- **Damgalar yan yana konunca hesap yaptırır.** "27 Aralık 537" ve "BUGÜN" damgalarından sonra "on altı yıl daha" 537 + 16 okunuyordu; "532 – 548" damgası eklendi. Yeni sırada her yıl ifadesinin hangi damgadan sonra duyulduğu kontrol edilir.
- **Neon parça parça izledi** (üç parça). Bulgular yine karede doğrulandı. Reddedilenler:
  - HYPATIOS yazımı (doğru);
  - Mavi/Yeşil rengi (karar);
  - darağacı (hikâye);
  - "ses patlaması" (düzey olağan).
- **Carbon'un ses dilimleme izi:** "anlatıcı sesinde bozulma" bulguları dosyada tam 30 sn'nin katlarına düşüyordu. Parça 13 sn kaydırılınca da 30 sn katlarına düştü. Bu, Carbon'un dilimleme izi; filmde yok. Kural: Carbon'un ses bulgusu 30 sn katındaysa kaydırarak sınanır.
- **Eğilen memur sırası** (P116; Carbon, doğrulandı).
  - Düzgün sıra artık tek başına engel değil (16 Aralık esnetmesi). Ama "cübbeli sıra + belden eğilen biri" engel.
  - Eğilme D_kisi'nin `yas` (yaşlı duruşu) değerinden geliyordu. Sıra içindeki figürlerde `yas` ≤ ~0,5; aralık ve derinlik düzensiz.
  - Yaşlı duruşu tek figürde masum, sırada simge olabilir.
- Teslim denetimine yeni madde girdi: `konusmasiz_ses` (Epiktetos dersi). Theodora'nın miksinde loudnorm yok (doğrusal kazanç + sınırlayıcı); kuyruk anlatımın 11,4 dB altında, geçti.
