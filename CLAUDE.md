# Zaman Kuryesi

Türkçe animasyonlu anlatım kanalı (YouTube, @ZamanKuryesi): mit, tarih, felsefe, kitap, film. Bu dosyada yalnız koddan ve depodan görülemeyen bilgi durur. Yeni ders buraya değil `kanal/DERSLER.md`'ye ya da projenin `geriye_bakis.md`'sine yazılır; model değişince dosya yeniden budanır. Önceki uzun sürüm: `kanal/arsiv/CLAUDE_2026-12-22.md`.

## Kanal ve kullanıcı
- Kanalı bir arada tutan: tek büyük soru, bir okuyucunun gözü, bedel ve bedele verilen tepki. Olay kapanır, hüküm açık kalır. Anlatıcı geçmişten soru taşıyan kurye (`kanal/BAKIS.md`, `kanal/OKUMA_SESI.md`).
- Kanal kullanıcının hobisi. Konu ve kaliteden ödün verilmez; büyütme yolu paketleme, düzenli yayın ve tek soru biçimi.
- Kullanıcı Türkçe ve kısa yazar, işin baştan sona yapılmasını bekler. Önerisini uzman gözüyle tartmamızı ister; uymayan öneri gerekçesiyle geri çevrilir.
- İzleyicinin yarısından çoğu telefonda, üçte biri altyazıyla izliyor. Bu yüzden her kare küçük ekranda okunur olmalı ve her videonun doğru bir Türkçe SRT'si olmalı.
- Videoyu YouTube'a kullanıcı yükler; ona `SendUserFile` ile dosya ve adım adım `yayin.md` verilir. Yayın ve ölçüm günlerini kendisi takip ediyor, hatırlatıcı kurulmaz (22 Aralık). Ölçüm her pazar kanalın bütünü için yapılır (23 Aralık): `kanal/PAZAR_ANALIZI.md`; sayılar `kanal/VIDEO_OLCUM_TAKIBI.md`'den okunur (24 Aralık).

## Nasıl çalışıyoruz
- Yön ve kalite hedefi somut örnekle verilir, yolu işi yapan seçer. Depodaki kalıplar ve ölçüler geçmiş videolardan çıkmış iyi başlangıçlardır; daha iyi bir fikir varsa bırakılır, nedeni `uretim_plani.md`'ye tek satır yazılır. Kullanıcı bunu her film için kalıcı yaptı (25 Aralık, Truva'yı izleyince): üslup, kurgu, süre, anlatım ve yapıda yapan sonuna kadar özgürdür, onay beklemez. Aşağıdaki "Geri alınamayan şeyler" bundan ayrıdır.
- İzleyicinin göreceği her iş `film-turu` becerisindeki döngüyle yapılır: önce baştan sona kaba sürüm, sonra bakıp en kötü yeri düzeltmek, sonunda işi yapmamış bir gözün eleştirisi ve bir tam tur daha. Küçük düzeltmede yalnız değişen yere bir kez bakılır, geçen denetim tekrarlanmaz.
- Merkez sohbet yönetmendir: kararı verir, işi dağıtır, takvimi ve istek defterini (`kanal/ISTEKLER.md`) tutar. Kullanıcıya yalnız kredi, yükleme ve zevk kararları sorulur. **Kullanıcı yalnız merkezle konuşur (23 Aralık):** iş sohbetleri sorusunu ve bitmiş işini merkeze yazar, merkez denetleyip kusuru geri gönderir, sonra kullanıcıya getirir (`kanal/CALISMA_DUZENI.md`, "Tek kapı"). Merkezin kim olduğu ve açık işler: `kanal/MERKEZ_DEVIR.md`.
- Başka bir ajanın, Neon'un, Fable'ın ya da GPT'nin sözü iddiadır: karede, seste ya da kaynakta doğrulanır. Haksız itiraz işi durdurmaz.
- Kullanıcının ön ekleri: "not:" deftere yaz, işi bölme · "şimdi:" eldekini bırak · "soru:" yalnız cevap ver.
- İstenen iş yapılır; yolda görülen başka iş sonda listelenir, kendiliğinden başlatılmaz. Uzun işe başlarken plan iki cümleyle söylenir, büyük aşamalarda kısa haber verilir.
- Bir motor ya da araç yeniden kullanılacaksa önce o projenin `geriye_bakis.md`'si okunur; aynı hataya iki kez para ve gün verdik.

