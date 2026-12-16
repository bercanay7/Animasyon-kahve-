# Üslup örnekleri: Neon + Carbon sökümü (14 Aralık 2026)

Kullanıcının Pinterest'ten iki ekran kaydı (videolar depoda yok; bir kare `ornekler.png`). Neon ve Carbon aynı istemle ayrı ayrı izledi (`ref*_Neon.md`, `ref*_Carbon.md`). Not: ref2 kaydının sesi arka planda çalan bizim Ran videomuz; ses yorumları geçersiz.

- **ref1:** masal resimli, kontursuz guaj dokulu renkli animasyon (kule, iple asılı ay, Viking gemisi, kovalamaca).
- **ref2:** süslü siyah-beyaz tiyatro çerçevesi (proscenium) içinde 19. yy arşiv fotoğrafı kolajı (Paris ampulleri, 1893 tramvayı, Le Bon Marché).

## İkisinin ortak gördüğü (merkez karede baktı; saniye altı hiçbirinde ölçülemedi, 1 kare/sn)
1. **3–4 katmanlı paralaks**, her planda yavaş pan ya da itme; donuk plan yok.
2. **Kameranın önünden geçen bulanık koyu ön plan** (dalga, yaya, ağaç) hem derinlik hem geçiş: *ön plan silme geçişi*.
3. **Şekilli kâğıt kesimi geçiş** (şimşek/testere dişli maske) düz kesme yerine.
4. **Plan başına 3–5 tonluk palet + tek ışık vurgusu** (ay, şimşek, ampul, sokak lambası konisi; radyal hale).
5. **Sahne içi bilgi kartı:** tırtıklı kâğıt bilet üstünde yıl/yer, soldan sağa yazılarak açılır; köşe yazısı yok.
6. **Sabit, konuya özel süsleme çerçevesi** (ref2) ve **tiyatro/diorama sahnelemesi**: iple sarkan ay (ref1).
7. **Kalabalık tek tek değil küme siluet** olarak hareket eder.

## Pahalı ya da bize uymayan
- Karikatür karakter oyunculuğu ve yüz mimikleri (ref1): siluet dilimize ve ciddi tonumuza uymaz.
- Fotoğrafik arşiv dekupajı kürasyonu (ref2): her plan için kamu malı görsel bulup kesmek; Theodora'nın gravür/kolaj yolu daha ucuz.

## Merkezin tartısı
- Bizde zaten olan: katmanlı kâğıt, koyu siluet, tek vurgu, yıl damgası (Theodora arşiv kolajı; `biyografi/gorsel/KARAR.md`).
- **Yeni ve ucuz (motorla kurulur):** ön plan silme geçişi (2), şekilli kâğıt geçiş (3), ışık konisi + hale ile tek vurgu (4, K4 tahminiyle aynı yön), sahne içi tırtıklı yıl kartı (5), iple asılı ay/güneş dioraması (6).
- **Uygunluk:** ref1'in sahnelemesi mitolojiye (seri-2 Odysseia: gemi, fırtına, dalga geçişi, asılı ay); ref2'nin çerçeve + kolajı tarih ve biyografiye.
- Sıradaki: 10–15 sn kredisiz deneme (önce Odysseia fırtına → ada, dalga silme geçişiyle), Neon yan yana karşılaştırma.

## Odysseia üslup denemesi: A (yalnız vazo) / B (vazo + katman) (14 Aralık; seri-2-plan, `seri-2/motor/deneme/`)
Neon ve Carbon yan yana, 2 kat yavaş izledi (`odysseia_deneme_*.md`); kareler `odysseia_a_b.png`. İkisi aynı sonuca vardı, merkez karede doğruladı:
- **Kimlik:** B "vazo yüzeyi" değil, After Effects tarzı 2.5B masal animasyonu okunuyor. En büyük neden **ön plandaki bulanık dalga ve kayalar** (vazoda lens bulanıklığı yok); ikincisi yumuşak dijital hale/bloom.
- **Geçiş:** dev dalga iç çizgisi olmadığı için 7,5 sn'de dalga değil düz siyah perde okunuyor; mekân değişimini A'nın yumuşak kararması daha temiz anlatıyor.
- **Okunurluk:** B'de koyu bulanık ön plan geminin küreklerini yutuyor (6,5–7,0 sn).
- **Simge:** kumsaldaki tek siyah kürek küçük boyda mızrak/silah okunuyor (A ve B); ostrakon kartı ok tabelası/fiyat etiketi okunuyor.
- **Tek öneri (ikisi de):** paralaksı koru ama bulanıklığı kaldır; ön plan katmanları ve geçiş dalgası keskin konturlu, iç kıvrımlı vazo motifleri olsun. Hale yerine düz disk ya da çizgisel ışın; ostrakon düzensiz kırık kenarlı, yazı zemine boyanmış (dipinto) gibi; kürek kırık gemi parçalarıyla birlikte ya da elde.

