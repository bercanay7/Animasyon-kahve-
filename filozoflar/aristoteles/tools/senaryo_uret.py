"""Senaryo kaynağı (Aristoteles): tek tabloda (id, bölüm, alt, kaynak, işaret, [tts]). tts verilmezse alt'tan üretilir:
tırnaklar atılır (konuşan sözden önce adıyla anılır, Sokrates dersi), [calmly] eklenir. Sayıların okunuşu tts'te elle yazılır.
Kısaltmalar (kaynak/ altındaki dosyalar): DL Diogenes Laertios V (Hicks 1925 Yunanca) · AEL Aelianus VH III.36 · POL Politika
(Ross, Bekker satırı) · DIO Cassius Dio 72.31.3 (Cary) · PHI Philostratos VS II.2 · ATH Athenaios XV 696a–697b · DIOD Diodoros.
Alıntılar özgünden bizim Türkçemiz. İddia iddia denetim: kaynak/IDDIALAR.md.
Kullanım: python3 tools/senaryo_uret.py  → senaryo.json"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = []
# Okunuş (tts'te; okunuş denemesinde sınanır)
OKUNUS = [('Khalkis', 'Halkis'), ('Lykeion', 'Likeyon'), ('Peripatos', 'Peripatos'), ('Euboia', 'Evboya'),
          ('Laertios', 'Laertios'), ('Eleusis', 'Elevsis'), ('Marcus', 'Markus')]
SAY = {}
def b(h, bolum, alt, kaynak, isaret=None, tts=None, **k):
    SAY[h] = SAY.get(h, 0) + 1; i = f'{h}{SAY[h]:02d}'
    x = tts or re.sub(r'["“”]', '', alt)
    for a, c in OKUNUS: x = x.replace(a, c)
    d = {'id': i, 'bolum': bolum, 'tts': '[calmly] ' + x, 'alt': alt, 'kaynak': kaynak}
    if isaret: d['isaret'] = isaret
    d.update(k); S.append(d)

K = 'Kanca'
b('A', K, 'Aristoteles Atina\'dan Khalkis\'e kaçtığında ölmesine bir yıl vardı. O yıl yazdırdığı son metin, kendi kitabıyla çelişiyordu.',
  'Kaçış 323, ölüm 322 (DL V.10). Vasiyet DL V.11–16; kitap POL I.4–5. Görüntü: elde açılan vasiyet rulosu (kapak B vaadi 0:00–0:05).',
  'T merak (D1)')
b('A', K, 'Kaçtığı suçlama, yetmiş altı yıl önce Sokrates\'i öldüren suçlamaydı: tanrılara saygısızlık.',
  '399 → 323 = 76. DL V.5 δίκην ἀσεβείας. Görüntü: beyaz zeminli lekythos çizgisiyle Sokrates\'in kâsesi (kapak A vaadi ~0:06).')
b('A', K, 'Geç bir Roma yazarının anlattığına göre, neden gittiğini soran birine şöyle cevap verdi: Atinalıların felsefeye karşı ikinci kez suç işlemesini istemiyorum.',
  'AEL III.36 "οὐ βούλεται Ἀθηναίους δὶς ἐξαμαρτεῖν ἐς φιλοσοφίαν" (fiil "istemiyor"; mektup değil, soruya cevap). Bölümün tek çekincesi burada. Aelianus ~MS 200 (kaynak p). Kapak A yazısı burada.',
  'T merak (D3)')
b('A', K, 'Sokrates kalmıştı. Aristoteles gitti.', 'Başlığın aynası (DL V.5 ὑπεξῆλθεν εἰς Χαλκίδα).')
b('A', K, 'Ben bu hikâyede kaçan adama bakıyorum.', 'Kurye "ben" 1 (göz ilanı; kullanıcının okuması).')

B = 'Okul'
b('B', B, 'Atina, MÖ 323. Bir ulak haber getiriyor: İskender öldü.',
  'Kimlik (yer, yıl) + hikâye 0:30\'da başlar (köprü sıfır). DIOD XVIII.8–9 (kaynak n).',
  tts='Atina, milattan önce üç yüz yirmi üç. Bir ulak haber getiriyor: İskender öldü.')
b('B', B, 'Aristoteles on üç yıldır bu şehirde bir okul yönetiyor: Lykeion.', 'DL V.10 (Lykeion\'da 13 yıl; IDDIALAR j).')
b('B', B, 'Dersleri yürüyerek veriyor. Okulu bu yüzden bir başka adla da anılacak: Peripatos, yani gezinti yolu.',
  'DL V.2 "ἀνακάμπτοντα τοῖς μαθηταῖς συμφιλοσοφεῖν· ὅθεν περιπατητικὸν" (Lykeion\'daki gezinti yolunda öğrencileriyle gidip gelerek). Görüntü: yürüyen figürler araclar/hareket ile; siluetler değmez.')
b('B', B, 'Öğrencileriyle birlikte yüz elli sekiz şehrin anayasasını toplatıyor, hayvanları kesip inceliyor, tiyatro oyunlarının kayıtlarını tutuyor.',
  'DL V.27 eser listesi "Πολιτεῖαι πόλεων δυοῖν δεούσαιν ρξʼ" (158); hayvan araştırmaları ve Didaskaliai aynı listede (K2 satır no). Somut olay: masa, rulolar, kesik balık (kan yok).')
b('B', B, 'İnsanların nasıl yönetileceğini sorduğu kitap, Politika, bu yıllara tarihlenir.',
  'Modern tarihleme (Lykeion dönemi; K2\'de bir modern kaynakla, ör. Ross ya da Barnes giriş). Politika ilk perdede ekilir (tempo A bayrağı).')
b('B', B, 'Beş yüz yıl sonra bir Roma imparatoru, Marcus Aurelius, Atina\'daki felsefe okullarına maaşlı hocalar atayacak. Biri bu okul olacak.',
  'Seri dikişi, yılsız. DIO 72.31.3 ("her bilgi dalında", yıllık maaş); PHI VS II.2 (566) Peripatos\'u sayar.')
b('B', B, 'Ama şimdi İskender öldü ve Atina, Makedonlara karşı savaşa hazırlanıyor.', 'DIOD XVIII.8–10 (Lamia Savaşı; kaynak n).')
b('B', B, 'Aristoteles de Makedon sarayına yakın biri: babası Makedon kralının hekimiydi.', 'DL V.1 (kaynak o).')
b('B', B, 'Eleusis gizemlerinin başrahibi, onu tanrılara saygısızlıkla suçluyor.',
  'DL V.5 hierophant Eurymedon (ad verilmez; Favorinus\'un Demophilos\'u açıklamada).')
b('B', B, 'Kanıt bir şiir. Aristoteles\'in kendi yazdığı bir şiir.', 'DL V.5 (ilahi + Delfi yazıtı). Bedelin kalem olduğu ilk an.')
b('B', B, 'Bir şiir nasıl suç olur? Bunun için yirmi yıl geriye gitmek gerekiyor.', 'Merak D2; cevap C09. 348/7 → 323 ≈ 25 yıl; "yirmi yıl" yuvarlak, K2\'de "yirmi yıldan fazla" mı denetle.', 'T merak (D2)')

C = 'Dost'
b('C', C, 'Aristoteles on yedi yaşında Atina\'ya gelmiş, Platon\'un okulunda yirmi yıl kalmıştı.', 'DL V.9 (17 yaş, 20 yıl).')
b('C', C, 'Platon ölünce şehirden ayrıldı ve bir dostunun yanına gitti: Ege kıyısında, Atarneus\'un hükümdarı Hermias.',
  'DL V.3, V.9 (Platon\'un ölümünden sonra Hermias, 3 yıl). Tek mekân: Hermias\'ın sarayı.')
b('C', C, 'Hermias da bir zamanlar Atina\'da, Platon\'un yanında felsefe dinlemişti. Bir anlatıya göre daha önce bir bankacının kölesiydi; efendisini öldürüp onun yerine geçmişti.',
  'DL V.3 (Demetrios: "δοῦλον Εὐβούλου … τὸν δεσπότην ἀνελόντα"); V.11 Theokritos epigramı "Εὐβούλου ἅμα δούλου". Strabon XIII.1.57 "τραπεζίτου τινὸς οἰκέτης" (adsız bir bankacının kölesi) ve Atina\'da Platon\'u dinlemesi (kaynak q); efendiyi öldürme DL V.3. İki kaynağın birleşimi, "bir anlatıya göre" ile. Doruğa ekim (E11). Simge: efendinin ölümü gösterilmez.')
b('C', C, 'Aristoteles üç yıl onun yanında kaldı ve Hermias\'ın yakınlarından genç bir kadınla evlendi.',
  'DL V.3–4 (kızı ya da yeğeni; Aristippos\'un cariye anlatısı girmez). Pythias adı burada verilmez (kaynak j).')
b('C', C, 'Sonra Hermias Perslerin eline düştü ve öldürüldü.',
  'Strabon XIII.1.57, DIOD XVI.52 (kaynak k). Görüntü: boş taht, gölge; ölüm gösterilmez (haç, darağacı taraması).')
b('C', C, 'Aristoteles ölen dostu için bir ilahi yazdı. Ama ilahi Hermias\'a değil, Erdem\'e sesleniyor.',
  'DL V.7–8 (Ἀρετά, kişileştirilmiş; Hermias "Atarneus\'un yetiştirmesi").')
b('C', C, '"Erdem, insan soyuna çok emek çektiren, hayatın en güzel avı."',
  'DL V.7 "ἀρετά, πολύμοχθε γένει βροτείῳ, θήραμα κάλλιστον βίῳ" (kendi çevirimiz).',
  tts='İlahi şöyle açılıyor: Erdem, insan soyuna çok emek çektiren, hayatın en güzel avı.')
b('C', C, 'Dizelerin sonunda Hermias, Erdem uğruna güneşin ışığını bırakan kahramanların yanına konuyor.',
  'DL V.8 (Herakles, Dioskurlar, Akhilleus, Aias ile; "ἀελίου χήρωσεν αὐγάς").')
b('C', C, 'Delfi\'de Hermias\'ın heykeline de bir yazıt yazdı.', 'DL V.5–6 (ἐπίγραμμα ἐπὶ τοῦ ἐν Δελφοῖς ἀνδριάντος).')
b('C', C, 'Suçlayanlara göre bu bir yas şiiri değildi: bir ölümlüye, tanrılara söylenen türden bir ilahi yazmıştı.',
  'ATH XV 696a–697b (kaynak l: Demophilos\'un suçlaması, her gün ortak sofrada Hermias\'a paian söylemek; Athenaios şiirin skolion olduğunu savunur). Merak D2\'nin cevabı. Yorum yok, bugünle karşılaştırma yok.',
  'T cevap (D2)')
b('C', C, 'Hermias\'tan birkaç yıl sonra Makedon kralı onu sarayına çağırdı: oğlu İskender\'e hocalık etsin diye.',
  'DL V.9 (Philippos\'un sarayı, 109.2). İskender\'in tek sahnesi; Seneca–Neron aynası kurulmaz (merkez).')
b('C', C, 'Sonra Atina\'ya döndü ve okulunu kurdu.', 'DL V.10 (111.2, Lykeion).')

D = 'Kaçış'
b('D', D, 'Şimdi, on üç yıl sonra, suçlama yazılmış.', 'DL V.5.')
b('D', D, 'Aynı şehirde, aynı suçlamayla Sokrates yargılanmıştı. Kaçabilirdi; kaldı ve zehri içti.',
  'Sokrates bölümü (Kriton 45a–c; Phaidon 117c). Görüntü: lekythos çizgisinde Sokrates, kâse.')
b('D', D, 'Aristoteles\'in önünde de aynı iki yol var.', 'Merak D4.', 'T merak (D4)')
b('D', D, 'Bir anlatıya göre bu dava için kendini savunan bir konuşma bile yazdı. Ama yargılanmayı beklemedi.',
  'DL V.9 (Favorinus: "λόγον δικανικὸν ὑπὲρ ἑαυτοῦ συγγράψαι … ἐπ\' αὐτῇ ταύτῃ τῇ δίκῃ"); V.5 ὑπεξῆλθεν (gizlice ayrıldı). Sokrates aynası örtük: o savunmasını yazmadan söyledi, bu yazdı ve söylemeden gitti (anlatımda söylenmez; görüntü: masada bırakılan rulo).')
b('D', D, 'Okulunu öğrencilerine, kitaplarını raflarına bırakıyor ve Atina\'dan ayrılıyor. Euboia adasına, Khalkis\'e gidiyor.',
  'DL V.5 ὑπεξῆλθεν εἰς Χαλκίδα; okulu Theophrastos devraldı (DL V.36). Görüntü: kapıdan çıkan figür (kapak A).',
  'BEDEL')
b('D', D, 'Ben bu kaçışta ne korkaklık görüyorum ne kahramanlık. Ölmeyi bir ilke saymayan bir adamın aklını görüyorum.',
  'Kurye "ben" 2 (bedel anında yargı; kullanıcının okuması, merkezin düzeltmesi "aklını").', 'BEDEL (yargı)')
b('D', D, 'Neden gittiğini soran birine verdiği cevap buydu: Atinalılar felsefeye karşı ikinci kez suç işlemesin.',
  'AEL III.36 (çekince A03\'te). Fiil istek kipi ("istemiyor").', 'TEPKİ')
b('D', D, 'İlki, Sokrates\'in ölümüydü.', 'AEL III.36 "τὸ περὶ Σωκράτην πάθος αἰνιττόμενος".', 'T cevap (D3)')

E = 'Vasiyet'
b('E', E, 'Khalkis. Bir yıl geçmeden Aristoteles hastalanıyor ve vasiyetini yazdırıyor.', 'DL V.10 (νόσῳ); V.11 vasiyet.', 'T cevap (D1) giriş')
b('E', E, 'Önce ölmüş karısı: kemikleri, kendisi nereye gömülürse oraya konsun; çünkü karısı da bunu istemişti.',
  'DL V.16 "ὥσπερ αὐτὴ προσέταξεν". Pythias adı verilmez.')
b('E', E, 'Son yıllarını paylaştığı kadına bir ev ve para bırakıyor. Gerekçesi tek cümle: bana karşı iyi davrandı.',
  'DL V.13–14 (Herpyllis, adsız; σπουδαία περὶ ἐμὲ ἐγένετο).')
b('E', E, 'Sonra köleleri.', 'DL V.14–15.')
b('E', E, 'Birinin hemen azat edilmesini istiyor. Üçünün ve birinin çocuğunun, kızı evlendiğinde.',
  'DL V.14 Ambrakis; V.15 Tykhon, Philon, Olympios ve çocuğu (ὅταν ἡ παῖς ἐκδοθῇ).')
b('E', E, 'Ve şunu yazdırıyor: bana hizmet edenlerden hiçbiri satılmasın; yaşa gelince, hak ettiklerince azat edilsinler.',
  'DL V.15 "μὴ πωλεῖν … ὅταν δ\' ἐν ἡλικίᾳ γένωνται, ἐλευθέρους ἀφεῖναι κατ\' ἀξίαν".', 'T cevap (D1)')
b('E', E, 'Hepsini değil. Aynı vasiyet, kimi köleleri mirasçılarına bırakıyor.',
  'DL V.13–15 (Herpyllis\'e hizmetçiler ve köle çocuk, Thale\'ye, Simon\'a). Vasiyet aklamaz (merkez).', 'olgu')
b('E', E, 'Bu vasiyeti yazdıran el, yıllar önce Politika adlı kitabında şunu yazmıştı:',
  'POL I. "Politika": arama ve tanıklık kapısı.')
b('E', E, '"İnsan olduğu hâlde doğası gereği kendisinin değil başkasının olan, işte o doğası gereği köledir."',
  'POL I.4 1254a14–15 "ὁ γὰρ μὴ αὑτοῦ φύσει ἀλλ\' ἄλλου ἄνθρωπος ὤν, οὗτος φύσει δοῦλός ἐστιν" (kendi çevirimiz; kısa alıntı).',
  tts='İnsan olduğu hâlde doğası gereği kendisinin değil başkasının olan, işte o doğası gereği köledir.')
b('E', E, 'Erdemin kahramanı diye andığı dostu ise bir anlatıya göre bir zamanlar köleydi.',
  'C03 ekimi (DL V.3). Olgu; yorum yok, sonraki cümle dönüş.', 'olgu')
b('E', E, 'Ama aynı kitabın sonlarına doğru bir cümle daha var: bütün kölelerin önüne ödül olarak özgürlüğü koymanın neden daha iyi olduğunu, sonra anlatacağız.',
  'POL VII.10 1330a32–33 "διότι βέλτιον πᾶσι τοῖς δούλοις ἆθλον προκεῖσθαι τὴν ἐλευθερίαν, ὕστερον ἐροῦμεν".', 'DÖNÜŞ')
b('E', E, 'Anlatmadı. Elimizdeki kitapta o açıklama yok.', 'IDDIALAR f (VII–VIII tarandı; eser 1342b\'de yarım biter).')
b('E', E, 'Bir okumaya göre vasiyet, o yazılmamış sayfa.', 'İşaretli okuma (merkez K1).', 'M (işaretli okuma)')
b('E', E, 'Bu vasiyeti bize beş yüz yıldan fazla sonra bir derleyici taşıdı: Diogenes Laertios, filozofların hayatlarını yazarken onu kelimesi kelimesine kopyaladı. Hermias\'ın ilahisi de onun sayesinde elimizde.',
  'Okuyucu sahnesi: masada kopyalayan derleyici (kaynak p, MS 3. yy tahmini). DL V.11–16, V.7–8.', 'OKUYUCU')

G = 'Ayna'
b('G', G, 'Aristoteles MÖ 322\'de Khalkis\'te hastalıktan öldü. Altmış üç yaşındaydı.',
  'DL V.10 (Apollodoros: 63, νόσῳ). Eumelos\'un akonit anlatısı girmez. Görüntü: yatan figür, düz ağız.',
  tts='Aristoteles milattan önce üç yüz yirmi ikide Halkis\'te hastalıktan öldü. Altmış üç yaşındaydı.')
b('G', G, 'Sokrates kaldı ve yaptığı, başkasının kaleminde kitap oldu. Aristoteles gitti ve son kitabı, yaptığı oldu.',
  'Ayna (merkez K1: iki cümle, sorudan önce). Seneca\'nın kalıpları kullanılmaz (ters ayna).', 'AYNA')
b('G', G, 'Yazdığın ile en son yaptığın çelişse, seni hangisiyle hatırlasınlar?', 'Son soru (merkez K1; koşul kalıbı).', 'SON SORU')
b('G', G, 'Seri burada başa dönüyor. Bütün bölümler ve kalan adam, Sokrates, ekranda.',
  'Bitiş ekranı: büyük öğe "Filozofların bedeli" listesi, ikinci öğe Sokrates. "ekranda" son 20 sn içinde (seslendirmeden sonra ölçülür).', 'BİTİŞ')

json.dump({'voice': 'Emrullah (voice_id seslendirmeden önce creative_list_voices ile bulunacak)',
           'revizyon': 'rev1 (3 Aralık 2026): K1 kararlarıyla ilk taslak; Fable okuması bekliyor',
           'not': 'Kısaltmalar üretecin başında. İskelet: Kişōtenketsu (kanca sondan açılır). Alıntılar özgünden bizim Türkçemiz.',
           'segments': S}, open(os.path.join(ROOT, 'senaryo.json'), 'w'), ensure_ascii=False, indent=1)
w = sum(len(s['alt'].split()) for s in S)
print(len(S), 'segment', w, 'kelime', f'~{w/1.9/60:.1f} dk (1,9 kelime/sn)')
