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
s("A02", K, "Dokunursa ölürsün. Dokunmazsa hiç ölmezsin. Ve o hiç durmaz.", "Deneyin kuralı + istisna; 'hiç durmaz' kapak B'nin 'dokunacak'ını söze döker (Fable Ö19).")
s("A03", K, "Bu oyunu 337 yaşına kadar oynamış bir kadın var.", "capek:1182, 1255 (337 = yaşı; Fable Ö6). Kapak A'nın vaadi (~6 sn).", "T merak M0")
s("A04", K, "Karel Čapek'in 1922'de Prag'da sahnelenen oyunu: Makropulos Olayı.", "Kimlik tek cümle, 'ben'siz. Prömiyer Kasım 1922, Prag (tiyatro adı anlatımda yok; Burrell 1925 'Ulusal Tiyatro' diyor, Fable Vinohrady diyor: açıklamaya yazılacaksa sınanır).", "A yeni ad: Čapek")
s("A05", K, "Ben bu hikâyede salyangoza değil, o kadına bakıyorum; ve sonunda elindekini kime uzattığına.", "Kurye 'ben' 1. M0 sorulur (kapak C'ye ipucu: Fable Ö18/§6); cevabı G'de.", "T merak M0")

B = "Prag"
s("B01", B, "Prag sarayı, 1600'lerin başı. Čapek'in oyununda İmparator İkinci Rudolf yaşlanıyor ve gençliğini geri istiyor.", "capek:1245. Gerçek kişi; işaret cümlenin içinde (Fable E5).", "A yeni ad: Rudolf")
s("B02", B, "Saray hekimi Makropulos ona bir tarif yazıyor: insanı üç yüz yıl genç tutacak bir tarif.", "capek:1186, 1245 ('aby zůstal tři sta let mlád'). 'Hieronymus' çıktı (Fable Ö4).")
s("B03", B, "Ama oyundaki imparator zehirlenmekten korkuyor. Kızı yıllar sonra onun emrini şöyle anlatacak: Önce kızında dene.", "capek:1245 ('se bál… a poručil: Zkus to nejdříve na své dceři'). Söz Elina'nın aktarımı (Fable E5).")
s("B04", B, "Kızı on altı yaşında. Adı Elina.", "capek:1245, 1162.", "A yeni ad: Elina")
s("B05", B, "Babası tarifi onun üzerinde deniyor. Elina bir hafta ateşler içinde yatıyor, sonra iyileşiyor.", "capek:1245, 1247. 'İçti' denmez (DOGRULAMA O2).")
s("B06", B, "Čapek'in imparatoru sonuca inanmıyor ve hekimi dolandırıcı diye kuleye attırıyor. Elina babasının yazılarını alıp kaçıyor.", "capek:1249 (Fable E5).")
s("B07", B, "Bence her şey burada kırılıyor: ölümsüzlüğü Elina seçmedi; onun yerine bir imparator seçti.", "Kullanıcının okuması. 'Yolculuk' kanalın iç dili, çıktı (Fable Ö19). İşaretli tek çıkarım.", "kırılma; M yorum (işaretli)")

C = "Üç yüz yıl"
s("C01", C, "Sonra yaşamaya devam ediyor; ama hep başka bir adla.", "capek:1189–1203.")
s("C02", C, "Elina Makropulos, Ellian MacGregor, Eugenia Montez… Ad değişiyor, baş harfler hep aynı kalıyor: E. M. Aranızda üç yüz yıl aynı adla yaşanmaz, diyor.", "capek:1083 (E. M. mühürü), 1189–1203; son cümle capek:1203'ün dolaylı aktarımı, tırnaksız (Fable Ö11). Ekranda ad kartları.", "A yeni ad (bilerek, görsel liste)")
s("C03", C, "Sen kaçıncı adında kendin olmayı bırakırdın?", "Başlığın sorusu gövdede (Fable Ö3).", "T 'sen'")
s("C04", C, "1922'de afişlerdeki adı Emilia Marty: ünlü bir şarkıcı. Sahneden en az elli kez selama çıkıyor.", "capek:432 ('nejmíň padesátkrát děkovat'), 1259. Sahne adı bir kez; anlatıcı hep 'Elina' (Fable Ö4). Şehir adı oyunda yok (Fable Ö7).", "A sahne adı")
s("C05", C, "Boş sahnede genç bir şarkıcı, Kristina, sevgilisine fısıldıyor: Onun gibi bir kadın olmak istiyorum.", "capek:431, 440, 448, 462 ('taková dáma, jako je ona'). Doruğu taşıyacak kişi ilk yarıda ekilir.", "A yeni ad: Kristina")
s("C06", C, "Sevgilisinin adı Janek. On sekiz yaşında. Ve o gün Janek de Elina'ya tutuluyor.", "capek:482, 688 ('co se ten Janek tak omámil'), 931, 933 (Fable Ö1).", "A yeni ad: Janek")
s("C07", C, "Ama Elina bu şehre şarkı için gelmedi. Bir zarf için geldi.", "capek:1231 ('Já chtěla dostat tu věc').", "T merak M1")
s("C08", C, "Zarf, Janek'in babası Prus'un kasasında duruyor.", "capek:847 (obálka), 858 ('Je v pokladně').", "A yeni ad: Prus")