## C sürümü ve referanslarla kod önerisi (14 Aralık)
- **C (A ile yan yana, `odysseia_c_*.md`):** üç siyah enkaz şeridi küçük boyda ≡ simgesi ve odaktan koyu; kürek ters yönde tüfek okunuyor; ışınlı güneş masal kitabı / hale; gökte asılı ostrakon etiket/zeplin; geçiş dalgası hâlâ siyah perde. Ortak kural (Carbon, merkez onayı): bütün siyah kütlelere açık kil kazıma + ince açık ayırıcı kontur; yazıt zemine/frize dipinto.
- **Kod önerisi (`vazo_kod_onerisi_*.md`; kullanıcının vazo referansları + motor kodu):** merkez kodda doğruladı: figür kazıması motorda VAR ama Odysseus'ta kapalı. `deneme/sahne.js` `LK_OD`: `rf: true, smooth: true, noInner: true, noCurls: true, noBand, noHemBand, noBelt`. `friezeFrame`, `palmettes` (style.js), `dipinto` (dipinto.js), `ship`/`waveBand` (env.js) hazır. Dikkat: `smooth` Epiktetos'ta manken/kukla okumasını önlemek için, `noCurls` karikatür saç riski için konmuştu; açılırken bu iki risk yeniden bakılır.

## E sürümü (friz + siyah figür + kazıma; 14 Aralık)
Neon ve Carbon, A ile yan yana (`odysseia_e_*.md`): **E belirgin biçimde daha inandırıcı vazo** (friz, siyah figür, kil kazıma, Yunanca ad yazıtı). Kalanlar (ikisinin ortak gördüğü):
- Figür ve gemi içindeki ince kazıma telefonda kayboluyor; Odysseus'un başı yuvarlak siyah kütle → kar maskesi / karikatür riski: profil burun ve sakal çıkıntısı, kazıma kalınlığı ölçekle.
- Geçiş dalgası hâlâ ~0,5 sn düz siyah perde (karenin %85–90'ı).
- "ODYSSEIA V/VI" kalkmalı (Latin, arayüz etiketi; bulutla çakışıyor); ΟΔΥΣΣΕΥΣ kalır, daha iri, figüre yapışık değil.
- Ada zemini: degrade, vinyet, bulanık güneş, yarı saydam bulut dijital duruyor → düz dokulu kil zemin.
- Kalas + kürek küçük boyda hâlâ tüfek/tava okunabiliyor. İnce zikzak şimşek vazo diline uymuyor.

## G sürümü: son tur (14 Aralık)
Neon ve Carbon (`odysseia_g_*.md`): **büyük ölçüde inandırıcı vazo**; haç, hale, darağacı, ceset yok; kürek kalkınca silah okuması kalktı. Kalanlar:
- **Baş (ikisi de):** telefonda sakallı profil değil Korint kaskı / maske okunuyor; Carbon "iri beyaz göz" diyor. HASSASIYET'teki seri motoru notu (koyu siluet + bembeyaz göz akı = karikatür birleşimi) burada da geçerli → göz küçük ve sıcak kil tonunda; yüzde alın/yanak kazıması yok, yalnız göz, kulak, sakal kenarı; sakal boyundan ayrık sivri uç; Odysseus'un ikonografik pilos başlığı kask okumasını bilinçli hâle getirir.
- **Geçiş:** dalga okunuyor ama içi düzenli iki sıra sarmal → duvar kâğıdı. Sarmallar düzensiz boyda ve dalganın akışı boyunca; tepede tek büyük sarmal.
- **Fırtına zemini** hâlâ yumuşak degrade; **bulut** pofuduk vektör. Düz kil zemin; bulut ya kalkar ya sarmal friz şeridi olur.
- **Çift uçlu şimşek** küçük boyda mızrak/ok okunabiliyor (Zeus şimşeği zaten silah; düşük risk); kırık zikzak gövde + çatallı uç.
- **Bölüm için eksik (ikisi de):** ölçek çeşitliliği (yakın plan) ve eklemli beden oyunculuğu → K0 motor işi.
**Merkezin kararı:** üslup kararlaştı (friz + siyah figür + kazıma + düz kil zemin + Yunanca ad yazıtı + sarmallı dalga geçişi). Yukarıdaki düzeltmeler bölüm üretiminde; baş düzeltmesi bölümden önce zorunlu (hassasiyet).
