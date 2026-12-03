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
b('A', K, 'Aristoteles hayatının sonunda Atina\'dan Khalkis\'e kaçtı. Sürgünde yazdırdığı vasiyet bazı kölelerini azat ediyordu; oysa Politika adlı kitabı köleliği doğal sayıyordu.',
  'DL V.5 (kaçış), V.11–16 (vasiyet), POL I.5 1255a1–2. Kapak B vaadi ilk cümlede (Fable öneri 3); Politika kancada ekilir. "Bir yıl" çıktı: DL Khalkis\'e gidişi ve ölümü aynı yıla koyar (114.3), "323/322" modern tarihleme (Fable E7). Görüntü: elde açılan vasiyet rulosu.',
  'T merak (D1)')
b('A', K, 'Kaçtığı suçlama, yetmiş altı yıl önce Sokrates\'i öldüren suçlamaydı: tanrılara saygısızlık.',
  '399 → 323 = 76 (modern tarihleme). DL V.5 δίκην ἀσεβείας. Görüntü: lekythos çizgisiyle Sokrates\'in kâsesi (kapak A).')
b('A', K, 'Neden gittiğini soran birine, bir anlatıya göre şöyle dedi: Atinalıların felsefeye karşı ikinci kez suç işlemesini istemiyorum.',
  'AEL III.36 "οὐ βούλεται Ἀθηναίους δὶς ἐξαμαρτεῖν ἐς φιλοσοφίαν" (Aelianus ~MS 170–235, kaynak p; açıklamada adı). Çekince kısaltıldı (Fable öneri 3).',
  'T merak (D3)')
b('A', K, 'Sokrates kalmıştı. Aristoteles gitti.', 'Başlığın aynası.')
b('A', K, 'Ben bu hikâyede kaçan adama bakıyorum.', 'Kurye "ben" 1 (kullanıcının okuması).')

B = 'Okul'
b('B', B, 'Atina, MÖ 323. Bir ulak haber getiriyor: İskender öldü.', 'Kimlik + hikâye ~0:30 (köprü sıfır). DIOD XVIII.8.', tts='Atina, milattan önce üç yüz yirmi üç. Bir ulak haber getiriyor: İskender öldü.')
b('B', B, 'Aristoteles on üç yıldır bu şehirde bir okul yönetiyor: Lykeion.', 'DL V.10 (Lykeion\'da 13 yıl).')
b('B', B, 'Dersleri öğrencileriyle yürüyerek veriyor. Okulu bu yüzden bir başka adla da anılacak: Peripatos, yani gezinti yolu.',
  'DL V.2 "ἀνακάμπτοντα τοῖς μαθηταῖς συμφιλοσοφεῖν· ὅθεν περιπατητικὸν". Görüntü: araclar/hareket; siluetler değmez.')
b('B', B, 'Öğrencileriyle yüz elli sekiz şehrin anayasasını derliyor.',
  'DL V.27 eser listesi "Πολιτεῖαι πόλεων δυοῖν δεούσαιν ρξʼ" (158). Lykeion dönemine bağlanması modern; Fable B04–B05: hayvan ve Politika tarihlemesi çıktı. Görüntü: rulolar, masa.')
b('B', B, 'Beş yüz yıl sonra bir Roma imparatoru, Marcus Aurelius, Atina\'daki felsefe okullarına maaşlı hocalar atayacak. Biri bu okul olacak.',
  'Seri dikişi, yılsız. DIO 72.31.3; PHI VS II.2 (566) Peripatos\'u sayar. Okunuş önceki bölümle aynı (Markus).')
b('B', B, 'Ama şimdi İskender öldü ve Atina, Makedonlara karşı savaşa hazırlanıyor.', 'DIOD XVIII.8–10 (Lamia Savaşı).')
b('B', B, 'Aristoteles ise Makedon sarayına yakın biri: babası Makedon kralının hekimiydi.', 'DL V.1.')
b('B', B, 'Atina\'nın en kıdemli rahiplerinden biri onu tanrılara saygısızlıkla suçluyor.', 'DL V.5 hierophant Eurymedon (adsız; Athenaios\'ta davayı Demophilos açar, açıklamada).')
b('B', B, 'Kanıt bir şiir. Aristoteles\'in kendi yazdığı bir şiir.', 'DL V.5.')
b('B', B, 'Bir şiir nasıl suç olur? Bunun için Aristoteles\'in gençliğine dönmek gerekiyor.', 'Merak D2 (cevap C09). İki "yirmi yıl" ayrıldı (Fable).', 'T merak (D2)')

