# Teslim denetimi: truva

video: /tmp/claude-0/s/168265060195/scratchpad/truva/teslim/truva_youtube.mp4

| denetim | durum | neden |
|---|---|---|
| ilk_cumle | GEÇTİ | A01 «Duydun mu?»: 2 kelime, 0.74 sn (sınır ≤ 8 kelime, ≤ 3 sn) |
| ikinci_cumle | GEÇTİ | A02 «Onlar da duydu. Sonra yeniden çektiler.»: 6 kelime (sınır ≤ 10, varsayım) |
| tts_alt | UYARI | 9 segmentte tts ≠ alt; her biri düzeltilmiş ya da 'bilerek' (okunuş) olmalı: python3 araclar/analiz/tts_alt_denetim.py truva/senaryo.json |
| kopru | UYARI | kancadan hikâyeye köprü adayları: N06 |
| erken_soyut | UYARI | ilk iki dakikada soyut adaylar: C06 (1:10) (başkan 'olaya bağlı mı' diye bakar) |
| baslik_uzunluk | GEÇTİ | seçilen: «Truva Atı'ndan Ses Geldi. Neden Durmadılar?» 43 (≤ 45) |
| baslik_aday | UYARI | yayin.md'de 3 aday (öneri ≥ 10; adaylar uretim_plani.md'de olabilir) |
| kapak_baslik_tekrar | GEÇTİ | kapak yazıları başlıkla ortak kök taşımıyor |
| kelime_tuzagi | GEÇTİ | 4 metin (başlık 3, kapak yazısı 1), 2 desen |
| video_bicim | GEÇTİ | 1920×1080, 30 fps, H.264 + AAC |
| video_renk | GEÇTİ | BT.709 (primaries, transfer, matrix) |
| ses_dili | GEÇTİ | ses dili etiketi: tur (beklenen tur) |
| youtube_boyut | GEÇTİ | 380.7 MiB (≤ 400 MiB) |
| loudness | GEÇTİ | -14.0 LUFS (hedef -14 ± 0.5), gerçek tepe -1.7 dBTP (≤ -1) |
| donuk_plan | UYARI | 3 donuk aralık (132.5–134.4 sn, 441.8–443.9 sn, 526.3–527.8 sn); 0 takılma []; karede bak |
| srt_sira | GEÇTİ | truva/truva.tr.srt: 180 öbek, sıra ve süreler doğru |
| srt_bicim | GEÇTİ | ≤ 2 satır, ≤ 42 karakter |
| srt_hiz | UYARI | medyan 11.9 kar/sn; 17–21 arası: #144 18.0 |
| srt_metin | GEÇTİ | SRT metni senaryo 'alt' ile birebir |
| srt_ses | GEÇTİ | 92/92 cümle sesle örtüşüyor (baş ±0.35 sn, öbek sesin sonundan önce kapanmaz) |
| konusmasiz_ses | GEÇTİ | kuyruk 8:38.9–8:51.0: anlatımın 11.5 dB altında (kuyruk < 8 dB altı kalır, < 11 uyarı: bitiş ekranında gürültü/uğultu mu, kulakla dinle) |
| kapak kapak_A.jpg | GEÇTİ | 1280×720 JPG, 0.34 MB |
| kapak kapak_B.jpg | GEÇTİ | 1280×720 JPG, 0.18 MB |
| alt_bant | GEÇTİ | elle ölçüm: son dosyadan altı yazılı kare ölçüldü (YANACAK, NE OLDUYSA ANLATACAĞIM, DELİRDİNİZ Mİ, düşen PRIAMVS harfleri, dört çentik, boş şerit): yazıların orta çizgisi y ≤ 860 |

**Sonuç: GEÇTİ** · GEÇTİ 18 · UYARI 6
