# Zaman Kuryesi: animasyonlu video üretim rehberi

Bu dosya her oturuma kendiliğinden yüklenir. İçinde yalnız **bugün geçerli kurallar** ve **neyin nerede durduğu** var.
- **Sadeleştirme (13 Aralık 2026, kullanıcının onayı):** ayrıntılar `kanal/` altına aynen taşındı; eski tam metin `kanal/arsiv/CLAUDE_2026-12-13.md`. Önceki sadeleştirme 23 Kasım.
- **Bu dosyayı kısa tut:** yeni ders önce projenin `geriye_bakis.md`'sine, ölçümler `analiz/`'e, video video dersler `kanal/DERSLER.md`'ye. Buraya yalnız birden çok videoda doğrulanmış ya da kullanıcının koyduğu kural girer; ayrıntısı ilgili `kanal/` dosyasına yazılır, buraya tek satır.
- Bir motoru ya da aracı yeniden kullanırken o projenin `geriye_bakis.md`'si ve `kanal/DERSLER.md`'deki bölümü okunur.
- **Kuralların ağırlığı (kullanıcının kararı, 28 Kasım; 3 Aralık güncellemesi):**
  - **Esnemez (yalnız bunlar):** hukuk ve hassasiyet (telif ihtarı, 5816, bayrak, doğru bilgi, simge taraması), kredi onayı, git düzeni. Bunlar kanalın kapanma, para ve veri kaybı riskleridir.
  - **Geri kalan her şey tavsiyedir:** geçmiş videolardan çıkmış iyi varsayılanlar; daha iyi bir iş gerektirmiyorsa bırakılır. "Kural yüzünden daha iyisini yapamadık" kabul edilmez. Sapılırsa `uretim_plani.md`'ye tek satır neden yazılır (ders için, izin için değil).
  - Tavsiyelerin kaynağı ve gücü `kanal/KURAL_DENETIMI.md`'de; denenip olmayanlar `kanal/IMKANSIZ.md`'de.

## Nerede ne var
| Konu | Dosya |
|---|---|
| İşlerin aşaması, hangi dal | `kanal/DURUM.md` (pano; her iş parçası bitince güncellenir) |
| Kullanıcının istekleri ve durumu | `kanal/ISTEKLER.md` (istek defteri) |
| Yayın takvimi ve kuralları | `kanal/TAKVIM.md` |
| İş akışının 13 adımı, ayrıntılı | `kanal/IS_AKISI.md` |
| Senaryo, görüntü ve kapak tavsiyeleri | `kanal/TAVSIYELER.md`, `kanal/KAPAK_SISTEMI.md`, `kanal/KAPAK_DERSLERI.md` |
| Ölçüt çizgisi ve teşhis | `kanal/OLCUT_CIZGISI.md`, `analiz/2026-12-05-kanal-cizgisi.md`, `kanal/OLCUTLER_GECMIS.md` |
| Simge listesi; hukukun tam metni | `kanal/HASSASIYET.md`; `kanal/HUKUK.md` |
| Kanal, kullanıcı ve çalışma düzeninin tam metni (oynatma listeleri, eski kararlar) | `kanal/CALISMA_DUZENI.md` |
| Teknik tuzaklar | `kanal/TEKNIK.md` |
| Depo dizini | `kanal/DEPO_DIZINI.md` |
| Bakış ve okuma sesi | `kanal/BAKIS.md`, `kanal/OKUMA_SESI.md` |
| Model seçimleri | `kanal/MODEL_SECIMI.md` |

