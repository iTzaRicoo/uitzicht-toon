import sys
from PIL import Image,ImageEnhance
sz=int(sys.argv[1]); pre=sys.argv[2]
for n in sys.argv[3:]:
    a=Image.open('/w/ico/%s.png'%n).convert('RGBA'); b=a.convert('RGBa').resize((sz,sz),Image.LANCZOS).convert('RGBA'); al=b.split()[3]; c=ImageEnhance.Contrast(ImageEnhance.Color(b.convert('RGB')).enhance(1.28)).enhance(1.06); bg=Image.new('RGB',b.size,(120,130,150)); bg.paste(c,mask=al.point(lambda v:255 if v>5 else 0)); bg.save('/w/wxart/%s_%s.jpg'%(pre,n),quality=94,subsampling=0); al.save('/w/wxart/%s_%s_a.jpg'%(pre,n),quality=96)
