# Kanal çizgisi: kayan medyan (5 Aralık 2026)

Kullanıcının isteği (5 Aralık): "Kapakta hep kanal medyanı %1,8 alıyoruz, onu güncelleyelim; sana sürekli atıyorum."

## Neden değişti
Eski çizgi (`2026-11-17-kanal-ortalamasi.md`: TO %1,8, ort. %39,8, 0:30 %61) 17 Kasım'daki dokuz videonun **ömür boyu** değerlerinden. İki sorunu var:
- Sisifos dalgası, talep kontrolünden önceki videolar ve ömür boyu ile ilk hafta karışık. Bugünkü videolar başka bir havuzda yayına giriyor (haftalık gösterim 158 B → ~25 B).
- Talep kontrolünden beri beş videonun beşi de TO'da %1,8'in üstünde: eski çizgi her videoyu "iyi" gösteriyor, ayırt etmiyor.

## Yeni kural (merkezin kararı)
**Kanal çizgisi = son 5 uzun videonun 7. gün değerlerinin medyanı.** Her 7. gün ölçümünde ölçüm sohbeti tabloya yeni satırı ekler, en eski satır çıkar, medyan yeniden yazılır. Karşılaştırma aynı yaşla yapılır: 48. saat değeri 48. saat sütunuyla, 7. gün 7. günle. Studio'nun kendi "aynı yaştakilere göre" rengi (yeşil/gri) ikinci gösterge olarak notta kalır.

## Tablo (7. gün; Gılgamış 9 Aralık'ta 7. gün değeriyle güncellendi)
| Video | Yayın | Gösterim | TO | Ort. % | 0:30 | Görüntüleme |
|---|---|---|---|---|---|---|
| Ran | 17 Kas | 3,9 B | %2,8 | %37,8 | %63 | 466 |
| Mary Stuart | 20 Kas | 3,0 B | %2,4 | %36,6 | %70 | 225 |
| Narkissos | 24 Kas | 3,1 B | %2,9 | %48,8 | %66,5 | ~186 |
| Dorian Gray | 28 Kas | 5,1 B | %2,0 | %37,4 | %56 | 365 |
| Gılgamış | 2 Ara | 3,2 B | %3,2 | %40,5 | %62 (Studio %65) | ~121 (aktif izlenme) |
| **Medyan** | | **3,2 B** | **%2,8** | **%37,8** | **%63** | |

## 48. saat çizgisi (aynı beş video)
TO: Ran %3,0 · Mary %2,3 · Narkissos %2,8 · Dorian %1,5 · Gılgamış %3,0 → **medyan %2,8**. Gösterim: 2,2 / 2,2 / 2,4 / 3,9 / 1,8 B → **2,2 B**.

## Okuma
- Kapak/başlık artık **%2,8'e** göre okunur: %2,8 altı "kanalın şu anki düzeyinin altı", üstü "üstü". Dorian'ın %2,0'ı eski çizgiyle "iyi", yeni çizgiyle "zayıf" çıkar; doğrusu bu.
- Gösterimin medyanı 3,1 B: darboğaz hâlâ gösterim, TO değil (CLAUDE.md teşhisi).
- Uyarı: beş video küçük örneklem; ±0,3 puanlık TO farkı gürültü sayılır.

## Genel çizgi (kullanıcının sorusu üzerine, 5 Aralık)
Bütün uzun videolar, **aynı yaşta** (7. gün; Milton 5., İkaros 3. gün, Kafka 48. saat): İkaros %0,8 · Orfeus %1,0 · Abdülhamid %1,5 · Milton %1,6 · Medici %1,7 · Prometheus %1,9 · Kafka %1,9 · Dorian %2,0 · Sisifos %2,2 · Mary %2,4 · Ran %2,8 · Narkissos %2,9 · Gılgamış %3,2 (9 Aralık'ta 7. gün değeri) → **TO medyanı %1,9** (13 video; Şarlken ve Cumhuriyet'in 7. gün verisi yok).
- Eski %1,8'in asıl kusuru pencere değil, ömür boyu ile ilk haftanın karışmasıydı; aynı yaşa çekilince bütün kanal %1,9 veriyor.
- İki çizgi birlikte yazılır: **genel %1,9** ("kanalın tarihinde nerede?") ve **son 5 %2,8** ("şu anki düzeyimize göre nerede?"). Paketleme kararı son 5'le verilir; genel çizgi uzun vadeli ilerlemeyi gösterir (genel ile son 5 arasındaki fark, talep kontrolünden beri paketin ne kadar iyileştiği).

## Güncelleme (9 Aralık, Gılgamış 7. gün)
Gılgamış satırı 48. saat değerinden 7. gün değerine çevrildi (1,8 B → 3,2 B; TO %3,0 → %3,2). Medyan: gösterim **3,1 → 3,2 B**; TO %2,8, ortalama %37,8, 0:30 %63 değişmedi. Pencere aynı beş video: Frankenstein'ın 7. günü (13 Aralık) gelince Ran çıkar. Genel çizgi %1,9 değişmedi.
