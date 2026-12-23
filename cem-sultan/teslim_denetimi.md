# Teslim denetimi: cem-sultan

video: ../cem/gonder/cem_sultan_youtube.mp4

| denetim | durum | neden |
|---|---|---|
| ilk_cumle | SAPMA | A01 «Cem Sultan hapisten çıkmasın diye, ağabeyi her yıl kırk beş bin altın ödüyor.»: 13 kelime, süre yok (timeline.js CUES) (sınır ≤ 8 kelime, ≤ 3 sn) · gerekçe: Kanca kör okuyucularla iki tur karşılaştırıldı; kapağın söylediği bilgiyi ilk cümlede veren uzun sürüm seçildi (KOR_OKUMA.md). |
| ikinci_cumle | GEÇTİ | A02 «Ağabeyi Osmanlı padişahı, İkinci Bayezid.»: 5 kelime (sınır ≤ 10, varsayım) |
| tts_alt | UYARI | 0 segmentte tts ≠ alt; her biri düzeltilmiş ya da 'bilerek' (okunuş) olmalı: python3 araclar/analiz/tts_alt_denetim.py cem-sultan/senaryo.json |
| kopru | GEÇTİ | kancadan hikâyeye köprü adayları: yok |
| erken_soyut | GEÇTİ | ilk iki dakikada soyut adaylar: yok (başkan 'olaya bağlı mı' diye bakar) |
| baslik_uzunluk | GEÇTİ | seçilen: «Cem Sultan 13 Yıl Neden Esir Kaldı?» 35 (≤ 45) |
| baslik_aday | UYARI | yayin.md'de 1 aday (öneri ≥ 10; adaylar uretim_plani.md'de olabilir) |
| kapak_baslik_tekrar | GEÇTİ | kapak yazıları başlıkla ortak kök taşımıyor |
| kelime_tuzagi | GEÇTİ | 2 metin (başlık 1, kapak yazısı 1), 2 desen |
| video_bicim | GEÇTİ | 1920×1080, 30 fps, H.264 + AAC |
| video_renk | GEÇTİ | BT.709 (primaries, transfer, matrix) |
| ses_dili | GEÇTİ | ses dili etiketi: tur (beklenen tur) |
| youtube_boyut | GEÇTİ | 386.4 MiB (≤ 400 MiB) |
| loudness | GEÇTİ | -14.1 LUFS (hedef -14 ± 0.5), gerçek tepe -1.5 dBTP (≤ -1) |
| donuk_plan | UYARI | 3 donuk aralık (273.0–274.7 sn, 399.8–401.3 sn, 644.2–646.0 sn); 4 takılma [275.4, 412.43, 490.57, 632.83]; karede bak |
| srt_sira | GEÇTİ | cem-sultan/cem_sultan.tr.srt: 171 öbek, sıra ve süreler doğru |
| srt_bicim | GEÇTİ | ≤ 2 satır, ≤ 42 karakter |
| srt_hiz | GEÇTİ | medyan 11.7 kar/sn |
| srt_metin | GEÇTİ | SRT metni senaryo 'alt' ile birebir |
| srt_ses | ATLANDI | timeline.js CUES yok: cümle zamanları bilinmiyor |
| konusmasiz_ses | KALDI | kuyruk 10:45.7–10:52.4: anlatımın 5.3 dB altında (kuyruk < 8 dB altı kalır, < 11 uyarı: bitiş ekranında gürültü/uğultu mu, kulakla dinle) |
| kapak kapak_A.jpg | GEÇTİ | 1280×720 JPG, 0.31 MB |
| kapak kapak_B_bej.jpg | GEÇTİ | 1280×720 JPG, 0.34 MB |
| alt_bant | GEÇTİ | elle ölçüm: Ekran yazılarının orta çizgisi y ≤ 880; film/*.py içindeki yazi() çağrıları tarandı |

**Sonuç: KALDI** · GEÇTİ 18 · KALDI 1 · UYARI 3 · ATLANDI 1 · SAPMA 1
ATLANDI olanlar girdi verilince yeniden çalıştırılır; teslimden önce hepsi koşmuş olmalı.
