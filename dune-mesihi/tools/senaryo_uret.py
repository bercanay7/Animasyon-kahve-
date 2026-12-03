#!/usr/bin/env python3
"""Dune Mesihi senaryosu üreteci. tts: okunuş için yazım (OKU sözlüğü), alt: özgün yazım.
Kullanım: python3 dune-mesihi/tools/senaryo_uret.py  → dune-mesihi/senaryo.json
Kaynak kısaltmaları: kaynak/DOGRULAMA.md (H1–H6 Herbert, K1–K13 kitap)."""
import json, os, re
OKU = {"Paul'ün": "Pol'ün", "Paul'e": "Pol'e", "Paul'le": "Pol'le", "Paul'ü": "Pol'ü", "Paul": "Pol",
       "Chani'nin": "Çani'nin", "Chani": "Çani", "Frank Herbert'in": "Frenk Hörbırt'ın", "Herbert": "Hörbırt",
       "John Campbell": "Con Kembıl", "Campbell": "Kembıl", "Ganima": "Ganima", "Frankenstein": "Frankenştayn",
       "Victor": "Viktor", "Atreides": "Atreydis", "Dune'u": "Dün'ü", "Dune": "Dün"}
def oku(t):
    for k in sorted(OKU, key=len, reverse=True):
        t = re.sub(r'(?<![\wÇĞİÖŞÜçğıöşü])' + re.escape(k) + r'(?![\wÇĞİÖŞÜçğıöşü])', OKU[k], t)
    return t
S = []
def s(id, bolum, alt, kaynak, isaret=None, tts=None):
    d = {"id": id, "bolum": bolum, "tts": "[calmly] " + (tts or oku(alt)), "alt": alt, "kaynak": kaynak}
    if isaret: d["isaret"] = isaret
    S.append(d)

K = "Kanca"
s("A01", K, "Bu adam kör. Ama hâlâ görüyor: yarını, gelecek yılı, kendi adına ölecek insanları.", "K4–K5 (körlük, kehanetle görmek). Kapak B'nin vaadi ilk cümlede. Görüntü: kumda tek dik figür, önünde soluk mavi izler.", "T merak M1")
s("A02", K, "Her şeyi önceden gördü, yine de kaçamadı. Bir tek şeyi görmedi.", "K3, K7. Kapak A ve başlığın vaadi.", "T merak M2, M3")
s("A03", K, "Ben bu hikâyede geleceği bilen bir adama bakıyorum, ve bir soruya: Sonunu bildiğin bir yolu yürürsen, o yolu sen mi seçmiş olursun?", "Kurye 'ben' 1 (BAKIS kararı 1). Kullanıcının okuması: geleceği görmenin hapsi.", "T merak M4")
s("A04", K, "Frank Herbert'in 1969 romanı, Dune Mesihi. Üçüncü Dune filmi bu kitabı uyarlıyor; ben kitabın sonunu da anlatacağım.", "K11 (1969). Kimlik + sürpriz uyarısı tek cümle (merkez: köprüye dönmez). Ekranda küçük not: 'kitabın sonu anlatılıyor'. Filmin içeriğine dair cümle yok.")

B = "İmparator"
s("B01", B, "Paul Atreides yıllar önce çölde bir kaçaktı. Fremen denen çöl halkı onu saklamış, onunla birlikte savaşmıştı.", "Dune (1965) özeti; 'on iki yıl' K12 doğrulanınca 'yıllar' yerine girebilir.", "A yeni ad: Fremen")
s("B02", B, "Şimdi bilinen evrenin imparatoru. Çöl gezegeninde, taştan bir sarayda yaşıyor.", "Kitabın genel durumu.")
s("B03", B, "Yanında iki kişi var. Biri Chani: çölde tanıyıp sevdiği Fremen kadın. Öteki Stilgar: onu ilk günden koruyan, çöldeki yol arkadaşı.", "Kişiler. Doruğu taşıyacak iki kişi ilk perdede ekilir.", "A yeni ad: Chani, Stilgar")
s("B04", B, "Bir de imparatoriçesi var; ama o evlilik yalnızca bir antlaşma.", "Irulan (adsız): siyasi evlilik (Dune'un sonu). E02'de geri döner.")

