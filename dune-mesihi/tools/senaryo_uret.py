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
    t = t.replace("1969", "bin dokuz yüz altmış dokuz").replace("1980'de", "bin dokuz yüz seksende")
    for k in sorted(OKU, key=len, reverse=True):
        t = re.sub(r'(?<![\wÇĞİÖŞÜçğıöşü])' + re.escape(k) + r'(?![\wÇĞİÖŞÜçğıöşü])', OKU[k], t)
    return t
S = []
def s(id, bolum, alt, kaynak, isaret=None, tts=None):
    d = {"id": id, "bolum": bolum, "tts": "[calmly] " + (tts or oku(alt)), "alt": alt, "kaynak": kaynak}
    if isaret: d["isaret"] = isaret
    S.append(d)

K = "Kanca"
s("A01", K, "Bu adam kör. Ama hâlâ görüyor: kendi adına ölecek insanları.", "K4–K5. Kapak B'nin vaadi ilk cümlede; kısaltıldı ki A02 ilk 5 sn'ye girsin (Fable 13).", "T merak M1")
s("A02", K, "Her şeyi önceden gördü, yine de kaçamadı. Bir tek şeyi görmedi.", "K3, K7. Kapak A ve başlığın vaadi.", "T merak M2, M3")
s("A03", K, "Frank Herbert'in 1969 romanı Dune Mesihi; kitabın sonu bu videoda anlatılıyor.", "K11. Kimlik + sürpriz uyarısı tek cümle, 'ben'siz; soru öncesine alındı ki soru doğrudan hikâyeye bağlansın (Fable 11). Film bilgisi ekrandaki küçük notta ve açıklamada.")
s("A04", K, "Ben bu hikâyede geleceği bilen bir adama bakıyorum, ve bir soruya: Sonunu bildiğin bir yolu yürürsen, o yolu sen mi seçmiş olursun?", "Kurye 'ben' 1. Kullanıcının okuması.", "T merak M4")

B = "İmparator"
s("B01", B, "Paul Atreides yıllar önce çölde bir kaçaktı. Fremen denen çöl halkı onu saklamış, onunla birlikte savaşmıştı.", "Dune (1965). K12: sayı yok.", "A yeni ad: Fremen")
s("B02", B, "Şimdi bilinen evrenin imparatoru; Fremenler için de bir mesih. Çöl gezegeninde, taştan bir sarayda yaşıyor.", "Kitabın genel durumu.")
s("B03", B, "Yanında iki kişi var. Biri Chani: çölde tanıyıp sevdiği Fremen kadın. Öteki Stilgar: onu ilk günden koruyan çöl reisi, şimdi sarayın en yakın adamı.", "Kişiler (Fable 12: Stilgar'ın bugünkü yeri ekildi).", "A yeni ad: Chani, Stilgar")
s("B04", B, "Bir de imparatoriçesi var: yenilen eski imparatorun kızı. Paul onunla yalnızca bir antlaşma için evlendi; çocukları yok.", "Irulan (adsız): Dune'un sonu (Shaddam IV'ün kızı, siyasi evlilik). Fable 12'nin 'vâris istiyor' önerisi birincil satırla doğrulanamadı: yerine olgu (evlilik antlaşma, çocuk yok).")

C = "Hesap"
s("C01", C, "Paul'ün adına bir kutsal savaş yürüyor. Onun adını taşıyan Fremen orduları gezegenden gezegene ilerliyor.", "Arka plan. 'Kutsal savaş' kullanıcının kararıyla, kitabın dünyasında (merkez, 3 Aralık).")
s("C02", C, "Bir gün Paul, Stilgar'a eski tarih kayıtlarını okutuyor. Eski bir fatihin adını anıyor. Stilgar soruyor: O da imparatorluk askerlerinden miydi, efendim?", "K2 (✔ başkan sırası; Fable 3): Cengiz Han için 'Was he of the Sardaukar, m'Lord?' Ad yok.")
s("C03", C, "Paul ona milyonlarla ölçülen ölüleri sayıyor. Stilgar: Pek etkileyici sayılar değil, efendim.", "K2: 'Not very impressive statistics, m'Lord.' (✔ başkan, B87). İkinci ad (Hitler) ve 'altı milyon' söylenmez (merkez, durdurucu).")
s("C04", C, "Sonra Paul kendi hesabını yapıyor: En temkinli tahminle altmış bir milyar insan öldürdüm.", "K1 B87 s. 135–136 'at a conservative estimate, I've killed sixty-one billion'. Sayı ayrı cümle (Fable 7).", "bedelin sayısı")
s("C05", C, "Doksan gezegende canlı bırakmadım. Beş yüz gezegenin direncini kırdım. Kırk inancın mensuplarını yok ettim.", "K1: 'sterilized ninety planets, completely demoralized five hundred others', 'wiped out the followers of forty religions' (sterilized → canlı bırakmadım; 'bütün' çıktı: Fable 7, 15). Görüntüde gerçek din simgesi yok.")
s("C06", C, "Bir zamanlar çölde Paul'le yan yana yürüyen adam bu sayıları dinliyor ve ona yine efendim diyor.", "K9 ('superstitious awe'). Olaydan sonra tek çıkarım; 'yalnızca' yok (Fable 12).")

