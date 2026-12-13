# Teslim denetimi: biyografi/theodora

video: yok

| denetim | durum | neden |
|---|---|---|
| ilk_cumle | GEÇTİ | A01 «Şehir beş gündür yanıyor.»: 4 kelime, 1.68 sn (sınır ≤ 8 kelime, ≤ 3 sn) |
| ikinci_cumle | GEÇTİ | A02 «İmparatorun gemileri hazır.»: 3 kelime (sınır ≤ 10, varsayım) |
| tts_alt | UYARI | 34 segmentte tts ≠ alt; her biri düzeltilmiş ya da 'bilerek' (okunuş) olmalı: python3 araclar/analiz/tts_alt_denetim.py biyografi/theodora/senaryo.json |
| kopru | GEÇTİ | kancadan hikâyeye köprü adayları: yok |
| erken_soyut | UYARI | ilk iki dakikada soyut adaylar: C03 (1:27), C05 (1:36), D01 (1:55) (başkan 'olaya bağlı mı' diye bakar) |
| baslik_uzunluk | GEÇTİ | seçilen: «532'de Ayasofya Yandı, Bedeli Hipodrom Ödedi» 44 (≤ 45) |
| baslik_aday | GEÇTİ | yayin.md'de 16 aday (öneri ≥ 10; adaylar uretim_plani.md'de olabilir) |
| kapak_baslik_tekrar | GEÇTİ | kapak yazıları başlıkla ortak kök taşımıyor |
| kelime_tuzagi | GEÇTİ | 18 metin (başlık 16, kapak yazısı 2), 2 desen |
| video_bicim | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| video_renk | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| ses_dili | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| youtube_boyut | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| loudness | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| srt_sira | GEÇTİ | biyografi/theodora/yayin/theodora.tr.srt: 172 öbek, sıra ve süreler doğru |
| srt_bicim | GEÇTİ | ≤ 2 satır, ≤ 42 karakter |
| srt_hiz | GEÇTİ | medyan 12.3 kar/sn |
| srt_metin | GEÇTİ | SRT metni senaryo 'alt' ile birebir |
| srt_ses | GEÇTİ | 107/107 cümle sesle örtüşüyor (baş ±0.35 sn, öbek sesin sonundan önce kapanmaz) |
| kapak kapak_A.jpg | GEÇTİ | 1280×720 JPG, 0.12 MB |
| kapak kapak_B.jpg | GEÇTİ | 1280×720 JPG, 0.08 MB |
| alt_bant | GEÇTİ | elle ölçüm: Carbon teslim taramasının alt bant iddiası y ölçümüyle yanlış (836 ve ≈850; sınır 880), geriye_bakis.md. Projede tam film alt_bant.js yok. |

**Sonuç: GEÇTİ** · GEÇTİ 15 · UYARI 2 · ATLANDI 5
ATLANDI olanlar girdi verilince yeniden çalıştırılır; teslimden önce hepsi koşmuş olmalı.