C = "Hesap"
s("C01", C, "Paul'ün adına bir savaş yürüyor. Onun adını taşıyan ordular gezegenden gezegene ilerliyor.", "Kitabın arka planı. 'Cihad / kutsal savaş' kullanılmaz (merkez, durdurucu).")
s("C02", C, "Bir gün Paul, Stilgar'a eski tarih kayıtlarını okumasını söylüyor: eski fatihleri, eski katliamları.", "K2 (B87, Cengiz Han önerisi; Korba makaraları getirmiş).")
s("C03", C, "Sonra kendi hesabını yüksek sesle yapıyor: En temkinli tahminle altmış bir milyar insan öldürdüm. Doksan gezegeni kısırlaştırdım. Beş yüz gezegenin direncini tamamen kırdım.", "K1 B87 s. 135–136: 'at a conservative estimate, I've killed sixty-one billion, sterilized ninety planets, completely demoralized five hundred others' (kendi çevirimiz; demoralized → direncini kırdım). Bedel tam ağırlıkla, olay olarak.", "bedelin sayısı")
s("C04", C, "Kırk inancın bütün mensuplarını yok ettim.", "K1: 'wiped out the followers of forty religions' (Korba araya girer). Kurgu içi; gerçek dinle karşılaştırma yok.")
s("C05", C, "Kendini tarihin en büyük katliamcılarıyla kıyaslıyor; onların sayıları kendi sayısının yanında küçük kalıyor.", "K2: Cengiz Han ve Hitler kıyası. Merkez (durdurucu): adlar anlatımda yok, yalnız kitabın kıyası.")
s("C06", C, "Stilgar dinliyor ve yalnızca şunu soruyor: O adam da imparatorluk askerlerinden miydi, efendim?", "K2: 'Was he of the Sardaukar, m'Lord?' (Sardaukar → imparatorluk askerleri). Stilgar'ın tek sahnesi: dost huşu içinde (K9 'superstitious awe').")
s("C07", C, "Bir zamanlar çölde Paul'le yan yana yürüyen adam, artık ona efendim diyor.", "Kurye çıkarımı olaydan sonra tek cümle (somut olay ilkesi). K9.")

D = "Koridor"
s("D01", D, "Peki neden durdurmuyor? Çünkü Paul geleceği görüyor; tek bir geleceği değil, önündeki bütün yolları.", "Kehanet (Dune ve Mesih).", "T merak M2 tekrar")
s("D02", D, "Bir gün her şeyi bırakıp kaçmayı düşünüyor. Kitap onun aklından şunu geçiriyor: Faydasız bir düşünce; savaş onun hayaletinin peşinden gelecekti.", "K3 B87 s. 45–46: 'It was a useless thought, and he knew it. The Jihad would follow his ghost.' (Jihad → savaş).")
s("D03", D, "Adı ondan büyümüştü. Ölse de kaybolsa da, savaş onun adıyla yürüyecekti.", "K3: 'His name would remain behind. The Jihad would find new and more terrible centers…' (yaklaşık aktarım, tırnaksız).")
s("D04", D, "Gördüğü bütün yollar, sonunda aynı dar geçide çıkıyor. Paul o geçidin içinde yürüyor.", "Görüntü kuralı 'dar koridor' (Gemini okuması). K13 (öteki yollar daha kötü) doğrulanınca bir cümle eklenebilir.", "M imge")

