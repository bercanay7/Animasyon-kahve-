# Pazar analizi: her hafta kanalın bütünü

**Kullanıcının kararı (23 Aralık 2026):** "Haftalık video bazında yapıyorduk; bundan sonra her pazar genel analiz yapalım." Ayrı ayrı 7. gün ölçümü kalktı; o hafta 7. gününü dolduran videolar bu analizin içinde bir satırdır. Her pazar 10:42'de merkez sohbetinde kendiliğinden başlar.

## Soru
Kanal bu hafta büyüdü mü, neden, ve gelecek hafta neyi **bir tane** değiştirelim? Tablo bunun kanıtıdır, kendisi sonuç değildir.

## Veri (sırayla dene)
1. Windsor.ai, bağlayıcı `youtube`, hesap 59361 (ücretsiz planda tek hesap bağlı olmalı; fazlası varsa okuma durur ve gelen sayılar gerçek değildir).
2. Olmazsa kullanıcıdan tek seferde Studio ekranları: Analytics → Genel bakış, İçerik, Kitle (son 7 gün) ve Gelişmiş mod video tablosu.
- YouTube son iki günü geç doldurur: hafta cumartesiden cumaya alınır, önceki haftayla ve son dört haftanın ortalamasıyla karşılaştırılır.
- Okunamayan sayı boş bırakılır, tahmin edilmez.

## Neye bakılır
| Başlık | Ölçü |
|---|---|
| Kanal | görüntüleme, izlenme süresi, gösterim, tıklama oranı, net abone |
| Kitle | yeni ve geri dönen izleyici; Shorts'tan uzun videoya geçen var mı |
| Kaynak | göz atma, önerilen, arama, Shorts akışı; hangisi büyüdü |
| Uzun videolar | haftayı taşıyan ilk beş video (eskiler dahil); 7. gününü dolduranlar, son 5 videonun medyanıyla (`OLCUT_CIZGISI.md`) |
| Shorts | görüntüleme, "izlemeye devam eden" yüzdesi, denenen açılış yöntemi |
| Tahminler | `analiz/tahminler.md`'de günü gelen satırlar: tuttu, tutmadı, okunamadı |

## Okuma kuralları
- Haftalık sayılar küçük: tek videonun yaptığı sıçrama kanalın büyümesi sayılmaz, adı yazılır. Birkaç puanlık fark yok sayılır.
- Uzun video ile Shorts toplanmaz, ayrı okunur.
- Neden kesin değilse "belki" denir ve onu sınayacak şey yazılır.

## Çıktı
- `analiz/YYYY-AA-GG-pazar.md`: tablo, okuma, tek öneri; bir önceki pazarın önerisi işe yaradı mı. Tahminler ve ölçüt çizgisi güncellenir, commit ve push.
- Kullanıcıya kısa mesaj: üç cümlelik sonuç, küçük tablo, bir öneri. Studio'da hiçbir şey değiştirilmez; öneriyi uygulamak kullanıcının kararıdır.
