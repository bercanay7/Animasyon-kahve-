# Seri yönetimi: merkez sohbet ve video sohbetleri (3 Aralık 2026, kullanıcının kararı)

## Roller
- **Kullanıcı:** müdür. Seri yönünü ve kritik kararları (okuma, kredi onayı, yayın, birleştirme) verir.
- **Merkez sohbet** ("YouTube thumbnail formats guide", `session_01DiDBPAieHZdKCUUrYWtjgz`): serinin genel yönetmeni. Seri planı (`seri_plani.md`), bölümler arası tutarlılık, kapılardaki gözden geçirme, ortak dosyalar, `main`'e birleştirme.
- **Video sohbeti** (her bölüme bir tane): o videonun yönetmeni. `CLAUDE.md` iş akışını baştan sona yürütür; ayrıntıyı kullanıcıyla orada konuşur.

## Video sohbetinin sınırları
- Kendi dalında çalışır (`filozof-<bölüm>`), `main`'e kendisi birleştirmez.
- Yalnız kendi klasörüne yazar: `filozoflar/<bölüm>/`. Motor ve `film.js` gerekiyorsa klasörün içine kopyalanır (her videoda olduğu gibi).
- **Ortak dosyalara dokunmaz:** `CLAUDE.md`, `kanal/*`, `analiz/*` (tahminler dahil), `araclar/*`, başka videoların klasörleri. Bunlara girecek her şey (ders, tahmin, araç düzeltmesi, pano satırı) `filozoflar/<bölüm>/RAPOR.md`'ye yazılır; merkez işler.
  - Tempo tahminleri `filozoflar/<bölüm>/tahminler.md`'ye yazılır; merkez birleştirmede `analiz/tahminler.md`'ye taşır.
- Kredi harcayan her üretim için onay kullanıcıdan o sohbette, çağrıdan hemen önce alınır (`CLAUDE.md` kuralı aynen).

## Kapılar (video sohbeti her kapıda durur, rapor verir)
Her kapıda: `RAPOR.md`'ye o kapının bölümü yazılır, commit ve push edilir, sonra merkeze kısa bir mesaj gönderilir:
`send_message(session_id="session_01DiDBPAieHZdKCUUrYWtjgz", message="<bölüm> K<n> hazır: <iki cümle özet>, dal <dal>, RAPOR.md")`.
Merkez dalı okur, notunu mesajla geri yollar. Kullanıcı "devam" derse merkezi beklemeden de geçilebilir; not sonradan işlenir.

| Kapı | Ne zaman | Raporda ne var |
|---|---|---|
| **K1 Paketleme** | senaryodan önce | kullanıcının okuması, talep ve doygunluk, 10 başlık + seçilen, iki kapak taslağı (durdurma üçlüsü, menüdeki biçimin adı), iskelet, duygu eğrisi, paylaşım cümlesi, bedel ve tepki cümleleri |
| **K2 Senaryo** | seslendirmeden önce (kredi harcanmadan) | senaryo, tempo kontrolü, kaynak denetimi (`kaynak/DOGRULAMA.md`), hassasiyet notları, 3 tahmin, kredi hesabı |
| **K3 Üslup** | animasyonun gövdesinden önce | üslup kapısı: manzara + orta plan figür + yakın plan + 15 sn hareket; seri kimliğiyle uyum |
| **K4 Teslim** | yayından önce | kurgu özeti, teslim dosyası ölçümleri (render becerisi QA 6–7), kapak test seti + rakip akış, `yayin.md`, dersler |

K4'ten sonra kullanıcı "birleştir" derse merkez dalı `main`'e alır, panoyu, tahminleri ve dersleri işler.

## Seri tutarlılığı (merkezin her kapıda baktığı)
- Serinin sorusu: "Düşüncen sana neye mal olur?" Bölüm bedel anının içinden anlatılır.
- Kapak sistemi ve seri boyunca aynı yerleşim; iki bölüm üst üste aynı kapak biçimini ya da başlık kalıbını kullanmaz.
- Bitiş ekranı sıradaki filozofa; Aristoteles bölümü Sokrates'e döner.
- Bir bölümde öğrenilen ders (teknik ya da anlatım) sonraki bölümün brifine merkez tarafından eklenir.
