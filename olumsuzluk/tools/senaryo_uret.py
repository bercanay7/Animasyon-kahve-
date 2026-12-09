#!/usr/bin/env python3
"""Ölümsüzlük senaryosu üreteci. tts: okunuş için yazım (OKU sözlüğü + sayılar), alt: özgün yazım.
Kullanım: python3 olumsuzluk/tools/senaryo_uret.py  → olumsuzluk/senaryo.json
Kaynak: capek:SATIR = kaynak/capek_vec_makropulos.txt (Çekçe özgün, kendi Türkçemiz); W s.N = Williams 1973.
İskelet: Kişōtenketsu + düşünce deneyi (uretim_plani.md §4)."""
import json, os, re

OKU = {"Čapek'in": "Çapek'in", "Čapek": "Çapek", "Bernard Williams": "Börnırd Vilyıms",
       "Williams'a": "Vilyıms'a", "Williams": "Vilyıms", "Berkeley": "Börkli",
       "Hieronymus": "Hiyeronimus", "Emilia Marty": "Emilya Marti", "Emilia'nın": "Emilya'nın",
       "Emilia": "Emilya", "Ellian MacGregor": "Elyan Makgregor", "Eugenia Montez": "Öjenya Montez",
       "Janek'in": "Yanek'in", "Janek'ten": "Yanek'ten", "Janek": "Yanek", "Gılgamış": "Gılgamış"}
SAYI = {"337": "üç yüz otuz yedi", "1922'de": "bin dokuz yüz yirmi ikide", "1972": "bin dokuz yüz yetmiş iki",
        "1600'lerin": "bin altı yüzlerin", "E. M.": "E, M."}

def oku(t):
    for k, v in SAYI.items():
        t = t.replace(k, v)
    for k in sorted(OKU, key=len, reverse=True):
        t = re.sub(r'(?<![\wÇĞİÖŞÜçğıöşü])' + re.escape(k) + r'(?![\wÇĞİÖŞÜçğıöşü])', OKU[k], t)
    return t

S = []
def s(id, bolum, alt, kaynak, isaret=None, tts=None):
    d = {"id": id, "bolum": bolum, "tts": "[calmly] " + (tts or oku(alt)), "alt": alt, "kaynak": kaynak}
    if isaret:
        d["isaret"] = isaret
    S.append(d)

K = "Kanca"
s("A01", K, "Bir salyangoz seni kovalıyor.", "İnternette dolaşan anonim düşünce deneyi (metni alınmadı). Kapak B ilk 5 sn. 4 kelime.", "T merak")
s("A02", K, "Dokunursa ölürsün. Dokunmazsa hiç ölmezsin.", "Deneyin kuralı + istisna (tutan hikâye: çelişki ilk iki cümlede).")
s("A03", K, "Bu oyunu 337 yıl oynamış bir kadın var.", "capek:1182, 1255 (337). Kapak A'nın vaadi (~7 sn).", "T merak M0")
s("A04", K, "Karel Čapek'in 1922'de Prag'da sahnelenen oyunu: Makropulos Olayı.", "Kimlik tek cümle, 'ben'siz. Prömiyer 1922 Prag (capek:6 önsöz; Burrell 1925 girişi: Prag Ulusal Tiyatrosu, Kasım 1922).", "A yeni ad: Čapek")
s("A05", K, "Ben bu hikâyede salyangoza değil, o kadına bakıyorum; ve sonunda ne yaptığına.", "Kurye 'ben' 1. M0 sorulur, cevabı G'de.", "T merak M0")