## Kanal ve kullanıcı
- **Kanal:** YouTube'da "Zaman Kuryesi" (@ZamanKuryesi). Türkçe animasyonlu anlatım: mit, tarih, felsefe, psikoloji, kitap, film. Örnek aldığı kanal TED-Ed. Kanalı bir arada tutan biçim: animasyonlu anlatım, tek büyük soru, Emrullah sesi, "geçmişten bugüne soru taşıyan kurye".
- **Bakış (kullanıcının cevapları, 28 Kasım; `kanal/BAKIS.md`):** "Bilgi her yerde; bir başkasının gözü değil." Her videoda bir okuyucu; asıl kahraman başkası olabilir; bedel ve bedele verilen tepki; cevaplanmış soru ama açık kalan hüküm. Anlatıcı birinci tekil kurye; "ben" kancada ve bedel anında birer kez.
- Kanal kullanıcının hobisi: amaç ilgisini çeken fikirleri paylaşmak. Konu ve kaliteden ödün verilmez; kaldıraç paketleme, düzenli yayın, tek soru biçimi.
- **Kullanıcı:** Türkçe yazar, kararlarını kısa verir ("Üret", "Devam edelim"); işin baştan sona yapılmasını ister. Önerilerini öneri olarak verir, uzman gözüyle tartılmasını bekler ("karar sana ait"). Uymayan öneri gerekçesiyle geri çevrilir; onu memnun etmek için öneri kabul edilmez.
- **Yayın:** YouTube Studio'da kullanıcı elle yapar. Dosyalar `SendUserFile` ile; her videoya adım adım `yayin.md`. Takvim `kanal/TAKVIM.md`. **17 Aralık (kullanıcının kararı): iki günde bir yayın; yalnız 7. gün ölçülür, 48. saat ölçümü kalktı.**
- **Anlatıcı:** ElevenLabs'te **"Emrullah"**; değiştirilmez. `voice_id` her seferinde `creative_list_voices` ile bulunur.
- **Kredi harcayan üretim** (ElevenLabs, Abracadabrax) **(esnemez):** yalnız kullanıcı açıkça istediğinde. Önce karakter × çekim hesabı ve kalan kredi bildirilir; onay çağrıdan hemen önce açık cümleyle alınır. Aynı çağrı "yeniden dene" diye tekrarlanmaz. Scribe'ın `estimate_only` tahmini ~16 kat düşük (gerçek ≈ 5,5 kredi/sn).
- **Süre:** sabit sınır yok; tutmayı sağlayan tempo.
- **Kitle:** telefon %47–61, TV %9–32. İzleyicilerin %24–44'ü Türkçe altyazıyla izliyor: her videoya doğru SRT şart.

## Çalışma düzeni (kullanıcının kararları)
- **İstek defteri ve ön ekler (kullanıcının onayı, 13 Aralık):** kullanıcının her isteği `kanal/ISTEKLER.md`'ye tek satırla girer (tarih, istek, durum: sırada / yapılıyor / bitti / reddedildi + neden). Defteri merkez tutar; özetlenen konuşmada kaybolan istek defterden geri gelir. Kullanıcı isterse ön ek kullanır:
  - **"not:"** → yalnız deftere yazılır, eldeki iş bölünmez;
  - **"şimdi:"** → eldeki iş bırakılır, ona geçilir;
  - **"soru:"** → yalnız cevap verilir, iş açılmaz.
  Ön ek yoksa merkez karar verir.
- **Başkan:** ana oturum yönetmendir; kararları kendisi verir, kullanıcıya her adımda sormaz; reddettiği öneriyi gerekçesiyle yazar. Kullanıcıda kalan: kredi onayı ve yükleme.
- **Seri ve video sohbetleri (3 Aralık):** merkez sohbet serinin sahibi; her bölüm ayrı video sohbetinde, dört kapıyla ve iki Fable okumasıyla üretilir (`filozoflar/YONETIM.md`). İş doğru sohbete gider: ölçüm ekranları ölçüm sohbetine, video işi video sohbetine; merkez karar ve takvim için.
- **Döngü ve dağıtım (12 Aralık, her iş için):** taslak → sert eleştiri → yeniden yazım; görüntüde render → izle → düzelt, iyileşme durana kadar. Merkez işi parçalara bölüp alt ajanlara ya da sohbetlere dağıtır, sonucu birbiriyle denetler. Zor ve kritik iş Fable ya da Opus, yüksek çaba; rutin iş düşük çaba. Fable yalnız fark yaratacağı yerde (video başına en çok üç okuma). Seçimler `kanal/MODEL_SECIMI.md`'ye.
- **Antigravity ile izleme (12 Aralık):** video, ses ve görsel işlerinin her denetim kapısında (animatik, render, teslim, kapak, miks) video Gemini 4 Neon ya da Carbon'a görüntü ve sesiyle izletilir: `izle` becerisi, `araclar/izle/`. Flash yok. Bulgular iddiadır, karede doğrulanır. Neon birincil göz, Carbon teslimde ikinci tarama.
- **Alt ajanlar başkanın takdirinde:** her işin tek sahibi olur, aynı ajan `SendMessage` ile sürdürülür; ortak dosyaları (motor, `film.js`, plan listesi) yalnız ana oturum değiştirir; ajanın bulgusu iddiadır, başkan doğrular. Kurul ve puanlama yok (19 Kasım).
- **Fable:** isteğe bağlı danışman; her bulgu karede ve kaynakta doğrulanır. Düzen: seslendirmeden önce senaryo okuması; render'dan sonra üç izleyici kişiliğiyle zamanlı günlük (tek kişinin düşüşü zevk, ortak düşüş bulgu). Örnek: `lale-cilginligi/fable_son_okuma/`.
- **Git (esnemez):**
  - Her video kendi dalında üretilir; bitince `main`'e birleştirilir. Her oturum `main`'den başlar; oturum başı kancası (`.claude/hooks/dal_durumu.sh`) birleşmemiş dalları yazar.
  - Her iş parçasından sonra commit ve push; commit mesajı Türkçe, sonunda oturumun atıf satırları. PR yalnız kullanıcı isterse.
  - **Hatırlatıcılar (27 Kasım):** ölçüm hatırlatıcıları ana oturuma gelir; ana oturum `create_session` ile depoya bağlı yeni oturum açar (`kanal/hatirlaticilar/README.md`).
  - `navitas-topkapi` deposuna ve kökteki eski Navitas dosyalarına dokunulmaz. Bitmiş video ve ham wav depoya girmez (`.gitignore`); teslim kopyasının kalıcı yeri kullanıcının Drive arşivi.

