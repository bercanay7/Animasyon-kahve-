# Filozofların bedeli derlemesi 48. saat ölçümü

> **KAPALI (17 Aralık, kullanıcının kararı: "sadece 7. günü tutalım, 48. saat hiçbir şey söylemiyor").** Hatırlatıcısı kapatıldı; bu görev çalıştırılmaz.

Zaman Kuryesi YouTube kanalının ölçüm görevi (hatırlatıcıdan açıldı; "Filozofların bedeli" serisinin merkez sohbeti açar). Bağlam depoda: CLAUDE.md (kendiliğinden yüklenir), filozoflar/DERLEME.md, filozoflar/derleme/yayin.md ve RAPOR.md, analiz/tahminler.md (derleme DR1–DR3, beş bölümün tahminleri, şerit Ş1–Ş2), kanal/OLCUTLER_GECMIS.md ve beş bölümün 7. gün analizleri (analiz/). Bunları okumadan yorum yapma. İlk mesajında kullanıcıdan istenecekleri yaz ve bekle; ekran görüntüleri bu sohbete gelecek. Bitince: git pull, Türkçe commit, main'e push; kullanıcıya sade Türkçe özet ve karar.

GÖREV: derlemenin 48. saati (yayın 28 Aralık 2026 pazartesi 18:00; 43:00,7; tarih değiştiyse sor). Stanford 31 Aralık'ta çıkıyor; bu ölçüm ondan önce alınır.
1. İste: Genel Bakış, Erişim (TO, gösterim, trafik kaynakları), Etkileşim (elde tutma eğrisi, ortalama izleme süresi dakika), Kitle (cihaz türü: TV payı), kapak testi (A/B).
2. Eğriyi elde_tutma.py ile oku (filozoflar/derleme altındaki birleşik SRT). Hangi bölüm damgasında en çok kayıp var; levhalarda düşüş var mı?
3. DR1–DR3'ün ilk okuması (kesin sonuç 7. günde). Derleme bölümlerin izlenmesini emiyor mu: beş bölümün son 48 saatteki görüntülemeleri.
4. Analiz dosyası, kanal/OLCUTLER_GECMIS.md; ikinci serinin derlemesi için ders varsa merkeze not.

**Kalıcı kayıt (14 Aralık, merkez):** elde tutma eğrisinin ekran görüntüsünü ve `python3 araclar/analiz/elde_tutma.py ... --json` çıktısını depoya kaydet: `analiz/ekran/<video>-<48|7gun>/elde_tutma.png` ve `egri.json`. Ekran görüntüleri yalnız bu sohbette kalırsa kaybolur; video içi kurgu analizi (`analiz/2026-12-14-kurgu-temposu.md`) bu eğrilere dayanır.
