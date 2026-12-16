from PIL import Image, ImageDraw, ImageFilter
im=Image.open('kaynak.jpg').convert('RGB').crop((960,300,1640,1560))
P=[(110,38),(225,38),(268,78),(280,128),(270,200),(266,330),(272,420),(318,505),(332,630),(8,630),(18,505),(32,420),(34,330),(30,200),(40,128),(62,80)]
P=[(x*2,y*2) for x,y in P]
m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(P,fill=255); m=m.filter(ImageFilter.GaussianBlur(5))
rgba=im.copy(); rgba.putalpha(m); rgba.save('theo_kesik.png')
on=Image.new('RGB',im.size,(30,22,16)); on.paste(im,mask=m); on.resize((340,630)).save('onizle.jpg')
