"""Seneca senaryo kaynağı: tek tabloda (id, bölüm, alt, kaynak, işaret, [tts]). tts verilmezse alt'tan üretilir:
tırnaklar atılır (konuşan sözden önce adıyla anılır, Sokrates dersi), [calmly] eklenir. Sayıların okunuşu tts'te elle yazılır.
Kaynak kısaltmaları: TAC = kaynak/metin/01 (Tacitus, Church & Brodribb 1876; Latince 09/10), DIO = 03 (Cary 1925),
VB = 05 (Mutlu Yaşam Üzerine, Stewart 1889; Latince 11), CL = 07 (Merhamet Üzerine), EP = 08 (Mektuplar; çeviri Latinceden).
Alıntılar bizim Türkçemiz, Latinceden (merkezin K1 kararı). Kullanım: python3 tools/senaryo_uret.py → senaryo.json"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = []
def b(i, bolum, alt, kaynak, isaret=None, tts=None, **k):
    d = {'id': i, 'bolum': bolum,
         'tts': '[calmly] ' + (tts or re.sub(r'["“”]', '', alt)), 'alt': alt, 'kaynak': kaynak}
    if isaret: d['isaret'] = isaret
    d.update(k); S.append(d)

K = 'Kanca'
b('A01', K, 'Roma, MS 49. On bir yaşında bir çocuğa yeni bir hoca getiriliyor.',
  'TAC XII.8 (01:017-021, oğlunun eğitimi için hoca); doğum 15 Aralık 37 (Suetonius Nero 6.1, 04:073-074, 082 "XVIII. Kal. Ian."). Görüntü: derslik, kapak A vaadi 0:00–0:08 (merkez K1 notu 3: "hocası oydu" olgusu sahneyle).',
  tts='Roma, milattan sonra kırk dokuz. On bir yaşında bir çocuğa yeni bir hoca getiriliyor.')
b('A02', K, 'Hoca, sürgünden yeni dönmüş bir filozof: Seneca. Çocuğun adı Neron.',
  'TAC XII.8 (01:018-019 "remission of his exile"). Kapak A: çocuğun duvardaki gölgesi taçlı.')
b('A03', K, 'On altı yıl sonra, Roma\'nın dışında bir kır evi. Aynı filozof, karısı Paulina ve iki dostuyla akşam yemeğinde.',
  'TAC XV.60 (01:265-268: "four miles from Rome… at dinner with his wife, Pompeia Paulina, and two friends"). 49→65. Sofra "Son Akşam Yemeği" dizilimine düşmez (hassasiyet).')
b('A04', K, 'Askerler evi sarıyor. Getirdikleri ölüm emrini öğrencisi göndermiş.',
  'TAC XV.60–61 (01:266-267, 278). Brifin bedel anı.', 'BEDEL 1')
b('A05', K, 'Seneca yoksulluğu öven kitaplar yazmıştı. Kendisi Roma\'nın en zengin adamlarından biriydi.',
  'TAC XIV.52 (01:150-151 "wealth… so vast as to be beyond the scale of a subject"); DIO 61.10.3 (03:023-024). Kapak B vaadi ~0:15.')
b('A06', K, 'Bu geceyi elli yıl sonra yazan tarihçi Tacitus\'a göre, Seneca vasiyetini yazmak için tablet istiyor. Vermiyorlar.',
  'TAC XV.62 (01:286-287; Latince 09:059 "poscit testamenti tabulas"). Tacitus adıyla ekilir (okuyucu). Annales ~MS 115 sonrası (K2 DOGRULAMA).')
b('A07', K, 'Dostlarına dönüyor ve onlara bırakabileceği tek şeyin, ama en güzelinin, hayatının görüntüsü olduğunu söylüyor.',
  'TAC XV.62 (01:287-289; 09:060-061 "imaginem vitae suae"). Dolaylı anlatım, Tacitus gibi. Sokrates\'in "geriye ne kaldı?" aynası.', 'TEPKİ 1')
b('A08', K, 'Hangi görüntü? Yoksulluğu yazan zenginin mi, zorbanın hocasının mı?',
  'D2 merakı; cevap H05–H07 (iki görüntü, raf).', 'T merak (D2)')
b('A09', K, 'Ben bu hikâyede ölüm gecesine değil, ondan önceki on altı yıla bakıyorum: bir filozofun bir zorbanın yanında geçirdiği yıllara.',
  'Kurye "ben" 1. Kullanıcının okuması (2 Aralık): göz Seneca\'nın kendisi ve öğrencisi; Paulina sofrada görünür, adıyla F07\'de (kancada A03 "karısı").')
b('A10', K, 'Ve bir soruya: Seneca, Neron\'u neden bırakamadı?',
  'Başlığın sorusu (D1); cevap E03–E05, E12, F02.', 'T merak (D1, başlık)')

B = 'Hoca'
b('B01', B, 'MS 41. Sarayda bir suçlama, Seneca\'ya bir ceza: çorak bir adaya sürgün.',
  'DIO 60.8.5 (13:024-025 "adultery (for which Annaeus Seneca was also exiled)"); 61.10.2 (03:021-022 "island of his exile"); Ad Helviam 6.5 "hoc saxum" (11:128). Ada adı Latincede yok (Stewart "Corsica" diye çeviriyor, Latince Cossura): film ad vermez. Suçun ayrıntısı verilmez.',
  tts='Milattan sonra kırk bir. Sarayda bir suçlama, Seneca\'ya bir ceza: çorak bir adaya sürgün.')
b('B02', B, 'Yüz elli yıl sonra yazan bir tarihçiye göre, adadan saraya övgü dolu bir kitap gönderiyor; sonra utanıp ortadan kaldırıyor.',
  'DIO 61.10.2 (03:020-023). Dio adı verilmez (açıklamada). Çekince bu sahnede bir kez; D03 "aynı tarihçi" ile döner.')
b('B03', B, 'Sekiz yıl sonra bir haber geliyor: imparatorun yeni karısı onu geri çağırıyor.',
  'TAC XII.8 (01:017-019; Agrippina adsız). Süre çıkarım: Dio 60.8.5 (MS 41) → TAC XII.8 (MS 49); hiçbir kaynak "sekiz yıl" demiyor.')
b('B04', B, 'Kadının bir oğlu var. Oğlunu tahta hazırlıyor ve ona ünlü bir hoca istiyor.',
  'TAC XII.8 (01:019-021).')
b('B05', B, 'Bir filozof bir çocuğa ne öğretir?', 'Bölüm sorusu; cevap B06 ve C01–C03 (olay).', 'T bölüm sorusu')
b('B06', B, 'Seneca ona konuşmayı öğretiyor: söz sanatını.',
  'TAC XIII.2 (01:028 "lessons of eloquence"); XIV.55 (01:196 "you taught me how to express myself").')
b('B07', B, 'MS 54: imparator ölüyor. On altı yaşındaki öğrenci tahta çıkıyor.',
  'TAC XII.69 / XIII.1 (K2); doğum Aralık 37 → Ekim 54: 16.',
  tts='Milattan sonra elli dört: imparator ölüyor. On altı yaşındaki öğrenci tahta çıkıyor.')
b('B08', B, 'Cenazede genç imparator bir övgü konuşması okuyor. Konuşmayı hocası yazmış.',
  'TAC XIII.3 (01:039-044 "the speech, which was composed by Seneca").')
b('B09', B, 'Yaşlılar fısıldaşıyor: başkasının sözüyle konuşan ilk imparator.',
  'TAC XIII.3 (01:045-047).')

C = 'Ayna'
b('C01', C, 'Seneca öğrencisine bir kitap yazıyor: Merhamet Üzerine.',
  'CL I.1 (07:012); MS 55–56 (K2).')
b('C02', C, 'İlk cümlesi şöyle: Bu kitabı sana bir ayna olsun diye yazıyorum, Neron Sezar.',
  'CL I.1.1 (07:012-013 "serve as a mirror to you"). Kendi Türkçemiz, Latinceden (11). Seneca\'nın kendi metni; tırnaksız, "şöyle" ile.')
b('C03', C, 'Aynadaki imparator kendine şunu söylüyor: Ölümün ve hayatın hakemi benim.',
  'CL I.1.2 (07:019-020 "I am the arbiter of life and death"). Finalin tohumu: ölüm emrini veren aynı el.')
b('C04', C, 'Hoca, gücün büyüklüğünü merhametin gerekçesi yapıyor.',
  'CL I.1 genel. Olaydan sonra tek cümle.', 'M')
b('C05', C, 'Tahtta oturan bir filozof umudu ise ancak yüz yıl sonra, Marcus Aurelius\'la gerçek olacak.',
  'Marcus ekimi (brif, bitiş köprüsü). Marcus 161\'de tahtta. "Umut" bir okuma; çekince değil, bağlantı cümlesi.', 'M')
b('C06', C, 'Ama öğrenci başka şeyler öğreniyor.', 'AMA (ABT).')
b('C07', C, 'MS 59: Neron annesini öldürtüyor.',
  'TAC XIV.7–8 (01:113 vd.). Tek cümle, olay; ayrıntı ve görüntü yok (brif).',
  tts='Milattan sonra elli dokuz: Neron annesini öldürtüyor.')
b('C08', C, 'Senatoya imparatorun adına bir mektup gidiyor: annesi komplo kurmuş, ölümü devletin talihiymiş.',
  'TAC XIV.11 (01:135-142).')
b('C09', C, 'Tacitus\'a göre Roma\'da kınanan Neron değil, o mektubu yazan Seneca oluyor.',
  'TAC XIV.11 (01:145-146 "Seneca who was in ill repute, for having written a confession in such a style").', 'BEDEL (taksit)')

D = 'Servet'
b('D01', D, 'Bu arada hocanın serveti büyüyor: bahçeler, kır evleri, uzak eyaletlerde faize verilmiş paralar.',
  'TAC XIV.52–53 (01:150-152, 177-179); XIII.42 (01:070 "boundless usury").')
b('D02', D, 'Bir senatör mahkemede bağırıyor: Hangi felsefeyle, dört yılda üç yüz milyon sestertius?',
  'TAC XIII.42 (01:067-069; 09:027 "ter milies sestertium"). Suillius adsız.',
  tts='Bir senatör mahkemede bağırıyor: hangi felsefeyle, dört yılda üç yüz milyon sestertius?')
b('D03', D, 'O geç tarihçi ayrıntı da veriyor: fildişi ayaklı, birbirinin aynı beş yüz masa. Ve bir suçlama: zorbalığa karşı yazıp bir zorbanın hocası olmak.',
  'DIO 61.10.3 (03:024-025) ve 61.10.2 (03:018-019 "while denouncing tyranny, he was making himself the teacher of a tyrant"). Kapak B görüntüsü, kapak A yazısının kaynağı.')
b('D04', D, 'Zengin bir filozof bunu nasıl savunur?', 'Bölüm sorusu (D4); cevap D05–D09.', 'T merak (D4)')
b('D05', D, 'Seneca\'nın cevabı kendi kitabında. Mutlu Yaşam Üzerine\'de bir eleştirmeni konuşturuyor.',
  'VB XVII (05:012).', 'Y')
b('D06', D, 'Eleştirmen soruyor: Neden yaşadığından daha cesur konuşuyorsun? Neden şarabın senden yaşlı? Neden karının küpeleri bir zenginin evi değerinde?',
  'VB XVII.1–2 (05:013-020). Kendi Türkçemiz, Latinceden. Küpe: genel eleştirmenin sorusu; Paulina\'ya atfedilmez.')
b('D07', D, 'Seneca cevap veriyor: Ben bilge değilim. Erdemden söz ediyorum, kendimden değil.',
  'VB XVII.3 (05:028) ve XVIII.1 (05:039).')
b('D08', D, 'Ve ekliyor: yaşamadığım ama yaşamam gerektiğini bildiğim hayatı övmeye devam edeceğim. Çok gerisinden, aksayarak da olsa.',
  'VB XVIII.2 (05:042-044). Seneca\'nın sözü, D07\'nin devamı.',
  tts='Ve ekliyor: yaşamadığım ama yaşamam gerektiğini bildiğim hayatı övmeye devam edeceğim. Çok gerisinden, aksayarak da olsa.')
b('D09', D, 'Kendine yöneltilen suçlamayı kendi kitabına kendi eliyle yazmış bir adam.',
  'Olaydan sonra tek cümle (D4\'ün kapanışı).', 'M')

E = 'Gitmek'
b('E01', E, 'Bir zorbadan nasıl izin istenir?', 'Bölüm sorusu.', 'T bölüm sorusu')
b('E02', E, 'MS 62. Neron\'un öteki danışmanı ölüyor. Saray Seneca\'ya kapanmaya başlıyor.',
  'TAC XIV.51–52 (01:148-149; Burrus adsız).', tts='Milattan sonra altmış iki. Neron\'un öteki danışmanı ölüyor. Saray Seneca\'ya kapanmaya başlıyor.')
b('E03', E, 'Seneca imparatorun karşısına çıkıyor: On dört yıldır yanındayım, diyor. Servetimi geri al, beni bırak.',
  'TAC XIV.53–54 (01:163-164 "fourteen years ago", 187-188 "Order my property to be… included in your estate"). Tacitus\'un kurduğu konuşma; özü.', 'D1 cevabı (1)')
b('E04', E, 'Neron cevap veriyor: Sana hemen cevap verebiliyorsam, bunu da sen öğrettin. Gidersen insanlar senin ölçülülüğünü değil, benim zalimliğimi konuşur.',
  'TAC XIV.55–56 (01:195-196, 215-217).')
b('E05', E, 'Sonra ona sarılıyor ve öpüyor.',
  'TAC XIV.56 (01:219 "embraces and kisses"). Görüntü: tek kollu, omuzdan; "Yahuda öpücüğü" okunmasın.', 'BEDEL 2 (taksit)')
b('E06', E, 'Tacitus ekliyor: nefretini sahte okşayışlarla örtmek onun huyuydu.',
  'TAC XIV.56 (01:219-220).', 'Y')
b('E07', E, 'Seneca teşekkür ediyor. Tacitus\'a göre bir zorbayla konuşma hep böyle biter.',
  'TAC XIV.56 (01:220-221 "the usual end of an interview with a despot").')
b('E08', E, 'Ama artık kalabalığı kapıda bırakıyor, kente nadiren iniyor; hastaymış ya da kitaplarına gömülmüş gibi.',
  'TAC XIV.56 (01:221-223).', 'TEPKİ 2')
b('E09', E, 'Bu yıllardan bir mektubunda karısı Paulina\'yı anlatıyor. Ateşlenince kentten hemen ayrılmak istiyor; Paulina onu tutmaya çalışıyor.',
  'EP 104.1 (08:085-088). Paulina ekimi (Seneca\'nın kendi sözüyle).')
b('E10', E, 'Seneca yazıyor: Onun soluğu benimkiyle gidip geliyor. Onun için kendime özen göstermeye başladım.',
  'EP 104.2 (08:090-092; Latince 11). Finalin aynası. 104.3 bilerek alınmadı (hassasiyet).')
b('E11', E, 'MS 64. Seneca bir kez daha izin istiyor: uzak bir kır evine çekilmek. Yine bırakılmıyor.',
  'TAC XV.45 (01:232-234). Yangın anılmaz.', 'D1 cevabı (2)',
  tts='Milattan sonra altmış dört. Seneca bir kez daha izin istiyor: uzak bir kır evine çekilmek. Yine bırakılmıyor.')
b('E12', E, 'Kimi yazarlara göre Neron onu zehirletmek istiyor. Seneca artık yalnızca yabani meyve yiyor, dereden su içiyor.',
  'TAC XV.45 (01:234-238 "According to some writers"). Sahnenin tek çekincesi. Simge: meyve ve su sade, kâse/kadeh yok.')

F = 'Son gece'
b('F01', F, 'Yazdığı hayatı bir gece yaşayabilecek mi?', 'Bölüm sorusu.', 'T bölüm sorusu')
b('F02', F, 'MS 65. Neron\'a karşı bir komplo ortaya çıkıyor. Sorguda bir sanık Seneca\'nın adını veriyor.',
  'TAC XV.56 (01:240-245); Piso ve Natalis adsız.', 'D1 cevabı (3)',
  tts='Milattan sonra altmış beş. Neron\'a karşı bir komplo ortaya çıkıyor. Sorguda bir sanık Seneca\'nın adını veriyor.')
b('F03', F, 'Tacitus\'a göre suçu kanıtlanmış değil; Neron zehrin yapamadığını kılıçla bitirmek istiyor.',
  'TAC XV.60 (01:257-259).')
b('F04', F, 'Yine o akşam yemeği. Bir yüzbaşı ölüm emrini bildiriyor.',
  'TAC XV.61 (01:278, 284). Çerçeveye dönüş.', 'BEDEL 1 (dönüş)')
b('F05', F, 'Seneca hiç sarsılmıyor. Ağlayan dostlarına soruyor: Felsefenin öğütleri nerede? Bunca yıl kötülüğe karşı yaptığımız hazırlık nerede?',
  'TAC XV.62 (01:286 "quite unmoved", 290-292).', 'TEPKİ 1')
b('F06', F, 'Ve ekliyor: Neron\'un zalimliğini bilmeyen var mıydı? Annesini, kardeşini öldürdü; geriye hocasını öldürmek kalmıştı.',
  'TAC XV.62 (01:292-294). Seneca\'nın dostlarına sözü; tts\'te konuşan önce anılır.',
  tts='Ve ekliyor: Neron\'un zalimliğini bilmeyen var mıydı? Annesini, kardeşini öldürdü; geriye hocasını öldürmek kalmıştı.')
b('F07', F, 'Sonra Paulina\'ya sarılıyor. Ona yaşamasını, kocasının kaybını iyi geçmiş bir hayatın hatırasıyla taşımasını söylüyor.',
  'TAC XV.63 (01:296-299).')
b('F08', F, 'Paulina cevap veriyor: o da ölmeye karar vermiş.',
  'TAC XV.63 (01:299-300 "she too had decided to die").', 'TEPKİ (Paulina)')
b('F09', F, 'Seneca karşı çıkmıyor: Sana hayatı tatlandırmanın yollarını gösterdim, diyor; sen ölümün onurunu seçiyorsun.',
  'TAC XV.63 (01:302-303).')
b('F10', F, 'Aynı anda, bir bıçakla kollarını açıyorlar.',
  'TAC XV.63 (01:304-305; Latince "uno ictu bracchia ferro exsolvunt"). Yöntem bir kez, kaynağın diliyle; görüntüde yok (buhar, gölge, örtü). Ayrıntı (bacak, diz) alınmadı.', 'BEDEL 1')
b('F11', F, 'Yaşlı, zayıf bedeninde ölüm gecikiyor.',
  'TAC XV.63 (01:305-306), ayrıntısız.')
b('F12', F, 'Paulina\'nın acısını görüp kendisi de sarsılmaktan korkuyor ve onu başka bir odaya gönderiyor.',
  'TAC XV.63 (01:307-309).')
b('F13', F, 'Sonra yazıcılarını çağırıyor ve onlara uzun uzun yazdırıyor.',
  'TAC XV.63 (01:309-310). D3 açılır.', 'T merak (D3)')
b('F14', F, 'Ölüm hâlâ gelmiyor. Hekim dostundan, Atina\'da halkın kararıyla ölüme mahkûm edilenlere verilen zehri istiyor.',
  'TAC XV.64 (01:320-324; 09:087-088). Zehrin adı Tacitus\'ta yok; "baldıran" denmez.')
b('F15', F, 'Sokrates\'in içtiği zehir.',
  'Seri dikişi. Platon, Phaidon (Sokrates bölümü); Seneca EP 13.14 "Cicuta magnum Socratem fecit" (09:258).')
b('F16', F, 'İçiyor. İşe yaramıyor; bedeni çoktan soğumuş.',
  'TAC XV.64 (01:324-325).')
b('F17', F, 'Sonunda bir hamamın buharına taşınıyor ve orada ölüyor.',
  'TAC XV.64 (01:325-328). Su serpme ve Jüpiter sözü alınmadı (RAPOR K1).')
b('F18', F, 'Bence Seneca on altı yıl boyunca zorbayı içeriden yumuşatabileceğine inandı. O gece, o inancın faturası geldi.',
  'Kurye "ben" 2 (bedel anında yargı). Kullanıcının rahatsızlığı (c): içeriden düzeltme inancı ve ortaklık. Hüküm (cesaret mi ortaklık mı) H08\'de açık. 49→65.', 'M (işaretli okuma)')
b('F19', F, 'Cesedi törensiz yakılıyor. Bunu yıllar önce, en zengin günlerinde vasiyetine eklemiş.',
  'TAC XV.64 (01:328-330).')

G = 'Paulina'
b('G01', G, 'Ya Paulina?', 'Bölüm sorusu (D5).', 'T merak (D5)')
b('G02', G, 'Öteki odaya Neron\'un emri yetişiyor: Paulina ölmeyecek.',
  'TAC XV.64 (01:313-314). Sıra: Tacitus bu emri Seneca\'nın zehrinden önce anlatıyor; anlatım "öteki oda" ile eşzamanlı verir.')
b('G03', G, 'Tacitus nedenini de yazıyor: Neron\'un ona bir kini yoktu ve zalimliğinin daha çok konuşulmasını istemiyordu.',
  'TAC XV.64 (01:313-314).')
b('G04', G, 'Askerlerin isteğiyle köleleri kollarını sarıyor. Paulina\'nın bilgisiyle mi, bilinmiyor.',
  'TAC XV.64 (01:314-315 "whether with her knowledge is doubtful").')
b('G05', G, 'Tacitus, halkın hep en kötüsüne inanmaya hazır olduğunu söyleyerek bir söylenti aktarıyor: Neron acımasızken ölümün şanını istedi, umut doğunca hayatın tatlılığına yenildi.',
  'TAC XV.64 (01:315-318; 09:082-084).')
b('G06', G, 'Bir okumaya göre bu, kocasına yöneltilen suçlamanın aynısı: söylediği gibi yaşamamak.',
  'Okuma, işaretli; olaydan sonra tek cümle.', 'M')
b('G07', G, 'O geç tarihçi ise başka bir şey yazıyor: Paulina\'nın ölmesini isteyen Seneca\'nın kendisiydi.',
  'DIO 62.25.1 (03:055-058). Tacitus XV.63 ile çelişki (RAPOR K1).')
b('G08', G, 'Kimin kararıydı? Kaynaklar ayrılıyor. Paulina\'nın kendi sesi ise hiçbir yerde yok.',
  'Olgu düzeyinde kapanış (Paulina\'nın yazısı ya da sözü kaynaklarda yok).')
b('G09', G, 'Bildiğimiz şu: Paulina birkaç yıl daha yaşadı ve kocasının anısına bağlı kaldı.',
  'TAC XV.64 (01:318-319 "a few subsequent years, with a most praiseworthy remembrance of her husband").')
b('G10', G, 'Yüzü ve bedeni öyle solgundu ki, Tacitus\'a göre o gece ondan ne kadar hayat gittiğini görmek için ona bakmak yetiyordu.',
  'TAC XV.64 (01:319-320; 09:085-086 "ut ostentui esset"). Paulina\'nın ten rengi geri çekilir (görüntü kuralı).')

H = 'Görüntü'
b('H01', H, 'Geriye hangi görüntü kaldı?', 'Bölüm sorusu (D2\'nin dönüşü).', 'T bölüm sorusu')
b('H02', H, 'Elli yıl sonra Tacitus masasında bu geceyi yazıyor. Seneca\'nın son gece yazdırdıklarına geliyor ve duruyor.',
  'TAC XV.63 (01:309-311). Okuyucu sahnesi.', 'Y')
b('H03', H, 'Onları aktarmıyor. Gerekçesi: nasılsa herkes okuyabiliyor.',
  'TAC XV.63 (01:310-311; "quae in vulgus edita… invertere supersedeo").')
b('H04', H, 'Bugün o metin yok. Herkesin okuyabildiği şey kaybolmuş.',
  'D3 cevabı (olay). Son sözlerin günümüze ulaşmadığı: K2 DOGRULAMA (ikincil kaynak).', 'D3 cevabı')
b('H05', H, 'Elde iki görüntü kalıyor: zorbanın sofrasındaki hoca ve buharın içindeki yaşlı adam.',
  'D2 cevabı: iki görüntü yan yana, hüküm verilmez.')
b('H06', H, 'Bugün raflarda yalnızca birincisinin kitapları var, öğüt diye: sakin ol, zamanını boşa harcama.',
  'Rakip rafı (uretim_plani §2: öğüt ve sesli kitap) ve kullanıcının eleştirisi: bağlamından koparılmış öğüt. BV I (06) "yaşamın kısalığı" tanıdık cümle. Belirli kanal ya da kitap anılmaz.', 'M')
b('H07', H, 'O öğütlerin yazıldığı saray ise rafta yok.',
  'Olaydan sonra tek cümle; D2 kapanışı.')
b('H08', H, 'Peki sen? Kötü bir yerde, onu düzeltmek için kalan biri, hangi gün ortağı olur?',
  'İzleyicinin sorusu; hüküm açık.')
b('H09', H, 'Seneca bir zorbanın yanında duran filozoftu. Yüz yıl sonra tahta bir filozof oturdu: Marcus Aurelius. Onun kendine yazdığı notlar, serinin sıradaki bölümünde, ekranda.',
  'Bitiş köprüsü (brif). "Ekranda" son 20 sn içinde (seslendirmeden sonra ölçülür).')

json.dump({'voice': 'Emrullah (voice_id seslendirmeden önce creative_list_voices ile bulunacak)',
           'revizyon': 'rev1 (2 Aralık 2026): K2 taslağı',
           'not': 'Kısaltmalar tools/senaryo_uret.py başında. İskelet: Kahramanın Yolculuğu, çerçeveli (uretim_plani.md §5). Alıntılar bizim Türkçemiz, Latinceden.',
           'segments': S}, open(os.path.join(ROOT, 'senaryo.json'), 'w'), ensure_ascii=False, indent=1)
w = sum(len(re.sub(r'["“”]', '', s['alt']).split()) for s in S)
print(len(S), 'segment', w, 'kelime', f'~{w/1.9/60:.1f} dk (1,9 kelime/sn)')
