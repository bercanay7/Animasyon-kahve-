# Şehrazat: üretim planı (Spoiler)

- **Metin kilitli (26 Aralık):** 61 cümle, 4.362 karakter. Kör okur ve bağımsız olgu denetimi işlendi.
- **v1 → v2, neden:** Şehrazat'ın kurtulduğu hiç söylenmiyordu (J01 eklendi). Kardeşin odada ne işi olduğu belirsizdi (D06). "Kral onları ayrı tutuyordu" kilitli sanılıyordu (D02). "Ben de sana bir kral anlattım" kimin konuştuğunu karıştırıyordu, yerine "Şimdi sıra sende" (I07). "Kral sendin" suçlama gibi duruyordu; önüne "Sen dinledikçe Şehrazat yaşadı" geldi (I09). Masalın bittiği an artık tehlike (G06), balıkçı ondan sonra geliyor.
- **Üslup:** delikli fenerin duvara düşürdüğü ışık resimleri. İlk deneme yalnız nokta ve kesik çizgiydi, neon tabela gibi okundu; oyulmuş dolu ışığa geçildi. Noktalar masalın toplandığı ve dağıldığı anlarda.
- **Sesler:** anlatıcı Emrullah. Şehrazat: Ladin (gerilimi yavaş kuran masalcı; 229 Hz, dar aralık). Kız kardeşi: Ezgi (Mitoloji filminde kullanılmıştı). Seçim örnek kaydın ölçümü ve tanıtımıyla yapıldı, bağımsız kulak dinleyemedi.

## Görüntü kararları (26 Aralık; senaryodaki RESİM satırından ayrılan yerler ve nedeni)
- **Kadraj:** Şehrazat'ın yüzü üst yarıda, çünkü kralın elleri her odada alt köşelerde ve yüzünü kapatmamalı.
- **Açık el:** Şehrazat gösterirken parmakla işaret etmez, eli eğik ve açık durur; dik kol ve tek parmak küçük boyda yanlış okunuyordu.
- **D06, iki kız kardeş:** yüzleri birbirine değmeden ayrı durur, aralarındaki boşluk fener biçimini alır.
- **E05, cinin kılıcı:** önce alçak çapraz, sonra baş üstü; dik duran kılıç ve kabza haç gibi okunuyordu.
- **F, avlu:** kemer dizisi yerine hurma, kapı kanatları yarım kemer; yuvarlak tepeli kanat mezar taşına benziyordu.
- **G, ihtiyarlar:** her masal bitince o ihtiyarın sakalı uzayıp cinin bileğine dolanır; "canın üçte biri" böylece sayı yazmadan sayılır.
- **H01, iç içe masallar:** adamın ağzından kuş, kuşun gagasından gemi çıkar; kamera durur, resimler büyüyerek birbirinin yerini alır.
- **J02, şenlik:** ışık dizileri seyrek ve sıcak renkte; sık ve yeşil-kırmızı olunca yılbaşı ağacına benziyordu.
- **J04–K:** delikleri dolan fener odada kalır, K'de Şehrazat'ın yanında yanar, sabah söner. Son planda kız kardeş de yanındadır.
- **K02–K04:** balıkçı masalı boyunca Şehrazat kareden çekilir, yalnız eli görünür; masal duvarı kaplasın ve son planda ona dönmek bir şey ifade etsin.
- C03 göz kırpma: hızlanan kısımda kapak artık tam kapanmıyor (ilk dördü tam, sonrası yarım ve daha az). Tam kare saniyede dört–beş kez yanıp sönüyordu; ışığa duyarlı izleyici için sınır saniyede üç.
- Kamera anahtarları saate göre yer değiştirirse artık sıçramıyor (`sahne.py` anahtar sırası en az 0,3 sn aralıkla korunur); gerçek ses gelince de geçerli.
- **D, vezir:** eriyerek değişen dört vezir yerine tek figür: yorgun gelir, döner, yalvarırken küçülür, kızınca büyür, kapı olur. Erimelerde aynı kişi karede iki kez görünüyordu.
- **F → G:** sola kayma yerine göz kırpma; vezir, tüccar ve Şehrazat üst üste biniyordu.
- **G04, kılıç → dal:** kabzadan uca silinerek döner; iki resim üst üste binmez.
- **Kavrayan eller:** parmaklar bitişik ve kıvrık; ayrık hâli ayak parmağı gibi okunuyordu.
- **K03, küpteki cin:** kılıcı yok, iki eli de pençe. K01'de fener kralın elinin arkasında kalmasın diye duvara çekildi.

## Müzik (26 Aralık)
- Şehrazat'ın ezgisi (Uşşak) hep karar sesinden bir önce kesilir; karar sesi filmde bir kez, J05'te son delik açılırken duyulur.
- Sönen pencerelerin çınlaması ile masalları çizen beneklerin çınlaması aynı seslerdir.
- Gece cırcır böceği, sabah kuş sesi. I07'de gerçek sessizlik.

