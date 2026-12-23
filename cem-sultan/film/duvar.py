import sys, glob; from PIL import Image, ImageDraw
d, o, n = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3; f = sorted(glob.glob(d+'/*.jpg')); w = 640; h = 360; S = Image.new('RGB', (n*w, -(-len(f)//n)*h))
for i, q in enumerate(f): im = Image.open(q).resize((w, h), Image.LANCZOS); ImageDraw.Draw(im).text((6, 340), q[-9:-4], fill=(255, 40, 40)); S.paste(im, (i % n*w, i//n*h))
S.save(o, quality=88); print(len(f), S.size)
