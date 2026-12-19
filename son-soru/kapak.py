from optics import *
im=picture(916,346,1.29,1,.56)
im.paste((3,6,15),mask=Image.fromarray(np.uint8(curve((-X+60)/245)*255)))
label(im,'KİM',48,252,190,'#ffb34e','lm');label(im,'GÖRECEK?',48,406,103,'#f1f6ff','lm')
finish(im).save('Son-Soru-Kapak.jpg',quality=96)