B = "Prag"
s("B01", B, "Prag sarayı, 1600'lerin başı. Oyunda İmparator İkinci Rudolf yaşlanıyor ve gençliğini geri istiyor.", "capek:1245 ('když začal stárnout… hledal elixír života'). Gerçek kişi; 'oyunda' işaretli (kurmaca).", "A yeni ad: Rudolf")
s("B02", B, "Saray hekimi Hieronymus Makropulos ona bir tarif yazıyor: insanı üç yüz yıl genç tutacak bir tarif.", "capek:1186 (hekim), 1245 ('aby zůstal tři sta let mlád').")
s("B03", B, "Ama imparator zehirlenmekten korkuyor ve emrediyor: Önce kızında dene.", "capek:1245 ('se bál, že by ho to kouzlo otrávilo, a poručil: Zkus to nejdříve na své dceři').")
s("B04", B, "Kızı on altı yaşında. Adı Elina.", "capek:1245 ('mně bylo šestnáct let'), 1162.", "A yeni ad: Elina")
s("B05", B, "Babası tarifi onun üzerinde deniyor. Elina bir hafta ateşler içinde yatıyor, sonra iyileşiyor.", "capek:1245 ('otec na mně zkusil'), 1247 ('týden… v horečce, ale uzdravila jsem se'). 'İçti' denmez (DOGRULAMA O2).")
s("B06", B, "İmparator sonuca inanmıyor ve hekimi dolandırıcı diye kuleye attırıyor. Elina babasının yazılarını alıp kaçıyor.", "capek:1249.")
s("B07", B, "Bence yolculuk burada kırılıyor: ölümsüzlüğü Elina seçmedi, başkası onun yerine seçti.", "Kullanıcının okuması ('başkasının iradesiyle'). Kuryenin yorumu, işaretli; olaydan sonra tek cümle.", "kırılma; M yorum (işaretli)")

C = "Üç yüz yıl"
s("C01", C, "Sonra yaşamaya devam ediyor, ama hep aynı adla değil. Kendi sözüyle: Aranızda insan üç yüz yıl yaşayamaz.", "capek:1203 ('Mezi vámi nemůže člověk zůstat naživu tři sta let').")
s("C02", C, "Elina Makropulos, Ellian MacGregor, Eugenia Montez… Ad değişiyor, baş harfler hep aynı kalıyor: E. M.", "capek:1189–1203 (adlar), 1083 (E. M. mühürü). Ekranda ad kartları.", "A yeni ad (bilerek, görsel liste)")
s("C03", C, "1922'de adı Emilia Marty: ünlü bir şarkıcı. Prag'da sahneden en az elli kez selama çıkıyor.", "capek:432 (temizlikçi: 'nejmíň padesátkrát děkovat'), 1259 (Emilia Marty, 12 yıldır).", "A yeni ad: Emilia")
s("C04", C, "Kulisin arkasında genç bir şarkıcı, Kristina, sevgilisine fısıldıyor: Onun gibi bir kadın olmak istiyorum.", "capek:440, 448 ('ta Marty je ohromná'), 462 ('chtěla být taková dáma, jako je ona'). Doruğu taşıyacak kişi ilk yarıda ekilir.", "A yeni ad: Kristina")
s("C05", C, "Sevgilisinin adı Janek. On sekiz yaşında.", "capek:482 (bir yıldır), 933 ('Osmnáct let').", "A yeni ad: Janek")
s("C06", C, "Ama Emilia Prag'a şarkı için gelmedi. Bir zarf için geldi.", "capek:1231 ('Já chtěla dostat tu věc'). Yüz yıllık miras davası anlatılmaz (sadelik).", "T merak M1")
s("C07", C, "Zarf, Janek'in babası Prus'un kasasında duruyor.", "capek:858 ('Je v pokladně'), 848 (obálka).", "A yeni ad: Prus")

D = "Saç tarama"
s("D01", D, "Emilia önce Janek'ten zarfı babasından çalmasını istiyor. Gölgeden babası çıkıyor: Zarfı ben getiririm. Ne zaman? Bu gece.", "capek:847–868.")
s("D02", D, "Sabah Prus zarfı vermiş. Ona şöyle diyor: Buz gibiydiniz; sanki ölü birini tutuyordum.", "capek:876 ('Studená jako led. Jako bych držel mrtvou').")
s("D03", D, "O sırada kapıya bir haber geliyor.", "capek:887–906 (uşak, mektup).")
s("D04", D, "Janek, babasının o kadının kapısına gittiğini görmüş. İki saat kapıda beklemiş, sonra eve dönmüş ve kendini öldürmüş.", "capek:910, 935 ('dvě hodiny čekal u vrat… pak jde domů'). Yöntem söylenmez (merkez, durdurucu: dram ölçüsü).", "BEDEL (olay)")
s("D05", D, "Prus oğlunun son mektubunu okuyor ve ağlıyor: On sekiz yaşındaydı.", "capek:926–937.")
s("D06", D, "Emilia o sırada aynanın karşısında saçını tarıyor.", "capek:936 ('vezme hřeben a češe se'), 902 (tuvalet masası).", "BEDEL")
s("D07", D, "Zavallıcık, diyor. Prus bağırıyor: Sizin için öldü! Emilia: Öyle çok kişi kendini öldürüyor ki.", "capek:936, 939–940 ('Bah, tolik se jich zabíjí!').", "BEDEL")
s("D08", D, "Ben bu sahnede ona öfkelenmek istiyorum. Ama karşımda bir kötü yok; donmuş biri var.", "Kurye 'ben' 2 (bedel anı). Kullanıcının 'duygusal anestezi'si; romantize etmeden, aklamadan ('kötüyü anlamak aklamak değildir').", "BEDEL; M yorum (işaretli)")