C = 'Dost'
b('C', C, 'Aristoteles on yedi yaşında Atina\'ya gelmiş, Platon\'un okulunda yirmi yıl kalmıştı.', 'DL V.9.')
b('C', C, 'Platon ölünce şehirden ayrıldı ve bir dostunun yanına gitti: Ege kıyısında, Atarneus\'un hükümdarı Hermias.', 'DL V.3, V.9. Tek mekân: Hermias\'ın sarayı.')
b('C', C, 'Bir anlatıya göre Hermias bir zamanlar bir bankacının kölesiydi; efendisini öldürüp yerine geçmişti.',
  'Strabon XIII.1.57 "τραπεζίτου τινὸς οἰκέτης"; DL V.3 (Demetrios: "δοῦλον Εὐβούλου … τὸν δεσπότην ἀνελόντα"). İki anlatının birleşimi: "bir anlatıya göre" (Fable E2). Platon\'u dinleme cümlesi çıktı. Doruğa ekim (E10). Efendinin ölümü gösterilmez.')
b('C', C, 'Aristoteles üç yıl onun yanında kaldı ve Hermias\'ın yakınlarından genç bir kadınla evlendi.', 'DL V.3–4, V.9; Strabon 13.1.57 (yeğeni). Pythias adı verilmez.')
b('C', C, 'Sonra Makedon kralı onu sarayına çağırdı: oğlu İskender\'e hocalık etsin diye.',
  'DL V.9 (109.2). İskender\'in tek sahnesi. Fable E1: Hermias\'ın ölümünden önceye alındı.')
b('C', C, 'Oradayken haber geldi: Hermias bir hileyle Perslerin eline düşmüş ve öldürülmüştü.',
  'Strabon XIII.1.57 (hile, krala gönderilme, κρεμασθεὶς ἀπώλετο); DIOD XVI.52.5–7 (hile). Modern tarihleme ~341, Aristoteles Makedonya\'da. Görüntü: boş taht, gölge; asılma gösterilmez (haç, darağacı taraması).')
b('C', C, 'Aristoteles ölen dostu için bir şiir yazdı. Şiir Hermias\'a değil, erdemin kendisine sesleniyor.',
  'DL V.7–8. Anlatıcı "şiir" der, "ilahi" yalnız suçlayanların ağzında (Fable öneri 1).')
b('C', C, '"Ey erdem, insan soyuna çok emek çektiren, hayatın en güzel avı."',
  'DL V.7 "ἀρετά, πολύμοχθε γένει βροτείῳ, θήραμα κάλλιστον βίῳ".', tts='Şiir şöyle açılıyor: Ey erdem, insan soyuna çok emek çektiren, hayatın en güzel avı.')
b('C', C, 'Dizelerin sonunda Hermias, erdem uğruna güneşin ışığını bırakan kahramanların yanına konuyor.', 'DL V.8.')
b('C', C, 'Delfi\'de Hermias\'ın heykeline de bir yazıt yazdı.', 'DL V.5–6.')
b('C', C, 'Suçlayanlara göre bu bir yas şiiri değildi: Aristoteles bir ölümlüye, tanrılara söylenen türden bir ilahi yazmış, onu her gün ortak sofralarda söylüyordu.',
  'ATH XV 696a–697b (Demophilos: her gün ortak sofrada Hermias\'a paian; Athenaios şiirin skolion olduğunu savunur). Yorum yok.', 'T cevap (D2)')
b('C', C, 'Sonra Atina\'ya döndü ve okulunu kurdu.', 'DL V.10 (111.2).')