D = "Koridor"
s("D01", D, "Peki neden durdurmuyor? Paul geleceği görüyor; tek bir geleceği değil, önündeki bütün yolları. Kitap buna görü diyor.", "Kehanet. 'görü' kelimesi kurulur (Fable 12).", "T merak M2 tekrar")
s("D02", D, "Bir gün her şeyi bırakıp kaçmayı düşünüyor. Sonra kendine bunun faydasız olduğunu söylüyor: Kitabın deyişiyle cihad, onun hayaletinin peşinden gelecekti.", "K3 B87 s. 45–46 'It was a useless thought, and he knew it. The Jihad would follow his ghost.' Paul'ün düşüncesi olarak işaretli (Fable 8).")
s("D03", D, "Ona göre adı ondan büyümüştü. Ölse de kaybolsa da, savaş onun adıyla yürüyecekti.", "K3 'His name would remain behind…' (aktarım; 'ona göre' Fable 8).")
s("D04", D, "Benim gözümde bu bir dar geçit: gördüğü bütün yollar sonunda aynı yere çıkıyor, ve Paul o geçidin içinde yürüyor.", "Kuryenin imgesi, işaretli (Fable 8; kitapta karşılığı yok). Görüntü kuralı 'dar koridor'. 'ben' sayımına girmez (yorum işareti), ama kısa.", "M imge (işaretli)")

E = "Çocuk"
s("E01", E, "Bir gün Chani soruyor: Çöle, kendi halkımızın arasına dönecek miyiz? Paul evet diyor, ve içinden geçiriyor: Bedelini ödemeliyim.", "K15 (✔ başkan 'Will we go back to the Sietch?' Chani pressed. 'Yes,' he whispered; 'I must pay the price' Fable dört baskı). Kitabın sırası: hamilelikten önce (Fable 2).", "TEPKİ 1 (kabul)")
s("E02", E, "Yıllardır imparatoriçe, Chani'nin yemeğine gizlice bir ilaç katıyor: Chani'nin çocuğu olmasın diye.", "K6 B75 s. 17–18, B87 s. 193.")
s("E03", E, "Sonunda Chani hamile kalıyor. Paul'ün görüsü doğacak çocuğu da gösteriyor: bir kız.", "K6; K7 ('contained only a daughter'). M3 ekilir.", "T merak M3")
s("E04", E, "Ve Chani'nin doğumda öleceğini.", "K15: 'This was the way the vision went. Chani is dead.' (ölüm görüde vardı).", "bedel ekilir")

F = "Taş yakıcı"
s("F01", F, "Bir gece Paul eski bir askerinin evine çağrılıyor. Görüsünde o evi görmüş, orada ne olacağını biliyor. Yine de gidiyor.", "K14 B87 'Otheym's house, Fate's house' (✔ başkan). Otheym adsız (Fable 12).")
s("F02", F, "Patlama oluyor. Paul'ün içinden şu geçiyor: Olması gerektiği gibi oldu. Biri bağırıyor: Taş yakıcı!", "K14 'It went the way it must. Stone burner! someone screamed.' (✔ başkan).")
s("F03", F, "Taş yakıcı, patladığı yerdekilerin gözlerini yakan bir silah. Paul kör oluyor; yanındaki askerler de.", "K4.", "bedel")
s("F04", F, "Fremen yasası açık: Kör bir adam çöle bırakılır.", "K5 'a blind man should be abandoned in the desert' (✔ başkan).", "bedel")
s("F05", F, "Ama Paul gözsüz yürüyor, odadakileri tanıyor, bir sonraki adımı biliyor. Görü sürüyor. Ve şöyle diyor: Körlerin çöle bırakılması yasası yalnızca körler içindir. Ben kör değilim.", "K5b 'Muad'dib's blind-sight' (B87); 'applies only to the blind. I am not blind.' (✔ başkan, Fable). M1'in cevabı olay (Fable 14). Yapay göz cümlesi çıktı: birincil satır yok (Fable).")
s("F06", F, "Bence kitabın en korkunç anı bu: gözlerini kaybeden adam, hapsini kaybetmiyor.", "Kurye 'ben' 2 (yargı, bedel anı).", "BEDEL; M yorum (işaretli)")