E = "Adı olmayan"
s("E01", E, "Zarfın içinden babasının tarifi çıkıyor: Yunanca yazılmış eski bir parşömen.", "capek:1227, 1231 ('řeckou věc'), 1444 ('Egó Hierónymos Makropúlos…'), 1472 ('Je to pergamen'). M1'in cevabı.", "cevap M1")
s("E02", E, "Çünkü etkisi bitiyor. Emilia yaşlanmaya başlamış: Dokunun, diyor, nasıl buz kesiyorum.", "capek:1233 ('Protože stárnu… jak ledovatím').")
s("E03", E, "Herkesin önünde bayılıyor. Uyandığında, başında soğuk bezlerle, odaya bir gölge gibi giriyor.", "capek:1281 (bayılma; avukat onu sarhoş edip sorgulamıştır: capek:1283–1290), 1412 ('vejde jako stín, s hlavou ovázanou obklady').")
s("E04", E, "Ve ilk kez kendi derdini anlatmaya çalışıyor: Can sıkıntısı… hayır, o da değil. Sizin dilinizde bunun adı yok.", "capek:1418.", "M alıntı")
s("E05", E, "Yüz, yüz otuz yıl dayanılıyor, diyor. Sonra insanın içinde ruh ölüyor.", "capek:1426.", "M alıntı")
s("E06", E, "Şarkı söylemek, susmakla aynı. Her şey aynı.", "capek:1428 ('Zpívat je to samé jako mlčet. Všecko je stejné.').", "M alıntı (somut: şarkı)")
s("E07", E, "Odadakilere dönüyor: Sizin için her şeyin bir değeri var, çünkü yakında öleceksiniz.", "capek:1432 ('Pro vás má všecko nějakou cenu… že brzo umřete').")
s("E08", E, "Bence kaybettiği şey zaman değil, ağırlık: her şey yeniden yapılabiliyorsa hiçbir şeyin bedeli yok. Janek'in ölümünün bile.", "Kullanıcının bedel cümlesi, kuryenin okuması (metinde kelimesi kelimesine yok: DOGRULAMA). Olaya (Janek) bağlı.", "BEDEL adı; M yorum (işaretli)")

F = "Dönüş"
s("F01", F, "Peki her şey bu kadar boşsa, neden geri geldi? Prus da bunu soruyor: Neden bir kez daha yaşamak istiyorsunuz?", "capek:1437.", "T merak M2")
s("F02", F, "Emilia bir süre susuyor. Sonra: Çünkü ölümden korkunç korkuyorum.", "capek:1438 ('– – Protože se strašně bojím smrti').", "cevap M2; DÖNÜŞ")
s("F03", F, "Prus: Ölümsüzler bundan da mı kurtulamıyor? Emilia: Kurtulamıyor.", "capek:1439–1440.")
s("F04", F, "Üç yüz yıl onun her duygusunu almış. Bir tek ölüm korkusunu bırakmış.", "Olay sonrası tek çıkarım (kullanıcının okuması: ölümden kaçış). 'X değildi, Y idi' paylaşım adayı.", "paylaşım; M (olaydan sonra tek)")
s("F05", F, "Bence ölümsüzlük ona ölümden kurtuluşu getirmemiş; yalnızca kaçışı ertelemiş.", "Kullanıcının Yalom okuması, ad yok (merkez kararı). İşaretli.", "M yorum (işaretli)")

