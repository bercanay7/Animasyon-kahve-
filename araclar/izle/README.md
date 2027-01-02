# izle: videoyu Gemini 4 Neon'a izletmek (12 Aralık, deneme)

Kullanıcının isteği: render kontrolünü kare kesmeden, videoyu bir izleyici gibi görüp duyan bir modelle yapmak.

Yol: Antigravity CLI (`agy`, Google) + kullanıcının Google AI Pro girişi + **Gemini 4 Neon**. Video `read_file` ile çok kipli girdi olarak açılır: görüntü saniyede 1 kare, ses baştan sona.

## Kullanım
```
araclar/izle/izle.sh VIDEO.mp4 ISTEM.txt CIKTI.md ["Gemini Neon (High)"]
```
- Hazır istem: `istem_render.txt` (render kontrolü).
- Yeni görev için istem dosyası yazılır: izleyici okuması, kanca okuması, bir sahnede ne anlaşıldığı vb.
- Süre: 43 sn'lik Shorts ≈ 3 dk. Uzun videoda `IZLE_SURE` (sn) büyütülür.
- Çıktı **iddiadır**: her bulgu karede (`ffmpeg -ss … -frames:v 1`) ya da ses düzeyinde doğrulanır.

## Ne yakalar, ne kaçırır (kalibrasyon, Marcus Shorts'un bilerek bozulmuş kopyası)
| Konulan hata | Neon (read_file) | Gemini 3.6 Flash (API, ücretsiz) |
|---|---|---|
| 20–23 sn donuk kare | buldu (20–22) | kaçırdı |
| 30–32,5 sn sessizlik | buldu (30–32), kesilen kelimeyi de yazdı | kaçırdı |
| Baştan sona 0,6 sn ses kayması | normal hızda kaçırdı; **4 kat yavaşlatınca 0,56–0,58 sn ölçtü** | kaçırdı |
| (konulmamış) altyazıda AURELİUS, TYWİN LANNİSTER | **buldu**; merkez ve Fable kaçırmıştı | kaçırdı |
| (konulmamış) 10 sn imza ile altyazı üst üste | **buldu** | — |
| (konulmamış) Ankara: "Timur" bir yerde "Temur" okunmuş | **buldu**; aynı sözcüğü bağlamsız ve sırası gizli dinletince iki ayrı turda yine aynı yeri gösterdi | — |
| (konulmamış) Ankara: kaydırmada güneşin hale yapması, sehpa (darağacı), düz balçak (haç) | **buldu**; 54 kontak sayfasına bakan yardımcı kaçırmıştı | — |
| (konulmamış) Ankara: "gönderdiler"in son sesi kesilmiş, üç saniye sonra tek başına duyuluyor | **buldu** (saati üç saniye kayık verdi); ölçümde dört yerde daha çıktı | — |
| (konulmamış) Dostoyevski: kadraj dışında kalan işaret eden kol, göğüste düğümlenen kollar, üç kemerli portrenin ikon gibi okunması | **buldu**; ama elleri olduğundan bozuk anlatıyor ve kesitin ortasından başlayan parçada sesi "sahipsiz" sanıyor: parçalar sahne başından sonuna verilir | — |

**Carbon (aynı kopya, aynı istem):** donmayı, sessizliği, İ hatasını, imza çakışmasını buldu; 0,6 sn kaymayı yalnız 29–34 sn'de "altyazı ~0,8–1 sn önde" diye kısmen sezdi. Ama daha çok zayıf iddia getirdi (çadırda kan lekesi, hale, sancakta haç, selam, müzik sıçraması); karede bakılanlar ya çok küçük ya yok. Karar: render kontrolünde **Neon** birinci göz; **Carbon** son teslimde ikinci tarama (kayma ve simge için), iddiaları karede elenir.

**Yavaşlatma (12 Aralık):** aynı bozuk kopyanın ilk 12 sn'si 4 kat yavaşlatılıp (`yavas.sh`, `istem_kayma.txt`) Neon'a verildi: 14 kelimede ses–karaoke farkını ölçtü, "ses yazının 0,56–0,58 sn gerisinde" dedi (konulan 0,6 sn). 1 kare/sn sınırı böyle aşılıyor; senkron kontrolü artık Neon'la da yapılabilir (kesitler 10–15 sn, K=4; 2 kat yavaşlatma 2 kare/sn).

