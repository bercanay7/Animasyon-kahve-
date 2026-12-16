from PIL import Image, ImageFilter
out=Image.open('theo_kesik2.png')
z=Image.open('../theo_yaris/carbon_zemin.jpg').convert('RGB').resize((1920,1080))
H=1060; W=int(out.width*H/out.height); f=out.resize((W,H),Image.LANCZOS)
x=1010; y=1080-H+10
gol=Image.new('RGBA',z.size,(0,0,0,0)); a=f.split()[3].filter(ImageFilter.GaussianBlur(18))
sh=Image.new('RGBA',f.size,(10,6,3,200)); sh.putalpha(a.point(lambda v:int(v*0.75)))
gol.paste(sh,(x+18,y+14),sh)
z=z.convert('RGBA'); z=Image.alpha_composite(z,gol); z.paste(f,(x,y),f)
z.convert('RGB').save('M_zemin.png')