G = "Formül"
s("G01", G, "Emilia köşedeki kıza dönüyor: Kristina, benden tiksiniyor musun?", "capek:1442 ('Kristinko, že si mě ošklivíš?'). Ondan önce: 'Çocuklar benden korkuyor.'", "TEPKİ başlar")
s("G02", G, "Kristina: Hayır. Size çok acıyorum.", "capek:1443 ('Je mi vás hrozně líto!').")
s("G03", G, "Acıyor musun? Kıskanmıyor musun bile?", "capek:1444 ('Líto?… Ty ani nezávidíš?').")
s("G04", G, "Emilia ürperiyor. Göğsünden katlanmış parşömeni çıkarıyor ve uzatıyor.", "capek:1444 ('Zachvěje se a vyjme ze záňadří složenou listinu').", "TEPKİ")
s("G05", G, "Önce torununun torununa: Ben de istemem.", "capek:1197 (praprababička), 1444–1445.")
s("G06", G, "Elli yıl önce ona âşık olmuş yaşlı bir soyluya. Soylu soruyor: Acıtır mı? Acıtır. O zaman istemem.", "capek:601–649 (Hauk, Eugenia, elli yıl), 1447–1451.")
s("G07", G, "Avukat istemiyor. Kâtibi geri çekiliyor. Prus'a soruyor: Üç yüz yıl yaşamaktan siz de mi korkuyorsunuz? Evet.", "capek:1452–1457.")
s("G08", G, "Kimse istemiyor mu?", "capek:1458 ('Bože, nikdo to tedy nechce?').", "T merak M3")
s("G09", G, "Sonra Kristina'ya uzatıyor: Senin oğlanını aldım. Al bunu. Üç yüz yıl yaşarsın, benim gibi şarkı söylersin.", "capek:1458 ('vzala jsem ti hocha; vem si to… budeš žít tři sta let. Budeš zpívat jako Emilia Marty').")
s("G10", G, "Kristina alıyor. Ve tek söz etmeden yanan mumun alevine tutuyor.", "capek:1459, 1465 ('Kristina mlčky dá listinu nad hořící svíčku'). Yakan Kristina (DOGRULAMA O1).", "cevap M3; TEPKİ")
s("G11", G, "Erkekler ayağa fırlıyor: Yakma! Alın elinden! Prus onları durduruyor: Bırakın yapsın.", "capek:1466–1470.")
s("G12", G, "Parşömen yanmak istemiyor; yavaş yavaş kararıyor. Yaşlı soylu yalvarıyor: Bir parçacık olsun bırakın!", "capek:1471–1474.")
s("G13", G, "Ve Emilia gülüyor: Hahaha, ölümsüzlüğün sonu!", "capek:1484. Oyunun son repliği.", "cevap M0")
s("G14", G, "Perde iniyor. Oyun onun ölümünü göstermiyor; ama artık yaşlanacağını biliyoruz.", "capek:1485; 1233 ('stárnu'). 'Öldü' denmez (DOGRULAMA O4; Williams'ın 'ölür'ü operadan).")