Sonuç: Neon seçildi; Flash bu iş için yetersiz. Saniye altı kayma Neon'un işi değil: o, bizim ölçümümüzde kalır (kelime zamanları, `alt_bant.js`, sessizlik taraması).

## Uzun döngüden dersler (Marcus Shorts, 6 tur, 12 Aralık)
- İsabet: ~24 olgusal iddianın ~20'si karede doğrulandı (~%85). Yanıldığı yer küçük ayrıntı (harf, noktalama) ve kenarda ya da yatık metin.
- İstem diyalog olarak yazılır: önceki turda neyin kabul, neyin ret edildiği gerekçesiyle verilir; "kalmadıysa 'kalmadı' de" cümlesi uydurma öneriyi keser.
- Neon "hazır" deyince son tarama Carbon'la yapılır: Neon'un kendi bulduğu çerçeve çizgisi sorununu sonradan "kalmadı" diye geçti, Carbon yakaladı.
- Yavaşlatma senkronda büyük sapmayı doğru yerde buluyor (TYWIN, 0,25–0,33 sn), tek sözcükte ±0,1 sn gürültülü: bulunan sapma ses dalgasıyla doğrulanıp yalnız orada düzeltilir.
- Kod da verilirse (Sisifos deneyi) videoda görünmeyen kusuru koddan buluyor: `neon_cizim/RAPOR.md`.

## Tuzaklar
- Neon'a serbest bırakılırsa ffmpeg ile kare çıkarma yoluna giriyor ve yavaşlıyor (43 sn'lik Shorts 14 dk'da bitmedi). Betik bu yüzden `read_file` dışındaki yolu yasaklıyor.
- YouTube bağlantısından izleyemiyor, yalnız sayfa metnini okuyor. Yayınlanmış videolar için mp4 gerekir.
- Ücretsiz API anahtarında Neon ve Carbon'un kotası 0. API yolu (`generativelanguage.googleapis.com`, ağ sırrı Default ortamda) yalnız Flash'la çalışıyor; Pro üyelik API'ye geçmiyor.
- Komutlar `--sandbox` içinde çalışıyor; izin listesi `agy_home/.gemini/antigravity-cli/settings.json`.

## Kurulum (kap yeniden başlarsa)
1. Resmî betik okunur ve kurulur (ikili SHA512 ile doğrulanıyor): `https://antigravity.google/cli/install.sh`, `--dir /tmp/claude-0/agy/agy_bin`.
2. **Giriş:** `HOME=/tmp/claude-0/agy/agy_home agy login --no-browser`. Basılan bağlantı kullanıcıya verilir. Kullanıcının getirdiği tek kullanımlık kod beklenen sürecin girdisine yazılır (FIFO). Kod PKCE'li olduğu için doğrulayıcı olmadan işe yaramaz; şifre ya da kalıcı anahtar sohbete hiç yazdırılmaz.
3. `agy login --status` → "Google AI Pro" görülmeli.
- Giriş bilgisi depoya girmez (`/tmp/claude-0/agy/agy_home`).

## Theodora turlarından (13 Aralık)
- Neon hareketli kamerada (itme, paralaks) küme ya da figür **sayımında** yanılıyor: kanca v6'da "kümeler zıplıyor" dedi, kareler aynı yerde. Sayım ve konum iddiaları her zaman kare dizisiyle doğrulanır.
- Aynı bulgu üç turda tekrar ederse çözüm değil yöntem değiştirilir (iz: oval → yırtık kenar → figür siluetinin boşluğu).
- Kamera itmesi ya da figür hareketiyle görünür olan nesneyi "aniden beliriyor" sanıyor; yazı ile figür arasındaki mesafeyi (damga başa taşıyor) yanlış ölçebiliyor. Kanca v9'da iki bulgunun ikisi de böyle çıktı. Konum ve belirme iddiaları kare dizisiyle doğrulanır.
- Döngü sayacı: kanca v8 ve v9 art arda iki temiz tur (doğrulanmış yeni bulgu yok) → kapandı. Dokuz tur, ~40 doğrulanmış bulgu (yarıdan fazlası simge ya da söz–görüntü).

## Eval seti (13 Aralık)
Cevabı bilinen 10 kısa klip (yanlış iddialar, doğru bulgu, konulan hata): `eval/README.md`. Model ya da istem değişince koşulur; isabet ve yanlış alarm `eval/sonuclar.md`'ye.

