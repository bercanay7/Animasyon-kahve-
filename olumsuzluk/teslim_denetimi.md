# Teslim denetimi: olumsuzluk

video: yok

| denetim | durum | neden |
|---|---|---|
| ilk_cumle | GEÇTİ | A01 «Bir salyangoz seni kovalıyor.»: 4 kelime, 1.76 sn (sınır ≤ 8 kelime, ≤ 3 sn) |
| ikinci_cumle | GEÇTİ | A02 «Dokunursa ölürsün. Dokunmazsa hiç ölmezsin. Ve o hiç durmaz.»: 9 kelime (sınır ≤ 10, varsayım) |
| tts_alt | UYARI | 15 segmentte tts ≠ alt; her biri düzeltilmiş ya da 'bilerek' (okunuş) olmalı: python3 araclar/analiz/tts_alt_denetim.py olumsuzluk/senaryo.json |
| kopru | GEÇTİ | kancadan hikâyeye köprü adayları: yok |
| erken_soyut | GEÇTİ | ilk iki dakikada soyut adaylar: yok (başkan 'olaya bağlı mı' diye bakar) |
| baslik_uzunluk | GEÇTİ | seçilen: «Ölümsüz Salyangoz: Sonsuza Dek Kim Olurdun?» 43 (≤ 45) |
| baslik_aday | UYARI | yayin.md'de 2 aday (öneri ≥ 10; adaylar uretim_plani.md'de olabilir) |
| kapak_baslik_tekrar | GEÇTİ | kapak yazıları başlıkla ortak kök taşımıyor |
| kelime_tuzagi | GEÇTİ | 5 metin (başlık 2, kapak yazısı 3), 2 desen |
| video_bicim | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| video_renk | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| ses_dili | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| youtube_boyut | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| loudness | ATLANDI | YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz) |
| srt_sira | GEÇTİ | olumsuzluk/olumsuzluk.tr.srt: 130 öbek, sıra ve süreler doğru |
| srt_bicim | KALDI | #104 44 kar. |
| srt_hiz | GEÇTİ | medyan 11.7 kar/sn |
| srt_metin | GEÇTİ | SRT metni senaryo 'alt' ile birebir |
| srt_ses | KALDI | 69/70 cümle sesle örtüşüyor (baş ±0.35 sn, öbek sesin sonundan önce kapanmaz); kayan: H01 baş +0.00 sn, son -0.41 sn |
| kapak kapak_A.jpg | GEÇTİ | 1280×720 JPG, 0.18 MB |
| kapak kapak_B.jpg | GEÇTİ | 1280×720 JPG, 0.21 MB |
| kapak kapak_C.jpg | GEÇTİ | 1280×720 JPG, 0.20 MB |
| kapak kapak_F.jpg | GEÇTİ | 1280×720 JPG, 0.18 MB |
| alt_bant | GEÇTİ | elle ölçüm: Fable E4 (önsöz imzası 'K. Č.' y≈935) düzeltildi: imza alt banttan yukarı alındı (RAPOR.md K4). Projede tam film alt_bant.js yok. |

**Sonuç: KALDI** · GEÇTİ 15 · KALDI 2 · UYARI 2 · ATLANDI 5
ATLANDI olanlar girdi verilince yeniden çalıştırılır; teslimden önce hepsi koşmuş olmalı.