H = "Okuyucu"
s("H01", H, "Elli yıl sonra, 1972, Berkeley. Ruhun ölümsüzlüğü üzerine bir konferans dizisi.", "W s. 82 (1972 dersi, Kaliforniya Üniversitesi, Berkeley; Foerster dizisi). 'Elli yıl' = 1922→1972.")
s("H02", H, "Kürsüye İngiliz filozof Bernard Williams çıkıyor ve konusunu söylüyor: ruhun ölümlülüğü.", "W s. 82 ('My kindred spiritual subject is, one might say, the mortality of the soul').", "A yeni ad: Williams (okuyucu, bilerek)")
s("H03", H, "Örneği Elina Makropulos.", "W s. 82.")
s("H04", H, "Williams'a göre insanı yarına taşıyan istekler var: bir kitabı bitirmek, birini yeniden görmek. Yaşayacağın için istediğin şeyler değil, yaşamak istemeni sağlayan şeyler. Bunlara kategorik arzu diyor.", "W s. 86 ('categorical desire': yaşıyor olmaya bağlı olmayan, yaşamayı isteten). Terim: ne olduğu ve ne olmadığı tek cümlede.", "M kavram (tanımlı)")
s("H05", H, "Elina'da o istekler tükenmişti: Williams'a göre bir insanın başına gelebilecek, ona anlamlı gelebilecek her şey çoktan gelmişti.", "W s. 90.")
s("H06", H, "Sonsuza dek aynı kişi kalırsan, Elina gibi kendinden bıkarsın; başka biri olursan, sonsuza dek yaşayan artık sen değilsin.", "W s. 91, 100 (iki şart).", "M (Elina'ya bağlı)")
s("H07", H, "Ama Williams ölümü övmüyor: ölüm hâlâ kötü bir şey. Yalnız hep ya çok erken geliyor, ya çok geç.", "W s. 82 ('death is reasonably regarded as an evil'), 100 ('either too early or too late').")
s("H08", H, "Elina için çok geç gelmişti. Williams yazısını Latince bir sözle bitiriyor ve onu bilerek yanlış çeviriyor: ölme şansı olduğu için şanslı.", "W s. 100 ('felix opportunitate mortis… lucky in having the chance to die'). Künyeli kısa alıntı (açıklamaya).")

I = "Čapek"
s("I01", I, "Peki Čapek bu oyunu umutsuz bir oyun olarak mı yazdı?", "capek:6 (önsöz).", "T merak")
s("I02", I, "Önsözünde tersini söylüyor: uzun ömrü gelecekteki bir cennet gibi anlatan bir başka oyuna cevap olarak yazmış, ve insanlara avutucu bir şey söylemek istemiş.", "capek:6 (Shaw'un uzun ömür tezi; 'říci lidem něco útěšného a optimistického'). Shaw adı verilmez (ikinci yarıda yeni ad yok).", "paylaşım (X değildi, Y idi)")
s("I03", I, "Altmış yıllık bir hayatın hiç de kötü olmadığını.", "capek:6 ('prohlásit šedesátiletý (průměrně) život za přiměřený a dosti dobrý').")

J = "Kapanış"
s("J01", J, "Salyangoza dönelim. Bir izleyicimiz bu deneyin başka bir sonunu anlattı.", "@rkserif, Dune yorumu (kanal/IZLEYICI_ISTEKLERI.md). Kapanış kancadaki imgeye döner.")
s("J02", J, "Evren biter. Yıldızlar birer birer söner. Geriye sen ve salyangoz kalırsın.", "İzleyicinin anlattığı son (kendi cümlemiz).")
s("J03", J, "Ve sen kaçmayı bırakırsın.", "İzleyicinin sonu.")
s("J04", J, "Oyundaki yaşlı avukatın sözü aklımda: Ölüm korkumuzu ancak gençlik böyle güzel yakabilir.", "capek:1481 ('Jen mládí může tak nádherně spálit… náš strach před smrtí').")
s("J05", J, "Acının ve sonun olmadığı bir yerde, sen kim olurdun?", "Kullanıcının sorusu; hüküm açık. Başlığın sorusu ('Sonsuza Dek Kim Olurdun?').", "soru (açık)")
s("J06", J, "Ölümsüzlüğü elinden kaçıran bir kralın hikâyesi de var: Gılgamış, ekranda.", "Bitiş ekranı. süre − 20 ≤ 'ekranda' seslendirmeden sonra ölçülür.")

out = {"voice": "Emrullah ya da kullanıcının klonu (karar kullanıcının kaydından sonra; voice_id creative_list_voices ile)",
       "revizyon": "rev1 (9 Aralık 2026): K2 taslağı, Fable öncesi",
       "not": "İskelet Kişōtenketsu + düşünce deneyi. Čapek alıntıları Çekçe özgünden kendi Türkçemiz (capek:SATIR). Williams fikir + künyeli kısa alıntı. Janek'in ölümünde yöntem yok. 'Öldü' denmez: oyun Elina'nın ölümünü göstermez.",
       "segments": S}
yol = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "senaryo.json")
json.dump(out, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
kel = sum(len(x["alt"].split()) for x in S)
kar = sum(len(x["tts"]) for x in S)
print(f"{len(S)} segment, {kel} kelime, tts {kar} karakter → {yol}")