D = "Saç tarama"
s("D01", D, "Elina önce Janek'ten zarfı babasının kasasından çalmasını istiyor. Gölgeden babası çıkıyor. Elina ona dönüyor: Zarfı siz getirin. Prus: Ne zaman? Elina: Bu gece.", "capek:847–868 (Fable E2: replikler doğru kişide).")
s("D02", D, "Sabah Prus zarfı vermiş. Ona şöyle diyor: Buz gibiydiniz; sanki ölü bir kadını tutuyordum.", "capek:876 ('Studená jako led. Jako bych držel mrtvou').")
s("D03", D, "Kapıya bir haber geliyor. Janek, babasının Elina'nın oteline girdiğini görmüş. İki saat kapıda beklemiş, sonra eve dönmüş ve kendini öldürmüş.", "capek:870 (otel), 887–910, 935 ('dvě hodiny čekal u vrat'). Yöntem söylenmez (merkez, durdurucu). Eski D03 köprüsü katıldı (Fable Ö19).", "BEDEL (olay)")
s("D04", D, "Prus oğlunun son mektubunu okuyor ve ağlıyor: On sekiz yaşındaydı.", "capek:926–937.")
s("D05", D, "Elina o sırada aynanın karşısında saçını tarıyor.", "capek:936 ('vezme hřeben a češe se'), 902.", "BEDEL")
s("D06", D, "Zavallıcık, diyor. Prus bağırıyor: Sizin için öldü! Elina: Öyle çok kişi kendini öldürüyor ki.", "capek:936, 939–940.", "BEDEL")
s("D07", D, "Ben bu sahnede ona öfkeleniyorum. Sonra bakıyorum: 337 yıl, ve hiçbir şey. Karşımda öfkemi duyacak biri yok; donmuş biri var.", "Kurye 'ben' 2 (bedel anı). Aklama hükmü yok (Fable E6); kapak A'nın sözü ('hiçbir şey') bir kez.", "BEDEL; M yorum (işaretli)")

E = "Adı olmayan"
s("E01", E, "Zarfın içinden babasının tarifi çıkıyor: Yunanca yazılmış eski bir parşömen.", "capek:1227, 1231 ('řeckou věc'), 1444, 1472 ('pergamen'). M1'in cevabı.", "cevap M1")
s("E02", E, "Ona şimdi lazım, çünkü etkisi bitiyor. Üç yüz yıl kaçtığı şey ona yetişmiş: Dokunun, diyor, nasıl buz kesiyorum.", "capek:1233 ('Protože stárnu… jak ledovatím'). 'Dokunun' kancanın fiili (Fable Ö3).")
s("E03", E, "Avukatların sorgusunda bayılıyor. Uyandığında, başında soğuk bezlerle, odaya bir gölge gibi giriyor.", "capek:1281–1291 (sorgu ve bayılma; Fable Ö8), 1412. Sahte itiraf dekoru anlatılmaz.")
s("E04", E, "Ve derdini anlatmaya çalışıyor: Can sıkıntısı… hayır, o da değil. Sizin dilinizde bunun adı yok.", "capek:1418. 'İlk kez' çıktı (capek:831; Fable Ö9).", "M alıntı")
s("E05", E, "Yüz, yüz otuz yıl dayanılıyor, diyor. Sonra insanın içinde ruh ölüyor.", "capek:1426.", "M alıntı")
s("E06", E, "Şarkı söylemek, susmakla aynı. Her şey aynı.", "capek:1428.", "M alıntı (somut: şarkı)")
s("E07", E, "Odadakilere dönüyor: Siz her ölümü ne çok büyütüyorsunuz. Sizin için her şeyin bir değeri var, çünkü yakında öleceksiniz.", "capek:1422 ('A vy se tolik naděláte s každou pitomou smrtí'), 1432 (Fable Ö10).")
s("E08", E, "Bence kaybettiği şey zaman değil, ağırlık: Janek'in ölümü bile ona bir şey tartmıyor.", "Kullanıcının bedel okuması, kuryenin yorumu; olaya bağlı (Fable Ö10).", "BEDEL adı; M yorum (işaretli)")

