# Kiklop: Banana arka plan levhaları (15 Aralık 2026, merkezin isteği; kural `kanal/BANANA.md`)

**Kullanıcının kararı:** Banana arka plana derinlik katıyor, görsellerde olabildiğince kullanılacak. Arka plan levhaları ve doku Banana'dan; hareket eden figürler ve siluetler motorda.

Üretimi merkez abonelikle yapar. Sıra: Kiklop kapakları → Theodora levhaları → Kiklop levhaları.

## Üslupla uzlaşma: "derinlik" nasıl gelir
Kilitli üslup (`USLUP.md`): düz kil zemin; degrade, vinyet, hale ve bulanıklık yok; siyah figür + kazıma. Banana'nın getireceği derinlik **atmosfer perspektifi değil, üst üste binen düz katmanlar** olmalı:
- uzak, orta ve yakın katman, her biri tek düz kil tonunda;
- doku çömlek yüzeyinde (ince pürüz, fırça izi, hafif sır parlaklığı yok), ışık modellemesi yok;
- kayada ve ağaçta açık kil kazıma çizgileri.

Gerçekçiye kayan levha kullanılmaz (`BANANA.md` sınırı; YouTube'un yapay içerik beyanı da bunu gerektirir). Friz bantları levhaya konmaz, motor çizer (`friezeFrame`). Bu yüzden levhanın üst 46 ve alt 46 pikseli sade bırakılır.

**Her levhada yasak:**
- yazı ya da yazıya benzeyen leke;
- figür, hayvan, gemi (hepsi motorda);
- hale, ışın, ışık konisi;
- çapraz dal ya da kiriş (haç);
- simetrik açık kanat;
- yüze benzeyen kaya (pareidolia);
- film ya da müzikal dünyası taklidi (2026 *The Odyssey*, *EPIC*).

Denetimin esnemez kısmı `BANANA.md` 3. adım: tarih, simge (168×94 ve tam boy), telif.

## (1) Mekânlar ve (2) her levhanın taşıdığı
| # | Mekân | Kaynak | Levha taşır | Motorda kalır |
|---|---|---|---|---|
| L1 | **Kıyı (kanca ve kurban):** ıssız kumsal, düz ufuk | kanca (`BOLUM1_BRIEF_TASLAK.md`), kurban 9.551–555 | düz kum bandı; uzak dağ silueti (tek koyu kil ton) ve önünde orta tepe katmanı; kıyı çizgisinde ince dalga kazıması; kil dokulu gök | kıyıya çıkan adam, enkaz kalası, deniz bandı (`dzDeniz`), kurban sunağı ve dumanı |
| L2 | **Açık deniz, sisli gece varış** ("ay görünmüyordu") | 9.142–148 | koyu kil gök; ufukta iki ada silueti (uzak açık, yakın koyu); sis düz yatay şeritlerle, bulanıklık yok | gemi, dalgalar, kürekçiler |
| L3 | **Kiklopların ülkesi, mağara önü:** yüksek mağara, defneyle gölgeli, taş ağıl duvarı, uzun çam ve meşe | 9.181–186 | yamaç ve kaya katmanları, defne kümeleri ve çam-meşe silueti (kazımalı), ağıl duvarı taşları | Odysseus ve on iki adam, şarap tulumu |
| L4 | **Mağara içi:** peynir sepetleri, kuzu ve oğlak bölmeleri, süt kapları | 9.218–223 | iç duvar (kil, kazımalı kaya damarları), kaya kemeri, duvar dibinde sepet ve kap sırası (kil üstüne koyu siluet nesneler), bölme çitleri; ağız açıklığı açık kil | Kiklop, adamlar, koçlar, ocak ateşi, kapatan taş, zemin çizgisi |
| L5 | **Mağara ağzı, dıştan:** kapanmış taş, sabah | 9.240–243, 9.437–445 | kaya yüzü ve ağız çevresi, dışarıda sabah ışığı yalnız düz açık kil tonla | taş, çıkan koçlar ve altındaki adamlar, eşikte oturan kör dev |
| L6 | **Kaçış: kıyıdan açılan gemi, uzakta kayalık kıyı** | 9.480–542 | kayalık kıyı ve yamaç (L3'ün uzak hâli), düz ufuk, gök | gemi, haykıran Odysseus, kaya fırlatan dev, düşen kaya ve dalga |
| L7 | **Okuyucu: 1944, Kaliforniya, masa** (Adorno–Horkheimer) | ekskürs (1944/47) | dönem dışı oda: pencere, dışarıda palmiye silueti, kitap rafı (sırtlar yazısız), masa; vazo dilinde düz katmanlar | iki figür (siyah figür + kazıma; gerçek kişi, söz uydurulmaz), kâğıtlar, kurye |

**Levha sayısı ve öncelik:** 7 levha, kota penceresi ~8–10. Önce **L4** (bölümün çoğu mağarada geçiyor), sonra L1 (kanca ve kapanış), L5, L6, L3, L2, L7. Tek pencereye sığmazsa L2 ve L3 motorun düz katmanlarıyla kalır.

**Paralaks:** L4 ve L1'de iki katman (uzak ve orta ayrı görsel) istenirse bir pencerede +2 görsel gerekir. Önerim: önce tek katman. Derinliği motorun ön plan kaya ve kemer siluetleri versin.

**İstem eki (her levhada):** üslup referansı olarak motorun kendi karesi verilir (`motor/deneme/kareler/kiklop_4.jpg` mağara için, `sirenler_4.jpg` deniz için). İstemin özü: "flat layered black-figure vase panel background, matte terracotta clay texture, incised light lines, no figures, no text, no gradients, no lighting, no blur". Türkçe istem dosyası üretimde `seri-2/levha_istem/`'e yazılır, `araclar/ASSETS.md`'ye kaydı düşülür.

## (3) K0 sınama karesi
**Kare:** L4 mağara içi levhası + motorun Kiklop sahnesi (`motor/deneme/kiklop.html?levha=<L4 yolu>&t=1`). Sahnede eğik başlı dev Kiklop, küçük Odysseus, iki koç (biri altında adamla), ocak ateşi ve yarı kapalı taş var.
- Levha desteği motorda hazır: `dzLevha` ve `dzMagara({levha})`. Yer tutucu görselle sınandı; taş, zemin ve ocak levhanın üstüne çiziliyor, `applyTexture` en üstte.
- Yan yana iki kare: motor yalnız (`kiklop_4` düzeni) ve levhalı.

**Bakılacaklar:**
1. Siyah figür levha dokusu üstünde okunuyor mu: dev, koç ve koçun altındaki adam (rezerve kenar) 1920 ve 246 px'te.
2. Levha düz mü: geniş alanlarda parlaklık değişimi degrade ya da vinyet üretiyorsa reddedilir. Gözle ve 192×108 ölçümüyle bakılır.
3. Simge taraması 168×94 ve tam boy; duvar dibindeki sepet ve kap sırasında saf, kafatası ya da yüz okuması var mı.
4. Üslup birliği: kil dokusu motorun `applyTexture`'ıyla birleşiyor mu, büyütme yumuşaklığı görünüyor mu.

**Geçerse:** Neon'a 15 sn'lik bir render (levhada yavaş kaydırma, figürler hareketli) izletilir; L1 ve L5 aynı yolla üretilir. **Geçmezse:** levha yalnız uzak katman olarak kalır; mağara kemeri ve ön plan yine motor çizer.

## L1 ve L5 bağlandı (15 Aralık)
- **L1 kıyı:** kırpma yok; ufuk y 378, deniz bandı 378–525, kum 525'ten aşağı. `dzDeniz` levhanın deniz bandına kırpılır, kendi koyu tonlarıyla; dalgalar kumu örtmez. Kıyıdaki adam ve yatık kalas kum çizgisinde okunuyor. Kare `motor/deneme/kareler/k0_L1.jpg`.
- **L5 mağara ağzı:** üst bant kırpılır. Alt bant zemin şeridi olarak kalır: alt bandı da kırpmak kadrajı yakınlaştırıyor, koçlar alt frizin altında kalıyordu. Taş levhanın koyu ağzına hizalı (964, 452, ±160 × ±205), yarı açıkken koçlar ve altındaki adam ağızdan çıkıyor. Kare `motor/deneme/kareler/k0_L5.jpg`.
- **Hassasiyet (L5, bölüm sohbetine):**
  1. **Boş mezar okuması:** koyu kemerli kaya ağzı ve yana yuvarlanmış taş, *yalnız başına* Hristiyan ikonografisindeki boş mezara çok yakın (dinî çağrışım). Önlem: ağız hiçbir planda boş ve taşı açılmış hâlde tek başına gösterilmez; her zaman sürü, dev ya da kaçan adamlarla birlikte ya da taş kapalı. Kaçıştan sonraki boş ağız planı yok.
  2. **Ölçek:** levhadaki ağız insan kapısı ölçeğinde (ekranda ~620 px yüksek). Motordaki dev (s 8,6) ~860 px; dev bu ağızdan geçemez. Kaynak devin girip çıktığı ağzı ister (9.240–243). Önlem: devle aynı karede L5 kullanılmaz ya da L5 yeniden üretilirken ağız devin boyunda istenir. Koçlu kaçış planında sorun yok.
  3. **Eşikte oturan kör dev (9.415–419):** kaynakta "kollarını açıp" çıkanları yoklar. İki yana açık kol + kapı eşiği çarmıh okunur. Bölümde dev tek eliyle koçların sırtını yoklar (9.441), kollar iki yana açılmaz.
- **Yeşillik:** L5'teki iki yan defne neredeyse simetrik; simetrik bitki çerçevesi ikonografik çerçeve okunabilir. Taş ve koçlar sağ yanı örttüğü için sınamada sorun görünmedi. Yeniden üretimde bitki tek yanda istenir.

## Pencere 4 bağlandı (15 Aralık)
- **L5b** (ağız v2): ağız ekranda ~700 px; dev (s 6,6) ağzın boyunda, ölçek tutuyor. Koyu ağzın ve kayanın önünde siyah dev ve koçlar kayboluyordu; açık kil rezerve kenarla (`dzKontur`) ayrışıyorlar. Boş mezar kuralı: taş yarı açıkken ağzın önünde hep sürü ve dev var. Kaya kütlesinin yuvarlak tepesi (merkezin notu) kadrajda taşla bölündüğü için kemer gibi okunmuyor; tek başına geniş plan kurulmaz.
- **L6** (kaçış): gemi levhanın sol yarısında (görüntüde x < 800); sağdaki siyah kayalara siyah figür sokulmaz.
- **L2** (sisli gece): gemi sisin açık şeritlerinde; levhanın koyu deniz bandında siyah gemi kayboluyor.
- **L7** (okuyucu): artı kayıtlı pencere motorda duvar rengiyle örtülüp tek bölmeli, iki palmiyeli pencereyle yeniden çiziliyor (`dzPencere`); haç okuması kalktı. Raf ve masa levhadan.
- **L3** reddedildi (merkez): mağara önü motorun düz katmanlarıyla.
- Kareler: `motor/deneme/kareler/k0_L5b.jpg`, `k0_L6.jpg`, `k0_L2.jpg`, `k0_L7.jpg`, telefon boyu `k0_p4_246.png`.

## L3 geri alındı ve bağlandı (15–16 Aralık)
Merkez ret kararını geri aldı: kullanıcı L3'ü (mağara önü, ayrıntılı ağaçlar) çok beğendi; ret gerekçesi (üslup kayması) tavsiyeydi, esnemez kural değil. Bağlantı `DZ_L3` (üst bant ve alt dil frizi kırpılır; figürler açık zeminde). Kareler `motor/deneme/kareler/k0_L3.jpg`, `k0_L3_246.png`, komşu planlarla `k0_L2_L3_L4.jpg`.
1. **Ayrışma:** Odysseus ve on iki adam açık zeminde 246 px'te ayrışıyor. Taş duvarın ve koyu kayanın önünde siyah figür kayboluyor: figürler duvarın önüne sokulmaz (`serbestX`), `dzKontur` açık kenarı ayrıca yardım ediyor.
2. **Sıçrama:** var. L3, L2'nin geometrik düzlüğünden ve L4'ün düz katmanlarından belirgin biçimde daha resimli (konturlu, gölgeli ayrıntı). Kesme olarak göze batar; **kuruluş planı** olarak çalışır: uzun, yavaş kaydırma (ağaçlardan mağaraya), figürler küçük ve uzak. Mağara içine sarmal dalga geçişiyle ya da ağza doğru yaklaşan kaydırmayla girilir, sert kesmeyle değil.
3. **Simge:** çapraz dal ya da yüze benzeyen kaya yok. İki uyarı sınamadan çıktı: eşit aralıklı on üç figür küçük boyda saf ya da idam sırası okunuyor (düzensiz iki küme, farklı derinlik ve açı); öne uzatılmış açık avuç selam ya da dilenme okunuyor (kollar yanda).
- **Ölçek:** L3'teki mağara uzak ve küçük; dev bu levhada görünmez.

## L8 ve L9 bağlandı (16 Aralık); L10 ve L11 motorda
- **L8 Laistrygon limanı:** on bir gemi limanın içinde sıkışık ve düzensiz, Odysseus'un gemisi dışarıda ve önde (10.87–96). Açık suyun üstünde siyah gemiler net. Üstte sayaç frizi (`dzSayac`): 168 px'te bir sıra küçük gemi olarak okunuyor; sönenler ince iz olarak kalıyor.
- **L9 Skylla–Kharybdis:** yarlar ve deniz siyahtı; motorda bir ton açıldı (`ac: '#55291A'`). Gemi rezerve kenarla ayrışıyor. Girdap 168 px'te soluk bir kıvrım; nişangâh okunmuyor (ton açılınca kontrastı da düştü). **Not:** sol yardaki oyuk kemerli bir niş biçiminde; boş hâliyle tek başına gösterilmez, Skylla oradan çıkarken görünür.
- **L10 Helios adası ve L11 ölüler kıyısı:** Banana haftalık sınıra takıldı (~22 Aralık). İkisi de motorun düz katmanlarıyla kurulur; kota açılırsa önce kapak işi.