D = 'Kaçış'
b('D', D, 'Şimdi, on üç yıl sonra, suçlama yazılmış.', 'DL V.5.')
b('D', D, 'Aynı şehirde, aynı suçlamayla Sokrates yargılanmıştı. Kaçabilirdi; kaldı ve zehri içti.', 'Sokrates bölümü (Kriton, Phaidon). Görüntü: lekythos, kâse.')
b('D', D, 'Aristoteles\'in önünde de aynı iki yol var.', 'Merak D4.', 'T merak (D4)')
b('D', D, 'Bir anlatıya göre bu dava için kendini savunan bir konuşma bile yazdı. Ama yargılanmayı beklemedi.',
  'DL V.9 (Favorinus: λόγον δικανικὸν ὑπὲρ ἑαυτοῦ); V.5 ὑπεξῆλθεν. Görüntü: masada bırakılan rulo.')
b('D', D, 'Okulunu öğrencilerine, kitaplarını okulun duvarları arasında bırakıyor ve Atina\'dan ayrılıyor. Khalkis\'e gidiyor.',
  'DL V.5 ὑπεξῆλθεν εἰς Χαλκίδα; okul Theophrastos\'a (DL V.36). Euboia → Eğriboz (tts "ev boya" duyuluyordu, Fable). Görüntü: kapıdan çıkan figür (kapak A).', 'BEDEL')
b('D', D, 'Ben bu kaçışta ne korkaklık görüyorum ne kahramanlık. Ölmeyi bir ilke saymayan bir adamın aklını görüyorum.', 'Kurye "ben" 2.', 'BEDEL (yargı)')
b('D', D, 'Filmin başındaki o söz buraya ait: ikinci kez olmasın. İlki, Sokrates\'in ölümüydü.',
  'AEL III.36 "τὸ περὶ Σωκράτην πάθος αἰνιττόμενος". Kancanın tekrarı kısaltıldı (Fable öneri 5).', 'TEPKİ · T cevap (D3)')

E = 'Vasiyet'
b('E', E, 'Khalkis. Aristoteles vasiyetini yazdırıyor.', 'DL V.11. Vasiyet tarihi ve hastalık kaynakta yok (Fable E7); hastalık G01\'de ölüm nedeni olarak.')
b('E', E, 'Bu metni bize beş yüz yıldan fazla sonra bir derleyici taşıdı: Diogenes Laertios, vasiyete rastladığını söyler ve filozofların hayatlarını anlattığı kitabına geçirir.',
  'Okuyucu sahnesi dönüşten önceye alındı (Fable öneri 2). DL V.11 "περιετύχομεν, οὕτω πως ἐχούσαις" ("aşağı yukarı şöyle"); "kelimesi kelimesine" çıktı. Diogenes ~MS 3. yy (modern tahmin). İlahi de onda (DL V.7–8).', 'OKUYUCU', cikar=True)
b('E', E, 'Önce ölmüş karısı: kemikleri, kendisi nereye gömülürse oraya konsun; çünkü karısı da bunu istemişti.', 'DL V.16.')
b('E', E, 'Son yıllarını paylaştığı kadına bir ev ve para bırakıyor. Gerekçesi tek cümle: bana karşı iyi davrandı.', 'DL V.13–14.')
b('E', E, 'Sonra kölelerine geliyor. Birinin hemen azat edilmesini istiyor; üç kişinin ve birinin çocuğunun da kızı evlendiğinde.',
  'DL V.14 Ambrakis; V.15 Tykhon, Philon, Olympios ve çocuğu. İlk duyuş için yeniden yazıldı (Fable E05).')
b('E', E, 'Ve şunu yazdırıyor: bana hizmet eden kölelerden hiçbiri satılmasın, yanlarında çalışmaya devam etsinler; yaşa gelince de hak ettiklerince azat edilsinler.',
  'DL V.15 "μὴ πωλεῖν δὲ τῶν παίδων μηδένα τῶν ἐμὲ θεραπευόντων, ἀλλὰ χρῆσθαι αὐτοῖς· ὅταν δ\' ἐν ἡλικίᾳ γένωνται, ἐλευθέρους ἀφεῖναι κατ\' ἀξίαν" (tam alıntı; Fable E4).', 'T cevap (D1)')
