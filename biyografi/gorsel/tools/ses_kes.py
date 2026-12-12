"""Deneme sesi: depodaki hazır Emrullah seslendirmesinden (olumsuzluk/) bir aralık keser. KREDİ HARCAMAZ, yeni ses üretmez.
olumsuzluk/tools/build_vo.py'yi karalama klasöründe (olumsuzluk dosyalarının kopyasında) çalıştırır, vo.wav'ın timeline.js ile
aynı olduğunu doğrular, [ilk cümle başı - ON, son cümle sonu + SON] aralığını keser ve aralığa kaydırılmış timeline.js yazar.
Kullanım: python3 tools/ses_kes.py <ad> <ilk_id> <son_id> [--on=0.4] [--son=0.6] [--kara=/karalama/klasoru] [--proje=olumsuzluk|ran|...]
Çıktı: test/<ad>/ses.wav (depoya girmez), test/<ad>/timeline.js (CUES, WORDS, DUR, T0: olumsuzluk filmindeki başlangıç)"""
import json, os, re, shutil, subprocess, sys, glob
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(HERE))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
opt = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--'))
ad, i0, i1 = args
ON, SON = float(opt.get('on', .4)), float(opt.get('son', .6))
PROJE = opt.get('proje', 'olumsuzluk'); SRC = os.path.join(REPO, PROJE)
KARA = opt.get('kara', os.environ.get('KARA', '/tmp/biyo_ses')) + ('' if PROJE == 'olumsuzluk' else '_' + PROJE)
wav = os.path.join(KARA, 'vo', 'vo.wav')
if not os.path.exists(wav):
    os.makedirs(os.path.join(KARA, 'vo'), exist_ok=True); os.makedirs(os.path.join(KARA, 'tools'), exist_ok=True)
    for f in ['senaryo.json', 'timeline.js']: shutil.copy(os.path.join(SRC, f), KARA)
    for f in glob.glob(os.path.join(SRC, 'vo', '*.json')) + glob.glob(os.path.join(SRC, 'vo', '*.mp3')): shutil.copy(f, os.path.join(KARA, 'vo'))
    if os.path.isdir(os.path.join(SRC, 'vo', 'yama')): shutil.copytree(os.path.join(SRC, 'vo', 'yama'), os.path.join(KARA, 'vo', 'yama'), dirs_exist_ok=True)
    for f in ['merge.json', 'build_vo.py']: shutil.copy(os.path.join(SRC, 'tools', f), os.path.join(KARA, 'tools'))
    shutil.copy(os.path.join(KARA, 'timeline.js'), os.path.join(KARA, 'timeline.orig.js'))
    subprocess.run(['python3', 'tools/build_vo.py'], cwd=KARA, check=True, capture_output=True)
    if open(os.path.join(KARA, 'timeline.js')).read() != open(os.path.join(KARA, 'timeline.orig.js')).read():
        sys.exit('UYARI: yeniden kurulan zaman çizelgesi depodakiyle aynı değil; ses ile kelime zamanları kayabilir')
tl = open(os.path.join(SRC, 'timeline.js'), encoding='utf-8').read()
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', tl, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', tl, re.S).group(1))
ids = sorted(CUES, key=lambda k: CUES[k]['s'])
sec = ids[ids.index(i0):ids.index(i1) + 1]
T0 = round(CUES[i0]['s'] - ON, 3); T1 = round(CUES[i1]['e'] + SON, 3)
cues = {k: {'s': round(CUES[k]['s'] - T0, 3), 'e': round(CUES[k]['e'] - T0, 3), 'sec': CUES[k]['sec']} for k in sec}
words = [{**w, 's': round(w['s'] - T0, 3), 'e': round(w['e'] - T0, 3)} for w in WORDS if w['id'] in sec]
out = os.path.join(HERE, 'test', ad); os.makedirs(out, exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(T0), '-t', str(T1 - T0), '-i', wav, '-af', 'afade=t=in:d=0.05,areverse,afade=t=in:d=0.25,areverse', '-ar', '48000', '-ac', '2', os.path.join(out, 'ses.wav')], check=True)
open(os.path.join(out, 'timeline.js'), 'w').write(
    f'// tools/ses_kes.py: {PROJE} {i0}–{i1} aralığı ({T0}–{T1} sn), sıfıra kaydırıldı. Kaynak: {PROJE}/timeline.js\n'
    f'window.T0 = {T0};\nwindow.CUES = {json.dumps(cues)};\nwindow.WORDS = {json.dumps(words, ensure_ascii=False)};\nwindow.DUR = {round(T1 - T0, 3)};\n')
print(f'{ad}: {i0}–{i1}, {T0}–{T1} sn ({T1 - T0:.2f} sn), {len(sec)} cümle, {len(words)} kelime')
