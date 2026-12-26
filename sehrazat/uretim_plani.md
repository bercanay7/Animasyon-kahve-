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
