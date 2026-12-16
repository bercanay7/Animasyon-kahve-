#!/usr/bin/env python3
"""F1v2'yi basar (yazılı ve yazısız), JPG'ye çevirir, ara PNG'leri siler, karşılaştırma tabakasını ve test setini koşar."""
import os, subprocess, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.abspath(os.path.join(D, '../../../..')); S = sys.argv[1]; os.makedirs(S + '/t', exist_ok=True)
subprocess.run(['node', '-e', "new Function(require('fs').readFileSync(process.argv[1],'utf8'))", D + '/yeni4.js'], check=True)
subprocess.run(['timeout', '115', 'node', D + '/bas.js', S, 'F1v2', 'yazisiz'], check=True, cwd=KOK)
for a, c in [('kapak_F1v2_1920.png', D + '/kapak_F1v2.jpg'), ('kapak_F1v2_yazisiz_1920.png', S + '/F1v2_yazisiz.jpg')]:
    Image.open(os.path.join(S, a)).convert('RGB').resize((1280, 720), Image.LANCZOS).save(c, quality=93, subsampling=0); os.remove(os.path.join(S, a))
subprocess.run(['python3', D + '/karsilastir_F1.py'], check=True)
o = subprocess.run(['python3', KOK + '/araclar/kapak/test_seti.py', D + '/kapak_F1v2.jpg', '--yazisiz', S + '/F1v2_yazisiz.jpg', '--baslik', "532'de Ayasofya Yandı, Bedeli Hipodrom Ödedi", '--sure', '14:00', '--cikti', S + '/t'], capture_output=True, text=True, cwd=KOK)
print('\n'.join(o.stdout.strip().split('\n')[-7:]))
