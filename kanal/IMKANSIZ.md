# İmkânsız listesi: denenip olmayanlar

3 Aralık 2026'da açıldı (kullanıcı onayladı). Kaynak fikir: ajanla çalışan ekipler için "IMPOSSIBLE.md" önerisi. "Bu yapılmaz" bir kanaattir; kanaat kayda geçmezse kalıcı tavana dönüşür. Bu liste hem başkanın hem kullanıcının tahminini olanla sınar.

**Kurallar:**
- Bir iş denenip kontrolden geçemediğinde buraya tek satır yazılır: görev, girdi, düşen kontrol, tarih.
- Denenmemiş kanaat de buraya yazılır, ama "sınanmadı" diye işaretlenir. Sınanmamış bir kanaat, kural gibi uygulanmaz.
- **Yeniden deneme:** model değiştiğinde ya da üç ayda bir (ilk tur 3 Mart 2027), "açık" satırlar daha iyi girdiyle ve daha iyi kontrolle yeniden denenir. Çoğu "imkânsız" aslında eksik tarif edilmiş bir iştir.
- Çözülen satır silinmez; "çözüldü" olur ve çözümün nerede olduğu yazılır. Liste, tavanın nasıl yükseldiğinin kaydıdır.
- Kredi harcayan yeniden denemeler (ses, Abracadabrax) yine kullanıcının onayıyla yapılır.

## Açık

| # | Görev | Girdi | Düşen kontrol | Tarih / kaynak | Durum |
|---|---|---|---|---|---|
| İ1 | Kodla çizimde yüz, el ve karmaşık beden hareketi | — | **Hiç sınanmadı.** `CLAUDE.md` "zayıf yan" diyor; bu bir kanaat. Bugüne kadar her video etrafından dolaştı (Kafka'da böcek görünmedi, Dorian'da yüz yalnız tabloda) | `DERSLER.md` (Kafka, Dorian) | **sınanmadı.** İlk sınama: 3B manken aracı (`araclar/manken/`, dal `claude/3d-puppet-drawing-shader-4ca4y8`) bitince yakın planda el + 15 sn beden hareketi, üslup kapısı ölçüsüyle |
| İ2 | Açık tonlu ana figür | iç çizgisiz açık siluet | Üslup kapısında "kâğıt kesme" okundu | `DERSLER.md` üslup kapısı | açık; şimdilik kural: ana figür koyu siluet. Yeniden deneme: açık figür + iç çizgi + ışık yönü |
| İ3 | Sevimli değil ağırbaşlı yüz | koyu siluet + beyaz göz + yuvarlak baş + çıkık ağız | Karikatür okundu (Orfeus kapağı) | `DERSLER.md`, `KAPAK_SISTEMI.md` | açık; kaçınma kuralıyla yaşanıyor |
| İ4 | Kod çiziminin kazara simge üretmemesi | gravür kaftan, börk, kemerde kandil | Tam boy taramada haç, kukuleta, mihrap okundu | `DERSLER.md` (Lale) | açık; tarama kontrolü çalışıyor, ama üretim aşamasında önceden görülemiyor |
| İ5 | Tek okumayla kaynak doğruluğu | başkanın senaryo ve kaynak denetimi | Fable engelleyici bulgu yakaladı (Ahmed Refik'e yanlış rol, Goldgar'ın yarım aktarılması, karşılanmayan kapak vaadi) | `DERSLER.md` (Lale, Dorian, Mary Stuart) | açık; ikinci okuyucu kapısıyla kapatılıyor. Yeniden deneme: başkan kendi denetimini ayrı bir "karşı okuma" adımıyla yapar, Fable'ın bulduklarıyla karşılaştırılır |
| İ6 | Müziğin varlığını miks ölçüsünden anlamak | yalnız LUFS ölçümü | Mary Stuart neredeyse müziksiz teslim edildi | `CLAUDE.md` İş akışı 9 | çözüldü sayılır: saniye saniye düzey eğrisi kuralı. Kulakla dinleme hâlâ kullanıcıda |
| İ7 | Kırpılmış yatay filmden tutan Shorts | yatay film 9:16 kırpım | İzlemeye devam eden %27 (Elizabeth), %32–38 (Milton); ölçüt ≥ %60 | `OLCUTLER_GECMIS.md` | açık; dikey hatla %43'e çıktı (Narkissos), ölçütün yine altında. S5 denemesi (Shorts'a özel ses + ilk kare) sırada |
| İ8 | Aramadan trafik getiren başlık | tanıdık ad ("narsisizm", "I. Elizabeth") | 7 günde aramadan 11 ve 7 görüntüleme | `CLAUDE.md` Ölçüt çizgisi | açık; sorun aracın değil arama niyetinin. Yeniden deneme: niyete uyan uzun kuyruklu ifade |
| İ9 | Anlatımın "ekranda" kelimesinin bitiş ekranına denk gelmesi | seslendirme sonrası denetim yoktu | Sokrates'te 7 sn dışarıda kaldı | `CLAUDE.md` senaryo kuralları | çözüldü: `süre − 20 ≤ "ekranda"` ölçümü |

## Çözüldü

| # | Görev | Eskiden düşen | Çözüm |
|---|---|---|---|
| Ç1 | Yürüyen, koşan ya da yük taşıyan figür | Ayak kayıyordu | `araclar/hareket/`: `yuruyusYolu` konum ve fazı aynı integralden üretir; `serit.js` kanıt şeridi |
| Ç2 | Whisper olmadan seslendirme hizalama | Ortamda Whisper ve scipy yoktu, `pip install` reddedildi | Sessizliğe dayalı cümle hizalaması (`narkissos/tools/hizala_cumle.py`, `ikaros/tools/hizala.py`) |
| Ç3 | Yazılımsal WebGL'de makul render süresi | Birleştirici kare başına 4–8 sn tutuyordu | Konuma bağlı gürültü ön geçişte dokuya yazılınca süre ~10 kat kısaldı (`TEKNIK.md`) |