G = "Görünün sonu"
s("G01", G, "Doğum vakti geliyor. Paul dışarıda bekliyor. Ne olacağını biliyor.", "K7, K15. Paul doğum odasında değil (Fable 1).")
s("G02", G, "Bir asker geliyor: Doğum, efendim. Paul ondan önce söylüyor: Öldü. Sesini duydum.", "Fable 1 (✔ başkan 'It was the birth, m'Lord, Tandis husked'); Paul 'Is dead… I heard her call' (Fable, beş baskı).", "bedel")
s("G03", G, "İçeri giriyor. İki bebek var. Kitap onun aklından şunu geçiriyor: Görü yalnızca bir kız göstermişti.", "K7 B75 s. 240–241 'Two babies! The vision had contained but one' / 'only a daughter' (✔ başkan). M3'ün cevabı.")
s("G04", G, "Paul'ün göremediği tek şey, kendi oğluydu.", "Başlığın karşılığı (Leto). Fable 10 yan notu: 'tek şey' başlık için kalır.", "başlık")
s("G05", G, "Görü onu en gerekli yerde yarı yolda bırakmıştı.", "'ilk kez' çıktı (Fable 10).")
s("G06", G, "Ve kendine şunu söylüyor: Başka yol yoktu. Bu ölüm Chani için daha çabuktu, daha merhametliydi; düşmanları çocuklarını rehin alacak, onu bir kafeste sergileyecekti.", "K16 (✔ başkan 'held our children hostage, displayed you in a cage'; Fable beş baskı: önce 'There was no other way', sonra 'quicker… and kinder'). Paul'ün kendi gerekçesi olarak (Fable 8).", "M (okumanın kanıtı)")

H = "Çöl"
s("H01", H, "Paul iki çocuğuna ad veriyor; oğluna kendi babasının adını.", "K7 'Let my son be called Leto for my father'.")
s("H02", H, "Sonra Fremen yasasına uyuyor: körler çöle gider. Paul tek başına çöle yürüyor.", "K8 (özet: yürüyüş; 'kör değilim' ile çelişmesin diye 'kör bir adam olarak' çıktı: Fable 10).", "TEPKİ")
s("H03", H, "Onu çölün kenarına kadar götüren asker dönüyor ve Paul'ün arkasından seslendiği sözü aktarıyor: Artık özgürüm.", "K8: 'When he left me, he called back. Now I am free were his words' (✔ başkan, Tandis aktarıyor; Fable 9).", "TEPKİ (söz)")

I = "İki okur"
s("I01", I, "Herbert bu kitabı yazdığında, Dune'u ilk yayımlayan derginin editörü John Campbell onu reddetti.", "H4b. Okuyucu sahnesi: mektup.")
s("I02", I, "Mektubunda Paul'ü, kendi iradesine karşı, acımasız ve yıkıcı bir kaderin elinde çaresiz bir piyon olarak görüyordu. Okurlar kahraman istiyordu, anti-kahraman değil.", "H4b: Campbell, 12 Ağustos 1968 (The Road to Dune, 2005; O'Reilly, Frank Herbert, 1981). Tırnaksız aktarım.")
s("I03", I, "Herbert ise yıllar sonra, 1980'de, bu kitabın ilk kitabın temasını bilerek tersine çevirdiğini yazdı: Süper kahramanlar insanlık için bir felakettir; yaptıkları hatalar pek çoğumuzu felakete sürükler.", "H2 'Dune Messiah performs a classic inversion of the theme' + H1 (Omni, Temmuz 1980, s. 72 ve 74; iki cümle birleşik aktarım). Fable 4–5: 'on bir yıl' ve kaynaksız düşünce çıktı. I05 çıktı (Fable 14).")

J = "Kapanış"
s("J01", J, "Paul çöle yürüdü ve özgür olduğunu söyledi. Bu adımı da önceden görmüş müydü? Kitap bunu söylemiyor.", "Olay kapanır, hüküm açık (Fable 9: 'kitap söylemiyor' yalnız görü için).", "M4 cevabı (olay)")
s("J02", J, "Bir okumaya göre o yürüyüş, görünün göstermediği ilk adımdı. Bir başkasına göre koridorun son metresi.", "İşaretli okuma (iki yön).", "M yorum")
s("J03", J, "Sonunu bildiğin bir yolu yürürsen, onu sen mi seçmiş olursun?", "A04'ün sorusu aynı sözcüklerle (Fable 14: son başa döner).")
s("J04", J, "Yarattığı şey kendinden büyüyen bir adam daha var: Victor Frankenstein. Onun hikâyesi şimdi ekranda.", "Bitiş ekranı Frankenstein (merkez); D03 'adı ondan büyümüştü' ile bağ (Fable 14). 'ekranda' son 20 sn içinde ölçülecek.")

out = {"voice": "Emrullah (voice_id seslendirmeden önce creative_list_voices ile)",
       "revizyon": "rev4 (3 Aralık 2026): kullanıcının kararıyla mesih/kutsal savaş/cihad kitabın sözü olarak; rev3: Fable senaryo okuması (fable/senaryo_okumasi.md, 5 engelleyici) işlendi; rev2 kaynak ikinci turu",
       "not": "İskelet Harmon. Alıntılar İngilizce özgünden kendi Türkçemiz. 'Mesih', 'kutsal savaş' ve 'cihad' (bir kez, D02, kitabın sözü olarak) kullanıcının kararıyla; Hitler adı yok; ölü sayısıyla 'cihad' aynı cümlede yok.",
       "segments": S}
p = os.path.join(os.path.dirname(__file__), '..', 'senaryo.json')
json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
w = sum(len(re.sub(r'\[[^\]]*\]', '', x['alt']).split()) for x in S)
print(len(S), 'segment,', w, 'kelime, ~%.1f dk' % (w / 120))
