# İkinci seride yönetim: ilk seriden farklar (öneri, 3 Aralık 2026)

İlk serinin düzeni: `filozoflar/YONETIM.md`. Kullanıcının 3 Aralık kararıyla bu düzen artık tavsiye; esnemez olanlar hukuk ve hassasiyet, kredi onayı ve git düzeni. Aşağıdaki her öneri bir geriye bakıştan gelir; kanıtı satırın sonunda.

## Değişmeyenler (işe yaradığı görüldü)
- **Bölüm başına bir video sohbeti, merkez seri yönetmeni.** Paralel üretimi mümkün kıldı. Ortak dosyalara yalnız merkezin dokunması, motorun ezilmesini önledi (Sokrates, Epiktetos).
- **Fable'ın senaryo okuması, seslendirmeden önce.** Serinin en kârlı adımı: Sokrates'te beş engelleyici bulgu; Epiktetos'ta Oldfather dengesi; Seneca'da Tacitus XIII.2, yani "cesaret mi ortaklık mı" sorusunun boş kefesi. Hepsi kredisiz düzeldi.
- **Kaynak denetimi özgün dille.** Eski çeviriler üç bölümde metne söz ekledi (Long'un "we slaves", C&B'nin vasiyeti, Stewart'ın "Corsica"). Odysseia'da da her alıntı Yunanca anahtar sözle sınanır; Butcher–Lang (1879) ve Butler (1900) çevirileri yalnız karşılaştırma içindir.

## Değişenler

### 1. Okumalar önden toplanır (K0, seri sohbetinde)
Seneca dersi: kullanıcının okuması geç geldiğinde plan iki kez yazıldı. Aristoteles'te göz, K1'den sonra değişti. **Öneri:** seri seçilince beş bölümün okuma tahminleri bu sohbette kullanıcıya iki soruyla sorulur. Cevaplar her bölümün brifine girer ve video sohbeti okumayla açılır. Kullanıcı yazmazsa tahmin varsayılan okuma olur, düzeltme kapısı açık kalır.

### 2. Seri motoru bir kez kurulur (K0), bölümler kopyalamaz
İlk seride her bölüm motoru kopyaladı ve üstüne ekledi:
- Epiktetos: `lk.smooth`, `noBand`, `grabArm`…
- Seneca ve Marcus: fresk kopyaları, `eyeLine`, `curlJit`.
- Aristoteles: `head34`, `beardPts`.

Her raporun sonunda "ortak motora taşınacaklar" listesi birikti; taşıyan olmadı.

**Öneri:**
- Seri başlamadan merkez ya da bir motor sohbeti tek bir seri motoru kurar (`seri-2/motor/`; deniz ilkelleri 13 Aralık'tan sonra başlar, merkez onayladı). Temeli Aristoteles'in vazo kopyası (en yenisi) olur, bu listeler içine işlenir.
- Seri motoruna dalga ve gemi ilkelleri ilk iş olarak eklenir: friz deseni dalga, kürekli gemi, direk.
- Bölümler motoru okur, değiştirmez. Bölüme özel ek `odysseia/<bölüm>/ek.js`'e yazılır; merkez K4'te motora alır.

Maliyet: seri başlamadan bir sohbet ve bir üslup kapısı (manzara, orta plan, yakın plan, 15 sn hareket, deniz dahil). Kazanç: beş bölümde beş kez kopya ve uyum işi düşer.

### 3. Fable'ın izleyici okuması render'dan önceye, animatik aşamasına
İlk serinin son okumalarında üç izleyicinin ortak düşüşleri çoğunlukla bilinen derslerin yeriydi: "hikâye bitince" (Sokrates, Seneca, Marcus), art arda belge, yoğun ön hikâye. Seslendirme sabit olduğu için yalnız görüntüyle karşılanabilenler düzeldi. Epiktetos'ta takvim sıkışınca ilk kesilecek iş bu okumaydı.

**Öneri:**
- İzleyici okuması ses ve kurgu özetiyle yapılır: her plandan bir kare, zaman damgalı, animatik. Gövde çizilmeden ve render'dan önce yapılır.
- Bulgu görüntüyle karşılanacaksa ucuzken karşılanır.
- Render'dan sonra Fable değil başkanın tam boy simge taraması kalır.

### 4. Kapılar üçe iner; merkez beklenmez, engel konur
- **K1 Paketleme + iskelet** (okuma zaten K0'da).
- **K2 Senaryo + Fable okuması + kredi hesabı.**
- **K3 Teslim.** Üslup kapısı seri motoru K0'da kurulduğu için bölüm kapısı olmaktan çıkar. Bölüme yeni bir dünya giriyorsa (ölüler ülkesi, saray) video sohbeti tek bir kare setini rapora ekler.

Merkezin notu beklenmez. Merkez yalnız **engelleyici** bir bulguda "dur" der; 12 saat ses gelmezse geçilir. İlk seride de kapılar böyle işledi (Sokrates: "video sohbeti beklemeden ilerledi"); öneri bunu yazılı hâle getiriyor.

### 5. Bir bölüm önde (takvim tamponu)
Ritim üç ya da dört gün olsun, ilk bölüm yayına girdiğinde ikinci bölüm teslime hazır olur. İlk seride sıkışma son bölümde birikti (Aristoteles en geç açılan bölümdü). Bu yüzden ilk iki bölümün sohbetleri birlikte açılır ve ikinci bölüm kayarsa seri tarihi kayar, kapı daraltılmaz.

### 6. Seslendirmede kredi ve indirme
- **Kredi onayı esnemez:** her çağrıdan önce kullanıcıdan açık cümleyle alınır. Yine de iki bölümün K2'si aynı gün hazırsa onay aynı oturumda ardışık alınabilir: iki ayrı hesap, iki ayrı onay cümlesi. Amaç kullanıcıyı iki ayrı günde beklememek.
- **Kalan kredi okunamıyor** (`account_get_usage` izin istiyor, Epiktetos, Marcus, Aristoteles). Seri başlamadan kullanıcıdan kalan krediyi ve yenilenme gününü bir kez öğrenmek gerekir. Beş bölüm ≈ 60–80 B kredi.
- **Çekimler biter bitmez indirilir:** imzalı adresler ~2,7 saatte ölüyor (Marcus). İndirme engeli çıkarsa flow_id ve session_id merkeze yazılır (Epiktetos).
- Alt ajanla seslendirme yok. Kredi onayı sohbetin kendisinde kalır.

### 7. Elle yazılan numara yok
Epiktetos dersi: brif, kılavuz ve Fable brifindeki plan numaraları elle yazıldı ve kaydı. Plan numaraları ve sahiplik aralıkları `planlar.json`'dan üretilir.

### 8. Seri içi bağ bölüm başında kurulur
Bitiş ekranı ve sabit yorum ilk seride bölüm bölüm keşfedildi (Seneca K2). İkinci seride ilk brifte yazılı olur. "Seri, ekranda." kalıbı **kalktı** (merkez, 14 Aralık: hikâye sonrası kaybın çoğu çağrının başladığı andan bitişe; çağrı açıklamaya ya da sabit yoruma gider). Oynatma listesi ilk bölümden önce açılır.

## Brife aktarılacak bölüm dersleri (her bölüm sohbetine)
- Adıyla anılan kişi en çok 6–7; bir bölümde ikiden çok yeni yer adı yok (Marcus).
- Çekince bir kez; açılan merak işaretli bir okumayla kapanır (Sokrates).
- `tts`'te tırnak yok, okunuş tts'te ("Odiseus" mu "Odisseus" mu: bir okunuş denemesi, Seneca usulü), bitiş ekranı son olay anının içinde açılır (süre − 20 ≤ son olay cümlesinin başı).
- `.gitignore` klasör açılırken kurulur (Seneca: imzalı adresler ve parça önbelleği commit'e girdi).
- Simge taraması, ilk seride listede olmayıp yakalananlar:
  - kalabalık + kürsü;
  - diz çöken figürün başı bel hizasında;
  - yetişkin–çocuk yakınlığı;
  - direk + ip = darağacı.
  
  Odysseia'da direğe bağlı adam (Sirenler) bu yüzden ayrı bir dikkat ister: ip, direk ve kol birleşimi haç ya da darağacı okunabilir. Siren Vazosu'nun kendi kompozisyonu güvenli bir başlangıç.
