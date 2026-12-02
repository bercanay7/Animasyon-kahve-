"""Seneca senaryo kaynağı: tek tabloda (id, bölüm, alt, kaynak, işaret, [tts]). tts verilmezse alt'tan üretilir:
tırnaklar atılır (konuşan sözden önce adıyla anılır, Sokrates dersi), [calmly] eklenir. Sayıların okunuşu tts'te elle yazılır.
Kaynak kısaltmaları: TAC = kaynak/metin/01 (Tacitus, Church & Brodribb 1876; Latince 09/10), DIO = 03 (Cary 1925),
VB = 05 (Mutlu Yaşam Üzerine, Stewart 1889; Latince 11), CL = 07 (Merhamet Üzerine), EP = 08 (Mektuplar; çeviri Latinceden).
Alıntılar bizim Türkçemiz, Latinceden (merkezin K1 kararı). Kullanım: python3 tools/senaryo_uret.py → senaryo.json"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = []
# Okunuş (yalnız tts; altyazı özgün yazımla): Türkçe okuyucu 'c'yi 'ce' okur.
OKUNUS = [(r'Seneca', 'Seneka'), (r'Tacitus', 'Tasitus'), (r'Marcus', 'Markus')]
def b(i, bolum, alt, kaynak, isaret=None, tts=None, **k):
    t = tts or re.sub(r'["“”]', '', alt)
    for a_, b_ in OKUNUS: t = re.sub(a_, b_, t)
    d = {'id': i, 'bolum': bolum,
         'tts': '[calmly] ' + t, 'alt': alt, 'kaynak': kaynak}
    if isaret: d['isaret'] = isaret
    d.update(k); S.append(d)

K = 'Kanca'
b('A01', K, 'Roma, MS 49. Stoacı filozof Seneca\'ya bir öğrenci getiriliyor: on bir yaşında bir çocuk. Adı Neron.',
  'TAC XII.8 (01:017-021); doğum 15 Aralık 37 (Suetonius Nero 6.1, 04:073-074, 082 "XVIII. Kal. Ian."). Kapak A vaadi 0:00–0:08 (merkez K1 notu 3). "Stoacı" arama kelimesi (Fable Ö1, Ö6).',
  tts='Roma, milattan sonra kırk dokuz. Stoacı filozof Seneca\'ya bir öğrenci getiriliyor: on bir yaşında bir çocuk. Adı Neron.')
b('A02', K, 'On altı yıl sonra, yoksulluğu öğütleyen o filozof Roma\'nın en zengin adamlarından biri. Kır evinde, karısı Paulina ve iki dostuyla akşam yemeğinde.',
  'TAC XIV.52 (01:150-151); DIO 61.10.3 (03:023-024); VB XXI (05:052-053); TAC XV.60 (01:265-268). Kapak B vaadi ~0:10 (Fable Ö2). Sofra "Son Akşam Yemeği" dizilimine düşmez.')
b('A03', K, 'Askerler evi sarıyor. Gece bitmeden bir ölüm emri gelecek; gönderen, o öğrenci.',
  'TAC XV.60–61 (01:263-278: önce soru, sonra hüküm; Fable E3).', 'BEDEL 1')
b('A04', K, 'Tarihçi Tacitus anlatıyor: Seneca vasiyet tabletlerini istiyor. Vermiyorlar.',
  'TAC XV.62 (09:059 "poscit testamenti tabulas"; Jackson 02:046 "containing his will"). Var olan vasiyet (F15 ile tutarlı; Fable E4).')
b('A05', K, 'Dostlarına dönüyor: Size bırakabileceğim tek bir şey kaldı, diyor; ama en güzeli: hayatımın görüntüsü.',
  'TAC XV.62 (09:060-061 "imaginem vitae suae"). Tacitus\'un dolaylı sözü, "diyor" ile (Fable Ö5).', 'TEPKİ 1')
b('A06', K, 'Hangi görüntü?', 'D2 merakı; cevap H04–H06.', 'T merak (D2)')
b('A07', K, 'Ben bu hikâyede Seneca\'nın kalemine bakıyorum: on altı yıl boyunca bir zorbanın yanında yazdıklarına.',
  'Kurye "ben" 1. Kullanıcının okuması: göz Seneca\'nın kendi kalemi (Fable Ö4).')
b('A08', K, 'Ve bir soruya: Seneca, Neron\'u neden bırakamadı?',
  'Başlığın sorusu (D1); cevap E03–E05, E09, F03.', 'T merak (D1, başlık)')

B = 'Hoca'
b('B01', B, 'MS 41. Sarayda bir suçlama, Seneca\'ya bir ceza: çorak bir adaya sürgün.',
  'DIO 60.8.5 (13:024-025); 61.10.2 (03:021-022 "island"); HEL 6.5 "hoc saxum" (11:128). Ada adı Latincede yok: ad verilmez.',
  tts='Milattan sonra kırk bir. Sarayda bir suçlama, Seneca\'ya bir ceza: çorak bir adaya sürgün.')
b('B02', B, 'Yüz elli yıl sonra yazan bir tarihçiye göre, adadan saraya övgü dolu bir kitap gönderiyor; sonra utanıp ortadan kaldırıyor.',
  'DIO 61.10.2 (03:020-023). Kalemin ilk işi (okuma). Dio adı açıklamada.')
b('B03', B, 'Sekiz yıl sonra imparatorun yeni karısı onu geri çağırıyor: oğlunu tahta hazırlıyor, ona ünlü bir hoca istiyor.',
  'TAC XII.8 (01:017-021). Süre çıkarım (41→49). Fable Ö23.')
b('B04', B, 'Bir filozof bir çocuğa ne öğretir?', 'Bölüm sorusu; cevap B05, C01–C03.', 'T bölüm sorusu')
b('B05', B, 'Seneca ona konuşmayı öğretiyor: söz sanatını.',
  'TAC XIII.2 (01:028); XIV.55 (01:196).')
b('B06', B, 'MS 54: imparator ölüyor. On altı yaşındaki öğrenci tahta çıkıyor.',
  'Doğum Aralık 37 → Ekim 54: 16 (K2 DOGRULAMA, KISMEN).',
  tts='Milattan sonra elli dört: imparator ölüyor. On altı yaşındaki öğrenci tahta çıkıyor.')
b('B07', B, 'Cenazede genç imparator bir övgü konuşması okuyor. Konuşmayı hocası yazmış.',
  'TAC XIII.3 (01:039-044).')
b('B08', B, 'Yaşlılar fısıldaşıyor: başkasının sözüyle konuşan ilk imparator.',
  'TAC XIII.3 (01:045-047).')
b('B09', B, 'Tacitus\'a göre ilk yıllarda sarayda yeni cinayetleri iki kişi durduruyor: Seneca ve muhafız komutanı.',
  'TAC XIII.2 (01:025-030). "Cesaret" kefesinin olayı (Fable E5); E02\'deki komutanı eker.')

C = 'Ayna'
b('C01', C, 'Seneca öğrencisine bir kitap yazıyor: Merhamet Üzerine.', 'CL I.1 (07:012; Latince 11:067).')
b('C02', C, 'İlk cümlesi: Merhamet üzerine yazmaya karar verdim, Neron Sezar; sana ayna olayım diye.',
  'CL I.1.1 (11:067 "Scribere de clementia, Nero Caesar, institui, ut… speculi vice fungerer"). Fable Ö18.')
b('C03', C, 'Aynadaki imparator kendine şunu söylüyor: Ölümün ve hayatın hakemi benim. Kılıcım kınında.',
  'CL I.1.2–3 (07:019-020, 030; Latince 09:213 "Conditum… ferrum"). F03 "kılıçla bitirmek" ile bağ (Fable Ö19).')
b('C04', C, 'Tahta gerçekten bir filozof ancak yüz yıl sonra oturacak: Marcus Aurelius.',
  'Marcus ekimi; 161\'de imparator (genel bilgi).')
b('C05', C, 'Ama MS 59\'da Neron annesini öldürtüyor.',
  'TAC XIV.7–8. Tek cümle, olay; ayrıntı ve görüntü yok (brif).',
  tts='Ama milattan sonra elli dokuzda Neron annesini öldürtüyor.')
b('C06', C, 'Senatoya imparatorun adına bir mektup gidiyor: annesi komplo kurmuş, ölümü devletin talihiymiş.',
  'TAC XIV.11 (01:135-142).')
b('C07', C, 'Tacitus\'a göre Roma\'da kınanan Neron değil, o mektubu yazan Seneca oluyor.',
  'TAC XIV.11 (01:145-146).', 'BEDEL (taksit)')

D = 'Servet'
b('D01', D, 'Bu arada hocanın serveti büyüyor: bahçeler, kır evleri, uzak eyaletlerde faize verilmiş paralar.',
  'TAC XIV.52–53 (01:150-152, 177-179); XIII.42 (01:070 "boundless usury").')
b('D02', D, 'Yargılanan yaşlı bir senatör, Seneca\'nın düşmanı, herkese soruyor: Hangi felsefeyle, dört yılda üç yüz milyon sestertius?',
  'TAC XIII.42 (01:055-069: Suillius sanık, sözleri Seneca\'ya taşınıyor; 09:027 "ter milies sestertium"). Ad verilmez. Fable Ö8.',
  tts='Yargılanan yaşlı bir senatör, Seneca\'nın düşmanı, herkese soruyor: hangi felsefeyle, dört yılda üç yüz milyon sesters?')
b('D03', D, 'Yüz elli yıl sonra yazan o tarihçi ayrıntı da veriyor: fildişi ayaklı, birbirinin aynı beş yüz masa. Ve bir suçlama: zorbalığa karşı yazıp bir zorbanın hocası olmak.',
  'DIO 61.10.3 (03:024-025) ve 61.10.2 (03:018-019 "while denouncing tyranny, he was making himself the teacher of a tyrant"). Kapak B görüntüsü, kapak A yazısının kaynağı.')
b('D04', D, 'Zengin bir filozof bunu nasıl savunur?', 'Bölüm sorusu (D4); cevap D05–D09.', 'T merak (D4)')
b('D05', D, 'Seneca\'nın cevabı kendi kitabında. Mutlu Yaşam Üzerine\'de bir eleştirmeni konuşturuyor.',
  'VB XVII (05:012).', 'Y')
b('D06', D, 'Eleştirmen soruyor: Neden yaşadığından daha cesur konuşuyorsun? Neden şarabın senden yaşlı? Neden karının küpeleri bir zenginin evi değerinde?',
  'VB XVII.1–2 (05:013-020). Kendi Türkçemiz, Latinceden. Küpe: genel eleştirmenin sorusu; Paulina\'ya atfedilmez.')
b('D07', D, 'Seneca cevap veriyor: Ben bilge değilim. Erdemden söz ediyorum, kendimden değil.',
  'VB XVII.3 (05:028) ve XVIII.1 (05:039).')
b('D08', D, 'Ve ekliyor: yaşamadığım ama yaşamam gerektiğini bildiğim hayatı övmeye devam edeceğim. Erdemin çok gerisinden, aksayarak da olsa.',
  'VB XVIII.2 (05:042-044). Seneca\'nın sözü, D07\'nin devamı.',
  tts='Ve ekliyor: yaşamadığım ama yaşamam gerektiğini bildiğim hayatı övmeye devam edeceğim. Erdemin çok gerisinden, aksayarak da olsa.')

E = 'Gitmek'
b('E01', E, 'Bir zorbadan nasıl izin istenir?', 'Bölüm sorusu.', 'T bölüm sorusu')
b('E02', E, 'MS 62. O komutan ölüyor. Saray Seneca\'ya kapanmaya başlıyor.',
  'TAC XIV.51–52 (01:148-149). B09\'da ekildi.', tts='Milattan sonra altmış iki. O komutan ölüyor. Saray Seneca\'ya kapanmaya başlıyor.')
b('E03', E, 'Seneca imparatorun karşısına çıkıyor: Bu, yanındaki on dördüncü yılım, diyor. Servetimi geri al, beni bırak.',
  'TAC XIV.53–54 (10:080-081 "quartus decimus annus"; 01:187-188). Fable Ö17.', 'D1 cevabı (1)')
b('E04', E, 'Neron cevap veriyor: Sana hemen cevap verebiliyorsam, bunu da sen öğrettin. Gidersen insanlar senin ölçülülüğünü değil, benim zalimliğimi konuşur.',
  'TAC XIV.55–56 (01:195-196, 215-217).')
b('E05', E, 'Sonra ona sarılıyor ve öpüyor.',
  'TAC XIV.56 (01:219). Görüntü: tek kollu, omuzdan; dudak yok.', 'BEDEL 2 (taksit)')
b('E06', E, 'Nefretini sahte okşayışlarla örtmek onun huyuydu. Seneca teşekkür ediyor. Bir zorbayla her konuşma böyle biter, diye yazıyor Tacitus.',
  'TAC XIV.56 (01:219-221). Atıf bir kez (Fable Ö20).')
b('E07', E, 'Ama artık kalabalığı kapıda bırakıyor, kente nadiren iniyor; hastaymış ya da kitaplarına gömülmüş gibi.',
  'TAC XIV.56 (01:221-223).', 'TEPKİ 2')
b('E08', E, 'Bu yıllardan bir mektubunda karısı Paulina\'yı anlatıyor. Ateşlenince kentten hemen ayrılmak istiyor; Paulina onu tutmaya çalışıyor.',
  'EP 104.1 (08:085-088).')
b('E09', E, 'Seneca yazıyor: Biliyorum, onun soluğu benimkine bağlı. Onu kollamak için kendimi kollamaya başladım.',
  'EP 104.2 (Latince 09:281-282 "spiritum illius in meo verti… ut illi consulam, mihi consulere"). Kendi çevirimiz (Fable Ö15).')
b('E10', E, 'MS 64. Anlatılana göre Seneca bir kez daha izin istiyor: uzak bir kır evine çekilmek. Yine bırakılmıyor. Neron onu zehirletmeyi deniyor; Seneca artık yalnızca yabani meyve yiyor, dereden su içiyor.',
  'TAC XV.45 (10:132-134 "ferebatur", "tradidere quidam"); zehir XV.60\'ta olgu (01:258-259). Tek çekince başta (Fable Ö16). Yangın anılmaz.', 'D1 cevabı (2)',
  tts='Milattan sonra altmış dört. Anlatılana göre Seneca bir kez daha izin istiyor: uzak bir kır evine çekilmek. Yine bırakılmıyor. Neron onu zehirletmeyi deniyor; Seneca artık yalnızca yabani meyve yiyor, dereden su içiyor.')

F = 'Son gece'
b('F01', F, 'Neron hocasını nasıl bırakır?', 'Bölüm sorusu; başlığın tersi (Fable E6).', 'T bölüm sorusu')
b('F02', F, 'MS 65. Neron\'a karşı bir komplo ortaya çıkıyor. Sorguda bir sanık Seneca\'nın adını veriyor.',
  'TAC XV.56 (01:240-245).', tts='Milattan sonra altmış beş. Neron\'a karşı bir komplo ortaya çıkıyor. Sorguda bir sanık Seneca\'nın adını veriyor.')
b('F03', F, 'Tacitus\'a göre suçu kanıtlanmış değil; Neron zehrin yapamadığını kılıçla bitirmek istiyor.',
  'TAC XV.60 (01:257-259).', 'D1 cevabı (3)')
b('F04', F, 'Kır evine gelen subay önce bir soru soruyor. Seneca cevap veriyor: Neron benim yaltaklanmamı değil, açık sözümü daha çok gördü.',
  'TAC XV.60–61 (01:263-274). Seneca\'nın son savunması (Fable E3 fırsatı).')
b('F05', F, 'Aynı gece bir yüzbaşı emri getiriyor: Seneca ölecek. Başka bir sanığa tanınmayan şey ona tanınıyor: ölümünü kendi eliyle gerçekleştirecek.',
  'TAC XV.60–61 (01:253-254 Lateranus\'a "mortis arbitrium" tanınmadı; 01:276 Neron "gönüllü ölüme hazırlanıyor mu?"; 09:056-057 "necessitatem ultimam"). İdam çerçevesi (Fable E2). "Kendi eliyle" kaynağın olay sırasından çıkarım, KISMEN.', 'BEDEL 1 (dönüş)')
b('F06', F, 'Seneca hiç sarsılmıyor. Ağlayan dostlarına soruyor: Felsefenin öğütleri nerede? Bunca yıl kötülüğe karşı yaptığımız hazırlık nerede?',
  'TAC XV.62 (01:286, 290-292).', 'TEPKİ 1')
b('F07', F, 'Ve ekliyor: Neron\'un zalimliğini bilmeyen var mıydı? Annesini, kardeşini öldürdü; geriye hocasını öldürmek kalmıştı.',
  'TAC XV.62 (01:292-294).')
b('F08', F, 'Sonra Paulina\'ya sarılıyor. Yasını ömür boyu taşımamasını, erdemle geçmiş bir hayatın hatırasıyla avunmasını istiyor.',
  'TAC XV.63 (09:068-070 "vitae per virtutem actae"). Fable Ö13: "ben bilge değilim" diyen adam (D07) son gece hayatına erdemli diyor.')
b('F09', F, 'Paulina cevap veriyor: kendisi de ölecek. Seneca karşı çıkmıyor.',
  'TAC XV.63 (09:070 "sibi quoque destinatam mortem"). Alıntı çıkarıldı (Fable Ö25: güzelleme riski).', 'TEPKİ (Paulina)')
b('F10', F, 'Aynı anda, aynı bıçakla damarlarını açıyorlar.',
  'TAC XV.63 (09:073-074 "eodem ictu brachia ferro exsolvunt"). Yöntem bir kez, kaynağın diliyle; görüntüde yok (buhar, gölge, örtü). Ayrıntı alınmadı. Fable Ö14 (b).', 'BEDEL 1')
b('F11', F, 'Yaşlı, zayıf bedeninde ölüm gecikiyor. Paulina\'nın acısını görüp kendisi de sarsılmaktan korkuyor ve onu başka bir odaya gönderiyor.',
  'TAC XV.63 (01:305-309).')
b('F12', F, 'Sonra kâtiplerini çağırıyor ve onlara uzun uzun yazdırıyor.',
  'TAC XV.63 (01:309-310). D3 açılır (Fable E8: "kâtip").', 'T merak (D3)')
b('F13', F, 'Öteki odaya Neron\'un emri yetişiyor: Paulina ölmeyecek. Nedeni tanıdık: zalimliğinin daha çok konuşulmasını istemiyor. Hocasını bırakmadığı gün de bunu söylemişti.',
  'TAC XV.64 (01:313-314); E04 ile ayna (01:215-217). Tacitus\'un sırası: kurtarma zehirden önce (Fable Ö7, Ö9).')
b('F14', F, 'Askerlerin isteğiyle köleleri kollarını sargıyla bağlıyor. Paulina o sırada kendinde miydi, bilinmiyor.',
  'TAC XV.64 (09:082 "incertum an ignarae"). Fable Ö11.')
b('F15', F, 'Seneca\'nın ölümü hâlâ gelmiyor. Hekim dostundan, Atina\'da halkın kararıyla ölüme mahkûm edilenlere verilen zehri istiyor.',
  'TAC XV.64 (01:320-324; 09:087-088). Zehrin adı verilmez.')
b('F16', F, 'Sokrates\'in içtiği zehir.', 'Seri dikişi. Seneca EP 13.14 "Cicuta magnum Socratem fecit" (09:258).')
b('F17', F, 'İçiyor. Boşuna; bedeni çoktan soğumuş.', 'TAC XV.64 (01:324-325 "frustra"). Fable Ö24.')
b('F18', F, 'Sonunda bir hamamın buharına taşınıyor ve orada ölüyor. Cesedi törensiz yakılıyor; bunu yıllar önce, en zengin günlerinde vasiyetine eklemişti.',
  'TAC XV.64 (01:325-330). Su serpme ve Jüpiter sözü alınmadı. F19\'dan önce (Fable Ö10).')
b('F19', F, 'Bence Seneca yıllarca bir zorbayı içeriden yumuşatabileceğine inandı. O gece, o inancın faturası geldi.',
  'Kurye "ben" 2 (bedel anında yargı); "on altı yıl" → "yıllarca" (Fable E5: E03, E10 ile çelişmesin). Hüküm H07\'de açık.', 'M (işaretli okuma)')

G = 'Paulina'
b('G01', G, 'Roma\'da bir söylenti dolaşıyor: Paulina, Neron\'dan korktuğu sürece kocasıyla ölmenin şanını istedi; kurtulma umudu doğunca hayatın tatlılığına yenildi.',
  'TAC XV.64 (01:315-318; 09:082-084). Özne açık (Fable E1).')
b('G02', G, 'Tacitus bunu aktarırken bir not düşüyor: halk hep en kötüsüne inanır. Söz başka, yapılan başka: Roma aynı suçlamayı önce kocasına yöneltmişti.',
  'TAC XV.64 (09:082 "vulgus ad deteriora promptum"); D02–D06 ile ayna (Fable Ö12). Dio\'nun farklı anlatısı (62.25) kesildi: Fable kesme listesi 1, RAPOR K2.', 'M')
b('G03', G, 'Paulina birkaç yıl daha yaşadı ve kocasının anısına bağlı kaldı. Yüzü ve bedeni öyle solgundu ki, o gece ondan ne kadar hayat gittiği görülüyordu.',
  'TAC XV.64 (01:318-320; 09:085-086).')

H = 'Görüntü'
b('H01', H, 'Elli yıl sonra Tacitus masasında bu geceyi yazıyor. Seneca\'nın son gece yazdırdıklarını aktarmıyor: nasılsa herkes okuyabiliyor.',
  'TAC XV.63 (01:309-311; "quae in vulgus edita… invertere supersedeo"). Fable Ö18.', 'Y')
b('H02', H, 'Bugün o metin yok. Herkesin okuyabildiği şey kaybolmuş.',
  'D3 cevabı (olay). Günümüze ulaşmadığı: K4 açıklama künyesinde ikincil kaynakla.', 'D3 cevabı')
b('H03', H, 'Geriye hangi görüntü kaldı?', 'D2\'nin dönüşü.', 'T')
b('H04', H, 'Elde iki görüntü var: bir zorba için yazan el ve buharın içindeki yaşlı adam.',
  'D2 cevabı (Fable E7).')
b('H05', H, 'Bugün raflarda onun öğütleri satılıyor: sakin ol, zamanını boşa harcama.',
  'Rakip rafı ve kullanıcının eleştirisi; BV I, EP 1 (08:015-027). Kanal ya da kitap anılmaz.')
b('H06', H, 'O öğütleri yazan adamın on altı yılı ise rafta yok.',
  'Olaydan sonra tek cümle (Fable E7).', 'M')
b('H07', H, 'Peki sen? Düzeltirim diye kaldığın yerin, hangi gün ortağı olursun?',
  'İzleyicinin sorusu; hüküm açık (Fable E9).')
b('H08', H, 'Seneca bir zorbanın yanında duran filozoftu. Yüz yıl sonra tahta bir filozof oturdu: Marcus Aurelius. Onun kendine yazdığı notlar serinin sıradaki bölümünde. Seri, ekranda.',
  'Bitiş köprüsü. "Ekranda" seri listesine bakar (18–22 Aralık arası Marcus yayında değil; Fable Ö29). Ses bitince 6–8 sn kuyruk.')

json.dump({'voice': 'Emrullah (voice_id seslendirmeden önce creative_list_voices ile bulunacak)',
           'revizyon': 'rev2 (2 Aralık 2026): kullanıcının okuması + Fable senaryo okuması (fable/senaryo_okumasi.md: 9 engelleyici, 29 öneri) işlendi',
           'not': 'Kısaltmalar tools/senaryo_uret.py başında. İskelet: Kahramanın Yolculuğu, çerçeveli (uretim_plani.md §5). Alıntılar bizim Türkçemiz, Latinceden.',
           'segments': S}, open(os.path.join(ROOT, 'senaryo.json'), 'w'), ensure_ascii=False, indent=1)
w = sum(len(re.sub(r'["“”]', '', s['alt']).split()) for s in S)
print(len(S), 'segment', w, 'kelime', f'~{w/1.9/60:.1f} dk (1,9 kelime/sn)')
