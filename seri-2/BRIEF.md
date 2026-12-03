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
- Seri sonrası takvim kullanıcıyla planlanıyor (tampon videolar tarihsiz). Derleme önerisi 1 Ocak.
- Yeni serinin ilk bölümü **en erken 5 Ocak 2027 salı 18:00**; merkez kesinleştirir. Serinin ritmini sen öner (üç ya da dört günde bir) ve gerekçesini yaz. Ritim, ilk serinin 48. saat verisiyle sınanır.
- **Veri günleri:**
  - Sokrates 48. saat: 12 Aralık
  - Şerit denemesinin hükmü (Ş1–Ş2): 13 Aralık
  - Epiktetos 48. saat: 15 Aralık
  - Seneca 48. saat: 18 Aralık
- Seri seçimi bu verilerden önce kesinleşmez. Kısa liste şimdi kurulur; seçim en geç **16 Aralık**'ta merkeze sunulur. İlk bölümün K1'i (paketleme ve iskelet) 20 Aralık'a kadar hazır olur.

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
   - Dinî yargıya bağlı bedel anları riskli ("dinî karşılaştırma yapılmaz"). Hypatia, Bruno ve Spinoza bu yüzden ilk seriden çıkarıldı.
2. **Her aday için ölçü:**
   - talep (`araclar/talep/talep.py`, niyetli sorgularla, tek kanal uyarısına bakarak);
   - iki dil (`iki_dil.py`);
   - arama niyeti;
   - konu süzgeci (`BAKIS.md`'deki üç soru);
   - kodla çizime uygunluk (siluet, tek mekân, tek nesne);
   - kaynak durumu (kamu malı özgün metin var mı);
   - hassasiyet riski;
   - ilk seriyle bağ (kanalın evreni).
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
