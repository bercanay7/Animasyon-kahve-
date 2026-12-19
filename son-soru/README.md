# Evrenin Sonu Geri Alınabilir mi? | Asimov’un Son Sorusu

Zaman Kuryesi • Sesli sürümün düzenlenebilir üretim kaynakları.

![KİM GÖRECEK?](Son-Soru-Kapak.jpg)

## Yeniden üretim

Linux, Python 3.12, FFmpeg (libx264, AAC), ffprobe ve Liberation Sans Bold. Python bağımlılıkları requirements.txt içindedir. Yazı tipi yolu optics.py içinde. Kaynakları boş bir çalışma dizininde kullanın; kod aynı adlı çıktıları yeniden yazar.

    python kapak.py
    python covers.py
    python build.py subs picture

Bu komutlar üç kapağı, karşılaştırmayı, bölüm zamanlarını, SRT’yi ve sessiz görüntü dosyalarını üretir. Filmde Türkçe metin görüntüye işlidir; SRT ayrıca kullanılabilir.

Sesli sürüm için kullanım hakkınız olan özgün 214,125688 saniyelik mono anlatım kaydını yerel olarak voice.mp3 adıyla ekleyin. Ses kaydı ve video renderları bu dala konmadı.

    python build.py sound finish
    python qa.py

Kayıt değişirse orijinal okumaya özel build.py içindeki consonant() adımını devre dışı bırakın; timing.json ve qa.py zamanlarını yeni okumaya göre güncelleyin. Nihai filmde 134,305 saniyedeki 57 ms ünsüz, aynı kaydın 174,225 saniyesinden alınıp yumuşak geçişle onarıldı.

## Dosyalar

- score.txt: özgün okuma metni, sahneler ve animatik zamanları.
- timing.json: nihai sesin 62 konuşma aralığı ve sahne başları.
- film.py, optics.py: görüntü; sound.py: özgün altı ses motifi ve miks.
- Son-Soru-V3-Okuma.txt, Son-Soru-Final-TR.srt ve Son-Soru-Yayin.txt: metin, altyazı ve YouTube paketi.
- qa.py: metin, zaman, boyut ve çözümleme kontrolleri.

## Kaynak ve yorum

Isaac Asimov, The Last Question, Science Fiction Quarterly, Kasım 1956. Fotoğraf ve kıyı sahnesi bu deneme için oluşturuldu; dergi görseli canlandırmadır.

TÜBİTAK Bilim Genç: [Termodinamik Nedir?](https://bilimgenc.tubitak.gov.tr/makale/termodinamik-nedir) ve [Büyük Patlama](https://bilimgenc.tubitak.gov.tr/makale/buyuk-patlama). Isıl ölüm olası bir senaryo; öyküdeki çözüm bilimkurgu.