F = "Dönüş"
s("F01", F, "Peki her şey bu kadar boşsa, neden geri geldi? Prus da bunu soruyor: Neden bir kez daha yaşamak istiyorsunuz?", "capek:1437.", "T merak M2")
s("F02", F, "Elina bir süre susuyor. Sonra: Çünkü ölümden çok korkuyorum.", "capek:1438 ('strašně'; Fable Ö12).", "cevap M2; DÖNÜŞ")
s("F03", F, "Prus: Ölümsüzler bundan da mı kurtulamıyor? Elina: Kurtulamıyor.", "capek:1439–1440.")
s("F04", F, "Bence üç yüz yıl ondan neredeyse her şeyi almış; bir tek ölüm korkusunu bırakmış.", "Kullanıcının okuması (ölümden kaçış). 'Neredeyse': capek:1223, 1436 (Fable E7).", "paylaşım; M yorum (işaretli)")
s("F05", F, "Salyangoz hâlâ arkasında.", "Kancanın imgesi gövdede (Fable Ö3); eski F05 (ikinci çıkarım) çıktı.")

G = "Formül"
s("G01", G, "Elina köşedeki kıza dönüyor: Kristina, benden tiksiniyor musun?", "capek:1442.", "TEPKİ başlar")
s("G02", G, "Kristina: Hayır. Size çok acıyorum.", "capek:1443.")
s("G03", G, "Acıyor musun? Kıskanmıyor musun bile?", "capek:1444.")
s("G04", G, "Elina ürperiyor. Göğsünden katlanmış parşömeni çıkarıyor.", "capek:1444.", "TEPKİ")
s("G05", G, "İlk seferinde onun yerine bir imparator seçmişti. Bu sefer kendisi seçiyor: Ben artık istemiyorum.", "capek:1245 ↔ 1444 ('Já to už nechci'). M0'ın asıl cevabı; paylaşım cümlesi (Fable Ö5, Ö15).", "cevap M0; paylaşım")
s("G06", G, "Parşömeni uzatıyor. Torununun torunu istemiyor.", "capek:1197 ('praprababička nebo co'), 1444–1445.")
s("G07", G, "Elli yıl önce ona âşık olmuş yaşlı bir soylu soruyor: Acıtır mı? Acıtır. O zaman istemem.", "capek:603, 639, 1447–1451.")
s("G08", G, "Avukat istemiyor. Kâtibi geri çekiliyor. Prus'a soruyor: Üç yüz yıl yaşamaktan siz de mi korkuyorsunuz? Evet.", "capek:1452–1457.")
s("G09", G, "Kimse istemiyor mu?", "capek:1458.", "T merak M3")
s("G10", G, "Sonra Kristina'ya uzatıyor: Sevdiğin çocuğu elinden aldım. Al bunu. Üç yüz yıl yaşarsın, benim gibi şarkı söylersin.", "capek:1458 ('vzala jsem ti hocha'; Fable Ö12: 'oğlanını' seste 'oğlunu').")
s("G11", G, "Kristina alıyor: Teşekkür ederim. Ve tek söz etmeden yanan mumun alevine tutuyor.", "capek:1459, 1465 (Fable Ö14). Yakan Kristina (DOGRULAMA O1).", "cevap M3; TEPKİ")
s("G12", G, "Onun gibi olmak isteyen tek kişi, onun gibi olmanın tarifini yakıyor.", "C05 (capek:462) ↔ G11 (capek:1465). Paylaşım cümlesi (Fable Ö15). Olaydan sonra tek çıkarım.", "paylaşım")
s("G13", G, "Erkekler ayağa fırlıyor: Yakma! Alın elinden! Prus onları durduruyor: Bırakın yapsın.", "capek:1466–1470.")
s("G14", G, "Parşömen yanmak istemiyor; yavaş yavaş kararıyor. Yaşlı soylu yalvarıyor: Bir parçacık olsun bırakın!", "capek:1471–1474.")
s("G15", G, "Yaşlı avukat yanan kâğıda bakıyor: Ölüm korkumuzu ancak gençlik böyle yakabilir.", "capek:1481 ('Jen mládí může tak nádherně spálit… náš strach před smrtí'); 'güzel' bilerek çıktı, tırnaksız kısaltma; kapanıştan buraya taşındı (Fable E3).")
s("G16", G, "Ve Elina gülüyor: Ölümsüzlüğün sonu!", "capek:1484 ('Hahaha, konec nesmrtelnosti!'). Kahkaha seste ve altyazıda yok, görüntüde (Fable Ö12).", "cevap M0")
s("G17", G, "Perde iniyor. Oyun onun ölümünü göstermiyor; ama artık yaşlanacağını biliyoruz.", "capek:1485; 1233. 'Öldü' denmez (DOGRULAMA O4).")