b('E', E, 'Hepsini değil. Aynı vasiyet kimi köleleri mirasçılarına bırakıyor, birine de yeni bir köle alınmasını istiyor.', 'DL V.13–15 (Simon\'a köle). Vasiyet aklamaz.', 'olgu')
b('E', E, 'Aynı el, Politika\'da şunu yazmıştı:', 'POL I.')
b('E', E, '"Kimi insanlar doğası gereği özgürdür, kimileri köle; bunlar için kölelik hem yararlı hem adildir."',
  'POL I.5 1255a1–2 "εἰσὶ φύσει τινὲς οἱ μὲν ἐλεύθεροι οἱ δὲ δοῦλοι, … οἷς καὶ συμφέρει τὸ δουλεύειν καὶ δίκαιόν ἐστιν" (Fable öneri 4a: ilk duyuşta anlaşılır, yumuşatmaz).',
  tts='Kimi insanlar doğası gereği özgürdür, kimileri köle; bunlar için kölelik hem yararlı hem adildir.')
b('E', E, 'Erdemin kahramanı diye andığı dostu ise bir anlatıya göre bir zamanlar köleydi.', 'C03 ekimi.', 'olgu')
b('E', E, 'Kitap kimin köle olduğunu söylemiyor; vasiyet de neden azat ettiğini.', 'Fable öneri 4b: çelişkinin iki yanı olgu olarak dengelenir.')
b('E', E, 'Ama Politika\'nın sonlarına doğru bir cümle daha var: bütün kölelerin önüne ödül olarak özgürlüğü koymanın neden daha iyi olduğunu, sonra anlatacağız.',
  'POL VII.10 1330a32–33.', 'DÖNÜŞ')
b('E', E, 'O açıklama elimizdeki kitapta yok. Kitap yarım bitiyor.', 'IDDIALAR f (Fable E5: "anlatmadı" bilinmiyor; Oikonomika I.5 sahte eser, girmez).')
b('E', E, 'Bir okumaya göre vasiyetteki o "hak ettiklerince", kitaptaki ödülün ta kendisi; vasiyet, yazılmamış o sayfa.',
  'İşaretli okuma, kelime bağıyla dayandırılır ve sınırlanır (κατ\' ἀξίαν ↔ ἆθλον; Fable öneri 4c).', 'M (işaretli okuma)',
  tts='Bir okumaya göre vasiyetteki o hak ettiklerince sözü, kitaptaki ödülün ta kendisi; vasiyet, yazılmamış o sayfa.')

G = 'Ayna'
b('G', G, 'Aristoteles Khalkis\'te hastalıktan öldü. Altmış üç yaşındaydı.', 'DL V.10 (Apollodoros). Eumelos girmez. Görüntü: düz ağız.')
b('G', G, 'Sokrates hiç yazmadı. Kaldı. Onu öğrencisi Platon yazdı.', 'Ayna, dört kısa cümleye açıldı (Fable öneri 5).', 'AYNA')
b('G', G, 'Aristoteles çok yazdı. Gitti. Son yazdırdığı sayfa ise kitabının anlatmadığını yaptı.', 'Ayna 2.', 'AYNA')
b('G', G, 'Yazdığın ile en son yaptığın çelişse, seni hangisiyle hatırlasınlar?', 'Son soru (merkez K1).', 'SON SORU')
b('G', G, 'Seri burada başa dönüyor. Bütün bölümler ve kalan adam, Sokrates, ekranda.', 'Bitiş ekranı. "ekranda" son 20 sn içinde (ölçülecek). Sıra merkezin kararı; Fable soru sona önerdi.', 'BİTİŞ')

json.dump({'voice': 'Emrullah (voice_id seslendirmeden önce creative_list_voices ile bulunacak)',
           'revizyon': 'rev2 (3 Aralık 2026): Fable senaryo okuması (fable/senaryo_okumasi.md) ve kaynak ikinci turu işlendi: Hermias arkı kronolojiye göre yeniden sıralandı, vasiyet alıntısı tamamlandı, Politika alıntısı 1255a1–2, okuyucu sahnesi vasiyetin önüne, ayna dört kısa cümle; rev1 K1 taslağı',
           'not': 'Kısaltmalar üretecin başında. İskelet: Kişōtenketsu (kanca sondan açılır). Alıntılar özgünden bizim Türkçemiz.',
           'segments': S}, open(os.path.join(ROOT, 'senaryo.json'), 'w'), ensure_ascii=False, indent=1)
w = sum(len(s['alt'].split()) for s in S)
print(len(S), 'segment', w, 'kelime', f'~{w/1.9/60:.1f} dk (1,9 kelime/sn)')
