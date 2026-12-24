# Pazar analizi: her hafta kanalın bütünü

**24 Aralık 2026 güncellemesi (Bercan):** Her yayınlanan uzun video ve Short için 48. saat ve 7. gün verisi ayrıca düzenli olarak Studio’dan otomatik çekilip [VIDEO_OLCUM_TAKIBI.md](VIDEO_OLCUM_TAKIBI.md) dosyasına işlenir. Bu, aşağıdaki 23 Aralık kararının ayrı video ölçümünü kaldıran kısmını günceller; toplu Pazar analizi ve yayın/kapak kararlarının kullanıcıya bırakılması aynen sürer. Pazar raporu hazırlanırken önce bu arşivi kullan; dönemleri eşitle, eksik veriyi tahmin etme. Studio erişimi varsa video ölçümü için kullanıcıdan ekran görüntüsü istemeye gerek yok.

**Kullanıcının kararı (23 Aralık 2026):** "Haftalık video bazında yapıyorduk; bundan sonra her pazar genel analiz yapalım." Ayrı ayrı 7. gün ölçümü kalktı; o hafta 7. gününü dolduran videolar bu analizin içinde bir satırdır. Her pazar 10:42'de merkez sohbetinde kendiliğinden başlar.

## Soru
Kanal bu hafta büyüdü mü, neden, ve gelecek hafta neyi **bir tane** değiştirelim? Tablo bunun kanıtıdır, kendisi sonuç değildir.

## Veri
Video ölçümlerinin tek kaynağı **[VIDEO_OLCUM_TAKIBI.md](VIDEO_OLCUM_TAKIBI.md)** (kullanıcı, 24 Aralık: "oradaki veriler güncel, son sürüm, oradan ölçüm takibi yapacağız"). Veriyi düzenli olarak GPT çekip bu dosyaya işler (kullanıcı, 24 Aralık); merkez yalnız okur, dosyaya sayı yazmaz. Pazar sabahı önce `git pull`, sonra bu dosya okunur; ekran görüntüsü beklenmez. Günü geçtiği hâlde satırı olmayan video varsa kullanıcıya tek satırla söylenir. Tahminler de (`analiz/tahminler.md`) bu dosyadaki 48. saat ve 7. gün satırıyla sınanır. Windsor'a ve hesap bağlamaya dönülmez.

Arşivde kanal geneli yok. Kullanıcı şu ekranları getirirse eklenir; gelmezse analiz onlarsız yapılır, eksik tek satırla söylenir:
1. Studio → Analytics → Genel bakış, son 7 gün
2. Aynı yerde İçerik, son 7 gün (trafik kaynakları görünsün)
3. Kitle, son 7 gün
4. Gelişmiş mod, video tablosu, son 7 gün
5. O hafta çıkan Shorts'ların "izlemeye devam eden" yüzdesi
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
