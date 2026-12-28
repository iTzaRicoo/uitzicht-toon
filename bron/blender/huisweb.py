# zet renders om naar webbeelden: basis met alfa, lichtlagen met alfa uit helderheid
from PIL import Image; import glob,os,sys,numpy as np
O='/web/'; n=0
for f in sorted(glob.glob('/w/huis/*.png')):
    b=os.path.basename(f)[:-4]; se,st=b.split('_',1); d=O+(st if st.startswith('l_') else 'l_bak' if st=='bak' else b)+'.webp'
    if os.path.exists(d) and os.path.getmtime(d)>os.path.getmtime(f): continue
    im=Image.open(f)
    if st.startswith('l_'):
        a=np.asarray(im.convert('RGB'),float); m=a.max(2); al=np.clip(m*1.0,0,255); al[al<3]=0; rgb=np.where(al[...,None]>0,a*255/np.maximum(m[...,None],1),0); im=Image.fromarray(np.dstack([rgb,al]).clip(0,255).astype(np.uint8),'RGBA'); im.save(d,quality=80,method=6)
    else: im.convert('RGBA').save(d,quality=84,method=6)
    n+=1; print(d,os.path.getsize(d)//1024,'KB')