## Geri alınamayan şeyler
Bunlar kanalın kapanması, para ya da veri kaybı demek; zevk ya da oyla geçilmez.
- **Kredi:** ElevenLabs ve Abracadabrax yalnız kullanıcı isteyince. Çağrıdan önce karakter × çekim ve kalan kredi söylenir, açık onay alınır. Başarısız çağrı kendiliğinden tekrarlanmaz, çünkü yeniden ücret keser. Ses her zaman "Emrullah"; `voice_id` listeden bulunur.
- **Telif:** ihtar riski alınmaz (90 günde üç ihtar kanalı kapatır), Content ID talebi göze alınır. Telifli karakter tasarımının kopyası, oyuncuya benzeyen gerçekçi çizim, telifli müzik ve uzun klip kullanılmaz; künyeli kısa alıntı serbest. Dışarıdan gelen her varlıkta `lisans-kontrol`.
- **Doğruluk:** olgu uydurulmaz, gerçek kişiye tırnak içinde söz yazılmaz. Kaynak denetimi seslendirmeden önce biter, çünkü sonrası kredi yakar. Yorum "bence" ya da "belki" ile, canlandırma açıklamada notla işaretlenir.
- **Atatürk ve bayrak:** 5816 ve 2893 sayılı kanunlar. Bayrak `cumhuriyet/lib/act6.js` → `a6_flagImg` ile çizilir.
- **Din:** gerçek bir dinle karşılaştırma yapılmaz, Tanrı figürle çizilmez, ışıkla gösterilir.
- **Simge taraması:** kodla çizilen masum şekil küçük boyda haç, selam, darağacı gibi okunabiliyor. Her video tam boy karede ve seste `kanal/HASSASIYET.md` ile taranır; düzeltilen plana yeniden bakılır.
- **Git:** her video kendi dalında, bitince `main`'e. Her iş parçasından sonra commit ve push, çünkü ortam silinebiliyor. PR yalnız kullanıcı isterse. Depo herkese açık: anahtar, kişisel bilgi, ham ses ve bitmiş video girmez. `navitas-topkapi` deposuna ve kökteki Navitas dosyalarına dokunulmaz.

Bedel ve dram yumuşatılmaz (kullanıcının kararı); sınırı ve hukukun tamamı `kanal/HUKUK.md`.

## Bitti demeden önce
- `python3 araclar/denetim/teslim_denetimi.py VIDEO_KLASORU --video teslim.mp4` geçer.
- Video görüntüsü ve sesiyle Neon'a izletilir (`izle` becerisi), teslimde Carbon ikinci kez bakar.
- Kullanıcıya neyin hâlâ zayıf olduğu ve neyin denetlenemediği söylenir.

## Yerler
Durum `kanal/DURUM.md` · film yöntemi `kanal/FILM_YONTEMI.md` · takvim `kanal/TAKVIM.md` · iş akışı `kanal/IS_AKISI.md` · senaryo ve görüntü `kanal/TAVSIYELER.md` · kapak `kanal/KAPAK_SISTEMI.md` · ölçüt çizgisi `kanal/OLCUT_CIZGISI.md` · teknik tuzaklar `kanal/TEKNIK.md` · model seçimi `kanal/MODEL_SECIMI.md` · araç seçimi `araclar/ADAYLAR.md` · GPT işleri `kanal/GPT_DEVIR.md`
