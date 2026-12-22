# GPT (Codex) ile yapılan işler: durum özeti

22 Aralık 2026'da, kullanıcının bağladığı Codex oturumundan **yalnız okunarak** çıkarıldı. Bilgi GPT'nin kendi beyanıdır; videolar henüz izlenmedi, dosyalar henüz indirilmedi. Dosyalar kullanıcının ChatGPT Library'sinde, depoda değil. **Kullanıcı (22 Aralık): "Hepsini yükledik."** Hangisinin yayında, hangisinin zamanlı olduğu ve tarihler henüz bilinmiyor; GPT sohbetlerinde tarih yok, Studio ekranı bekleniyor. `TAKVIM.md` buna göre güncellenecek.

| İş | Durum | Süre | Başlık | Açık kalan |
|---|---|---|---|---|
| **Şahmeran** (izleyici isteği, @rkserif) | bitti, 2. sürüm (20 Ara) | 5:52, 24 fps, −16,4 LUFS, Emrullah (4.619 kredi) | Şahmeran'ı Ele Veren Kimdi? | GPT'nin kendi notu 7/10: ölüm sahnesinde oyunculuk zayıf. Bağımsız denetim yok |
| **Arakne** | bitti; akıcılık düzeltmesi sırasında kota doldu, son sürümün tamamlandığı belirsiz | 4:50, 24 fps, Emrullah (3.880 kredi) | Athena Arakne'nin Dokumasını Neden Parçaladı? | Kareler ikişer tekrarlıydı (gerçekte 12 çizim/sn) |
| **Batman: Öldüren Şaka** | bitti (19 Ara) | 5:08, **12 fps**, −15,1 LUFS, Emrullah (6.040 kredi, döküm dahil) | Bruce Wayne Parasız Olsaydı Batman Olabilir miydi? | Karakter çizilmemiş, mekân ve nesne var; telif taraması yine de gerekir |
| **The Sandman** | V12 bitti (22 Ara) | 22:15, 30 fps, −15,6 LUFS, Emrullah | "Dostum" demek neden yüz yıl sürdü? | Kulakla dinlenmedi (özellikle 20:45–21:07). GPT "tanınabilir Morpheus" için kullanıcının yüklediği karakter etüdünü filmin tamamında kullanmış: **telifli tasarım kopyası riski, yayından önce bakılmalı** |
| **Mitolojiler belgeseli** | yarım | 101 sn'lik açılış V03 + 35:30'luk plan | Neden Farklı Mitolojiler Aynı Hikâyeleri Anlatıyor? | Uzun senaryonun ilk iki bölümü yazılırken kota doldu. Ses geçici ve ticari kullanımı sınırlı: yayında kullanılmaz |
| **Son Soru** (Asimov) | bitti; kaynaklar `video/son-soru-final` dalında | 3:46 | Evrenin Sonu Geri Alınabilir mi? | Video ve ses depoda yok |
| **Marcus paketi** | öneri (22 Ara) | – | Marcus Aurelius Kendini Nasıl Yönetiyordu? / kapak ROMA'YI YÖNETTİ | Studio'ya işlenmedi |
| **Aristoteles paketi** | öneri (20 ve 22 Ara) | – | Aristoteles Neden Atina'dan Kaçtı? / kapaklar SOKRATES KALDI, AYNI SUÇLAMA | Studio'ya işlenmedi. 20 Ara'da Studio'daki üçlü A/B/C testi başlamamıştı |
| **Logo revizyonu** | bitti (900 px logonun kontrastı artırıldı) | – | – | Kanala uygulanıp uygulanmadığı bilinmiyor |

Genel dersler: `URETIM_DENEYLERI.md`, `CODEX_ANTIGRAVITY_DENEYLERI.md`.

## Yayından önce her biri için
`teslim_denetimi.py`, simge taraması, telif bakışı, Neon ile sesli izleme. Hiçbiri kanalın kendi denetim kapısından geçmedi.

## Codex'e bağlanma
- `npm install --prefix <klasör> @openai/codex`; `CODEX_HOME=/root/.codex-zk` (/tmp altında olmaz, depoda olmaz); `codex login --device-auth`, kodu kullanıcı kendi tarayıcısında girer (ChatGPT → Ayarlar → Güvenlik'te cihaz koduyla giriş açık olmalı).
- Eski bulut sohbetleri: `codex agents --cloud` (tmux içinde), Enter ile aç, Ctrl+T ile dökümün tamamı. Okumak kota harcamaz. Listede Backspace siler, `a` arşivler: basılmaz.
- GPT'ye iş vermek ChatGPT kotasından gider; 22 Aralık'ta kota dolu, 26 Aralık gecesi açılıyor (araç 22:07 diyor, büyük olasılıkla UTC). Ortam sıfırlanınca giriş yeniden yapılır.
