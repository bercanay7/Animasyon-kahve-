# Hook Kütüphanesi (avenoxai/hook-kutuphanesi): kanal için ne çıkar (5 Aralık 2026)

Kaynak: kullanıcının getirdiği X gönderisi. Depo herkese açık, CC BY 4.0 (derleme ve Türkçe metin; alıntılanan yazı ve videoların hakları sahiplerinde). Herkese açık sayfalar okundu, depoya hiçbir şey kopyalanmadı: buraya yalnız fikir ve kısa künyeli atıf girdi.

İçerik: 10 mekanizma, 30 X açılışı, 7 aile hâlinde 40 YouTube başlık kalıbı, 12 kısa video açılışı, puanlama ve psikoloji listeleri. 15 kaynak [K1–K15]; çoğu pazarlama ajansı, kurs ya da araç satıcısının X gönderisi. Depo da sayıların yazarların beyanı olduğunu ve doğrulanmadığını söylüyor. [K2] Tuan Le'yi 4 Aralık'ta zaten tarttık (`analiz/2026-12-04-bilissel-yanilgilar.md`).

**Kısa hüküm:** kitle teknoloji/üretkenlik içeriği yazanlar ("12 dakikada öğren", "senin yerine denedim"). Kanalın biçimine uyan az şey var; bir araç fikri ve bir adlandırma işe yarıyor. Yanlış bir şey yapıyor olduğumuzu gösteren bulgu yok.

## Alınanlar
| Fikir | Kaynak | Kanalda bugün | Karar |
|---|---|---|---|
| **Outlier puanı**: izlenme ÷ kanalın ortanca izlenmesi. Konunun mu kanalın mı taşıdığını ayırır. | [K6] | `talep.py` ilk 10'un mutlak izlenmesini ve son 12 ayın doygunluğunu ölçüyor; 3 milyon aboneli kanalın 200 B'si ile 2 B aboneli kanalın 200 B'si aynı sayılıyor. | **Öneri (araç):** `talep.py`'ye "küçük kanalda büyük video" satırı (izlenme ÷ abone; her sonuç için bir kanal sayfası, sorgu başına ~10 istek). Konu taramasında asıl soruyu yanıtlar: bu konu 2 B aboneli bizi taşır mı? Sonraki konu taramasından önce (seri-2 kısa listesi) yazılır. |
| **Başlık aileleri** ad olarak: Gizli gerçek, Büyük kırılma (bedel), Tek izleyiciye konuş (kimlik), Sırala-kıyasla, Uyarı, Kestirme, Senin yerine denedim. | [K5] | "Art arda iki videoda aynı kalıp kullanılmaz" tavsiyesi var ama kalıpların adı yok; denetlenemiyor. | **Alındı (yöntem):** 10 başlık adayı listesinde her adayın yanına ailesi yazılır. Kanala uyan üç aile: Gizli gerçek ("…Kimseye Açmadığı Defter"), Büyük kırılma ("Tarihin Dönüm Noktaları" şeridi), Tek izleyiciye konuş ("Gardiyan Olsan Zalim Olur muydun?"). |
| "Kalıbı değil mekanizmayı öğren; kalıpların raf ömrü var." | [K10], [K4] | Aynı ruh: tavsiye katmanı, `KURAL_DENETIMI.md`. | Doğrulanmış yön. |
| "Bedel ve risk zaferden çok tıklanıyor; içerik bedeli gerçekten göstermeli." | [K2] | Kanalın imzası ("yolculuk nerede kırıldı?"). | Doğrulanmış yön. |
| Türkçe başlık 55 karakterden çabuk doluyor. | [K7] | Bizim sınır 45 (mobil kesim). | Bizimki daha sıkı; değişiklik yok. |

## Ölçtüklerimiz (bugün, depoda)
- **Yapay zekâ yazısı işaretleri** ([K3]: "X değil, Y" karşıtlığı, uzun tire, vaaz tonu). Son dokuz senaryo ve yayın paketi tarandı: uzun tire senaryoda 0, `yayin.md`'lerde 0. "… değil, …" kalıbı videoda 0–4 cümle (%0–6); çoğu bilerek konmuş bakış cümlesi ("Ben bu hikâyede imparatora değil, defterine bakıyorum"). İş yok. Yalnız: bakış cümlesi dışında aynı videoda üçü aşarsa senaryo okumasında bakılır (Seneca'da 4).
- **İlk kelime** ([K12]: kısa videoda ilk kelime ilk yarım saniyede, ortanca 0,18 sn). Uzun videolarımızda ilk cümle 0,45–0,76 sn'de başlıyor (Aristoteles 0,45 · Stanford 0,47 · Frankenstein 0,49 · Dune 0,56 · Sokrates 0,57 · Marcus 0,58 · Gılgamış 0,59 · Narkissos 0,70 · Dorian 0,76). Uzun video için sorun değil. Shorts S5'te (Shorts'a özel seslendirme) baştaki boşluk ≤ 0,2 sn'ye kırpılır; ölçmesi bedava.
- **Ardışık başlık aileleri** (takvim): Frankenstein (ikilik sorusu) → Dune (gizli gerçek) → Sokrates (iddia + soru) → Epiktetos (suçlu kim sorusu) → Seneca (neden sorusu) → Marcus (gizli gerçek) → Aristoteles (karşıtlık) → Derleme (bedel sorusu) → Stanford (tek izleyiciye konuş). İki yerde soru işaretli başlık art arda geliyor (Epiktetos–Seneca, Derleme–Stanford), ama mekanizmaları farklı. Başlıklar teslim edilmiş ve testler kurulu, değişiklik yok.

## Reddedilenler (gerekçesiyle)
- **"24 saat sonra tutmayan başlığı değiştir"** ([K7]): bizde "Test ve karşılaştır" sürerken başlık değişmez ve karar noktası 48. saat (`CLAUDE.md` Ölçüt çizgisi; göz atma testi 2. gün geliyor). Kendi verimiz bu kaynaktan güçlü.
- **Kestirme, Uyarı ve Senin yerine denedim aileleri, 12 kısa video açılışının çoğu** ("acemisin", "bunu yapmayı bırak", "30 saniyede göstereyim"): kişisel gelişim ve satış tonu. `BAKIS.md`'ye aykırı ("bilgi her yerde; bir başkasının gözü değil"); kanal öğretmiyor, bakıyor.
- **X gönderisi bölümü:** kanalın X hesabı yok. Topluluk gönderilerine "Etiket: tek hüküm" biçimi ("Acı ders: …") Türkçede vaaz gibi okunuyor; depo da aynı uyarıyı yapıyor.
- **"Kanıtı sona saklama" (Kanıt → Vaat → Plan, [K2]):** kanıt (bu anlatıyı neden dinleyeyim) ile cevap (merakın sonu) ayrı şeyler; cevap yine sona saklanır. Kanıt kısmı 4 Aralık'ta zaten alındı (kaynağı ekranda göstermek).

## Sıradaki adım
`talep.py`'ye outlier satırı: seri-2 kısa listesinden önce (seçim önerisi en geç 19 Aralık). Sınanabilir tahmin: kısa listedeki adayların en az birinde "ilk 10 medyanı yüksek" ile "küçük kanalda büyük video yok" ayrışır, yani bugünkü ölçü o konuyu olduğundan güçlü gösteriyor.
