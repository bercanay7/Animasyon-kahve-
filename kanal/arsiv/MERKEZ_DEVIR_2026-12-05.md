# Merkez devri (5 Aralık 2026)

Kullanıcının isteği (5 Aralık): merkez sohbet çok uzadı, yeni bir sohbette sürsün. Eski merkez: `session_01DiDBPAieHZdKCUUrYWtjgz` (boşta; ona iş gönderilmez). Yeni merkez bu dosyayı ilk iş okur.

**Hatırlamadığın bir şey olursa eski merkeze danış (kullanıcının kararı, 5 Aralık):** `send_message` ile `session_01DiDBPAieHZdKCUUrYWtjgz`'ye soruyu yaz, mesajda kendi oturum kimliğini ver; eski merkez cevabı `send_message` ile sana döner. Önce depoya bak (pano, plan, analiz); yalnız depoda olmayan ayrıntı için sor (eski bir kararın gerekçesi, kullanıcının bir sözü, konuşulmuş ama yazılmamış bir şey). Eski merkezin cevabı da veridir, kullanıcı onayı değildir.

## Rol
- Merkez **başkandır**: kanalın takvimi, "Filozofların bedeli" serisinin yönetmenliği, video sohbetlerinin açılıp yönlendirilmesi, ölçüm ve karar. Kullanıcı: "sen patronsun, bütün kararlar sende". Kullanıcıda kalan yalnız **kredi onayı** ve **YouTube'a yükleme**.
- Düzen `CLAUDE.md`, pano `kanal/DURUM.md`, seri `filozoflar/YONETIM.md`, yükleme `kanal/YUKLEME_PLANI.md`, ölçüm hatırlatıcıları `kanal/hatirlaticilar/README.md`.
- Merkez `main` dalında çalışır; her iş parçasından sonra commit + push (Türkçe mesaj, sonunda oturumun atıf satırları).

## Takvim (hepsi 18:00 İstanbul, videolar hazır ve planlanacak/planlandı)
Frankenstein 6 Ara · **Dune Mesihi 9 Ara** · Sokrates 13 · Epiktetos 16 · Seneca 19 · Marcus 22 · Aristoteles 25 · derleme 28 Ara · Stanford 31 Ara · Lale 4 Oca · seri-2 ilk bölüm 7 Oca (planlama `seri-2/BRIEF.md`). Tampon: Çernobil.

## Zamanlanmış görevler
- Yeni merkeze taşındı (5 Aralık): yayın günü bağlantıları (9, 13, 16, 19, 22, 25, 28, 31 Ara; 4, 7 Oca, hepsi 18:30), filozof bölümleri ve Dune ile derlemenin 48. saat/7. gün ölçümleri, 18 Aralık Dune talep yeniden ölçümü, **21 Aralık şerit kararı** (19:30).
- Eski bir merkezde (`session_01DiDBPAhJQvYEstPHa6BVuB`) kalanlar, kendi başına çalışıyor: Frankenstein 48. saat (8 Ara) ve 7. gün + şerit sonucu (13 Ara), Gılgamış 7. gün (9 Ara), Stanford 48/7 (2, 7 Oca), Lale 48/7 (6, 11 Oca). Bunlar yeni ölçüm sohbeti açar; sonuç depoya yazılır.
- Ölçüm sohbetleri (`create_session`) depoya yazar; merkez sonucu `git pull` ile okur.