## Dersler (16 Aralık 2026, Theodora teslim taraması)
- **Uzun film tek parça gitmez:** 9 dakikalık 720p kopya 24 MB oldu ve Neon "omitted: unavailable" dedi. Film ~190 sn'lik parçalara bölünür (854 px, CRF 30, ses 64k; parça ≈ 4 MB), isteme "filmdeki N. saniyeden başlar, zamanları film zamanına çevir" notu eklenir.
- **Carbon'un "anlatıcı sesinde bozulma, uzayan hece" bulguları tam 30 saniyenin katlarına düşüyorsa filmde değildir:** parçayı 13 sn kaydırıp yeniden dinlettik, "bozulmalar" yine 0:30, 1:00, 1:30… üstüne, başka kelimelere düştü. Carbon'un ses dilimleme izi. Ses bulgusu ancak kaydırılmış ikinci dinlemede aynı KELİMEDE çıkarsa bulgudur.
- Carbon simge taramasında Neon'dan sıkı (eğilen memur sırasını o yakaladı); yazı ve damga "bozuk" iddiaları düşük çözünürlük kaynaklı olabilir, tam boy karede bakılır.

## İlk kez izleyen gözü (29 Aralık 2026, Ankara)
- **Uzun film tek parça da gider:** 15 dakika, 640 px, 2 kare/sn, 16,7 MB kopya Neon'da ~4 dk, Carbon'da ~20 dk sürdü (`IZLE_HAZIR=1 IZLE_SURE=2400`). 24 MB'lik kopya reddedildi. Render denetimi için yine ~190 saniyelik parça gerekir; hikâye okuması için bütünü izletmek daha değerli, çünkü "bu kimdi" sorusu ancak öyle çıkıyor.
- **İstem hikâye sorar, kusur sormaz:** nerede kapatırdın, kimi tanımadın, kime ne oldu, kimin için üzüldün. İkisi de aynı dakikada (5:50-6:45) koptu ve aynı üç kişiyi tanımadı; bu, filmin baştan kurulmasına yol açtı.
- **Carbon'un hikâye okuması (Ankara, 29 Aralık):** öyküde koptuğu yerler doğruydu ve metni düzeltti; elin çekilmesiyle havada kalan dört parmağı yakaladı (kare 6:48). İki yönlü iddia yanlıştı: "iki at ters yöne bakıyor" (ikisi de sağa) ve üç "patlayan geçiş sesi" (ölçümde sözün altında). Ses şiddeti iddiası boşluk ölçümüyle sınanır: konuşma olmayan saniyelerin rms'i söz ortasıyla karşılaştırılır.
- **Bitmiş filmin iki okuması (Ankara, 30 Aralık; 16 dakika, 13,6 MB kopya):** Neon öyküyü tam anladı, dikişin yanlış kolda olduğunu, üçüncü kolu, kadrajda kesilen at başını buldu. Carbon sessizlikten çıkan çınlamayı, kapanışın erken girişini ve adın bir yerde başka söylendiğini buldu. Yanlışları: olmayan bir baş sıçraması (örnekleme), :00 ve :30'da "metalik ses" (bilinen). İkisi birbirinin kaçırdığını buldu; biri "yayınlanır" derken öteki haklı olarak durdurdu.
- **Kaba filmin beş izlemesi (Dostoyevski, 30 Aralık; 17 dakika, anlatım sesi yok, sözler gömülü yazı):** beşinci izlemede öyküyü ve sonun anlamını eksiksiz anlattı, önceki dört izlemenin karışık bulduğu yerler listeden düştü; aynı istemle tur tur izletmek "anlaşıldı mı" ölçüsü olarak işe yarıyor. İsabetleri: dirsek kırıkları, planlar arası yön ve basamak tutarsızlığı, iki yüzü üst üste bindiren erime, gömlek eteğinin düz kesilmesi, keskin geçiş sesleri. Yanlışları: metinde olmayan "hikaye / hiç bir" yazımı, erimeli gömülü yazıya "üst üste binen altyazı" demesi (izletme kopyasında yazı erimesiz konur), nefes ve kar adımına "fısıltı" demesi (iz sürünce kaynağı bulunur).
- **Gerçek sesle iki tam izleme (Dostoyevski, 31 Aralık; 18 dakika, 13 MB kopya, ~7 dk):** öyküyü, sonun anlamını ve bağ kurduğu iki kişiyi iki izlemede de aynı anlattı. İsabetleri: ortasından kesilen söz, üst üste binen olaylar, bıçak gibi kesilen şarkı, "gülümsedi / heyecanla" denirken durgun duran yüz, "masasındaydı" denirken masada olmayan arı, adı söylenmeyen roman, uzaktan şapka gibi okunan direk. Yanlışları: "trampet ve kişneme sözü bastırıyor" (ölçümde söz önde), "ipler çözülmüyor", "başlıklar yoktan beliriyor" (ikisi de karede var). "Söz ile görüntü uyuşuyor mu" sorusu en verimli bölüm, "bozuk duran görüntüler" en gürültülüsü: yüz iddianın dörtte üçü üslup itirazı.
- **Bitmiş filmin Carbon okuması (Dostoyevski, 31 Aralık; 18 dakika, 17,8 MB kopya, 2 kare/sn):** öyküyü ve sonun anlamını tam anlattı, "yayına engel var" dedi ve yüzden çok madde yazdı. Engel saydığı yedi maddenin yedisi de karede ya da ölçümde tuttuğu gibi değildi (gövdesi kaybolan çar, kopuk eller, yok olan sahne, yüzsüz adam, selam veren asker, altyazıda şapkasız yazım). Aynı listenin küçük maddelerinden beşi doğruydu ve düzeltildi: not tutan kadının elinde kalem yoktu, atsız araba, kolun üstünde duran oyuncak, dudağa değmeyen haç, sessizlikte irkilten ilk nota. **Ders:** 640 piksellik kopyada el ve kol iddiasına güvenilmez, "sözün söylediği nesne resimde var mı" iddiasına güvenilir; ağırlık sırasına değil, maddenin sınanabilirliğine bakılır.
- **Kapak okuması (Dostoyevski, 31 Aralık):** beyaz gömleğin kapüşonlu üst gibi, altın noktaların para gibi, kapak yazısının başlığın tekrarı gibi okunduğunu buldu; üçü de doğruydu.
- **Kör çift dinleme (Şehzade Mustafa, 2 Ocak):** aynı film anının iki ses hâli, yalnız yatak (söz yok), ekranda yalnız "1. ÇİFT A / B"; harfler her çiftte ayrı karışır, anahtar dosyada durur. Bütün filmi iki kez dinletmekten hem ucuz (3 dakikalık dosya, ~5 dk) hem ayrıntılı: genel karar yerine sekiz ayrı karar çıkıyor, kazanan yer kalır, kaybeden yer geri alınır. İki turda aynı yer için aynı karar çıktı (mırıltı iki kez eskiyi kazandı). Eşit gürlüğe getirilmezse yüksek olan kazanır; %60 altı eminlik karar sayılmaz. Komutlar `sehzade-mustafa/ses/kor_cift.py`, istem `araclar/izle/istem_kor_cift.txt`.
- **Görüntüsüz ses yanıltır (Şehzade Mustafa):** resimsiz dinlenen ova rüzgârı "deniz dalgası", serçe "martı", perde "gök gürültüsü", ağzı kapalı kadın mırıltısı "ney" sanıldı. Kaynağın ne olduğu iddiası ancak resimle birlikte sınanır; "yapay, kuru, tıslamalı" iddiası ise resimsiz daha isabetli.
- **Kaba filmin izlemeleri (Şehzade Mustafa, 1-2 Ocak; 16 dakika, anlatım sesi var):** isabetleri: bir şehir etiketi, okun ölçüsü, kıpırdamayan atlar, havada asılı eller, kemer gibi okunan kuyruk, beş kaşık, iki ek yanlışı, üst üste yığılan son söz, "dedesi" karışıklığı, çan gibi çınlayan tanbur, naylon gibi perde, altyazının altında kalan etiket, kesik gövdeler, kayarak yürüyen seyis, çift öpüş, boş ahır kapısı, pençe gibi dallar, okunmayan oyuncak at. Kaçırdıkları: altı saniye donuk kalan kapı planı, ekran kenarındaki boyanmamış şeritler, havada duran bir nal. Üçünü de ölçüm buldu (donma taraması, macenta zemin taraması, tam boy tarama). Yanlışları: olmayan karga ve yanan kâğıt sesi, "perde hiç kıpırdamıyor", askerî marş, mürekkep geçişlerinde tıslama.
- **Yarım dosya "moov atom" hatası verir:** çekim bitmeden başlatılan izleme boşa gider; önce `ffprobe` ile süre okunur.
