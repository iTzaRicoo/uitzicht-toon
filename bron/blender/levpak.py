# leven.bin: alle kleine figuren in een bestand. kop: 'LEV1', aantal; per figuur 16 tekens naam, b, h, ox, oy (int16), plaats (uint32); dan RGBA
import glob,os,struct
from PIL import Image,ImageEnhance
L='/w/lev/'; o=[]
def prep(a,w,h):
    b=a.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA'); al=b.split()[3]; c=ImageEnhance.Contrast(ImageEnhance.Color(b.convert('RGB')).enhance(1.25)).enhance(1.05); c.putalpha(al.point(lambda v:0 if v<6 else v)); return c
pets={}
for p in sorted(glob.glob(L+'*.png')):
    n=os.path.basename(p)[:-4]; a=Image.open(p)
    if a.size!=(384,384): o.append((n,prep(a,a.width//8,a.height//8),0,0)); continue
    pets.setdefault(n.split('_')[0],[]).append((n,a))
for d,l in list(pets.items()):
    q=dict(l)[d+'_open']; q=q.crop(q.getbbox()); k=168/q.height; o.append(('groot_'+d,prep(q,round(q.width*k),168),0,0))
    bb=None; z=None
    for n,a in l:
        b=a.getbbox()
        if b is None: continue
        if n.endswith('_open'): z=b
        bb=b if bb is None else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
    s=68/(z[3]-z[1])
    for n,a in l:
        b=a.getbbox(); c=a.crop(b); w=max(1,round(c.width*s)); h=max(1,round(c.height*s)); o.append((n,prep(c,w,h),round((b[0]-z[0])*s),round((b[1]-z[3])*s)))      # links en onder van het zittende dier = 0,0
off=8+len(o)*28; H=b'LEV1'+struct.pack('<I',len(o)); D=b''
for n,i,x,y in o: H+=struct.pack('<16shhhhI',n.encode(),i.width,i.height,x,y,off+len(D)); D+=i.tobytes()
open('/w/wxart/leven.bin','wb').write(H+D); print(len(o),len(H+D)); [print(n,i.size,x,y) for n,i,x,y in o if '_' in n]
