# Yükleme planı: 9 Aralık – 2 Ocak (merkez, 4 Aralık 2026; aynı gün derleme 28 Aralık'a alındı)

Kullanıcının isteği (4 Aralık): bekleyen dokuz videonun YouTube Studio'daki yükleme ve planlama işi, kullanıcının bilgisayarındaki tarayıcıdan bir Claude oturumuyla yapılsın. Bu dosya o oturumun iş emridir. Her videonun ayrıntısı kendi `yayin.md`'sinde (başlık, açıklama, etiketler, ayarlar, kapak testi); burada yalnız sıra, dosyalar ve güvenlik kuralları var.

## Güvenlik kuralları (esnemez)
1. **Hiçbir video "Herkese açık / şimdi yayınla" yapılmaz.** Görünürlük her zaman **Planla**: aşağıdaki tarih, 18:00, saat dilimi İstanbul (GMT+3). Planlama ekranından çıkmadan tarih ve saat bir kez daha okunur.
2. **Google girişini kullanıcı yapar.** Oturum şifre yazmaz, iki adımlı doğrulamaya dokunmaz.
3. **Yalnız bu listedeki videolara dokunulur.** Kanaldaki yayımlanmış videolar, oynatma listeleri ve kanal ayarları değiştirilmez. Bitiş ekranı ve sabit yorum bağlantıları yayın günlerinde yapılır (aşağıda).
4. **Emin olunmayan her adımda durulur ve kullanıcıya sorulur.** Studio arayüzü beklenenden farklıysa tahminle tıklanmaz.
5. **Her video bitince kullanıcıya bir satır rapor verilir:** planlanan tarih ve saat, kapak testi açıldı mı, altyazı yüklendi mi.
6. Kapak testi ("Test ve karşılaştır") yalnız masaüstü Studio'da var. Açılamazsa ilk kapak küçük resim olur, durum rapora yazılır.

## Dosyalar
Videolar depoda yok (`*.mp4` git dışı). Kullanıcının bilgisayarında, telefondan indirdiği ya da Drive arşivindeki **YouTube kopyası** kullanılır. Telefon kopyası yüklenmez; Lale'de büyük dosya inmediyse yedek olarak yüklenebilir. Kapak, SRT ve metinler depoda: kullanıcının bilgisayarındaki `ZamanKuryesi` klonu önce `git pull` ile güncellenir.

