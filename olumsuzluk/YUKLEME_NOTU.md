# Ölümsüzlük (salyangoz): Studio yükleme notu

**Tür:** uzun video (Short değil), 8:34, 1920×1080, 30 fps.
**Yayın:** Planla → **11 Aralık 2026 cuma, 18:00 (Türkiye saati, GMT+3)**. "Abonelere bildir" açık.
Ön koşul: Dune Mesihi'nin 48. saat ekran görüntüleri 17:30'da alınır; bu planlı yüklemeyi etkilemez.

## Dosyalar
Video dosyaları GitHub'ın 100 MB dosya sınırı yüzünden `main`'de değil, ayrı bir dalda: **`teslim-olumsuzluk`**.

```bash
git fetch origin teslim-olumsuzluk
git checkout origin/teslim-olumsuzluk -- teslim/
```

| Ne | Yol (`teslim-olumsuzluk` dalında) | Not |
|---|---|---|
| **YouTube kopyası (yüklenecek)** | `teslim/olumsuz_salyangoz.mp4.part-aa` … `-ae` | H.264, ~388 MB, parçalara bölündü. Birleştir: `cat teslim/olumsuz_salyangoz.mp4.part-* > olumsuz_salyangoz.mp4`, sonra `sha256sum -c teslim/olumsuz_salyangoz.mp4.sha256` |
| Yedek (küçük) | `teslim/olumsuzluk_telefon.mp4` | H.265, ~71 MB, tek dosya. Yalnız büyük dosya birleşmezse yüklenir |

Bu dosyalar `main`'de (yol depo köküne göre):
- Altyazı: `olumsuzluk/olumsuzluk.tr.srt` (Türkçe)
- Küçük resim: `olumsuzluk/kapak/kapak_B.jpg`
- Kapak testi ("Test ve karşılaştır"): `kapak_B.jpg`, `kapak_C.jpg`, `kapak_F.jpg` (aynı klasör). A kullanılmaz.

## Başlık
Ölümsüz Salyangoz: Sonsuza Dek Kim Olurdun?

## Açıklama (aynen yapıştır)
```
Ölümsüz salyangoz düşünce deneyini Karel Čapek'in 1922 tarihli oyunu Makropulos Olayı ile okuyoruz: 337 yaşındaki bir kadın, ve ölümsüzlüğün ondan aldığı şey. Ölümsüz olmak bir lütuf mu, bir lanet mi? Elina Makropulos'un hikâyesi ve filozof Bernard Williams'ın cevabı.

Bu videoda bir intihar anlatılıyor. Kendini tehlikede hissediyorsan 112'yi ara.

Bölümler:
0:00 Ölümsüz salyangoz
0:27 Prag, 1601: "Önce kızında dene"
1:21 337 yıl, altı ad
2:14 Aynanın önünde
3:18 Adı olmayan şey
4:15 Neden geri geldi?
4:47 Formül elden ele
6:29 Bernard Williams: ölümsüzlük neden lanet?
7:32 Salyangozun sonu

Kaynaklar:
- Karel Čapek, Věc Makropulos (1922). Alıntılar Çekçe özgünden kendi çevirimiz. Metin: Městská knihovna v Praze, 2018.
- Bernard Williams, "The Makropulos Case: Reflections on the Tedium of Immortality", Problems of the Self, Cambridge University Press, 1973, s. 82–100. Kapanış sözü: felix opportunitate mortis ("ölme fırsatını bulduğu için şanslı"; Williams bunu ölümsüz kadının aksine, sıradan ölümlüler için söyler).
- Ölümsüz salyangoz: internette dolaşan anonim bir düşünce deneyi; sonunu bir izleyicimiz anlattı.

Not: II. Rudolf sahnesi Čapek'in kurmacasıdır. Williams'ın ders sahnesi canlandırmadır.

Animasyon bu video için çizildi, müzik bu video için yazıldı. Anlatım: Zaman Kuryesi.
```

## Etiketler
ölümsüz salyangoz, ölümsüzlük, ölümsüz olmak, ölümsüz olmak mümkün mü, Makropulos Olayı, Karel Čapek, Bernard Williams, Elina Makropulos, felsefe, düşünce deneyi, ölüm korkusu, Zaman Kuryesi

## Ayarlar
- Oynatma listesi: **Kitapların Sorduğu Sorular**
- Dil: Türkçe · Kategori: Eğitim · Çocuklara yönelik değil
- Altyazı: `olumsuzluk.tr.srt` yükle (Türkçe)
- "Otomatik önemli anlar" (otomatik bölümler): kapalı
- Bitiş ekranı: Gılgamış videosu (anlatım "Gılgamış, ekranda" diyor) + "Kitapların Sorduğu Sorular" listesi. 13 Aralık'ta liste yerine Sokrates.
- Kartlar yok.

## Sabit yorum (yayından sonra)
Čapek oyununa 'komedi' dedi; ölümsüz kadının hikâyesini insanları avutmak için yazdığını söyledi. Sence 337. yılında ne kalırdı? Ölümsüzlüğü elinden kaçıran kralın hikâyesi: Gılgamış (bitiş ekranında).

Ayrıntı ve gerekçeler: `olumsuzluk/yayin.md`.
