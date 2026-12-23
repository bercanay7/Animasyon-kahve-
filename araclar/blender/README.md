# Blender (3B katman ve levha)

22 Aralık 2026'da kuruldu. Blender burada pencereyle değil Python modülü (`bpy`) olarak çalışır; sahne betikle yazılır, kare kare PNG çıkar. Bu yüzden Blender MCP'ye gerek yok: o, ekranı açık bir Blender'a bağlanmak için.

**Ne zaman:** gerçek ışık, malzeme ve hacim isteyen açılış, kapanış, nesne ve kapak planları. Filmin tamamı değil: figürler 2B motorda kalır (three.js mimarisi Theodora'da kolaj dokusundan ayrışmıştı).

```bash
python3.13 -m venv /root/.venv-blender && /root/.venv-blender/bin/pip install bpy scipy pillow fonttools brotli     # ~430 MB iner, ~1 GB yer; ortam sıfırlanınca yeniden
/root/.venv-blender/bin/python -W ignore araclar/blender/vazo.py LEVHA.png CIKTI/ --on 0.55 --sure 4 --yakin 1
```
`/tmp` yavaş inerse komut arka planda çalıştırılır; 2 dakikalık sınır yarıda keser.

**Hız (4 çekirdek, ekran kartı yok, Cycles, 20 örnek + gürültü giderme):** 960×540'ta kare başına 14–25 sn. 4 saniyelik plan ~30 dk; 1080p kabaca dört katı. Kısa plan gece render'ına, taslak tek karelere bırakılır.

`vazo.py`: verilen levhayı pano amforasına oturtur ve kamerayı yaklaştırarak döndürür. Kare zamanın saf fonksiyonu, yarım kalan render kaldığı yerden sürer.

## İlk denemenin dersi
- Levhayı aynalayarak sarmak iki mağarayı göz gibi gösterdi, vazo kurukafa okundu; bunu yapan değil taze göz gördü. Pano düzeni (önde resim, arkası siyah) sorunu kökten çözdü.
- Çatlak ağı "eski" değil "sahte" durdu. Yaşı mat kil, düzensiz sır ve el titremesi verdi.
- Açık kalan: levha modern illüstrasyon dilinde (degrade kaya, perspektif). Vazo planı için Banana'dan düz kil zemin, siyah siluet, kazıma iç çizgi istenmeli.

Lisans: Blender GPL (çıktı bize ait). Referans: Cleveland Museum of Art 1923.644 ve 1926.241 (CC0), yalnız bakıldı, depoya konmadı.