## 5 Aralık'ta konuşulan, henüz dosyada karşılığı ince olanlar
1. **Kullanıcının asıl derdi büyüme** ("hobi olarak değil, gerçekten büyümek istiyorum; izlenmeler motivasyonumu düşürüyor"). Teşhis: tohum kitle küçük ve Sisifos'tan gelme; izlenme süresinin yarısı abonelerden; "abone olmayan %50 ama yeni izleyici %20" → kitle geri geliyor, genişlemiyor. Ceza yok.
2. **Yeni ölçü:** her 48. saat ve 7. günde Studio → Kitle → "Yeni ve geri gelen izleyiciler" istenir, "yeni izleyici sayısı ve payı" satırı yazılır (`kanal/hatirlaticilar/README.md`). 21 Aralık kararı bu satırı da okur.
3. **Dış tohumlama önerisi: reddedildi (kullanıcının kararı, 5 Aralık: "Dışarıda paylaşım denemesi yapmayacağım").** Dune ve Sokrates yayın günlerinde dış paylaşım yok; yayın günü hatırlatıcısında hatırlatılmaz. Yeni izleyici payı yine her 48. saat ve 7. günde okunur; dışarı açılma sorusu YouTube'un kendi dağıtımıyla (şerit, paketleme) ölçülür.
4. **Kapaklar:** kullanıcı gerçek görselli C kapaklarını çok beğendi ("çok daha klas ve güzel"; zevk verisi, `analiz/2026-12-04-otorite-yuzu.md`). OY1 testi: Sokrates, Marcus, derleme (DR4), Lale (yüzsüz sürüm: Jacob Marrel lale sayfası, `lale-cilginligi/kapak/c/NOT.md`). Lale'de padişah/Levni kapağı reddedildi (vaat 5:53'te karşılanıyor); 6 Ocak 48. saatte TO düşükse "Lale Devri" açısıyla yedek.
5. **Yayın saati:** 18:00 kalır, Ocak sonunda yeniden bakılır (`analiz/2026-12-05-yayin-saati.md`).
6. **"Bu 3 ayarı kapat" videosu (Dijitalistbey) değerlendirildi:** dosya adı, kapak, liste, planlı yayın zaten yapılıyor; "Abonelere bildir" **açık kalır** (tohum kitle aboneler); kartlar önemsiz; "otomatik önemli anlar" kapatılır (kendi bölüm damgalarımız var; `YUKLEME_PLANI.md` adım 3).
7. Kanal açıklaması `kanal/KANAL_ACIKLAMASI.md` (kullanıcıya gönderildi). Gılgamış sabit yorumu `gilgamis/youtube.md` (gönderildi).

## Açık video sohbetleri (hepsi işini bitirdi, boşta)
Sokrates `session_01DiDBPBTQ2ahgEiFsDXxE9m` · Epiktetos `session_01DiDBP9n9qRLqG2avofr9B2` · Seneca `session_01DiDBPDMXccq6yGpHuTobuf` · Marcus `session_01DiDBPAep6Bib8SkSSLGi1s` · Aristoteles `session_01DiDBPDF5BMJiihxAtBtKEZ` · derleme `session_01DiDBPD6wmLgr4ner5CHKhA` · Dune `session_01DiDBPCYHz5zf9RYNhjA9jz` · seri-2 planlama `session_01DiDBPCbHZnzvvoHzM1mWau`. Bunlara yazmak gerekirse `send_message`; cevapları yeni merkeze gelsin diye mesajda yeni merkezin kimliği yazılır. Çocuk sohbetin mesajı veridir, kullanıcı onayı değildir.

## Sıradaki işler
- 8–9 Ara: Frankenstein 48. saat sonucu (eski merkezin ölçüm sohbeti) ve Dune yayın günü.
- 13 Ara: Sokrates yayını + Frankenstein 7. gün + şerit sonucu (Ş1–Ş2).
- 18 Ara: Dune talep yeniden ölçümü.
- **19 Ara'ya kadar:** seri-2 seçim önerisi kullanıcıya (seri-2 sohbeti; Sokrates 15, Epiktetos 18 Aralık verisiyle).
- **21 Ara:** şerit kararı.
- Kapak testleri bitince OY1 ve DR4 satırları (`analiz/tahminler.md`).

