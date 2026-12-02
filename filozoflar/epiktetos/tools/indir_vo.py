"""creative_get_flow_run_status çıktısını (JSON dosyası) okur; vo/indirme.json'daki oturumlara göre
tamamlanan çekimlerin adreslerini vo/adresler.tsv'ye yazar (imzalı, süreli adresler: depoya girmez, iş bitince silinir) (oturum, hedef dosya, süre, adres).
İndirme ayrıca curl ile yapılır.
Kullanım: python3 tools/indir_vo.py DURUM.json"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ind = json.load(open(os.path.join(ROOT, 'vo', 'indirme.json')))
d = json.load(open(sys.argv[1]))
hedef = {ind['deneme']['session'][0]: 'deneme/okunus.mp3'}
for k, v in ind['cekimler'].items():
    for i, s in enumerate(v['session']):
        hedef[s] = f'{k}_{"ab"[i]}.mp3'
satir = []
for g in d['generations']:
    u = g.get('content_url')
    if not u or g.get('status') != 'completed':
        continue
    sid = u.split('/content_generation/')[1].split('/')[0]
    if sid in hedef:
        satir.append(f"{sid}\t{hedef[sid]}\t{g.get('duration_secs')}\t{u}")
open(os.path.join(ROOT, 'vo', 'adresler.tsv'), 'w').write('\n'.join(satir) + '\n')
print(len(satir), 'tamamlanan /', len(hedef))
