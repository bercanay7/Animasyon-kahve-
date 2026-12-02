# Seri adayları: mit serisi mi, başka bir seri mi? (3 Aralık 2026)

> **Düzeltme (3 Aralık, aynı gün):** aşağıdaki tablolarda "diyojen", "stoacılık" ve "sokrates" satırları tek bir kanalın video rafıydı (Diyojen, Stoacı Filozof, Socrates Dergi); "yükselen" işaretleri o kanallardan geliyordu. "pandoranın kutusu" da film ve podcast adlarıyla karışıktı. Niyetli aramalarla yeniden ölçüm: sokrates hikayesi 142 B / yeniler 106 B (güçlü) · epiktetos kimdir 13 B / 53 B · stoacılık nedir 64 B / 100 B · marcus aurelius kimdir 21 B / 36 B · aristoteles kimdir 79 B / 52 B · **diyojen kimdir 5 B / 3 B (zayıf)** · **pandoranın kutusu nedir 1,2 B / 2,2 B (zayıf)**. Filozof seçimi değişmedi (Sokrates, Epiktetos, Marcus, stoacılık güçlü); Diyojen seriden yedeğe indi. Güncel tablo: `filozoflar/seri_plani.md`. Araç artık tek kanal rafını uyarıyor.


Kullanıcı sordu: "Mit serisi yerine başka bir seriyi değerlendirmeye açalım mı?" Karar 13 Aralık'ta, şerit denemesinin (Ş1–Ş2) hükmüyle birlikte. Bu belge o gün okunacak karşılaştırmadır.

Ölçü: `araclar/talep/talep.py` (ilk 10 medyanı = talep; son 12 ayın videoları = sonradan girene yer var mı). Küçük örnek, işaret koyar.

## Aday 1: Mit serisi (plan, açılış Pandora)
| Bölüm | İlk 10 medyan | Son 12 ay: sayı / medyan |
|---|---|---|
| Pandora'nın kutusu | 25.496 | 4 / 42.202 |
| Psyche ve Eros | 31.152 | 3 / 19.321 |
| Oidipus | 52.329 | 3 / 6.507 |
| Medusa hikâyesi | 7.544 | 5 / 1.827 (doygun) |
| Pygmalion | 188.871 | 1 / 1.259 (ölçü sessiz) |
| Odysseus, Truva atı, Midas | yüksek | kirli (film, dizi, aracı kurum) |

Lehine: kanalın geniş kitleye açılan iki videosu mitti (Sisifos, Prometheus); "Mitoloji ve Felsefe" en güçlü liste; plan ve okuyucular hazır (`kanal/BAKIS.md`). Aleyhine: 8 bölümün yarısı orta ya da doygun; mitoloji aramalarında yapay zekâ kanalları kalabalık.

## Aday 2: "Filozofların bedeli" (antik felsefe, bedel anı)
Fikir: her bölüm bir filozofun düşüncesini değil, o düşüncenin ona neye mal olduğunu anlatır. Bakışın üçüncü ilkesine (bedel ve tepki) kanaldaki her konudan daha doğrudan uyar.
| Bölüm adayı | Bedel anı | İlk 10 medyan | Son 12 ay: sayı / medyan |
|---|---|---|---|
| Marcus Aurelius | vebanın ortasında imparator, gece yazdığı kendine notlar | 493.904 | 5 / 98.046 |
| Diyojen | İskender'e "gölge etme" | 7.138 | 15 / 29.011 (**yükselen**) |
| Epiktetos | köle; efendisi bacağını büker, "kıracaksın" der | 15.368 | 9 / 14.062 |
| Stoacılık (genel kapı) | | 16.242 | 16 / 46.409 (**yükselen**) |
| Seneca | Nero'nun emriyle kendi ölümü | ölçülemedi (sayfa raf düzeni) | |
| Sokrates | baldıran; kaçabilecekken kalır | ölçülmedi | |

Lehine:
- Talep ve yer ikisi birden var; stoacılık ve Diyojen'de yeni videolar eskilerden iyi izleniyor (İngilizce grafiğin "doygun" dediği niş Türkçede açık).
- Sisifos'un bilinen tek geniş dalgasının izi: Sisifos'un arama önerilerinde "meme" ve "edit" vardı (gençlerin kısa video kültürü); aynı işaret Marcus Aurelius ve Diyojen'de de var (`analiz/2026-11-18-konu-adaylari.md`). Sisifos da aslında bir felsefe videosuydu (Camus).
- Kodla çizime uygun: siluet, tek mekân, tek nesne (fıçı, baldıran kâsesi, büküklü bacak).
Aleyhine:
- "Özlü sözler" kanallarıyla aynı rafa düşme riski; bakış süzgeci şart (söz değil olay).
- Kaynak denetimi daha ağır: anekdotların çoğu Diogenes Laertios'tan, sonradan yazılmış; "bir anlatıya göre" diye işaretlenir.

## Aday 3: Ekrandaki Felsefe (film)
Genel "film analizi" araması açık (yeniler ortanca 182 B), ama tek tek filmlerde tablo karışık: Joker (yeniler 1.034) ve Interstellar (291) doygun, Truman Show (75 B) ve Dövüş Kulübü (36 B) açık. Telif ölçüsü yüzünden her bölüm filmin kendisini değil fikrini kendi çizimimizle anlatmak zorunda; büyük film kanallarıyla aynı rafta zayıf kalırız. Seri değil, ara sıra tekil video olarak daha uygun (*Oppenheimer* köprüsü bekleyen önerilerde).

## Başkanın önerisi
Mit serisini iptal etmeyelim, ama 13 Aralık'ta "Filozofların bedeli" ile gerçekten karşılaştıralım. Bugünkü veriyle eğilimim filozoflardan yana: talep, yer ve bakışa uyum üçü birden orada. Mit serisinin güçlü dört bölümü (Pandora, Psyche, Oidipus, Odysseus) kaybolmaz; tekil videolar ya da daha kısa ikinci bir şerit olarak kalır.
Karar kullanıcının; o güne kadar yapılacak tek iş, iki serinin açılış bölümleri (Pandora ve Diyojen ya da Marcus Aurelius) için kullanıcının üç-beş cümlelik okumasını toplamak.
