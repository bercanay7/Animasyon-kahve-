# "Filozofların bedeli": beş bölüm tek video (derleme planı, 3 Aralık 2026)

Kullanıcının önerisi (3 Aralık): seri bitince beş bölüm tek parça hâlinde yayınlanır. Başkan kabul etti. Gerekçe ve kurallar aşağıda.

## Neden
- **TV izleyicisi:** uzun ve sakin videolar TV'de daha çok izleniyor (Mary Stuart %32 TV). Beş bölüm yaklaşık 40 dakika eder; bu, TV oturumu için uygun bir uzunluk.
- **Maliyet:** yeni seslendirme ve yeni çizim gerekmiyor; iş kurgu ve render.
- **Seri izleyicisi:** derleme serinin tek kapısı olur. Bölümleri tek tek bulamayan izleyici baştan sona izler.
- **Risk:** derleme, bölümlerin izlenmesini bir miktar emebilir. Bu yüzden her bölümün 7. gün ölçümü alındıktan sonra yayınlanır. Kanalın kendi videolarından derleme "yeniden kullanılmış içerik" sayılmaz. Yine de açıklamanın ilk satırı bunun serinin beş bölümü olduğunu söyler, yeni bir video gibi sunulmaz.

## Tarih
**28 Aralık 2026 pazartesi 18:00** (4 Aralık, kullanıcının önerisi, başkanın kararı: seri biter bitmez ve ilk haftası yılbaşı tatilinde; önce 4 Ocak, ondan önce 1 Ocak). Bedel: Marcus (29 Aralık) ve Aristoteles'in (1 Ocak) 7. gün pencereleri derlemeyle örtüşür; o iki ölçümde not edilir. Aristoteles'in 48. saati (27 Aralık) derlemeden önce alınır.

Takvim (3 Aralık, kullanıcının kararı): 9 Aralık *Dune Mesihi*, seri 13, 16, 19, 22 Aralık (Marcus), 25 Aralık Aristoteles, 28 Aralık derleme, 31 Aralık Stanford, 4 Ocak Lale, 7 Ocak ikinci seri (4 Aralık güncellemesi).

## Kurgu kuralları
1. **Kaynak.** Her bölüm depodaki kendi hattından yeniden render edilir (`filozoflar/<bölüm>/render.js`, `vo/`, `audio/`). Teslim mp4'leri depoda yok; render için gerekmez. Ses düzeyi beş bölümde aynı olmalı: −14 LUFS, −1 dBTP, birleşimde yeniden ölçülür.
2. **"Ekranda" cümleleri çıkar.** Her bölümün son cümlesi bir sonraki videoyu "ekranda" diye vaat ediyor; derlemede ekran yok. Bu cümle ile bitiş ekranı kuyruğu (son ~20 sn) gerçek duraklamada kesilir. Bir bölümün son soru cümlesi kalır.
3. **Bölümler arası geçiş.** Bölümler arasında 3–4 sn'lik bir levha konur: bölüm numarası, filozofun adı ve yayın başlığından türeyen kısa soru. Sessizlik ve müziğin söndüğü an kullanılır (levha ≤ 8 sn kuralı). Her bölümün kancası olduğu gibi kalır; bölümün açılış sorusu o kancadır.
4. **Açılış.** Yeni seslendirme yapılmaz; kredi harcanmaz. Videonun ilk 5 sn'si derlemenin kapağının vaadini karşılar. En yalın yol, Sokrates'in kancasıyla açmak ve kapağı ona göre kurmak. Derleme sohbeti daha güçlü bir açılış önerirse (ör. beş bedel anından birer saniyelik dizi, sessiz), merkez karar verir.
5. **Kapanış.** Aristoteles'in son sorusuyla biter. Bitiş ekranının büyük öğesi yeni serinin ilk bölümü olur (yayındaysa), değilse kanalın en güçlü videosu. İkinci öğe oynatma listesi.
6. **Bölüm damgaları.** Damga adları ikincil arama ifadeleriyle yazılır, ör. "Sokrates neden kaçmadı", "Epiktetos'un bacağı".
7. **Altyazı.** Beş SRT, kesimlere göre kaydırılıp birleştirilir. Damgadan sonra ilk satır denetlenir.
8. **Paketleme.**
   - Başlık: talep kontrolü yapılır (`araclar/talep/talep.py`; adaylar "stoacılık", "antik yunan filozofları", "felsefe tarihi"). Arama niyeti şunu ister: derli toplu, uzun bir anlatım arayan kişi.
   - Kapak: iki ayrı vaat, kapak sistemi aynen; "Test ve karşılaştır" ile denenir.
   - Açıklamanın ilk cümlesinde ana kelime geçer ve beş bölümün bağlantıları verilir.
9. **Hassasiyet.** Yeni çizim yok. Levhalar ve kapak simge taramasından geçer.
10. **Tahmin.** `analiz/tahminler.md`'ye yayından önce iki tahmin yazılır:
    - TV payı tek tek bölümlerin ortalamasından yüksek;
    - gösterim başına izlenme süresi, serinin en iyi bölümünden yüksek.

## Kim yapar
Merkez, Aristoteles main'e alındıktan sonra (en geç 21 Aralık) ayrı bir derleme sohbeti açar. **Aristoteles 3 Aralık'ta main'e alındı (5e9f954); beş bölümün hattı main'de.**
- Sohbetin dalı `filozof-derleme`, yazacağı tek yer `filozoflar/derleme/`.
- Teslim en geç 2 Ocak.
- Kullanıcıya kalan yalnız yükleme.
