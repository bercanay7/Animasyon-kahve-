# "Filozofların bedeli": beş bölüm tek video (derleme planı, 3 Aralık 2026)

Kullanıcının önerisi (3 Aralık): seri bitince beş bölüm tek parça hâlinde yayınlanır. Başkan kabul etti. Gerekçe ve kurallar aşağıda.

## Neden
- **TV izleyicisi:** uzun ve sakin videolar TV'de daha çok izleniyor (Mary Stuart %32 TV). Beş bölüm yaklaşık 40 dakika eder; bu, TV oturumu için uygun bir uzunluk.
- **Maliyet:** yeni seslendirme ve yeni çizim gerekmiyor; iş kurgu ve render.
- **Seri izleyicisi:** derleme serinin tek kapısı olur. Bölümleri tek tek bulamayan izleyici baştan sona izler.
- **Risk:** derleme, bölümlerin izlenmesini bir miktar emebilir. Bu yüzden her bölümün 7. gün ölçümü alındıktan sonra yayınlanır. Kanalın kendi videolarından derleme "yeniden kullanılmış içerik" sayılmaz. Yine de açıklamanın ilk satırı bunun serinin beş bölümü olduğunu söyler, yeni bir video gibi sunulmaz.

## Tarih
**1 Ocak 2027 cuma 18:00.** Resmî tatil, TV izlemesi yüksek. Aristoteles'in 7. gün ölçümü 29 Aralık'ta alınmış olur.

Derleme takvimde ek yayın sayılır, dört günlük düzenin yerini almaz.

Seri sonrası takvim (merkezin kararı):

| Tarih | Yayın |
|---|---|
| 26 Aralık cumartesi | Stanford (tampon) |
| 30 Aralık çarşamba | Lale Çılgınlığı (tampon) |
| 1 Ocak cuma | Derleme |
| en erken 3 Ocak pazar | Yeni serinin ilk bölümü (`seri-2/BRIEF.md`) |

Çernobil, kullanıcının kararıyla belirsiz süre ertelendi.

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
Merkez, Aristoteles main'e alındıktan sonra (en geç 21 Aralık) ayrı bir derleme sohbeti açar.
- Sohbetin dalı `filozof-derleme`, yazacağı tek yer `filozoflar/derleme/`.
- Teslim en geç 30 Aralık.
- Kullanıcıya kalan yalnız yükleme.
