# Son filmler nasıl yapıldı (Truva’dan Küçük Deniz Kızı’na)

**Kullanıcı (26 Aralık 2026, yeni merkeze geçerken):** "Hani burada ne yaptıysak aynı şekilde istiyorum çünkü son işlerini gerçekten beğendim."

Bu dosya o "aynı şekil"in kaydı. Kural listesi değil, çalışan yol; yapan daha iyisini görürse bırakır. **Aynı kalan yöntem ve özendir, sonuç değil:** her filmin üslubu, motoru ve izleyiciye yaptığı şey yenidir. Bir öncekine benzeyen film bu yöntemin başarısızlığıdır.

> Spoiler: örnekler filmlerin sırrını söyler. Sohbete taşınmaz.

## 1. Önce oyun: izleyicinin başına ne gelecek?
Görünüşten, senaryodan ve kapaktan önce tek cümle yazılır.

| Film | İzleyicinin başına gelen | Üslup oradan çıktı |
|---|---|---|
| Truva | video gerçekten dört kez donar, izleyici Truvalılar gibi aldırmaz | tek bir gerçek mine levhanın içi |
| Şahmeran | anlatıcı yalan söyler, resim doğruyu gösterir; müzik sanılan davul susunca izleyici ne olduğunu kendi yaşar | camaltı resmi: resim camın arkasında, ekran da cam |
| Kavalcı | kaval hep sağdan çalar, kaybolanlar ve tanık solda | kurşunlu cam: giden renk, kalan beyaz |
| Thor | yok; güzel bir dünya, ama izleyiciye bir şey yapmıyor | dokuma. Kullanıcı: "bir Truva yaratıcılığı yok" |

