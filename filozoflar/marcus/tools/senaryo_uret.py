"""Senaryo kaynağı (Marcus Aurelius): tek tabloda (id, bölüm, alt, kaynak, işaret, [tts]). tts verilmezse alt'tan üretilir:
tırnaklar atılır (konuşan sözden önce adıyla anılır, Sokrates dersi), [calmly] eklenir. Sayıların okunuşu tts'te elle yazılır.
Kısaltmalar: KD Kendime Düşünceler (Yunanca Leopold 1908; Long 1862, Haines 1916 ile sınanır) · DIO Cassius Dio, Cary numarası
(Boissevain LXXI = 72) · HA Historia Augusta, Marcus (Latince). Alıntılar özgünden bizim Türkçemiz.
Kullanım: python3 tools/senaryo_uret.py  → senaryo.json"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = []
# Okunuş (tts'te): Türkçe ses Latin adları yazıldığı gibi okur; okunuş denemesinde sınanır (K2 kredi hesabı).
OKUNUS = [('Marcus', 'Markus'), ('Cassius', 'Kasius'), ('Commodus', 'Kommodus'), ('Quadi', 'Kuadi'), ('Carnuntum', 'Karnuntum')]
SAY = {}
def b(i, bolum, alt, kaynak, isaret=None, tts=None, **k):
    # kimlik bölüm harfi + sıra (rev2: ara kimlikler kaldırıldı; Fable Ö14)
    h = i[0]; SAY[h] = SAY.get(h, 0) + 1; i = f'{h}{SAY[h]:02d}'
    x = tts or re.sub(r'["“”]', '', alt)
    for a, c in OKUNUS: x = x.replace(a, c)
    d = {'id': i, 'bolum': bolum, 'tts': '[calmly] ' + x, 'alt': alt, 'kaynak': kaynak}
    if isaret: d['isaret'] = isaret
    d.update(k); S.append(d)

K = 'Kanca'
b('A', K, 'Tuna kıyısında bir çadır. Kandil ışığında bir adam kendine yazıyor.',
  'İşaretli canlandırma (çadır, kandil, gece kaynakta yok; DOGRULAMA 19). Kapak A vaadi 0:00–0:04 (Fable Ö1).')
b('A', K, 'Kendine "sen" diyor: "Sakın Sezarlaşma. İmparator moruna boyanma."',
  'KD VI.30 "ὅρα μὴ ἀποκαισαρωθῇς, μὴ βαφῇς" (leopold 00404). "Sakın": tts\'te ad ile emir ayrışsın (Fable E7).',
  tts='Kendine sen diyor: Sakın Sezarlaşma. İmparator moruna boyanma.')
b('A', K, 'Bu adam Roma İmparatoru Marcus Aurelius. Ve bir gün, kendisine ihanet edenlerin mektuplarını okumadan yok ettirecek.',
  'Kimlik + kapak B vaadi (~0:12; Fable Ö1). DIO 72.29.2 "διέφθειρε μηδὲν ἀναγνούς" (dio 00761); fiil "yok etti" (DOGRULAMA 1).', 'T merak (D2)')
b('A', K, 'Adlarını bile öğrenmek istemeyecek.', 'DIO 72.29.2 "ἵνα μηδ᾽ ὄνομά τινων τῶν ἐπιβούλων μάθῃ" (dio 00762). Kapak B yazısı burada.')
b('A', K, 'Ben bu hikâyede imparatora değil, defterine bakıyorum. Ve o defteri bugün okuyan bize.', 'Kurye "ben" 1 (göz ilanı).')
b('A', K, 'Bugün Kendime Düşünceler diye okuduğumuz bu defter, kimse için yazılmamıştı. Bize nasıl geldi?',
  'Arama kapısı ("kendime düşünceler") erken. Başlıksız, "sen" hitabı (long 761–771). Merak D1; cevap G bölümü.', 'T merak (D1)')

B = 'Filozof çocuk'
b('B', B, 'Roma. Geç bir Roma kaynağına göre, on iki yaşına giren bir çocuk filozof pelerini giyiyor ve yerde yatıyor.',
  'HA Marcus 2.6 "duodecimum annum ingressus habitum philosophi sumpsit … in pallio et humi cubaret" (ha_marcus_1 00036). Bölümün HA çekincesi burada, bir kez.')
b('B', B, 'Annesi yalvarınca, ancak küçük bir yatağa post serilmesine razı oluyor.', 'HA 2.6 "vix autem matre agente instrato pellibus lectulo accubaret" (Fable E4).')
b('B', B, 'Yıllar sonra bir hocası ona kendi kitaplığından bir armağan verecek: köle doğmuş Stoacı filozof Epiktetos\'un ders notları.',
  'KD I.7 "τοῖς Ἐπικτητείοις ὑπομνήμασιν, ὧν οἴκοθεν μετέδωκε" (Rusticus adsız). Seri göz kırpışı (merkez). "Stoacı": arama kapısı (Fable Ö13); terim Epiktetos bölümünde tanımlandı.')
b('B', B, 'Marcus bunu unutmuyor: defterinin ilk sayfaları, hocalarına bir teşekkür listesi.', 'KD Kitap I (Fable Ö11).')
b('B', B, 'On yedi yaşındayken imparator onu tahtın varisleri arasına alıyor. Haberi alınca sevinmekten çok korkuyor.',
  'HA 5.6 "octavo decimo aetatis anno adoptatus" (= 17); 5.3 "magis est deterritus quam laetatus" (ha_marcus_1 00044–00046). Hadrianus adsız.')
b('B', B, 'Yirmi üç yıl sonra, 161\'de, tahta oturuyor. Dünyanın en güçlü adamı, yerde yatmak isteyen o çocuk.',
  '138 → 161. Fable Ö8 (somut biten yankı).', tts='Yirmi üç yıl sonra, yüz altmış bir yılında, tahta oturuyor. Dünyanın en güçlü adamı, yerde yatmak isteyen o çocuk.')

C = 'Veba ve savaş'
b('C', C, 'Ama tahtta onu felsefe beklemiyor.', 'Bölüm köprüsü (Fable Ö14).', 'T bölüm sorusu')
b('C', C, 'Bir salgın imparatorluğu kasıp kavuruyor. Roma\'da ölüleri arabalarla taşıyorlar.',
  'HA 13.3 "ut vehiculis cadavera sint exportata serracisque" (ha_marcus_1 00074). Dram ölçüsü: siluet, uzak.')
b('C', C, 'Aynı yıllarda kuzeyden kabileler Tuna\'yı geçiyor.', 'HA 12.13–14.1 (Marcomanni savaşı).')
b('C', C, 'Hazine boş. İmparator yeni vergi koymuyor; sarayın eşyalarını, karısının süslerini meydanda satışa çıkarıyor.',
  'HA 17.4–5 (Trajan Forumu, iki ay); Zonaras 12.1 "ἐν τῇ ἀγορᾷ" (dio 01129–01152; DOGRULAMA 12).')
b('C', C, 'Sonra kendisi Tuna kıyısına gidiyor. Filozof imparator yıllarını ordugâhlarda geçirecek.', 'HA 14, 17; long 170–177.')
b('C', C, 'Bir kuşak sonra yazan tarihçi Dio onu orada şöyle anlatır: bedeni zayıf, soğuğa dayanamıyor; çok az yiyor, o da yalnız geceleri.',
  'DIO 72.6.4 (Yunanca dosyada). Dio o yıllarda çocuktu (Fable E6); 72. kitap Bizans özetiyle elde (açıklamada).')
b('C', C, 'Savaşın arasında davaları dinliyor; aynı davaya on bir, on iki gün ayırdığı oluyor, kimi zaman geceleri de.', 'DIO 72.6.1–2.')
b('C', C, 'Defterin bazı sayfaları bu ordugâhlardan kalma. Bir bölümün sonunda şu not var: Quadi\'lerin ülkesinde, Granua ırmağının kıyısında.',
  'KD Kitap I son satırı "Τὰ ἐν Κουάδοις πρὸς τῷ Γρανούᾳ" (leopold 00061; Haines sonraki kitabın başı sayar: "bir bölümün sonunda" yerine tartışmasız söyleyiş K3\'te değilse kalır).',
  tts='Defterin bazı sayfaları bu ordugâhlardan kalma. Bir bölümün sonunda şu not var: Kuadilerin ülkesinde, Granua ırmağının kıyısında.')
b('C', C, 'Bir başkasında: Carnuntum\'da. Bugünkü Viyana\'nın biraz doğusu.', 'KD "Τὰ ἐν Καρνούντῳ" (leopold 00102); long 2709–2710.')
b('C', C, 'Bir yerde kendine bir örümcek anlatıyor.', 'KD X.10 (Fable Ö8: "sayfa" tekrarı azaltıldı).')
b('C', C, 'Örümcek bir sinek yakalayınca övünür. Bir adam tavşan yakalayınca, bir başkası yaban domuzu, bir başkası da Sarmatları.',
  'KD X.10 (leopold 00871); balık ve ayı kısaltıldı (Fable Ö14).')
b('C', C, 'Sonra soruyor: "İlkelerine bakarsan, bunlar da soyguncu değil mi?"', 'KD X.10 "οὗτοι γὰρ οὐ λῃσταί, ἐὰν τὰ δόγματα ἐξετάζῃς;" ("hepsi" yok: Fable Ö14).',
  tts='Sonra soruyor: İlkelerine bakarsan, bunlar da soyguncu değil mi?')
b('C', C, 'Sarmatlara karşı savaşan ordunun başında kendisi var. Bir okumaya göre, soyguncuların arasına kendini de sayıyor.',
  'Metinde "ben" yok; Long ve Haines dipnot yorumu (DOGRULAMA 15) → "bir okumaya göre".', 'BEDEL 1')
b('C', C, 'Savaşı yine de bırakmıyor.', 'Olay.', 'TEPKİ 1')
b('C', C, 'Epiktetos\'tan bir cümleyi deftere geçiriyor: "Çocuğunu öperken içinden şunu söyle: yarın belki öleceksin."',
  'KD XI.34 "ἔνδον ἐπιφθέγγεσθαι· αὔριον ἴσως ἀποθανῇ" (leopold 01015). Fable Ö11.',
  tts='Epiktetos\'tan bir cümleyi deftere geçiriyor: Çocuğunu öperken içinden şunu söyle: yarın belki öleceksin.')
b('C', C, 'Marcus çocuklarının birçoğunu küçükken kaybetti. Oğullarından yalnız biri büyüyecek: Commodus.',
  'HA 29.10 "tot liberis"; Smith 1849 tablosu (smith 00064–00102): oğullardan yetişkinliğe yalnız Commodus. Sayı verilmez (DOGRULAMA 20).')

D = 'İhanet'
b('D', D, 'Peki bunları yazan adam, gerçek bir ihanetle karşılaşınca ne yapıyor?', 'Bölüm sorusu (Fable Ö8).', 'T bölüm sorusu (D3)')
b('D', D, 'Yıl 175. Doğu\'daki orduların başında general Avidius Cassius var.', 'DIO 72.22.3.',
  tts='Yıl yüz yetmiş beş. Doğudaki orduların başında general Avidius Kasius var.')
b('D', D, 'Bir haber geliyor: Marcus ölmüş. General doğruluğunu beklemeden kendini imparator ilan ediyor.',
  'DIO 72.23.1 "οὐκ ἀναμείνας αὐτὴν ἀκριβῶσαι" (dio 00553–00560). Faustina\'nın payı anlatılmaz (bilerek dışarıda; DOGRULAMA\'ya not).')
b('D', D, 'Ama Marcus ölmemiş. General bunu öğreniyor; yine de geri dönmüyor.', 'DIO 72.23.1 (Fable Ö4).')
b('D', D, 'Marcus askerlerini toplayıp onlara yazdığı bir konuşmayı okuyor. Tarihçi Dio bu konuşmayı kendi kalemiyle aktarır.',
  'DIO 72.23.3 "συνεκάλεσεν αὐτοὺς καὶ ἀνέγνω τοιάδε" (dio 00571–00573). Konuşmanın sözcükleri tarihçinin: tek işaret burada (Fable Ö4).')
b('D', D, 'Bu konuşmada Marcus\'un korktuğu tek bir şey var: en sevdiği dostunun kendini öldürmesi, ya da birinin onu öldürmesi.',
  'DIO 72.24.2 "ὑπὸ τοῦ φιλτάτου"; 72.26.1 (dio 00598–00600, 00650–00662).')
b('D', D, 'Çünkü o zaman en büyük ödülünü kaybedecek: kendisine haksızlık edeni affetmeyi.', 'DIO 72.26.1–2 "ἀδικήσαντα ἄνθρωπον ἀφεῖναι". Kullanıcının notu (3 Aralık): ödül romantizmi; D08 çıktı, söz Dio\'nun konuşmasında tek cümle (D05 işaretli).', 'T cevap (D3) / ÖDÜL')

E = 'Okunmayan mektuplar'
b('E', E, 'Kısa süre sonra bir haber geliyor.', 'DIO 72.27.2 (Fable E5: "üç ay altı gün" isyanın toplam süresi).')
b('E', E, 'Avidius Cassius yolda bir yüzbaşının saldırısına uğramış; bir başka subay işini bitirmiş.',
  'DIO 72.27.2 (ἑκατόνταρχος, δέκαρχος; dio 00701–00710). Dram ölçüsü: uzak siluet, kan yok.',
  tts='Avidius Kasius yolda bir yüzbaşının saldırısına uğramış; bir başka subay işini bitirmiş.')
b('E', E, 'Başını kesip Marcus\'a götürüyorlar. Marcus bakmaya dayanamıyor; onlar daha yaklaşmadan, gömülmesini emrediyor.',
  'DIO 72.28.1 "οὐδὲ τὴν κεφαλὴν αὐτοῦ ἰδεῖν ὑπέμεινεν, ἀλλὰ πρὶν πλησιάσαι τοὺς αὐτόχειρας ταφῆναί που ἐκέλευσεν" (dio 00711–00715). Görüntüde baş yok (Fable Ö5).')
b('E', E, 'Bence bu hikâyenin bedeli burada: affetmeye hazırlanan adamın elinden o fırsat alındı. Ona yalnız bir seçim kaldı: bilmemek.',
  'Kurye "ben" 2. İkinci dayanak: HA Avidius Cassius 8.1 "doluit ereptam sibi esse occasionem misericordiae" (ha_avidius 00010).', 'BEDEL 2 (doruk)')
b('E', E, 'Sonra isyancılardan birinin sandıklarında bulunan bütün yazılar önüne getiriliyor.', 'DIO 72.29.2 "τὰ ἐν τοῖς κιβωτίοις εὑρεθέντα τοῦ Πούδεντος" (Pudens adsız; Fable E3).')
b('E', E, 'Marcus hiçbirini okumuyor. Hepsini yok ettiriyor.', 'DIO 72.29.2 "διέφθειρε μηδὲν ἀναγνούς".', 'TEPKİ 2')
b('E', E, 'Dio nedenini de yazar: adlarını öğrenirse, istemese de onlardan nefret edecekti.',
  'DIO 72.29.2 "κἀκ τούτου καὶ ἄκων αὐτοὺς ἀναγκασθῇ μισῆσαι" (Fable Ö7).', 'T cevap (D2)')
b('E', E, 'Başka anlatılar da var: birine göre yazıları Marcus\'un bir komutanı ortadan kaldırdı. İki yüzyıl sonra yazan bir tarihçiye göre ise mektuplar mühürleri bile açılmadan yakıldı.',
  'DIO 72.29.2 (Verus, ἠφάνισεν); Ammianus XXI.16.11 "signatum exuri praecepit" (kapak B\'nin alevi). Kullanıcının notu: "tarihsel dedektiflik" azaltıldı, iki anlatı tek cümle.')
b('E', E, 'Hangisi doğru, bilmiyoruz. Bildiğimiz şu: yazılar okunmadan yok oldu; içlerindeki adları bugün de kimse bilmiyor.', 'Olay olgu düzeyinde kapanır.', 'T cevap (D2) kapanış')
b('E', E, 'Aynı günlerde karısı ölüyor. Marcus senatoya yazıyor: tek tesellisi şu olacak, isyana katılanlardan hiçbiri öldürülmesin.',
  'DIO 72.29.1, 72.30.1 (Faustina adsız; Fable Ö6). "Kimse öldürülmedi" denmez: birkaç idam var (DIO 72.28.3).')
b('E', E, 'Ve ekliyor: "Benim saltanatımda hiçbiriniz, ne benim oyumla ne sizinkiyle öldürülmesin."', 'DIO 72.30.2.', 'TEPKİ 2b',
  tts='Ve ekliyor: Benim saltanatımda hiçbiriniz, ne benim oyumla ne sizinkiyle öldürülmesin.')
b('E', E, 'Dio\'ya göre Marcus, isyancıdan söz ederken ona tek bir ad takıyordu: nankör.', 'DIO 72.27.1 "ἀχάριστον αὐτὸν συνεχῶς ἀπεκάλει" (dio 00679–00684).')
b('E', E, 'Defterinde, bir okumaya göre o günlerden kalma bir sayfa var: "Birini güvenilmez ya da nankör diye suçladığında, kendine dön. Ona güvenen sendin."',
  'KD IX.42 "ὅταν ὡς ἀπίστῳ ἢ ἀχαρίστῳ μέμφῃ, εἰς σεαυτὸν ἐπιστρέφου … ἐπίστευσας" (leopold 00844); Haines dipnotu isyana bağlar (haines 00226–00236). II.1 çıkarıldı (Fable E1).',
  tts='Defterinde, bir okumaya göre o günlerden kalma bir sayfa var: Birini güvenilmez ya da nankör diye suçladığında, kendine dön. Ona güvenen sendin.')

F = 'Doğan güneş'
b('F', F, 'Ertesi yıl Marcus Atina\'ya gidiyor.', 'DIO 72.31.1 (Eleusis anlatılmaz).')
b('F', F, 'Orada felsefe okullarına ve hitabete yıllık maaşlı hocalar atıyor. Kürsülerden biri, Aristoteles\'in okulu.',
  'DIO 72.31.3 "ἐπὶ πάσης λόγων παιδείας μισθὸν ἐτήσιον" (dio 00865–00867; DOGRULAMA 13); Philostratos VS II.2; Lukianos Eunuchos 3. Bitiş ekranının tohumu.')
b('F', F, 'Roma\'ya döndüğünde halka yıllardır uzakta olduğunu söylüyor. Kalabalık "Sekiz!" diye bağırıyor, elleriyle de gösteriyor: sekiz yıl, adam başı sekiz altın.',
  'DIO 72.32.1 (Fable Ö12). Süre sıkışırsa ilk çıkacak cümle.', tts='Roma\'ya döndüğünde halka yıllardır uzakta olduğunu söylüyor. Kalabalık sekiz diye bağırıyor, elleriyle de gösteriyor: sekiz yıl, adam başı sekiz altın.')
b('F', F, 'Marcus gülümsüyor, o da "sekiz" diyor ve veriyor.', 'DIO 72.32.1.', tts='Marcus gülümsüyor, o da sekiz diyor ve veriyor.')
b('F', F, 'Sonra yeniden Tuna\'ya, savaşa dönüyor. Bu kez yanında on altı yaşındaki oğlu Commodus var.', 'Commodus doğum 31.08.161; Tuna\'ya çıkış 3.08.178 (HA notu) → 16.')
b('F', F, 'Mart 180. Ordugâhta Marcus hastalanıyor.', 'Long girişi 271–275; hekim söylentisi (DIO 72.33.4) kullanılmaz.', tts='Mart yüz seksen. Ordugâhta Marcus hastalanıyor.')
b('F', F, 'Ölüm döşeğinde nöbetçi subay ondan o günün parolasını istiyor.', 'DIO 72.34.1.')
b('F', F, 'Marcus diyor ki: "Doğan güneşe git. Ben artık batıyorum."', 'DIO 72.34.1 "πρὸς τὸν ἀνατέλλοντα· ἐγὼ γὰρ ἤδη δύομαι" (dio 01007). Kurguda ardından yarım saniye sessizlik (Fable Ö14).', 'TEPKİ 3',
  tts='Marcus diyor ki: Doğan güneşe git. Ben artık batıyorum.')
b('F', F, 'Doğan güneş, on sekiz yaşındaki Commodus\'tu.', 'Doğum 161 → Mart 180: 18 (Dio 73.1.2 kapsayıcı sayımla "19").', 'T cevap (D4)')
b('F', F, 'Babası kendine "Sezarlaşma" diye yazmıştı. Oğlu on iki yıl hüküm sürdü; sonunda kendine Herkül adını verdi, Roma\'yı kendi kolonisi ilan etti, ayların adlarını kendi unvanlarıyla değiştirdi.',
  'DIO 73.15.2–3; HA Commodus 8.6, 11.8 (DOGRULAMA 10). "Sonunda": 192 (Fable E8). Son fatura.', 'BEDEL 3',
  tts='Babası kendine Sezarlaşma diye yazmıştı. Oğlu on iki yıl hüküm sürdü; sonunda kendine Herkül adını verdi, Roma\'yı kendi kolonisi ilan etti, ayların adlarını kendi unvanlarıyla değiştirdi.')
b('F', F, 'Dio, Marcus\'u anlattığı satırları şöyle bitirir: "Tarihimiz artık altından bir krallıktan, demir ve pas krallığına iniyor."',
  'DIO 72.36.4 "ἀπὸ χρυσῆς τε βασιλείας ἐς σιδηρᾶν καὶ κατιωμένην" (dio 01124).',
  tts='Dio, Marcus\'u anlattığı satırları şöyle bitirir: Tarihimiz artık altından bir krallıktan, demir ve pas krallığına iniyor.')

G = 'Defterin yolculuğu'
b('G', G, 'Peki ya defter?', 'D1 dönüşü (çerçeve).', 'T merak (D1)')
b('G', G, 'Çağdaşı tarihçiler ondan hiç söz etmiyor. İlk izi neredeyse iki yüzyıl sonra, bir hatibin konuşmasında.',
  'Dio, HA, Herodianos anmıyor (HA Avidius Cassius 3.6–7: savaştan önce halka okuduğu "felsefe öğütleri" ayrı bir olay, defter değil; DOGRULAMA); Themistios Or. VI (364) (themistios; Fable Ö9).')
b('G', G, 'Sonra yüzyıllarca yine sessizlik.', 'DOGRULAMA 16 (~550 yıl iz yok).')
b('G', G, '900\'lere doğru, Bizanslı bir kitap meraklısı bir dostuna mektup yazıyor. Elinde imparator Marcus\'un çok yararlı bir kitabının eski bir nüshası var; dağılmak üzere.',
  'Arethas\'ın Demetrios\'a mektubu (907\'den önce; o sırada piskopos değil: Fable Ö9) (farquharson 00007–00013). Ad verilmez.',
  tts='Dokuz yüzlere doğru, Bizanslı bir kitap meraklısı bir dostuna mektup yazıyor. Elinde imparator Marcus\'un çok yararlı bir kitabının eski bir nüshası var; dağılmak üzere.')
b('G', G, 'Yenisini yazdırmış; eskisini dostuna gönderiyor.', 'Arethas mektubu (DOGRULAMA 18).', 'T cevap (D1) 1')
b('G', G, '1559\'da Zürih\'te kitap ilk kez basılıyor. Basımda kullanılan el yazması sonra kayboluyor.',
  'İlk baskı başlık sayfası M.D.LIX, Zürih, Andreas Gesner (farquharson; DOGRULAMA 5); kayıp yazma (long 761–764). Fable E2: "ad veriyor" çıktı.',
  tts='Bin beş yüz elli dokuzda Zürih\'te kitap ilk kez basılıyor. Basımda kullanılan el yazması sonra kayboluyor.')
b('G', G, 'Bugün okuduğumuz metin büyük ölçüde o baskıya ve bir Vatikan el yazmasına dayanıyor.', 'long 761–766; haines giriş.', 'T cevap (D1) 2')
b('G', G, 'Oysa Marcus bir sayfada kendine şöyle yazmıştı: "Oyalanma artık. Bu notlarını okumayacaksın. Sona doğru acele et."',
  'KD III.14 "Μηκέτι πλανῶ· οὔτε γὰρ τὰ ὑπομνημάτιά σου μέλλεις ἀναγινώσκειν … σπεῦδε οὖν εἰς τέλος" (leopold 00140). Notlarına kendisi "küçük notlar" (ὑπομνημάτια) diyor (haines 00259–00261).',
  tts='Oysa Marcus bir sayfada kendine şöyle yazmıştı: Oyalanma artık. Bu notlarını okumayacaksın. Sona doğru acele et.')
b('G', G, 'Biz ise kimseye yazılmamış bu defteri, sanki bize yazılmış gibi okuyoruz.',
  'Kullanıcının tüketim notu Marcus\'a özgü hâliyle: tüketim değil izinsiz okuma (merkez: alıntı kartı Seneca\'nın rafıyla aynı fikir, çıktı).', 'M (olgu)')
b('G', G, 'Bir okumaya göre mektupları yok etmek de, bu defteri tutmak da aynı işti: kendi zihnini korumak.',
  'İşaretli okuma (kullanıcının okuması: azizlik değil, zihnini kirletmemek). DIO 72.29.2 gerekçesi + KD VI.30.', 'M (işaretli okuma)')
b('G', G, 'Kimse okumasın diye yazdığın satırları bir gün herkes okuyacak olsa, yine de yazar mıydın?',
  'Son soru (tek soru; başlık "Kimseye Açmadığı Defter" ile aynı yerden). Kapak B\'nin sorusu E bölümünde cevaplandı.', 'SON SORU')
b('G', G, 'Serinin son bölümü, Marcus\'un kürsü kurduğu okula dönüyor: Atina\'dan kaçan filozofa, Aristoteles\'e. Seri, ekranda.',
  'Seri kuralı (merkez K2): yayında olmayan bölüm vaat edilmez; bitiş ekranının büyük öğesi oynatma listesi. Aristoteles ekim olarak kalır. "Ekranda" son 20 sn içinde (seslendirmeden sonra ölçülür).', 'BİTİŞ')

json.dump({'voice': 'Emrullah (voice_id seslendirmeden önce creative_list_voices ile bulunacak)',
           'revizyon': 'rev6 (3 Aralık 2026): merkezin notu: G09 izinsiz okuma (kartlar çıktı); rev5 (3 Aralık 2026): kullanıcıyla okuma turu: D08 çıktı (ödül tek cümle), E08+E09 tek cümle (dedektiflik azaldı), son üç cümle (tüketim, zihni korumak, son soru); rev4 (3 Aralık 2026): kullanıcının okuması (göz defter ve okuyan biz; rahatsız eden: mahremiyete saygı duyan adamın mahremiyetinin kalmaması; ödül romantizmi yumuşatıldı) E04, G09; rev3 merkezin K2 notu; rev2 (2 Aralık 2026): kaynak denetimi (kaynak/DOGRULAMA.md, 20 uyuşmazlık) ve Fable senaryo okuması (fable/senaryo_okumasi.md: 8 engelleyici, 16 öneri) işlendi; kimlikler yeniden numaralandı',
           'not': 'Kısaltmalar: KD Kendime Düşünceler; DIO Cassius Dio (Cary numarası); HA Historia Augusta. Alıntılar özgünden bizim Türkçemiz. İskelet: çerçeveli Harmon.',
           'segments': S}, open(os.path.join(ROOT, 'senaryo.json'), 'w'), ensure_ascii=False, indent=1)
w = sum(len(s['alt'].split()) for s in S)
print(len(S), 'segment', w, 'kelime', f'~{w/1.9/60:.1f} dk (1,9 kelime/sn)')