H = "Okuyucu"
s("H01", H, "Elli yıl sonra, 1972, Berkeley. Ruhun ölümsüzlüğü üzerine bir konferans dizisi.", "W s. 82 (1972 dersi). Canlandırma notu açıklamaya.")
s("H02", H, "İngiliz filozof Bernard Williams konusunu söylüyor: ruhun ölümlülüğü. Öbür dünyayı değil, bu dünyada hiç bitmeyen bir ömrü konuşacak.", "W s. 82. 'Öbür dünyayı değil' (Fable Ö16: ahiret itirazı okunmasın).", "A yeni ad: Williams (okuyucu, bilerek)")
s("H03", H, "Örneği Elina Makropulos. Ve sana bir soru soruyor: Yarın seni yataktan ne kaldırıyor?", "W s. 86 (kategorik arzu; terim anlatımda yok, açıklamada: Fable Ö2). Soru biçimi bizim.", "T 'sen'")
s("H04", H, "Bitirmek istediğin bir kitap, yeniden görmek istediğin biri. Yaşadığın için istediğin şeyler değil, seni yaşamaya isteten şeyler.", "W s. 86 (örnekler bizim; Williams'a mal edilmez: Fable 4.4).", "M (somut örnekle)")
s("H05", H, "Williams'a göre Elina'da o istekler bitmişti: başına gelebilecek her şey çoktan gelmişti.", "W s. 90.")
s("H06", H, "Sen sonsuza dek aynı kişi kalırsan, Elina gibi kendinden bıkarsın; başka biri olursan, sonsuza dek yaşayan artık sen değilsin.", "W s. 91, 100 (iki şart). Başlığın cevabı ('sen' önde: Fable 4.4).", "M (Elina'ya bağlı)")
s("H07", H, "Ama Williams ölümü övmüyor: ölüm hâlâ kötü bir şey. Yalnız hep ya çok erken geliyor, ya çok geç. Elina için çok geç gelmişti.", "W s. 82, 100. 'Felix opportunitate mortis' anlatımdan çıktı: Williams'ta EM'in aksine bizim için ve intihar anlatılan bir filmde 'ölme şansı' yanlış okunur (Fable E4; başkan W s. 100'de doğruladı). Açıklamaya künyeyle.")

J = "Kapanış"
s("J01", J, "Salyangoz hâlâ peşinde. Bir izleyicimiz bu deneyin sonunu şöyle anlattı.", "@rkserif (kanal/IZLEYICI_ISTEKLERI.md). Boş köprü düzeldi (Fable Ö19).")
s("J02", J, "Onun anlattığı sonda evren biter. Yıldızlar birer birer söner. Geriye bir adam ve bir salyangoz kalır.", "İzleyicinin sonu, üçüncü kişi (Fable E3).")
s("J03", J, "Ve adam, kaçacak hiçbir şey kalmadığında, durur.", "Fable E3: 'sen kaçmayı bırakırsın' çıktı.")
s("J04", J, "Čapek bu oyuna trajedi demedi; komedi dedi. Önsözünde insanlara avutucu bir şey söylemek istediğini yazıyor: altmış yıllık bir hayat yeterli, ve epeyce iyi.", "capek:6 ('Tato nová komedie'; 'říci lidem něco útěšného a optimistického'; 'šedesátiletý (průměrně) život za přiměřený a dosti dobrý'). Shaw'a 'cevap' değil (Fable E1). Kapanışın son sözü hayattan yana (Fable E3).", "paylaşım (X değildi, Y idi)")
s("J05", J, "Sonun olmadığı bir yerde, sen kim olurdun?", "Kullanıcının sorusu; 'acı' yarısı çıktı, film acısız bir dünya kurmadı (Fable Ö17). Başlığın sorusu. Hüküm açık.", "soru (açık)")
s("J06", J, "Ölümsüzlüğü elinden kaçıran bir kralın hikâyesi de var: Gılgamış, ekranda.", "Bitiş ekranı. 'ekranda'dan sonra kuyruk ≤ 19 sn (Fable Ö20).")

out = {"voice": "Emrullah ya da kullanıcının klonu (karar kullanıcının kaydından sonra; voice_id creative_list_voices ile)",
       "revizyon": "rev2 (9 Aralık 2026): Fable senaryo okuması işlendi (fable/senaryo_okumasi.md; 7 engelleyici, hepsi kabul); rev1 K2 taslağı",
       "not": "İskelet Kişōtenketsu + düşünce deneyi. Čapek alıntıları Çekçe özgünden kendi Türkçemiz (capek:SATIR). Williams fikir + künyeli kısa alıntı. Janek'in ölümünde yöntem yok. 'Öldü' denmez: oyun Elina'nın ölümünü göstermez.",
       "segments": S}
yol = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "senaryo.json")
json.dump(out, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
kel = sum(len(x["alt"].split()) for x in S)
kar = sum(len(x["tts"]) for x in S)
print(f"{len(S)} segment, {kel} kelime, tts {kar} karakter → {yol}")
