# Teslim denetimi: sahmeran

video: sahmeran_youtube.mp4

| denetim | durum | neden |
|---|---|---|
| ilk_cumle | ATLANDI | senaryo.json boş |
| baslik_uzunluk | GEÇTİ | seçilen: «Şahmeran'ı Kimse Öldürmedi» 26 (≤ 45) |
| baslik_aday | UYARI | yayin.md'de 3 aday (öneri ≥ 10; adaylar uretim_plani.md'de olabilir) |
| kapak_baslik_tekrar | GEÇTİ | kapak yazıları başlıkla ortak kök taşımıyor |
| kelime_tuzagi | GEÇTİ | 5 metin (başlık 3, kapak yazısı 2), 2 desen |
| video_bicim | GEÇTİ | 1920×1080, 30 fps, H.264 + AAC |
| video_renk | GEÇTİ | BT.709 (primaries, transfer, matrix) |
| ses_dili | GEÇTİ | ses dili etiketi: tur (beklenen tur) |
| youtube_boyut | GEÇTİ | 383.8 MiB (≤ 400 MiB) |
| loudness | GEÇTİ | -14.4 LUFS (hedef -14 ± 0.5), gerçek tepe -2.1 dBTP (≤ -1) |
| donuk_plan | GEÇTİ | ≥ 1,5 sn donuk aralık yok, takılma yok (hareket medyanı 8.133) |
| srt_sira | GEÇTİ | sahmeran/sahmeran.tr.srt: 94 öbek, sıra ve süreler doğru |
| srt_bicim | GEÇTİ | ≤ 2 satır, ≤ 42 karakter |
| srt_hiz | UYARI | medyan 11.6 kar/sn; 17–21 arası: #84 18.4 |
| konusmasiz_ses | UYARI | en yüksek boşluk 4:07.3–4:20.4: +5.7 dB (kuyruk < 8 dB altı kalır, < 11 uyarı: bitiş ekranında gürültü/uğultu mu, kulakla dinle) |
| kapak kapak_A.jpg | GEÇTİ | 1280×720 JPG, 0.25 MB |
| kapak kapak_B.jpg | GEÇTİ | 1280×720 JPG, 0.26 MB |
| alt_bant | ATLANDI | projede tools/alt_bant.js yok (lale-cilginligi/tools/alt_bant.js kalıbı; film SHOTS/shotState/renderFrame vermeli) ve denetim.json'da elle ölçüm yok |

**Sonuç: GEÇTİ** · GEÇTİ 13 · UYARI 3 · ATLANDI 2
ATLANDI olanlar girdi verilince yeniden çalıştırılır; teslimden önce hepsi koşmuş olmalı.