## İş akışı (ayrıntı `kanal/IS_AKISI.md`)
1. **Konu ve talep kontrolü** (`uretim_plani.md`): tanıdık ad (`araclar/talep/talep.py`), kendi hayatından soru, arama niyeti, konu süzgeci (`kanal/BAKIS.md`'deki üç soru).
2. **Kullanıcının fikri:** kısa seçenekli sorular; kullanıcının 3–5 cümlelik okuması (`kanal/OKUMA_SESI.md`); her videonun bir okuyucusu, sahne olarak.
3. **Paketleme taslağı ve iskelet:** ≥ 10 başlık adayı (≤ 45 karakter), iki ayrı vaatli kapak taslağı, iskelet ve merak döngüleri, bedel ve tepki cümleleri.
4. **Senaryo** (`senaryo.json`): `araclar/analiz/tempo_kontrol.py`, `tts_alt_denetim.py`; yayından önce 3 sınanabilir tahmin `analiz/tahminler.md`'ye.
5. **Kaynak denetimi seslendirmeden önce** (`kaynak/DOGRULAMA.md`).
6. **Seslendirme:** bölüm başına iki çekim, iyisi seçilir.
7. **Üslup ve motor:** önce kendi motorlarımız; motor yazmak en pahalı aşama.
8. **Animasyon:** her çekim bir cümleye ya da kelimeye bağlanır (`film.js`, en yenisi Lale'den).
9. **Ses:** müzik her video için yazılır; −14 LUFS, −1 dBTP; her müzik üretiminden sonra saniye saniye düzey eğrisi.
10. **Render:** 1920×1080, 30 fps, H.264 + AAC, BT.709, ses dili etiketi; `render.js` mutlak yolla.
11. **Kapak:** 1280×720 JPG < 2 MB, iki kapak "Test ve karşılaştır".
12. **Shorts:** dikey için kurulur ya da hiç yapılmaz; konu dışı Shorts yapılmaz.
13. **Yayın paketi ve teslim:** `yayin.md` (başlık, bölüm damgalı açıklama, künye, etiketler, SRT, bitiş ekranı), üç kopya (YouTube yüksek ≤ 400 MiB, telefon H.265, gerekirse ≤ 50 MB parçalar). **`araclar/denetim/teslim_denetimi.py` geçmeden teslim yok** (13 Aralık).

## Tavsiyelerin özü (ayrıntı ve kanıt `kanal/TAVSIYELER.md`)
- **Açılış:** ilk 5 sn kapağın vaadini karşılar; ilk cümle kısa (≤ 8 kelime, ≤ 3 sn), ikinci cümle de kısa; kancadan hikâyeye köprü sıfır cümle; hikâye en geç ~0:45'te.
- **Somut olay tutar, soyut açıklama düşürür;** merak sorusunun cevabı bir olaydır. Doruğu taşıyacak kişiler ilk perdede ekilir. Tanıtım ve ad listesi ilk üç dakikada en pahalı kayıptır.
- **Hikâye bitince izleyici gider:** iksir ve bitiş ekranı son anın içinde; hikâyeden sonra kısa somut okuyucu sahnesi tutar, kavram tarihi düşürür.
- **Bakışın ilkeleri:** hikâye önce iyi anlatılır; labirent yapıda olabilir, cümlede olmaz; olay kapanır, hüküm açık kalır; kötüyü anlamak aklamak değildir; terim geçtiğinde ne olduğu ve ne olmadığı tek cümle; yorum "bence" ile işaretlenir.
- **Görüntü:** donuk plan yok; ardışık iki plan aynı ölçekte olmaz; ana figür koyu siluet; ekran yazısı alt banda (y > 880) konmaz (`lale-cilginligi/tools/alt_bant.js`); render'dan önce bütün film her plandan bir kareyle yan yana görülür. Arka plan ve doku olabildiğince Nano Banana levhasıyla zenginleştirilir, figürler motorda kalır (kullanıcı, 15 Aralık; `kanal/BANANA.md`).
- **Kapak:** `kanal/KAPAK_SISTEMI.md` (yazı solda ve üstte, figür sağda, Bebas fildişi, tek vurgu kelimesi, vurgu rengi görüntüdeki tek renkli nesne); test seti ve rakip akış.

## Hassasiyet ve hukuk (esnemez; estetik oyla geçilmez)
- **Yanlış bilgi, telif ve 5816 bulguları düzeltilmeden iş bitmez.** Hassasiyet taraması sona bırakılmaz; üslup karesinde başlar ve görüntüye de bakar.
- **Telif ölçüsü (kullanıcının kararı, 27 Kasım):** hak talebi (Content ID) göze alınır; **telif ihtarı (kaldırma) riski alınmaz** (90 günde 3 ihtar kanalı kapatır).
  - Serbest: künyeli kısa alıntı (FSEK m. 35); eleştiri ve yorum için birkaç saniyelik film karesi ya da modern eserin görseli, künyeyle, yorumun malzemesi olarak.
  - Yok: uzun film klibi, eserin bütünü ya da ana kısmı, telifli müzik (filmin müziği dahil), oyuncuya benzeyen gerçekçi çizim, telifli karakter tasarımı kopyası.
- **Dram ölçüsü (kullanıcının kararı, 3 Aralık): bedel ve dram yumuşatılmaz.**
  - Ölüm, şiddet ve acı kaynak anlatıyorsa kaynağın ayrıntısıyla gösterilir. Sınır: gerçekçi yara ve kan yakın planı yok, üslupla verilir; yöntem tarifi yok; ölüm güzellenmez, özendirilmez.
  - Kan ve yara bedelin kendisiyse bilerek gösterilebilir; simge taraması yalnız kazara okunan şekillere bakar.
  - **İşaretli canlandırma:** kaynakla çelişmeyen ara sahne görüntüde serbest; anlatımda iç dünya "belki", "bence", "bir okumaya göre" ile; tırnak içinde uydurma söz yok; açıklamaya "canlandırma" notu.
  - Esnemeyen: 5816, bayrak, telif ihtarı, olgu uydurmak, gerçek kişiye tırnak içinde söz, dinî karşılaştırma.
- **Simge taraması:** kodla çizilen masum şekil küçük boyda başka bir şey okunabilir (namaz safı, haç, selam, kan, hale, darağacı, çan, koro…). Her video tam boy karede ve **seste** `kanal/HASSASIYET.md` listesiyle taranır; yeni yakalanan simge oraya eklenir. Düzeltme yeni simge üretebilir: düzeltilen her plan yeniden bakılır. Namaz safı okuması esnetildi (kullanıcı, 16 Aralık): düzenli kalabalık ya da tribün sırası tek başına engel değil; eğilen ya da secde duruşlu sıra engel kalır (`kanal/HASSASIYET.md`).
- **Dinî karşılaştırma yapılmaz;** eser kendi edebî bağlamında okunur. Tanrı figürle çizilmez, ışıkla gösterilir. Kurgunun kendi dinî terimleri kurgunun dünyasında kitabın sözü olarak kullanılabilir; gerçek bir dinle, kişiyle ya da olayla kıyas yok, başlık ve kapakta yok (3 Aralık).
- **Kapak yazısı da taranır;** Türkçe kelime tuzakları ("dönme" argo, "ŞEYTAN AĞLADI" vaaz).
- **Atatürk:** 5816 ve saygı kuralları; ona söz ya da düşünce uydurulmaz. **Türk bayrağı** 2893'e göre çizilir: `cumhuriyet/lib/act6.js` → `a6_flagImg`.
- **Film videoları:** fikir kendi animasyonumuzla; film görüntüsü yalnız yorumlanan sahnenin birkaç saniyelik alıntısı, künyeyle; filmin sesi ve müziği yok.
- **Gerçek görseller** öncelikle CC0 ya da kamu malı; kayıt `araclar/ASSETS.md`; dışarıdan eklenen her varlıkta `lisans-kontrol` becerisi. Türkçe çeviriler çoğunlukla telifli: uzun pasaj kamu malı özgün metinden kendi Türkçemizle.

## Ölçüt çizgisi (ayrıntı `kanal/OLCUT_CIZGISI.md`)
- **Yalnız 7. gün ölçülür (kullanıcı, 17 Aralık); aşağıdaki 48. saat çizgisi geçmiş kayıt.**
- Yeni video tek videoyla değil, **son 5 uzun videonun aynı yaştaki medyanıyla** karşılaştırılır (`analiz/2026-12-05-kanal-cizgisi.md`).
  - **7. gün (13 Aralık, Mary–Frankenstein):** TO %2,4, ortalama izlenme %37,4, 0:30 %62, gösterim 3,2 B, görüntüleme 225 (pencere 18 Aralık'a dek yenilenir).
  - **48. saat (13 Aralık, Dorian–Ölümsüzlük):** TO %1,5, gösterim 3,5 B, 0:30 %57, görüntüleme 161. Gösterim arttıkça TO düşüyor, görüntüleme sabit: 48. saatte TO görüntüleme ve gösterim başına izlenmeyle birlikte okunur.
  - Genel çizgi (bütün videolar, 7. gün TO medyanı) %1,9.
- Paketleme yenileme eşiği: TO ≤ %1,5. Test sürerken başlık değiştirilmez. İlk 48 saatin 0:30'u abone payı yüksekse şişer; gövde eğimi de 48. saatte iyimser: 7. günde gelen yeni kitle gövdede daha hızlı gider (Gılgamış 1,3 → 2,5, Frankenstein 1,5 → 1,8 puan/dk), gövde tahmini 7. günde hükme bağlanır. Göz atma testi 2. gün gelir ya da hiç gelmez; 48. saat karar noktası.
- Hesaplar: gösterim başına izlenme = TO × ortalama izleme. Elde tutma eğrisi `araclar/analiz/elde_tutma.py`; ±3 puanın altı yok sayılır. Trafiğin ~%80'i ana sayfa; arama trafiği tanıdık adla da gelmiyor.

## Teknik (ayrıntı `kanal/TEKNIK.md`)
- **Playwright:** `require('playwright')` her yerden çalışır; `NODE_PATH` ayarlanmaz, `playwright install` çalıştırılmaz.
- Süreçler PID ile durdurulur, `pkill -f` yok. Uzun render ve miks arka planda. Ara parçalar iş bitince silinir; disk payı sınırlı.
- file:// görselleri WebGL tuvalini kirletir: render yerel http sunucusuyla. Belirlenimcilik: tohumlu gürültü.
- Sözdizimi denetimi: `node -e "new Function(require('fs').readFileSync('dosya.js','utf8'))"`.
- Yabancı yazımlı adlar büyük harfte noktasız I alır (AURELIUS, HYPATIOS); Türkçe sözcükler noktalı İ.

## Bekleyen öneriler (kullanıcıdan)
- Psikolojik anlatım (Zweig, Dostoyevski): tek karar anı ve onu yaşayanın iç dünyası, kendi sözlerinden.
- Kendi sesini klonlamak (ertelendi): önce hızlı klon ve Emrullah'la kör karşılaştırma.
- Animasyon hiç durmasın.
- Prometheus'tan köprüler: *Frankenstein* ("Modern Prometheus"), *Oppenheimer* (*American Prometheus*).
