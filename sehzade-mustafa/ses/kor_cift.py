"""Çift çift kör karşılaştırma: aynı anın iki ses hâli, eşit gürlükte; her çiftte harfler ayrı karışır, anahtar dizine yazılır. python kor_cift.py ESKI.wav YENI.wav cikti.mp4 dizin 313-322.5 861.2-869.4 … (istem: araclar/izle/istem_kor_cift.txt)
Dinleyen hep aynı harfi seçebiliyor: KOR_TERS=ilk_dizin/anahtar.json ile aynı çiftler ters sırada bir daha hazırlanır; iki koşuda da kazanan kazanmıştır."""
import sys, subprocess, random, json, os, glob
W=sys.argv[4]+'/'; os.makedirs(W,exist_ok=True)
C=[tuple(map(float,q.split('-'))) for q in sys.argv[5:]]
ttf=sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','film','font','*.ttf')))[0]; K={}; L=[]; n=0; T=0.; TERS=json.load(open(os.environ['KOR_TERS'])) if os.environ.get('KOR_TERS') else None
for i,(a,b) in enumerate(C):
    yA=TERS[str(i+1)]['A']=='eski' if TERS else random.SystemRandom().random()<.5; K[str(i+1)]={'A':'yeni' if yA else 'eski','film':[a,b],'klip':round(T,1)}
    for h in 'AB':
        f=sys.argv[2] if (h=='A')==yA else sys.argv[1]; o=f'{W}{n:02d}.mp4'; n+=1
        r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-ss',str(a),'-t',str(b-a),'-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; I=float(r[r.rindex('I:')+2:].split()[0]); k=-19-I
        subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i',f'color=0x2b2018:s=640x360:r=4:d={b-a+1.}','-ss',str(a),'-t',str(b-a),'-i',f,'-filter_complex',f"[0:v]drawtext=fontfile={ttf}:text='{i+1}. ÇİFT   {h}':fontsize=44:fontcolor=white:x=(w-tw)/2:y=150[v];[1:a]volume={k}dB,afade=t=in:d=0.2,afade=t=out:st={b-a-.5}:d=0.5,apad=pad_dur=1.[a]",'-map','[v]','-map','[a]','-t',str(b-a+1.),'-c:v','libx264','-preset','veryfast','-crf','30','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2','-b:a','128k',o],check=True); L.append(f"file '{o}'"); print(i+1,h,round(I,1),'%.1f'%T); T+=b-a+1.
json.dump(K,open(W+'anahtar.json','w')); open(W+'l.txt','w').write('\n'.join(L)); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'l.txt','-c','copy',sys.argv[3]],check=True)