## Her şey birbirine dönüşür (26 Aralık, kullanıcının önerisi)
- **Karar:** sahneler kesilmez ve erimez, bir sonrakine dönüşür. Neden: bütün masallar aynı ışıkla çiziliyor; kesme bu fikri bozuyordu. Motor `film/donus.py` (iki resmin dış çizgisi birbirine akar, içleri o çizgiyle bükülür).
- **A:** atılan çekirdek ikiye bölünüp cinin gözleri olur, gövde gözlerden dışarı doğar. Hurma dalı kopup kılıç olur. Sabah olunca kılıç duvardan kopar, Şehrazat'ın önünden süzülüp kralın dizine iner. Kapanan gözün son ışık çizgisi dağılıp adı yazar.
- **B:** ad → lamba → küpler → halı; halı duvardan inip odanın halısı olur. Şehrazat'ın dış çizgisi kralın penceresine açılır, duvardaki benekler şehrin ışıklarına konar.
- **C:** göz kırpmalar kalktı (bozuk video gibi duruyordu). Pencereler göz gibi kapanır, çıkan kıvılcım bakışı öteki pencereye taşır. Dört pencerede dört ayrı kız var (saçını tarayan, okuyan, mum üfleyen, yıldızlara bakan); J03'te geri dönecekler. Sönen bin ışık gökte satır olur, "yok" sözünde silinir. Aldatma yalnız perdede iki gölgedir: kral kimseyi görmez.
- **C01:** "halkının sevdiği biriydi" sözünde halk fenerleriyle pencerenin altına toplanır; beş saniyelik durağan şehir kalkmış oldu.
- **C → D:** son ışıklı pencere odanın duvarına aynı boyda oturur ve vezire dönüşür.
- **Kılıcın balçağı** yuvarlak tabla (eskisi hilale benziyordu); eşikteki eller başparmak görünsün diye yükseltildi.
- **Sırada:** aynı dilin D–K'ye taşınması.

## Dış göz: eski merkezin notları (26 Aralık; önceki sürüme bakmış, karede doğrulananlar)
- **Yapıldı, renkler:** vezir (kırmızı kaftan, ak sakal, kırmızı tepeli başlık) küçük boyda Noel Baba okunuyordu. Artık mor kaftan, yeşil tepeli başlık, kır sakal; tüccarın başlığı mavi, üçüncü ihtiyarınki de.
- **Yapılacak:** 87–96 boş duvarda tek figür (doğru, D01 baştan kurulacak). Şehrazat aynı kadrajda uzun duruyor; gece gece yeri, eli ve yüzüne vuran ışık değişsin. Duvardaki insanlar odanın zenginliğine çıkmalı (nokta göz, düz yüz).
- **Geçiş fikirleri, denenecek:** F → G kefen bezi açılıp tüccarın yolu olur; G07 → H balığın pulları pencerenin kafesi olur.
- **Alınmadı:** C → D'de pencere kemerinin kapı olması. Pilotta son pencere vezirin kendisine dönüşüyor, daha doğrudan.
- **Kavrayan yumruklar:** pilotta eller öne gelince okunuyor (42–48); alttan yarım göründükleri yerlerde hâlâ zayıf, D–K'de aynı yükseklik kullanılacak.

## Dönüşüm zinciri, D–K (26 Aralık; kullanıcı pilotu beğendi: "böyle devam edebiliriz")
Kural: hiçbir sahne kesilmez, erimez; kesen tek şey sabahtır. Her halka anlatılan sözü resmeder.
- **D01** vezir elinde el ele tutuşmuş ışıktan kızlar zinciri çeker (kız bulmak), "öldürtmek" sözünde zincir uçtan söner, eli boş kalır; yürüdüğü çizgi kalkıp evi olur.
- **D01 → D02** evin iki yanık penceresi iki kız olur (pencere = kız, C'deki dil). Evin çizgisi yalnız büyüğün çevresinde çember olur.
- **D03 → D04** çember çözülüp üstünde yürüdüğü yol olur. Vezir diz çöker, büyür, kaftanı kapı kanadı olur; kız içinden geçerken kapı büyür, içerisi kitaplıktır.
- **D05 → D06** saçındaki benekler profil olur; aradaki boşluk fener. **D → E** profiller beneğe dağılır, benekler odanın tavanına konar.
- **E05** önce elin gölgesi, o gölge cin olur. **E → F** kınına giren çeliğin son parlak yarığı dikleşir, kapı aralığı olur.
- **F → G** kefen bezi açılır, kareyi kaplar, masalın vurduğu duvar olur. G02 → G03 ayakta tüccar oturan tüccara dönüşür.
- **G03** ihtiyarların sözü ağızlarından renkli şerit olur, hayvanlar üstünde yürür. **G04** kılıç dala döner, dal hurma ağacına geri takılır (A'daki dönüşün tersi).
- **G05** cinin iki kolu yere uzanıp bizim ellerimiz olur; kınımız yaprak açar. **G06** çelik çıkınca yapraklar kurur, düşer. **G09** kılıç halıya konur.
- **G → H** duvardaki güneş kafesi masalcı adamın yüzü olur; ağız → kuş → gemi → ay. **H02** gün ve gece odayı süpürür; kılıç tepsiye, tepsi mindere döner. **H03** kral minderi kadının yerine koyar. **H03 → H04** duvarda yanan ilk benekler geri dönen ışıklar olur.
- **H → I** vezirin penceresi açık kitap olur; kitap kutu olur; son yaprak iç içe odanın duvarına oturur, oda söz söz çizilir.
- **I08** önce karanlıkta yalnız eller; sonra filmin sahneleri birbirinin içinden açılır. **I10** çeliğin ışığı uzayıp telefonun ekranı olur.
- **J01 → J02** halının baklavaları şehre uçup sofra olur. **J03** C'deki dört kız soluk ışıkla pencerelerinde. **J04** karanlık pencereler fenerin delikleri (vardı). **J → K** son deliğin içinden Şehrazat'ın yüzü.
- **K02** ağ küp olur, duman cin olur. **K05** sabah.
