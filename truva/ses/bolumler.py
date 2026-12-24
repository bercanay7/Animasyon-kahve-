"""senaryo.json -> bolumler.json: seslendirme çağrılarının tam metni. Etiket yalnız burada; altyazıya girmez."""
import json, os
K = os.path.dirname(os.path.abspath(__file__)); L = {q['id']: q for q in json.load(open(f'{K}/../senaryo.json'))}
E = 'DpEiQMnL9WxMsymCsjPY'
# (ad, ses, [(etiket, [kimlikler]) ya da kimlik])
B = [
 ('s0', E, [('[softly]', 'A01'), ('[calmly]', 'A02'), 'A03', 'A04', 'A05']),
 ('s1', E, [('[calmly]', 'B01'), 'B02', 'B03']),
 ('s2', E, [('[calmly]', 'C01'), 'C02', 'C03', 'C04', 'C05', 'C06']),
 ('s3', E, [('[calmly]', 'D01'), 'D05', 'D06', 'D07', 'D08']),
 ('s4', E, [('[calmly]', 'E01'), 'E02', 'E03', 'E04', 'E05', 'E06']),
 ('s5', E, [('[calmly]', 'F01'), ('[softly]', 'F02'), ('[calmly]', 'F03'), ('[warmly]', 'F04'), 'F05', 'F06', 'F07', 'F08', ('[sadly]', 'F09'), ('[calmly]', 'F10'), 'F11', 'F13']),
 ('s6', E, [('[calmly]', 'G01'), 'G03', 'G04', 'G05', 'G06', 'G07', 'G08']),
 ('s7', E, [('[calmly]', 'H01'), 'H02', 'H03', 'H04', 'H05']),
 ('s8', E, [('[calmly]', 'I01'), 'I02', 'I03', 'I04', 'I05', 'I06', 'I07', 'I08']),
 ('s9', E, [('[calmly]', 'J01'), 'J03', 'K01', 'K02', 'K03', 'K04', 'K05', 'K06']),
 ('s10', E, [('[calmly]', 'L01'), 'L02', 'L03', 'L04', 'L05', 'L06']),
 ('s11', E, [('[calmly]', 'M01'), 'M02', 'M03', 'M04', 'M05', 'M06', 'M07', 'M08', 'M09']),
 ('s12', E, [('[softly]', 'N01'), 'N02', 'N03', 'N04', ('[softly]', 'N05'), 'N06']),
 ('la', 'GYYjvYBUewPSDNmt60NS', [('[shouting]', 'D02'), ('[angrily]', 'D03'), ('[sternly]', 'D04')]),
 ('lb', 'oafr6pIDZj0XlLA4eHub', [('[shouting]', 'D02'), ('[angrily]', 'D03'), ('[sternly]', 'D04')]),
 ('p', 'V6jwrhELTameIoMZ1qOx', [('[gently]', 'F12'), ('[curious]', 'G02')]),
 ('ka', 'rtnDjO8siSxeTEeTVczO', [('[shouting desperately]', 'J02')]),
 ('kb', 'b1LfWQw2HwiCIFaJIwkb', [('[shouting desperately]', 'J02')]),
]
R = []; T = 0
for ad, ses, p in B:
    m = []; ids = []
    for q in p: t, i = q if isinstance(q, tuple) else ('', q); m.append((t+' ' if t else '')+L[i]['tts']); ids.append(i)
    R.append(dict(ad=ad, ses=ses, idler=ids, metin='\n\n'.join(m))); T += len(R[-1]['metin'])
json.dump(R, open(f'{K}/bolumler.json', 'w'), ensure_ascii=False, indent=1); print(len(R), 'bölüm', T, 'karakter; iki çekimle yaklaşık kredi', round(T*2*.475)); eks = set(L)-{i for r in R for i in r['idler']}; print('eksik', eks)
