# Dövme sürümünün rehberi: rehber10.html'den türetilir (görseller out_dv/).
import re
s=open('rehber10.html').read()
s=s.replace('src="out/','src="out_dv/')
s=re.sub(r'<div class="k"><div class="et">FİKİR</div>.*?</div></div></div>\n',
'''<div class="k"><div class="et">DÖVMEYLE BAĞ</div><p>İşaret aynı: E'nin orta kolu M'nin tırnağına uzanıyor, kuyruk iki harfin altından geçip iğne ucuyla bitiyor. Bu sürümde iki şey dövmenin kendisinden geliyor. M'nin kalın çaprazı bir dövme yazısı gibi çizildi: önce ince dış çizgi (lining), içinde siyah-gri dövmenin nokta gölgesi; koyu kenardan açık kenara iğne noktası gibi seyreliyor. Süsün alt iğnesinin ucundan da bir mürekkep damlası düşüyor.</p>
<div style="display:flex;gap:40px;margin-top:50px;align-items:flex-end"><div><img src="out_dv/_ayrinti.svg" width="520"><small>YAKIN PLAN: DIŞ ÇİZGİ VE NOKTA GÖLGESİ</small></div><div><img src="out_dv/monogram-koyu.svg" width="560"><small>DÖVME SÜRÜMÜ</small></div></div></div>
''',s,flags=re.S)
s=s.replace("Süslü işaret 120 px ve üstünde; daha küçükte süssüz EM (sekme simgesi, filigran). Sekme simgesinde EM 32 px'de rahat okunur, 16 px'de harfler seçilir ama ince çizgiler silikleşir.",
 "Nokta gölgesi 200 px ve üstünde görünür; daha küçükte gri bir ton olarak okunur. Sekme simgesi ve çok küçük kullanımlar gölgesiz işaretle yapılır (yeni/ klasörü). Gölgeli işaret baskıda en az 3 cm genişlikte, ince noktalar için mat kâğıtta basılır.")
s=re.sub(r'<div class="k koyu"><div class="et">İKİ SEÇENEK</div>.*?</div></div></div>\n',
'''<div class="k koyu"><div class="et">ÜÇ SEÇENEK</div><p style="color:#b3aea6;font-size:20px;max-width:1300px">Soldan: sitedeki logonun temizlenmiş hâli, sıfırdan çizilen yeni işaret, aynı işaretin dövme sürümü. Üçünün de bütün dosyaları depoda; hangisi seçilirse o kullanılır.</p>
<div style="display:flex;gap:40px;margin-top:40px"><div><img src="out_dv/_eski.svg" width="440"><small>MEVCUT (TEMİZLENMİŞ)</small></div><div><img src="out_dv/_yeni.svg" width="440"><small>YENİ</small></div><div><img src="out_dv/monogram-koyu.svg" width="440"><small>DÖVME SÜRÜMÜ</small></div></div></div>
''',s,flags=re.S)
assert 'DÖVMEYLE' in s and 'ÜÇ SEÇENEK' in s and '200 px' in s
open('rehber_dovme.html','w').write(s)