Sınaması: oyun konunun kendisinden mi çıkıyor (Kavalcı'da en eski metin "görenlerin hepsi elbisesine hayran kaldı" diyor)? Fark etmeyen izleyiciye sonda gösterilebiliyor mu? Bir önceki filmin oyunundan farklı mı? Oyun altyazıda, açıklamada, kapakta ve sabit yorumda da saklı kalır.

## 2. Kaynak, sonra senaryo
- `KAYNAK_DOSYASI.md`: her olgu birincil ya da sağlam kaynağında görülür, bulunamayan "bilinmiyor" diye yazılır. Senaryodan sonra, seslendirmeden önce bağımsız bir göz olguları yeniden denetler (Thor'da üç engel yakaladı, biri filmin son hükmüydü).
- En çok üç fikir. İzleyici konuyu bilmiyor, bir kez ve hızlı izliyor; arkadaşa anlatır gibi. Vurucu cümle yalnız iki üç büyük anda.
- **Her cümlenin altına bir RESİM satırı:** kameranın yapamayacağı, resmin yapabileceği tek bir olay (sakal yılları sayar, akan farelerin sırtları dalga olur, avuçta kapanan para kurşuna döner). "Adam konuşur" resim fikri değildir. Örnek biçim: `kavalci/senaryo.md`.
- Bölümler arası geçiş de senaryoda yazılır: eski resmin bir parçası yenisinin parçası olur.
- **Kesmek yerine dönüştürmek (kullanıcının gözü, 26 Aralık, Şehrazat; kural değil, tercih):** "sahne içindeki bir şeyden başka bir şeye bağlayarak böyle hepsinin birbirine dönüşüp geçişlerin yapılması çok daha yaratıcı ve izlenebilesi yüksek geliyor"; "Çok estetik ve hani canlı durdurtuyor." Yeni filme buradan başlanır. Dönüşümün anlamı olsun: iki şey aynı fikri paylaşıyorsa birbirine döner (kılıç → kapı aralığı), yalnız süs olsun diye dönmez. Kesme yasak değil; sert bir an istendiğinde bilerek saklanır. Zincir önce yazıyla kurulur, araç hazır: `sehrazat/film/donus.py`.
- Kör bir okur bir kez okur, takıldığı yer düzelir. Sonra metin kilitlenir.

## 3. Üslup karesi ve motor
- Üslup gerçek bir zanaattan alınır, ışığına ve malzemesine müzenin açık lisanslı fotoğrafında bakılır, hiçbir eser kopyalanmaz.
- Tek kare bitmiş gibi çizilir, motor ondan sonra kurulur (28 Aralık: bu sıra atlanınca Ankara’nın ilk denemesi durduruldu; bkz. 3b, "Resimle"). Motor küçüktür ve tek bir fiziği vardır: camın arkasından ışık, ilmeğin renk değiştirmesi, yaldızın parlaması. Az hareketli plan bile o fizikle yaşar.
- Ucuz duran şey yamanmaz, değiştirilir. Kavalcı'da rastgele çokgenli gök halkalara dönünce bütün film değişti.
- Örnek motorlar: `kavalci/film/vitray.py`, `sahmeran/film/cam.py`, `thor/film/dokuma.py`, `truva/film/`.

## 3b. Son altı film: neden esinlendi, nasıl dönüştü (26–28 Aralık)
Kullanıcının sevdiğini söylediği iki şey burada: her filmin çiziminin kendi hikâyesinden çıkması ve sahnelerin kesilmeden birbirine dönüşmesi. 

**Hiçbiri kural değil (kullanıcı, 28 Aralık: "kurala bağlı değil, onu da özellikle belirtelim").** Esin, üslup ve geçişler yalnız örnek. Yeni film bambaşka bir malzemeyle, başka bir geçiş diliyle, hatta kesmeyle kurulabilir; bu listeden ayrılmak için gerekçe yazmak ya da izin istemek gerekmez. Aşağıdaki dersler de denenmiş notlardır, yasak değil.

| Film | Malzeme nereden geldi | Sahneden sahneye ne geçiyor | Kod |
|---|---|---|---|
| Şehrazat | masal geceyi aydınlatır: duvara vuran delikli fener ışığı; kare kralın gözü | nesnenin dış çizgisi öbür nesnenin çizgisine akar (hurma dalı → kılıç, son ışıklı pencere → vezir, kınına giren çelik → kapı aralığı). Yalnız sabah keser | `sehrazat/film/donus.py`; zincirin yazılışı `sehrazat/uretim_plani.md` |
| Medici | ailenin kendi atölyesinin zanaatı: taş kakma. Verilen adamın yerinde kendi biçiminde siyah boşluk | bir sahnenin taşı sonrakinin taşı olur (zarf → Floransa → gemi → İstanbul). Büyük levha büyük levhaya döner, insan dağılmaz | `medici/film/` |
| Don Kişot | romandaki karton miğfer: ışığı hesaplanan karton sahne | resim yerinde kalır, ışık ve söz değişir; parçalar menteşesinden katlanır | `don-kisot/film/motor.js` |
| Atlantis | suyun yuttuğu şehir: suyun üstünde yüzen ebru | damla iter, tarak sürükler, batan boya iner; en iyisi su kabının içinde açılan sahne | `atlantis/film/gecis.py` |
| Simurg | "sır" hem çininin camı hem aynanın arkası: çini duvarı | karolar döner; tüy → kanat → dal, gül yaprağı → ördeğin başı, sarmaşık → kaftan kolu, kaftanın dalgası → deniz | `simurg/film/cini.py` |
| Küçük Deniz Kızı | Andersen masal anlatırken kâğıt keserdi, masaldaki her bedel de bir kesiktir | sayfa döner, figür kendi ekseninde döner; ortak nesne taşınır (uzatılan bıçak büyüyüp sahne olur, bıçaktaki güneş ufuk olur) | `deniz-kizi/film/dunya.py` |

**Malzemeyi bulduran soru:** "hangisi güzel" değil, "bu hikâyede bu neyden yapılmış?" Bulunan malzemenin tek bir fiziği olur (ışık, yükseklik, su, katlanma); hareketler, geçişler ve son sahne o fizikten çıkar.

**Geçişte öğrenilenler:**
- Zincir önce yazıyla kurulur: her halka o an söylenen sözü resmeder. İki sahnede ortak bir nesne varsa o taşınır; yoksa malzemenin kendi hareketi (karo, sayfa, damla) devreye girer.
- Çizgi çizgiye akınca bağ görülür; dağılan benek ya da bulut bağ kurmaz. İnsan geçişte dağılmaz, bölünmez.
- Aynı geçiş çok yinelenince bıktırıyor (Atlantis'te damla on altıdan sekize indi). Arada sözsüz, sakin anlar kalır.
- Her geçişin %25, %50 ve %75 anına ve son karesine ayrıca bakılır: çirkinlik ve yanlış simge hep oradaydı.
- Dönüm noktasında kamera insan boyuna iner; geçişin güzelliği olayın önüne geçmez.

### Resimle: ne beğenildi, ne beğenilmedi
Yazı yetmiyor, önce bunlara bakılır:
- `kanal/ornek/alti_film_kareler.jpg`: altı filmden sekizer kare (üst sıra Şehrazat ve Medici, orta Don Kişot ve Atlantis, alt Simurg ve Küçük Deniz Kızı).
- `kanal/ornek/alti_film_gecisler.jpg`: her satır soldan sağa akar. İlk altı satır iki üç saniyelik geçişler: şehrin ışığı → pencere → vezir; elin ucundan çıkan çizgi → ev; sayfadaki kuş → duvar; duvar → bahçe; kan izi → dönen sayfa → balo; şehir → kapı → zindan. Son iki satır Atlantis ve Don Kişot'tan kırk saniye.
- `kanal/ornek/ankara_ilk_deneme.jpg`: 28 Aralık'ta durdurulan ilk Ankara denemesi. Kullanıcı: "şu an olduğu konumu sevmedim", "Sen bence böyle yapmazdın", "bu yapılan iş hiç senin yapacağın bir iş gibi değildi."

**İkisi arasındaki fark (yönteme uyduğu halde neden olmadı):**
- Altı filmde malzeme kareyi uçtan uca doldurur; kişinin arkasında hep bir yer, bir saat, bir hava vardır. Denemede boş kâğıdın ortasında figür duruyor. Simurg'un boş duvarı boş değildir: karoları, sırı ve ışığı vardır, az sonra bahçe olacaktır.
- Altı filmde ışık anlatır (fener, mum, sabah, denizin dibi). Denemede gece ile gündüz aynı kahverengi.
- Altı filmde renk doygun ve kararlıdır, bölümden bölüme değişir. "Renk yalnız kardeşlerde" iyi bir fikirdi ama kalan her şey soluk kalınca kare öldü.
- Altı filmde malzeme bir şey yapar: ışık akar, taş yerinden oynar, karo döner, kâğıt kıvrılır. Denemede mürekkep adı var, davranışı yok; kişiler kâğıdın üstünde kayan çıkartma gibi.
- Kâğıt, mürekkep ve yazan el Atlantis'in açılışında vardı. İlk akla gelen çözüm çoğu zaman bir önceki filmin artığıdır.
- Zincir, tek kare güzelleşmeden kuruldu. Altı filmin hiçbirinde öyle olmadı: önce tek kare bitmiş film gibi göründü, geçiş ondan sonra geldi.

**Tek kareye bakarken sorduklarım:** Bunu duvara asar mıydım? Yazıyı ve sesi kapatınca hangi film olduğu belli mi? Karenin boş yeri neden boş? Işık nereden geliyor? Bu malzeme başka bir filme taşınsa da olur muydu (olursa yanlış malzeme)? Cevap içime sinmeyince yamalamadım, malzemeyi değiştirdim.

## 4. Ses
- Metin 8–10 bloğa bölünür, her blok iki çekim (Emrullah, `eleven_v4`), sayılar yazıyla. Çağrıdan önce karakter × çekim ve tavan söylenir, onay alınır. Aynı anda en çok üç üretim.
- Her çekim Whisper ile yazıya çevrilip metinle karşılaştırılır, iyisi seçilir (`kavalci/ses/dinlet.py`, `secim.json`).
- **Tek saat:** söz, nota ve resim aynı dosyadan okur (`ses/zamanla.py` → `film/saat.py`). Süre değişince her şey birlikte kayar.
- Müzik ve efekt her film için sentezlenir (`truva/ses/calgi.py`), imza ses gerekiyorsa gerçek kayıt. Sessizlik de bestedir. Miks −14 LUFS; karışımın içindeki söz Whisper'a geri okutulur.

## 5. Kaba film ve bakmak
- Bütün film yarım çözünürlükte baştan sona, sesiyle. Sonra asıl iş başlar: her sahneden kare tabakası, şüpheli yer tam boy, hareket için ardışık kareler. En kötü yer düzelir, yeniden bakılır.
- İki taze göz, ayrı ajanlar; niyet ve önceki eleştiri söylenmez, yalnız altyazılı kareler verilir:
  - **Biri kusur ve simge:** "Önce hepsini sırayla aç, filmi bir kez izle. `kanal/HASSASIYET.md`'yi oku. Küçük boyda da bakarak dinî, siyasi, ırka ya da çocuğa dair yanlış okuma var mı: zaman kodu, ne okunuyor, ne kadar ciddi, en kolay çare. Filmi hiç bilmeyen biri olarak olanı üç cümlede anlat; nerede yakalandın, nerede koptun, söz ile resim nerede tutmuyor? En kötü üç kare ve yerine ne görmek istersin?"
  - **Öteki "burada ne olabilirdi":** her sahne için resmin yapabileceği ama yapmadığı şey.
- Bulgu iddiadır, karede doğrulanır. Doğru çıkan sahne yamanmaz, yeniden düşünülür: Kavalcı'da para keseleri aynaya, insan biçimli boşluk camsız pencereye, sönük tekrar üst üste binen camlara döndü. En iyi sahneler hep bu ikinci turdan çıktı.
- Son 1080p çizimden önce bir taze göz daha. 1080p bitince bütün film bir kez daha gözle taranır.
- En çok dört beş ajan aynı anda. Bir filmin senaryosu, üslubu ve sahneleri tek elden çıkar.

## 6. Teslim
- 1080p plan parçaları hâlinde çizilir; düzeltmede yalnız o parça. Başlamadan en az 10 GB boş yer.
- İki kapak telefonda küçük boyda okunur; kapakta en çok üç kelime. Türkçe SRT, `yayin.md` (açıklama, bölümler, kaynaklar, yükleme adımları), `teslim_denetimi.py`.
- Önce telefon kopyası, tek başına. Ardından gerisi. Neyin zayıf kaldığı ve neyin denetlenemediği açıkça söylenir.
- Aynı gün `geriye_bakis.md`; kullanıcının sözü olduğu gibi yazılır.

## Kullanıcıyla konuşma
Kısa, sade, sıcak Türkçe. Yaptığını değil ne olduğunu söyle. Uzun işte arada bir cümlelik haber. Kusuru saklama, övünme. En çok bir soru. Kararı bize bıraktığı şeyi ona geri sorma.
