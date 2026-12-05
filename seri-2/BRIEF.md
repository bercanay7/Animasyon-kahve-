# İkinci seri: planlama brifi (merkezden, 3 Aralık 2026)

Kullanıcının isteği (3 Aralık): "Filozofların bedeli" bittikten sonrası için yeni bir sohbette yeni bir seri planlansın. Bu sohbetin işi **planlama**. Üretim yok, kredi harcanmaz.

## Önce oku
- `CLAUDE.md`
- `kanal/BAKIS.md`: bakış, konu süzgeci
- `kanal/OKUMA_SESI.md`: kullanıcının okuma eğilimleri ve usul
- `kanal/KANAL_YONU.md`
- `analiz/2026-12-03-seri-adaylari.md`: mit serisi ve öteki adaylar. Tablolardaki ilk ölçümde tek kanal kirliliği var; düzeltme notunu oku.
- `filozoflar/seri_plani.md` ve `filozoflar/YONETIM.md`: ilk serinin nasıl kurulup yönetildiği
- `filozoflar/*/geriye_bakis.md`: bölüm dersleri
- `analiz/tahminler.md`: şerit denemesi Ş1–Ş2, seri tahminleri
- `filozoflar/DERLEME.md`: seri sonrası takvim

## Takvim
- Takvim (3 Aralık): Dune 9 Aralık, seri 13–25 Aralık (Sokrates 13, Epiktetos 16, Seneca 19, Marcus 22, Aristoteles 25), derleme 28 Aralık, Stanford 31 Aralık, Lale 4 Ocak (4 Aralık güncellemesi).
- Yeni serinin ilk bölümü **7 Ocak 2027 perşembe 18:00** (3 Aralık: kullanıcının kararıyla her şey üç gün kaydı). Öncesi: 28 Aralık derleme, 31 Aralık Stanford, 4 Ocak Lale.
- **Ritim: üç günde bir** (kullanıcının önerisi, 3 Aralık; merkez kabul etti). Gerekçe: üç gün, her bölümün 48. saat ölçümünü bir sonrakinden önce alır ve ilk seride kredi ve kapılar bu hıza yetti. Bölüm başına seslendirme ~14–15 bin kredi; üç günde bir ayda ~10 video, ~150 bin kredi demek. Planın bu kotaya ve kapı takvimine sığdığını göster; sığmıyorsa nerede sıkıştığını yaz. Ritim, ilk serinin 48. saat verisiyle yeniden sınanır.
- **Veri günleri:**
  - Dune 48. saat: 11 Aralık
  - Sokrates 48. saat: 15 Aralık
  - Şerit denemesinin hükmü (Ş1–Ş2): 13 Aralık
  - Epiktetos 48. saat: 18 Aralık
  - Seneca 48. saat: 21 Aralık
- Seri seçimi bu verilerden önce kesinleşmez. Kısa liste şimdi kurulur; seçim en geç **19 Aralık**'ta merkeze sunulur (3 Aralık: seri üç gün kaydı). İlk bölümün K1'i (paketleme ve iskelet) 21 Aralık'a kadar hazır olur.

## Ne isteniyor
1. **En az dört seri adayı.**
   - Mit serisi (Pandora, Psyche, Oidipus, Odysseus) kesin aday; bekletildi, iptal edilmedi.
   - Öteki adaylar kullanıcının eğilimlerinden çıkar (`OKUMA_SESI.md`):
     - bir değer, çoğunlukla özgürlük, uğruna ödenen bedel;
     - güç ilişkisinin iki ucu;
     - söz ile eylem arasındaki açıklık;
     - kişinin kendi kalemi;
     - psikoloji.
   - Bekleyen kullanıcı önerileri de değerlendirilir (`CLAUDE.md` "Bekleyen öneriler"):
     - psikolojik anlatım: tek bir karar anı ve iç dünya, kendi sözlerinden (Zweig, Dostoyevski);
     - Prometheus köprüleri (*Frankenstein*, *Oppenheimer*).
   - Örnek yönler (yalnız yön, karar değil):
     - bilim insanlarının bedeli;
     - yazdığı için yargılananlar;
     - kendi hayatını yazan karar anları.
   - **Kullanıcının getirdiği kaynaktan aday (4 Aralık):** "Deneyin arkasındaki insan" (Muzafer Şerif ve Robbers Cave önde; Tajfel, Kahneman–Tversky, Aronson). Ayrıca ikinci seride denenecek iki yöntem: kaynağı görünür kılmak ve izleyiciyi topluluk anketiyle seçime ortak etmek. Ayrıntı ve talep: `analiz/2026-12-04-bilissel-yanilgilar.md`.
   - **Senaryo yöntemi önerisi (4 Aralık, merkez):** başlığın soru haritası seslendirmeden önce, kanca gövdeden sonra yazılır ve güvenilirliği bir kaynak nesnesiyle kurar. Bkz. `analiz/2026-12-04-senaryo-cercevesi.md`. Yönetim farkları (madde 6) içinde tartılır.
   - Dinî yargıya bağlı bedel anları riskli ("dinî karşılaştırma yapılmaz"). Hypatia, Bruno ve Spinoza bu yüzden ilk seriden çıkarıldı.
