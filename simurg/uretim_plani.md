# Simurg: üretim planı

> Spoiler içerir.

- **Oyun ve dünya:** `senaryo.md` başında. Kaynaklar `KAYNAK_DOSYASI.md`.
- **Üslup:** çini duvarı. Neden: "sır" sözü hem çininin camı hem aynanın arkasındaki kattır; film çininin yapılış sırasıyla ilerler (kömür tozu, çizgi, boya, ateş, sır) ve aynada biter.
- **Tek fizik:** her karo kendi eğimiyle ışığı yakalar. Dokunuş, kanat ve rüzgâr karoları kıpırdatır, parıltı duvarda dalga olur. Giden kuşun karosu beyaz kalır.
- **Kare hızı:** 60 (kanat çırpışı bunu istiyor; kullanıcının 22 Aralık dileği).

## Kör okur ve olgu denetimi (28 Aralık)
- Hiç bilmeyen okur omurgayı anladı; en çok şunlara takıldı: tüy ortadan kayboluyor, bahane bulanlar nasıl yola çıktı, "Birincisi, ikincisi" ders gibi, Zümrüdüanka en duygulu yerde sözlük bilgisi oluyor. Hepsi düzeltildi: tüyü hüthüt anıyor ve sonda tüy yine düşüyor; "Hüthüt hepsine cevap verdi, sonunda herkes kalktı"; her vadiye bir olay kondu; Zümrüdüanka başa alındı.
- Sayı oyunu fıkraya (bindiği eşeği saymayan Hoca) kaymasın diye "unuttu" yerine "kendini hiç saymamıştı"; bu bir dalgınlık değil, "beni saymayın"ın devamı.
- Farsça aslıyla karşılaştırma dört çelişki buldu (ördek, taht, yol sorma, susma) ve en önemlisi: "kral eksik" Attar'a ters. Eksik kalan artık kral değil, yalnız "sî murg" adı.

## Pilot (28 Aralık)
- Kapsam: A01-A04 (ilk cümle), C01-C05, D01-D05, sonunda ad. Spoiler yok: sayı, küçük kuş, ayna, kapı gösterilmez.
- Kesme yok; geçişler: tüy → tüy kopyaları → kanatlar → dallar; lale → Kaf Dağı; yol = hüthütün ayağından çıkan dal; gül yaprağı → ördeğin başı; su halkası → yıkık kemer; mevsimler karo karo; sarmaşık → kaftan kolu; kaftanın dalga deseni → deniz; deniz karoları döner → gece ve ad.
- Dosyalar: `film/saat.py` (tek saat), `ortak.py`, `s_a.py`, `s_c.py`, `s_d.py`, `pilot.py`, `cek.py`, `bak.py`; ses `ses/calgi.py`, `ses/pilot_ses.py`.
- skia-python: `drawRect((a, b, c, d))` dörtlüyü sol-üst-sağ-alt değil x-y-en-boy sayar; her yerde `skia.Rect.MakeLTRB`.
- Baykuşun `bas` değeri radyan (derece sanılınca başı ters döndü).
