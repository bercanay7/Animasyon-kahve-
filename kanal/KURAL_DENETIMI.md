# Tavsiye denetimi: hangi tavsiye hâlâ kazanıyor?

**3 Aralık (kullanıcının kararı):** esnemez katman (hukuk, hassasiyet, kredi, git) dışındaki her şey tavsiyedir. Bu dosya artık neyin yasak olduğunu değil, hangi tavsiyenin ne kadar güçlü olduğunu gösterir: güçlü tavsiyeden sapmak bilinçli bir risk, kanıtsız tavsiyeden sapmak ise serbesttir.

3 Aralık 2026'da açıldı (kullanıcı onayladı). Dayanağı şu: kural eklemek ucuz, kural kaldırmak hiç yapılmıyor. "İnşa etmediğin şey üründür"; bizde bu, "uygulamadığın kural da kanaldır" demek. Bu dosya üç şey için var: varsayılan kuralların kanıtını görmek, kontrol tarihini koymak, kazanmayan kuralı indirmek.

**Kapsam:** yalnız `CLAUDE.md`'deki **"veriyle doğrulanmış varsayılan"** katmanı (senaryo, görüntü, kapak). Esnemez katman (hukuk, hassasiyet, kredi, git) buraya girmez.

**Kurallar:**
- Her kuralın yanında onu sınayan tahminler (`analiz/tahminler.md`) ve bir kontrol tarihi durur.
- **Zayıflatma:** bir tavsiyeyi sınayan tahminlerden **üst üste ikisi tutmazsa** tavsiye "zayıf" diye işaretlenir; `CLAUDE.md`'deki satır inceltilir ya da silinir, gerekçesi burada yazılır.
- **Kanıtsız tavsiye:** kanıt sütunu boş kalan tavsiye, kontrol tarihine kadar kanıt kazanmazsa `CLAUDE.md`'den çıkarılır ya da "deneme" diye işaretlenir; dosyayı kısa tutmak için.
- **Genel kontrol günü: 10 Ocak 2027.** O güne kadar en az seri ve Frankenstein ölçülmüş olur (tampon videoların tarihi belirsiz).

## Senaryo kuralları

| Kural | Kanıt (tahmin → sonuç) | Durum | Sıradaki sınama |
|---|---|---|---|
| Kancadan hikâyeye köprü sıfır cümle | M1 tuttu, N1 tuttu; **D1 tutmadı** (kimlik cümlesinde 7 sn'de −17) | dikkatle izleniyor (1 tutmadı) | G1, F1, ST1, L1 |
| Somut olay tutar, soyut açıklama düşürür | N2 tuttu, D2 tuttu, D3 tuttu; M2 tutmadı ve kural inceltildi ("göre" değil, olaydan kopuk açıklama) | güçlü | L2, Ç3 |
| Doruğu taşıyacak kişiler ilk perdede | **M3 bu kurala karşı çıktı**: ikinci yarıdaki yeni adlar somut olayla geldiğinde düşüş olmadı | **zayıfladı.** İkinci bir karşı sonuçta "yeni ad" kuralı "somut olay" kuralının alt maddesine iner | G3 (Urşanabi, E09) |
| Hikâye bitince izleyici gider | N2 tuttu (soyut kuyruk); D3 inceltti (somut kuyruk düz kaldı) | inceltildi: "soyut kuyruk düşürür" | G3, F3 |
| Merak sorusunun cevabı bir olaydır | Ran ve Mary Stuart gözlemi; ayrı bir tahmin yok | **kanıt kaydı zayıf** | 10 Ocak'a kadar bir tahmin |
| Uzunluk tutmayı bozmaz | 10 videoluk gözlem (`2026-11-22-genel-karsilastirma.md`) | güçlü | — |

## Görüntü kuralları

| Kural | Kanıt | Durum | Sıradaki sınama |
|---|---|---|---|
| Donuk plan yok (5 sn'den uzun eylemsiz aralık listelenir) | Kullanıcının isteği ("animasyon hiç durmasın"); elde tutma ile bağı ölçülmedi | **kanıtsız.** Kullanıcı isteği olduğu için inmez, ama "veriyle doğrulanmış" etiketi taşımaz | eğrideki düşüşler ile en uzun eylemsiz aralıklar karşılaştırılır |
| Ardışık iki plan aynı ölçekte olmaz | Kanıt kaydı yok | **kanıtsız** | 10 Ocak'a kadar tahmin, yoksa ilkeye |
| Yazı levhası ≤ 8 sn, toplamda filmin ≤ 1/5'i | Kanıt kaydı yok | **kanıtsız** | 10 Ocak'a kadar tahmin, yoksa ilkeye |
| Ekran yazısı alt banda konmaz | Altyazıyla izleyen %24–44 | güçlü (ölçüyle denetleniyor) | — |

## Kapak kuralları

| Kural | Kanıt | Durum | Sıradaki sınama |
|---|---|---|---|
| Yazı bir çelişki söyler, cevabı saklar | İki açık test galibi (%62,5, %61) | güçlü, küçük örneklem | K1–K3 |
| Eylem ya da bedel söyleyen yazı, yer gösteren yazıyı geçer | Narkissos ve Dorian (henüz gözlem) | gözlem, kural değil | K1–K3 |
| Doygun palet yok | Orfeus'tan çıkarılmıştı, kanıtsızdı | **3 Aralık'ta indirildi** (`KAPAK_SISTEMI.md` kural 4). Bu dosyanın öngördüğü türden ilk indirme | — |

## Üç sinyal (her video için)

Yazıdaki üç ölçünün bizdeki karşılığı. Her 48. saat ölçümünü yapan oturum kendi satırını doldurur.
- **Geri alma oranı:** kapılardan sonra geri dönülen iş. Engelleyici bulgu sayısı ve yayından sonra düzeltilen şey (kapak, başlık, yama). Bu oran artıyorsa yeni hız eklenmez, önce eksik kontrol kurulur.
- **Kanıttan karara geçen süre:** 48. saat ölçümünden paketleme ya da kural kararına kadar geçen gün.
- **Zamanında bırakma:** kaybeden kapak testin bitiminde kaldırıldı mı, tutmayan tahminin kuralı yukarıdaki düzene göre indirildi mi?

| Video | Engelleyici bulgu (kapılar + Fable) | Yayından sonra düzeltme | Kanıttan karara (gün) | Zamanında bırakıldı mı |
|---|---|---|---|---|
| Gılgamış | | | | |
| Frankenstein | | | | |
| Sokrates | | | | |
| Epiktetos | | | | |
| Seneca | | | | |
| Marcus Aurelius | | | | |
| Aristoteles | K3: 2 şart (kapak B ırk okuması, rulo satırı) | | | |
| Stanford | | | | |
| Lale Çılgınlığı | | | | |
| Çernobil | | | | |