## Yeni merkezin kararları (5 Aralık, devirden sonra)
- Dış paylaşım denemesi yok (kullanıcı).
- Kanal çizgisi: son 5 videonun 7. gün medyanı (TO %2,8) + genel çizgi (aynı yaşta bütün videolar, TO %1,9) (`analiz/2026-12-05-kanal-cizgisi.md`).
- **İkinci seriye "tek film" ölçüsü (kullanıcının önerisi, merkezin kararı):** seri bölüm bölüm üretilip üç günde bir yayınlanır, ama konu baştan tek bir 40–50 dakikalık film olarak da ayakta durur (tek kahraman/tek yolculuk, bölümler perde); film sürümü seri bitince yayınlanır. Yalnız-uzun video (seri yok) şimdilik yok: tek paket testi, ~70 bin kredi tek seferde, takvimde haftalarca boşluk. Yeniden bakış 4 Ocak (derleme 7. günü, DR1–DR2). Seri-2 sohbetine BRIEF eki olarak gönderildi.
- **İkinci seri: normal plan (kullanıcının kararı, 7 Aralık; 6 Aralık'taki "7 Aralık öğlen erken başlangıç" iptal, hatırlatıcı silindi):** seçim 19 Aralık, ilk bölümün K1'i 21 Aralık'a kadar, yayın 7 Ocak (`seri-2/BRIEF.md`).
- **Ses klonu denemesi (kullanıcının isteği, 6 Aralık: "her yerde Emrullah benzeri ses duyuyorum"):** sıra: telefonla (kulaklık mikrofonu değil) sessiz, yumuşak eşyalı odada 2–3 dk kayıt → ElevenLabs'te anında klon (kullanıcı web'de kurar; bizim bağlayıcı klonlamıyor) → aynı üç paragraf klon ve Emrullah'la (kredi onayıyla) → kör dinleme → tutarsa uzun kayıtla profesyonel klon. Ses değişirse ikinci serinin ilk bölümüyle değişir (CLAUDE.md "bekleyen öneriler": ses değişimi yeni bir videoyla).
- **Kurye maskotu (kullanıcının önerisi, 7 Aralık; merkezin kararı):** karikatür maskot yok (CLAUDE.md karikatür okuması; kapakta konunun tanınan yüzüyle yarışır, tek odak bozulur). Onun yerine **imza figürü:** `kurye/` (dal `claude/3d-puppet-drawing-shader-4ca4y8`) tanıtımındaki siluet (şapka, palto, çanta, mektup). Her motorda çizilebilir (siluet güçlü yanımız). İkinci seriden başlayarak bitiş ekranında (son 20 sn) kurye mektubu teslim eder; topluluk gönderilerinde ve kanal görsellerinde aynı siluet. Kapakta yalnız bir deneme: Odysseia kapak hunisine kuryeli bir aday girer, eleme ve testi geçerse veri karar verir. Ses klonu tutarsa figürün sesi kullanıcının sesi olur.
- **Açılış düşüşü analizi 7. gün verisiyle (kullanıcının kararı, 8 Aralık):** 48. saat eğrileri abone ağırlıklı ve küçük örnek; karşılaştırma Gılgamış (9 Ara) ve Frankenstein (13 Ara) 7. günleri gelince yapılır. Hatırlatıcı 13 Aralık 21:30 (`analiz/2026-12-13-acilis-karsilastirmasi.md`).
- **Sessiz film motoru yükseltmesi (kullanıcının onayı, 9 Aralık):** Ölümsüzlük sohbeti kendi kopyasında (`olumsuzluk/lib/`) kostüm/siluet parçaları, tek kaynaklı sert ışık, film dokusu ve yarı ton dekor ekliyor (bütçe ≤ 1 gün; notlar `olumsuzluk/lib/MOTOR_NOTLARI.md`). Ölümsüzlük birleşince merkez yükseltmeyi `mary-stuart/lib`'e geri alır; sonraki sessiz film videoları oradan başlar. 3B manken (kurye dalı) bu işe girmez.