E = "Çocuk"
s("E02", E, "Yıllardır imparatoriçe, Chani'nin yemeğine gizlice bir ilaç katıyor: Chani'nin çocuğu olmasın diye.", "K6 B75 s. 17–18 ('secretly administering a contraceptive'), B87 s. 193.")
s("E03", E, "Sonunda Chani hamile kalıyor.", "K6 (eski Fremen beslenmesi; ayrıntı anlatımda yok).")
s("E04", E, "Paul'ün görüsü doğacak çocuğu da gösteriyor: bir kız.", "K7 ('The vision had contained only a daughter'). M3 ekilir.", "T merak M3")
s("E05", E, "Görü ona bir şey daha gösteriyor: Chani doğumda ölecek.", "K15 (ikinci tur, alt ajan): Paul ölümün türünü önceden görüyor ('he had a particular death…'; 'This was the way the vision went. Chani is dead.').", "bedel ekilir")
s("E06", E, "Chani doğumu çölde, kendi halkının arasında yapmak istiyor. Paul evet diyor ve içinden geçiriyor: Bedelini ödemeliyim.", "K15 B75 s. 38–39: 'Yes, he whispered. And he thought: I must pay the price.' (alt ajan buldu; başkan araçla tekrar edemedi, arama kararsız). Sietch → çöldeki halkı.", "TEPKİ 1 (kabul)")

F = "Taş yakıcı"
s("F01", F, "Bir gece Paul şehirde bir eve gidiyor. Görüsünde o evi görmüş, orada ne olacağını biliyor. Yine de gidiyor.", "K14 B87: Otheym's house, Fate's house (✔ başkan); LitCharts 18 'Fulfilling his vision'.")
s("F01b", F, "Patlama oluyor. Kitap onun içinden şunu geçiriyor: Olması gerektiği gibi oldu. Biri bağırıyor: Taş yakıcı!", "K14: 'an odd sense of fulfillment. It went the way it must. Stone burner! someone screamed.' (✔ başkan, dunemessiah0000unse).")
s("F02", F, "Taş yakıcı, patladığı yerdekilerin gözlerini yakan bir silah. Paul kör oluyor; yanındaki askerler de.", "K4 (Naraj'da da kör eden silah).", "bedel")
s("F03", F, "Fremen yasası açık: Kör bir adam çöle bırakılır.", "K5: 'a blind man should be abandoned in the desert, his water given up to Shai-hulud' (Shai-hulud adı yok).", "bedel")
s("F04", F, "Paul kör askerlerine yeni, yapay gözler aldırıyor. Kendisi takmıyor.", "K5 (alt ajan: Tleilaxu gözleri; Paul kendisi reddeder). İkinci turda sayfa.")
s("F05", F, "Çünkü görüsü hâlâ görüyor. Ve şöyle diyor: Körlerin çöle bırakılması yasası yalnızca körler içindir. Ben kör değilim.", "K5: 'The Fremen Law that the blind should be abandoned in the desert applies only to the blind. I am not blind.' (B75, kendi çevirimiz). M1'in cevabı.")
s("F06", F, "Bence kitabın en korkunç anı bu: gözlerini kaybeden adam, hapsini kaybetmiyor.", "Kurye 'ben' 2 (yargı, bedel anı).", "BEDEL; M yorum (işaretli)")

G = "Görünün sonu"
s("G01", G, "Doğum günü geliyor. Paul, Chani'nin yanında. Ne olacağını biliyor.", "K7, K15.")
s("G02", G, "Chani doğumda ölüyor. Görü böyle gitmişti.", "K7, K15: 'This was the way the vision went. Chani is dead.'", "bedel")
s("G02b", G, "Paul içinden ona sesleniyor: İnan bana, bu ölüm senin için daha çabuktu, daha merhametliydi. Başka yol yoktu.", "K16 (alt ajan; sayfa okunamadı): 'Chani, beloved, believe me that this death was quicker for you… and kinder.' + 'There was no other way.' Hapsin özü: Paul ölümler arasından seçiyor. Sayfa doğrulanamazsa çıkar.", "M (okumanın kanıtı)")
s("G03", G, "Sonra bir ağlama daha duyuluyor: iki bebek.", "K7 ('Two babies!').")
s("G04", G, "Kitap onun aklından şunu geçiriyor: Görü yalnızca bir kız göstermişti.", "K7 B75 s. 240–241: 'The vision had contained only a daughter.' M3'ün cevabı.")
s("G05", G, "Paul'ün göremediği tek şey, kendi oğluydu.", "Başlığın karşılığı. Oğul Leto, kız Ganima.", "TEPKİ öncesi; başlık")
s("G06", G, "Görü onu ilk kez yarı yolda bırakmıştı.", "K7 sonucu; 'artık gerçekten kör' ikinci turda doğrulanırsa eklenir.")

