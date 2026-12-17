# Odysseia: ses kapısı kredi hesabı (17 Aralık 2026; taslak 4c: Adorno cümlesi çıktı, merkezin üç düzeltmesi işlendi)

Kredi harcayan çağrı yapılmadı. Onayı kullanıcıdan merkez alır; onay çağrıdan hemen önce, açık cü| Bölüm | Karakter | İki çekim (≈ 1 kredi/karakter) |
|---|---|---|
| Kanca | 104 | 208 |
| 1 Kal ya da git | 788 | 1576 |
| 2 Gemi nerede | 753 | 1506 |
| 3 Kazık | 605 | 1210 |
| 4 Şarap ve ad | 527 | 1054 |
| 5 Kor uç | 460 | 920 |
| 6 Kimse | 431 | 862 |
| 7 Koçlar | 1090 | 2180 |
| 8 Ad | 1559 | 3118 |
| 9 Tulum | 923 | 1846 |
| 10 Liman | 676 | 1352 |
| 11 Uyarı | 346 | 692 |
| 12 Şarkı | 663 | 1326 |
| 13 Boğaz | 757 | 1514 |
| 14 Sığırlar | 903 | 1806 |
| 15 Yıldırım | 580 | 1160 |
| Kapanış | 795 | 1590 |
| Son | 74 | 148 |
| **Senaryo toplamı (197 cümle)** | **12034** | **24068** |
| Kanca K-G, ikinci aday (6 cümle) | ~150 | ~300 |
| Ad okunuşu denemesi (tek çekim; 7 ad birer kısa cümlede) | ~350 | ~350 |
| **Genel toplam** | | **~24700** |

| ~350 | 1 | ~350 |
| **Toplam** | | | **~25.000** |

- **Kalibrasyon:** Epiktetos'ta 7.368 karakter iki çekimde 14.927 kredi tuttu (karakter başına ~1,01 kredi/çekim; duraklama etiketleri karakter sayılır). Pay olarak **~25.500** kredi ayrılmalı.
- **Kalan kredi: okunamadı.** Bu sohbette ElevenLabs bağlayıcısı `account_get_usage` çağrısında "ek izin gerekiyor, kullanıcı bağlayıcıyı ayarlardan yeniden bağlamalı" hatası verdi (ücretsiz okuma çağrısıydı, kredi harcamadı). Kalan krediyi merkez kendi bağlantısından okur ya da kullanıcı bağlayıcıyı yeniden bağlar.
- **Düzen:** bölüm başına iki çekim (17 bölüm: kanca, 15 oyun, kapanış+son), iyisi seçilir. Ses "Emrullah"; `voice_id` her seferinde `creative_list_voices` ile bulunur.
- **Okunuş yazımları (tts; `tools/kur.py` OKU listesi; DENENMEDİ):** Polifemos, Ayolos, Teyresias, Evrilokos, Skilla, Odisseus, Akalarız. Laertes ve Kirke olduğu gibi. Önce ~350 karakterlik deneme çekimi dinlenir, yazımlar ona göre kesinleşir; ana çekim ondan sonra. `tts_alt_denetim` 36 fark gösteriyor, hepsi bu adlar (bilerek).
- **Seslendirmeden önce açık:** yok (Adorno cümlesi senaryodan çıktı; "kaptan" 20 → 18, sayım yanlış çıkmıştı: 30 değil 20).
- Süre tahmini: 12.034 karakter → ~13,8 dk ses (14,5 karakter/sn); sessiz planlarla ~15 dk.