2. **Her aday için ölçü:**
   - talep (`araclar/talep/talep.py`, niyetli sorgularla, tek kanal uyarısına bakarak);
   - iki dil (`iki_dil.py`);
   - arama niyeti;
   - konu süzgeci (`BAKIS.md`'deki üç soru);
   - kodla çizime uygunluk (siluet, tek mekân, tek nesne);
   - kaynak durumu (kamu malı özgün metin var mı);
   - hassasiyet riski;
   - ilk seriyle bağ (kanalın evreni);
   - **kanalın kendi verisi** (Studio, kullanıcıdan): ilk serinin 48. saat ve 7. gün değerleri (TO, ortalama izleme, 0:30, gösterim, abone kazancı, trafik kaynakları, TV payı), şerit denemesinin hükmü (Ş1–Ş2) ve kanal medyanları (`analiz/2026-11-17-kanal-ortalamasi.md`). Soru: hangi konu türü bu kanalda gösterim havuzu açıyor? Dış talep (otomatik tamamlama, rakip izlenme) ile iç veri çelişirse ikisi de tabloya yazılır, seçimde iç veri ağır basar.
   Bölüm bölüm tablo, `filozoflar/seri_plani.md` biçiminde.
3. **Serinin sorusu.** Tek cümle, ilk serininki gibi: "Düşüncen sana neye mal olur?" Konu değil biçim birleştirir; seri yine bir soru taşır.
4. **Kullanıcının okuması** (`OKUMA_SESI.md` usulü):
   - Her aday serinin açılış bölümü için önce kullanıcının gözüyle bir okuma tahmin et.
   - Sonra kullanıcıya kısa, seçenekli sorular sor. Tahminin ilk seçenek olur.
   - Fark günlüğe yazılır ve sana değil merkeze iletilir; `kanal/OKUMA_SESI.md` merkezin dosyası.
   - Popper sorusu (eğilim 12) açıksa bir kez sorulabilir.
5. **Öneri.** Bir seri ve bölüm sırası, ilk bölümün brif taslağıyla. Brif `filozoflar/aristoteles/BRIEF.md` biçiminde olur.
6. **Yönetim farkları.** İlk serinin düzeninden (dört kapı, iki Fable okuması, bölüm başına sohbet) neyi değiştirmeyi önerirsin? Gerekçesi geriye bakışlardan gelsin. Örnekler:
   - takvim sıkışınca kapıların bekletmesi;
   - kredi kotası darboğazı;
   - motor kopyalanması.

## Sınırlar
- **Nereye yazarsın:** yalnız `seri-2/` altına. Dal `seri-2-plan`.
- **Merkezin dosyaları:** `CLAUDE.md`, `kanal/`, `analiz/`, `araclar/`, `filozoflar/`. Analiz notun varsa `seri-2/` altına yaz, merkez taşır.
- **Kararlar:** başkan merkezdir. Sen önerirsin, merkez seçer. Konuyu değiştirmek kullanıcının kararıdır; kullanıcı orada olur ve bir seri isterse onu merkeze bildir.
- **Kredi:** ElevenLabs ve Abracadabrax çağrısı yok.
- **Rapor:** kısa listen hazır olduğunda ve seçim önerinde `send_message` ile merkeze yaz (oturum `session_01DiDBPAieHZdKCUUrYWtjgz`).
