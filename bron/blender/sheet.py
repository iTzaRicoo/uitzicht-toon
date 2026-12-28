import sys,glob,os,numpy as np; sys.path.insert(0,'/w/bl')
from hdr import load,tone
from PIL import Image,ImageDraw
f=sorted(glob.glob('/w/hdr/*_1k.hdr')); im=Image.new('RGB',(3*620,(len(f)+2)//3*190)); d=ImageDraw.Draw(im)
for i,n in enumerate(f):
    h=load(n)[:270]; lum=np.median(h.mean(2)); t=(tone(h,0.35/lum)*255).astype(np.uint8); a=Image.fromarray(t).resize((612,162)); x,y=(i%3)*620,(i//3)*190; im.paste(a,(x,y+20)); d.text((x+4,y+4),os.path.basename(n)[:-15]+'  med %.4f max %.0f'%(lum,h.max()),(255,255,255))
im.save('/w/png/hdr.png')
