# Hatırlatıcı görevleri

> **22 Aralık 2026 (kullanıcının kararı): bütün yayın günü ve ölçüm hatırlatıcıları kapalı; günleri kullanıcı kendisi takip ediyor.** Aşağıdaki kurulum düzeni yalnız kullanıcı yeniden isterse geçerlidir. Görev dosyaları ölçüm sohbeti açılırken hâlâ kullanılır.

Her dosya bir ölçüm görevidir. Zamanlanmış görev (hatırlatıcı) ana Zaman Kuryesi oturumuna gelir; o oturum dosyayı okur ve görevi **depoya bağlı yeni bir oturumda** başlatır:
`create_session(source_url="https://github.com/bercanay7/Animasyon-kahve-", title=<dosyanın başlığı>, prompt=<dosyanın içeriği>)`, ardından kullanıcıya telefon bildirimi.

Neden böyle (27 Kasım 2026): hatırlatıcının kendi açtığı oturuma (create_new_session_on_fire) depo bağlanmıyor; okuyabiliyor ama main'e gönderemiyor (git proxy 403; Mary Stuart 7. gün yaması elle taşındı). create_session ile açılan ve depo kaynağı verilen oturum okuyup yazabiliyor (27 Kasım sınaması). Depo büyük: yeni oturumun açılması ~4 dk.

Yeni video için: buraya `NN-video-48.md` ve `NN-video-7.md` ekle, ana oturumdan aynı düzende hatırlatıcı kur.

## Yayın günü bağlantı hatırlatıcıları (4 Aralık, merkez)
Her yayın günü 18:30 İstanbul'da merkeze gelir (send_later): bir önceki videonun bitiş ekranı ve sabit yorumu yeni videoya, oynatma listesi, kapak testi açık mı. Günler: 9, 13, 16, 19, 22, 25 Aralık, 28 Aralık (derleme), 31 Aralık (Stanford), 4 Ocak (Lale), 7 Ocak (seri 2). 4 Aralık: derleme 28 Aralık'a alındı; derleme, Stanford ve Lale ölçüm hatırlatıcıları kaydırıldı. Aynı gün Aristoteles 7. gün ölçümü 1 Ocak 12:00'den 18:00'e alındı (diğerleriyle aynı saat).

## Yeni izleyici ölçüsü (5 Aralık, kullanıcının gözlemi)
Kullanıcı: "abone olmayanlar %50 ama yeni izleyiciler %20; YouTube dışarı açmıyor." Bundan sonra her 48. saat ve 7. gün ölçümünde kullanıcıdan **Analytics → Kitle → "Yeni ve geri gelen izleyiciler"** ekran görüntüsü de istenir; ölçüm notuna "yeni izleyici sayısı ve payı" satırı yazılır. Kanalın dışarı açılıp açılmadığının asıl ölçüsü bu (abone olmayan payı değil: geri gelen abone olmayanlar da oraya giriyor). Dune (9 Aralık) ve filozof bölümleri bu satırla karşılaştırılır; 21 Aralık şerit kararı da bu satırı okur.

## Kanal çizgisi (5 Aralık)
Her 7. gün ölçümü `analiz/2026-12-05-kanal-cizgisi.md` tablosuna satırını ekler, en eski satırı çıkarır, medyanı yeniden yazar; 48. saat notu videoyu 48. saat çizgisiyle karşılaştırır. Kapak ve başlık %1,8'le değil bu çizgiyle okunur.

## Eğri kaydı (14 Aralık)
Her 48. saat ve 7. gün ölçümünde elde tutma ekran görüntüsü ve `elde_tutma.py --json` çıktısı `analiz/ekran/<video>-<48|7gun>/` altına girer. Önceki ölçümlerin görüntüleri ölçüm sohbetlerinde kaldı, depoda yalnız Dorian, Dune, Ölümsüzlük var.


## 17 Aralık: yalnız 7. gün (kullanıcının kararı)
48. saat ölçümü kalktı; yeni videolara yalnız `NN-video-7.md` yazılır ve tek hatırlatıcı kurulur. Kapatılan 48. saat hatırlatıcıları: Seneca, Marcus, Aristoteles, derleme, Stanford, Lale, Theodora. Epiktetos'un 18 Aralık 22:35'teki 48. saat hatırlatıcısı da kapatıldı (Duete: "18'i kalsın" takvimin başlangıç tarihiydi). Yayın günü hatırlatıcıları 18:30'da, 7. gün ölçümleri yayından yedi gün sonra 18:00'de merkeze gelir. Stanford ve Lale'nin 7. gün hatırlatıcıları merkeze yeniden kuruldu (eskileri eski merkez oturumuna bağlıydı; Lale'nin eski hatırlatıcısı, 9 Ocak, kapatılamadı).

## 17 Aralık akşamı: Odysseia 1 Ocak'a çekildi
Yayın günü hatırlatıcısı 1 Ocak 18:30; 7. gün 8 Ocak 18:00 (`33-odysseia-7.md`); sesli animatik kapısı 23 Aralık (ayrı hatırlatıcı; Lale yayın günü hatırlatıcısından çıkarıldı).
