# Seri yönetimi: merkez sohbet ve video sohbetleri (3 Aralık 2026, kullanıcının kararı)

## Roller
- **Merkez sohbet** ("YouTube thumbnail formats guide", `session_01DiDBPAieHZdKCUUrYWtjgz`): serinin sahibi ve genel yönetmeni (kullanıcının kararı, 3 Aralık: "a'dan z'ye her şey sensin"). Seri planı, bütün yaratıcı kararlar, bölümler arası tutarlılık, kapılardaki gözden geçirme, ortak dosyalar, `main`'e birleştirme.
- **Kullanıcı:** kanalın sahibi; görüşünü öneri olarak verir, son söz merkezde. Kullanıcıda kalan iki şey: **kredi onayı** (`CLAUDE.md`, esnemez) ve YouTube Studio'ya **yükleme**.
- **Okuma:** bölümün okumasını video sohbeti önerir; kullanıcı isterse kendi cümlesiyle düzeltir. Kullanıcıyı beklemek için iş durmaz.
- Kullanıcı okumasını başka bir yerde (ör. başka bir yapay zekâyla) düşünüp getirebilir (Seneca, 3 Aralık). Okuma onundur ve öyle işlenir; içindeki her olgu iddiası yine kaynakta sınanır.
- **Okuma sesi (3 Aralık):** video sohbeti kullanıcıya sormadan önce `kanal/OKUMA_SESI.md` ile onun gözünden bir okuma tahmini yazar ve seçenek olarak sunar. Cevap gelince tahmin ile cevap arasındaki farkı (dış kaynaktan geldiyse o da) merkeze bildirir. Günlüğü merkez yazar.
- **Video sohbeti** (her bölüme bir tane): o videonun yönetmeni. `CLAUDE.md` iş akışını baştan sona yürütür; ayrıntıyı kullanıcıyla orada konuşur.

## Kanalın hafızası (video sohbeti başta okur)
Sohbetler birbirini hatırlamaz; kanalın hafızası depodadır. Yazılmayan ders kaybolur.
- `CLAUDE.md` (her oturuma kendiliğinden yüklenir): birden çok videoda doğrulanmış kurallar.
- `analiz/2026-11-22-genel-karsilastirma.md` ve `kanal/OLCUTLER_GECMIS.md`: yayın verisi, kanal medyanları.
- `kanal/DERSLER.md`: video video dersler (Prometheus'tan Lale'ye).
- Kullanılan motorun ve en yakın videoların `geriye_bakis.md`'si: vazo için `prometheus/`, `narkissos/`, `shorts-sart/`; `film.js` için `lale-cilginligi/`; en yeni hat ve Fable için `stanford/`, `cernobil/`, `frankenstein/`, `gilgamis/`.
- Son ölçümler: `analiz/tahminler.md` ve `analiz/` altındaki en yeni 48. saat ve 7. gün notları.
- Bölümün dersleri iş bitince `filozoflar/<bölüm>/geriye_bakis.md`'ye yazılır; merkez kanal geneline taşınacak olanı `kanal/DERSLER.md`'ye işler ve sonraki bölümün brifine ekler.

## Video sohbetinin sınırları
- Kendi dalında çalışır (`filozof-<bölüm>`), `main`'e kendisi birleştirmez.
- Yalnız kendi klasörüne yazar: `filozoflar/<bölüm>/`. Motor ve `film.js` gerekiyorsa klasörün içine kopyalanır (her videoda olduğu gibi).
- **Ortak dosyalara dokunmaz:** `CLAUDE.md`, `kanal/*`, `analiz/*` (tahminler dahil), `araclar/*`, başka videoların klasörleri. Bunlara girecek her şey (ders, tahmin, araç düzeltmesi, pano satırı) `filozoflar/<bölüm>/RAPOR.md`'ye yazılır; merkez işler.
  - Tempo tahminleri `filozoflar/<bölüm>/tahminler.md`'ye yazılır; merkez birleştirmede `analiz/tahminler.md`'ye taşır.
- Kredi harcayan her üretim için onay kullanıcıdan o sohbette, çağrıdan hemen önce alınır (`CLAUDE.md` kuralı aynen).

## Kapılar (video sohbeti her kapıda durur, rapor verir)
Her kapıda: `RAPOR.md`'ye o kapının bölümü yazılır, commit ve push edilir, sonra merkeze kısa bir mesaj gönderilir:
`send_message(session_id="session_01DiDBPAieHZdKCUUrYWtjgz", message="<bölüm> K<n> hazır: <iki cümle özet>, dal <dal>, RAPOR.md")`.
Merkez dalı okur, notunu mesajla geri yollar. Kullanıcı "devam" derse merkezi beklemeden de geçilebilir; not sonradan işlenir.

