"""Senaryo kaynağı (Marcus Aurelius): tek tabloda (id, bölüm, alt, kaynak, işaret, [tts]). tts verilmezse alt'tan üretilir:
tırnaklar atılır (konuşan sözden önce adıyla anılır, Sokrates dersi), [calmly] eklenir. Sayıların okunuşu tts'te elle yazılır.
Kısaltmalar: KD Kendime Düşünceler (Yunanca Leopold 1908; Long 1862, Haines 1916 ile sınanır) · DIO Cassius Dio, Cary numarası
(Boissevain LXXI = 72) · HA Historia Augusta, Marcus (Latince). Alıntılar özgünden bizim Türkçemiz.
Kullanım: python3 tools/senaryo_uret.py  → senaryo.json"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = []
# Okunuş (tts'te): Türkçe ses Latin adları yazıldığı gibi okur; okunuş denemesinde sınanır (K2 kredi hesabı).
OKUNUS = [('Marcus', 'Markus'), ('Aurelius', 'Avrelius'), ('Cassius', 'Kasius'), ('Commodus', 'Kommodus'), ('Quadi', 'Kuadi'), ('Carnuntum', 'Karnuntum')]
def b(i, bolum, alt, kaynak, isaret=None, tts=None, **k):
    x = tts or re.sub(r'["“”]', '', alt)
    for a, c in OKUNUS: x = x.replace(a, c)
    d = {'id': i, 'bolum': bolum, 'tts': '[calmly] ' + x, 'alt': alt, 'kaynak': kaynak}
    if isaret: d['isaret'] = isaret
    d.update(k); S.append(d)

K = 'Kanca'
b('A01', K, 'Tuna kıyısında bir ordu çadırı. Kandilin ışığında bir adam, kimse okusun diye yazılmamış bir deftere yazıyor.',
  'İşaretli canlandırma (çadır, kandil). Defterin hitabı hep "sen"; başlıksız (Long girişi 761–771). Kapak A vaadi 0:00–0:05.', 'T merak (D1 tohumu)')
b('A02', K, 'Kendine "sen" diye sesleniyor: "Dikkat et, Sezarlaşma. O boyaya boyanma."',
  'KD VI.30 "ὅρα μὴ ἀποκαισαρωθῇς, μὴ βαφῇς" (Leopold 404). Görüntü: defter satırı Yunanca, okunaksız; Türkçesi seste.',
  tts='Kendine sen diye sesleniyor: Dikkat et, Sezarlaşma. O boyaya boyanma.')
b('A03', K, 'Bu adam Roma İmparatoru Marcus Aurelius. Dünyanın en güçlü adamı.',
  'Kimlik cümlesi kancada tek cümle (köprü yok).')
b('A04', K, 'Aynı adam bir gün, kendisine ihanet edenlerin mektuplarını okumadan yok ettirdi.',
  'DIO 72.29.2 (Yunanca K2: DOGRULAMA). Kapak B vaadi ~0:12. "Yaktı" değil "yok ettirdi": Dio\'nun fiili K2\'de (ἀνεῖλεν/κατέκαυσε?).', 'T merak (D2)')
b('A05', K, 'Adlarını bile öğrenmek istemedi.',
  'DIO 72.29.2 "not learn even the name". Kapak B yazısı "ADLARINI BİLMEK İSTEMEDİ" burada karşılanır.')
b('A06', K, 'Ben bu hikâyede imparatora değil, defterine bakıyorum. Ve o defteri bugün okuyan bize.',
  'Kurye "ben" 1 (göz ilanı).')
b('A07', K, 'Bugün Kendime Düşünceler diye okuduğumuz bu defter, bize nasıl geldi?',
  'Merak D1; cevap G03–G05 (olay: piskoposun yenilettiği nüsha, 1559 baskısı, kayıp el yazması).', 'T merak (D1)')

B = 'Filozof çocuk'
b('B01', B, 'Roma. Geç bir Roma kaynağına göre, on iki yaşında bir çocuk kaba bir Yunan pelerini giyiyor ve yerde yatıyor.',
  'HA Marcus 2.6 (pallium, humi cubaret). Bölümün tek çekincesi ("geç bir Roma kaynağı") burada, sahnenin başında; HA\'nın sonraki kullanımları (13.3 veba) işaretsiz.')
b('B02', B, 'Filozoflar böyle yaşar diye. Annesi yalvarınca, yere bir post serilmesine razı oluyor.',
  'HA 2.6 "vix autem matre agente instrato pellibus lectulo accubaret".')
b('B03', B, 'Hocalarından biri bir gün ona kendi kitaplığından bir defter veriyor: köle doğmuş bir filozofun, Epiktetos\'un ders notları.',
  'KD I.7 "τὸ ἐντυχεῖν τοῖς Ἐπικτητείοις ὑπομνήμασιν, ὧν οἴκοθεν μετέδωκε" (Rusticus; ad verilmez). Seri göz kırpışı (merkez: tek cümle). "Bir gün" ve yaş: metin vermiyor.')
b('B04', B, 'Marcus bunu, kendi defterinde hocalarına teşekkür ettiği sayfada sayar.',
  'KD Kitap I (teşekkür listesi). Olay olarak: defterin ilk kitabı bir teşekkür listesi.')
b('B05', B, 'On yedi yaşında hayatı değişiyor: imparator onu tahtın varisleri arasına alıyor.',
  'HA 5.1–6 (on sekizinci yaşında evlat edinme; Hadrianus adsız). Yaş K2: "on sekizinci yaşında" = 17.')
b('B06', B, 'Yirmi üç yıl sonra, 161\'de, tahta oturuyor. Dünyanın en güçlü adamı artık bir filozof.',
  '138 → 161 (K2). Platon\'un sözü (HA 27.7) kullanılmadı: ad sınırı ve seri ipi filmde söylenmez (merkez).',
  tts='Yirmi üç yıl sonra, yüz altmış bir yılında, tahta oturuyor. Dünyanın en güçlü adamı artık bir filozof.')

C = 'Veba ve savaş'
b('C01', C, 'Ama tahtta onu bekleyen ilk şey felsefe değil.', 'Bölüm köprüsü (olaya bağlanır, C02).', 'T bölüm sorusu')
b('C02', C, 'Doğudan dönen ordu yanında bir salgın getiriyor. Roma\'da ölüleri arabalarla taşıyorlar.',
  'HA 13.3 "tanta autem pestilentia fuit ut vehiculis cadavera sint exportata serracisque". Doğudan gelişi: HA Verus 8.1–2 (K2). Dram ölçüsü: siluet, arabalar uzakta, kalabalıkta siluetler değmez.')
b('C03', C, 'Aynı yıllarda kuzeyden kabileler Tuna\'yı geçiyor.', 'HA 12.13, 14.1 (Marcomanni savaşı; K2).')
b('C04', C, 'Hazine boş. İmparator yeni vergi koymuyor; sarayın eşyalarını, karısının mücevherlerini Forum\'da satışa çıkarıyor.',
  'DIO 72 parçaları (Cary numarası K2; Yunanca); HA 17.4–5.')
b('C05', C, 'Sonra kendisi Tuna kıyısına gidiyor. Filozof imparator yıllarını ordugâhlarda geçirecek.', 'HA 14, 17; Long girişi 170–177.')
b('C06a', C, 'Dönemin bir senatörü, tarihçi Dio, onu orada şöyle anlatır: bedeni zayıf, soğuğa dayanamıyor; çok az yiyor, o da yalnız geceleri.',
  'DIO 72.6.4 (Cary bölüm 6; Yunanca K2). Okuyucu Dio ilk perdede ekilir.')
b('C06b', C, 'Savaşın arasında davaları dinliyor; aynı davaya on bir, on iki gün ayırdığı oluyor, kimi zaman geceleri de.',
  'DIO 72.6.1–2.')
b('C06', C, 'Defterin bazı sayfaları bu ordugâhlardan kalma. Bir bölümün sonunda şu not var: Quadi\'lerin ülkesinde, Granua kıyısında.',
  'KD Kitap I sonu "Τὰ ἐν Κουάδοις πρὸς τῷ Γρανούᾳ" (Leopold 061).',
  tts='Defterin bazı sayfaları bu ordugâhlardan kalma. Bir bölümün sonunda şu not var: Kuadilerin ülkesinde, Granua kıyısında.')
b('C07', C, 'Bir başka yerde: Carnuntum\'da.', 'KD "Τὰ ἐν Καρνούντῳ" (Leopold 102; II sonu mu III başı mı: K2, anlatım yer belirtmiyor).',
  tts='Bir başka yerde: Karnuntum\'da.')
b('C08', C, 'Bir sayfada kendine bir örümcek anlatıyor.', 'KD X.10.')
b('C09', C, 'Örümcek bir sinek yakalayınca övünür. Biri bir tavşan yakalayınca övünür, biri bir yaban domuzu, biri de Sarmatları.',
  'KD X.10 (Ἀράχνιον μυῖαν θηράσαν μέγα φρονεῖ… ἄλλος Σαρμάτας). Balık ve ayı kısaltıldı.')
b('C10', C, 'Sonra soruyor: "İlkelerine bakarsan, hepsi soyguncu değil mi?"', 'KD X.10 "οὐχὶ λῃσταὶ οὗτοι, ἐὰν τὰ δόγματα ἐξετάζῃς;"',
  tts='Sonra soruyor: İlkelerine bakarsan, hepsi soyguncu değil mi?')
b('C11', C, 'Sarmatlara karşı savaşan ordunun başında kendisi var. Savaşı bırakmıyor.', 'Long dipnotu (6071); DIO 72.16 (Iazyges/Sarmatlar; K2).', 'BEDEL 1 / TEPKİ 1')
b('C12', C, 'Bir başka sayfada Epiktetos\'tan bir cümle kopyalıyor: "Çocuğunu öperken içinden, yarın belki öleceksin, de."',
  'KD XI.34 (Epiktetos III.24.88). Seri dikişi ikinci kez, kaynağın içinde.',
  tts='Bir başka sayfada Epiktetos\'tan bir cümle kopyalıyor: Çocuğunu öperken içinden, yarın belki öleceksin, de.')
b('C13', C, 'Marcus çocuklarının çoğunu küçükken kaybetti. Oğullarından yalnız biri büyüyecek: Commodus.',
  'Çocuk sayısı K2 (telifsiz kaynak yoksa sayı verilmez). Commodus ilk perdede ekilir (doruk kuralı). Görüntü: küçük siluetler, mezar yok.')

D = 'İhanet'
b('D01', D, 'Peki bu defter, gerçek bir ihanetle karşılaşınca ne yapıyor?', 'Bölüm sorusu; cevap D08 ve E06–E08 (olay).', 'T bölüm sorusu (D3)')
b('D02', D, 'Yıl 175. İmparatorun en güvendiği generali Avidius Cassius, Doğu\'daki orduların başında.',
  'DIO 72.22.2–3; HA Avidius Cassius (K2).', tts='Yıl yüz yetmiş beş. İmparatorun en güvendiği generali Avidius Kasius, Doğudaki orduların başında.')
b('D03', D, 'Bir söylenti yayılıyor: Marcus ölmüş. General kendini imparator ilan ediyor.',
  'DIO 72.22.3–23 (söylenti; Faustina\'nın payı anlatılmaz).', tts='Bir söylenti yayılıyor: Markus ölmüş. General kendini imparator ilan ediyor.')
b('D04', D, 'Ama Marcus ölmemiş.', 'Olay.')
b('D05', D, 'Tarihçi Dio, Marcus\'un bu haber üzerine askerlerine yaptığı konuşmayı aktarır.',
  'DIO 72.24–26. Okuyucu ekimi: Dio adı burada (ilk perde). "Konuşmayı aktarır": antik tarihçilerin konuşmaları kendi kalemidir; "aktarır" yeterli, ikinci çekince yok.')
b('D06', D, 'Marcus\'a göre korkulacak tek bir şey var: generalin kendini öldürmesi, ya da birinin onu öldürmesi.',
  'DIO 72.26.1 (Cary metni satır 98–101; Yunanca K2).')
b('D07', D, 'Çünkü o zaman büyük bir ödülden mahrum kalacak.', 'DIO 72.26.2.')
b('D08', D, 'Ödül şu: kendisine haksızlık edeni affetmek. Dostluğu bozana dost kalmak.', 'DIO 72.26.2.', 'T cevap (D3) / ÖDÜL')

E = 'Okunmayan mektuplar'
b('E01', E, 'Üç ay sonra yeni bir haber geliyor.', 'DIO 72.27.3 ("üç ay altı gün").')
b('E02', E, 'Avidius Cassius yolda kendi subaylarından birinin saldırısına uğramış ve öldürülmüş.',
  'DIO 72.27.3 (bir yüzbaşı yaraladı, bir başkası öldürdü; K2 Yunanca). Dram ölçüsü: uzak siluet, kan yok.',
  tts='Avidius Kasius yolda kendi subaylarından birinin saldırısına uğramış ve öldürülmüş.')
b('E03', E, 'Başını kesip Marcus\'a getiriyorlar. Marcus bakmıyor; gömülmesini emrediyor.',
  'DIO 72.28.1; HA 25.2–3. Görüntüde baş yok: örtülü sepet, bakmayan yüz.')
b('E04', E, 'Bence bu hikâyenin bedeli burada: affetmeyi en büyük ödül sayan adamın elinden, o ödül alındı.',
  'Kurye "ben" 2 (yargı, bedel anı).', 'BEDEL 2 (doruk)')
b('E05', E, 'Sonra isyancıların sandıklarında bulunan yazılar önüne getiriliyor: kimin kime ne yazdığını gösteren mektuplar.',
  'DIO 72.29.2 (Pudens\'in sandıkları; ad verilmez).')
b('E06', E, 'Marcus hiçbirini okumuyor. Hepsini yok ettiriyor.', 'DIO 72.29.2.', 'TEPKİ 2')
b('E07', E, 'Dio nedenini de yazar: komplocuların adlarını öğrenip, istemeden onlardan nefret etmek zorunda kalmamak için.',
  'DIO 72.29.2 "in order that he might not learn even the name… and so be reluctantly forced to hate them".', 'T cevap (D2)')
b('E08', E, 'Aynı yerde ikinci bir anlatı da verir: mektupları imparatorun bir komutanı bulmuş ve "imparator kızarsa yalnız ben ölürüm" diyerek kendisi yakmış.',
  'DIO 72.29.2 (Verus\'un anlatısı; ad verilmez).',
  tts='Aynı yerde ikinci bir anlatı da verir: mektupları imparatorun bir komutanı bulmuş ve imparator kızarsa yalnız ben ölürüm diyerek kendisi yakmış.')
b('E09', E, 'Hangisi doğru, bilmiyoruz. Bildiğimiz şu: mektuplar okunmadan yok oldu; içlerindeki adları bugün de kimse bilmiyor.',
  'Olay olgu düzeyinde kapanır.', 'T cevap (D2) kapanış')
b('E09a', E, 'Aynı günlerde karısı da ölüyor.', 'DIO 72.29.1 (Faustina adsız; ölüm nedeni söylentisi anlatılmaz). Görüntü: boş sedir, örtü yüzde değil.')
b('E09b', E, 'Marcus senatoya bir mektup yazıyor: isyana katılanlardan hiçbiri öldürülmesin.', 'DIO 72.30.1.')
b('E09c', E, 'Ve ekliyor: "Benim saltanatımda hiçbiriniz, ne benim oyumla ne sizinkiyle öldürülmesin."', 'DIO 72.30.2.', 'TEPKİ 2b',
  tts='Ve ekliyor: Benim saltanatımda hiçbiriniz, ne benim oyumla ne sizinkiyle öldürülmesin.')
b('E10', E, 'Defterinin bir sayfası şöyle başlar: "Sabah kendine söyle: bugün nankörle, kibirliyle, hainle karşılaşacağım."',
  'KD II.1 (ἀχαρίστῳ, ὑβριστῇ, δολίῳ…). Kısaltılmış liste.',
  tts='Defterinin bir sayfası şöyle başlar: Sabah kendine söyle: bugün nankörle, kibirliyle, hainle karşılaşacağım.')
b('E11', E, 'Ve şöyle sürer: "Hiçbirine kızamam, hiçbirinden nefret edemem."',
  'KD II.1 "οὔτε ὀργίζεσθαι τῷ συγγενεῖ οὔτε ἀπέχθεσθαι αὐτῷ" (K2: tam yer ve anlamı: "akrabama", yani insan soyuna).',
  tts='Ve şöyle sürer: Hiçbirine kızamam, hiçbirinden nefret edemem.')

F = 'Doğan güneş'
b('F01', F, 'Ertesi yıl Marcus Atina\'ya gidiyor.', 'DIO 72.31.1 (176; Eleusis anlatılmaz).')
b('F02', F, 'Orada her bilim dalı için maaşlı hocalar atıyor. Kürsülerden biri, Aristoteles\'in okulunun.',
  'DIO 72.31.3; Aristoteles kürsüsü: Lukianos Eunuchos 3, Philostratos VS II.2 (K2). Bitiş ekranının tohumu.')
b('F02a', F, 'Roma\'ya döndüğünde halka yıllardır uzakta olduğunu söylüyor. Kalabalık "Sekiz!" diye bağırıyor, elleriyle de sekizi gösteriyor.',
  'DIO 72.32.1 (sekiz yıl, sekiz altın).', tts='Roma\'ya döndüğünde halka yıllardır uzakta olduğunu söylüyor. Kalabalık sekiz diye bağırıyor, elleriyle de sekizi gösteriyor.')
b('F02b', F, 'Marcus gülümsüyor, o da "sekiz" diyor; herkese o güne kadar görülmemiş bir bağış dağıtıyor.', 'DIO 72.32.1.',
  tts='Markus gülümsüyor, o da sekiz diyor; herkese o güne kadar görülmemiş bir bağış dağıtıyor.')
b('F03', F, 'Sonra yeniden Tuna\'ya, savaşa dönüyor. Bu kez yanında on altı yaşındaki oğlu Commodus var.',
  'Commodus doğum 31.08.161; Tuna\'ya çıkış 3.08.178 (HA notu; K2) → 16 yaşında.')
b('F04', F, 'Mart 180. Ordugâhta Marcus hastalanıyor.', 'Long girişi 271–275; DIO 72.33.4 (hekim söylentisi kullanılmaz).',
  tts='Mart yüz seksen. Ordugâhta Markus hastalanıyor.')
b('F05', F, 'Ölüm döşeğinde nöbetçi subay ondan o günün parolasını istiyor.', 'DIO 72.34.1 (χιλίαρχος, σύνθημα; K2).')
b('F06', F, 'Marcus diyor ki: "Doğan güneşe git. Ben artık batıyorum."', 'DIO 72.34.1.', 'TEPKİ 3',
  tts='Markus diyor ki: Doğan güneşe git. Ben artık batıyorum.')
b('F07', F, 'Doğan güneş, on sekiz yaşındaki Commodus\'tu.', 'Doğum 161 → Mart 180: 18.', 'T cevap (D4)')
b('F08', F, 'Babası kendine "Sezarlaşma" diye yazmıştı. Oğlu tahta çıkınca kendine Herkül adını verdi, Roma\'yı kendi kolonisi ilan etti.',
  'DIO 73.15.2 (Herkül; "Ölümsüz, Talihli Koloni"); HA Commodus 8.6–9. Son fatura (merkez: iki-üç cümle).', 'BEDEL 3',
  tts='Babası kendine Sezarlaşma diye yazmıştı. Oğlu tahta çıkınca kendine Herkül adını verdi, Roma\'yı kendi kolonisi ilan etti.')
b('F09', F, 'Dio, Marcus\'u anlattığı satırları şöyle bitirir: "Tarihimiz artık altından bir krallıktan, demir ve pas krallığına iniyor."',
  'DIO 72.36.4.', tts='Dio, Markus\'u anlattığı satırları şöyle bitirir: Tarihimiz artık altından bir krallıktan, demir ve pas krallığına iniyor.')

G = 'Defterin yolculuğu'
b('G01', G, 'Peki ya defter?', 'D1 dönüşü (çerçeve).', 'T merak (D1)')
b('G02', G, 'Onu yazdığı yıllarda kimse ondan söz etmiyor. İlk izleri yüzyıllar sonra çıkıyor.',
  'K2: çağdaş kaynaklarda defter yok mu; Themistios (4. yy) anışı.')
b('G03', G, 'Yaklaşık yedi yüz yıl sonra bir piskopos bir mektup yazıyor: elinde imparator Marcus\'un çok yararlı bir kitabı var; eskimiş, yenisini yazdırmış.',
  'Arethas, Demetrios\'a mektup (~907; K2 Yunanca). Ad verilmez.')
b('G04', G, '1559\'da Zürih\'te bir bilgin kitabı ilk kez basıyor. Kitabın bir adı yok; ona bir ad veriyor: Kendine.',
  'Xylander baskısı (yıl K2: Long 1558 diyor); başlık τὰ εἰς ἑαυτόν (Long 761–771).',
  tts='Bin beş yüz elli dokuzda Zürih\'te bir bilgin kitabı ilk kez basıyor. Kitabın bir adı yok; ona bir ad veriyor: Kendine.')
b('G05', G, 'Kullandığı el yazması sonra kayboluyor. Bugün okuduğumuz metin büyük ölçüde o baskıya ve bir Vatikan el yazmasına dayanıyor.',
  'Long girişi 761–766 (K2: Haines girişiyle).', 'T cevap (D1)')
b('G06', G, 'Bugün Kendime Düşünceler, kitapçıların kişisel gelişim raflarında duruyor.',
  'Arama kapısı ("kendime düşünceler"). Raf gözlemi: genel bilgi.')
b('G07', G, 'Bu defteri okurken akla hep bir sahne geliyor: okunmadan yok olan mektuplar.',
  'İşaretli okuma; birinci tekil yok (kurye "ben" yalnız A06 ve E04).', 'M (okuma)')
b('G08', G, 'Marcus başkalarının mektuplarını okumayı reddetti. Biz onun kimseye açmadığı defterini okuyoruz.',
  'Ayna; olgu iki yanda (E06, G06).')
b('G09', G, 'Bir okumaya göre bu defter de bir mektuptu; yalnız alıcısı kendisiydi. Biz o mektubu bize gelmiş gibi okuyoruz.',
  'İşaretli okuma; açılan merak (saygı mı, ihlal mi) okumayla kapanır, hüküm açık.', 'M (işaretli okuma)')
b('G10', G, 'Kimse okumayacak sansan, kendine ne yazardın? Ve birinin mektupları elinde olsa, okumadan yakabilir miydin?',
  'Son soru (izleyicinin hayatından; başlık ve kapak B).', 'SON SORU')
b('G11', G, 'Serinin son bölümünde, Marcus\'un kürsü kurduğu okula dönüyoruz: Atina\'dan kaçan filozofa, Aristoteles\'e. Ekranda.',
  'Bitiş ekranı (son 20 sn içinde "Ekranda"; seslendirmeden sonra süre − 20 ≤ ekranda ölçülür). Sıradaki: Aristoteles (26 Aralık).', 'BİTİŞ')

json.dump({'voice': 'Emrullah (voice_id seslendirmeden önce creative_list_voices ile bulunacak)',
           'revizyon': 'rev1 (2 Aralık 2026): K1 düzeltilmiş okuma (defter + okunmayan mektuplar); kaynak denetimi sürüyor',
           'not': 'Kısaltmalar: KD Kendime Düşünceler; DIO Cassius Dio (Cary numarası); HA Historia Augusta. Alıntılar özgünden bizim Türkçemiz. İskelet: çerçeveli Harmon.',
           'segments': S}, open(os.path.join(ROOT, 'senaryo.json'), 'w'), ensure_ascii=False, indent=1)
w = sum(len(s['alt'].split()) for s in S)
print(len(S), 'segment', w, 'kelime', f'~{w/1.9/60:.1f} dk (1,9 kelime/sn)')
