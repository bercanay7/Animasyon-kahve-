"""Pilot altyazısı (kilitli senaryodan kısaltılmış cümleler) → .ass"""
import sys
S=[(5.2,8.1,"İspanya'nın bir köyünde, elli yaşlarında,\\Nkendi hâlinde bir adam yaşarmış."),(8.6,11.0,"Şövalye hikâyeleri okurdu."),(11.2,14.4,"Yeni kitap almak için\\Ntarlalarını satmaya başladı."),(15.0,18.0,"Akşamdan sabaha, sabahtan akşama okudu."),(18.3,21.2,"Okuduğu her şeye inandı."),(23.6,26.8,"Sonra karar verdi:\\NDünyaya bir şövalye lazımdı."),(28.3,31.2,"Miğferini kartondan yaptı."),(31.7,33.4,"{\\an8}Tek vuruşta dağıldı."),(33.8,35.4,"{\\an8}Yeniden yaptı."),(35.7,37.4,"{\\an8}Bu sefer denemedi."),(38.6,41.0,"Sağlam olduğuna karar verdi."),(42.6,45.0,"{\\an8}Sıska atına bir ad buldu."),(45.3,48.0,"{\\an8}Kendine de bir ad buldu.")]
z=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
b="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: A,EB Garamond Medium,80,&H00F4FBFF,&H00FFFFFF,&H28101820,&H60000000,0,0,0,0,100,100,0.4,0,1,4.4,2,2,120,120,58,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
open(sys.argv[1],'w',encoding='utf-8').write(b+''.join(f"Dialogue: 0,{z(a)},{z(c)},A,,0,0,0,,{{\\fad(180,160)}}{m}\n" for a,c,m in S))