**Kapıda ne durdurur (kullanıcının kararı, 3 Aralık; `CLAUDE.md` katmanlar):** merkezin notları iki türlüdür.
- **Durdurucu:** yalnız esnemez maddeler. Bunlar hukuk ve hassasiyettir: telif ihtarı, 5816, bayrak, doğru bilgi, simge taraması. Kredi onayı ve git düzeni de bu türdendir. Bunlar düzeltilmeden kapı geçilmez. Örnekler: Aristoteles K2'de Athenaios düzeltmesi, K3'te kapaktaki siyah kol.
- **Tavsiye:** geri kalan her şey. Senaryo, görüntü, kapak ve tempo notları, seri tutarlılığı ve tekrar uyarıları bu türdendir. Video sohbeti tartar. Daha iyi bir iş başka yol gerektiriyorsa uymayabilir; o zaman `uretim_plani.md`'ye tek satır neden yazar. Tavsiye kapıyı bekletmez. "Kural yüzünden daha iyisini yapamadık" kabul edilmez.
- Merkez her notunun başına hangi türden olduğunu yazar.

| Kapı | Ne zaman | Raporda ne var |
|---|---|---|
| **K1 Paketleme** | senaryodan önce | kullanıcının okuması, talep ve doygunluk, 10 başlık + seçilen, iki kapak taslağı (durdurma üçlüsü, menüdeki biçimin adı), iskelet, duygu eğrisi, paylaşım cümlesi, bedel ve tepki cümleleri |
| **K2 Senaryo** | seslendirmeden önce (kredi harcanmadan) | senaryo, tempo kontrolü, kaynak denetimi (`kaynak/DOGRULAMA.md`), hassasiyet notları, 3 tahmin, kredi hesabı |
| **K3 Üslup** | animasyonun gövdesinden önce | üslup kapısı: manzara + orta plan figür + yakın plan + 15 sn hareket; seri kimliğiyle uyum |
| **K4 Teslim** | yayından önce | kurgu özeti, teslim dosyası ölçümleri (render becerisi QA 6–7), kapak test seti + rakip akış, `yayin.md`, dersler |

K4'ten sonra merkez dalı `main`'e alır, panoyu, tahminleri ve dersleri işler.

## Fable (her bölümde iki okuma; merkezin kararı, 3 Aralık)
Fable Dorian, Mary Stuart ve Lale'de engelleyici bulgu yakaladı; seri boyunca iki sabit yerde çalışır, başka yerde çalışmaz:
- **K2'den önce, senaryo okuması:** seslendirmeden ve kredi harcanmadan önce. Puansız bulgu listesi: soyut cümle, kancadan kopukluk, kaynak ve doğruluk şüphesi, hassasiyet (dram ölçüsü dahil), kapak vaadinin karşılanıp karşılanmadığı.
  - **Soru haritası (5 Aralık, merkez; AttentionGrow yazısından uyarlama):** Fable önce yalnız başlığı ve iki kapağı okur, senaryoyu görmeden "bunu tıklayan ne öğrenmek ister?" diye 3–6 soru yazar. Sonra senaryoda her sorunun cevap cümlesini ve saniyesini bulur. Rapora üç şey girer: cevapsız soru; ilk 60 sn'de hiçbir soruya dokunmayan uzun aralık; filmin yüzde kaçının bu sorulara hizmet ettiği (soru dışı bölümler kesilmez, gerekçesi yazılır: bağlam, okuyucu sahnesi). Neden: kapak vaadinin geç karşılandığı videolarda kayıp başta (Dorian 0:44, Lale 5:53).
  - **Tutan hikâye soruları (7 Aralık; `analiz/2026-12-07-tutan-hikaye-anatomisi.md`, dış çalışma, tavsiye adayı):** kanca ilk iki cümlede bir çelişki kurup "bu nasıl olur?" sorusunu doğuruyor mu (kural + istisna)? Kıvrımdan sonra paylaşılacak bir "X değildi, Y idi" cümlesi var mı? Kapanış kancadaki imgeye ya da kelimeye dönüyor mu, ders kavram adıyla değil hikâyenin nesnesiyle mi söyleniyor?
  - Cümle denetimine bir soru eklenir: **yeni bilgi cümlenin sonunda mı?** Önce bilineni, sonra şaşırtanı söyle ("Kanal on bin izlenir. Bu video yirmi beş katını aldı."). Türkçede yüklem zaten sonda; ihlal genelde ad öbeğinin başa yığılmasıyla olur.
- **K4'ten önce, izleyici okuması:** render'dan sonra üç izleyici kişiliği zamanlı izleme günlüğü yazar (düzen: `lale-cilginligi/fable_son_okuma/`). Tek kişinin düşüşü zevktir, üçünün ortak düşüşü bulgudur.
- Nasıl: video sohbeti `Agent` aracını `model: "fable"` ile açar; okuma `filozoflar/<bölüm>/fable/` altına yazılır. Fable'ın her bulgusu iddiadır: video sohbeti karede ve kaynakta doğrular, kabul ya da gerekçeli ret olarak `RAPOR.md`'ye yazar.

## Seri tutarlılığı (merkezin her kapıda baktığı)
- Serinin sorusu: "Düşüncen sana neye mal olur?" Bölüm bedel anının içinden anlatılır.
- Kapak sistemi ve seri boyunca aynı yerleşim; iki bölüm üst üste aynı kapak biçimini ya da başlık kalıbını kullanmaz.
- Bitiş ekranı sıradaki filozofa; Aristoteles bölümü Sokrates'e döner.
- Bir bölümde öğrenilen ders (teknik ya da anlatım) sonraki bölümün brifine merkez tarafından eklenir.
