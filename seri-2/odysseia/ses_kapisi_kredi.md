# Odysseia: ses kapısı kredi hesabı (17 Aralık 2026; taslak 4b)

Kredi harcayan çağrı yapılmadı. Onayı kullanıcıdan merkez alır; onay çağrıdan hemen önce, açık cümleyle. Aynı çağrı "yeniden dene" diye tekrarlanmaz.

| Kalem | Karakter | Çekim | Kredi (≈ 1 kredi/karakter) |
|---|---|---|---|
| Senaryo, taslak 4b (198 cümle, K-B′ kancasıyla) | 12.167 | 2 | ~24.300 |
| Kanca K-G (ikinci aday; "On iki gemiyle gitti. Yalnız döndü. Kurtulmuştu bile. Sonra adını haykırdı. Bir ad, on iki gemiye nasıl mal olur? Peki bedelini neden kürektekiler ödedi?") | ~150 | 2 | ~300 |
| Ad okunuşu denemesi (Eurylokhos, Aiolos, Teiresias, Polyphemos, Skylla, Laertes, Akhalarız; birer kısa cümle) | ~350 | 1 | ~350 |
| **Toplam** | | | **~25.000** |

- **Kalibrasyon:** Epiktetos'ta 7.368 karakter iki çekimde 14.927 kredi tuttu (karakter başına ~1,01 kredi/çekim; duraklama etiketleri karakter sayılır). Pay olarak **~26.000** kredi ayrılmalı.
- **Kalan kredi: okunamadı.** Bu sohbette ElevenLabs bağlayıcısı `account_get_usage` çağrısında "ek izin gerekiyor, kullanıcı bağlayıcıyı ayarlardan yeniden bağlamalı" hatası verdi (ücretsiz okuma çağrısıydı, kredi harcamadı). Kalan krediyi merkez kendi bağlantısından okur ya da kullanıcı bağlayıcıyı yeniden bağlar.
- **Düzen:** bölüm başına iki çekim (17 bölüm: kanca, 15 oyun, kapanış+son), iyisi seçilir. Ses "Emrullah"; `voice_id` her seferinde `creative_list_voices` ile bulunur.
- **Seslendirmeden önce kapanması gerekenler:** Adorno–Horkheimer sayfa atfı (doğrulanmazsa S12 çıkar: −110 karakter); "kaptan" tekrarlarının seyreltilmesi; merkezin taslak 4b onayı.
- Süre tahmini: 12.167 karakter → ~14,0 dk ses (14,5 karakter/sn); sessiz planlarla ~15–15,5 dk.