## Sıra
| # | Video | Planla (18:00) | Yüklenecek video | Kapaklar (ilk = küçük resim; sonrakiler testte) | Altyazı | Metinler |
|---|---|---|---|---|---|---|
| 1 | Dune Mesihi | **9 Aralık 2026** | `dune_mesihi_ozet.mp4` | `dune-mesihi/kapak/` (yayin.md §6: A, F, **G** — 8 Aralık: B yerine G) | `dune-mesihi/dune_mesihi.tr.srt` | `dune-mesihi/yayin.md` §2–5 |
| 1b | Ölümsüzlük (salyangoz) | **11 Aralık** (10 Aralık'ta tampondan alındı) | `olumsuz_salyangoz.mp4` | `olumsuzluk/kapak/kapak_B.jpg`, `kapak_C.jpg`, `kapak_F.jpg` | `olumsuzluk/olumsuzluk.tr.srt` | `olumsuzluk/yayin.md` |
| 2 | Sokrates | **13 Aralık** | `sokrates-hikayesi.mp4` | `filozoflar/sokrates/kapak/A.jpg`, `B.jpg`, **`C2.jpg`** (8 Aralık: C yerine) | `sokrates.tr.srt` | `filozoflar/sokrates/youtube.md` + `yayin.md` |
| 3 | Epiktetos | **16 Aralık** | `epiktetos-kimdir.mp4` | `filozoflar/epiktetos/kapak/A.jpg`, `B.jpg` | klasördeki `.tr.srt` | `filozoflar/epiktetos/youtube.md` + `yayin.md` |
| 4 | Seneca | **19 Aralık** | `seneca-kimdir.mp4` | `filozoflar/seneca/kapak/A.jpg`, `B.jpg` | klasördeki `.tr.srt` | `filozoflar/seneca/youtube.md` + `yayin.md` |
| 5 | Marcus Aurelius | **22 Aralık** | `marcus-aurelius-kimdir.mp4` (**4 Aralık yamalı yeni dosya**; eskisi yüklenmez) | `filozoflar/marcus/kapak/A.jpg`, `B.jpg`, `C.jpg` | `marcus.tr.srt` (yeni) | `filozoflar/marcus/youtube.md` + `yayin.md` |
| 6 | Aristoteles | **25 Aralık** | `aristoteles-kimdir.mp4` | `filozoflar/aristoteles/kapak/adaylar/B_azat.jpg`, `A_ikinci.jpg`, `H_okul.jpg` | klasördeki `.tr.srt` | `filozoflar/aristoteles/youtube.md` + `yayin.md` |
| 7 | Filozofların bedeli: derleme | **28 Aralık** | `filozoflarin-hayati.mp4` | `filozoflar/derleme/kapak/A.jpg`, `B.jpg`, `C.jpg` | klasördeki `.tr.srt` | `filozoflar/derleme/youtube.md` + `yayin.md` |
| 8 | Stanford Hapishane Deneyi | **31 Aralık** | `stanford_youtube.mp4` | `stanford/kapak/A.jpg`, `B.jpg` | klasördeki `.tr.srt` | `stanford/youtube.md` + `yayin.md` |
| 9 | Lale Çılgınlığı | **2 Ocak 2027** (11 Aralık: Studio'da bu tarih var, kullanıcı "2 Ocak kalsın" dedi) | `lale-cilginligi_youtube.mp4` | `lale-cilginligi/kapak/kapak_a.jpg`, `kapak_b.jpg`, `kapak_c.jpg` | klasördeki `.tr.srt` | `lale-cilginligi/youtube.md` + `yayin.md` |

Her video için adımlar (Studio → Oluştur → Video yükle):
1. Dosyayı seç. Yükleme sürerken başlığı ve açıklamayı `youtube.md`'den (yoksa `yayin.md` "Açıklama") **aynen** yapıştır. Açıklamadaki `(bağlantı)` ya da köşeli parantezli yer tutucular, hedef video henüz yayımlanmamışsa olduğu gibi kalır; yayın günü düzeltilir.
2. Küçük resim: tablodaki ilk kapak. Ardından "Test ve karşılaştır" ile öteki kapaklar.
3. Oynatma listesi ve ayarlar `yayin.md`'deki gibi: dil Türkçe, kategori Eğitim, çocuklara yönelik değil, etiketler, Türkçe altyazı dosyası. "Otomatik önemli anlar" (otomatik bölümler) kapalı: bölüm damgalarımızı açıklamaya kendimiz yazıyoruz. "Abonelere bildir" **açık kalır** (5 Aralık).
4. Bitiş ekranı ve kartlar: `yayin.md`'de tarif varsa yalnız **zaten yayımlanmış** videolara bağlanır. Planlanmış videoya bağlantı yayın gününe kalır.
5. Görünürlük: **Planla**, tablodaki tarih, 18:00. Kaydet. Raporla.

## Yayın günlerinde (planlamadan sonra; merkezin hatırlatıcıları da var)
- 9 Aralık: Frankenstein'ın bitiş ekranına Dune.
- 11 Aralık: Dune'un ikinci bitiş öğesi Ölümsüzlük; Dune'un 48. saati 17:30'da, Ölümsüzlük yayına girmeden alınır.
- 13 Aralık: Ölümsüzlük'ün ikinci bitiş öğesi Sokrates (Dune'unki Ölümsüzlük kalır); Ölümsüzlük'ün 48. saati 17:30'da, Sokrates'ten önce.
- 16, 19, 22, 25 Aralık: bir önceki filozof bölümünün bitiş ekranı ve sabit yorumu yeni bölüme.
- 28 Aralık: derlemeyi "Filozofların bedeli" listesine ekle; bitiş ekranı büyük öğe Sisifos.
- 31 Aralık: Stanford; 2 Ocak: Lale (bitiş ekranı video öğesi Stanford).
- 7 Ocak: derlemenin bitiş ekranı ikinci serinin ilk bölümüne.
