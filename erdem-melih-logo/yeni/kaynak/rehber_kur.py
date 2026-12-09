import re
s=open('../v9/rehber9.html').read()
s=s.replace('src="o/','src="out/').replace('out/_r-logo-dikey.svg','out/logo-dikey-koyu.svg').replace('out/_r-monogram-yalin.svg','out/monogram-yalin-koyu.svg')
s=re.sub(r'<div class="k"><div class="et">NE DEĞİŞTİ</div>.*?</div></div>\n',
'''<div class="k"><div class="et">FİKİR</div><p>Sıfırdan kurulan yeni işaret, mevcut logonun klasik Roma harfini ve basamaklı dizilişini koruyor ama kendi bağını kuruyor: E'nin orta kolu uzayıp M'nin sol üst tırnağı oluyor (pirinçle gösterilen köprü), M'nin sol bacağı E'nin alt kolunun üstünden geçiyor. İki ad tek çizgide buluşuyor. E'nin ayağından çıkan kuyruk iki harfin altından geçip M'nin sağ ayağının altında iğne ucuyla bitiyor. Üstteki süs zambak değil iğne yıldızı: ortada baklava, uçları dövme iğnesi gibi incelen çizgiler.</p>
<div style="display:flex;gap:40px;margin-top:50px;align-items:flex-end"><div><img src="out/_kurgu.svg" width="620"><small>KURGU: E'NİN KOLU = M'NİN TIRNAĞI</small></div><div><img src="out/monogram-koyu.svg" width="460"><small>YENİ İŞARET</small></div></div></div>
''',s,flags=re.S)
s=s.replace('Süslü işaret 120 px ve üstünde; daha küçükte süssüz EM (sekme simgesi, filigran).',
 "Süslü işaret 120 px ve üstünde; daha küçükte süssüz EM (sekme simgesi, filigran). Sekme simgesinde EM 32 px'de rahat okunur, 16 px'de harfler seçilir ama ince çizgiler silikleşir.")
s=s.replace('</body></html>','''<div class="k koyu"><div class="et">İKİ SEÇENEK</div><p style="color:#b3aea6;font-size:20px;max-width:1200px">Solda sitedeki logonun temizlenmiş hâli, sağda sıfırdan çizilen yeni işaret. İkisinin de bütün dosyaları depoda; hangisi seçilirse o kullanılır.</p>
<div style="display:flex;gap:60px;margin-top:40px"><div><img src="out/_eski.svg" width="560"><small>MEVCUT (TEMİZLENMİŞ)</small></div><div><img src="out/monogram-koyu.svg" width="560"><small>YENİ</small></div></div></div>
</body></html>''')
open('rehber10.html','w').write(s)
