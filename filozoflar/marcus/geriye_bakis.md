# Marcus Aurelius: geriye bakış (3 Aralık 2026; yayın 19 Aralık, ölçüm 21 ve 26 Aralık)

Kısa tutuldu: K4'te yazılan dört ders ve ölçümde neye bakılacağı. Ayrıntı `RAPOR.md`.

## Dersler
1. **ElevenLabs uzun bölümlerde kelime zamanı vermeyebiliyor.** 7 bölümün üçünde (s02, s04, s06; 70–95 sn) servis `words` döndürmedi; Seneca'da da s04–s05 böyleydi. Sessizlikten cümle hizalaması (`tools/hizala_cumle.py`) yetti; "şüpheli hız" uyarısı (0,055–0,095 sn/harf dışı) çekim seçiminde de işe yaradı (s06_b'de sıkışık okunan cümleyi yakaladı). Kelime zamanları ve mp3'ler, indirme adresleri ~2,7 saatte sona erdiği için çekim biter bitmez indirilmeli.
2. **WORDS ile `Wd()` aynı biçimde normalleştirilmeli.** `build_vo.py` düzeltme işaretini ("â") koruyordu, `film.js` sorguda atıyordu; "ordugâh" çapası bulunamayıp cümle başına düşüyordu. Marcus'ta WORDS işaretsiz yazılıyor. Yeni bölümde ilk iş: `planlar_kaynak.py` "kelime yok" uyarısı vermiyor mu?
3. **Kalabalık sahnesinde "eller" plan notu yetmedi.** Plan notunda "kalkık kollar selam okunmasın" yazmasına karşın P056'nın ilk hâlinde bütün kalabalık kürsüye avuç açık kol kaldırıyordu (toplu selam, hükümdara tapınma). Set sahibine somut beden tarifi verilince düzeldi: kollar iner, yalnız birkaç kişi göğüs hizasında, dirsek bükük, avuç kürsüye dönmez. Kalabalık + kürsü birleşimi her bölümde başkanın tam boy bakacağı kareler listesine girer.
4. **`ONLY=` ile parça render.** Fable'ın üç düzeltmesi (P014 eylem, ölüm döşeği örtüsü, yastık) yalnız üç parçayı (2, 3, 14) yeniden çizerek 6,7 dakikada teslime girdi; tam render 34 dakika. Parça sınırında süreklilik kareyle denetlendi.

## Fable son okumasından kalanlar (değiştirilmedi)
- 4:20–4:40 üç anlatı ve mangalın art arda dönüşü (gerekçeli ret; MA3 bunu sınıyor).
- 2:02–2:16'da 14 sn'de üç yabancı yer adı (Quadi, Granua, Carnuntum): sonraki bölümler için bir bölümde ikiden çok yeni ad yok.
- P013'te üç figürden Marcus'un seçilmemesi; P042'de sepetin telefonda neredeyse görünmemesi (bedel anı görüntüde hafif).
- Fable tıklama tahmini: kapak B 3/10 (kapakta insan yok), kapak A 7/10 ve 5/10.

## Ölçümde bakılacaklar (21 Aralık 48. saat, 26 Aralık 7. gün)
- MA1: 0:30 ≥ %62. Kanca bir olay (çadırda yazan adam) mı, fikir mi okundu?
- MA2: kapak B ≥ %55 izlenme süresi payı. Fable B'ye düşük tıklama verdi; B kaybederse "insansız kanıt nesnesi kapağı" dersi.
- MA3: "Okunmayan mektuplar" (3:40–5:00) eğrinin en düz bölgesi mi? 4:20–4:40'ta düşüş varsa ret yanlıştı: kaynak tartışması bedelden sonra tek cümleye iner.
- Ortak düşüş adayları 1:02–1:19 (P014 düzeltildi) ve 6:23–6:35 ("Peki ya defter?", Commodus'tan sonra hikâye bitmiş gibi): eğride görünüyor mu?
- Arama: "Marcus Aurelius kimdir" ve "Kendime Düşünceler" 7 günde aramadan kaç görüntüleme?

## K4'ten sonra: açılış yaması (4 Aralık)
Gılgamış'ın 48. saati kimlikten önce gelen kapalı alıntının kaybettirdiğini gösterince Marcus'un 0:05'teki "O boyaya boyanma"sı yayından önce "İmparator moruna boyanma" ile değiştirildi (278 kredi, kullanıcı onayı). Bölümler tek klip olduğu için Mary Stuart'ın cümle yaması aracı uymadı; yerleştirme elle yapıldı: düzey ve 24 bant tını komşu cümlelerle ölçüldü (özgün çekimin kendi cümleleri arasındaki farktan küçük), A03 öncesi nefes için bölüm kuyruğundan pay alındı, sonraki bölümler kaymadı. Görüntüde yalnız 0–48 sn yeniden render edildi ve eski teslimin 48 sn anahtar karesine eklendi (3,5 dk; tam render 34 dk). Ders: render parça önbelleği (`.parts/`) yayın gününe kadar silinmemeli; teslim kopyası anahtar karesinden birleştirmeye elverişli olduğu için kısa yamalar tam render istemiyor. Sınanacak: MA1 (0:30 ≥ %62) artık bu açılışı ölçüyor.