H = "Çöl"
s("H01", H, "Paul iki çocuğuna ad veriyor; oğluna kendi babasının adını.", "K7: 'Let my son be called Leto for my father… Let her be called Ghanima.'", tts=None)
s("H02", H, "Sonra Fremen yasasına uyuyor. Kör bir adam olarak, tek başına çöle yürüyor.", "K8 (özet; ikinci turda metin).", "TEPKİ")

I = "İki okur"
s("I01", I, "Herbert bu kitabı bitirdiğinde, Dune'u ilk yayımlayan derginin editörü John Campbell onu reddetti.", "H4 (Campbell, Analog editörü; Dune Analog'da tefrika edildi). Okuyucu sahnesi: mektup.")
s("I02", I, "Mektubunda Paul'ü, kendi iradesine karşı, acımasız ve yıkıcı bir kaderin elinde çaresiz bir piyon olarak görüyordu. Okurlar kahraman istiyordu, anti-kahraman değil.", "H4: Campbell, 12 Ağustos 1968: 'a helpless pawn manipulated against his will, by a cruel, destructive fate' ve 'they want heroes—not anti-heroes' (B. Herbert ve K. J. Anderson, The Road to Dune, 2005; T. O'Reilly, Frank Herbert, 1981, 9. bölüm (✔ başkan 'helpless pawn manipulated'); küçük sözcük farkıyla). Tırnaksız aktarım. 'Pawn of Fate' yalnız O'Reilly'de: kullanılmadı.")
s("I03", I, "Campbell bunu bir kusur saydı. Herbert ise asıl meselenin tam bu olduğunu düşünüyordu.", "H5 (McNelly 1969: 'destroyed one of his gods').")
s("I04", I, "On bir yıl sonra şöyle yazacaktı: Süper kahramanlar insanlık için bir felakettir; yaptıkları hatalar çoğumuzu felakete sürükler.", "H1 Omni, Temmuz 1980, s. 72 ve 74 (iki cümle birleşik aktarım: 'superheroes are disastrous for humankind' + 'The mistakes of superheroes involve too many of us in disaster'). 1969 → 1980.")
s("I05", I, "Aynı şeyi gören iki okur, iki ayrı hüküm.", "Merkezin tavsiyesi: hüküm açık.")

J = "Kapanış"
s("J01", J, "Paul çöle yürüdü. Bunu da önceden görmüş müydü? Kitap söylemiyor.", "Olay kapanır, hüküm açık (BAKIS ilke 4).", "M4 cevabı (olay)")
s("J02", J, "Bir okumaya göre o yürüyüş, görünün göstermediği ilk adımdı. Bir başkasına göre koridorun son metresi.", "İşaretli okuma (iki yön).", "M yorum")
s("J03", J, "Sonunu bildiğin bir yolu sen yürür müydün?", "İzleyiciye kendi hayatından soru.")
s("J04", J, "Yarattığı şeyin kendini aştığını gören bir adam daha var: Victor Frankenstein. Onun hikâyesi şimdi ekranda.", "Bitiş ekranı: Frankenstein (merkez). 'ekranda' son 20 sn içinde ölçülecek.")

out = {"voice": "Emrullah (voice_id seslendirmeden önce creative_list_voices ile)",
       "revizyon": "rev2 (3 Aralık 2026): kaynak ikinci turu işlendi (taş yakıcıyı önceden görüp gitmesi, Chani'nin ölümünü kabul, Campbell aktarımı); Fable okuması bekleniyor",
       "not": "İskelet Harmon. Alıntılar İngilizce özgünden kendi Türkçemiz. 'Cihad', 'kutsal savaş', Hitler adı yok (merkez, durdurucu).",
       "segments": S}
p = os.path.join(os.path.dirname(__file__), '..', 'senaryo.json')
json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
w = sum(len(re.sub(r'\[[^\]]*\]', '', x['alt']).split()) for x in S)
print(len(S), 'segment,', w, 'kelime, ~%.1f dk' % (w / 120))
