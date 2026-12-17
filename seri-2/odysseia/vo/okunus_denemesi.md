# Odysseia: ad okunuşu denemesi 1 (17 Aralık 2026)

- **Onay:** kullanıcı bu sohbete "Elevenlabs için onay veriyorum" yazdı (17 Aralık); merkezde de "Onaylıyorum" ve "Bağladım".
- **Çağrı:** Emrullah (`DpEiQMnL9WxMsymCsjPY`, `creative_list_voices` ile bulundu), `eleven_v4`, tek çekim, 400 karakter. Tahmin 201 kredi, **harcanan 201 kredi**. Akış `3MX3ZaScrZOiGmUCChvt`, üretim `BZZ2AueGSBRvZRtxKXXr`. Süre 34,9 sn.
- **Dosya:** `vo/okunus_denemesi_1.mp3` (576 KB deneme klibi; merkez dinleyebilsin diye depoda. Ana çekimin ham sesleri depoya girmez.)
- **Kredi bulgusu:** bağlayıcı konuşmada %50 indirim uyguluyor ("MCP launch discount"): 400 karakter 201 kredi, yani **~0,50 kredi/karakter** (Epiktetos kalibrasyonu ~1,01 idi). Ana çekim bu oranla: 12.034 karakter × 2 çekim ≈ **12.100 kredi**, kanca K-G iki çekim ≈ 150; toplam ≈ **12.300** (önceki hesap ~24.700). İndirim "indirimli yuva sürdükçe" geçerli; her çağrıdan önce `estimate_only` ile bakılır.
- **Kalan kredi hâlâ okunamıyor** (`account_get_usage` izin hatası). Ana çekimden önce kullanıcıdan bakiye ya da "yeter, başla" sözü gerekir (merkezin şartı).

## Dinlenecek çiftler (her adın önce okunuş yazımı, sonra özgün yazımı)
| sn | Okunuş yazımı | sn | Özgün yazım | Karar (kulakla) |
|---|---|---|---|---|
| 0,0 | Polifemos | 1,3 | Polyphemos | |
| 5,6 | Ayolos | 6,6 | Aiolos | |
| 8,9 | Teyresias | 10,0 | Teiresias | |
| 12,2 | Evrilokos | 13,7 | Eurylokhos | |
| 16,4 | Skilla | 17,3 | Skylla | |
| 21,0 | Odisseus | 22,0 | Odysseus | |
| 24,9 | Akalarız | 25,8 | Akhalarız | |
Tek yazımla denenenler: Laertes'in (19,6), Kirke (27,0), Kikloptu (29,4), Poseidon (30,4), Helios (31,8), Zeus'a (32,5), İthaka'da (34,2).

Ben sesi dinleyemiyorum (bu kapta dinleme aracı yok): karar kullanıcının ya da merkezin kulağıyla (Neon sesi duyuyor). Seçilen yazımlar `tools/kur.py` OKU listesine işlenir.
